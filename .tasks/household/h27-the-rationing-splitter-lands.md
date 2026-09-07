# The rationing splitter lands

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h25-one-vessel-serves-several-fixtures]]
- **map:** [[map]]

## Question

[[h25-one-vessel-serves-several-fixtures]] settled the design down to the symbol names, the
arithmetic and the two shape names. Nothing is left to choose; this builds it.

- `wf:RationingSplitter` in `domain/flowsheet.ttl`, nine symbols under `RAT_`, plus aggregate
  totals for the four conservatives `wf:FlowMixer` declares, on `RAT_C_a` and `RAT_C_b`.
- `wf:TANK_Q_max`, and `wf:tank_drawRule` rewritten as `if V > V_min then min(Q_out, Q_max)
  else 0`. Values for it in `examples/tank.ttl`, `examples/priority.ttl` and
  `tests/instances_storage.ttl`.
- `wf:RationingSplitterSupplyShape` and `wf:DrawoffSplitterBoundedSupplyShape` in
  `shapes/flowsheet-shapes.ttl`, each with a negative fixture under `tests/violations/`.
- An example that runs it end to end through the pipeline, on the pattern of
  `examples/priority.ttl` and `tests/test_priority.py`: one capped vessel serving two
  fixtures more than it can supply, so the shares are demonstrably proportional to the asks
  rather than either full or zero, and each fixture's junction falls through to its own
  fallback for the part it did not get.
- CQs from `cq303`, mutation-verified. Both gates green.

No compiler change. The control edge up, the stream down, and a derived symbol writing a
parameter are all in place, verified by [[h24-the-priority-mixer-lands]].
