# Author BSM1's dynamic runs

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w27-reach-tier-1-by-the-protocols-own-run]]
- **map:** [[map]]

## Question

`ontology/examples/bsm1-plant.ttl` carries four influent files and eight run configurations, and no
run individual at all. A `wf:DynamicRun` wants a simulated horizon and an evaluation window;
neither is declared, and today a configuration's horizon is inferred by `build` from the span of
whatever forcing file it names.

The benchmark's protocol is specific about both: each dynamic run starts from the 100-day
steady state, simulates 14 days of the weather file, and is evaluated over the **last seven** of
them. The window is not the horizon, and [[w7-simulation-as-activity-domain]] already decided the
graph declares one — so what is missing is the instances, and the decision of whether a horizon
inferred from a forcing span stays a legitimate default once a run individual can state one.

Nothing above tier 1 can be reported without this: an index is computed over the window, not over
the run.
