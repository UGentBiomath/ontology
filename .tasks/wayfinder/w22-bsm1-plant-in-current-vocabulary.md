# Author BSM1's plant in the vocabulary the ontology now has

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w25-takacs-settler-design]]
- **map:** [[map]]

## Question

The only BSM1 plant graph is `.tasks/wayfinder/assets/w1-bsm1-plant.ttl`, and it is stale by two
whole domains. It contains no occurrence of `Mixer`, `Splitter`, `Controller`, `readsVariable`,
`AnoxicBasin`, `PreviousCell` or `supplyRank` — it was written to find the walls, and
[[w12-flowsheet-joins-domain]] and [[w8-control-and-actuation-domain]] have since knocked them
down. It is a record of a problem, not a starting point.

Tier 1 needs the real plant: five reactors, two anoxic and three aerated, the ten-layer Takács
settler, both recycles, the four joins, ASM1's full eight-row matrix, and both control loops.
[[w21-build-the-pipeline]] needs only the minimal fixture, so this is not in its way — but
nothing above tier 0 can be attempted until this exists.

Pieces already in hand, none of them yet assembled into one plant: the join topology and flows in
`instances_flowsheet.ttl`, both controllers with the benchmark's tuning in `instances_control.ttl`,
ASM1's whole matrix in `instances_expression.ttl`, and the Takács layer balances with their feed
partition. The rest is authoring, against `data/bsm1/parameters.json`.

[[w23-per-model-run-tier-values]] closed the first block: a run can now give five reactors
conforming to one family their own steady-state initial values.

[[w24-asm1-full-matrix]] closed the second: ASM1's eight rows, its fourteen components and their
composition over COD, nitrogen, charge and solids are authored, so the plant reads the matrix
rather than carrying it.

Blocked on [[w25-takacs-settler-design]]: the settler declares a settling velocity and five layer
balances, and a clarifier needs bulk flow, a feed term, the flux limiter, ten layers of solubles
and a rule for reconstructing components at the two outlets. That is a domain to design, not
content to author, and this ticket cannot assemble a plant around a hole that size.
