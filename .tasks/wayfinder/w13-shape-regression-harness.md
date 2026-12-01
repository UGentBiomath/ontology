# Give SHACL shapes a regression test

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-09-02b)
- **blocked by:** —
- **map:** [[map]]

## Question

No gate catches a SHACL shape that stops working.

`support/audit.py` requires the persisted graph to conform, so an ABox that deliberately trips a
shape cannot be committed. Every one of the 33 `# expect: ask false` CQs therefore tests
*entailment* — that the reasoner does not over-conclude — and none tests that a shape *fires*.
A shape whose SPARQL silently stops matching passes both gates forever.

`validate.sh` proves the ontology is sound and `test-cqs.sh` proves it answers its questions.
Nothing proves it *rejects* what it claims to reject, and the shapes are where a large part of
the ontology's real content now sits: interface continuity, unit agreement, null-dimension kind
identity, value locality, cell-count sanity.

The question to settle:

- **What the contract looks like.** A third gate, a new `# expect:` verdict meaning "this data
  must violate shape X", or a sibling directory of failing ABoxes each paired with the shape it
  is supposed to trip. The `# expect:` line is the existing convention and extending it is
  cheapest, but a violation is not a query result, so it may not fit the same runner.
- **Where the failing data lives.** It cannot sit in `ontology/tests/instances*.ttl` — that graph
  must conform. A parallel `ontology/tests/violations/` loaded only by the negative pass is the
  obvious answer; confirm nothing else merges it.
- **Whether a shape must name its own test.** A shape with no negative fixture is currently
  indistinguishable from a working one. Requiring the pairing is what makes the gap closable
  rather than merely reduced, but it puts an immediate debt on every shape already shipped.
- **Blast radius of the existing shapes.** How many are there, and how many currently have no
  evidence they fire at all. That number decides whether this is a small addition or a
  back-filling exercise worth its own tranche.

## What [[w3-numeric-grounding-domain]] hit

w3 shipped two new shapes — `wf:NullDimensionKindIdentityShape` and `wf:ValueLocalityShape` —
and could only verify them with a throwaway pyshacl script that was then discarded, because
committing the data that trips them would fail the gate. Both shapes are load-bearing:
the first is the *only* thing distinguishing g N/g COD from g P/g COD now that every ratio
carries the same dimensionless vector, and the second is what keeps the run > instance > family
precedence unambiguous. Neither is tested by anything that runs.


## Resolution (2026-09-02)

A **third pass inside `test-cqs.sh`**, not a third gate — `support/negatives.py` sits exactly
where `dimcheck.py` and `continuity.py` sit, for the same reason: it is neither entailment nor
conformance, so it runs as its own pass over its own graph.

**The filename is the assertion.** A fixture is `ontology/tests/violations/<ShapeName>.ttl`, and
it passes when the validation report carries a result whose `sh:sourceShape` is
`wf:<ShapeName>`. Naming the shape rather than merely demanding non-conformance is what pins a
fixture to a shape; not demanding *exclusivity* is what keeps fixtures writable, because a
mutation routinely trips two shapes at once — the `NullDimensionKindIdentityShape` fixture trips
a second one and is correct anyway. Extending `# expect:` was rejected: the CQ runner's graph
must conform, this one must not, and a violation has a focus node and a source shape that no
SELECT returns.

**A fixture stands alone** on the ontology + shapes closure, never merged with
`instances*.ttl`. The scaffolding cost is real — a fixture mints its own model, symbols and
values — but a fixture built as a delta against the positive ABox shifts meaning whenever that
ABox moves, and can pass because of something the ABox happens to say. **OWL-RL runs after the
fixture is loaded**, then `sh:rule` in place, then validation: the same three passes `audit.py`
runs, so a shape fires here for the same reason it would fire on production data. Several shapes
target classes reachable only by entailment, and a fixture validated without inference would
silently never trip them.

**Pairing is enforced, but not yet switched on.** `--enforce-pairing` fails the run when a shape
carrying a constraint has no fixture; shapes whose only content is `sh:rule` are exempt, because a
rule derives triples rather than rejecting data and a CQ can already ask whether the derived
triple arrived. The flag is off until the back-fill lands — one line, flipped once, no allowlist
file to rot.

**Blast radius: 59 constraint-bearing shapes**, of which two now have fixtures — w3's
`wf:NullDimensionKindIdentityShape` and `wf:ValueLocalityShape`, the two the ticket named as
load-bearing and unverified. The other 57 are [[w43-back-fill-the-negative-fixtures]]. Every run
prints them by name into `ontology/tests/audit-report.md`, which is generated and gitignored —
the coverage gap is visible on each run, not in a diff.

The harness was checked the way it checks shapes: breaking `wf:ValueLocalityShape`'s SPARQL by one
character turned its fixture red and the run non-zero. Both gates green.
