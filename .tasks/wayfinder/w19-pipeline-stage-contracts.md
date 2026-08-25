# Design the pipeline's stages and what each hands the next

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

The graph's declared surface is now closed on everything a simulation is built from: topology
and joins, families and symbols, stoichiometry, expression trees, control laws, cell partitions,
the solver binding, and — in `core/simulation.ttl` §7 — an explicit list of what the graph does
*not* declare. Nothing reads any of it. There is no code that turns a plant TTL into a run.

[[w9-executable-binding-domain]] closed the seam this waited on, and its boundary section is
this ticket's input: everything on that list is a stage's job, and everything off it is a read.

The domain to design, whole:

- **The stages.** What are they, and what is the smallest set that gets from a plant TTL to a
  trajectory? Reading the graph, resolving the parameter tiers, expanding cell counts, ordering
  or tearing the flowsheet, compiling expression trees, integrating, writing results back.
  Which of these are separable and which only look separable.
- **What each hands the next.** The intermediate representations. A stage boundary that cannot
  be described without naming a Python class is not a contract.
- **Where the graph stops being read.** Once compiled, does anything still consult the graph, or
  is the run a pure function of one extracted structure? The second is testable and the first
  is not.
- **The tear.** w9 ruled that computation order, recycle detection and tear placement are the
  pipeline's alone and declared nothing. This is where that promise is kept — the heuristic, the
  fixed-point strategy for steady state, and how a torn loop's convergence is reported.
- **The latch and the event loop.** A switching controller's held branch is runner state
  ([[w8-control-and-actuation-domain]]); halting at a crossing, switching and restarting is the
  runner's half of hybrid integration. Where both live among the stages.
- **What is verified where.** Both gates test the graph. Nothing yet tests that code reading the
  graph reads it correctly, and the fixture manifest at `ontology/tests/instances_binding.ttl`
  is the first thing a registry has to agree with.

The numeric bar on the map is what this is ultimately held to, but this ticket is the shape of
the thing, not tier 0.
