# WaterFRAME — Sensing module + the core surgery it needs

## Context

Tranche B of the Phase-1 plan was scoped as "the sensing module, designed not
ported". The B2 grill session (2026-07-27) settled its design and, in doing so,
surfaced three problems in the landed core that sensing would otherwise be built
on top of. Rationale for every decision is in
[`tranche-b-decisions.md`](tranche-b-decisions.md); this file is the order of work.

**The three that changed the scope:**

1. **Rates are not qualities.** `wf:tank1_sv_flow` is asserted to inhere in the tank
   contents. Verified against BFO 2020: `process profile (BFO:0000144)` is a subclass
   of *process*. A flow rate is part of the flowing, not a property of the water. This
   was assumed, never designed — no CQ ever examined it. Sensing is largely about
   measuring rates, so building it first means building it twice.
2. **The ontology cannot express a number.** The only numeric literals anywhere are
   `wf:compositionValue` and `wf:mappingFraction`. Sensor tag data, sewer's fifteen
   dormant quality classes and observation results all need one mechanism.
3. **Two vocabularies for one relation.** The repo uses `RO_0000052` / `RO_0000053`
   for *inheres in* / *bearer of*; BFO 2020 has `BFO_0000197` / `BFO_0000196`.

Two defects in `main` motivate the sensing work itself:

- one `wf:AmmoniumConcentration` individual is the observed property of two different
  tanks while being declared a BFO quality — a quality particular with two bearers
- `wf:constrains` never reads `sosa:observedProperty`, so an ammonium observation
  constrains the tank's flow rate too (reproduced: cq12 returns `S_NH_aer`, `Q_aer`)

## Sequence

Both gates green before moving on; one commit per step via `/sc`.

### Step 0 — Verify QUDT schema property names

Blocks step 4. The QUDT *schema* has never been downloaded here, and
`qudt:QuantityValue` / `qudt:numericValue` / `qudt:unit` appear only in the drafts'
Python. Two unverified-QUDT-IRI bugs have already shipped in this repo.

- fetch `http://qudt.org/schema/qudt/`, confirm the three names and their ranges
- **reading only, not importing.** `todo.md` records that the QUDT schema fails
  `validate-profile` outright (OWLAPI Error1–12, undeclared classes, reserved-vocabulary
  annotation IRIs). We are borrowing property names, exactly as `core/units.ttl` already
  borrows `qudt:conversionMultiplier` behind local stub declarations.
- if they don't hold: native fallback, **bring the shape back to the user before building**

### Step 1 — Quality / rate split

The largest step and the one that breaks CQs. Fix them inside this step; do not leave
`test-cqs.sh` red across a step boundary.

| File | Change |
|---|---|
| `core/process.ttl` | delete `wf:StateVariable`; mint `wf:profileOf ⊑ obo:BFO_0000132`, domain rate / range process; `wf:hasStateVariable` narrows to qualities; `RO_*` → `BFO_0000196/0000197` |
| `core/model.ttl` | `wf:representsStateVariable` range widens off the deleted class |
| `bridges/observation.ttl` | drop `sosa:ObservableProperty ⊑ BFO_0000019`; `wf:constrains` chain removed (rebuilt in step 6) |
| `domain/*.ttl`, `shapes/*.ttl` | `RO_*` → BFO 2020 relations |
| `tests/instances_process.ttl`, `instances_model.ttl` | flow variables become process profiles of a transport process |
| cq08, cq12, cq29, cq36, cq43, cq44 | say which category they mean |

**New CQs:** a rate that profiles no process (`ask false`); a model carrying a flow
variable whose unit enacts no `wf:HydraulicTransportProcess` — the catch that justifies
the split, and `wf:HydraulicTransportProcess` currently has nothing pointing at it.

### Step 2 — Harness: split derive from validate

`support/audit.py` currently calls `pyshacl.validate(advanced=True)` then runs the CQs
on the same graph. Verified: rule output is discarded (0 triples reach the CQs). Split
into four explicit steps — load + reason, run rules, validate shapes, run CQs.

Needed before any rule is written. Shapes then validate against the same graph the tests
see, which is also the behaviour we want.

### Step 3 — Kind machinery

