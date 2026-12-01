# A published number reaches a compiled model

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (h18 session, 2026-09-08)
- **blocked by:** —
- **map:** [[map]]

## Question

[[h5-treatment-as-recovery-and-removal]] publishes what a kind of unit achieves: a
removal keyed to the conservative or the water quality parameter it is a removal of, in
a family default set the unit reaches through its kind. Nothing consumes those numbers
yet, and two things stand between them and a running model.

**The component coordinate does not match.** A value node in a published table says which
constituent it is about with `wf:forConservative` or `wf:forParameter`. The pipeline's
component coordinate is `wf:forComponent`, whose range is a symbol declaration, and that
is what `extract.py` reads and what `build.py` resolves against. A conservative is not a
symbol, so the two do not meet. Whether the tables should carry both, whether the
pipeline should learn the conservative, or whether a plant states the correspondence
once, is the decision.

**One family serves many kinds.** `wf:FractionalSeparator` is the family for every unit
that splits a feed, so a model conforming to it can see every separator's published set
at once and `build.py` ranks them by nothing. The unit's entailed `wf:drawsDefaultsFrom`
is the filter — a set is a candidate for a model only if the unit that model is of draws
on it — and neither `extract.py` nor `build.py` reads that property today.

Both live in `WaterFRAME/waterframe/`, outside this repository.

**Added 2026-09-08.** The second half of this ticket now has a worked instance. `wf:Shower`
and `wf:Toilet` both draw sets of `wf:FixedCompositionSource`, and once the greywater set
gained nitrogen and phosphorus the two sets published different numbers for the same symbol
and the same conservative — greywater nitrogen against blackwater nitrogen, which is not a
disagreement but two waters.

`cq286` settles what counts as a rival offer: two sets compete only where one consumer
reaches both, either through a single unit drawing both sets or through a model conforming
to a family that no unit kind narrows. That is the rule `build.py` needs when it ranks
candidate sets, stated on the graph side where the query could already express it.

**Narrowed 2026-09-08 by [[h32-what-a-plant-tracks-when-nothing-reacts]].** The first half —
the component coordinate not matching — is gone for the house. A plant that carries a
substance whole names the substance quantity itself as its component, so `wf:forConservative`
on a published value and the component coordinate are the same thing and the join is direct.
The mismatch survives only for a plant that both reads published numbers and resolves finer
than the quantity they are keyed on, whose components are symbols. That is a BSM1-shaped
problem, and no household ticket is behind it. The second half — one family serving many
kinds, and `wf:drawsDefaultsFrom` as the filter — is untouched and is what remains here.

## Resolution

A family default set says what a *kind* of unit typically achieves, so one family holds
a set per kind and the family alone never says which set is about this unit.
`wf:drawsDefaultsFrom` says it, and the pipeline now reads it.

1. **The entitlement is read from the kind, in one query.** `extract.py` gains
   `_read_entitlements`: `?unit rdf:type/rdfs:subClassOf* ?kind`, then the
   `owl:hasValue` restriction on that kind, plus a branch for a draw asserted on the
   unit itself. A SPARQL property path gives the subkind inheritance with no reasoner,
   which matters because `load()` is a bare `graph.parse()` and nothing in
   `waterframe/` had ever walked a class hierarchy. The result is a new
   `Extract.entitlements`, unit to sets, filtered to the units the read models are of.
   `extract` mirrors; it selects nothing.

2. **`build.resolve` narrows the family tier before it ranks it.** A family-tier offer
   survives only if the model's unit is entitled to the set it comes from —
   `_entitled(model, family)`, which is the unit's draws restricted to sets published
   for *this* family, so a unit drawing for one family is not thereby filtered on
   another. Run and instance tiers are untouched: they name a model directly.

3. **A unit entitled to nothing takes the family's offers as they stand.**
   `wf:asm1_defaults` reaches BSM1's reactors with no kind drawing it, and
   `wf:parameterSetFor` alone has been the entitlement for four modules. This is
   `cq286`'s own rule — two sets are rivals where one consumer reaches both, through a
   unit drawing both or through a family no kind narrows — so the graph side and the
   compiler now say the same thing.

4. **Kind specificity is not resolved, and is now forbidden rather than promised.**
   `domain/treatment.ttl` claimed a subkind's set beats its parent's on the tiers' own
   precedence. `_narrowness` ranks by coordinates and reach, which ties, so the pair
   would have been an `ambiguous` warning and the lower number. Nothing in the graph is
   in that state and a ranker for zero instances is speculation, so `cq329` forbids the
   arrangement — a kind and a subkind publishing rival numbers for one symbol — and the
   comment states what holds. Mutation-verified: a subkind of `wf:Shower` drawing
   `wf:blackwater_defaults` turns the gate red.

**The proof.** `tests/test_entitlement.py`: a shower is entitled to the greywater
numbers and to nothing else, a mains feed on the same family is entitled to nothing, a
drawn set beats a rival the unit does not draw, and two sets a unit reaches alike still
record `ambiguous`. Both halves mutation-verified — breaking the class walk and
disabling the filter each fail exactly one test. 71 pipeline tests green.

**[[h19-one-greywater-family-not-two]] folded in.** Too small for a ticket once the rule
above was settled. `wf:house_greywaterComposition`, a model family invented for one test
file, is gone; its two disagreeing greywater COD claims — 400 g/m3 from a cross-study
review, 230 from one instrumented household — now hang off `wf:FixedCompositionSource`
as `wf:SRC_C_out` values keyed to `wf:OrganicCOD`. The rivalry survives because
`wf:house_greywaterSupply` draws both sets, which is `cq286`'s first branch stated
directly on the individual rather than on a kind minted to hold it. It does not draw the
general mixed-greywater set, so the fixture stays a two-way disagreement.
`cq282` and `cq283` gained the `wf:drawsDefaultsFrom` hop the family alone no longer
covers; `cq284` and `cq286` needed no change. Every `# expect:` line is unchanged.

329 CQs, `test-cqs.sh` and `validate.sh` green.
