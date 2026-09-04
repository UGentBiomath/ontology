# A fixture default says what it is about

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h4-a-usage-point-is-not-a-process-unit]]
- **map:** [[map]]

## Question

`wf:StatedPerformanceShape` catches a stated removal that names neither a conservative
nor a water quality parameter — a number about nothing. A fixture's drainage
composition is the same kind of number and has no such guard, so a value on
`wf:SRC_C_out` with no conservative would pass every gate.

Widening that shape means naming a `domain/premise.ttl` symbol inside
`shapes/treatment-shapes.ttl`. The alternative is a `premise-shapes.ttl` that exists to
hold one constraint. Which of the two, and whether the shapes files are meant to mirror
the modules one-for-one at all, is the decision.

Whatever lands ships its negative fixture, per [[h17-every-shape-proves-it-fires]].
