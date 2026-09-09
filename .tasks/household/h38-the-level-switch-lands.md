# The level switch lands

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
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
