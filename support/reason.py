"""Shared OWL-RL materialisation for the audit harnesses.

Two departures from a plain ``owlrl.DeductiveClosure(OWLRL_Semantics)``:

1. **eq-ref is not applied.** The rule asserts ``x owl:sameAs x`` for the
   subject, predicate and object of every triple. WaterFRAME asserts no
   ``owl:sameAs`` and reads none, so its only effects are a tenth of the graph
   in reflexive identity statements and the type assertions eq-rep then copies
   across them. Identity is still closed over any ``owl:sameAs`` that a
   functional property or a cardinality axiom derives.

2. **The materialised graph is cached on disk**, keyed by the content of the
   files it was built from. A run that changes only a competency question or a
   shape reloads the closure instead of re-deriving it.

The cache is N-Triples plus a sidecar of prefix bindings. Turtle inlines blank
nodes and a graph with shared blank nodes does not survive that round trip;
N-Triples carries no prefixes, and pyshacl expands a ``sh:SPARQLTarget``
against the data graph's namespace manager, so the bindings travel beside it.
"""
from __future__ import annotations

import hashlib
import re
from functools import lru_cache
from pathlib import Path

import owlrl
from owlrl.OWLRL import OWLRL_Semantics
from rdflib import BNode, Graph, Literal, OWL, URIRef
from rdflib.plugins.sparql import processor as _processor

CACHE = Path(__file__).resolve().parent.parent / ".cache"


@lru_cache(maxsize=None)
def _prepared(text: str, base, namespaces: tuple):
    return _processor.translateQuery(_processor.parseQuery(text), base, dict(namespaces))


def _query(self, strOrQuery, initBindings=None, initNs=None, base=None, DEBUG=False):
    """rdflib's SPARQL entry point, parsing each query text once per process.

    pyshacl hands every SPARQL constraint to rdflib as text, once per focus
    node, and rdflib parses and translates it every time: most of a SHACL run
    was pyparsing re-reading the same few queries. A translated query is what
    ``prepareQuery`` returns for reuse, so evaluating one again is safe.
    """
    if isinstance(strOrQuery, str):
        strOrQuery = _prepared(strOrQuery, base,
                               tuple(sorted((k, str(v)) for k, v in (initNs or {}).items())))
    return _processor.evalQuery(self.graph, strOrQuery, initBindings, base)


# ponytail: patches rdflib 7.x SPARQLProcessor.query; drop if rdflib or pyshacl
# start caching prepared queries themselves.
_processor.SPARQLProcessor.query = _query


class NoSelfSameAs(OWLRL_Semantics):
    """OWL-RL semantics with rule eq-ref suppressed."""

    def _equality(self, triple, cycle_num):
        if triple[1] == OWL.sameAs:
            super()._equality(triple, cycle_num)


def digest(paths) -> str:
    """A key over the content of `paths`, in the order given."""
    h = hashlib.sha256()
    for p in paths:
        h.update(Path(p).read_bytes())
    return h.hexdigest()[:16]


def parse_all(paths) -> Graph:
    g = Graph()
    for p in paths:
        g.parse(p, format="turtle")
    return g


def close(g: Graph) -> Graph:
    """Materialise OWL-RL over `g` in place and return it.

    OWL-RL is monotone, so closing an already-closed graph plus new triples
    gives the closure of the union. Adding a small graph to a large closed one
    reaches the fixpoint in the few rule cycles the addition triggers, where
    deriving the union from scratch takes them all.
    """
    owlrl.DeductiveClosure(NoSelfSameAs).expand(g)
    # owlrl's datatype pass types literals, which puts a literal in subject
    # position. That is not RDF, nothing reads it, and it does not serialise.
    for triple in [t for t in g if not isinstance(t[0], (URIRef, BNode))]:
        g.remove(triple)
    return g


ERROR = URIRef("http://www.daml.org/2002/03/agents/agent-ont#error")
_LEXICAL = re.compile(r"Lexical value of the literal '(.*)' does not match its datatype \((.+)\)$", re.S)


def inconsistencies(g: Graph) -> list[str]:
    """The OWL-RL clashes owlrl found while closing `g`, one message each.

    owlrl does not raise on a clash (a disjointness violation, an individual
    typed owl:Nothing, ...): it writes `[] errns:error "message"` into the graph
    and carries on deriving. Its lexical check on xsd:double and xsd:float also
    rejects valid forms ("0.0", "INF") because it demands a nonzero finite
    magnitude, so a literal rdflib itself reads as well-typed is not a clash.
    """
    out = []
    for msg in g.objects(None, ERROR):
        m = _LEXICAL.match(str(msg))
        if m and not Literal(m.group(1), datatype=URIRef(m.group(2))).ill_typed:
            continue
        out.append(str(msg))
    return sorted(out)


def closure(paths, cache_dir: Path | None = None) -> Graph:
    """Parse `paths`, materialise OWL-RL over them, and return the graph."""
    paths = [Path(p) for p in paths]
    cache_dir = Path(cache_dir) if cache_dir else CACHE
    stem = cache_dir / f"closure-{digest(paths)}"
    nt, ns = Path(f"{stem}.nt"), Path(f"{stem}.ns")

    if nt.exists() and ns.exists():
        g = Graph()
        g.parse(nt, format="nt")
        for line in ns.read_text().splitlines():
            prefix, _, uri = line.partition("\t")
            g.bind(prefix, uri)
        return g

    g = close(parse_all(paths))

    # Written under temporary names and renamed, so an interrupted run leaves
    # no half-written cache entry for the next one to read.
    cache_dir.mkdir(parents=True, exist_ok=True)
    tmp_nt, tmp_ns = Path(f"{nt}.tmp"), Path(f"{ns}.tmp")
    g.serialize(tmp_nt, format="nt", encoding="utf-8")
    tmp_ns.write_text("".join(f"{p}\t{u}\n" for p, u in g.namespaces()))
    tmp_nt.replace(nt)
    tmp_ns.replace(ns)
    return g
