# Tranche B — sensing module: grill-session decisions

Working notes from the B2 design session (2026-07-27). **Not a spec.** Nothing here
is committed to the ontology until it survives `validate.sh` + `test-cqs.sh` and a
round of negative controls. Items marked **[PROVISIONAL]** are explicitly flagged as
"try it and evaluate", not settled direction.

## Findings that triggered the session

- `instances_observation.ttl:16` + `instances_treatment.ttl:157` — one
  `wf:AmmoniumConcentration` individual is the observed property of two different
  tanks, while `observation.ttl:38` declares `sosa:ObservableProperty ⊑ BFO_0000019`.
  A quality particular borne by two bearers. Live in `main`, not just in `drafts/`.
- `wf:constrains` (`observation.ttl:82`) is `hasFeatureOfInterest ∘ hasStateVariable`
  and never reads `sosa:observedProperty`. Adding a flow state variable to the aeration
  tank contents makes cq12 return `['S_NH_aer', 'Q_aer']` — an ammonium observation
  "constrains" flow rate. cq13 misses it because it varies the bearer, not the property.
- `domain/sewer.ttl:233-256` already implements the rival design: ~15 fine-grained
  quality *classes* with a real hierarchy. Zero instances, zero CQs reference them.

## Decisions

**D1 — Kinds are individuals, quality particulars are per-bearer.** (option B′)
Rejected the variant that made parameter classes subclasses of `wf:StateVariable`:
X_BH is a state variable nothing observes, total COD is observable and is a sum over
five ASM1 variables. Neither set contains the other. So: *what kind of quality this is*,
*being solved for by a model*, and *being observable* are three independent assertions
about one particular.

**D2 — D1 applies repo-wide, not just to water quality.** Sewer's fine-grained quality
classes become kind designators; the coarse bearer-scoped class `wf:NetworkQuality` stays
a class and keeps its inherence axiom. Migration is near-free today because nothing
instantiates the fine classes — expensive once instances exist.
(Originally said `wf:StateVariable` stays a class too; **superseded by D13**, which
deletes it.)

**D3 — Kind designators are `qudt:QuantityKind` individuals; reuse `wf:hasQuantityKind`.**
No new property. QUDT already mints substance-specific kinds
(`quantitykind:MassConcentrationOfWater`), so WaterFRAME minting
`wf:AmmoniumConcentration` follows the same debt-to-upstream pattern as
`core/units.ttl`. Hierarchy via a transitive `wf:broaderKind` plus
`wf:hasQuantityKind ∘ wf:broaderKind ⊑ wf:hasQuantityKind`, terminating at QUDT's own
kinds so unit/dimension machinery keeps working.

Consequences to land with it:
- drop `owl:FunctionalProperty` from `wf:hasQuantityKind` (`process.ttl:154`) — the
  chain makes it multi-valued, and functional would infer `owl:sameAs` across kinds
- widen its domain from `wf:StateVariable` to `obo:BFO_0000019`
- verify chain regularity under HermiT before relying on it
- every minted kind carries a dimension vector — cq41 already enforces this

**D4 [PROVISIONAL] — `wf:VariableMappingKindShape` compares dimension vectors, not
quantity kinds.** *Try it and evaluate; not a final direction.*

Demonstrated failure of the current shape under D3 — minting species kinds for two
variables takes it from 0 violations to 3:

| mapping | coeff | why it fires |
|---|---|---|
| `tank1_X_BH → settler1_X_BH` | 1.0 | same species, both ASM1 — fires on granularity mismatch alone |
| `settler1_X_BH → digester1_S_su` | 0.6 | ASM1→ADM1, i.e. what `wf:ModelInterface` exists to do |
| `settler1_X_S → digester1_S_su` | 1.0 | same |

`FILTER(?ks != ?kt)` stops being meaningful once kinds have a hierarchy: it compares
every value against every value, so partially-annotated data violates.

Proposed replacement compares `wf:hasQuantityKind/qudt:hasDimensionVector`. Rationale:
`wf:mappingCoefficient` is a dimensionless fraction (`model.ttl:561`), so dimensional
equality is exactly the invariant the arithmetic requires — and it is granularity-immune.
`qudt-units-subset.ttl` already ships the needed dimension vectors.

**What to evaluate before this becomes final:** it gives up species-level checking
(COD→ammonium, same dimension, wrong species, would pass). The claim is that species
correctness belongs to a separate check over `wf:CompositionCoefficient` /
`wf:Conservative`, where the information actually exists. That check does not exist yet.
If it turns out not to be writable, D4 is a net loss of coverage and should be revisited.

**Evaluated 2026-07-27, and NOT adopted.** Three findings, each from running it:

