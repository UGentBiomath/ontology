# What a model carries, and what it is a quantity of

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-09-08, h35 grilling)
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

## Resolution

Grilled 2026-09-08. Seven decisions, all settled:

1. **Two links, not one.** An `owl:ObjectProperty` `wf:quantifiesConservative`
   (domain `wf:SymbolDeclaration`, range `wf:SubstanceQuantity`, functional) carries
   the structural, reasoner-enforced link. The existing `wf:quantifies` annotation
   carries the optional chemical link to a constituent class. A symbol may carry
   one, the other, or both.

2. **`wf:Conservative` was misnamed — five of its ten instances are fractions.**
   `wf:OrganicCOD`, `wf:BiodegradableCOD`, `wf:KjeldahlNitrogen`, `wf:BOD5`,
   `wf:PollutionUnit` don't balance across reactions — they're fractions of a
   conservative. New common parent `wf:SubstanceQuantity` (subclass of
   `obo:IAO_0000030`), with `wf:Conservative` and `wf:Fraction` as disjoint
   subclasses. The five true conservatives stay; the five fractions become
   `a wf:Fraction`.

3. **`wf:aggregatesConservative` becomes a subproperty of
   `wf:quantifiesConservative`.** Totalling is a kind of quantifying. Range
   widens to `wf:SubstanceQuantity`.

4. **New `wf:fractionOf`** (domain `wf:Fraction`, range `wf:SubstanceQuantity`,
   functional). Distinct from `wf:statedOnScaleOf` (h30's measurement-scale
   relation), though both usually co-occur.

5. **BFO-anchored axis values.** Solubility and biodegradability are BFO
   dispositions (`rdfs:subClassOf obo:BFO_0000016`); metabolic function is a BFO
   function (`rdfs:subClassOf obo:BFO_0000034`). Axis values (Soluble,
   Particulate, ReadilyBiodegradable, SlowlyBiodegradable, NonBiodegradable,
   Heterotrophic, Autotrophic) are subclasses. `wf:splitBy` is an annotation
   property (like `wf:quantifies`) because axis values are classes — same
   trade-off the design already accepted for constituents.

6. **`wf:splitBy` lives on both fractions and symbols.** Fractions carry it
   where a fraction is a named measurement category (BiodegradableCOD `splitBy`
   Biodegradable). Symbols carry it where a model splits finer than the fraction
   roster (S_I `splitBy` Soluble, NonBiodegradable).

7. **Fractions are stated, not constrained.** No exhaustiveness axiom, no
   sum-to-lump shape. `continuity.py` already enforces conservation numerically.
   A lump with one fraction is under-described, not a violation.

**ASM1 retrofit:** ~28 new triples on existing symbol individuals. No new IRIs,
no golden fixture changes. Left to downstream tickets: h18 (removal-to-symbol
conversion), h32 (plant-level roster).

Blocks [[h32-what-a-plant-tracks-when-nothing-reacts]].
