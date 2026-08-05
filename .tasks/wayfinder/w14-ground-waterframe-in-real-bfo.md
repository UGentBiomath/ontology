# Ground WaterFRAME in real BFO

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

WaterFRAME's BFO stubs are unfaithful, and the decision to fix them is already made —
during the [[w4-time-and-dynamics-domain]] grilling (2026-08-05, JD): vendor the real
BFO 2020 core and retire every hand-typed stub. This ticket is that migration. Nothing
left to decide; the fallout is what must be repaired, and the gates are the judge.

### Why

The stubs carry labels and the occasional transitivity, but no domains, ranges or
disjointness — so the ontology admits assertions BFO forbids. The w4 grilling designed
a forcing role borne by a time series before noticing: BFO's *bearer of* has domain
independent continuant (minus spatial region) and range specifically dependent
continuant, and an information artifact is no bearer at all. A stub that omits the
axiom is pretending to be BFO.

### Facts established (2026-08-05)

- `bfo-core.ttl` — BFO-ontology/BFO-2020, `21838-2/owl/bfo-core.ttl`, commit
  `9f0f663` (2025-09-12) — is **OWL 2 DL clean** (`robot validate-profile --profile DL`
  passes), 1014 triples, **CC-BY 4.0** declared in the file header.
- The canonical PURL `http://purl.obolibrary.org/obo/bfo/2020` is a 404; the only host
  is raw GitHub → **Tier-2 vendoring** under the import strategy (fragile host,
  self-hosted snapshot).
- A copy sits at `.tasks/wayfinder/assets/w14-bfo-core.ttl`; re-fetch from
  `https://raw.githubusercontent.com/BFO-ontology/BFO-2020/9f0f663052b082e92088a28e18ee266fb30e0f1b/21838-2/owl/bfo-core.ttl`
  if needed.

### The work

1. Vendor into `ontology/imports/bfo-core.ttl`; catalog entry in `catalog-v001.xml`;
   CC-BY attribution in `LICENSES.md` before the import, per the attribution rule.
2. Import it where the closure needs it — `core/system.ttl` is the seam everything else
   transitively imports, the same way the vendored PROV-O and FOAF extracts ride their
   bridge modules.
3. Delete every hand-typed BFO stub: the relation stubs in `core/system.ttl`,
   `core/process.ttl`, `domain/sewer.ttl`, `domain/treatment.ttl`
   (`BFO_0000050/051/054/056/057/132/196/197`), and the class stubs wherever a module
   declares one (`grep -rn "obo:BFO_.* a owl:Class" ontology/`). bfo-core carries the
   classes, labels, definitions and axioms — check what its labels say before reusing
   any stub's wording.
4. Run both gates. Real disjointness (independent continuant / SDC / GDC; quality /
   role / disposition) and real domains and ranges will surface every place WaterFRAME
   crossed a BFO boundary. **The fallout is the point of the ticket:** repair each
   violation in place — re-parent, re-type — or, if a violation reveals a real design
   error rather than a typing slip, escalate it as a new ticket instead of guessing.
5. Audit the known bearer-of uses (expected clean; prove it): `wf:hasStateVariable`
   (material-entity bearers), `wf:AgentRole` (persons, organizations),
   `wf:TreatmentStage` (process units).
6. `CLAUDE.md`'s convention line — "use numeric BFO IRIs with a stub declaration +
   label so each module reads standalone" — is stale once this lands. Flag it to JD;
   do not rewrite his file silently.

### The axiom table (verified against bfo-core, for the repairing session)

