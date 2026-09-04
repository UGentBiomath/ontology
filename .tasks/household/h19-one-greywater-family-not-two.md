# One greywater family, not two

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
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
