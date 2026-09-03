# Author the household case in the current vocabulary

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h1-storage-domain]], [[h3-the-reuse-waters-are-stream-kinds]], [[h4-a-usage-point-is-not-a-process-unit]], [[h5-treatment-as-recovery-and-removal]]
- **map:** [[map]]

## Question

The house TTL: `main`'s `household_case1.ttl` topology expressed in the vocabulary the
ontology has by then, as `ontology/examples/household.ttl`. Four tanks (rainwater, potable,
purified greywater, blackwater), three treatment units, eight usage points, the ranked supplies
and the overflow to infiltration.

This is `bsm1-plant.ttl`'s job one map over, and it is expected to hit walls the way
`.tasks/wayfinder/w1-bsm1-in-todays-vocabulary.md` did — each wall a ticket rather than a
patch. The purified-greywater tank is the sharpest part: fed by two sources, drawn by five
usage points, overflowing to a sixth, so ranking, bounds and demand all bite at once.

`main`'s `index.ttl` names ~25 parameters the run needs and gives values for none of them.
Where the numbers come from is this ticket's problem.

Energy is not here — [[h11-what-the-house-consumes]].