| Relation | IRI | Character | Domain → Range |
|----------|-----|-----------|----------------|
| bearer of | BFO_0000196 | ⊑ specifically depended on by, inv inheres in | (independent continuant ⊓ ¬spatial region) → SDC |
| inheres in | BFO_0000197 | ⊑ specifically depends on | SDC → (independent continuant ⊓ ¬spatial region) |
| has participant | BFO_0000057 | inv participates in | process → continuant union (see file) |
| realized in | BFO_0000054 | inv realizes | realizable → process |
| occurrent part of | BFO_0000132 | transitive, inv has occurrent part | occurrent → occurrent |
| temporal part of | BFO_0000139 | transitive, ⊑ occurrent part of | occurrent → occurrent |
| preceded by / precedes | BFO_0000062/063 | transitive, inverses | occurrent → occurrent |
| occupies temporal region | BFO_0000199 | functional | occurrent union (see file) → temporal region |
| has first / last instant | BFO_0000222/224 | functional | temporal region → temporal instant |

Union domains marked *see file* carry intersection/union expressions in bfo-core;
transcribe them if a repair needs them, never guess.

### Done when

Both gates green, zero hand-typed BFO axioms left in `ontology/`,
`robot validate-profile --profile DL` green, and the CLAUDE.md flag raised.
[[w4-time-and-dynamics-domain]] unblocks and builds `core/time.ttl` against the real
BFO with zero stubs.

### Shipped (2026-08-05)

- `ontology/imports/bfo-core.ttl` vendored verbatim (commit `9f0f663`, CC-BY 4.0),
  mapped in `catalog-v001.xml` under its own ontology IRI, attributed in
  `LICENSES.md`. No `owl:imports` changed anywhere — every existing import already
  pointed at that IRI.
- Every hand-typed BFO stub deleted. Two fictitious IDs surfaced and were retired
  rather than repaired: `BFO_0000144` ("process profile") does not exist in real
  BFO — minted honestly as native `wf:ProcessProfile ⊑ BFO_0000015`.
  `BFO_0000050`/`BFO_0000051` ("part of"/"has part") also don't exist — replaced
  with native `wf:partOf`/`wf:hasPart`, transitive subproperties of the real,
  time-indexed `BFO_0000176`/`BFO_0000178`, so every existing reachability
  guarantee survives, now honestly attributed to WaterFRAME rather than BFO.
  `BFO_0000054`'s stub had the label backwards ("realized in" vs. real "has
  realization") — corrected in place, no rename.
- Found and fixed a live but previously-inert bug while re-parenting `core/units.ttl`:
  `wf:consumes`/`wf:produces` had `rdfs:propertyDisjointWith`, not valid RDF/OWL —
  ROBOT silently dropped the triple every prior run, so the disjointness was never
  actually asserted. Now `owl:propertyDisjointWith`, live for the first time;
  cq09 still passes.
- `core/units.ttl` had zero `owl:imports` of its own and relied on its now-deleted
  local stub for `BFO_0000031` — ROBOT/OWLAPI's DL profile checker validates each
  axiom against its *declaring sub-ontology's own* imports closure, not the merged
  top-level one, so the module needed its own `owl:imports` of `bfo.owl` once the
  stub was gone.
- Same class of gap existed one level down: `bridges/provenance.ttl`'s
  `obo:RO_0000087` ("has role") stub carried no domain/range either. Real RO
  defines it as a sub-property of BFO's own "bearer of" (`BFO_0000196`), so it's
  now `rdfs:subPropertyOf obo:BFO_0000196` with domain/range restated to match —
  no RO vendor needed, the newly-vendored BFO term supplies the typing.
- The three named bearer-of/inheres-in uses audited clean against real
  domain/range: `wf:hasStateVariable` (material entity → quality),
  `wf:AgentRole`/`RO_0000087` (independent continuant → role),
  `wf:hasStage`/`wf:TreatmentStage` (process unit → role).
- Gates: `robot validate-profile --profile DL` green on the full closure,
  `./validate.sh` consistent/satisfiable, `./test-cqs.sh` all 97 CQs pass, SHACL
  conforms.
- CLAUDE.md's "stub declaration + label" convention line is now stale — flagged
  to JD, not edited.
