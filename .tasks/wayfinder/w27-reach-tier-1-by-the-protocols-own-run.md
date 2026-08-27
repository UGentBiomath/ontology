# Reach tier 1 by the protocol's own run

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

[[w26-run-the-bsm1-plant]] fixed the nine things the pipeline could not do and showed the plant's
fixed point matches the published steady state to 0.004% on both loops. It did **not** meet tier 1.
The bar is the protocol's own procedure — 100 days of constant input from the benchmark's initial
state — and that run does not finish in usable time.

The measurement: BSM1 is 195 states open-loop, 197 closed, and stiff, so LSODA re-derives its
Jacobian by finite differences — 195 extra right-hand-side calls each time. One call costs about
0.9 ms, so a Jacobian costs a fifth of a second; a one-day run took 103 s over 1054 steps. The
dynamic protocols on top of this are 14 days each, from that steady state, over eight
configurations.

The cost is in how a right-hand side is evaluated: `System.environment` rebuilds a dictionary keyed
by `Slot` objects at every call and walks a closure per slot in topological order. Nothing about
that is wrong; it is the straightest reading of what `build` produces, and it is what made the
pipeline testable against hand-worked arithmetic. Profile it before choosing — the millisecond has
not been attributed to dictionary construction, closure dispatch or the arithmetic itself.

What to decide is where the speed comes from, and what it costs in legibility:

- evaluating into a flat array indexed by position rather than a dict keyed by `Slot`, with the
  ordering `build` already computes as the index map;
- handing the solver the Jacobian's sparsity — a plant's balances are local, so the matrix is
  nearly banded — which needs a solver that accepts one, and `wf:SolverProvider` currently names
  LSODA;
- whether any of this belongs in `build` at all, or in a compilation step after it that `run`
  reads, so the slot-keyed form stays the one tests assert against.

What has to end up true is the bar w26 was written for, reached the protocol's way: `run` over the
steady configuration, 100 days, from the benchmark's initial state, reproducing the published
steady state to within 1% on both loops — and the existing fixed-point comparison in
`tests/test_bsm1.py` still passing beside it.
