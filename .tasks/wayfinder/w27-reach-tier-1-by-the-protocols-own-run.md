# Reach tier 1 by the protocol's own run

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-08-26)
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

### Where the time goes

Measured, not guessed. One right-hand side over the open-loop plant: 833 ordered slots on top of
195 states, 1.01 ms a call, of which `environment` is 0.70 ms.

- **About 40% of a call is dictionary keying.** 5600 `Slot.__hash__` and 3400 `Slot.__eq__` per
  call — `environment` builds a dict keyed by a four-field frozen dataclass and every leaf closure
  looks a slot up in it. The ordering `build` already computes is an index map, so a flat array
  indexed by position removes essentially all of that. Worth roughly 1.6–2x.
- **The Jacobian is 2.9% dense — 1087 nonzeros — but not banded.** Half-bandwidth is 182 of 195,
  because the two recycles reach across the whole plant, so LSODA's `lband`/`uband` buy nothing.
  Column colouring on the sparsity pattern needs **22** right-hand-side calls where a dense
  finite difference needs 195. Worth roughly 9x.

Together that is 14–18x: the protocol's 100 days goes from about three hours to ten or fifteen
minutes, and a 14-day dynamic run to under a minute.

### What to decide

- **The declared solver is now BDF, and on its own it is slower.** `scipy`'s LSODA wrapper accepts
  a bandwidth and not a sparsity pattern; BDF and Radau accept `jac_sparsity`, so all eight
  configurations name `wf:bdf` and both roster and ontology offer it. Measured over a tenth of a
  day on the open-loop plant: BDF 24.0 s over 233 steps, LSODA 16.9 s over 331 — projecting to
  about 400 minutes for the protocol's 100 days against LSODA's 280. Fewer, more expensive steps.
  **The switch buys nothing until the sparsity pattern is passed**; it is what makes passing it
  possible. Nothing regressed: both gates are green and the fixed-point comparison is unchanged.
- **Where the sparsity pattern comes from.** `build` already knows which slots each derivative
  reaches; the pattern is that reachability projected onto the state vector, so it can be computed
  from the algebra rather than probed numerically at runtime.
- **Where the flat-array form lives** — in `build`, or in a compilation step after it that `run`
  reads, so the slot-keyed environment stays the one the tests assert hand-worked arithmetic
  against.

What has to end up true is the bar w26 was written for, reached the protocol's way: `run` over the
steady configuration, 100 days, from the benchmark's initial state, reproducing the published
steady state to within 1% on both loops — and the existing fixed-point comparison in
`tests/test_bsm1.py` still passing beside it.

## Resolution

**Tier 1 is met, by the protocol's own procedure.** `run` over both steady configurations, 100
days of constant input from the benchmark's initial state, integrated with the tolerances the
graph declares. Every one of the 110 published values matches on both loops: worst deviation
0.0040% open-loop (reactor 5 S_NH, 1.73333 against 1.7334) and 0.0036% closed-loop (effluent
X_ND). The gate is 1%.

The open-loop run takes 32 s and the closed-loop 10 s, against hours before. Both are ordinary
tests now — `tests/test_bsm1.py` holds the protocol run and the fixed-point comparison side by
side, and the whole superproject suite takes 47 s.

### What made it fast

Two changes, and their measured effects are separable.

- **The algebra evaluates over a flat array.** Every slot has a fixed position — states first,
  then constants, then derived slots in computation order — and each leaf closure reads its
  operands by position rather than looking a `Slot` up in a dict. One right-hand side over the
  open-loop plant went from 1.01 ms to 0.293 ms, **3.4x**. `System.environment` still returns the
  slot-keyed instant, computed through the array, so the hand-worked arithmetic in
  `tests/test_pipeline.py` reads the same as before.
- **The solver is handed the sparsity pattern.** It comes from the algebra, not from probing: the
  read graph carried down in computation order and projected onto the state vector. It declares
  3080 nonzeros where the true Jacobian has 1087 — a superset, because both branches of a
  conditional count, which is the safe direction — and colours into **29 groups against 195
  columns**. Over one day at rtol 1e-6, BDF needs 13 905 right-hand-side calls where LSODA needs
  148 698.

Over one simulated day, open loop: LSODA 44.8 s, BDF with the pattern 4.7 s. At the tolerances the
graph declares, 1e-8 and 1e-10, a day is 16.9 s; the whole 100 are 32 s, because the steps grow by
orders of magnitude once the plant settles.

### What this cost the design

`System` no longer carries `order`, `closures`, `derivatives` and `constants`. In their place are
`index`, `template`, `steps`, `derivative_steps` and `sparsity`. Two tests in
`tests/test_pipeline.py` reached into the dicts and now go through `rhs`.

`run` also takes `progress`, defaulting to on when stderr is a terminal, which draws the furthest
time the solver has asked about as a bar with an ETA.

### What is not settled

The declared tolerances, 1e-8 relative and 1e-10 absolute, buy nothing the 1% bar needs and cost
3.6x on the first simulated day. They were left alone because they are the graph's own
declaration and the run finishes as it stands; a dynamic tier under a fourteen-day horizon per
weather file may want them revisited.
