# Design the reaction-network domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-08-06b)
- **blocked by:** [[w1-bsm1-in-todays-vocabulary]], [[w3-numeric-grounding-domain]], [[w6-model-family-canon]], [[w15-model-expression-domain]]
- **map:** [[map]]

## Question

The locked hybrid decision puts the Petersen/Gujer matrix in RDF. Today there is nowhere to
put it: `wf:consumes` / `wf:produces` are bare participation relations, and the comment at
`core/process.ttl:143` promises a "negative stoichiometric coefficient" that has no home.

The domain to design, whole:

- **What a reaction network is.** ASM1 is eight processes over thirteen components with a
  coefficient at each intersection. Is the network an entity in its own right, or does it
  fall out of the processes and components already in `core/process.ttl`?
- **Where a coefficient lives.** At the (process, component) intersection — but as what?
  A reified cell, a property on the process, a property on the component? This is the same
  reification choice `wf:CompositionCoefficient` already made for CBIM; decide whether
  stoichiometry reuses that pattern, generalizes it, or is genuinely different.
- **World side vs. model side.** `core/process.ttl` holds real conversion processes in real
  tanks; `core/model.ttl` holds the information artifacts about them. A stoichiometric
  coefficient is a claim of the model, not a quality of the tank. Confirm which side it sits
  on and what relates it to the other — the quality/ICE split is what BFO was chosen for.
- **Conservation as a checkable claim.** CBIM composition coefficients already exist so that
  interface conversions balance. A stoichiometric column should balance over the same
  conservatives (COD, N, P, charge). Is that one mechanism or two, and can the balance be
  checked by SHACL rather than asserted?
- **Rate law identity.** `core/model.ttl` has a `wf:Law` taxonomy with `wf:MonodGrowthLaw`
  and friends. A rate law is one column's multiplier. What ties a law instance to the process
  whose rate it is, and what distinguishes ASM1's aerobic-growth rate from ASM3's?
- **Switching functions.** ASM1's rates are products of Monod and inhibition terms over
  several components. The algebra stays in code, but does the graph record *which* components
  a rate depends on? Without that, no one can ask what a process is sensitive to.

Landing this domain means a module, competency questions, negative controls, both gates green.

## What [[w3-numeric-grounding-domain]] routed here

Two numeric-grounding pieces turned out to be this ticket's, not w3's:

- **A composition matrix is parameterized, and nothing says so.** ASM1's `i_XB` is 0.08 as a
  rate-expression parameter and 0.08 as X_BH's nitrogen composition coefficient. The two are
  numerically coincidental by domain convention and no property connects them, so overriding
  `i_XB` in a run leaves the composition stale and the CBIM continuity check runs on the old
  number. The fix is a property saying a composition coefficient's value is supplied by a
  parameter symbol — which is a claim about how a Petersen matrix is built, hence this ticket.
  Once it exists, the consistency check is trivial and belongs with it.
- **`wf:mappingCoefficient` is still a bare `xsd:decimal`** — the one number in the ontology
  that does not reach its meaning through a value node and a substance-qualified unit, now that
  `wf:CompositionCoefficient` does. Its unit is *derivable* from the source and target symbols'
  declared units, so a stated unit that contradicts the derivable one would be a detectable
  error. Fold it in when deciding whether stoichiometry reuses the `wf:CompositionCoefficient`
  reification.

## What [[w1-bsm1-in-todays-vocabulary]] hit

**The composition matrix worked.** With 0.75 g SS/g COD declared on each of the five ASM1
particulates, the ASM1 → Takács boundary needs no interface conversion: the numbers are
already in the graph. That is a positive result for reusing `wf:CompositionCoefficient` for
stoichiometry.

**But X_TSS has no home.** It is neither solved for nor supplied — it is the sum, and nothing
in the vocabulary states that a symbol *is* an aggregate over a conservative. A derived symbol
is a third kind alongside state and parameter, or it is a relation between symbols; either
way it is missing, and the settler cannot be fed without it.

## Decisions so far

Grilling, 2026-08-06 (JD). Six of the ticket's questions are settled; the module waits on
[[w15-model-expression-domain]], which this session cut out and which now blocks this ticket.

