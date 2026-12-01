# Where a performance index lives

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** —
- **map:** [[map]]

## Question

The evaluation window is now declared and instanced — [[w28-author-bsm1-dynamic-runs]] put it on
BSM1's six weather configurations, and `extract` carries it — and nothing consumes it, because no
index is computed. Tier 2 is effluent averages, EQI, OCI, sludge production and energy; tier 3 is
three 95th percentiles. Every one of them is an aggregate over the window rather than a value at
an instant, so the run's final state, which is all `record` writes today, cannot carry them.

[[w7-simulation-as-activity-domain]] minted no index term and closed one side of this: a result is
a trajectory or a value node, and both reach their run by `prov:wasGeneratedBy`. What is open is
what an index is a value **of**. A value node names its subject through `wf:valueOf` — a world
quantity or a model symbol — and an EQI is neither: it is a number about a stretch of a run.
Whether that makes the window the subject, mints a quantity kind per index, or wants something
neither `core/simulation.ttl` nor `domain/compliance.ttl` currently offers is undecided.

The patch splits, and only this half graduates. **Violation counts and durations** (tier 4) are
`domain/compliance.ttl`'s `wf:QualityLimit`/`wf:unmetLimit` machinery — a limit crossing, not an
aggregate — and stay in the fog: the map never gates them, so nothing is blocked by leaving them.

## Resolution — design settled 2026-08-27, implementation pending

### What an index is

An index is **not** a symbol and **not** a quantity of anything. It is a new information
content entity, `wf:PerformanceIndex`, that states a recipe in two halves:

- **the integrand** — an expression tree over instantaneous quantities, using w15's existing
  nineteen operators and no new one. EQI's pollution load at time *t* is a weighted sum of
  concentrations times flow; mixing energy needs the conditional (`KLa < 20 1/d`), which is
  already in the roster.
- **the statistic** — a named aggregation applied to that integrand's signal over an
  occasion's window. It sits *outside* the tree, so the expression language gains no
  operator and no sort. Every one of the benchmark's 76 metrics is the same sentence:
  *statistic X of expression Y over the window*. A 95th percentile needs no algebra;
  IAE is the time-average of `max(e, −e)`.

`wf:valueOf`'s range union widens to three members so a value node can name an index.

**No composition of indices.** OCI is `AE + PE + 5·SP + 3·EC + ME`, every term a
time-average, and time-averaging is linear — so OCI is one average of a summed integrand,
the same argument w12 used from associativity to refuse an indexed-sum binder. AE, PE and
ME are still authored separately because tier 2 gates them separately, but no index's tree
may reference another index's value.

### Why not a derived symbol

`wf:SymbolDeclaration` names a quantity **of a model family**, so every index would need a
family, and IQI — an aggregation over a forcing, tier 0, no model involved — would need one
minted for the plant inlet purely to hold it. A permit reading "95th percentile of effluent
TSS over the year" must point at an index without pointing at anyone's model;
`wf:limitOnKind` gaining a sibling `wf:limitOnIndex` is then the whole of that reuse.
Nineteen effluent averages as nineteen derived symbols cloning nineteen existing ones is
the tell that the symbol route is the wrong category.

### Binding a generic index to a plant

An index's tree is over **its own generic symbols**, and a plant supplies a **binding** per
symbol to a `wf:ModelVariable` — w8's `wf:readsVariable` generalized from one read to n,
reified in the shape `wf:VariableMapping` already has. The leaf union of `wf:operand` is
**not** widened to model variables: EQI is a published, plant-independent definition, and a
tree naming occurrences directly would be re-authored per plant and drift, which is the
argument w5 used to refuse writing an aggregate out as a second expression. Aeration energy
binds `V` and `KLa` five times over, which is what tells five tanks apart without the tree
knowing they exist — one symbol in five models is invisible to a tree whose leaves are
symbols.

An index makes the third thing that declares symbols, after a model family and a controller.

