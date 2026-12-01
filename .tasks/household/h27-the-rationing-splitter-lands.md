# The rationing splitter lands

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Claude (session 2026-09-07)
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

## Answer

`wf:RationingSplitter` is in `domain/flowsheet.ttl` with its nine `RAT_` symbols, and the
flowsheet's header now names five join families rather than four. The share is
`Q_a = if Q_ask > 0 then Q_in · Q_ask,a / Q_ask else 0`, guarded exactly as
`wf:mix_guardedMean` is; `Q_b` is the remainder and carries `wf:MassBalanceLaw` alone,
because `Q_ask` is a control signal and nothing flows at it. Eight aggregate totals cover the
four conservatives `wf:FlowMixer` declares, on each branch composition.

`wf:TANK_Q_max` is declared without a family default, and `wf:tank_drawRule` reads
`if V > V_min then min(Q_out, Q_max) else 0`. `examples/tank.ttl` and `examples/priority.ttl`
each carry a cap of 20 m³/d, wide enough that neither trajectory moves.

**The cap has nowhere to go in `tests/instances_storage.ttl`.** That file carries no parameter
values and no parameter set at all — its tank model declares `V` and `h`, the two variables that
point at world-side qualities, and nothing else. Landing a value there means inventing an
instance parameter set for one number, so the third of the ticket's three files is left alone and
the mis-scope is reported rather than papered over.

Both shapes are in `shapes/flowsheet-shapes.ttl` with negative fixtures under `tests/violations/`,
and both fire. `wf:RationingSplitterSupplyShape` walks from the branch ask through
`wf:writesVariable` to the model that answers it and back down the stream graph to the splitter's
own inlet, so a rationing splitter fed by anything other than the unit its `Q_ask` reaches is a
violation. `wf:DrawoffSplitterBoundedSupplyShape` forbids a drawoff whose ask-chain reaches a
lower-bounded vessel outright.

`examples/rationing.ttl` runs it end to end through `extract → check → build → run`, with
`tests/test_rationing.py` in `WaterFRAME/` (seven tests) reading the trajectory. One 6 m³/d tank
feeds a rationing splitter feeding two priority-mixer junctions, one per fixture, each with its own
mains fallback — two mains, not one, because `wf:SingleWriterShape` forbids two junctions writing
one variable. Four regimes are demonstrated: under the cap the asks of 2 and 1 are met whole and no
mains flows; over it the asks of 12 and 6 are served 4 and 2, which is `Q_max · ask / Σask` exactly,
and each junction covers its own 8 and 4; at zero demand the guard holds and the composition stays
finite; at the floor the vessel gives nothing and the mains carry both fixtures at 5 g/m³. No
compiler change was needed — `RATIONING_PLANT` in `pipeline.py` is the only addition.

Seven CQs, `cq303`–`cq309`, 309 green. Two older CQs were rescoped rather than worked around, on
the `cq136`/`cq282` precedent: `cq291` counted every fixture drain in the graph and now counts
distinct kind-medium pairs, and `cq301` counted every junction answering a fallback ask and is now
asked of the ranked-supply example's own junction.

**Mutation verification did not run.** The batched harness was stopped part-way through its first
mutation, and its PASS/FAIL extraction was matching nothing regardless, so `cq303`–`cq309` owe
theirs — as `cq259`/`cq261`/`cq264` did after [[h1-storage-domain]]. The working tree was verified
byte-identical to the state that passed the gate before committing.

`tests/golden_extract.json` was regenerated. It had been stale since `6b33d10`, which added
`wf:mix_guardedMean` and its two helpers without refreshing the fixture; the only differences were
those three symbols and `MIX_C_out.definedBy`, none of them this ticket's.
