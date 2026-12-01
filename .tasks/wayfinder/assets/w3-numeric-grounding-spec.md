# w3 — numeric grounding: implementation spec

Design settled in the w3 grilling session. This file is the contract; implement it, do not
redesign it. Where the spec is silent, the smallest change that satisfies both gates wins.

Ticket: `.tasks/wayfinder/w3-numeric-grounding-domain.md`. Map: `.tasks/wayfinder/map.md`.

## The ten decisions

1. **One value node class.** `qudt:QuantityValue` stays the single home for a number. No
   competing bare-decimal pattern survives.
2. **A value node names its subject** through one functional is-about property, `wf:valueOf`,
   whose range is the union of `wf:MeasurableQuantity` and `wf:SymbolDeclaration`. Existing
   `wf:forSymbol` becomes a subproperty of it. `qudt:quantityValue` becomes its inverse.
3. **World-side and model-side numbers are never the same assertion.** Both sides carry their
   own value. Nothing forces them equal — an optimization run moves a model's `V` on purpose,
   and a pre-construction design has no tank to bear a volume at all.
4. **The correspondence between them is `wf:representsQuantity`** — the widened rename of
   `wf:representsStateVariable`. Required on state model variables (unchanged), *optional* on
   model parameters. The optionality is load-bearing: it is what makes a model with no
   physical counterpart legal.
5. **The graph states a discretization's shape, never its contents.** Cell count and cell
   ordering, no per-cell value nodes, no ordered collections of values. Cell individuals are
   permitted but must never be load-bearing.
6. **Cell ordering is a closed roster of named individuals**, each of which states where
   counting starts.
7. **Ratio quantities get substance-qualified units and minted quantity kinds.** Every number
   in the ontology reaches its meaning the same way. `unit:UNITLESS` is retired.
8. **Kind identity is checked wherever dimension is null.** Without this, decision 7 is
   decoration.
9. **A value node is individuated by subject and occasion.** Local when supplied to an
   occasion, shared when it *is* the fact.
10. **An initial condition is a defined class**, not new machinery.

## File-by-file

### `ontology/core/units.ttl`

**Ratio units and kinds.** Derive the exact set from the 24 composition coefficients in
`.tasks/wayfinder/assets/w1-bsm1-plant.ttl` — read them, list the distinct
(numerator substance, denominator basis) pairs, and mint one unit and one quantity kind per
pair. Expect roughly seven or eight: COD per g COD, N per g COD, TSS per g COD, N per g N,
charge per mol, and whatever else the file actually contains. Do not mint pairs nothing uses.

Each unit obeys the three-assertion rule already stated at the head of the file:
`qudt:conversionMultiplier` (1 for a g/g ratio), `qudt:hasDimensionVector` (the dimensionless
vector — state it honestly), `qudt:hasQuantityKind` (the minted kind).

Each minted kind reaches QUDT through the existing `wf:broaderKind` — this property was added
for exactly this case, so use it rather than inventing a second hierarchy.

**Naming convention.** QUDT's unit-naming grammar has no slot for substance qualification, so
these are native units and need a convention stated once in the file's header rules, then
followed. Pick one that reads unambiguously and put it beside the existing numbered rules.

**Retire `unit:UNITLESS`.** Every dimensionless quantity in scope has a substance basis, so
replace all its uses. Verify no legitimate user remains before removing the declaration; if one
does, report it rather than forcing it.

### `ontology/core/units.ttl` shapes → `ontology/shapes/units-shapes.ttl`

**Null-dimension kind-identity shape.** Wherever two quantity values are compared and their
shared dimension vector is the dimensionless one, require their *narrowest declared* quantity
kinds to be identical.

Critical, and the easiest thing to get wrong: **the check must not traverse `wf:broaderKind`
upward.** That property is transitive, so a check written as "both kinds reach
`quantitykind:MassFraction`" is satisfied by `g N/g COD` and `g P/g COD` alike, which is the
exact confusion the shape exists to catch. Compare the asserted kind, not an ancestor.

**Symbol/value unit agreement.** `wf:hasUnit` sits on both a `wf:SymbolDeclaration` and on the
value nodes supplying it, and nothing currently checks that they agree. Add a shape requiring a
value node's unit to share its subject symbol's narrowest quantity kind.

### `ontology/core/model.ttl`

**`wf:valueOf`** — new. `owl:ObjectProperty`, `owl:FunctionalProperty`,
`rdfs:subPropertyOf obo:IAO_0000136` (is about), domain `qudt:QuantityValue`, range the union
of `wf:MeasurableQuantity` and `wf:SymbolDeclaration`. This must live here, not in
`units.ttl`: `units.ttl` sits below this module in the import order and cannot mention
`wf:SymbolDeclaration`. Do not stub a native term downward to work around that.

**`wf:forSymbol`** — add `rdfs:subPropertyOf wf:valueOf`. Keep it functional, keep its narrower
range.

**`qudt:quantityValue`** — add `owl:inverseOf wf:valueOf`. Note the consequence and keep it:
because `wf:valueOf` is functional, `qudt:quantityValue` becomes inverse-functional, so one
value node belongs to one quality. That agrees with decision 9 and must not be worked around.
`ontology/shapes/compliance-shapes.ttl` reads `qudt:quantityValue` and must keep working
untouched — verify it does.

**`wf:representsStateVariable` → `wf:representsQuantity`.** Rename throughout the repo. The
`owl:someValuesFrom` restriction keeping it required on `wf:StateModelVariable` stays exactly
as it is; nothing new requires it on `wf:ModelParameter`. Known call sites: `core/model.ttl`,
`shapes/model-shapes.ttl` (`wf:VariableMappingKindShape` traverses it), a comment in
`bridges/observation.ttl`, `tests/instances_model.ttl`, and the CQ set. Grep for the old name
and confirm zero remain.