**An index never states its subject.** Which plant an EQI is of is walked — binding to
variable to model to unit — not asserted. A stated subject can disagree with the bindings,
which is the argument w7 used against a result class, w8 against a control-loop class, w9
against a declared recycle and Q11 below against a run report. Revisited, not extended, when
a world-side index arrives with no bindings to walk.

### The occasion supplies the stretch

The run configuration declares which indices to report; the window is the configuration's
`wf:hasEvaluationWindow`, which w28 left with no consumer. An index carries no window of its
own, so one EQI definition serves all six weather configurations and, later, a calendar month
for a permit, where the occasion is an assessment rather than a run. IQI is declared on the
same configuration and reads the influent, so nothing about it requires the integration to
have happened.

A configuration reporting no index stays legal and silent — the two stabilisation runs report
none, exactly as they declare no window.

### The statistic roster, and dimension

Closed at seven, each an individual declaring what it does to the integrand's unit:

| Statistic | Unit transform |
|---|---|
| time-average | identity |
| integral | × time |
| maximum | identity |
| standard deviation | identity |
| variance | squared |
| 95th percentile | identity |
| maximum step-to-step change | identity |

That transform is what lets `dimcheck.py` check an index end to end instead of stopping at
the tree.

**Pollution unit becomes a substance** on w15's substance axis, with a mass-rate kind minted
over it — QUDT has no kind at that dimension, and w24 established that a minted kind may sit
where QUDT has no term with `cq55` no longer demanding one. EQI's weights are then substance
conversions (g PU per g COD, per g N, per g SS: `B_TSS 2`, `B_COD 1`, `B_NKj 30`, `B_NO 10`,
`B_BOD5 2`), the integrand comes out g PU/m³ × m³/d = **g PU/d**, and an EQI authored with
`B_NKj` on a COD concentration fails the check instead of returning a plausible number — the
exact failure tier 2's 1–2% band would never expose.

**OCI is authored as kWh/d with dimensioned weights** (`5` is kWh per kg SS, `3` is kWh per
kg COD), diverging from the published unit of `1`. A weighted sum of kWh/d and kg/d that
typechecks is worth more than agreeing with a printed unit that does not.

### Sampling is declared, not hard-coded

`parameters.json` §protocol carries `evaluation_sample_interval_min: 15` and
`integration_rule: "rectangular (zero-order hold) on 15 min samples"`. The map's tier-0 gate
already names the integration rule as one of only four things an exact-match failure could
be, so both are declared **on the run configuration**. This is what puts `wf:hasOutputStep`
back to work — w28 found it extracted by nothing.

An aggregation is therefore over a **sampled series under a stated rule**, never over the
continuous trajectory.

### Where an index value attaches

The value node states `wf:valueOf` the index and `prov:wasGeneratedBy` the run. That pair is
the whole address, so **no run-report entity** groups a run's indices. Index values do not
join the `wf:RunParameterSet`s that carry final states: an index is not a parameter of any
model. `qudt:quantityValue` is not declared functional (only `wf:valueOf` and
`wf:numericValue` are), so one index definition carries six values, one per weather run,
with no axiom fighting it.

### Retention

w7's line is restated rather than broken: **the graph holds what a run concludes; files hold
what it merely recorded on the way.** A final state and an EQI are both conclusions — one
handed to the next run, the other to a person asking how the plant performed. A trajectory
stays external.

### Pipeline

A **fifth stage after `record`**, reading the samples `record` persisted rather than the
in-memory trajectory. Two things force it: an expensive integration must be durable before
anything else can throw, and Q8's sampling rule means the aggregation's input *is* that file.
Re-evaluating a finished run with different indices then costs nothing. `record` stays a
translation that writes and never reads; the new stage reads what `record` wrote plus the
index definitions carried down from `extract` and the slot map from `build`, and decides
nothing.

`check` gains **blocking** findings for indices: a binding naming a variable no model
carries, and a configuration reporting an index whose integrand reads a variable the run
never computes. Both would otherwise crash after an expensive run.

### Model-side only, for now

