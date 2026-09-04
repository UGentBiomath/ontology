# A published number reaches a compiled model

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