**Cell ordering.** A functional object property on `wf:MathematicalModel` pointing at a new
class whose individuals are the roster. Two individuals cover BSM1 — depth downward and along
flow. Each individual's definition states **where ordinal 1 is**; that is the whole point of
the roster, so a definition that only names a direction is incomplete.

Do **not** mint a property for a cell's ordinal position (the settler's feed layer). Nothing in
scope uses it yet; w12 mints what it needs, and the ordering roster is what will make it
interpretable.

**`wf:CompositionCoefficient` becomes a value node.** Make it `rdfs:subClassOf
qudt:QuantityValue`, so it carries `wf:numericValue` and `wf:hasUnit` (a ratio unit) natively.
Delete `wf:coefficientValue` and its `owl:cardinality 1` restriction, replacing both with the
inherited pattern. `wf:forConservative` continues to state the numerator's substance;
`wf:hasCompositionCoefficient` from the symbol states the denominator's basis. No widening of
`wf:valueOf`'s range is needed or wanted.

`ontology/tests/cq27_interface_continuity.rq` reads `wf:coefficientValue` directly and needs the
extra hop. Update it; do not weaken what it asserts.

**`wf:mappingCoefficient` — do this last, and it is deferrable.** Convert it to the same value
node pattern, so a mapping's coefficient carries a stated ratio unit. This is a real gain: the
unit is *derivable* from the source and target symbols' declared units, so a stated unit that
contradicts the derivable one is a detectable error. But it touches cq27 and cq29 and it is the
one item here that could balloon. If it does, leave `wf:mappingCoefficient` unchanged, say so
plainly in your report, and land everything else.

### `ontology/shapes/model-shapes.ttl`

**Value locality shape.** No value node may be reached by `wf:hasParameterValue` from more than
one `wf:ParameterSet`. This is what would otherwise make the run > instance > family
precedence arithmetic ambiguous, since the tier lives on the set and not on the value.

Physical constants and published regulatory limits are deliberately *not* covered by this —
they have a subject and no occasion, so they are shared named nodes. `wf:WaterDensity_20C` and
`wf:DWD_MercuryLimitValue` must keep validating.

**`i_XB` double-home consistency shape.** A symbol may legitimately appear both as a parameter
with a supplied value and as a composition entry on another symbol — ASM1's `i_XB` is 0.08 as a
rate-expression parameter and 0.08 as X_BH's nitrogen composition. Where both exist they must
agree numerically, or a CBIM continuity check runs on stale composition. Flag disagreement.

**`wf:InitialCondition`** — a defined class: a value node whose `wf:forSymbol` reaches a
`wf:StateSymbol` and which is carried by a `wf:RunParameterSet`. Derived, never asserted; it
works only because `wf:StateSymbol` and `wf:ParameterSymbol` are already `owl:disjointWith`.
Put the class in `core/model.ttl` beside the symbol classes.

**Assert nothing temporal.** "The start of an interval" needs vocabulary WaterFRAME does not
have — no module contains a single triple mentioning time. w4 owns that. If a definition here
seems to need a time, write it without one or stop and report.

## Competency questions

New `.rq` files in `ontology/tests/`, named `cqNN_slug.rq`, continuing the existing numbering.
First two lines are the contract: `# cq:` and `# expect:`. Instances go in
`ontology/tests/instances_model.ttl` or a sibling `.ttl` the runner merges.

Prefer inference over lookup, and include the negative controls — several of these decisions
are only real if the negative case fails:

- A value reaches its subject through `wf:valueOf` when only `wf:forSymbol` was asserted
  (subproperty entailment).
- A world-side value reaches its quality through the `qudt:quantityValue` inverse (inverse
  entailment).
- A run-supplied value for a state symbol classifies as `wf:InitialCondition` without being
  typed (defined-class entailment).
- **Negative:** a value for a *parameter* symbol does not classify as an initial condition.
- **Negative:** a model carrying a cell count and no cell individuals validates and answers
  every CQ — this is decision 5's invariant, and it is the one that protects executability.
- **Negative:** two ratio quantities of equal dimension and different substance basis are not
  interchangeable — the null-dimension kind check fires.
- **Negative:** a `wf:ModelParameter` with no `wf:representsQuantity` is legal, so the
  pre-construction case validates.
- A value node reachable from two parameter sets is rejected.

## Gates

`./validate.sh` and `./test-cqs.sh` both green. Report the CQ count, the SHACL result, and the
HermiT verdict. A change is not done until both pass — do not report success on a partial run.

## Comment hygiene — read `CLAUDE.md` first

Non-negotiable, and this repo has had two cleanup passes strip narration back out.

- Every class, property and individual carries an `obo:IAO_0000115` definition in genus–
  differentia form: "An X is a Y that Zs". If you cannot name the genus, the term is not
  designed — stop and report rather than shipping a gloss.
- No development-history narration, no "used to be", no reference to this spec, this ticket,
  the grilling session, w1, or any decision number in this file. Shipped comments say what a
  term **is**, for a reader who was never in the room.
- No rhetorical flourish defending a decision. One crisp non-obvious reason is the ceiling;
  most terms need none.
- Preserve every `# NOTE (JD):` marker verbatim — `core/units.ttl` has two. Never remove,
  reword, or relocate one.

## Out of bounds

- `drafts/` and `docs/legacy_simulator_strategy.md/` are history. Do not read them for
  solutions and do not port anything from them.
- Do not design the flowsheet joins (w12), time and dynamics (w4), or the concretisation rule
  (w11). If a change here seems to need one of those, stop and report it.
- Do not commit. Leave the tree dirty and report what changed.