An index over measured data is the same shape over a sensor series — `wf:columnTarget`
already ranges over the same world/model union as `wf:valueOf` — but no world-side instance
is authored here, and w15's expression leaves are symbols, so a world-side integrand would
need the leaf union widened later. Nothing simulation-specific may enter the index term:
compliance is expected to reuse this machinery for effluent-based permits, and whether it
reuses it wholly is still open.

### Files

The distinction is not TBox/ABox — w6 made a model family an individual and an index is one
too. The category is **published reference individuals inside modules**, which the ontology
already ships: `wf:DWD_MercuryLimit` under "Limits in force" in `domain/compliance.ttl`, the
nineteen operators, the solver roster, the stream kinds.

- `core/evaluation.ttl` — new. `wf:PerformanceIndex`, the binding, the statistic class and
  its unit transform, the seven statistics. Domain-neutral, so `domain/compliance.ttl` can
  reach it without importing the solver-and-run vocabulary — the import chain w15 had to drop
  from OntoCAPE to pass a DL profile check.
- `core/simulation.ttl` — gains only what a run configuration is the domain of:
  `wf:reportsIndex`, the sample interval, the integration rule.
- `domain/performance.ttl` — new. EQI, IQI, OCI and the effluent-average indices as published
  wastewater definitions. Not folded into `domain/compliance.ttl`, whose scope is what a
  water must meet; an EQI is not that, and `wf:limitOnIndex` arrives later as one import edge
  and one property rather than a merge.
- `examples/bsm1-plant.ttl` — keeps §1–3 (plant, models, values).
- `examples/bsm1-benchmark.ttl` — new. §4's eight run configurations, the sampling rule, the
  index bindings, the weather-file references. The plant becomes handable to someone who
  wants to simulate it without the protocol.

Model families stay in `ontology/tests/` for now: moving them touches every test ABox, the
minimal plant and the BSM1 plant at once, and it is a different job. The category is decided,
which is what makes it tickettable — see [[w31-reference-individuals-as-modules]].

### Missing model-side quantities

Tier 2 gates averages of BOD5, N_tot and N_Kj and tier 3 a p95 of N_tot, and none of the
three exists model-side today (only a world-side quality individual in
`instances_qualities.ttl`). `X_TSS` does exist, as a derived symbol.

They are instantaneous quantities and, under the no-composition rule, cannot be indices:

- `BOD5 = f · (S_S + X_S + (1 − f_P)(X_BH + X_BA))`
- `N_Kj = S_NH + S_ND + X_ND + i_XB(X_BH + X_BA) + i_XP(X_P + X_I)`
- `N_tot = N_Kj + S_NO`

Three new ASM1 derived symbols. **Try `wf:aggregatesConservative` over nitrogen first** for
`N_tot` and `N_Kj`: if the composition matrix already carries every term they become the same
shape as `X_TSS` and immune to a transcription slip. Fall back to `wf:definedBy` if it does
not reach.

BOD5's factor is an ordinary **parameter symbol**, not a frozen constant: the corpus carries
0.25 at the effluent and 0.65 at the influent, and the instance tier is exactly what values
one formula two ways. Two derived symbols differing only by a constant would be the drift w5
refused for the aggregate case.

### Scope of what gets authored

Vocabulary reaches all 76 published metrics. Instances cover what the tiers gate (19 effluent
averages, EQI, OCI, sludge production, energy, three p95s) **plus the controller error and
manipulated-variable statistics** — those read a controller's variables rather than a
stream's, and are the cheap proof the design is not EQI-shaped special pleading. The
remaining variance and max-delta duplicates are not authored. Tier 4 violation counts stay in
the fog.

### Implementation checklist

- [ ] `core/evaluation.ttl` + its imports, the seven statistics, the unit transform
- [ ] `wf:valueOf` range union widened to three members (`core/model.ttl`)
- [ ] `core/simulation.ttl`: `wf:reportsIndex`, sample interval, integration rule
- [ ] Pollution unit as a substance; mass-rate kind minted over it (`core/units.ttl`)
- [ ] `domain/performance.ttl`: EQI, IQI, OCI, effluent averages, controller statistics
- [ ] ASM1 gains BOD5, N_Kj, N_tot; BOD5 factor as a parameter symbol
- [ ] `examples/bsm1-plant.ttl` split; `examples/bsm1-benchmark.ttl` with §4 + bindings
- [ ] `dimcheck.py` reads the statistic's unit transform
- [ ] `check` gains the two blocking index findings
- [ ] Fifth pipeline stage, reading the recorded samples
- [ ] CQs, each mutation-verified; both gates green

