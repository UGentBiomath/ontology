# A solver that stops at the crossing

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h33-a-vessel-that-asks-for-water]]
- **map:** [[map]]

## Question

[[h33-a-vessel-that-asks-for-water]] needs a switch that latches: on at `V_on`, off at
`V_on + band`, held in between. Nothing in `WaterFRAME/` can carry that, and the graph
claims it can.

- `waterframe/solvers.py:20-35` declares `detectsEvents: True` for the LSODA and BDF
  providers; `_integrate` at `:100` calls `solve_ivp` with no `events=`.
- `waterframe/check.py:79` blocks a model carrying a `wf:Conditional` when no provider of
  its solver detects events, which is the pairing `cq162` checks. With the roster above,
  that gate passes on a false claim.
- `waterframe/run.py`'s header says hybrid integration is not implemented.
- `wf:hysteresisBand`, `wf:minimumDwell` and `wf:initiallyHolds` are in
  `domain/control.ttl` §5 with one test fixture and appear in no Python file.

`examples/tank.ttl` gets away with a conditional because its branch pins a state at a
floor: the right-hand side goes to zero and LSODA stiffens rather than returning a wrong
answer. A refill switch pushes the state back across its own threshold, so it does not.

What this ticket owes: segmented integration that stops at a crossing and restarts with the
branch flipped, the latch carried between segments rather than inside the right-hand side,
and the roster telling the truth about what each provider detects. Whether `wf:minimumDwell`
is implemented alongside the band is this ticket's call — h33 needs no dwell.

Blocks [[h38-the-level-switch-lands]].
