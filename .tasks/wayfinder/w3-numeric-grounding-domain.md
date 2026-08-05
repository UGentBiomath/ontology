# Design the numeric-grounding domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