**The family is the reaction network.** No `ReactionNetwork` class. `wf:declaresProcess`
joins `wf:declaresSymbol` on `wf:ModelFamily`, ranging over a model-side process declaration;
the network is the closure of a family's symbol roster and process roster. A
`wf:ConversionProcess` happening in a tank reaches its definition the way a model variable
reaches its symbol — which is what stops BSM1's forty process individuals (five reactors ×
eight processes) from each carrying their own copy of ASM1.

**A stoichiometric coefficient is model-side, without exception.** It hangs off the process
declaration on the family, never off the happening in the tank: ASM3 makes a different claim
about the same nitrification in the same vessel. Consequence for `core/process.ttl` — the
"(negative stoichiometric coefficient)" promise in `wf:consumes`/`wf:produces` is to be
struck, not fulfilled. Those two stay bare participation, naming which constituents a real
conversion involves and carrying no numbers.

**Cells hold expressions, not numbers and not continuity closures.** This was put to a
prototype (`assets/w5-stoichiometry-prototype.py`, run under `uv`), which built ASM1's matrix
three ways and compared each against the published one at BSM1 parameters and again after a
run overrides `i_XB`:

| | reproduces published | after `i_XB` override | authored in RDF |
|---|---|---|---|
| numbers | exact | **33–77% wrong** | 30 decimals |
| expressions | exact | exact | 30 expressions |
| continuity | 0.3% worst | 0.3% worst | 13 cells, 0 expressions |

Frozen numbers are dead — one override and the matrix is silently wrong, which is the failure
[[w3-numeric-grounding-domain]] routed here. Between the other two, **expressions win** once
the scope decision below is taken, because their only charge was an expression language the
graph is now carrying anyway. Continuity demotes from generator to **optional check**, and is
worth keeping as one.

Three findings from the prototype survive the choice and belong to whoever lands the module:

- **Continuity generates the literature's magic numbers.** ASM1's 2.86 g COD/g N is
  64/14 − 24/14, the difference between nitrate and dinitrogen on the COD scale. Closing COD
  over anoxic growth reproduces `-(1-Y_H)/(2.86·Y_H)` exactly — but only with `S_N2` present
  as an untracked component. Without it the closure yields `4.57` in place of `2.86`.
- **The published matrix is rounded and the graph need not be.** The prototype's entire 0.3%
  residual is the paper's 2.86 and 4.57. Relatedly, the w1 plant TTL's charge coefficient
  `0.0714` should be 1/14 to more digits, or tier-0 exactness is spent on a rounding.
- **The normalisation is a printing convention.** ASM1 prints per unit biomass, giving
  `-1/Y_H`; the same column per unit substrate is `-1` and `+Y_H`. Under continuity all
  thirteen authored cells are then ±1 or a bare parameter reference, with no algebra at all.
  Not the chosen path, but it is why "expressions in RDF" was never actually forced.

**`wf:Conservative` splits.** Add `wf:ReactionConservative` as a subclass. COD, TotalNitrogen,
TotalPhosphorus and Charge are both; TSS is a conservative and **not** a reaction one — growth
makes biomass at 0.75 g TSS/g COD out of soluble substrate carrying none, so TSS closes across
a mixing or an interface and never across a reaction. Without the split, a continuity check
flags correct ASM1 as broken.

**X_TSS gets `wf:DerivedSymbol`, and the general map stays.** Two mechanisms, not competing.
`wf:ModelInterface` + `wf:VariableMapping` remains the arbitrary port-to-port conversion
vector and is untouched. `wf:DerivedSymbol` covers only the aggregate case, where its whole
content is one triple (`wf:aggregatesConservative wf:TSS`) and every coefficient is already in
the composition matrix — writing 0.75 out five times as variable mappings is exactly the drift
w6 deleted cells to avoid.

## Resolution

Grilling, 2026-08-06 (JD). The five remaining questions settled and the module landed.

**A stoichiometric coefficient is a sibling of `wf:CompositionCoefficient`, not a reuse.**
Same shape — owner, target, content — and every slot differs: the owner is a process
declaration, the target is a component symbol (`wf:forComponent`, deliberately *not* a
subproperty of `wf:valueOf`, since a cell is a ratio between two scales and not a number of
the component), and the content is a tree. Not a `qudt:QuantityValue` for that last reason.
What generalises instead is the *content slot*: `wf:definedBy`'s range widened to the union
`wf:operand` already ranges over, so all three coefficient kinds — composition,
stoichiometric, mapping — state their value as an expression, a bare symbol, or a literal.
That one amendment is the fix for the `i_XB` drift [[w3-numeric-grounding-domain]] routed
here.

