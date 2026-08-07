# Design the flowsheet-joins domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Claude (closed 2026-08-07)
- **blocked by:** —
- **map:** [[map]]

## Question

[[w1-bsm1-in-todays-vocabulary]] wrote BSM1 out in the shipped vocabulary and hit the same
hole from four sides: where two streams meet, where one divides, and what flows between the
tanks in between. `domain/treatment.ttl` has thirteen device classes and no mixer, no splitter
and no unaerated reactor; `wf:StreamKind` has seven media and no mixed liquor;
`wf:ModelInterface` is one port to one port with a constant coefficient. BSM1 needs a
three-way merge at reactor 1, a two-way split at reactor 5 and another at the settler
underflow, and none of them is expressible today.

The domain to design, whole:

- **Is a join a unit or a relation?** `treatment-shapes.ttl` already tells the user that
  "mixing happens in a unit, not in a pipe" and that "splitting happens at a splitter unit" —
  the shapes assume classes that were never minted. Either mint them, or change what the
  shapes say. BSM1's merges and splits are not physical vessels in the benchmark; they are
  where the mass balance says two flows combine. Whether that earns a `wf:ProcessUnit` is the
  first question, and it decides the shape of everything below.
- **What carries a split ratio.** The settler underflow divides into Q_r and Q_w; reactor 5's
  outflow divides between Q_int and the settler feed. Two `wf:OutletPort` individuals carry
  the topology and nothing carries the proportion. A ratio on a port, on a stream, on a split
  unit, or as a parameter the pipeline reads — and whether the ratio is even the right handle,
  since BSM1 sets flows, not fractions.
- **The unaerated bioreactor.** `wf:AerationBasin` bundles the vessel with a gas–liquid
  transfer, so an anoxic tank has no class: it falls back to bare `wf:ProcessUnit` and the two
  anoxic compartments stop being a kind. Whether the fix is a superclass, a sibling, or
  splitting the aeration off the vessel onto the axis where it belongs.
- **Mixed liquor.** Five internal streams and the nitrate recycle carry a medium that is not
  influent, effluent or sludge, and `wf:hasMedium` is functional so there is no near-enough
  answer. Leaving it off silences `wf:StreamMediumShape` exactly where wiring mistakes matter.
  Whether the roster grows, or whether medium is the wrong axis for the inside of a train.
- **Mixing as a rule, not a coefficient.** The root wall. `wf:VariableMapping` carries a fixed
  `xsd:decimal`, but concentrations combine flow-weighted: the coefficient is `Q_source / ΣQ`,
  which is not a constant and, for the influent, comes from a time series. A constant linear
  combination is the degenerate case. What states that several mappings into one port *sum*
  rather than overwrite, and what a coefficient is when it is computed rather than declared.
  Conservation is the check: the sum over a merge must balance the same conservatives cq27
  already checks at a single interface.
- **Flowsheet-level symbols.** Q_int, Q_r and Q_w are parameters of the plant, not of any
  model family, and `wf:declaresSymbol` has domain `wf:ModelFamily`. Either a plant model may
  declare symbols, or these are not symbols. Whichever way it goes, something must connect
  Q_int to the stream whose flow it is — today it dangles.
- **The boundary.** A merge whose source is outside the plant. `wf:ModelInterface` requires a
  `wf:ModelOutletPort` at its source, and the influent has none. Shared with
  [[w4-time-and-dynamics-domain]], which owns what a time series *is*; this ticket owns what
  it attaches to.

Landing this domain means a module, competency questions that exercise inference rather than
lookup, negative controls, and both gates green.
