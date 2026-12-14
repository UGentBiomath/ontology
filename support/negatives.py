#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib>=7", "pyshacl>=0.40", "owlrl>=7"]
# ///
"""Negative SHACL harness: prove each shape still rejects what it claims to.

support/audit.py requires its graph to conform, so no committed ABox can trip a
shape, and a shape whose SPARQL silently stops matching passes every gate
forever. This pass runs the mirror image: one fixture per shape, each a graph
built to violate exactly that shape, checked to see the shape actually fire.

A fixture is ontology/tests/violations/<ShapeName>.ttl. The filename is the
assertion — the fixture passes when the validation report carries a result whose
sh:sourceShape is wf:<ShapeName>, or an anonymous property shape that one carries,
since a property constraint is blamed on the property shape rather than its owner. Other shapes may fire too; a mutation often
trips two, and demanding exclusivity would make most fixtures unwritable.

Each fixture is validated alone on the ontology + shapes closure, never merged
with ontology/tests/instances*.ttl, so it stays meaningful when those move. The
passes mirror audit.py's — OWL-RL, then sh:rule in place, then validate — so a
shape fires here for the same reason it would fire on production data.

Usage:
    uv run negatives.py --ontology ont.ttl ... --shapes shapes.ttl ... \
                        --violations ontology/tests/violations/ [--enforce-pairing]

--enforce-pairing fails the run when a shape that carries a constraint has no
fixture. Shapes whose only content is sh:rule are exempt: a rule derives triples
rather than rejecting data, and a competency question can already ask whether
the derived triple arrived.
"""
from __future__ import annotations

import argparse
import json
import multiprocessing
import sys
from pathlib import Path

import pyshacl
import reason
from pyshacl.graph_abstraction import DataGraph
from rdflib import BNode, Graph, RDF, RDFS, URIRef
from rdflib.namespace import SH

WF = "https://ugentbiomath.github.io/WaterFRAME/ontology#"

# Predicates that describe a shape without constraining anything, so a shape
# carrying only these has nothing a fixture could violate.
NON_CONSTRAINING = {
    RDF.type, RDFS.label, RDFS.comment, RDFS.seeAlso,
    SH.targetClass, SH.targetNode, SH.targetSubjectsOf, SH.targetObjectsOf,
    SH.rule, SH.order, SH.deactivated, SH.severity, SH.message, SH.name, SH.description,
    URIRef("http://purl.obolibrary.org/obo/IAO_0000115"),
}


def load(paths: list[Path]) -> Graph:
    g = Graph()
    for p in paths:
        g.parse(p, format="turtle")
    return g


def constraint_bearing(shapes: Graph) -> set[URIRef]:
    """Named node shapes that reject something, as opposed to deriving it."""
    out = set()
    for s in shapes.subjects(RDF.type, SH.NodeShape):
        if not isinstance(s, URIRef):
            continue
        if set(shapes.predicates(s)) - NON_CONSTRAINING:
            out.add(s)
    return out


def fired_shapes(report: Graph, shapes: Graph) -> set:
    """The shapes the report blames, each resolved to its named owner.

    A violation of `sh:property [ ... ]` names the anonymous property shape, not
    the node shape carrying it, so a fixture for such a shape would look as
    though nothing fired. Walking the containment predicates back to a named
    shape says which shape it belongs to.
    """
    out = set()
    for shape in report.objects(None, SH.sourceShape):
        seen = set()
        while isinstance(shape, BNode) and shape not in seen:
            seen.add(shape)
            shape = next(
                (s for pred in (SH.property, SH.node, SH.qualifiedValueShape)
                   for s in shapes.subjects(pred, shape)), shape)
        out.add(shape)
    return out


_BASE: Graph | None = None    # the ontology closure forked workers inherit
_SHAPES: Graph | None = None


