# Design the time-and-dynamics domain

- **type:** `wayfinder:grilling`
- **status:** open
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