1. **The old shape is unusable, which the evaluation had to establish first.** It reads
   `FILTER(?ks != ?kt)`, and `wf:hasQuantityKind` became multi-valued in step 3. Annotating
   the settler's state variables — which had none, so the shape had been passing on them
   vacuously — took it from 0 violations to firing on `tank1_S_NH → settler1_S_NH`: same
   species, same variable name, ASM1 to ASM1, an identity mapping. So something had to
   change regardless of D4.

2. **The replacement is "share at least one kind", not "share a dimension".** It is the same
   constraint stated over sets instead of over pairs, and it is strictly stronger than the
   dimension version: every kind in use carries a dimension vector (cq41), so sharing a kind
   implies sharing a dimension, and there is no case the dimension check catches that this
   misses. It also fires on an unannotated variable, which the old one could not.

3. **The premise of the deferral was wrong.** D4 gave up species checking on the grounds
   that the composition check "does not exist yet". It does — **cq27**, the CBIM continuity
   balance, has been in the repo since the model module landed. Verified by routing
   `tank1_S_S` (1.0 g COD) into `settler1_S_NH` (0.0 g COD): SHACL still passes, and cq27
   goes red. Neither the kind version nor the dimension version catches that swap, because
   both species hang under `quantitykind:MassConcentration` — and neither should. Quantity
   kinds say what sort of quantity something is; composition coefficients say what it is
   made of. Asking the first to do the second is what produced a shape that fired on an
   identity mapping.

**D5 — Sensing gets its own file, `ontology/bridges/sensing.ttl`.** `observation.ttl`
stays as it is: 86 lines mapping SOSA onto BFO. Devices, placement, capability and the
parameter list are a different job and a much bigger file.

**D6 — `wf:constrains` is derived once, by rule, not by property chain.** The join is
"observation → what was measured" meeting "observation → feature → its state variables",
two branches converging on the same kind. OWL property chains are linear and cannot
express it, so it moves to a SHACL rule. `support/audit.py` splits into four explicit
steps — load + reason, run rules, validate shapes, run CQs — instead of today's
validate-then-query, so the derived triples reach the tests and shapes are checked
against the same graph the tests see. Verified empirically: `sh:rule` output is
discarded today (0 triples reach the CQs).

Negative controls required, both failing today: the flow-rate leak (`ask false`), and an
observation whose kind matches no state variable of its feature deriving nothing.
Plus a coverage CQ — "does any observation constrain nothing?" — so the aggregate case
(a COD analyser reading a sum over five ASM1 variables) surfaces as a visible failure
rather than an empty result set. Aggregation machinery itself is deferred until a CQ
demands it.

**D7 — Sensor position is a quality of the sensor, not a subdivision of the water.**
Rejected modelling portions of reactor contents as material entities: discretization is
the model's fiction and the physical split is artificial. Position follows sewer's
existing datum pattern (`wf:InvertElevation` / `wf:RimElevation`) — the datum is baked
into the kind name rather than carried by a separate property. QUDT has
`quantitykind:Distance` and `Length` but no Depth, so `wf:InstallationDepth` is minted
under D3 with `wf:broaderKind quantitykind:Distance`.

**Corrected 2026-07-27**, against the fetched vocabulary (1219 quantity kinds, 2925
units) rather than against memory: **`quantitykind:Depth` exists** — "the vertical
measure of length from the surface of a liquid", dimension `A0E0L1I0M0H0T0D0`. That is
the sensor's installation depth exactly. `wf:InstallationDepth` is **not** minted; the
QUDT kind is reused, which is what `core/units.ttl`'s minting rule 1 requires and what
the same rule caught the last two times.

The same sweep changed most of the rest of the sensing parameter list from mint to
reuse. What QUDT actually has, verified with dimension vectors:

| quantity | QUDT kind | QUDT unit |
|---|---|---|
| pH | `quantitykind:Acidity` (D1, described in pH terms) | `unit:PH` |
| turbidity | `quantitykind:Turbidity` (D1) | `unit:NTU` |
| conductivity | `quantitykind:ElectricConductivity` | `unit:MicroS-PER-CentiM` |
| temperature | `quantitykind:CelsiusTemperature` | `unit:DEG_C` |
| installation depth | `quantitykind:Depth` | `unit:M` |
| water level | `quantitykind:LiquidLevel` | `unit:M` |

Genuinely absent, so minted under D3: the **species** concentrations (ammonium-N,
nitrate-N, dissolved oxygen, COD, TSS — all `broaderKind quantitykind:MassConcentration`)
and **rainfall intensity**. On the last: QUDT has `unit:MilliM-PER-HR` but types it
`quantitykind:LinearVelocity`, with no precipitation kind at all, so `wf:RainfallIntensity`
hangs under `quantitykind:LinearVelocity` — dimensionally what mm/h is, and the parent
QUDT itself chose for the unit.