| File | Change |
|---|---|
| `core/process.ttl` | `wf:hasQuantityKind`: drop `owl:FunctionalProperty`, widen domain to `obo:BFO_0000019` |
| `core/units.ttl` (or new) | transitive `wf:broaderKind`; `wf:hasQuantityKind ∘ wf:broaderKind ⊑ wf:hasQuantityKind` |
| `domain/sewer.ttl` | fifteen fine-grained quality classes → kind individuals; `wf:NetworkQuality` stays a class with its inherence axiom |
| `imports/qudt-units-subset.ttl` | re-run generator: pull `quantitykind:MassDensity` and any new kinds with their dimension vectors |

**Verify chain regularity under HermiT before relying on it.** Every minted kind carries
a dimension vector — cq41 already enforces this.

### Step 4 — Value node

One mechanism, three jobs: sensor tag data, sewer's dormant qualities, observation
results. Number and unit travel together so cq41's unit guard covers them.

### Step 5 — `bridges/sensing.ttl` (the actual tranche B)

- water-quality kinds under D3, `wf:InstallationDepth` (`broaderKind
  quantitykind:Distance`; QUDT has no Depth), rainfall intensity
- capability: `sosa:observes` from sensor to kind — one triple, no device classes
- measurement-principle classes (electrochemical, optical, colorimetric) — the axis that
  drives drift, fouling and calibration
- sensor position as a quality of the sensor, datum baked into the kind name, following
  sewer's `InvertElevation` / `RimElevation` pattern
- tag data: asset ID, install date, mount point, calibration due
- `test-cqs.sh`: add the module and `instances_sensing.ttl` (the lists are hardcoded)
- `index.ttl`, `catalog-v001.xml`: register the module

**Not built:** device-type classes, sensor placement via attachment properties, forecasts.

### Step 6 — Rebuild `wf:constrains` as a rule

Two branches converging on the same kind; OWL property chains are linear and cannot
express it. One `sh:SPARQLRule`, so CQs stay one hop.

**Negative controls, both failing today:** the flow-rate leak (`ask false`); an
observation whose kind matches no state variable of its feature derives nothing.
**Coverage CQ:** "does any observation constrain nothing?" — so the aggregate case (a COD
analyser reading a sum over five ASM1 variables) surfaces as a visible failure rather
than an empty result set. Aggregation machinery deferred until a CQ demands it.

### Step 7 — ppm

cq42 fails ppm → mg/L; no exception. Add a small named bridge recording that the crossing
*requires* `quantitykind:MassDensity`, so the dimension check reports what is missing
instead of only refusing. Write only the crossings that arise.

**Kept out deliberately:** turbidity → TSS is a site-specific empirical regression, not a
missing quantity. Mixing the two makes "needs one more number" and "isn't physics"
indistinguishable.

### Step 8 — Dimension-vector shape **[PROVISIONAL]**

`wf:VariableMappingKindShape` compares `qudt:hasDimensionVector` instead of quantity
kinds. Demonstrated: under step 3 the current shape goes from 0 violations to 3, two of
them the ASM1→ADM1 conversion `wf:ModelInterface` exists to perform, one an identity
mapping flagged purely on granularity mismatch.

Last, so there is real data to judge it against. **Evaluate before making it final:** it
gives up species-level checking. The claim is that species correctness belongs to a check
over `wf:CompositionCoefficient` / `wf:Conservative` — which does not exist yet. If that
check turns out not to be writable, this is a net loss of coverage.

## Verification

```
./validate.sh     # ROBOT + HermiT DL over the closure
./test-cqs.sh     # every .rq against its inline # expect:
robot validate-profile --profile DL --input ontology/index.ttl
```

- **Negative controls per step**, matching `core/model.ttl` and `domain/treatment.ttl`:
  for each new `ask true`, delete the axiom it rests on and confirm it flips.
- `tests/audit-report.md` goes 46/46 → N/N with SHACL still conforming.
- Conversion CQs assert numeric results, not row counts, so a silently dropped row fails
  the gate instead of skewing a total.

## Open

- Aggregate observations: a COD analyser reads a sum over five ASM1 variables.
  `wf:constrains` is one-to-one in every option considered. Step 6's coverage CQ makes
  the gap visible; the machinery is deferred.
- Fitted correlations (NTU→TSS) need their own treatment, clearly labelled as fitted
  rather than derived.
- `.tasks/todo.md` Phase 1 and `docs/imports_summary.md` still describe tranche B as
  sensing-only; update once step 1 lands.
