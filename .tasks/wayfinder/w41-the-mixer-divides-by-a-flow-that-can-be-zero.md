# The mixer divides by a flow that can be zero

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

`domain/flowsheet.ttl` declares the flow-weighted mixing rule as

```
wf:mix_flowWeightedMean = wf:mix_loadSum / wf:mix_flowSumDenominator
```

with `wf:mix_flowSumDenominator` a bare `Q_a + Q_b`. Nothing guards it. A mixer both of whose
inlets carry zero flow evaluates 0/0.

BSM1 never reaches it — every flow in the benchmark is positive throughout — which is why it has
not surfaced. [[w17-buffered-storage-domain]] will: a tank that empties stops supplying the unit
downstream, and the merge below that unit then has a dry inlet. The same hazard sits on
`wf:drw_inletSum` and any other composition carried by a flow-weighted mean.

The fix is a `wf:Conditional` on the denominator returning the inlet composition of whichever
branch still flows, and the upstream composition unchanged when neither does. `core/expression.ttl`
already has the conditional; nothing new is needed but the tree and a competency question that
drives a mixer to zero flow and checks the result is finite.

Surfaced while grilling the design-studies vocabulary on 2026-09-02; unrelated to that effort.
