#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib>=7.0"]
# ///
"""Dimensional soundness of WaterFRAME expression trees.

Every operand of an expression reaches a unit — a symbol through its
declaration, a literal on the value node itself — so an expression tree has a
dimension that can be computed rather than asserted. This walks each tree
bottom-up and reports where the arithmetic does not close.

Two things are carried, not one. QUDT's dimension vector gives eight exponents
and catches a volume used where a concentration belongs. It does not catch a
nitrogen concentration used where a COD concentration belongs, because both are
mass over volume — so the substance exponents core/units.ttl declares on a
quantity kind ride alongside as further axes. A sum of grams of nitrogen and
grams of COD fails on the second vector while passing the first, and that is the
transcription error a Petersen matrix actually attracts.

A performance index is checked the same way, one step further. Its integrand is
a tree like any other, and its statistic says what aggregating that tree over a
window does to the unit — a time average leaves it alone, an integral multiplies
it by time, a variance squares it. The index declares the unit it reports in, so
the two have to agree.

Shapes check the structure this relies on; see ontology/shapes/expression-shapes.ttl.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

from rdflib import Graph, Literal, Namespace, RDF, URIRef
from rdflib.namespace import RDFS

WF = Namespace("https://ugentbiomath.github.io/WaterFRAME/ontology#")
QUDT = Namespace("http://qudt.org/schema/qudt/")

# A QUDT dimension vector IRI ends in eight signed exponents, e.g.
# .../A0E0L-3I0M1H0T0D0 — amount, current, length, luminosity, mass,
# temperature, time, dimensionless.
DIMVEC = re.compile(r"A(-?\d+)E(-?\d+)L(-?\d+)I(-?\d+)M(-?\d+)H(-?\d+)T(-?\d+)D(-?\d+)$")

# The dimensionless flag is a QUDT bookkeeping marker rather than an exponent
# that composes: a ratio of two lengths is D1 but multiplying it by a length
# must give a length, not a D1 length. It is dropped on the way in.
AXES = ("A", "E", "L", "I", "M", "H", "T")


class Dim(Counter):
    """Exponents keyed by axis. Physical axes are letters, substance axes are IRIs.

    Counter's own __add__ and __sub__ discard non-positive counts, which for an
    exponent vector would silently drop every reciprocal axis — a per-day is
    T^-1, not nothing. Both are overridden.
    """

    def __add__(self, other):
        out = Dim(self)
        for k, v in other.items():
            out[k] += v
        return out

    def __sub__(self, other):
        out = Dim(self)
        for k, v in other.items():
            out[k] -= v
        return out

    def scaled(self, n: int):
        return Dim({k: v * n for k, v in self.items()})

    def normalised(self):
        return frozenset((k, v) for k, v in self.items() if v != 0)

    def __eq__(self, other):
        return self.normalised() == Dim(other).normalised()

    def __hash__(self):
        return hash(self.normalised())

    def __str__(self):
        terms = sorted(self.normalised(), key=lambda kv: str(kv[0]))
        if not terms:
            return "dimensionless"
        return " ".join(f"{_short(k)}^{v}" for k, v in terms)


def _short(axis) -> str:
    return axis.rsplit("#", 1)[-1] if isinstance(axis, URIRef) else axis


DIMENSIONLESS = Dim()


class Failure(Exception):
    def __init__(self, node, message):
        self.node, self.message = node, message
        super().__init__(message)


def load(paths: list[Path]) -> Graph:
    g = Graph()
    for p in paths:
        g.parse(p, format="turtle")
    return g


def unit_dimension(g: Graph, unit) -> Dim:
    """The full dimension of a unit: eight physical axes plus substance axes."""
    dim = Dim()
    vec = g.value(unit, QUDT.hasDimensionVector)
    if vec is None:
        raise Failure(unit, f"unit {_short(unit)} declares no dimension vector")
    m = DIMVEC.search(str(vec))
    if not m:
        raise Failure(unit, f"unit {_short(unit)} has an unparseable dimension vector {vec}")
    for axis, exponent in zip(AXES, m.groups()):
        dim[axis] += int(exponent)

    for kind in g.objects(unit, QUDT.hasQuantityKind):
        for qual in g.objects(kind, WF.qualifiedBySubstance):
            conservative = g.value(qual, WF.forConservative)
            exponent = g.value(qual, WF.substanceExponent)
            if conservative is None or exponent is None:
                raise Failure(unit, f"substance qualification of {_short(kind)} is incomplete")
            dim[conservative] += int(str(exponent))
    return dim


class PerBinding(Exception):
    """An expression reads a symbol whose unit only a binding sets, so its
    dimension is known per binding and not here."""

    def __init__(self, symbol):
        super().__init__(symbol)
        self.symbol = symbol


def leaf_dimension(g: Graph, node) -> Dim:
    unit = g.value(node, WF.hasUnit)
    if unit is None and (node, WF.unitSetPerBinding, Literal(True)) in g:
        raise PerBinding(node)
    if unit is None:
        raise Failure(node, f"{_short(node)} is a leaf with no unit")
    return unit_dimension(g, unit)


def operands(g: Graph, node) -> list:
    """An expression's terms, ordered where the operator cares about order."""
    left, right = g.value(node, WF.leftOperand), g.value(node, WF.rightOperand)
    if left is not None or right is not None:
        return [x for x in (left, right) if x is not None]
    return list(g.objects(node, WF.operand))


