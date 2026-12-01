# The level switch lands

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude
- **blocked by:** [[h33-a-vessel-that-asks-for-water]], [[h37-a-solver-that-stops-at-the-crossing]]
- **map:** [[map]]

## Question

Build what [[h33-a-vessel-that-asks-for-water]] settled, on the runner
[[h37-a-solver-that-stops-at-the-crossing]] gives it.

- `wf:LevelSwitchedFlow` in a new `ontology/models/level-switch.ttl`, prefix `LSF_`, six
  symbols — `LSF_V`, `LSF_V_on`, `LSF_V_band`, `LSF_Q_lo`, `LSF_Q_hi`, derived `LSF_Q` —
  and one conditional expression, `Q = if V < V_on then Q_lo else Q_hi`, carrying
  `wf:hysteresisBand` and `wf:initiallyHolds`.
- `wf:hysteresisBand`'s range in `domain/control.ttl` widened to admit a
  `wf:ParameterSymbol` alongside `qudt:QuantityValue`, so a band is bound per plant.
  `wf:TwoFilmTransfer`'s demo band keeps its `qudt:QuantityValue` form.
- An example that runs it end to end, as `examples/tank.ttl` and `examples/priority.ttl`
  do for their families: a vessel drawn down, refilled in bursts by a switch, and the count
  of on-transitions read off the trajectory.
- CQs, with the negative checks h33's design invites — a band on a non-conditional is
  already caught by `wf:SwitchingOnConditionalShape`, but a switch whose `Q_lo` and `Q_hi`
  are both non-zero, or whose band would carry it past `V_max`, are not.

Blocks [[h6-author-the-household-case]].

## Answer

Built exactly as settled, nothing more. `ontology/models/level-switch.ttl` declares
`wf:LevelSwitchedFlow`: `LSF_V`, `LSF_V_on`, `LSF_V_band`, `LSF_Q_lo`, `LSF_Q_hi`,
derived `LSF_Q`, and the structural law `wf:lsf_switchRule` — `Q = if V < V_on then
Q_lo else Q_hi` — carrying no `wf:hysteresisBand` or `wf:initiallyHolds` of its own.
Those are a deployment's, asserted onto the same shared expression individual from
`examples/level-switch.ttl`, exactly where `models/two-film.ttl`'s on/off switch
already put them in `instances_control.ttl` — one law, many latches.

`wf:hysteresisBand`'s range in `domain/control.ttl` is now `qudt:QuantityValue` or
`wf:ParameterSymbol`. `wf:TwoFilmTransfer`'s demo band is untouched and still a
`qudt:QuantityValue`.

`examples/level-switch.ttl` is one vessel drawn down at a constant rate and refilled
by `wf:ls_switch`, a `wf:Controller` with no port and no stream — `wf:readsVariable`
reaches `TANK_V`, `wf:writesVariable` reaches `TANK_Q_in`, and that edge is the whole
wiring. `V_band = V_max - V_on`, so a burst fills the vessel and stops rather than
switching off the instant the volume first clears the threshold. Confirmed against
the runner rather than assumed: over the six-day horizon the vessel drains from
`V(0) = 5` to `V_on = 2` in 0.6 days, then cycles refill (0.53 days) and drain (1.6
days), three refills landing inside the horizon and a fourth cut short at the close —
`rw_refill_count`'s on-transitions read straight off the trajectory, an input nowhere
in this graph.

Two new shapes hold the negative checks h33's design invited and `wf:SwitchingOnConditionalShape`
does not reach: `wf:LevelSwitchNoZeroRateShape` (`Q_lo` and `Q_hi` both non-zero — a switch
must set one to zero to say which direction it runs) and `wf:LevelSwitchBandWithinCapacityShape`
(`V_on + V_band` past the vessel's own `V_max` — a latch that asks for a state the vessel cannot
reach). Each has a negative fixture under `ontology/tests/violations/`. Three CQs —
`cq333`–`cq335` — cover what the family declares, what a deployed switch states about its
own latch, and what the switch's output ultimately reaches.

No compiler change: [[h37-a-solver-that-stops-at-the-crossing]]'s `_node_closure` already
reads `wf:hysteresisBand` as either a literal or a symbol. `waterframe/pipeline.py` gained
`LEVEL_SWITCH_PLANT`; `tests/test_level_switch.py` runs the example end to end through
`assemble`/`extract`/`build`/`run` and checks the bound, the burst, the refill count, and
that the controller writes only the tank's inflow. `validate.sh`, `test-cqs.sh`, and the
pipeline suite green.

[[h6-author-the-household-case]] is unblocked — this was its last open dependency.
