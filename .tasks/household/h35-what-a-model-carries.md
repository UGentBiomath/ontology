# What a model carries, and what it is a quantity of

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

No symbol in any model says what substance it is a quantity of.

The world side is built. `domain/qualities.ttl` puts real substances under `wf:Constituent` —
ChEBI atoms and ions, NCBITaxon organisms — and `wf:quantifies` links a measurement parameter
to the substance whose amount it is a magnitude of, 57 times. Its rule for lumped measures is
already stated: a parameter that measures no single substance, an oxygen demand or an
alkalinity or a colour, carries a quantity kind and no link.

The model side is built too. `models/asm1.ttl` declares thirteen state symbols, and
`core/model.ttl` declares ten conservatives that fix what is conserved when two waters meet.

Nothing joins them. `wf:quantifies` occurs in exactly one module and its competency questions,
all world-side. ASM1's readily biodegradable substrate is that substance by its English label
and by nothing a query can read. Nothing says that it and the slowly biodegradable substrate
are both organic COD split by biodegradability, and nothing says a plant carrying one organic
COD number carries that same lump unsplit.

That gap is why [[h32-what-a-plant-tracks-when-nothing-reacts]] cannot be answered as written:
it asks what declares a tracked substance, and the vocabulary has a term for a chemical and a
term for a variable in one particular model, with no relation between them.

Settled 2026-09-08: the whole domain, fractionation included. A lumped measure carried at one
resolution by one model and at another by a second is the case that makes the relation worth
having, and deferring it leaves the house and BSM1 unable to state that they carry the same
oxygen demand.

- What relates a model symbol to what it is a quantity of, and whether one relation covers
  both a symbol standing for a real substance and one standing for a lumped measure.
  `wf:quantifies` is an annotation property because constituents are classes while quantity
  kinds are individuals; symbols are individuals, so the punning that forced that choice may
  not apply here.
- Which existing term a carried lump points at. Oxygen demand is named three times already —
  as a measurement parameter in `domain/qualities.ttl`, as a conservative in `core/model.ttl`,
  and as a unit's substance qualification in `core/units.ttl` — and a component has to point
  at one of them.
- How a fraction knows its lump, whether a lump's fractions are exhaustive, and whether the
  fractions summing to the lump is an axiom, a shape, or neither.
- What retrofitting ASM1's thirteen costs. BSM1 is the working reference the whole pipeline is
  verified against, and its golden fixtures are keyed on those symbols.
- What a removal fraction published against a lump means for a plant that carries the lump's
  fractions instead, and whether that conversion belongs here or with
  [[h18-a-published-number-reaches-a-compiled-model]], whose conservative-to-symbol mismatch
  is the same seam seen from the pipeline side.
- How a plant states which of these it carries, which is
  [[h32-what-a-plant-tracks-when-nothing-reacts]]'s original question and should be
  straightforward once the rest is settled.

Blocks [[h32-what-a-plant-tracks-when-nothing-reacts]].
