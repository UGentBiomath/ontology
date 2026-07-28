# WaWO+ → WaterFRAME: water quality, limits, and defaultable conversions

## Context

WaterFRAME's largest planned-but-empty module is water quality. `.tasks/todo.md`
lists `qualities.ttl` under Phase 2 with nothing on disk; the only water-quality
content that ever landed is six quantity-kind individuals in
`bridges/sensing.ttl`. WaWO+ V1.3.0 (KEMLg-UPC / LEQUIA-UdG, 2016), sitting in
`drafts/research/ontologies/WaWO/`, was surveyed as a possible source.

**What WaWO+ actually is, from parsing it — not from the prior session's notes,
which are unreliable:** 300 classes, 50 object properties, **0 datatype
properties**, 50 restrictions, 6 disjointness axioms, and **1 `rdfs:label` /
14 `rdfs:comment` / 23 `dcterms:description`** — several of the latter being
Catalan TODOs (`RunoffCoefficient :: "S'ha de refinar"`) or shift schedules
(`BeerIndustrialActivity :: "Works 8 hours"`). It has **zero datatype facets** in
any TBox file; `SurfaceWaterQuality → Excellent/Good/Mediocre/Deficient/Bad` are
bare names with no axioms. It carries **no license triple** — `cc:` is declared
and never used.

So WaWO+ is a **concept-name survey**, and that is all it can be used as. The
threshold-defined classes remembered from earlier reading are in
`wawo_plus_reverse_engineered.ttl` — a previous Claude session's fabrication in
an invented namespace, built from the paper, never part of WaWO+.

**Intended outcome:** a water-quality parameter vocabulary, a train-stage axis
on treatment, and the first reified regulatory limits — plus the defaultable
unit-conversion mechanism `core/units.ttl:118` has been asking for, which the
limit work makes load-bearing (a limit in µg/L meeting a reading in mg/L is the
most likely real failure in the compliance path).

## Decisions taken

| Question | Decision |
|---|---|
| Parameter form | **Split**: substance = material-entity class under `wf:Constituent` (ChEBI / NCBITaxon); measurable = quantity-kind individual under `wf:broaderKind`. Extends the pattern already in `bridges/sensing.ttl:65` and `domain/treatment.ttl`. |
| Fitness / compliance | **Reified `wf:QualityLimit` + SHACL**, not OWL defined classes. Closed-world, so an *unmeasured* parameter is a violation; new directives are new individuals, not ontology edits. |
| Treatment stage | **BFO role** (`wf:TreatmentStage ⊑ BFO_0000023`), borne via `wf:hasStage`. Precedent: `wf:ConduitCategory` in `sewer.ttl`. Stage is contingent — the same clarifier is primary in one plant, secondary in another. |
| Conversion defaults | **Default on the crossing + override by a measured quality.** `wf:defaultsTo` → a named `qudt:QuantityValue` stating its conditions; a measured `MassDensity` quality on the water wins. |
| Attribution | **Cite as source, no crosswalk.** No `bridges/wawo.ttl`; no IRIs copied. |
| Not built | Industrial discharger taxonomy; urban hydrology / land use / runoff. Both → `.tasks/todo.md` backlog. |

**Rejected:** OWL defined classes with `xsd` facets for fitness. They are legal
DL and unit-safe (`wf:numericValue` and `wf:hasUnit` are on the same
`qudt:QuantityValue` node — `units.ttl:176`, `:182`), but unit-*rigid* (one
axiom branch per unit) and blind to absence: water with no mercury measurement
classifies as drinking water, because OWL reads absence as unknown.

## Phase 1 — `core/units.ttl`: defaultable conversion

Smallest, self-contained, unblocks the rest.

- `wf:defaultsTo` — `owl:ObjectProperty`, **Functional**, domain
  `wf:DimensionalCrossing`, range `qudt:QuantityValue`.
- `wf:WaterDensity_20C` — a `qudt:QuantityValue` individual, `wf:numericValue
  998.2`, `wf:hasUnit unit:KiloGM-PER-M3`, with an `obo:IAO_0000115` naming the
  conditions (20 °C, 101.325 kPa, pure water). The conditions are the point: a
  default that doesn't state them rebuilds the coefficient the existing
  `:147` comment was written against.
