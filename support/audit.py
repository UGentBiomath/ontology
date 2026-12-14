#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib>=7", "pyshacl>=0.40", "owlrl>=7"]
# ///
"""Ontology audit harness: load Turtle, materialize OWL-RL inferences, apply
SHACL rules, run SHACL validation, run SPARQL competency questions, and emit a
markdown audit report.

Four explicit passes over ONE graph, in this order:

    1. load + reason   — parse every module and ABox, materialize OWL-RL,
                         and fail on any clash it derives (e.g. disjointness)
    2. derive          — apply sh:rule (SHACL-AF) IN PLACE
    3. validate        — check sh:sparql / core constraints
    4. answer          — run the .rq competency questions

Split rather than a single pyshacl.validate(advanced=True) call: that call runs
the rules but discards their output, so a rule's derived triples never reach
the competency questions unless the derive step runs separately and in place.
Splitting also means the shapes validate against the same graph the
competency questions see, rather than against a pre-derivation graph.

Usage:
    uv run audit.py --ontology ont.ttl --data data.ttl --shapes shapes.ttl \
                    --queries queries/ [--no-infer] [-o report.md]
    uv run audit.py --demo        # self-check on an embedded tiny ontology

Competency-question files (*.rq) carry their own assertion in header comments:
    # cq: "Which category does a product belong to?"
    # expect: rows >= 1        # or: ask true | ask false | rows == 3 | rows > 0
"""
from __future__ import annotations

import argparse
import json
import multiprocessing
import operator
import re
import sys
import tempfile
from pathlib import Path

import pyshacl
import reason
from pyshacl.graph_abstraction import DataGraph
from rdflib import RDF, Graph
from rdflib.namespace import SH

# ponytail: OWL-RL only. Real OWL-DL consistency/classification (unsatisfiable
# classes, subsumption) needs a DL reasoner (owlready2 + HermiT/Pellet, Java).
# Add a --dl path only when a domain actually needs it.

_OPS = {">=": operator.ge, "<=": operator.le, "==": operator.eq,
        ">": operator.gt, "<": operator.lt, "!=": operator.ne}


def load_graph(paths: list[Path], infer: bool) -> Graph:
    return reason.closure(paths) if infer else reason.parse_all(paths)


def cached_shacl(g: Graph, sg: Graph, key: str):
    """Validate `g` against `sg`, reusing the verdict of an identical run.

    The rules pass runs on every invocation, so the graph reaching validation
    is a function of the closure and the shapes alone: keying on both is enough
    to reuse a verdict. Validation is the slowest step in the gate by an order
    of magnitude, and most runs change neither input.
    """
    path = reason.CACHE / f"shacl-{key}.json"
    if path.exists():
        c = json.loads(path.read_text())
        return c["ok"], c["ran"], c["text"], True

    ok, report, text = pyshacl.validate(
        g, shacl_graph=sg, inference="none", advanced=True, inplace=True)
    # pyshacl swallows a malformed shape -- an unsupported SPARQL clause, a
    # broken constraint -- and returns the exception in place of a report
    # graph, having stopped before the first shape ran. Every other shape then
    # silently stops being checked, so this is a harness failure in its own
    # right rather than a conformance result.
    ran = isinstance(report, Graph)
    ok = ok and ran
    reason.CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"ok": ok, "ran": ran, "text": str(text)}))
    return ok, ran, str(text), False


def parse_cq(text: str) -> tuple[str, str, str]:
    """Return (question, expect-clause, query-body) from a .rq file."""
    q = re.search(r"#\s*cq:\s*(.+)", text)
    e = re.search(r"#\s*expect:\s*(.+)", text)
    question = q.group(1).strip().strip('"') if q else "(no cq: header)"
    expect = e.group(1).strip() if e else "rows >= 1"
    return question, expect, text


def check_expect(graph: Graph, query: str, expect: str) -> tuple[bool, str]:
    result = graph.query(query)
    if result.type == "ASK":
        got = bool(result.askAnswer)
        want = expect.lower().split()[-1] == "true"
        return got == want, f"ASK returned {got}"
    # SELECT / CONSTRUCT -> count rows
    n = len(list(result))
    m = re.match(r"rows\s*(>=|<=|==|>|<|!=)\s*(\d+)", expect)
    if not m:
        return False, f"unparseable expect clause: {expect!r}"
    ok = _OPS[m.group(1)](n, int(m.group(2)))
    return ok, f"{n} rows (want {expect})"


