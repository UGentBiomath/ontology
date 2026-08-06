#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib>=7.0"]
# ///
"""Continuity of WaterFRAME reaction networks.

A row of a stoichiometric matrix must conserve every reaction conservative: the
coefficients of the components it touches, each weighted by that component's
composition, sum to zero. This evaluates each row at its family's published
parameter values and reports the residual.

The arithmetic is over expressions, not numbers — a cell is -1/Y_H rather than
-1.4925 — so this cannot be a SHACL constraint. The structure it relies on is
checked in ontology/shapes/reaction-shapes.ttl.

The residual is compared against a tolerance rather than zero, because a
published matrix is printed rounded. ASM1's 2.86 g COD/g N stands for 40/14, so
its anoxic rows close to about a twentieth of a percent and not to machine
precision. Authoring the exact ratio instead would close the balance and move
the model away from every implementation the results are compared against.
"""

from __future__ import annotations

import sys
from pathlib import Path

from rdflib import Graph, Namespace, RDF
from rdflib.namespace import RDFS

WF = Namespace("https://ugentbiomath.github.io/WaterFRAME/ontology#")

# Relative to the row's largest term. A published matrix's rounding is the floor
# on what an authored one can close to.
TOLERANCE = 0.005


class Failure(Exception):
    pass


def _short(node) -> str:
    return str(node).rsplit("#", 1)[-1]


def label(g: Graph, node) -> str:
    return str(g.value(node, RDFS.label) or _short(node))


def parameter_value(g: Graph, symbol) -> float:
    """The number a family's published defaults supply for a symbol.

    Continuity is a property of the published matrix, so it is checked at the
    family's own values. An instance calibration or a run override changes what
    the matrix evaluates to, never whether it balances.
    """
    for value in g.subjects(WF.forSymbol, symbol):
        for parameter_set in g.subjects(WF.hasParameterValue, value):
            if (parameter_set, RDF.type, WF.FamilyDefaultSet) in g:
                number = g.value(value, WF.numericValue)
                if number is not None:
                    return float(str(number))
    raise Failure(f"{_short(symbol)} has no value in any family default set")


def evaluate(g: Graph, node, seen: frozenset = frozenset()) -> float:
    """Bottom-up value of an expression, a symbol, or a literal."""
    if node in seen:
        raise Failure(f"{_short(node)} contains itself")
    seen = seen | {node}

    operator = g.value(node, WF.hasOperator)
    if operator is None:
        number = g.value(node, WF.numericValue)
        if number is not None:
            return float(str(number))
        return parameter_value(g, node)

    left, right = g.value(node, WF.leftOperand), g.value(node, WF.rightOperand)
    if left is not None or right is not None:
        terms = [evaluate(g, x, seen) for x in (left, right) if x is not None]
    else:
        terms = [evaluate(g, x, seen) for x in g.objects(node, WF.operand)]
    if not terms:
        raise Failure(f"{_short(node)} states an operator and no operands")

    if operator == WF.Addition:
        return sum(terms)
    if operator == WF.Subtraction:
        return terms[0] - terms[1]
    if operator == WF.Multiplication:
        product = 1.0
        for term in terms:
            product *= term
        return product
    if operator == WF.Division:
        return terms[0] / terms[1]
    if operator == WF.Minimum:
        return min(terms)
    if operator == WF.Maximum:
        return max(terms)
    raise Failure(f"{_short(node)} uses {_short(operator)}, which a matrix cell may not")


def composition(g: Graph, symbol, conservative):
    """How much of one conservative a unit of one component carries, or None."""
    for coefficient in g.objects(symbol, WF.hasCompositionCoefficient):
        if (coefficient, WF.forConservative, conservative) not in g:
            continue
        number = g.value(coefficient, WF.numericValue)
        if number is not None:
            return float(str(number))
        defined = g.value(coefficient, WF.definedBy)
        if defined is not None:
            return evaluate(g, defined)
        raise Failure(f"composition of {_short(symbol)} over {_short(conservative)} states no value")
    return None


def check_row(g: Graph, process) -> tuple[list[str], list[str]]:
    passed, failed = [], []
    cells = list(g.objects(process, WF.hasStoichiometricCoefficient))
    conservatives = sorted(g.subjects(RDF.type, WF.ReactionConservative), key=str)

    for conservative in conservatives:
        terms = []
        for cell in cells:
            component = g.value(cell, WF.forComponent)
            defined = g.value(cell, WF.definedBy)
            if component is None or defined is None:
                raise Failure(f"{_short(cell)} states no component or no definition")
            share = composition(g, component, conservative)
            if share is None:
                continue
            terms.append(evaluate(g, defined) * share)
        if not terms:
            continue

        residual = sum(terms)
        scale = max(abs(t) for t in terms) or 1.0
        line = f"{label(g, process)} over {_short(conservative)} — residual {residual:+.2e}, {abs(residual) / scale:.3%} of largest term"
        (passed if abs(residual) <= TOLERANCE * scale else failed).append(line)
    return passed, failed


def check(g: Graph) -> tuple[list[str], list[str]]:
    passed, failed = [], []
    for process in sorted(g.subjects(RDF.type, WF.ProcessDeclaration), key=str):
        try:
            row_passed, row_failed = check_row(g, process)
            passed += row_passed
            failed += row_failed
        except Failure as f:
            failed.append(f"{label(g, process)} — {f}")
    return passed, failed


def main(argv: list[str]) -> int:
    paths = [Path(a) for a in argv[1:]]
    if not paths:
        print("usage: continuity.py <ttl> [<ttl> ...]", file=sys.stderr)
        return 2
    g = Graph()
    for path in paths:
        g.parse(path, format="turtle")
    passed, failed = check(g)

    print("\n## Continuity check\n")
    for line in passed:
        print(f"- PASS  {line}")
    for line in failed:
        print(f"- FAIL  {line}")
    if not passed and not failed:
        print("- no reaction networks found")
    print(f"\n{len(passed)} balanced, {len(failed)} unbalanced.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
