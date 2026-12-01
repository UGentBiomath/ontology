# Design the numeric-grounding domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** —
- **map:** [[map]]

## Question

Where does a number legitimately attach in WaterFRAME, and what is it a number *of*?

`core/units.ttl` has `wf:QuantityValue` with `wf:numericValue` + `wf:hasUnit`, and
`domain/compliance.ttl` uses it for regulatory limits. But nothing connects a
`wf:ModelParameter` or `wf:ModelConstant` to a value, and `wf:CompositionCoefficient` sets a
competing precedent with a bare `xsd:decimal` and no unit at all. Two patterns are already
in the file for the same job.

The domain to design, whole:

- **Value identity.** Is a quantity value a shared node (one "6.0 /d" reused everywhere) or
  always local to what it values? What is its identity criterion?
- **Nominal vs. run-specific.** A plant has a design volume; a run has an initial condition;
  a calibration produces a parameter set. All three are numbers attached to the same model
  variable, and they are not the same claim. What distinguishes them ontologically?
- **Dimensionless and ratio quantities.** Stoichiometric and composition coefficients carry
  real dimensions (g COD per g COD, g N per g COD) that happen to cancel. Does the existing
  dimension machinery in `core/units.ttl` — including `wf:DimensionalCrossing` — handle them,
  or does a ratio need its own treatment?
- **Initial conditions.** A value of a state variable at the start of an interval. Is that
  this domain's business or the run's?
- **Vectors.** Thirteen ASM1 states per reactor, forty layers in a settler. Is there ever an
  ordered collection of values in the graph, or does that always stay outside it?

Landing this domain means a module, competency questions that exercise inference rather than
lookup, negative controls, and both gates green.

## What [[w1-bsm1-in-todays-vocabulary]] hit

The vector question is not hypothetical: BSM1's settler is one `wf:StateModelVariable` per
component standing for ten layer values, with `wf:cellCount 10` the only hint that it does.
Nothing says the variable is indexed, in what order, or that the count and the variable are
related at all. Whether that stays outside the graph is this domain's call; that it is
currently *unstated rather than excluded* is the finding.

## Resolution

Landed in `ontology/core/units.ttl`, `ontology/core/model.ttl` and the two shape files — no new
module, since every piece has a natural existing home and a wrapper would have split the domain
anyway. Both gates green: HermiT consistent with all classes satisfiable, 95 CQs passing, SHACL
conforming, 12787 triples post-inference.

**A number attaches to one subject, named once.** `wf:valueOf` is functional, a subproperty of
`is about`, with domain `qudt:QuantityValue` and range `wf:MeasurableQuantity` ⊔
`wf:SymbolDeclaration`. `wf:forSymbol` is now a subproperty of it and `qudt:quantityValue` its
inverse, so the world-side path `compliance-shapes.ttl` already used keeps working unchanged.
Because `wf:valueOf` is functional, `qudt:quantityValue` is inverse-functional — one value node
belongs to one quality, which is the identity rule made axiomatic rather than documented.

**World-side and model-side numbers are never the same assertion.** Both sides carry their own
value; nothing forces them equal. A run that optimizes a tank volume moves the model's number on
purpose, and a pre-construction design has no tank to bear a volume at all. The link between
them is `wf:representsQuantity` — the widened rename of `wf:representsStateVariable` — required
on state model variables and *optional* on model parameters. The optionality is the load-bearing
part: it is what makes a model with no physical counterpart legal (cq95).

**The graph states a discretization's shape, never its contents.** `wf:cellCount` keeps saying
how many; new `wf:hasCellOrdering` says along what axis and where ordinal 1 sits, over a closed
roster of two individuals (depth downward, along flow). No per-cell value nodes, no ordered
collections. Cell individuals stay permitted and never load-bearing — cq93 pins the invariant
that a model with a count and no cells still answers everything. A cell is model-side, not a
fiat part of the tank, because two models carve one settler differently.

**Ratio quantities are substance-qualified.** Seven units and seven minted quantity kinds,
derived from the exact 24 composition coefficients in `assets/w1-bsm1-plant.ttl` — COD/COD,
TSS/COD, N/COD, COD/N, N/N, charge/N, charge/charge. All seven share the one dimensionless
vector and are told apart only by kind, so `units-shapes.ttl` gained a null-dimension
kind-identity check that compares *asserted* kinds and never walks `wf:broaderKind` upward — the
transitive walk would pass g N/g COD against g P/g COD, which is the confusion the shape exists
to catch. `wf:CompositionCoefficient` is now a `qudt:QuantityValue` subclass carrying
`wf:numericValue` and a ratio unit natively; `wf:coefficientValue` is deleted. `unit:UNITLESS`
needed no retiring — it was never declared in `ontology/`, only in the w1 prototype asset.

**Value identity is subject plus occasion.** Local when supplied to an occasion, shared when it
*is* the fact. `wf:ValueLocalityShape` rejects a value reachable from two parameter sets, which
is what would otherwise make run > instance > family precedence ambiguous, since the tier lives
on the set and not on the value. Physical constants and published limits are deliberately
outside that rule and keep validating. A second new shape closes the previously unchecked
duplication of `wf:hasUnit` across a symbol and the values supplying it.

**An initial condition is a defined class** — a value node whose symbol is a `wf:StateSymbol`,
carried by a `wf:RunParameterSet`. It works only because the symbol types are already disjoint,
so it adds a definition and no terms (cq91, cq92). Nothing temporal is asserted; w4 owns when
"the start" is.

Nine CQs, cq89–cq97, six of them negative controls.

### Two pieces deliberately not landed here

**The `i_XB` consistency check could not be written as specified, and the reason is a real
finding.** The spec assumed a link between `i_XB` the ASM1 parameter and X_BH's nitrogen
composition coefficient. No such link exists — both are 0.08 by domain convention and nothing
in the graph connects them. Writing the check would mean either hardcoding symbol IRIs, which
breaks the family-agnostic pattern every other shape follows, or minting a property saying a
composition coefficient's number is supplied by a parameter symbol. That property is the
statement that a composition matrix is *parameterized*, which is the Petersen-matrix question,
so it moved to [[w5-reaction-network-domain]] as a named demand rather than being guessed here.

**`wf:mappingCoefficient` is still a bare decimal**, the one number in the ontology not reaching
its meaning the way every other one now does. Converting it was specified as last and
deferrable; it was deferred. Also routed to w5, which already owns the question of whether
stoichiometry reuses the `wf:CompositionCoefficient` reification.

### What this exposed about the harness

The two new SHACL shapes have **no committed regression test.** `support/audit.py` requires the
persisted graph to conform, so data that trips a shape cannot be committed; the shapes were
verified with a throwaway script that was then discarded. This is not specific to w3 — it is why
all 33 existing `ask false` CQs test entailment rather than shape firing, and it means no gate
catches a shape that silently stops working. Ticketed as [[w13-shape-regression-harness]].
