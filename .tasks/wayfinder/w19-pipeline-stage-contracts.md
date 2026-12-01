# Design the pipeline's stages and what each hands the next

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Claude (closed 2026-08-25)
- **blocked by:** —
- **map:** [[map]]

## Question

The graph's declared surface is now closed on everything a simulation is built from: topology
and joins, families and symbols, stoichiometry, expression trees, control laws, cell partitions,
the solver binding, and — in `core/simulation.ttl` §7 — an explicit list of what the graph does
*not* declare. Nothing reads any of it. There is no code that turns a plant TTL into a run.

[[w9-executable-binding-domain]] closed the seam this waited on, and its boundary section is
this ticket's input: everything on that list is a stage's job, and everything off it is a read.

The domain to design, whole:

- **The stages.** What are they, and what is the smallest set that gets from a plant TTL to a
  trajectory? Reading the graph, resolving the parameter tiers, expanding cell counts, ordering
  or tearing the flowsheet, compiling expression trees, integrating, writing results back.
  Which of these are separable and which only look separable.
- **What each hands the next.** The intermediate representations. A stage boundary that cannot
  be described without naming a Python class is not a contract.
- **Where the graph stops being read.** Once compiled, does anything still consult the graph, or
  is the run a pure function of one extracted structure? The second is testable and the first
  is not.
- **The tear.** w9 ruled that computation order, recycle detection and tear placement are the
  pipeline's alone and declared nothing. This is where that promise is kept — the heuristic, the
  fixed-point strategy for steady state, and how a torn loop's convergence is reported.
- **The latch and the event loop.** A switching controller's held branch is runner state
  ([[w8-control-and-actuation-domain]]); halting at a crossing, switching and restarting is the
  runner's half of hybrid integration. Where both live among the stages.
- **What is verified where.** Both gates test the graph. Nothing yet tests that code reading the
  graph reads it correctly, and the fixture manifest at `ontology/tests/instances_binding.ttl`
  is the first thing a registry has to agree with.

The numeric bar on the map is what this is ultimately held to, but this ticket is the shape of
the thing, not tier 0.

## Resolution

**Four stages, three intermediate representations**, and the seam that fixes the count is a
reading of `core/simulation.ttl` §7 rather than a taste for stage sizes:

```
graph ──extract──▶ Extract ──check──▶ findings
                      │
                      ├──build──▶ System ──run──▶ Trajectory ──record──▶ graph + file
```

`extract` and `record` are **translations**; `build` and `run` are the only stages that decide
anything. Every item on §7's list of what the graph does not declare falls in `build` or `run`,
and neither `extract` nor `record` decides anything that is not on it. §7 is not a list of
caveats — it is the job description of the two middle stages. The contracts are written up at
`docs/simulation-pipeline.md` in the superproject.

**The graph is read once.** Only `extract` holds an rdflib graph; `record` writes into one and
never reads. Everything between is a pure function of one in-memory structure, which is what
makes "the pipeline reads the graph correctly" a testable claim rather than a diffuse property
of several modules. `build` loads the forcing files so `run` is pure over the System.

**No tear, and the reason is stronger than BSM1.** The premise the ticket inherited was that
recycle detection and tear placement were work waiting to be done. A recycle is a real cycle
over **units** and is not a cycle over **symbols**, for two reasons that are both rulings this
project already made: a tank's outlet composition **is a state**, so the composition edge
running back up a recycle terminates at a state variable and the integrator cuts it; and
[[w12-flowsheet-joins-domain]]'s **flows and never fractions** is what stops the flow cycle,
since recycle and wastage flows are declared numbers or controller outputs that depend on
states. The flowsheet vocabulary therefore *cannot* express an algebraic loop. A hand-authored
expression tree still can, and that is a modelling error: `build` topologically sorts the symbol
graph, and on a cycle it stops and prints the cycle. The sort is the detector, so detection costs
nothing and a fixed-point solver that would never run on the destination's only plant is not
written. JD pushed back on the acyclicity claim in round 1 and was right to — the round-1 answer
rested on BSM1 happening not to have a loop, which is luck; the rulings above are not.

**There is no steady-state stage.** `data/bsm1/parameters.json` → `protocol` specifies 100 days
of constant influent, closed loop, no noise. A steady state is a run with a constant forcing and
a long horizon, so §7's "the strategy a steady state is found by" is kept by a run configuration
rather than by code.