_GRAPH: Graph | None = None  # the graph forked CQ workers inherit


def _run_cq(rq: Path) -> dict:
    question, expect, body = parse_cq(rq.read_text())
    try:
        ok, detail = check_expect(_GRAPH, body, expect)
    except Exception as exc:  # a broken query is a failed CQ, not a crash
        ok, detail = False, f"query error: {exc}"
    return {"file": rq.name, "q": question, "ok": ok, "detail": detail}


def run_cqs(graph: Graph, queries_dir: Path) -> list[dict]:
    """Each CQ in its own worker. The workers are forked, so they share the
    materialised graph rather than reloading it; ``map`` keeps file order."""
    global _GRAPH
    _GRAPH = graph
    rqs = sorted(queries_dir.glob("*.rq"))
    # ponytail: fork, not spawn — spawn would reload the closure per worker.
    with multiprocessing.get_context("fork").Pool() as pool:
        return pool.map(_run_cq, rqs, chunksize=1)


# --- Ontology quality checks (SPARQL smells, OOPS!-style) -------------------
# Exclude W3C built-in vocabulary (owl:Thing etc. get injected by inference).
_LOCAL = 'FILTER(!STRSTARTS(STR(?%s), "http://www.w3.org/"))'
QUALITY = {
    "Classes with no rdfs:label": f"""
        SELECT ?c WHERE {{
          {{ ?c a owl:Class }} UNION {{ ?c a rdfs:Class }}
          FILTER NOT EXISTS {{ ?c rdfs:label ?l }}
          FILTER(isIRI(?c)) {_LOCAL % 'c'} }}""",
    "Properties with no rdfs:domain": f"""
        SELECT ?p WHERE {{
          {{ ?p a owl:ObjectProperty }} UNION {{ ?p a owl:DatatypeProperty }}
          FILTER NOT EXISTS {{ ?p rdfs:domain ?d }}
          FILTER(isIRI(?p)) {_LOCAL % 'p'} }}""",
    "Properties with no rdfs:range": f"""
        SELECT ?p WHERE {{
          {{ ?p a owl:ObjectProperty }} UNION {{ ?p a owl:DatatypeProperty }}
          FILTER NOT EXISTS {{ ?p rdfs:range ?r }}
          FILTER(isIRI(?p)) {_LOCAL % 'p'} }}""",
    "Orphan classes (no super/sub, no instances)": f"""
        SELECT ?c WHERE {{
          ?c a owl:Class . FILTER(isIRI(?c)) {_LOCAL % 'c'}
          FILTER NOT EXISTS {{ ?c rdfs:subClassOf ?s . FILTER(isIRI(?s)) }}
          FILTER NOT EXISTS {{ ?x rdfs:subClassOf ?c }}
          FILTER NOT EXISTS {{ ?i a ?c }} }}""",
}
PREFIXES = """
PREFIX owl: <http://www.w3.org/2002/07/owl#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
"""


def run_quality(graph: Graph) -> dict[str, list[str]]:
    findings = {}
    for label, q in QUALITY.items():
        rows = [str(r[0]) for r in graph.query(PREFIXES + q)]
        if rows:
            findings[label] = sorted(rows)
    return findings


