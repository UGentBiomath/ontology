# Author the household case in the current vocabulary

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude
- **blocked by:** [[h1-storage-domain]], [[h3-the-reuse-waters-are-stream-kinds]], [[h4-a-usage-point-is-not-a-process-unit]], [[h5-treatment-as-recovery-and-removal]], [[h24-the-priority-mixer-lands]], [[h27-the-rationing-splitter-lands]], [[h32-what-a-plant-tracks-when-nothing-reacts]], [[h34-a-model-that-says-nothing]], [[h38-the-level-switch-lands]], [[h39-a-substance-quantity-is-a-component]], [[h40-a-vessel-holds-one-inventory-per-component]]
- **map:** [[map]]

## Question

The house TTL: `main`'s `household_case1.ttl` topology expressed in the vocabulary the
ontology has by then, as `ontology/examples/household.ttl`. Four tanks (rainwater, potable,
purified greywater, blackwater), three treatment units, eight usage points, the ranked supplies
and the overflow to infiltration.

This is `bsm1-plant.ttl`'s job one map over, and it is expected to hit walls the way
`.tasks/wayfinder/w1-bsm1-in-todays-vocabulary.md` did — each wall a ticket rather than a
patch. The purified-greywater tank is the sharpest part: fed by two sources, drawn by five
usage points, overflowing to a sixth, so ranking, bounds and demand all bite at once.

`main`'s `index.ttl` names ~25 parameters the run needs and gives values for none of them.
Where the numbers come from is this ticket's problem.

Energy is not here — [[h11-what-the-house-consumes]].

**Settled 2026-09-04, ahead of the authoring.** Four calls made so the topology is not
re-litigated when this ticket is taken:

- **Eight usage points of six kinds.** The general-cleaning draw is a utility sink, a second
  `wf:Sink` beside the bathroom and kitchen ones, taking rainwater first and potable second so
  main's rainwater pipe to the cleaning point survives the fold. The six kinds in
  `domain/premise.ttl` cover the house with nothing minted. (Revised 2026-09-08; the call of
  2026-09-04 folded cleaning into an existing sink and lost that pipe.)
- **The potable tank is refilled by a delivery truck**, as a source unit inside the flowsheet
  rather than a forcing at a cut. It is not a mains connection — the house has no utility
  supply, and `rw_refill_count` counts tanker visits. Whether a truckload is a rate
  (`max_refill_rate`) or a discrete delivery belongs to
  [[h33-a-vessel-that-asks-for-water]].
- **Infiltration is terminal ports, no unit.** The blackwater drain and the purified-greywater
  overflow each end at a port the flowsheet stops at, as `minimal-plant.ttl`'s effluent and
  wastage do. Leaves the map's infiltration fog intact.
- **The rainwater tank's inlet is where the run cuts the flowsheet**, leaving the roof-capture
  question in the fog where the map put it.

**Two walls, 2026-09-08.** The authoring was taken up, and stopped on two things the
vocabulary cannot say. Both are now blockers.

- The house tracks organic COD, total nitrogen, total phosphorus and total suspended solids
  together, not one unnamed constituent — [[h32-what-a-plant-tracks-when-nothing-reacts]].
  What each unit does to the three its table does not name is
  [[h34-a-model-that-says-nothing]].
- The tanker, the skid feed, the greywater top-up and the blackwater drain are triggered by
  a level, not fixed at a constant rate. Settled by
  [[h33-a-vessel-that-asks-for-water]] as a `wf:Controller` on a `wf:LevelSwitchedFlow`
  model reading `wf:TANK_V` and writing an ask; built by
  [[h38-the-level-switch-lands]], which is now the blocker. A truckload is a rate that
  switches, so `rw_refill_count` is a result of the run rather than an input to it.

**The file carries its own run.** Topology, models, parameters, initial state, run
configuration and a household demand series over one week, so the example is executable when
it lands and [[h7-run-the-household]] is about the trajectory rather than about the wiring.
Per-fixture volumes come from the REUWS and UK figures in
[`research/h15-household-numbers.md`](research/h15-household-numbers.md).

**The file is authored, 2026-09-09.** `ontology/examples/household.ttl` and its demand
series are in the repository, printed from `support/gen-household.py`, which holds the
layout as data so a different house is a table edit rather than a rewrite. Both gates are
green and four competency questions are written against it. `waterframe/pipeline.py` gained
`HOUSEHOLD_PLANT`.

What the file cannot yet do is run correctly, and both reasons are in the compiler rather
than in the vocabulary: [[h39-a-substance-quantity-is-a-component]] and
[[h40-a-vessel-holds-one-inventory-per-component]]. With both worked around, `check` returns
no blocking finding and the house integrates seven days, which is what says the wiring is
right and the walls are elsewhere. This ticket closes when it runs without the workarounds.

## Resolution — 2026-09-09

**The house runs without the workarounds, so the ticket closes on its own condition.**
Both blockers landed as real fixes and the temporary compiler patches are gone:
`wf:hh_config` extracts, `check` returns **no blocking finding**, `build` produces 20
states (four concentrations and a volume in each of four vessels, the count h40 promised),
and `run` integrates `0 → 7 days` in ~3.8 s, finite throughout, no NaN. The wiring is
right and the walls are elsewhere, which is what the file said would close it.

Verified on the live checkout with `WATERFRAME_ONTOLOGY` pointed at this branch:
`household.ttl` through `HOUSEHOLD_PLANT`, plus the four sibling small plants to scope what
regressed. Both gates green at the close: `validate.sh` (consistent + DL profile) and
`test-cqs.sh` (343 CQs).

**One non-blocking `check` finding, already ticketed.** The garden tap conforms to
`wf:FixedCompositionSource` and no kind narrows it, so the two published greywater
compositions (which disagree on organic COD, total nitrogen and total phosphorus) both reach
`SRC_C_out`; `check` reports `hh_garden_model.SRC_C_out` as ambiguous and `build` takes the
smaller. Nothing in the run reads it — the tap has no drain — so it changes no number. That
is [[h41-a-kind-that-draws-no-defaults]], raised during the authoring.

**One regression surfaced by verification, raised as**
[[h42-the-tank-fixture-hangs-at-its-declared-tolerances]]. `examples/tank.ttl` under
`wf:hold_config` no longer terminates at the tolerances it declares (1e-8 / 1e-10,
`wf:lsoda`) after h40's `M → C` rewrite of `wf:VariableVolumeTank`. Pre-h40 it ran in ~0 s;
post-h40 LSODA churns at the first bare-conditional discontinuity (the tank's floor clamp
and overflow carry no `wf:hysteresisBand`, so `build.Switch` does not latch them, and the
C-state's `1/V` stiffens the Jacobian probe across the threshold). The household is
unaffected — it runs in ~3.8 s — and `priority.ttl`, `rationing.ttl` and `level-switch.ttl`
all still run in ~0 s. It does not
block the destination (`household.ttl` runs) but it blocks h40's "pipeline suite green"
claim, which never ran `tests/test_tank.py`. Left as an open grilling ticket rather than
fixed here: where the fix sits is a design choice (bands on the tank's conditionals, looser
declared tolerances, or a compiler that detects an uncrossable bare conditional), and a
`wayfinder:task` whose remaining work contains a choice gets re-typed, not executed.

`h7-run-the-household` is what the trajectory is now for: the file carries its own run, so
that ticket is about the result rather than the wiring.
