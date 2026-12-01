# Back-fill a negative fixture for every shape

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

[[w13-shape-regression-harness]] landed the harness and two fixtures. **57 of the 59
constraint-bearing shapes still have no evidence they fire**, and the pairing requirement is
switched off until they do.

The work is mechanical but not small: for each shape in `ontology/shapes/`, author
`ontology/tests/violations/<ShapeName>.ttl` — a graph that violates that shape and nothing the
shape does not claim. Each fixture stands alone on the ontology + shapes closure, so it mints the
individuals it needs rather than referring to `instances*.ttl`.

Done when:

- every constraint-bearing shape has a fixture that trips it,
- `--enforce-pairing` is added to the `negatives.py` invocation in `test-cqs.sh`, so a shape
  shipped without a fixture fails the gate from then on,
- both gates green.

Two things to watch while authoring:

- **A fixture that trips more than its own shape is legal**, but a fixture that trips its shape
  only *incidentally* is not a regression test. Where a mutation cannot isolate the shape, say so
  in the fixture's header comment rather than pretending it does.
- **A shape that cannot be violated is a finding, not a chore.** If no graph trips it, either its
  SPARQL is already dead or the constraint is vacuous — either way the shape, not the fixture, is
  what needs fixing.

The 57 are listed under "Shapes with no negative fixture" in `ontology/tests/audit-report.md`,
which every `./test-cqs.sh` run regenerates.
