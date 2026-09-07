# When one vessel serves several fixtures

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h24-the-priority-mixer-lands]]
- **map:** [[map]]

## Question

[[h23-the-demand-the-floor-and-the-next-supply-down]] put a `wf:DrawoffSplitter` between a
multiply-drawn tank and the junctions below it, each branch fed by a control edge from one
junction and the chain's derived inlet writing the tank's `wf:TANK_Q_out`. That sums the asks
upward correctly and trips no shape. It does not carry the answer back down.

`wf:DRW_Q_a` and `wf:DRW_Q_b` are parameter symbols — a drawoff sets both branches and derives
its inlet — so the branch outlet a junction reads is the ask that junction wrote, not the water
the tank had. `wf:TANK_Q_draw` computes what the vessel actually yielded and the splitter
consumes it nowhere. This is not an authoring slip that a different wiring avoids:
`wf:DrawoffSplitterSupplyShape` requires every branch flow of a drawoff to be a parameter,
so a drawoff that divided what arrived would be rejected. A tank at its floor therefore keeps delivering every fixture its full ask,
and the flowsheet runs and returns a plausible wrong answer rather than failing.

With one fixture on a vessel the shortfall propagates correctly, because the junction's
`wf:PRI_Q_a` is fed straight from the tank's draw port. The house has five fixtures on the
purified-greywater tank, so [[h7-run-the-household]] cannot be reached through the splitter as
it stands.

What has to be decided:

- **What divides a supply that cannot meet the asks made of it.** A drawoff splitter divides
  nothing — it is a summing junction wearing a splitter's name. A distributor that takes what
  arrived and the asks, and hands each branch a share, is a different family and needs its
  rationing rule chosen: pro rata, in rank order, or something the plumbing actually does.
- **Whether that family is binary and chained**, as the other four joins are, and what a chain
  of them does to a rule that is not associative — pro-rata rationing over a chain of binary
  distributors is not the same as one n-way distribution.
- **Whether the manifold h23 set aside comes back instead.** That alternative — one manifold
  per inlet with binary submodels — collapses the house's fifteen junction units to seven and
  was left because it nests a third level of `wf:hasSubmodel` nothing exercises. If a
  distributor has to be built anyway, the two decisions are one.