def integer_literal(g: Graph, node):
    """A power's exponent has to be a known number for the result to have a dimension."""
    value = g.value(node, WF.numericValue)
    if value is None:
        return None
    try:
        as_float = float(str(value))
    except (TypeError, ValueError):
        return None
    return int(as_float) if as_float.is_integer() else None


def dimension(g: Graph, node, seen: frozenset = frozenset()) -> Dim:
    """Bottom-up dimension of an expression, a derivative, or a leaf."""
    if node in seen:
        raise Failure(node, f"{_short(node)} contains itself")
    seen = seen | {node}

    if (node, RDF.type, WF.TimeDerivative) in g:
        of = g.value(node, WF.derivativeOf)
        if of is None:
            raise Failure(node, f"{_short(node)} states no symbol it differentiates")
        return dimension(g, of, seen) - Dim({"T": 1})

    operator = g.value(node, WF.hasOperator)
    if operator is None:
        return leaf_dimension(g, node)

    terms = operands(g, node)
    if not terms:
        raise Failure(node, f"{_short(node)} states an operator and no operands")
    dims = [dimension(g, t, seen) for t in terms]

    op = operator
    if op in (WF.Addition, WF.Minimum, WF.Maximum):
        return _same(node, dims, "combines")
    if op == WF.Subtraction:
        return _same(node, dims, "subtracts across")
    if op == WF.Multiplication:
        return sum(dims, Dim())
    if op == WF.Division:
        return dims[0] - dims[1]
    if op == WF.Exponential:
        return _dimensionless(node, dims[0], "the argument of exp")
    if op == WF.Logarithm:
        return _dimensionless(node, dims[0], "the argument of ln")
    if op in (WF.Sine, WF.Cosine):
        return _dimensionless(node, dims[0], "an angle")
    if op == WF.Exponentiation:
        _dimensionless(node, dims[1], "an exponent")
        if dims[0] == DIMENSIONLESS:
            return DIMENSIONLESS
        power = integer_literal(g, terms[1])
        if power is None:
            raise Failure(node, f"{_short(node)} raises a dimensioned base to a non-integer power")
        return dims[0].scaled(power)
    if op in (WF.PreviousCell, WF.NextCell):
        return dims[0]
    if op == WF.Conditional:
        condition = g.value(node, WF.condition)
        if condition is None:
            raise Failure(node, f"{_short(node)} states no condition")
        dimension(g, condition, seen)
        return _same(node, dims, "chooses between")

    result = g.value(op, WF.resultSort)
    if result == WF.BooleanSort:
        if op in (WF.Conjunction, WF.Disjunction, WF.Negation):
            return DIMENSIONLESS
        _same(node, dims, "compares")
        return DIMENSIONLESS

    raise Failure(node, f"{_short(node)} uses operator {_short(op)}, which has no dimensional rule")


def _same(node, dims: list[Dim], verb: str) -> Dim:
    first = dims[0]
    for other in dims[1:]:
        if first != other:
            raise Failure(node, f"{_short(node)} {verb} {first} and {other}")
    return first


def _dimensionless(node, dim: Dim, what: str) -> Dim:
    if dim != DIMENSIONLESS:
        raise Failure(node, f"{_short(node)} has {what} in {dim}, which must be dimensionless")
    return DIMENSIONLESS


def roots(g: Graph) -> list:
    """Trees nothing else contains, plus every derivative and every defined
    symbol — what a report is about. The last of those is where a process rate
    is checked: its declared unit has to be what its expression computes."""
    contained = (set(g.objects(None, WF.operand)) | set(g.objects(None, WF.condition))
                 | set(g.objects(None, WF.hasIntegrand)))
    tops = [e for e in g.subjects(RDF.type, WF.Expression) if e not in contained]
    defined = [s for s in g.subjects(RDF.type, WF.DerivedSymbol)
               if g.value(s, WF.definedBy) is not None]
    return sorted(set(tops) | set(g.subjects(RDF.type, WF.TimeDerivative)) | set(defined),
                  key=str)


