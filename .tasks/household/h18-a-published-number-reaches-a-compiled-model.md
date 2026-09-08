# A published number reaches a compiled model

- **type:** `wayfinder:grilling`
- **status:** open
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
