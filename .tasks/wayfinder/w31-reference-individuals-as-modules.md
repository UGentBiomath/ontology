# Published reference individuals belong in modules

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w30-where-a-performance-index-lives]]
- **map:** [[map]]

## Question

`wf:ASM1`, `wf:CSTR`, `wf:TwoFilmTransfer`, `wf:Takacs1991`, the three join families and both
BSM1 controller families are declared as individuals in `ontology/tests/instances_*.ttl`. A
family is not plant content, so `ontology/examples/bsm1-plant.ttl` cannot be handed to anyone
without the test directory beside it — it reuses eight families declared there, and
`minimal-plant.ttl` declares four of its own.

[[w30-where-a-performance-index-lives]] settled the category this hangs on: a model family is
an individual (w6), and so is a performance index, so the question was never TBox against
ABox. The category is **published reference individuals inside modules**, which the ontology
already ships — `wf:DWD_MercuryLimit` under "Limits in force" in `domain/compliance.ttl`, the
nineteen operators in `core/expression.ttl`, the solver roster, the stream kinds. w30 authored
its own indices that way, in `domain/performance.ttl`.

What is open is the move itself: which module or modules the families land in, what that does
to the roster at the foot of `core/model.ttl`, and whether a family whose equations are
BSM1-specific belongs beside one whose equations are published literature. The move touches
every test ABox, `minimal-plant.ttl` and `bsm1-plant.ttl` at once, which is why w30 left it.
