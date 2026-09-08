# One greywater family, not two

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (folded into h18, 2026-09-08)
- **blocked by:** [[h4-a-usage-point-is-not-a-process-unit]]
- **map:** [[map]]

## Question

`instances_control.ttl` carries `wf:house_greywaterComposition`, a model family local
to that test file, declaring one symbol for the COD of the greywater a fixture drains.
`wf:FixedCompositionSource` in `domain/premise.ttl` now says the same thing generally.

A family invented for a single plant legitimately stays in that plant's file
(`core/model.ttl` says so), so this is not a defect on the day it was written. It is one
now that a general family exists: two families mean the same thing and will drift.

Repointing is not free. `cq282` through `cq286` are written against the local family's
symbol and its two disagreeing default sets, which are [[h12-what-a-parameter-value-is-worth]]'s
proof that a disagreement stays visible. Whatever replaces it has to keep proving that.

## Resolution

Folded into [[h18-a-published-number-reaches-a-compiled-model]] and resolved there. Once
h18 settled which of a family's sets a unit is entitled to, nothing was left to decide
here and the repoint was execution rather than a decision.
