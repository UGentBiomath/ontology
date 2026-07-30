# Express BSM1's plant in today's vocabulary

- **type:** `wayfinder:prototype`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

Write BSM1's physical plant — five reactors in series, the secondary settler, the sludge
recycle and the internal nitrate recycle — as a plant TTL using only what `ontology/` ships
today (`core/system.ttl`, `core/process.ttl`, `core/model.ttl`, `domain/treatment.ttl`).
Do not add terms. Where the vocabulary runs out, stop and record what was reached for.

What breaks, and in what order? Specifically: does `wf:ProcessUnit`'s device axis cover an
aerated CSTR and a 1-D layered settler; can `wf:conveysTo` express a recycle without the
transitive closure making every unit upstream of itself; do `wf:hasPort` / `wf:accepts` /
`wf:StreamKind` carry a split (settler underflow to recycle vs. waste) and a merge (influent
+ RAS + internal recycle into reactor 1); and does `wf:ModelInterface` + `wf:VariableMapping`
have anything to say about an ASM1 → Takács boundary.

The output is the partial TTL plus a list of the specific walls hit. It exists to make the
seven domain-design tickets answer to a concrete demand rather than to a guess about one.
