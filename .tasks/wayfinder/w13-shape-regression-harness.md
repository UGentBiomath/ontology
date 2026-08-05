# Give SHACL shapes a regression test

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