def build_report(shacl_ok: bool, shacl_ran: bool, shacl_text: str,
                 cqs: list[dict], quality: dict, n_triples: int,
                 n_derived: int = 0, n_shapes: int | None = None,
                 shacl_cached: bool = False, clashes: list[str] = ()) -> str:
    L = ["# Ontology Audit\n"]
    passed = sum(c["ok"] for c in cqs)
    L.append(f"- Triples (post-inference): **{n_triples}**")
    # Reported because a rule that derives nothing looks exactly like success.
    L.append(f"- Triples derived by SHACL rules: **{n_derived}**")
    if n_shapes is not None:
        L.append(f"- Node shapes loaded: **{n_shapes}**")
    # A run that aborted checked nothing, which is not the same as a run that
    # checked everything and found violations.
    status = "PASS" if shacl_ok else ("FAIL" if shacl_ran else "DID NOT RUN")
    seen = " (verdict reused — same closure, same shapes)" if shacl_cached else ""
    L.append(f"- OWL-RL consistency: **{'FAIL' if clashes else 'PASS'}**"
             + (f" ({len(clashes)} clashes)" if clashes else ""))
    L.append(f"- SHACL conformance: **{status}**{seen}")
    L.append(f"- Competency questions: **{passed}/{len(cqs)} passed**")
    L.append(f"- Quality smells: **{sum(len(v) for v in quality.values())}**\n")

    L.append("## Competency Questions\n")
    for c in cqs:
        mark = "✅" if c["ok"] else "❌"
        L.append(f"- {mark} `{c['file']}` — {c['q']}  \n  _{c['detail']}_")

    if clashes:
        L.append("\n## OWL-RL Clashes\n")
        L.extend(f"- {c}" for c in clashes)

    L.append("\n## SHACL Validation\n")
    if shacl_ok:
        L.append("Conforms.\n")
    else:
        if not shacl_ran:
            L.append("No shape was checked — nothing below was validated.\n")
        L.append(f"```\n{shacl_text.strip()}\n```\n")

    L.append("## Quality Smells\n")
    if not quality:
        L.append("None found.\n")
    for label, items in quality.items():
        L.append(f"**{label}** ({len(items)})")
        L.extend(f"  - {i}" for i in items)
    return "\n".join(L)


def _as_list(x) -> list:
    if x is None:
        return []
    return list(x) if isinstance(x, (list, tuple)) else [x]


def audit(ontology, data, shapes, queries, infer, out) -> bool:
    # ontology/data may each be a single path or a list (multiple modules + ABoxes)
    graphs = _as_list(ontology) + _as_list(data)

    # 1. load + reason
    g = load_graph(graphs, infer)
    # OWL-RL derives a contradiction rather than refusing it, so the closure of
    # an inconsistent ABox looks like any other: read the clashes out here,
    # before the rules and the shapes add triples that would hide the cause.
    clashes = reason.inconsistencies(g) if infer else []

    shacl_ok, shacl_ran, shacl_text, n_derived, n_shapes = True, True, "", 0, None
    cached = False
    if shapes:
        # shapes may be several files (one per module); merge them into one graph
        sg = load_graph(_as_list(shapes), infer=False)
        n_shapes = len(set(sg.subjects(RDF.type, SH.NodeShape)))

        # 2. derive — sh:rule, in place. RuleExpandRunner is pyshacl's rules-only
        # entry point; the alternative (validate(advanced=True)) applies the same
        # rules but throws the triples away unless inplace=True, and then you
        # cannot tell derivation from validation when either one misbehaves.
        before = len(g)
        pyshacl.RuleExpandRunner(
            DataGraph.from_rdflib_graph(g), shacl_graph=sg,
            options={"inplace": True, "advanced": True}).run()
        n_derived = len(g) - before

        # 3. validate — against the post-derivation graph, which is the graph the
        # competency questions below are about to read.
        # The key covers everything the verdict depends on: the files the
        # closure was built from, whether it was materialised at all, and the
        # shapes themselves.
        key = f"{reason.digest(graphs + _as_list(shapes))}-{int(bool(infer))}"
        shacl_ok, shacl_ran, shacl_text, cached = cached_shacl(g, sg, key)

        if not n_shapes:
            shacl_ok = shacl_ran = False
            shacl_text = "The shapes graph declares no node shape."

    # 4. answer
    cqs = run_cqs(g, queries) if queries else []
    quality = run_quality(g)
    report = build_report(shacl_ok, shacl_ran, shacl_text, cqs, quality,
                          len(g), n_derived, n_shapes, cached, clashes)

    if out:
        Path(out).write_text(report)
        print(f"Wrote {out}")
    else:
        print(report)
    return not clashes and shacl_ok and all(c["ok"] for c in cqs)


