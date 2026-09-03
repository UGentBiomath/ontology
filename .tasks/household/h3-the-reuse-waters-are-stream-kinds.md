# The reuse waters are stream kinds

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

`wf:StreamKind` carries eight media and none of them is potable, reclaimed, greywater,
rainwater or blackwater. The hole is already shipped, not hypothetical:
`ontology/tests/instances_control.ttl` types the greywater, reclaimed and potable supply
outlets of w8's ranked-supply example all as `wf:Effluent`, because there was nothing else to
say.

Settled 2026-09-02: **five new `wf:StreamKind` individuals, kept distinct from
`wf:WaterUsePurpose`.** A stream kind says what the water *is* — where it came from; a purpose
says what it is judged fit for. Greywater off a shower is greywater whether or not anyone
judges it, and one reclaimed water is fit for irrigation and unfit for drinking at the same
time, which a functional `wf:hasMedium` could not express if the axes were merged.

Remaining: the roster's exact membership and definitions, `skos:closeMatch` to ENVO where a
term exists, extending the `owl:AllDifferent`, and repairing `instances_control.ttl`.
