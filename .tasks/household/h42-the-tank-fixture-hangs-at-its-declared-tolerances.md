# The tank fixture hangs at its declared tolerances

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** _unclaimed_
- **map:** [[map]]

## Question

`examples/tank.ttl` under `wf:hold_config` no longer terminates in any honest time
at the tolerances it declares (1e-8 / 1e-10, `wf:lsoda`). LSODA churns at the
first discontinuity and never reaches the 2-day horizon. It ran in ~0 s before
[[h40-a-vessel-holds-one-inventory-per-component]] rewrote `wf:VariableVolumeTank`
from an extensive `wf:TANK_M` state to an intensive `wf:TANK_C` state.

Reproduced both ways:

- Pre-h40 (M-state, committed `flowsheet.ttl` + `tank.ttl`): `run` finishes in
  ~0 s, `t_end = 2.0`.
- Post-h40 (C-state, current): `run` is still inside LSODA's first step at 120 s.
  At looser tolerances (1e-6 / 1e-8) it finishes in ~0 s with `V_end = 0.5`,
  `C_end ≈ 98.2`, so the rhs is finite and the dynamics are well-behaved — it is
  the tight tolerance chasing a discontinuity, not a NaN.

Why the tank and not the house or the other small plants: the tank is the only
fixture whose bounds are **bare `wf:Conditional`s with no `wf:hysteresisBand`**.
`build.Switch` latches only a conditional that carries a band, so the tank's
floor clamp (`if V > V_min then min(Q_out, Q_max) else 0`) and its overflow
(`if V > V_max then Q_in − Q_out else 0`) compile inline and LSODA probes across
them when it estimates the Jacobian. The C-state derivative `Q_in (C_in − C) / V`
carries a `1/V` that the M-state derivative did not, so the Jacobian entry the
probe reads at a threshold is now stiffer, and at 1e-10 the integrator takes
steps so small it never crosses. The household's four vessels hit their floors
and weirs too, yet `run` finishes in ~3.8 s — whether because their draws are
demand-driven and fall through to the mains at the floor rather than pinning a
constant drain against a bare clamp, or because the refill/drains that actually
cross a threshold sit on banded `wf:LevelSwitchedFlow` controllers, is part of
what this ticket should pin down; the empirical finding is that the tank
regressed and the house did not.

`priority.ttl`, `rationing.ttl` and `level-switch.ttl` all run in ~0 s at the same
declared tolerances — only `tank.ttl` regressed.

This is not a vocabulary problem and not a household problem: the house builds
and runs seven days with no blocking `check` finding, and `validate.sh` /
`test-cqs.sh` are green. It is a defect in h40's resolution, which claimed the
pipeline suite green without running `tests/test_tank.py` — h40's own two tests
were the household and a half-generic `BuildError`, never the tank. `test_tank.py`
now hangs the suite.

The question is where the fix sits, and it is a design choice rather than a patch:

- **Bands on the tank's two conditionals**, making them switches the runner stops
  at — the move h37 made general and the house already uses. Costs two bands on a
  fixture that has no physical hysteresis, so the numbers would be arbitrary.
- **Looser declared tolerances on `wf:hold_config`**, on the grounds that a
  teaching fixture needs no 1e-10. Cheapest, but hides the discontinuity rather
  than handling it, and the tolerance that hangs is the one every other fixture
  declares too.
- **A compiler that detects a bare conditional the integrator cannot cross** and
  either raises or switches — the most general and the largest, and it touches
  h37's settled seam.

Surfaced by [[h6-author-the-household-case]] while verifying the household runs
without workarounds. Does not block the destination — `household.ttl` runs — but
`tests/test_tank.py` is part of the pipeline suite h40 claimed green, so it blocks
that claim.
## Resolution

Option 1: bands on both conditionals. The cause was partly elsewhere: the draw rule already
carried `wf:hysteresisBand wf:TANK_V_band`, but the tank fixture stated no value, and the
compiler's `_node_slots` didn't walk the band, so `check` reported it unread and it ran as 0
(Zeno at the floor). The compiler fix is in WaterFRAME `waterframe/build.py`. With it, an
unstated band blocks the run.

- `tank_overflowRule` is latched on `TANK_V_band` (`initiallyHolds false`).
- `tank_drawRule` is now `if V <= V_min then 0 else min(Q_out, Q_max)`, `initiallyHolds false`.
  The draw stops at V_min exactly (honours `wf:lowerBoundedBy`) and resumes at V_min + band.
- tank, level-switch, priority and rationing state `V_band = 0.1 m3`.
- cq278 and cq307 now read the swapped branches.

WaterFRAME suite: 126 passed; `test-cqs.sh` green.