Rationale for it being load-bearing rather than decorative: in a non-ideally-mixed
reactor the position *is* part of what the reading means. Sensor tag data (asset ID,
install date, mount point, calibration due) is in scope for the same reason.

**D8 — Numbers attach via a value node, not a bare datatype property.** Nothing in the
ontology can currently express "2.0 metres" — the only numeric literals anywhere are
`wf:compositionValue` and `wf:mappingFraction`. One mechanism serves three jobs: sensor
tag data, sewer's fifteen dormant quality classes, and observation results. Number and
unit travel together, so cq41's unit guard covers them automatically.

**Blocked on verification:** `qudt:QuantityValue` / `qudt:numericValue` / `qudt:unit`
appear only in the drafts' Python. The QUDT *schema* has never been downloaded in this
repo, and unverified QUDT IRIs have caused two separate bugs already. Check the names
against the real schema before building; fall back to native properties if they don't hold.

**Verified 2026-07-27** against `http://qudt.org/schema/qudt/` (3160 lines, fetched):

| assumed | reality |
|---|---|
| `qudt:QuantityValue` | ✅ `owl:Class`, `⊑ qudt:Quantifiable` |
| `qudt:numericValue` | ⚠️ real, but an **`owl:AnnotationProperty`** — no domain, no range |
| `qudt:unit` | ❌ **does not exist**. The real property is `qudt:hasUnit`, `rdfs:range qudt:Unit` |
| (not assumed) `qudt:quantityValue` | ✅ `owl:ObjectProperty`, `rdfs:range qudt:QuantityValue` — the thing→value-node link |

Two of three did not hold, so **D8's shape is amended** (no user round-trip needed — the
fallback the decision already authorised is exactly what the facts point at):

- **class:** `qudt:QuantityValue`, stub-declared like `qudt:Unit` / `qudt:QuantityKind`.
- **thing → value node:** `qudt:quantityValue`, stub-declared. Verified, and reuse beats minting.
- **value node → unit:** the repo's existing **`wf:hasUnit`**, not `qudt:hasUnit`. `wf:hasUnit`
  is what cq41/cq42/cq43 already read; routing value nodes through a second unit predicate
  would put them outside every guard that exists.
- **value node → number:** native **`wf:numericValue`** (`owl:DatatypeProperty`, range
  `xsd:decimal`). `qudt:numericValue` is an annotation property upstream: stub-declaring it as
  a datatype property would misrepresent QUDT, and leaving it an annotation property puts the
  number where no reasoner, no SHACL `sh:datatype` and no range check can see it.

**Landed 2026-07-27** in `core/units.ttl`, with one consequence the shape did not anticipate:
`wf:hasUnit` had to **move** from `core/model.ttl` down to `core/units.ttl`, because value
nodes need it and `units.ttl` sits below `model.ttl` in the import order. Its
`rdfs:domain wf:ModelVariable` was **dropped** in the move — with value nodes using the
property, that domain would infer every value node to be a model variable, and the honest
domain ("a model variable or a value node") is a union `units.ttl` cannot state without
reaching up into `model.ttl`. Verified that the guard the domain was not providing anyway
still holds: adding `wf:hasUnit` to a sewer quality flips cq43 red.

`qudt:QuantityValue` hangs off `obo:IAO_0000030` (information content entity), not off IAO's
`scalar measurement datum` (IAO:0000032) — whose definition, "composed of two parts, numerals
and a unit label", is an exact structural match but sits under *measurement* datum. A conduit
diameter read off a design drawing is a quantity value that no measurement produced. Same
reason `qudt:QuantityValue` is not declared a subclass of `sosa:Result`: being a result is a
role a datum plays in one observation, asserted per individual.

**D9 — Skip a sensor device-type taxonomy for now.** What a sensor measures is already
one triple (`sosa:observes` → a D3 kind). Measurement principle (electrochemical,
optical, colorimetric) is worth classes — it drives drift, fouling and calibration.
Device types (`wf:AmmoniumProbe`, …) are the cross-product of those two and can be
defined classes later if an ingestion surface needs the names.

**D10 — ppm gets no exception; cq42 fails it.** ppm is a mass ratio, dimensionless in
QUDT; mg/L is a concentration. Equating them is a physical assumption about water's
density, and the old prototype's version of it was wrong by 10⁶. Loud failure beats
silent error.

