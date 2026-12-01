# Design the time-and-dynamics domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** [[w14-ground-waterframe-in-real-bfo]]
- **map:** [[map]]

## Question

WaterFRAME has no temporal vocabulary at all. Not one triple mentions time, and BFO's
temporal regions are not stubbed in any module. Everything dynamic is blocked on this:
influent forcing, result series, control intervals, the BSM1 evaluation window.

The domain to design, whole:

- **BFO temporal regions vs. OWL-Time.** `.tasks/todo.md` records the intended bridge — BFO
  temporal regions are the occupants, OWL-Time is the position and Allen-relation layer.
  That was a plan, never built. Is OWL-Time imported, MIREOT-extracted, or skipped entirely
  in favour of BFO plus literals?
- **Series.** A 14-day influent file at 15-minute resolution, and a result trajectory. The
  locked decision is that these stay external, referenced by URI. What names them in the
  graph, what says which column is which variable, and what asserts a series' resolution,
  span and units without materializing a single sample?
- **Forcing.** What drives a boundary — an influent time series applied at a plant inlet.
  Is a forcing an information artifact about a process, or a claim about the world?
- **The three weather files.** Dry, rain and storm are three alternative forcings of the same
  plant. That looks like modality, and modality was ruled out of scope. Check whether it
  really is, or whether a forcing can carry the distinction without a scenario machinery.
- **Intervals a run occupies.** Stabilisation window, evaluation window, control interval,
  output step. Which of these are temporal entities and which are just configuration numbers.

Landing this domain means a module, competency questions, negative controls, both gates green.

## What [[w1-bsm1-in-todays-vocabulary]] hit

The plant boundary has no representation. `wf:ModelInterface` requires exactly one
`wf:interfaceFrom` at a `wf:ModelOutletPort`, and BSM1's influent is a file — so reactor 1's
inlet is fed by nothing the graph can name. A forcing is not just a series with a URI; it is
a series standing where an upstream model port would be, and it has to satisfy whatever a
port satisfies. The attaching end belongs to [[w12-flowsheet-joins-domain]].

## Decisions so far

Grilling, 2026-08-05 (JD). The design is settled; building it waits on
[[w14-ground-waterframe-in-real-bfo]], which this session surfaced and graduated.

**Backbone.** No OWL-Time — its Allen relations are query vocabulary BSM1 never asks
for, and its calendar-clock machinery (day-of-week, time zones, reference systems) has
no subject here; BSM1 time is a day count from run start. BFO 2020's own temporal layer
is used directly once w14 lands, with zero stubs: temporal region (BFO_0000008),
one-dimensional temporal region (BFO_0000038), temporal interval (BFO_0000202),
zero-dimensional temporal region (BFO_0000148) and temporal instant (BFO_0000203) —
instants in, JD's call, for control events — plus *occupies temporal region*
(BFO_0000199), *has temporal part* / *temporal part of* (BFO_0000121/139) and
*precedes* / *preceded by* (BFO_0000063/062). Positions come in two flavors: offsets
and durations as quantity values with time units (the w3 numeric machinery; the QUDT
subset gains `quantitykind:Time` and DAY/HR/MIN/SEC), calendar positions as
`xsd:dateTimeStamp` literals, which SOSA's own time properties already speak.

**Series.** A time series is an information content entity whose samples stay external
at a URI; the graph states shape, never samples — the `wf:cellCount` precedent.
Resolution and span are functional quantity values on the series.

**Columns.** Reified declarations, one per column: header-name literal, unit, and a
target that is a model symbol **or** a world-side measurable quantity. The unit's
dimension must match the target's quantity kind — the dimensional check
`units-shapes.ttl` runs for values, hoisted to columns. Column order lives in the
file's header row, never in the graph.

**Two defined classes of series**, told apart by their column targets: sensor series
(columns about quantities) and model series (columns about symbols). The extraction
bridge is exactly where a quantity-target becomes the symbol that represents that same
quantity — the payoff of the BFO choice. Provenance (supplied / extracted / generated)
rides PROV edges, not subclasses: a sensor series is derived from its SOSA
observations, a model series from the sensor series it was extracted from, and BSM1's
supplied files skip the middle.

**Forcing is a class of time series, not a role** — revised from the grilling's first
answer once BFO got real: *bearer of*'s range is specifically dependent continuant, and
a generically dependent continuant bears nothing. Defined by use: a series is a forcing
by standing where an upstream model's outlet port would stand. Primitive until
[[w12-flowsheet-joins-domain]] mints the supply edge, definable over it then — JD's
condition is that it stay use-defined, never an intrinsic kind. The three weather files
were checked against the out-of-scope scenario ruling: three series, three runs,
nothing modal; the ruling stands untouched.

**Intervals.** The evaluation window is a temporal interval individual, a temporal part
of the run's interval, positioned by two offset quantity values (7 d, 14 d) relative to
the containing interval's start. An interval earns entityhood when something is *about*
it — results average over the evaluation window and the tier-0/2 gates cite it.
Stabilisation (100 d), warm-up (14 d), sampling (15 min), sensor classes (0/5/30 min)
and actuator response (4 min) are configuration numbers, not entities; the control
interval goes to w8 under the same criterion.

**Sensor seam, landed lean.** A slice of `Inf_dry_2006.txt` translated into SOSA
observations; a sensor series derived from them; a model series derived from that; CQs
walk the whole chain observation → sensor series → model series → forcing. Stays fog,
graduating to the map's Not yet specified: resampling and gap handling,
calendar-to-offset alignment as a declared relation, and column-to-column
correspondence between a sensor series and what is extracted from it — all need a real
dataset to design against.

