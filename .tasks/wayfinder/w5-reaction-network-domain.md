# Design the reaction-network domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w1-bsm1-in-todays-vocabulary]], [[w3-numeric-grounding-domain]], [[w6-model-family-canon]]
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
