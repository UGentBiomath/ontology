# Where a performance index lives

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

The evaluation window is now declared and instanced — [[w28-author-bsm1-dynamic-runs]] put it on
BSM1's six weather configurations, and `extract` carries it — and nothing consumes it, because no
index is computed. Tier 2 is effluent averages, EQI, OCI, sludge production and energy; tier 3 is
three 95th percentiles. Every one of them is an aggregate over the window rather than a value at
an instant, so the run's final state, which is all `record` writes today, cannot carry them.

[[w7-simulation-as-activity-domain]] minted no index term and closed one side of this: a result is
a trajectory or a value node, and both reach their run by `prov:wasGeneratedBy`. What is open is
what an index is a value **of**. A value node names its subject through `wf:valueOf` — a world
quantity or a model symbol — and an EQI is neither: it is a number about a stretch of a run.
Whether that makes the window the subject, mints a quantity kind per index, or wants something
neither `core/simulation.ttl` nor `domain/compliance.ttl` currently offers is undecided.

The patch splits, and only this half graduates. **Violation counts and durations** (tier 4) are
`domain/compliance.ttl`'s `wf:QualityLimit`/`wf:unmetLimit` machinery — a limit crossing, not an
aggregate — and stay in the fog: the map never gates them, so nothing is blocked by leaving them.