def indices(g: Graph) -> list:
    """Every performance index, composite and ratio ones last: they read other indices."""
    return sorted(set(g.subjects(RDF.type, WF.PerformanceIndex))
                  | set(g.subjects(RDF.type, WF.CompositeIndex))
                  | set(g.subjects(RDF.type, WF.RatioIndex)),
                  key=lambda i: ((i, RDF.type, WF.CompositeIndex) in g,
                                 (i, RDF.type, WF.RatioIndex) in g, str(i)))


def _integer(g: Graph, node, predicate, default: int = 0) -> int:
    value = g.value(node, predicate)
    return default if value is None else int(str(value))


def index_dimension(g: Graph, index) -> Dim:
    """What an index's number is in: its integrand, put through its statistic."""
    if (index, RDF.type, WF.CompositeIndex) in g:
        terms = list(g.objects(index, WF.hasTerm))
        if not terms:
            raise Failure(index, f"{_short(index)} is composite and states no terms")
        dims = []
        for term in terms:
            of = g.value(term, WF.termIndex)
            weight = g.value(term, WF.termWeight)
            if of is None or weight is None:
                raise Failure(index, f"a term of {_short(index)} is incomplete")
            dims.append(index_dimension(g, of) + leaf_dimension(g, weight))
        return _same(index, dims, "sums")

    if (index, RDF.type, WF.DesignIndex) in g:
        defined = g.value(index, WF.definedBy)
        if defined is None:
            raise Failure(index, f"{_short(index)} is a design index and states no expression")
        return dimension(g, defined)

    if (index, RDF.type, WF.RatioIndex) in g:
        top, bottom = g.value(index, WF.numeratorIndex), g.value(index, WF.denominatorIndex)
        if top is None or bottom is None:
            raise Failure(index, f"{_short(index)} is a ratio and states no numerator "
                                 "or no denominator")
        return index_dimension(g, top) - index_dimension(g, bottom)

    integrand = g.value(index, WF.hasIntegrand)
    if integrand is None:
        raise Failure(index, f"{_short(index)} states no integrand")
    statistic = g.value(index, WF.hasStatistic)
    if statistic is None:
        raise Failure(index, f"{_short(index)} states no statistic")
    signal = dimension(g, integrand)
    transform = g.value(index, WF.hasSampleTransform)
    if transform is not None:
        signal = signal + Dim({"T": _integer(g, transform, WF.transformTimeExponent)})
    return (signal.scaled(_integer(g, statistic, WF.statisticValueExponent, 1))
            + Dim({"T": _integer(g, statistic, WF.statisticTimeExponent)}))


def check(g: Graph) -> tuple[list[str], list[str], list[str]]:
    passed, failed, deferred = [], [], []
    for root in roots(g):
        label = g.value(root, RDFS.label) or _short(root)
        try:
            defined = g.value(root, WF.definedBy)
            if defined is not None:
                left, right = dimension(g, root), dimension(g, defined)
                if left != right:
                    raise Failure(root, f"{_short(root)} is {left} but its right-hand side is {right}")
                passed.append(f"{label} — both sides {left}")
            elif (root, RDF.type, WF.TimeDerivative) in g:
                raise Failure(root, f"{_short(root)} is defined by no expression")
            else:
                passed.append(f"{label} — {dimension(g, root)}")
        except Failure as f:
            failed.append(f"{label} — {f.message}")
        except PerBinding as p:
            deferred.append(f"{label} — reads {_short(p.symbol)}, whose unit a binding sets")

    for index in indices(g):
        label = g.value(index, RDFS.label) or _short(index)
        try:
            computed = index_dimension(g, index)
            declared = leaf_dimension(g, index)
            if computed != declared:
                raise Failure(index, f"{_short(index)} reports {declared} "
                                     f"but its recipe computes {computed}")
            passed.append(f"{label} — reports {declared}")
        except Failure as f:
            failed.append(f"{label} — {f.message}")
        except PerBinding as p:
            deferred.append(f"{label} — reads {_short(p.symbol)}, whose unit a binding sets")
    return passed, failed, deferred


def main(argv: list[str]) -> int:
    paths = [Path(a) for a in argv[1:]]
    if not paths:
        print("usage: dimcheck.py <ttl> [<ttl> ...]", file=sys.stderr)
        return 2
    passed, failed, deferred = check(load(paths))

    print("\n## Dimensional check\n")
    for line in passed:
        print(f"- PASS  {line}")
    for line in failed:
        print(f"- FAIL  {line}")
    for line in deferred:
        print(f"- PER BINDING  {line}")
    if not passed and not failed:
        print("- no expression trees found")
    print(f"\n{len(passed)} sound, {len(failed)} unsound, {len(deferred)} checked per binding.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
