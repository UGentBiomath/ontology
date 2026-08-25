# Build the pipeline, and run the minimal plant end to end

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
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