Density is not minted — QUDT has `quantitykind:MassDensity`, though the subset only
*references* it today, so the generator needs a re-run to pull its dimension vector in.
Make the requirement queryable rather than a comment: a small named bridge recording
"ppm → mass concentration requires mass density", so the dimension check can report what
is missing instead of just refusing. Write only the crossings that actually arise.

**Explicitly out of that mechanism:** turbidity → TSS. It looks like the same problem and
is not — it is a site-specific empirical regression, not a missing quantity. Keeping it
out is what stops "needs one more number" and "isn't physics" from becoming
indistinguishable. Fitted correlations get their own treatment, clearly labelled.

**D11 — Weather: rain in, forecasts out.** A rain gauge is a sensor and rainfall
intensity is a D3 kind, so measurements need no new machinery, and the sewer module's
stormwater networks and overflow events currently have nothing driving them. A forecast
is model output and belongs with provenance; no CQ needs one, and a prediction that
looks like a measurement is the last thing a control system should be handed.

**D12 — Quality/rate split, BEFORE the sensing module.** Verified against BFO 2020:
`process profile (BFO:0000144)` is a **subclass of process**, defined as "b is a
process_profile =Def. there is some process c such that b process_profile_of c". A rate
is therefore not a quality of anything — it is part of the happening it profiles.

Today `wf:StateVariable ⊑ BFO_0000019` with a restriction that it inheres in a material
entity, and `wf:tank1_sv_flow` is asserted to inhere in the tank contents. That is a
category error, and it was assumed rather than designed — no CQ ever examined it.

What the split buys: a rate must profile an actual process, so a model carrying a flow
variable with no transport process becomes detectable. `wf:HydraulicTransportProcess`
already exists in `core/process.ttl` with nothing pointing at it. The same catch covers
oxygen uptake rate, kLa, growth rates, loading rates and the solids flux the Takács law
is written in — wastewater modelling is mostly rates.

Sequenced before sensing because sensing is largely about measuring rates: building it
first means building it twice, and the instance churn is cheapest before the sensing
ABox adds more of it.

Blast radius: `core/process.ttl` (8 mentions), `core/model.ttl` (6),
`bridges/observation.ttl` (4), `tests/instances_model.ttl` (24),
`tests/instances_process.ttl` (4), `shapes/model-shapes.ttl` (2), and cq08, cq12, cq29,
cq36, cq43, cq44.

**D13 — No replacement class for `wf:StateVariable`.** Use BFO directly:
`obo:BFO_0000019` (quality) for concentrations, temperature, pH; `obo:BFO_0000144`
(process profile) for rates. "State variable" is a job, not a kind of thing, and the
model side already names it — `wf:StateModelVariable` in `core/model.ttl`. Deleting the
class forces every CQ that said `wf:StateVariable` to state which of the two it means,
which is the point of the exercise.

**D14 — Mint `wf:profileOf` for rate → process.** Checked upstream: `obo:bfo.owl` (the
usual PURL) has **zero** object properties; `obo:bfo/2020/bfo-core.owl` has 40, and
**none of them is `process_profile_of`**. Nearest available is `BFO_0000132 occurrent
part of`. So `wf:profileOf` is minted as a specialization of it, with a rate as domain
and a process as range — same debt-to-upstream pattern as `core/units.ttl`. Using
`occurrent part of` bare would carry no domain or range and catch nothing.

**D15 — Migrate relations from RO to BFO 2020.** The repo uses `RO_0000052` /
`RO_0000053` for *inheres in* / *bearer of*; BFO 2020 has its own — `BFO_0000197` and
`BFO_0000196`. One vocabulary, not two. Find-and-replace across every module, ABox and CQ.

**D16 (settled by fact, no decision needed) — keep every SOSA stub.** Fetched
`http://www.w3.org/ns/sosa/`: 345 triples, and `hasFeatureOfInterest`,
`observedProperty`, `madeBySensor`, `observes`, `isHostedBy`, `hasResult` all have
**no domain and no range**, while `Observation`, `Sensor`, `ObservableProperty`,
`FeatureOfInterest`, `Result` and `Platform` have **no superclasses**. SOSA is
deliberately unconstrained, so nothing in `bridges/observation.ttl` is a redundant
restatement — every stub is WaterFRAME's own contribution. Nothing to trim. The one
change is D1's: `sosa:ObservableProperty` loses its `BFO_0000019` parent.

## Open

- B2-Q5 sensor attachment; B2-Q6 ppm/density conversions; B2-Q7 weather + forecast;
  B2-Q8 which SOSA stubs are load-bearing.
- Observation → *aggregate* of state variables (a COD analyser reads a sum over five
  ASM1 variables). `wf:constrains` is one-to-one in every option considered so far.