- `wf:ppmToMassConcentration wf:defaultsTo wf:WaterDensity_20C` .
- New rule in `ontology/shapes/units-shapes.ttl` (new file), following the
  `sh:SPARQLRule` pattern documented at `shapes/observation-shapes.ttl:1-37`:
  resolve a crossing's required quantity to the bearer's own measured quality
  where one exists, else to `wf:defaultsTo`. Runs in `support/audit.py`'s derive
  pass, so it sees OWL-RL-materialized inverses.
- `unit:KiloGM-PER-M3` must exist in `ontology/imports/qudt-units-subset.ttl` —
  check, and regenerate via `support/build-qudt-subset.sh` if absent.

**Leave the `Note (JD)` at `units.ttl:118` in place.** This phase answers it, but
retiring a JD note is JD's call.

CQs (~3): default applied when nothing measured · measured density overrides the
default · `# expect: ask false` — no crossing resolves to two densities at once.

## Phase 2 — `ontology/core/qualities.ttl` (new module)

Header: `owl:imports core/units.ttl` + `core/process.ttl`; `dcterms:source`
naming WaWO+ V1.3.0 as the concept survey. Register in
`ontology/catalog-v001.xml`, add to `index.ttl` `owl:imports`, and add to the
`--ontology` list in `test-cqs.sh`.

Two term sets, from the WaWO+ shopping list, **definitions written here**:

1. **Substances** — re-parent existing OBO IRIs under `wf:Constituent`, exactly
   as `treatment.ttl` does with `obo:CHEBI_28938`. Heavy metals (Cd, Cr, Cu, Pb,
   Hg, Ni, Zn, Al), organics, pharmaceuticals (ibuprofen, diclofenac, naproxen…),
   microbiology via NCBITaxon (*E. coli*, enterococci, *C. perfringens*).
   **Resolve every CURIE with `ontoread lookup` before committing it** — per
   CLAUDE.md, no guessed OBO numbers.
2. **Quantity kinds** — individuals typed `qudt:QuantityKind, sosa:ObservableProperty`,
   each with `wf:broaderKind` and `qudt:hasDimensionVector`, copying
   `sensing.ttl:65-69` verbatim in shape. Aggregates with no single substance
   (BOD, COD, TOC, alkalinity, hardness, oxidability, colour, taste, odour) get a
   kind and no substance — that asymmetry is correct, not an omission.

Do **not** duplicate the six kinds already in `sensing.ttl`; extend
`wf:broaderKind` above them if a shared parent is wanted.

CQs (~8): every parameter's kind reaches a QUDT kind transitively · a substance
targeted by a treatment function has a measurable kind · dimension agrees with
broader kind · `ask false` — no kind stranded from QUDT · `ask false` — no
substance is also a quantity kind (guards the WaWO+ conflation).

**Landed 2026-07-28** as `ontology/domain/qualities.ttl` — `domain/`, not `core/`: the module needs
`wf:Constituent` (`domain/treatment.ttl`) and `sosa:ObservableProperty` (the sensing bridge), so a core
module would have imported a domain one. Substance ↔ parameter is `wf:quantifies`, an annotation property,
because constituents are classes and quantity kinds are individuals. Microbiology went to
`quantitykind:NumberDensity`, not `MassConcentration`. cq65–cq72; 64 → 72 CQs; both gates green.

The `ontoread` index was rebuilt over ChEBI-lite + NCBITaxon taxslim before any CURIE was written
(7.6k → 276k terms) — the old index resolved neither mercury nor a single pharmaceutical, and the
mercury term is CHEBI:25195, not the CHEBI:16170 that a guess would have produced.

## Phase 3 — treatment stages + first limits

**`domain/treatment.ttl`** — a fourth axis, added to the three the header
already documents (`treatment.ttl:20-23`):

- `wf:TreatmentStage ⊑ obo:BFO_0000023` (role), with `wf:PreliminaryTreatmentStage`,
  `wf:PrimaryTreatmentStage`, `wf:SecondaryTreatmentStage`,
  `wf:TertiaryTreatmentStage`, `wf:SludgeLineStage`, in an `AllDisjointClasses`.
