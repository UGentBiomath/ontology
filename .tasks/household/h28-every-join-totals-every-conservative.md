# Every join totals every conservative

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h27-the-rationing-splitter-lands]]
- **map:** [[map]]

## Question

The join families are skinny in the direction of BSM1. `wf:FlowMixer` declares aggregate totals
for four conservatives on its first inlet only, so a mixer's *outlet* composition — the thing
every downstream unit reads — has no totals at all. `wf:PriorityMixer` declares none.
`wf:FlowSplitter` declares none. `wf:DrawoffSplitter` declares one, `wf:DRW_X_TSS_b`, because
BSM1's wastage stream needed it. An ontology should be equally developed to meet any flowsheet's
need, not developed toward the one case that has been run.

Settled in [[h25-one-vessel-serves-several-fixtures]]:

- **The roster goes to all six `wf:Conservative` members, uniform across every join family.**
  The reuse half of WaterFRAME needs BOD5 and the phosphorus that `models/removal-defaults.ttl`
  and `models/fixture-defaults.ttl` already reach for, which BSM1 never asked of a join.
- **Totals go where the number is distinct.** A mixer's `C_a`, `C_b` and `C_out` are three
  different numbers and each gets the roster. Every splitter's `C`, `C_a` and `C_b` are one
  number under three names, so the branches get it and the inlet does not.
- **An aggregate that compiles to no terms is omitted from the model rather than reading
  zero.** `build.py:_aggregate_terms` returns an empty sum when no component maps the
  conservative, and unmodelled then looks exactly like clean. Failing the build instead would
  reject every plant that does not model phosphorus, which is every plant there is. `check`
  reports which totals a given binding cannot answer.

What has to be decided first: **the symbol labels for BOD5 and PollutionUnit.** The existing
four fix the pattern — `X_TSS`, `COD`, `N_Kj`, `bCOD` — and the two new conservatives have no
abbreviation in the vocabulary yet. Agree those, then execute.

Roughly forty new symbols, the omission change in `build.py`, and the CQs that prove a total
reaches a compiled model — including a negative one for a total no binding can compute.
