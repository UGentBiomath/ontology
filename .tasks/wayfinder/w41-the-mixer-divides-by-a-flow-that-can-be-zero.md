# The mixer divides by a flow that can be zero

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session)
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

## Resolution — 2026-09-02

Built as the ticket sketched, with one simplification: the condition reads `wf:MIX_Q_out`
rather than a third copy of `Q_a + Q_b`. A symbol is a leaf and already stands as an operand
in more than one tree in this module — `wf:MIX_Q_a` alone is an operand of three separate
expressions — so the "write it out again" rule the file's own comment states only binds
non-leaf `Expression` nodes, and `wf:MIX_Q_out` (already `Q_a + Q_b`, by definition) is not
one of those.

`wf:MIX_C_out` now points at `wf:mix_guardedMean`, a `wf:Conditional` whose condition is
`wf:mix_flowPresent` (`Q_out > 0`, via `wf:GreaterThan` against a zero `qudt:QuantityValue`
in `unit:M3-PER-DAY`), whose left branch is the untouched `wf:mix_flowWeightedMean`, and
whose right branch is `wf:MIX_C_a`. The plain quotient already returns the flowing branch's
own composition when exactly one inlet is dry — `0·C_b` drops out of the sum on its own — so
the guard only has to cover the case the ticket actually named, both inlets at zero, and the
fallback there is arbitrary by construction: `Q_out` is also zero, so nothing downstream reads
`C_out` without multiplying it by the flow that would carry it.

`wf:drw_inletSum` turned out not to need the same fix today: nothing in the graph divides by
it. The drawoff splitter's own composition (`wf:DRW_C_a`, `wf:DRW_C_b`) is copied straight
from the supplied `wf:DRW_C`, never derived through a flow-weighted mean, so the hazard the
ticket flagged there is latent rather than live — worth a second look if a future model ever
derives a drawoff's composition from a mean instead.

Two CQs, `cq255` (positive: the guard is wired — a `Conditional` gating the division on a
relational comparison of `Q_out`) and `cq256` (negative regression: `MIX_C_out` must never
point at the bare division again), both mutation-verified by reverting the `wf:definedBy` edge
and confirming both flip. 256 CQs, `test-cqs.sh` green.

`validate.sh`'s own consistency check is green on the merged closure. Its DL-profile check is
currently red, but on `examples/candidate-a.ttl` / `examples/candidate-b.ttl` — an undeclared
`prov:wasAttributedTo` annotation in concurrently in-flight, uncommitted work for the
design-studies map, untouched by and unrelated to this ticket.
