# Grades, jurisdictions, and the floor on a limit

- **type:** `wayfinder:grilling`
- **status:** closed (out of scope)
- **assignee:** JD (scoped out 2026-09-08)
- **blocked by:** —
- **map:** [[map]]

## Question

`domain/compliance.ttl` carries quality limits, use purposes and an assessment relation, and
three things it needs for reuse are missing. All three surfaced in the
[[h3-the-reuse-waters-are-stream-kinds]] grilling and were held back so the media could land
as labels; this ticket reopens the compliance domain as one piece.

Settled 2026-09-03:

- **A quality grade is a third term**, neither what a water is nor what it is judged fit
  for. The reuse regulation's class A/B/C/D is a grade: a water *has* a grade, and that
  grade is what a purpose is written against. A grade is computed from the measurements
  where they exist, and assertable directly where they do not, with the assertion winning.
- **Jurisdiction rides on the instrument, not on the limit.** A limit inherits the
  jurisdiction of the legal instrument that states it, and instruments already carry an ELI
  URI. Jurisdictions nest — a municipality inside a region inside a member state inside the
  Union — and applicability is found by walking that nesting transitively, so a house in
  Flanders discovers the Union limits without either naming the other.
- **The transposition route is recorded, not built.** A national instrument transposing a
  directive is the honest model of how the EU limits actually bind, and it is a larger
  piece of work than this map needs. This ticket records it as the path forward and takes
  the nesting walk instead.
- **A legal limit gains a floor.** `wf:maxValue` alone cannot state a drinking-water pH,
  which is bounded on both sides. A limit with only a floor and no ceiling is legitimate.
- **What grade a blend counts as** is open, and reached this ticket from
  [[h24-the-priority-mixer-lands]]: a `wf:PriorityMixer` joins reclaimed water and mains
  potable into one stream, and `ontology/examples/priority.ttl` states no medium for what
  leaves the junction because nothing says whether a topped-up reclaimed water is still
  reclaimed. The grade a purpose is written against is what settles it.

- **A place hangs off the system.** The house or the plant carries a location; a water
  inherits its place from the unit holding it, so nothing has to be stamped on every
  stream. GeoSPARQL is already imported by `domain/sewer.ttl` and GeoNames is already
  licence-cleared.

## Out of scope

Scoped out 2026-09-08. Nothing a run consults: the integrator reads storage bounds, ranks
and removal fractions, never a legal limit. The settled calls above stand as the design for
whenever compliance is reopened.

One leftover stays behind, in the fog rather than here: a stream leaving a `wf:PriorityMixer`
states no medium, because nothing says whether topped-up reclaimed water is still reclaimed.
`ontology/examples/priority.ttl` ships that way and both gates pass, so the household case
can be authored the same way.