## Resolution — implemented 2026-08-27

The design above landed as written, with one deviation and two things found by running it.

### The deviation: OCI is a composite of indices

The design refused composition of indices and made OCI one average of a summed integrand, on
the linearity of time-averaging. That is arithmetically right and structurally impossible here.
Aeration and mixing energy are read **once per tank** — five bindings each — while pumping,
sludge and carbon are read once for the plant. One integrand over one binding cannot hold both
multiplicities: `V` and `kLa` would have to mean five things at once inside a tree whose leaves
are single symbols.

So `wf:CompositeIndex` was minted: an index whose value is a weighted sum of other indices'
values, each term a `wf:IndexTerm` carrying `wf:termIndex` and `wf:termWeight`. The refusal
survives where it was actually aimed — **no index's expression tree may reference another
index's value**, which `cq217` checks — and the composition sits outside the tree, in the same
place the statistic does. `cq216` refuses a composite of composites, so the nesting is one deep.

The weights are dimensioned (5 kW⋅h/kg SS, 3 kW⋅h/kg COD), so the sum typechecks term by term
rather than only at the end.

### Two bugs the indices exposed

- **A held forcing read one sample late, for the whole run.** `Forcing.value` matched a sample
  time by `==`, and a time reached by `numpy.arange` differs from the same time parsed out of
  the file by about 3e-7 days. Every zero-order-hold lookup landed on the sample *before* the
  one it wanted — a fifteen-minute lag through every dynamic run there has ever been. A match
  is now within `SAME_INSTANT`, a tenth of a second in days. Nothing caught this before because
  no run had a dynamic forcing and a published number to compare against at the same time.
- **A composition coefficient that was algebra silently read as zero.** `_composition` took
  `wf:numericValue` and defaulted to `0.0`, which was true of every row until Kjeldahl nitrogen
  and biodegradable COD arrived with `wf:definedBy` rows (`i_XB`, `i_XP`, `1 − f_P`). Those are
  now resolved, at the **family** tier: what a component is made of is a fact about the
  component, not about a model holding it, so a settler totalling nitrogen reads the same
  `i_XB` a reactor does.

### What the pipeline gained

`extract` reads the reported indices (following a composite to its terms), their statistics and
every binding that applies to the configured model. `build` resolves each binding to a canonical
`Slot` or to a constant, and `System` gains `reported` and `index_bindings`. `check` gains two
blocking findings — a binding naming a variable no model carries, and an index symbol left
unbound — both before the integration rather than after it. `record` writes the reported slots
as extra columns beside the states and stamps the series with the configuration's interpolation
rule. `evaluate` is the new sixth stage: it reads that file, keeps the window, evaluates each
integrand at every sample through the *same* operator table the right-hand side compiles
through, sums over the index's bindings, applies the statistic, converts, and writes one value
node per index.

The unit conversion is the part that earns its keep. An index's integrand computes on the
product of its leaves' scales and is read on the scale its own unit declares; nothing states the
factor, it is walked. EQI comes out g PU/d and is read in kg PU/d (×1e-3); mixing energy comes
out in kilowatts and is read in kW⋅h/d (×24). Branches of a sum, a minimum or a conditional that
disagree on scale are refused — which is what forced `unit:KiloW` into the vendored QUDT subset,
so the mixing conditional's zero branch is `0 kW` and not `0 kW⋅h/d`.

### Files

`core/evaluation.ttl` and `domain/performance.ttl` are new, `examples/bsm1-benchmark.ttl` holds
the eight configurations and about forty-five bindings, and `waterframe/evaluate.py` is the new
stage. Thirteen CQs (`cq208`–`cq220`), each mutation-verified.
