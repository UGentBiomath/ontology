# Design the simulation-as-activity domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** [[w3-numeric-grounding-domain]], [[w4-time-and-dynamics-domain]]
- **map:** [[map]]

## Question

Nothing in `ontology/` knows that a model can be *run*. There is no run, no configuration,
no result, no reproducibility claim.

The domain to design, whole:

- **What a simulation run is, in BFO terms.** It is an occurrent — a computation that
  happened, with a start, an end and an agent. `bridges/observation.ttl` already grounds a
  `sosa:Observation` as a BFO process; a run is the same shape with a model where the sensor
  was. Push on that analogy until it breaks: an observation is *caused by* its feature of
  interest, a simulation is not.
- **Run configuration.** Solver choice, tolerances, output step, stabilisation and evaluation
  windows, which forcing was applied, which parameter set was used. Which of these are part
  of the run's identity — rerun with a looser tolerance and is it the same run?
- **What a result is.** A trajectory of state variables over an interval. `core/model.ttl`'s
  `wf:StateModelVariable` `representsStateVariable` a real quality of a real tank, so a
  simulated value and a measured value are about the very same quantity. That is the payoff
  of the BFO choice — decide whether a simulated result therefore *is* a `sosa:Observation`
  with a model as procedure, or whether conflating the two is exactly the error to avoid.
- **Granularity and retention.** The locked decision keeps series external. So what is in the
  graph — the run, its configuration, its provenance and a pointer? Summary statistics?
  Nothing per timestep?
- **Reproducibility.** What must be recorded for someone to rerun this and get the same
  numbers: model version, parameter set, forcing file hash, solver, code version.
  `bridges/provenance.ttl` and PROV-O are the material; the previous effort's note about
  staleness detection via input links and run timestamps is worth reconsidering here.
- **Solver-facing metadata.** ODE vs DAE, index, stiffness — flagged unmapped at
  `core/model.ttl:640`. The locked decision is a small declared hint, not OntoCAPE's taxonomy.
  Decide the minimum an assembler needs to pick a solver.

Landing this domain means a module, competency questions, negative controls, both gates green.

## Resolution

`ontology/core/simulation.ttl` and `ontology/shapes/simulation-shapes.ttl` landed;
nine CQs `cq107`–`cq115`; both gates green.

**A run is a sibling of an observation, not a kind of one.** `wf:SimulationRun` is a
BFO process and a `prov:Activity`, and `owl:disjointWith sosa:Observation`. The
analogy breaks on causation: an observation's result is caused by its feature of
interest, a simulation's by the model and the solver, and conflating them leaves a
query for what is known about a tank unable to tell measurement from output. The two
still meet where it pays — at `wf:representsQuantity`, where a simulated variable and
a measured value are about the same world quantity — and that join needs no
subsumption. No `sosa:Result` for a simulation, and no new result class at all.

**The configuration carries the identity, the run is just an event.** `wf:RunConfiguration`
is an ICE holding model, parameter set, forcing, solver, tolerances, output step,
horizon and evaluation window. That dissolves the ticket's identity question rather
than answering it: every execution is a distinct process, so no two runs are ever the
same run, and what has an identity worth arguing about is the configuration — whose
identity is its declared content. The run never names a model itself
(`wf:configuredModel` sits on the configuration), so two runs sharing a configuration
are about one model by construction. `wf:hasRunConfiguration` is a subproperty of
`prov:used`, so a generic provenance tool traverses a run without knowing WaterFRAME.
This also gave `wf:RunParameterSet` the run it had been dangling without since w6.

**One correction to `core/time.ttl`.** w4 wrote that an evaluation window is a temporal
part of "the interval a run occupies" — but `obo:BFO_0000199` has domain *process*, so
read literally that is wall-clock execution, and BSM1's days 7–14 are not a temporal
part of three minutes on a Tuesday. Simulated time and wall-clock time are different
intervals. The window is now a temporal part of `wf:hasSimulatedHorizon`; wall clock
rides `prov:startedAtTime`/`endedAtTime` and parents nothing. The offset machinery was
right, only its container was wrong; `wf:BSM1_RunInterval` renamed to
`wf:BSM1_SimulatedHorizon`, `cq102` and `cq104` updated.

**Retention: the graph holds what one run hands another, files hold what only people
and plots consume.** A trajectory stays external behind `wf:samplesLocation` — nothing
downstream reads it as input. A steady-state result is *in* the graph, because BSM1's
protocol starts every dynamic run from it: `wf:producedParameterSet` (subproperty of
`prov:wasGeneratedBy`) makes one `wf:RunParameterSet` the steady-state run's output and
the dynamic run's configured input, so what a run began from is an edge rather than a
transcription of ~100 numbers. `wf:InitialCondition` was already defined over exactly
that shape and needed no change.

**Dynamic is defined, steady-state is primitive.** OWL-RL forward-derives a forcing's
presence, not its absence, so `wf:DynamicRun` is defined off
`wf:hasRunConfiguration`/`wf:hasForcing` and `wf:SteadyStateRun` is primitive with a
shape catching one that carries a forcing anyway.

**Solver: selection declared, characterization absent.** `wf:solver` points at an
individual of `wf:Solver` — the same roster pattern `wf:ModelFamily` uses — and a
registry resolves the name. Differential index, stiffness and linearity get no term;
the note at the foot of `core/model.ttl` stands unchanged. Seam recorded on
[[w9-executable-binding-domain]]. Tolerances are bare literals, not value nodes: a
relative tolerance is a property of a numerical method, not a quantity of anything in
the world, and inventing a kind for it would launder a non-quantity through machinery
w3 built for physical ones. Output step and horizon *are* value nodes — they have units.

**PROV extract extended** by three terms via `support/build-imports.sh` —
`prov:SoftwareAgent`, `prov:startedAtTime`, `prov:endedAtTime` — rather than hand-typed
stubs, still DL-clean. One native property, `wf:contentHash` on `wf:TimeSeries`: a
file's contents can change under a fixed URI and the whole numeric bar rests on the
influent file being byte-identical, so a changed file becomes a different entity.

**Performance indices deliberately not minted.** No `EQI`, no `OCI`, no violation count.
Surveying `domain/compliance.ttl` showed the map's fog patch conflates two things: a
violation count really is that module's `wf:QualityLimit`/`wf:unmetLimit` machinery,
but EQI and OCI are weighted aggregates over an evaluation window and are neither
limits nor crossings. This module supplies the window and the generative edge; what an
index is a value *of* is the other side of the seam.

**Shapes verified by mutation**, not assertion: a steady-state run given a forcing, a
configuration naming no model, and a dynamic run with no horizon or window each fire a
`sh:Violation`; an unpinned forcing fires a `sh:Warning`, which keeps an exploratory
run against an unhashed file legal while still saying it cannot be reproduced.

One query bug the harness caught and worth recording: `cq115`'s first form walked
`prov:wasGeneratedBy` unconstrained and matched the steady-state parameter set — the
one result that is *supposed* to hold numbers. Constraining it to `wf:TimeSeries` is
what makes it a retention check rather than a contradiction of the retention rule.