def check(fixture: Path) -> tuple[bool, str]:
    """Run one fixture in a worker forked from the process holding the base.

    Each worker runs one fixture and exits, so it can extend the inherited
    ontology closure in place without another fixture ever seeing its triples.
    """
    want = URIRef(WF + fixture.stem)
    g, shapes = _BASE, _SHAPES

    # The closure covers the ontology *and* the fixture: the fixture's own
    # triples have to feed OWL-RL, or a shape targeting an entailed class can
    # never fire. The ontology part is closed once, before the fork; only what
    # the fixture adds is derived here.
    g.parse(fixture, format="turtle")
    reason.close(g)

    pyshacl.RuleExpandRunner(
        DataGraph.from_rdflib_graph(g), shacl_graph=shapes,
        options={"inplace": True, "advanced": True}).run()
    _, report, _ = pyshacl.validate(
        g, shacl_graph=shapes, inference="none", advanced=True, inplace=True)

    # pyshacl hands back the exception instead of a report graph when a shape
    # is malformed, so no shape ran and no fixture can fire.
    if not isinstance(report, Graph):
        return False, "validation aborted before any shape ran"

    fired = fired_shapes(report, shapes)
    if want in fired:
        others = len(fired) - 1
        return True, f"fires{f' (+{others} other)' if others else ''}"
    if not fired:
        return False, "graph conforms — the shape did not fire"
    names = ", ".join(sorted(str(s).replace(WF, "wf:") for s in fired))
    return False, f"shape did not fire; fired instead: {names}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ontology", type=Path, nargs="+", required=True)
    ap.add_argument("--shapes", type=Path, nargs="+", required=True)
    ap.add_argument("--violations", type=Path, required=True)
    ap.add_argument("--enforce-pairing", action="store_true")
    a = ap.parse_args()

    global _BASE, _SHAPES
    shapes = _SHAPES = load(a.shapes)
    fixtures = sorted(a.violations.glob("*.ttl"))

    # A verdict is a function of the ontology, the shapes and the fixture, so
    # one whose inputs are unchanged is reused rather than re-derived.
    inputs = list(a.ontology) + sorted(a.shapes)
    keys = {f: reason.CACHE / f"negative-{reason.digest(inputs + [f])}.json"
            for f in fixtures}
    verdicts = {f: tuple(json.loads(k.read_text()))
                for f, k in keys.items() if k.exists()}
    todo = [f for f in fixtures if f not in verdicts]

    # One fixture is one independent closure + validation, so they run as
    # separate processes rather than one after another. The pool forks, so
    # every worker inherits the ontology closure instead of reloading it.
    if todo:
        _BASE = reason.closure(a.ontology)
        with multiprocessing.get_context("fork").Pool(maxtasksperchild=1) as pool:
            for f, verdict in zip(todo, pool.map(check, todo, chunksize=1)):
                verdicts[f] = verdict
                keys[f].write_text(json.dumps(verdict))
    rows = [verdicts[f] for f in fixtures]

    covered = {URIRef(WF + f.stem) for f in fixtures}
    uncovered = sorted(constraint_bearing(shapes) - covered)

    print("\n## Negative SHACL Checks\n")
    print("Each fixture is a graph built to violate the shape its filename names.\n")
    print("| Fixture | Shape fires? | Detail |")
    print("|---|---|---|")
    for f, (ok, detail) in zip(fixtures, rows):
        print(f"| `{f.name}` | {'✅' if ok else '❌'} | {detail} |")
    n_bearing = len(constraint_bearing(shapes))
    print(f"\n- Constraint-bearing shapes: **{n_bearing}**")
    print(f"- With a negative fixture: **{n_bearing - len(uncovered)}**")
    print(f"- Without one: **{len(uncovered)}**"
          f"{' (enforced)' if a.enforce_pairing else ' (not yet enforced)'}")
    if uncovered:
        print("\n<details><summary>Shapes with no negative fixture</summary>\n")
        for s in uncovered:
            print(f"- `{str(s).replace(WF, 'wf:')}`")
        print("\n</details>")

    failed = [f.name for f, (ok, _) in zip(fixtures, rows) if not ok]
    if failed:
        print(f"\nFAIL: {len(failed)} fixture(s) did not trip their shape: "
              f"{', '.join(failed)}", file=sys.stderr)
    if a.enforce_pairing and uncovered:
        print(f"\nFAIL: {len(uncovered)} constraint-bearing shape(s) have no "
              f"negative fixture.", file=sys.stderr)
    return 1 if failed or (a.enforce_pairing and uncovered) else 0


if __name__ == "__main__":
    sys.exit(main())
