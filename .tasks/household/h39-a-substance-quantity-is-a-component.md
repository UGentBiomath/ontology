# A substance quantity is a component the compiler can use

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **map:** [[map]]

## Question

[[h32-what-a-plant-tracks-when-nothing-reacts]] widened `wf:tracksComponent` to take a
`wf:SubstanceQuantity` as well as a `wf:SymbolDeclaration`, so
`ontology/examples/household.ttl` tracks organic COD, total nitrogen, total phosphorus and
TSS by name. The compiler does not follow: it reads every component out of `e.symbols`, and
a substance quantity is never in it.

Two places break, and they break for the same reason.

- `_kinds` is `self.e.symbols[symbol]["unit"]`, so a substance quantity raises `KeyError`
  before a house can compile at all. A substance quantity has no unit — it *is* the
  substance — so the question is which quantity kinds it stands under. `core/units.ttl`
  names them by `wf:qualifiedBySubstance`, but for TSS alone that reaches
  `wf:TSSConcentration`, `wf:TSSFluxDensity` and `wf:TSSPerCODRatio`, and only the first
  belongs. What distinguishes them has to be said before the lookup can be written.
- `_addresses` matches a published number's `wf:forConservative` against the component's
  `quantifiesConservative`, which a substance quantity does not have — so the greywater
  compositions in `models/fixture-defaults.ttl` and the effluent caps in
  `models/removal-defaults.ttl` reach no slot in the house, and `check` reports every
  fixture and the bioreactor as leaving what arrives untouched. The docstring's own
  distinction — a number is about a substance, not about the scale it is read against — is
  the answer where the component *is* that substance, but the identity is not written down.

The second is what closes the house's one remaining algebraic loop: a fixture's drain
composition is a published constant, so `SRC_C_out` falls back to `SRC_C_in` only while the
number cannot reach it, and the reuse loop stays a cycle in the symbol graph.

Both are in the sibling `WaterFRAME` repository, not in `ontology/`.