**Module.** New `ontology/core/time.ttl` plus `shapes/time-shapes.ttl`, wired into the
closure. CQs from cq98, roughly nine: a series classified from its column targets; the
derivation chain reaching the water quality; the evaluation window as temporal part with
its offsets; transitivity of temporal parthood and of *precedes*; every forcing a time
series. Negatives: a mixed-target series classifies as neither kind; no series with two
resolutions; a dimension-mismatched column trips the shape (verified by mutation —
shape regressions remain uncommitted, [[w13-shape-regression-harness]] owns that).

**Inheritance.** w7 gets intervals, *occupies*, positions and the forcing class; w8
gets instants for control events; w12 gets the forcing class and owes the supply edge
plus the completeness check — a forcing must supply every symbol the inlet demands.

### Shipped (2026-08-05)

- `ontology/core/time.ttl` landed against real BFO with zero stubs — every temporal
  IRI (`BFO_0000008/038/148/202/203/121/139/199/062/063`) used directly, no
  declaration, matching the post-[[w14-ground-waterframe-in-real-bfo]] convention.
  `wf:TimeSeries` (an information content entity, also aligned to `prov:Entity`),
  `wf:SeriesColumn` (header, unit — reusing `core/units.ttl`'s existing
  `wf:hasUnit` rather than minting a second one — and a functional `wf:columnTarget`
  over the union of `wf:MeasurableQuantity`/`wf:SymbolDeclaration`), `wf:hasResolution`
  and `wf:hasSpan` as functional quantity values, `wf:Forcing` left primitive under
  `wf:TimeSeries` exactly as the grilling specced it. `wf:startOffset`/`wf:endOffset`
  are the two new WaterFRAME-native properties, functional and domain-restricted to
  `BFO_0000202` (temporal interval) — BFO has no notion of "how far into a
  containing interval," so this is genuinely new vocabulary, not a stub.
- `wf:SensorSeries`/`wf:ModelSeries` are defined with `someValuesFrom` only, not
  `allValuesFrom` — the same pattern `core/model.ttl`'s `StateModelVariable`/
  `ModelParameter` already use — because `test-cqs.sh`'s OWL-RL harness cannot
  forward-derive class membership through a universal restriction. One correction
  to the grilling's own wording surfaced during the build: a series that mixes a
  world-side-targeted column and a symbol-targeted column does **not** classify as
  neither kind under `someValuesFrom` semantics — it classifies as **both** at
  once, since the two existentials are independently satisfiable across different
  columns. `owl:disjointWith` between the two classes is asserted for documentation
  but doesn't catch this under OWL-RL either. The homogeneity check that actually
  fires is `ontology/shapes/time-shapes.ttl`'s
  `wf:SeriesColumnTargetHomogeneityShape` — verified by mutation (a temporary mixed
  series inserted into `instances_time.ttl`, `test-cqs.sh` run to confirm the shape
  reports `Conforms: False` with a violation naming the series, then reverted before
  committing). A second shape, `wf:SeriesColumnUnitAgreementShape`, hoists the
  dimension check from `units-shapes.ttl`'s value/symbol pattern to columns, handling
  both target sides (`wf:hasQuantityKind` directly for a `MeasurableQuantity`,
  `wf:hasUnit`/`qudt:hasQuantityKind` for a `SymbolDeclaration`) — verified the same
  way, with a column carrying a time unit against a flow-rate target.
- The sensor-seam chain rides `prov:wasGeneratedBy` (sensor series ← its SOSA
  observation) and `prov:wasDerivedFrom` (model series ← the sensor series it was
  extracted from), both reused as-is from the vendored PROV extract — no new
  subproperties, per the grilling's "provenance rides PROV edges, not subclasses."
  The one alignment axiom needed was `wf:TimeSeries rdfs:subClassOf prov:Entity`.
  Column-to-column correspondence between a sensor series and what's extracted from
  it stayed fog, as specced — not built.
- `quantitykind:Time` and `unit:SEC`/`MIN`/`HR`/`DAY` added to
  `ontology/imports/qudt-units-subset.ttl` (dimension vector `A0E0L0I0M0H0T1D0`,
  multipliers 1/60/3600/86400 relative to the second). `ontology/imports/bfo-core.ttl`
  added to `test-cqs.sh`'s `--ontology` list — it was missing there even before this
  ticket, so OWL-RL had never been materializing BFO's transitive/inverse temporal
  axioms for any prior module either; the gap only became visible once a CQ
  (transitivity of *temporal part of*, of *precedes*) needed it.
- Nine CQs, `cq98`–`cq106`: positive classification of a sensor series and a model
  series from their column targets; no series with two resolutions; every forcing a
  time series; the evaluation window's two offsets; a column's unit reaching its
  target's kind through `wf:broaderKind`'s property chain; transitivity of *temporal
  part of* and of *precedes* (each via a three-level chain where only the two
  adjacent links are asserted); the full derivation chain from a model series back
  through its sensor series and observation to the feature of interest.
  `ontology/tests/instances_time.ttl` reuses the existing ammonium sensor scenario
  (`wf:Obs_NH_aer`, `wf:S_NH_aer`, `wf:ASM1_S_NH`) rather than inventing a second
  one, so the whole chain walks one coherent story.
- Both gates green: `./validate.sh` consistent and satisfiable; `./test-cqs.sh`
  104/104 CQs pass, SHACL conforms.
