# Make a dynamic run finish in minutes rather than hours

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

[[w26-run-the-bsm1-plant]] reached tier 1 by root-finding, because integrating is impractical.
BSM1's plant is 195 states (197 under control) and stiff, so LSODA re-derives its Jacobian by
finite differences — 195 extra right-hand-side calls each time. One call costs about 0.9 ms, so a
Jacobian costs a fifth of a second and a one-day run took 103 s over 1054 steps. The dry-weather,
storm and rain protocols are 14 days each, from a 100-day steady state, over eight configurations.

The cost is in how a right-hand side is evaluated: `System.environment` rebuilds a dictionary keyed
by `Slot` objects at every call and walks a closure per slot in topological order. Nothing about
that is wrong; it is the straightest reading of what `build` produces, and it is what made the
pipeline testable against hand-worked arithmetic.

What to decide is where the speed comes from, and what it costs in legibility:

- evaluating into a flat array indexed by position rather than a dict keyed by `Slot`, with the
  ordering `build` already computes as the index map;
- handing the solver the Jacobian's sparsity — a plant's balances are local, so the matrix is
  nearly banded — which needs a solver that accepts one, and `wf:SolverProvider` currently names
  LSODA;
- whether any of this belongs in `build` at all, or in a compilation step after it that `run`
  reads, so the slot-keyed form stays the one tests assert against.

Whatever is chosen has to leave the tier-1 comparison in `tests/test_bsm1.py` passing unchanged.