**A row's rate is a symbol.** `wf:ProcessDeclaration` carries `wf:hasRateSymbol` to a
`wf:DerivedSymbol`, which is `wf:definedBy` the tree. Naming ASM1's rho_j gives the rate a
unit, which is what makes a column dimensionally checkable — cell times rate has to land in
the component's own unit per day. `wf:DerivedSymbol` therefore widened past its earlier
X_TSS scoping to its real genus, *computed rather than solved for or supplied*, with the
aggregate case shorthanded by `wf:aggregatesConservative`.

**A law records the symbols it reads for free.** No new property: `wf:operand` rides
`wf:hasPart`, so a rate expression's parthood closure already is its dependency set. Adding
a `readsSymbol` would be a second home that can disagree with the first.

**`wf:mappingCoefficient` retired.** A `wf:VariableMapping` states `wf:definedBy` like the
other two, so it inherits the parameterisation and the bare `xsd:decimal` is gone. Its value
node carries a unit after all — not because the unit is needed (it is derivable from the
source and target symbols) but because `cq52` makes every value node carry one, and an
exception for this one would be the only bare number in the ontology.

**`S_N2` is a fourth kind of symbol.** `wf:UntrackedSymbol` — neither solved for, supplied,
nor computed, declared so its composition enters the balances. Verified by mutation: dropping
its cell from anoxic growth misses COD by 19.7% and nitrogen entirely. The four symbol kinds
are pairwise disjoint, no covering axiom.

**Continuity runs in Python.** `support/continuity.py`, a sibling of `dimcheck.py`, gated by
`test-cqs.sh`. SHACL keeps the structural half. Tolerance is 0.5% of the row's largest term,
because the published matrix is rounded — the anoxic COD row closes to 0.033%, which is
entirely ASM1's 2.86 standing in for 40/14.

**Published numbers stay published.** Authoring 2.86 as the exact ratio would close the
balance and move the model 0.1% away from every ring-test implementation, all of which used
the printed number. Unit conversions are the exception and go exact.

### What landed

`core/reaction.ttl` (new, six terms), plus `wf:DerivedSymbol`/`wf:UntrackedSymbol`/
`wf:aggregatesConservative`/`wf:ReactionConservative` in `core/model.ttl`, the `wf:definedBy`
widening in `core/expression.ttl`, and the struck stoichiometry promises in
`core/process.ttl`. Ten CQs (`cq126`–`cq135`), five shapes each verified by mutation, both
gates green and the OWL 2 DL profile check passing.

Test ABox carries three of ASM1's eight rows — aerobic growth, anoxic growth, decay — chosen
so that between them they exercise a cell that is an expression over a parameter, a cell that
is a bare parameter reference, a cell that is a literal, a column that closes exactly and a
column that closes only to the published rounding. The other five rows are authoring, not
design, and belong with the plant TTL.

### Found on the way

- **A fabricated QUDT IRI shipped in `core/units.ttl`.** `quantitykind:MassDensityRate` does
  not exist in QUDT; `wf:GM-PER-M3-DAY` had pointed at it since the unit was minted. `cq41`
  missed it because the guard only inspects `wf:` predicates and `wf:hasQuantityKind`, never
  `qudt:hasQuantityKind`. Replaced by a native `wf:VolumetricConversionRate` terminating at
  the real `quantitykind:MassConcentrationRateOfChange`.
- **The vendored QUDT subset had drifted from the query that generates it.** Six terms lived
  in the file and not in `support/qudt-subset.rq`'s VALUES block, so a rebuild would have
  silently dropped them; one of those, `quantitykind:AmountOfSubstancePerUnitVolume`, QUDT has
  since renamed. Both repaired, and the subset rebuilt.
- **The OWL 2 DL profile check was failing before this ticket**, on 16 uses of
  `wf:forConservative` in `core/units.ttl`, which declares it nowhere and imports only BFO.
  One stub declaration fixes all of them. `validate.sh` runs `robot reason` and not
  `robot validate-profile`, which is why nothing caught it.