DEMO_ONT = """
@prefix : <http://ex/> . @prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
:Animal a owl:Class ; rdfs:label "Animal" .
:Dog a owl:Class ; rdfs:label "Dog" ; rdfs:subClassOf :Animal .
:parentOf a owl:ObjectProperty ; rdfs:label "parentOf" ;
  rdfs:domain :Animal ; rdfs:range :Animal ; owl:inverseOf :childOf .
:childOf a owl:ObjectProperty ; rdfs:label "childOf" ;
  rdfs:domain :Animal ; rdfs:range :Animal .
:rex a :Dog . :fido a :Dog . :rex :parentOf :fido .
"""
DEMO_SHAPES = """
@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix : <http://ex/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
:DogShape a sh:NodeShape ; sh:targetClass :Dog ;
  sh:property [ sh:path rdfs:label ; sh:maxCount 1 ] .

# A rule, not a constraint: derives :grandparentOf, which no OWL axiom in
# DEMO_ONT produces. cq02 can only pass if the derived triple survives into the
# competency-question pass -- which is the regression this demo exists to catch.
:GrandparentRule a sh:NodeShape ; sh:targetClass :Animal ;
  sh:rule [ a sh:SPARQLRule ;
    sh:prefixes : ;
    sh:construct \"\"\"
      PREFIX : <http://ex/>
      CONSTRUCT { $this :grandparentOf ?gc }
      WHERE { $this :parentOf/:parentOf ?gc }
    \"\"\" ] .

: a sh:NodeShape ;
  sh:declare [ sh:prefix "" ; sh:namespace "http://ex/"^^xsd:anyURI ] .
"""
DEMO_CQ = """# cq: "Is fido inferred to be an Animal?"
# expect: ask true
PREFIX : <http://ex/>
ASK { :fido a :Animal }
"""
DEMO_CQ_RULE = """# cq: "Did the SHACL rule's derived triple reach the competency questions?"
# expect: ask true
PREFIX : <http://ex/>
ASK { :rex :grandparentOf :pup }
"""


def run_demo() -> bool:
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        # :rex -> :fido -> :pup, so the grandparent rule has something to fire on.
        # The zero double is valid xsd but owlrl flags it; it must not fail the audit.
        (d / "ont.ttl").write_text(DEMO_ONT + "\n:pup a :Dog . :fido :parentOf :pup .\n"
                                   ':pup :weight "0.0"^^<http://www.w3.org/2001/XMLSchema#double> .\n')
        (d / "shapes.ttl").write_text(DEMO_SHAPES)
        qdir = d / "q"; qdir.mkdir()
        (qdir / "cq01.rq").write_text(DEMO_CQ)
        (qdir / "cq02.rq").write_text(DEMO_CQ_RULE)
        ok = audit(d / "ont.ttl", None, d / "shapes.ttl", qdir, True, None)
        # OWL-RL must have fired (childOf triple + fido a Animal), the SHACL rule
        # must have fired AND its output must have persisted, and both CQs passed.
        assert ok, "demo audit should pass"
        # A dog that is also a cat is a clash OWL-RL derives without complaint;
        # the audit must refuse it, not just record it.
        (d / "clash.ttl").write_text(
            "@prefix : <http://ex/> . @prefix owl: <http://www.w3.org/2002/07/owl#> .\n"
            ':Cat a owl:Class ; owl:disjointWith :Dog . :rex a :Cat .\n')
        assert not audit(d / "ont.ttl", d / "clash.ttl", d / "shapes.ttl", qdir, True, None), \
            "demo audit should fail on a disjointness clash"
        print("\n[demo] self-check OK")
        return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ontology", type=Path, nargs="+")
    ap.add_argument("--data", type=Path, nargs="+")
    ap.add_argument("--shapes", type=Path, nargs="+")
    ap.add_argument("--queries", type=Path)
    ap.add_argument("--no-infer", action="store_true")
    ap.add_argument("-o", "--out")
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    if a.demo:
        return 0 if run_demo() else 1
    if not (a.ontology or a.data):
        ap.error("need --ontology and/or --data (or --demo)")
    ok = audit(a.ontology, a.data, a.shapes, a.queries, not a.no_infer, a.out)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