**Hybrid integration is refused, not built.** BSM1 has no discrete events: both loops are PI
with anti-windup, saturation is `min(max(·))`, sensor lag is first-order. The runner checks the
condition `cq162` checks and raises; the latch is designed as runner state and implemented when
a model needs one. JD's call: it comes back into scope directly after BSM1 is satisfied. The
one honest caveat is that `min`/`max` are continuous but not differentiable, which is a
step-size problem at the saturation corner rather than an event problem.

**A fifth thing the ticket did not name: `check`.** Neither gate asks whether a *particular
plant graph says enough to build a simulation from*. `validate.sh` asks whether the ontology is
sound; `test-cqs.sh` asks whether it answers its questions. A plant graph can be consistent,
satisfy every shape, and still be unbuildable. Most of those failures cannot be SHACL shapes
even in principle because they are **run-relative** — "every state has an initial condition" is
only answerable once the run configuration is known, since the run tier can supply what the
family does not. So `check` sits at the `extract`→`build` boundary, produces a report rather
than an intermediate, and splits findings two ways: *blocking* is exactly the set of absences
that would otherwise surface as an exception inside `build`, which gives the severity split a
test rather than a taste; *warning* is what is legitimately absent at authoring time, `cq161`'s
unprovided solver being the case already designed for.

**Compilation targets closures, not sympy.** Nothing needs a symbolic Jacobian once every
algebraic solve is gone. `build` keeps both a named per-symbol closure and one whole-vector
`f(t, y)` assembled from them: the integrator calls the second, and the first is what makes a
wrong number traceable back to a triple, which is where the time goes at tier 1. Codegen is the
upgrade path if the 100-day run is too slow, and it is mechanical.

**`record` writes every run's final state into the graph** and additionally writes samples to a
file for any run with a forcing. The BSM1 protocol is a chain of three runs joined at exactly
that handoff. A run with no forcing is a steady-state run, which `cq107`/`cq108` already
classify, so no term was needed to tell the cases apart.

**The registry never generates ontology content.** The pipeline emits its solver provider roster
as Turtle and that is merged into the input graph *before* `extract`, so purity is untouched and
`check`'s unprovided-solver warning becomes real at runtime. `ontology/tests/instances_binding.ttl`
stays hand-authored test data, and the superproject never writes into the submodule.

**What landed.** `ontology/examples/minimal-plant.ttl` (~940 lines) and its influent file: an
aeration tank, a three-volume tank in series, a point settler, a sludge recycle and a PI
controller holding biomass by adjusting the return flow. Nine states. Four new model-family
individuals — `wf:TanksInSeries`, `wf:PointSettler`, `wf:MiniBiokinetics`,
`wf:SludgeFlowPIController` — and no new class or property anywhere: the fixture is authored
entirely in the vocabulary the previous eleven tickets landed, which is itself the first real
evidence that the declared surface is closed. Every structure the pipeline must handle appears
exactly once, and the point settler earns its place for a reason JD supplied and the ticket did
not anticipate: it is the only unit with **no state at all**, so without it the dependency sort
is trivially a no-op. Six CQs (`cq171`–`cq176`), each verified by mutation; the mutation pass
caught `cq172` counting balances rather than distinct regions, which a `SELECT DISTINCT` fixed.
Both gates green, 174 CQs, 106 dimensional checks sound, and the fixture's two stoichiometric
rows close on COD to 5.6e-17.

Two CQs had to be scoped rather than left alone: `cq138` and `cq152` were unscoped global counts
that a second plant in the graph breaks. Both now name the train they are about. An unscoped
`rows == N` over a shared flat namespace is a latent failure in any CQ that counts, and these
two were the first to be hit.

**One correction to my own round-1 answer**, above: the acyclicity argument.

**What this ticket did not do.** `src/simulation/` in the superproject was to be deleted under
JD's Q8 answer, on the stated premise that its history is in git. It is **untracked and in no
branch's history**, so deleting it is irreversible and the decision was made on bad information.
Left in place, reported.

Tickets raised: [[w20-ci-and-submodule-staleness]], [[w21-build-the-pipeline]],
[[w22-bsm1-plant-in-current-vocabulary]], [[w23-per-model-run-tier-values]].
