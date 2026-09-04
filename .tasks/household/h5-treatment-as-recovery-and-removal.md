# The treatment units as recovery and removal fractions

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-09-04)
- **blocked by:** [[h12-what-a-parameter-value-is-worth]], [[h15-where-the-household-numbers-come-from]]
- **map:** [[map]]

## Question

The house has a membrane bioreactor, a reverse-osmosis skid and an infiltration unit. None has
a model family, and real ones are [[h9-the-membrane-bioreactor-family]] and
[[h10-the-reverse-osmosis-family]].

For the house to run at all, each needs a family now, and the honest cheap one is what the
previous attempt used: a recovery fraction on the flow and a removal fraction per component —
two algebraic expressions the eighteen-operator language writes today. The legacy
`src/case_studies/household/composition/lumped.py` is the shape, not the source.

The point of this ticket is that **every gram of new physics in the first house run should be
in the storage**, not in the treatment units. A removal fraction is honest for that purpose
and keeps the family roster closed.

Open: one family generic over the component with a per-component removal coefficient, or one
family per unit type. The coefficient shape is `wf:definedBy`'s widened range (w5), so a
removal may be a bare literal or an expression.

**Confirmed 2026-09-03.** The removal fractions are family-default parameter values with a
plausible range and a citation, the shape [[h12-what-a-parameter-value-is-worth]] settles,
and the mirror image of what [[h4-a-usage-point-is-not-a-process-unit]] adds on the
emission side. [[h15-where-the-household-numbers-come-from]] supplies the values.

## Resolution

**Three families, and a published number is a fact about a kind of unit.**

`domain/treatment.ttl` gains three model families, carved by what a unit does to a stream
rather than by what kind of device it is, so one family serves every unit whose arithmetic
is the same:

- **Fractional separator** — a feed divided into a product and a reject. A recovery fixes
  the share of the flow leaving as product and a removal fixes the share of each
  constituent's *mass* diverted to the reject. Both outlet compositions are guarded against
  their own outlet running dry, exactly as a mixer's mean is.
- **Fractional reducer** — one outlet, the flow unchanged, each constituent's
  *concentration* cut by a share. Nothing balances across it and its expressions are not
  balance laws: where the removed material went is a property of the unit, not of the
  arithmetic.
- **Capped reducer** — one outlet, each constituent leaving at `min(feed, ceiling)`. For
  units the books publish as an effluent quality rather than as a share, which is how a
  membrane bioreactor is published, because the fraction it corresponds to moves with every
  feed. The minimum rather than the ceiling itself, so a feed already cleaner than the unit
  achieves is not made dirtier by passing through it.

**The arrow points from the kind to the numbers, not from the numbers to the kind.** A
typical performance is true of a *kind* of unit and of no particular one, so the published
set hangs off the class by an `owl:hasValue` restriction on `wf:drawsDefaultsFrom` and
reaches every unit of that kind through the reasoner, subkinds included, with nothing
written for them. This was prototyped against four candidate shapes
(`research/h5-how-a-unit-reaches-its-numbers.py`); it is the only one the reasoner
materialises, which is what the ticket required.

**A removal names what it is a removal of, on one of two rosters.** A conservative
(`core/model.ttl`) where the quantity is one a mass balance runs on; a water quality
parameter (`domain/qualities.ttl`) for everything else a published table is written
against. The books make the second the common case: rejection is published by species —
nitrate, sulfate, chloride — and not by aggregate parameter. `wf:forConservative` widened
its domain to any quantity value to carry this; `wf:forParameter` is new.

**The tables.** `ontology/models/removal-defaults.ttl` — reverse osmosis on municipal
wastewater as a separator, and membrane bioreactor effluent as a capped reducer, both from
Tchobanoglous et al. (2014). Two conventions are stated in the module rather than left
implicit: where a source gives a range and no typical, the value is the midpoint and the
range is its bracket; and where a source publishes a *rejection* and the family wants a
mass share, the two are related through `f = 1 - r(1 - R)` at the published recovery. The
feed the RO numbers hold for rides on the set as `wf:holdsUnder`, which is what a consumer
chooses on.

**What was deliberately left out.** No primary clarifier table: it needs
`wf:PrimaryClarifier` and `wf:SecondaryClarifier` minted, and only `wf:Clarifier` exists.
No log-reduction credits: reverse osmosis rejects bacteria and viruses by 4-7 log, and a
log credit sitting on a mass-share symbol is a number the arithmetic cannot honour, so
`wf:Log10Reduction` waits for a disinfection family. No two-outlet capped variant, which
is the secondary clarifier's case and nothing here needs it.

Four CQs (`cq287`-`cq290`), four shapes, `validate.sh` and `test-cqs.sh` green at 290 CQs.
`cq136` was scoped to the plant it asks about: it read "which of *a plant's* bioreactors"
and counted every bioreactor in the test graph, so the new membrane bioreactor broke it.

Two tickets came out of the work: [[h17-every-shape-proves-it-fires]] and
[[h18-a-published-number-reaches-a-compiled-model]]. The second is where Q14's
`build.py` filter went — nothing consumes these tables yet, because the tables key on the
conservative while the pipeline's component coordinate keys on a symbol, and one family
serving many kinds needs the unit's `wf:drawsDefaultsFrom` as a filter that neither
`extract.py` nor `build.py` reads.
