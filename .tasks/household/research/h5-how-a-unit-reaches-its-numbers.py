# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib", "owlrl"]
# ///
"""Can a reasoner get from a real unit to the removal numbers published for its kind?

Four candidate links, one graph, one query each. Only entailed triples count:
the query is run on the materialised graph and asks the unit directly.
"""
import rdflib, owlrl

TTL = """
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix wf: <http://x#> .

wf:ProcessUnit a owl:Class .
wf:Clarifier a owl:Class ; rdfs:subClassOf wf:ProcessUnit .
wf:SecondaryClarifier a owl:Class ; rdfs:subClassOf wf:Clarifier .
wf:Screen a owl:Class ; rdfs:subClassOf wf:ProcessUnit .

wf:clarifierDefaults a owl:NamedIndividual .
wf:screenDefaults a owl:NamedIndividual .

wf:defaultsFrom a owl:ObjectProperty .
wf:holdsForKind a owl:AnnotationProperty .
wf:holdsForKindObj a owl:ObjectProperty .
wf:hasFunction a owl:ObjectProperty .
wf:solidsRemoval a owl:NamedIndividual .

# (a) documentation-only link, set -> kind
wf:clarifierDefaults wf:holdsForKind wf:Clarifier .

# (b) punned: kind doubles as a thing, set -> kind
wf:Clarifier a owl:NamedIndividual .
wf:clarifierDefaults wf:holdsForKindObj wf:Clarifier .

# (c) via the treatment job
wf:Clarifier rdfs:subClassOf [ a owl:Restriction ;
    owl:onProperty wf:hasFunction ; owl:hasValue wf:solidsRemoval ] .
wf:Screen rdfs:subClassOf [ a owl:Restriction ;
    owl:onProperty wf:hasFunction ; owl:hasValue wf:solidsRemoval ] .

# (d) reversed: the kind points at its numbers, as a hasValue restriction
wf:Clarifier rdfs:subClassOf [ a owl:Restriction ;
    owl:onProperty wf:defaultsFrom ; owl:hasValue wf:clarifierDefaults ] .
wf:Screen rdfs:subClassOf [ a owl:Restriction ;
    owl:onProperty wf:defaultsFrom ; owl:hasValue wf:screenDefaults ] .

# the plant: one plain clarifier, one secondary clarifier, one screen
wf:tank1 a wf:Clarifier .
wf:tank2 a wf:SecondaryClarifier .
wf:bar1  a wf:Screen .
"""

g = rdflib.Graph().parse(data=TTL, format="turtle")
before = len(g)
owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
print(f"triples {before} -> {len(g)} after OWL-RL\n")

Q = {
 "(a) doc-only  : unit -> its numbers, no query-time class hop":
   "SELECT ?u ?d WHERE { ?u wf:defaultsFrom|wf:holdsForKindObj ?d }",
 "(a') doc-only : reachable only by joining through rdf:type":
   "SELECT ?u ?d WHERE { ?u a ?k . ?d wf:holdsForKind ?k }",
 "(b) punned    : reachable only by joining through rdf:type":
   "SELECT ?u ?d WHERE { ?u a ?k . ?d wf:holdsForKindObj ?k }",
 "(c) by job    : units sharing a treatment job":
   "SELECT ?u ?f WHERE { ?u wf:hasFunction ?f }",
 "(d) reversed  : ENTAILED straight off the unit":
   "SELECT ?u ?d WHERE { ?u wf:defaultsFrom ?d }",
}
ns = {"wf": rdflib.Namespace("http://x#")}
for label, q in Q.items():
    rows = sorted(f"{a.split('#')[1]} -> {b.split('#')[1]}"
                  for a, b in g.query(q, initNs=ns))
    print(f"{label}\n    {rows or 'NOTHING'}\n")