- `wf:hasStage ⊑ obo:BFO_0000196`, domain `wf:ProcessUnit`, range `wf:TreatmentStage`.
- `dcterms:source` on `wf:SecondaryTreatmentStage` → the UWWTD ELI URI; it is a
  legal performance standard, not a position in a pipe.
- WaWO+'s other ~29 `WaterTreatmentStep` leaves (chlorination, desanding,
  thickening, thermal drying…) are **unit operations, not stages** — they belong
  to the existing function × device axes. Add any genuinely missing devices from
  `docs/design notes/treatment_processes_ww.yaml` (already the cited source:
  Metcalf & Eddy / Crittenden), not from WaWO+.

**`ontology/domain/compliance.ttl`** (new, deliberately small):

- `wf:QualityLimit ⊑ obo:IAO_0000030`; `wf:limitOnKind` (→ QuantityKind,
  Functional), `wf:maxValue` / `wf:minValue` (→ `qudt:QuantityValue`, Functional),
  `wf:forPurpose` (→ `wf:WaterUsePurpose ⊑ IAO_0000030`, individuals).
- 2–3 real limits with `dcterms:source` ELI URIs (DWD 2020/2184 mercury; UWWTD
  91/271 BOD/COD effluent).
- `ontology/shapes/compliance-shapes.ttl`: one shape checking a water's
  measurements against limits for its purpose, normalizing units via the
  Phase-1 mechanism, and reporting *missing* measurements as violations.

CQs (~8): units bearing a secondary stage · plant lacking a secondary-stage unit
(`ask true` on a deliberately incomplete fixture) · which purposes a water is fit
for · `ask false` — unmeasured parameter never reads as compliant · limit in
µg/L correctly compared against a reading in mg/L.

**Landed 2026-07-28.** Stage axis in `domain/treatment.ttl` as planned, plus `wf:Screen` and
`wf:GritChamber` — the preliminary stage had no device that could bear it. `domain/compliance.ttl` ships
`wf:QualityLimit` with `wf:maxValue` only: no `wf:minValue`, because no limit in the module needs one and a
declared property with no rule branch and no fixture is untested code.

Compliance is decided by two `sh:SPARQLRule`s deriving `wf:unmetLimit` (never measured / measured and over),
not by a validating shape reporting violations: `test-cqs.sh` requires SHACL to conform, so a deliberately
non-compliant fixture in a validation shape turns the gate red rather than proving anything. The missing
branch is pinned by cq77 and cq78 instead, and `wf:QualityLimitShape` keeps the validation side for a limit
that is itself malformed. Scope is bounded by an asserted `wf:assessedFor` — without it every limit is
checked against every portion of matter in the graph.

cq73–cq81; 72 → 81 CQs; both gates green. cq78 and cq80 each verified to fail under a targeted fixture
mutation (giving the sample its cadmium analysis; dropping the mercury reading to 0.0005 mg/L).

## Backlog → `.tasks/todo.md`

- **Industrial discharger taxonomy** (~40 WaWO+ sectors). Kept for the
  fit-for-purpose work: defining what counts as fit, per industry. Not built now
  — the purpose vocabulary lands first in Phase 3 and should shape it.
- **Urban hydrology / land use / runoff coefficient** — folds into the existing
  Phase-4 "urban drainage / blue-green infrastructure (native)" item.
- **WaWO+ evaluation artifacts** in `drafts/research/ontologies/WaWO/` are a
  previous session's output and contain verified errors (queries against a
  namespace that doesn't exist; `hasConcentration` appears 0 times in the Girona
  ABox). Mark them as superseded rather than citing them again.

## Verification

Both gates after **every** phase, not just at the end:

```bash
./validate.sh    # ROBOT + HermiT: consistent, 0 unsatisfiable, DL profile
./test-cqs.sh    # every .rq against its inline # expect:
```

Phase-specific:
- P1: assert the SHACL rule fires by removing the measured density from the
  fixture and confirming the CQ flips to the default.
- P2: `robot validate-profile --profile DL` on the new module standalone — the
  ~90 individuals are the first bulk addition since the sensing tranche.
- P3: the compliance shape must report a *missing* measurement as a violation.
  A shape that only catches out-of-range values is the OWL failure mode rebuilt
  in SHACL, and is the single thing most worth testing here.

Commit per phase with `/sc`. CQ count goes 61 → ~80.
