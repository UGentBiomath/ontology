# Teach the pipeline the tank, and drain one dry

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-09-02)
- **blocked by:** [[h1-storage-domain]]
- **map:** [[map]]

## Question

[[h1-storage-domain]] lands the vocabulary; nothing is done until it runs. A single tank,
filled and drained dry, is a complete demonstration of every decision in that ticket.

What the superproject's pipeline has to learn:

- **A family with two balances.** Every family so far differentiates one state per control
  volume; a tank differentiates `V` and `M_i` per component.
- **`wf:lowerBoundedBy`.** The compiler turns it into the clamp on the outflow. A tank hitting
  empty is exactly the event `core/simulation.ttl` §7 minted the event-detection solver
  capability for — a conditional stepped over by a fixed-step integrator returns a plausible
  wrong answer rather than an error. Whether the graph should *require* an event-detecting
  provider of a model that declares a bound is this ticket's to decide.
- **`check` learns one finding.** A tank with no overflow port whose inflow can exceed its
  draw will integrate `V` to infinity. Run-relative absence, so `check` and not a SHACL shape.

Conditional compilation itself already exists — w41 used it on the mixer.

## Owed from [[h1-storage-domain]]

Two checks that ticket left, to be discharged here before the run:

- **Mutation-verify `cq259`, `cq261` and `cq264`.** The other seven are done. Batching works:
  six mutations in one gate run each flipped exactly their target. These three conflict with
  that batch rather than with each other — remove `wf:lowerBoundedBy` from `wf:TANK_V`, retype
  `wf:CSTR_V` as a state symbol, and type `wf:demo_bufferTank` as a mixer.
  **Mutate on a copy, not in place**: the worktree is shared with two other efforts whose gate
  runs read these same files.
- **Run `./validate.sh`.** Its DL-profile check was red before the storage work, on
  `examples/candidate-a.ttl` / `candidate-b.ttl`, from an undeclared `prov:wasAttributedTo` in
  concurrent design-studies work. Attribute the red before believing it.

## What "done" looks like

A fixture under `ontology/examples/` with one tank, integrated through the pipeline, whose
volume rises, falls, reaches the bound and stays there without the concentration going
undefined. Pipeline tests beside the existing ones; both gates green.

## Resolution

A tank fills, spills, drains and holds at its floor, integrated end to end through the
pipeline. `ontology/examples/tank.ttl` is one 10 m³ vessel on a constant 12 m³/d draw, fed
at 24 m³/d for a day and then not, over a two-day horizon.

**Two balances needed no pipeline code.** `_derivative_for` already keys on
`wf:derivativeOf`, so a family declaring `dV/dt` and `dM/dt` binds both without the compiler
knowing a family may differentiate more than one state. Confirmed by the run, not by reading.

**The bound is enforced in the graph, not by the compiler.** The ticket presumed the compiler
turns `wf:lowerBoundedBy` into a clamp on the outflow; it cannot. Clamping only the bounded
state's derivative drains `M` while no water leaves and sends the concentration negative, and
nothing generic tells the compiler which terms of a right-hand side are the outflow.
Solver-side enforcement is hybrid integration, which `run.py` does not do. So a new derived
symbol `wf:TANK_Q_draw = if V > V_min then Q_out else 0` says it in the family, where the only
knowledge of *which* term a bound stops exists, and both balances read the draw through it
rather than through the flow asked of the vessel. `cq277` makes that non-optional: no state
may declare a bound that no conditional in the algebra ever tests it against.

**Event detection needs no new rule.** `check._supply` already blocks a model carrying a
conditional when no provider of its solver detects events, and `cq277` forces a declared bound
to be written as a conditional. Between them the requirement the ticket asked about is already
enforced, so it was not restated.

**The named `check` finding was already dead.** A tank with no overflow port cannot exist —
[[h1-storage-domain]] put the overflow in the family — and a missing `V_max` is caught by
`_unfed`. `check._floors` blocks instead on a state whose initial condition sits below the
bound it declares: genuinely run-relative, since bound and initial condition are both values
no configuration knows until it has picked its parameter sets, and such a run is held at the
bound from its first step.

`wf:lowerBoundedBy` reaches the pipeline through one line in `extract.py` and is read only by
`_floors`; the conditional compilation w41 built carries the rest.

**Verified trajectory.** V rises 2 → 10 at 12 m³/d, reaching capacity at t=0.667 d; holds at
10 while spilling, M climbing toward the feed concentration; the feed stops at t=1 and V falls
at 12 m³/d to V_min=0.5 at t≈1.79 and stays. `min V = 0.4999999991`, `max V = 10.0000001718`,
both inside rtol 1e-8. C stays defined the whole way down.

**Owed items discharged.** `./validate.sh` green — the earlier red was concurrent
design-studies work, since fixed. All three mutations confirmed on copies: removing
`wf:lowerBoundedBy` from `wf:TANK_V` flipped only `cq259`, retyping `wf:CSTR_V` only `cq261`,
typing `wf:demo_bufferTank` as a mixer only `cq264`.

**Gates.** `validate.sh` exit 0; `test-cqs.sh` 280 CQs, 0 failures (`cq277`, `cq278` new).
`uv run pytest tests` 46 passed, 6 skipped against the pinned submodule — the six skips are
`tests/test_tank.py`, which skips itself when the checkout has no `tank.ttl`, so the pinned CI
job stays green until the submodule is bumped; all six pass against this worktree.
