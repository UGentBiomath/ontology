# Design the simulation-as-activity domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
