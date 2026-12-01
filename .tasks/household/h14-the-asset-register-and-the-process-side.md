# The asset register and the process side

- **type:** `wayfinder:grilling`
- **status:** closed (out of scope)
- **assignee:** JD (scoped out 2026-09-08)
- **blocked by:** —
- **map:** [[map]]

## Question

WaterFRAME describes the same water twice. `domain/sewer.ttl` holds an asset register —
`wf:Pipe`, `wf:Conduit`, `wf:RetentionBasin`, things with diameters and materials that a
utility owns. The process side holds `wf:Stream`, `wf:ProcessUnit` and the flowsheet
vessels — things with balances that a simulation integrates. A pipe and a stream can carry
the same water and share no vocabulary, and a retention basin and a storage vessel are the
same object described by two teams.

The immediate symptom is small: a pipe cannot say what stream kind it carries, so the
asset register learns nothing from [[h3-the-reuse-waters-are-stream-kinds]].

The destination is larger, and is what this ticket is aimed at: **sewer assets should map
onto something close enough to process units that they behave uniformly** — same ports,
same media, same route into a run — rather than staying a parallel universe joined by
nothing. Pipes and tanks are the two cases to settle together, because solving either one
alone produces a seam that the other has to break.

Related fog, which this ticket absorbs: *`wf:RetentionBasin` next door* on the map.

## Out of scope

Scoped out 2026-09-08. Unifying the sewer asset register with the process side is a
cross-module refactor, and the household has no sewer assets in it. Nothing on the route to
a running house passes through here.
