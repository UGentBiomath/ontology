# A substance quantity is a component the compiler can use

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude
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

## Answer

**A substance quantity says two things about itself, and a component is whichever kind of
thing says them.** Both were reachable from what a symbol already says, and neither was
written down.

**The scale.** `wf:concentrationKind` (functional, substance quantity to quantity kind) in
`core/units.ttl`, stated on the seven substances that own their scale. The other three
reach one through `wf:statedOnScaleOf`, so the lookup is `wf:statedOnScaleOf` then
`wf:concentrationKind` for every substance quantity alike — organic COD is read at the COD
concentration kind because it is stated on the COD scale, and nothing about organic COD
has to be restated to say so. **Deriving it from the substance exponents was refused on
measurement**: TSS-qualified kinds with a lone exponent of +1 are four, not one — a
concentration, a mass, a mass rate and a flux density — and organic COD, biodegradable COD
and Kjeldahl nitrogen have none at all, so an exponent rule can neither pick one nor find
one. The house's four components come out at `quantitykind:MassDensity`, the same set
ASM1's COD symbols give, which is what `classify` wanted from a component all along: the
one place a component ever reaches `_kinds` keeps only the ancestors.

**The identity.** `wf:standsForSubstance` (functional, over the union of symbol
declaration and substance quantity), with `wf:quantifiesConservative` as a subproperty —
quantifying is a way of standing for, the same move `wf:aggregatesConservative` already
makes one level down. Every substance quantity states it reflexively. Bending
`wf:quantifiesConservative` to cover both was refused: a substance quantity is not a
magnitude of itself, and the definition would have had to stop being true to say so.

Two node shapes rather than two arms of one, on `support/negatives.py`'s pairing rule —
`wf:SubstanceConcentrationKindShape` and `wf:SubstanceIdentityShape`, each with a fixture
that fires. Three CQs (`cq340`-`cq342`), each mutation-verified against a mutation that
fells only it; 342 CQs, both gates green.

**The compiler.** `_read_substances` in `extract.py` mirrors the ten; `_component_kinds`
and `_stands_for` in `build.py` are the two lookups, dispatching on whether the component
is a symbol. `tests/test_components.py`, nine tests, both halves mutation-verified — the
kind half fells three tests with a `KeyError`, the identity half two, and under it four
`wf:SRC_C_out` values still resolve because `wf:hh_tanker_model` keys its number on the
slot rather than on the substance.

**Demonstrated on the house.** Before: `KeyError: 'wf:OrganicCOD'` inside `check`, before a
build was attempted. After: `wf:hh_config` extracts, checks with no blocking finding and
builds. Thirty-five `wf:SRC_C_out` values and the bioreactor's four effluent caps resolve,
where none did before, and `check` reports one substance left untouched rather than every
fixture and the bioreactor. 105 pipeline tests green with `WATERFRAME_ONTOLOGY` set.

**One thing the house now says out loud.** Roughly thirty join models report no total for
any of the ten substance quantities, because nothing the house binds carries a composition
coefficient — correct, since the house resolves nothing finely enough to total, and
`_instantiate_one` leaves the slot out rather than emitting an empty sum. Warnings, not
blocking; visible for the first time only because the build gets that far. Nothing about
them stops a run.
