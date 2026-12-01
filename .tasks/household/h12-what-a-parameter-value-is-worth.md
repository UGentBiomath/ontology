# What a parameter value is worth, and where it came from

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** JD (claimed 2026-09-03)
- **blocked by:** —
- **map:** [[map]]

## Question

A family-default parameter value is the ontology's way of saying "this is the typical
number for this kind of unit". Nothing on it says how typical, and nothing says who says
so. Both are needed the moment the house is populated with per-appliance emission numbers
and per-unit removal fractions, because those come out of literature and vary by a factor
of several between houses.

Settled 2026-09-03, out of the [[h3-the-reuse-waters-are-stream-kinds]] grilling:

- **Numbers live on units, never on media.** A usage point's model carries what it emits,
  a treatment unit's model carries what it removes — mirror images of one another. A
  stream kind stays a bare label. The typical value *is* the family-default parameter tier
  that `core/model.ttl` already defines; an instance override *is* this particular house.
  No new tier and no new place for a number.
- **A family-default value gains a plausible low and a plausible high**, and its own
  citation. One record carries typical, low and high together with the source they all
  came from, rather than three records that can drift apart.
- **No derived shortcut from a medium to a number.** Asking what greywater typically
  carries is a walk — medium to the ports that carry it, to their units, to the family,
  to the defaults — and the walk is the answer. A materialised `wf:typicalConcentration`
  on `wf:Greywater` would re-create the merged axes the stream-kind decision refused.
- **Propagation stops honestly at a junction.** One hop upstream of a single unit yields a
  real number. Past a mixing junction the answer is the *set* of upstream contributors and
  their ranges, never a fabricated mixed average — computing the mixed number is the
  flowsheet's job, and the graph must not pre-empt it with arithmetic it cannot justify.

Open: whether the low and high reuse `core/study.ttl`'s `wf:lowerBound` / `wf:upperBound`
by widening their domain off `wf:DesignVariable`, or are minted fresh. A design variable's
bounds are a sweep instruction and these are a plausibility claim; the two read alike and
mean different things.

Ships the medium-to-typical-values walk as a CQ, and the upstream-propagation queries
including the negative one that proves no mixed average is invented.

## Resolution (2026-09-03)

**A spread is variation in the world, not confidence in a number.** Three things were
wearing one set of clothes in the h15 findings — real scatter across houses, our
ignorance about an unverified compiled table, and two sources disagreeing. Only the
first is what `wf:plausibleLow` and `wf:plausibleHigh` claim. A number nobody knows well
enough to bracket carries no bracket, and one nobody trusts well enough to publish is not
a default: verification is a gate on landing, not a grade to publish, so no confidence
vocabulary was minted.

**Minted fresh rather than widened.** `core/study.ttl`'s `wf:lowerBound` and
`wf:upperBound` are a sweep instruction read by a run generator; widening them off
`wf:DesignVariable` would have made every family default in the graph look like something
a study varies. The two new properties are bare decimals on the value node, sharing the
unit its `wf:hasUnit` already names, so a range cannot be stated in a unit its own value
is not.

**`wf:holdsUnder` is what a set is chosen on.** Agreeing that selection belongs to the
consumer rather than to the ontology forced a term anyway: two competing sets were
distinguishable only by a bibliographic string, which no agent can select on. The range is
open because the conditions are of no one kind — a temperature, a place, a collection
method. `wf:asm1_defaults` now says what was already true and unstated, that its nineteen
numbers are ASM1's at 15 °C, and the source is corrected to the BSM1 manual, which is where
they actually come from.

**Provenance is `dc:source`, as `domain/compliance.ttl` already does it** — a DOI where one
resolves, a bibliographic string where none does. Required on every family-default value,
satisfied by a citation on the value *or* on the set supplying it, since a set drawn from
one publication should cite it once. `examples/minimal-plant.ttl`'s invented teaching values
say so in words, which is the whole point of making the rule universal.

**Disagreement is found, not forbidden.** `build.py` merges every family-default set serving
a family, ranks two disagreeing offers by nothing, flags `wf:ambiguous` and takes the lower
by sort order. The graph still publishes both, because a research graph is honestly in that
state until somebody names what separates the sources; `cq286` makes the pair queryable with
both citations. Teaching a *run* to choose is `build.py`'s job and belongs to
[[h7-run-the-household]], noted there.

**Three shapes, three negative fixtures.** A spread lives only in a family-default set; its
ends bracket its value; a family default names a source. Two of the three were first written
with `$this` inside a `UNION`, which pyshacl binds through rdflib's `initBindings` and
rdflib does not propagate into UNION branches — one shape silently matched nothing and
conformed on data built to violate it, and its sibling fired for the wrong reason. Both are
now split into separate `sh:sparql` constraints on the same node shape. In
`.tasks/lessons.md`.

**Five CQs, `cq282`–`cq286`.** The medium-to-typical-values walk returns both competing
greywater claims with their sources; one hop from a single characterised source returns one
real number; the junction returns its contributors — three sources, four claims, one of them
offering none at all, which is why an average would be invented rather than computed; and
`cq285` forbids a stream kind carrying a number of its own, the standing guard on
[[h3-the-reuse-waters-are-stream-kinds]]'s reason for keeping the media bare. Fixtures for
the greywater and reclaimed supplies in `tests/instances_control.ttl`, with real numbers from
[[h15-where-the-household-numbers-come-from]].

286 CQs and all six negative fixtures green; `validate.sh` green and every module still in
the OWL 2 DL profile.
