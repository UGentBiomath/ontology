# Build the pipeline, and run the minimal plant end to end

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude
- **blocked by:** —
- **map:** [[map]]

## Question

[[w19-pipeline-stage-contracts]] fixed the stages and what each hands the next, and left a plant
to build from. Nothing reads either yet.

The contract is `docs/simulation-pipeline.md` in the `UGentBiomath/WaterFRAME` superproject; the
plant is `ontology/examples/minimal-plant.ttl` in this repo, with its influent file beside it.
The code goes in the superproject as `waterframe/`, because a submodule cannot depend on the
project that contains it and `instances_binding.ttl` already commits to `python:waterframe.…`
as a solver locator.

What has to end up true:

- `extract`, `check`, `build`, `run`, `record` exist and each of them runs. **No stage exists
  that does not run on this fixture** — no slot designed in for a future, no passthrough, no
  empty registry with a loop around it. That rule is what the previous attempt's
  `src/simulation/` broke, in three of its six stages.
- The minimal plant integrates: nine states — two in the aeration tank, six across the tank in
  series, one in the controller — from the initial conditions the graph supplies, driven by the
  influent file, with the recycle closed and the controller adjusting the return flow.
- Only `extract` imports rdflib. `run` is a pure function of the System.
- A golden Extract fixture, committed next to the test that diffs it, so that a change in how
  the graph is read is visible as a diff rather than as a number moving.
- The solver provider roster is emitted as Turtle by the pipeline and merged into the input graph
  before `extract`, and one test asserts it satisfies the same shapes.

Deliberately out: any tear or fixed-point machinery, hybrid integration and the switching latch,
sympy. Each is argued in the contract document; none is deferred work, and reopening one means
reopening that argument.


## Resolution (2026-08-25)

**The pipeline runs, and the minimal plant integrates.** `waterframe/` in the superproject holds
one module per stage — `extract`, `check`, `build`, `run`, `record` — plus `solvers` and a
`pipeline` assembler. Nine states: two in the aeration tank, six across the three control volumes
of the tank in series, one in the controller. The closed loop holds the aeration tank's biomass on
its 3000 g COD/m3 setpoint, substrate falls from 410 in the influent to 0.53 leaving the last
volume, and the dynamic run tracks the influent file for a fortnight. Fifteen tests, all stages
exercised on that one fixture.

**Two build steps the contract did not have.** JD's call that component expansion is a **fifth
build step**, not fixture content. Every family in the plant is generic in the transported
component; the plant carries two, so the flowsheet is instantiated twice over and the reactors'
two states become six across three volumes. What makes it a step rather than a guess is that the
roster and the test both come out of the graph: the roster is the tracked state symbols of the
biokinetic families in the model, and a symbol expands exactly when its quantity kind is one a
component's kind reaches by `wf:broaderKind` — so [[w15-model-expression-domain]]'s substance axis,
minted to catch a dimensional error, turns out to be what tells a generic concentration from a
particular one. Beside it sits the **aspect binding**: a biokinetic aspect supplies, per component,
the sum of its processes' rates weighted by their stoichiometry, and the hydraulic aspect beside it
consumes that at whichever of its symbols carries the matching generic rate unit. The same binding
identifies the two aspects' states, which is why a tank's substrate is one number called `C` by the
balance that integrates it and `S` by the rates that drive it. Both are now items on
`core/simulation.ttl` §7 and steps in `docs/simulation-pipeline.md`.

**Wiring is ports pointing at ports, conversions named only where they convert** — JD's call
against declaring an interface per stream. `wf:portModeledBy` was already in `core/model.ttl` and
unused; with it, a stream's model-side edge is derived rather than restated, which is the argument
w7, w8 and w9 each used against an entity that can disagree with the closure of the edges. A
downstream inlet variable takes the upstream outlet variable of the same component whose quantity
kind it shares; where the conversion is not the identity a `wf:ModelInterface` declares it and its
mappings win. The minimal plant needs none, which is the first evidence that identity is the common
case and a declared conversion the exception.

**The fixture could not be read, in four ways, each now fixed.** No model-side wiring at all, so
fifteen parameters had no source and nothing could build. The controller's signals hung off the
**device** rather than off its model variables, which `wf:readsVariable`'s own domain forbids and
which `cq147` was silently missing. `wf:CSTR_Q` was typed `wf:StateSymbol` — the throughflow is
supplied, not solved for, and a state with no balance would have integrated against an undefined
derivative. And the steady-state configuration named no influent at all, so the plant washed out;
it now carries a constant influent held for a hundred days, which is what the contract says a
steady state is. Three of the four were found by `check` rather than by reading, which is the
severity split earning its keep on its first fixture.

**Absent and zero are told apart, and which one an unsupplied component counts as is a policy** —
JD's call. The influent file states flow and substrate and says nothing about biomass; by default
that is a warning and the component enters at zero, under `strict` it blocks. The graph does not
have to carry a column of zeros for every component a stream does not contain, and a genuinely
missing inlet still stops a run.

**A forcing column names the component it carries.** `wf:ForcingCompletenessShape` counted generic
symbols, which no column can answer once a port stands for two components; it now accepts a column
whose target is a component the port's symbol stands for, and which components a particular run
leaves unsupplied moved to `check`, where run-relative questions belong.

**The solver is reached through its locator.** No SUNDIALS here and no scipy in the superproject,
so `wf:lsoda` is minted beside `wf:cvode` and `wf:rk4`, scipy is added, and the pipeline emits its
own provider roster as Turtle — merged into the graph before `extract`, and held to
`simulation-shapes.ttl` by a test. `build` resolves the named solver to a provider and `run`
imports what the locator names, so the locator is load-bearing rather than decorative.

**What did not work.** The two-run chain does not round-trip: `record` writes the nine final states
into one run parameter set because that is the only shape the graph allows, and reading it back
collapses three volumes to one number and hands the aeration tank the wrong one.
[[w23-per-model-run-tier-values]] has the evidence appended; per-model and per-cell turn out to be
one gap rather than two, since both fail on the same missing coordinate. Until it lands, the
dynamic configuration starts from its own declared initial state.

**Limits worth naming.** The component roster is per plant and assumes one biokinetic family;
BSM1 has one, so nothing is blocked, but a plant with two would need the roster to become per unit.
Nothing here has been held to a number from the benchmark — the arithmetic is checked against the
fixture's own algebra worked by hand, which is what a minimal plant can prove.
[[w22-bsm1-plant-in-current-vocabulary]] is what turns that into tier 0 and tier 1.

Both gates green, 174 CQs. `wf:mini_dynamic_config` runs in under a second.
