# The modelling vocabulary, and where it comes from

**Decided 2026-08-04.** Applies to `ontology/core/model.ttl`.

`core/model.ttl`'s first draft was sketched from OntoCAPE's `process_unit_model`
branch and from common practice. Five classes carried `wf:provisional true` to say
so. This note records the literature the vocabulary now rests on, term by term,
and — just as important — what those sources offer that WaterFRAME deliberately
does not take.

## The three sources

### Henze, van Loosdrecht, Ekama & Brdjanovic (2008), *Biological Wastewater Treatment*, Ch. 14

Supplies **the model-kind taxonomy** and **the composition levels**.

The load-bearing passage is on p. 373:

> there is an essential difference between an activated sludge model and a
> wastewater treatment (plant) model. The latter … is the ensemble of activated
> sludge model, hydraulic model, oxygen transfer model and sedimentation tank
> model … [distinguished] from a plant wide model.

Four aspect classes come from that sentence term for term:
`wf:BiokineticModel`, `wf:HydraulicModel`, `wf:MassTransferModel`,
`wf:SettlingModel`. Each now carries a `dc:source` citing the page, and none
carries `wf:provisional` — the annotation property is gone, having no users left.

The same passage gives the composition levels. `wf:UnitModel` and `wf:PlantModel`
are defined classes derived from the flowsheet: a model about a process unit is a
unit model, and a model with a unit model beneath it is a plant model. Nothing is
asserted at either level.

There is no `wf:PlantWideModel`. Henze's third level is real, but BSM1 has one
plant, and a level nothing in the destination exercises is a sketch.

### Gujer (2008), *Systems Analysis for Water Technology*, Ch. 12

Supplies the vocabulary around **parameter, state, residual, sensitivity and
identifiability**.

Two of those five land here. `wf:StateSymbol` and `wf:ParameterSymbol` are the
state/parameter distinction, placed on the family's symbol rather than on a
particular tank's variable. The other three — residual, sensitivity,
identifiability — belong to calibration, which the map rules out of scope.

Gujer's sharper claim is that being a parameter is a **role**, not a kind: the
same quantity is estimated in one exercise and supplied in the next. That claim is
correct and is not implemented, because within the BSM1 protocol nothing forces a
re-typing. The hardest case is the closed loop, where `KLa_5` and `Q_int` become
controller outputs: both change value between loops and both stay *supplied* in
both, so both stay parameters.

**If calibration ever comes into scope, the axiom that has to give is
`wf:StateSymbol owl:disjointWith wf:ParameterSymbol`.** Nothing else in the module
depends on the two being exclusive; `wf:StateModelVariable` and
`wf:ModelParameter` are defined over the symbol and would follow whatever replaced
it.

`wf:ModelConstant` is deleted. Gujer's constants are the physical ones nobody
calibrates; nothing in BSM1's parameter file is one, and a third class dividing
what BSM1 supplies would have zero instances.

### Spriet & Vansteenkiste (1982), *Computer-aided Modelling and Simulation*

Supplies **Frame / Structure / Parameters**, **the system as an interface**, and
**facets versus concretisation**.

*Structure* and *Parameters* are here: the family fixes the structure, the three
parameter tiers supply the numbers. *Frame* — the experimental frame a model is
valid within: inputs, the observation window, the objective — is anchored to this
module by name only. It is designed in
[w7 simulation-as-activity](../../.tasks/wayfinder/w7-simulation-as-activity-domain.md);
`data/bsm1/parameters.json`'s `protocol` block is a Frame, itemised.

*Facets versus concretisation* is why `wf:hasSubmodel` split in two. A plant model
decomposes into unit models — that is concretisation, and it stays
`wf:hasSubmodel`. A unit model decomposes into biokinetic, hydraulic and mass
transfer views of the same tank — those are facets, and they are
`wf:hasAspectModel`. The two are siblings under BFO parthood, deliberately not
nested: fold them back together and a model of one tank's aeration starts counting
as a model of a unit, which moves a pipeline's entry point without anyone editing
a pipeline (`cq84`).

*The system as an interface* — a model is faithful only where the interfaces it
exposes match those of what it stands in for — is a constraint on ports and on the
flowsheet that connects them, not on the model canon. It is enforced where a
flowsheet is turned into equations, not by an axiom or a shape.

The enforcement is the wiring rule. A stream joins an upstream outlet port to a
downstream inlet port, and the two ports' variables are matched by **what each
number is** — its quantity kind and its substance — never by the symbol's name.
A model variable no upstream port supplies is unfed; an unfed variable an
equation reads is an error, and the flowsheet does not build. Replace a unit's
model with one that reads something the plant does not supply, or one that stops
supplying something downstream reads, and that error is what reports it.

Matching on the quantity rather than on the name is what lets two families meet
with no conversion between them: ASM1's reactors hand the Takács settler
concentrations of the same components under different symbols. Where two models
do not line up on quantity alone, `wf:ModelInterface` states the conversion
explicitly and `cq27` holds it to a mass balance. BSM1 declares none.

Cell count is outside the interface. A model's control volumes are shape, never
variables, so a ten-layer settler and a lumped one declare the same symbols and
the same ports and differ in one integer — the substitution the rule exists to
police is, in this plant, faithful by construction.

## What a model family is

A published family is an **individual**, not a class: `wf:ASM1`, not
`wf:ASM1Model`. A tank's model does not instantiate ASM1 the way a tank
instantiates `wf:ProcessUnit` — it is *built to* ASM1, which is
`wf:conformsTo`. The family carries an author, a year and a source, as any citable
record does.

The roster is four, one per aspect BSM1 needs: `wf:ASM1`, `wf:CSTR`,
`wf:TwoFilmTransfer`, `wf:Takacs1991`. `wf:PlugFlowModel` is deleted — BSM1 has no
plug-flow unit.

The settler's soluble transport needs no fifth family. It is `wf:CSTR` with a cell
count, carried as the settler's *hydraulic* aspect, which is why
`settler.layer_count` and `settler.soluble_layers` are two independent numbers in
`data/bsm1/parameters.json` and two independent `wf:cellCount` values in the graph.

## Where a symbol's unit and composition live

On the family's symbol declaration, once — not on each tank's variable. ASM1's
S_S is g COD/m³ carrying 1 g COD and 0.086 g N per unit wherever it is evaluated,
and five reactors running one model cannot disagree about it. A per-tank variable
says only which symbol it is an occurrence of (`wf:declaredAs`) and which quantity
of which tank it stands for (`wf:representsStateVariable`).

## The three parameter tiers

`wf:FamilyDefaultSet`, `wf:InstanceParameterSet`, `wf:RunParameterSet`, mirroring
`data/bsm1/parameters.json`: `asm1_kinetic` is a family default,
`plant.volume_reactor_3` is an instance value, `open_loop.KLa_5` is a run value.

Precedence is **run > instance > family**, and it is resolved in code. OWL has no
notion of one assertion beating another, and a shape that forbade the loser would
forbid the override itself. The graph records what each tier offers; the pipeline
picks.

Nothing restricts what a run may override. A run that changes a stoichiometric
coefficient is unusual and legal, and ruling it out would rule out design studies.

Grouping several run sets into *one run* is not here — a run is w7's.

## Cells

The settler declares how many control volumes each of its aspects resolves into;
it does not materialize them. Nothing in the destination refers to a layer:
ports sit on the model, results are external files referenced by URI, and the feed
layer is an integer in the parameter file. `wf:ModelCell`, `wf:hasModelCell`,
`wf:cellIndex`, `wf:nextCell` and `wf:DiscretizedModel` are deleted; `wf:cellCount`
is the whole of discretization in the graph.

BSM1's five reactors are not cells. Each has its own volume and its own kLa, so
each is a unit model in its own right.

A SHACL shape requires a declared `wf:cellCount` to be at least 2: a model resolved
into one control volume is lumped, and says so by carrying no count. This rules out
the reference implementation's `MODELTYPE 1` and `MODELTYPE 2` settler variants,
which mix solubles over one layer or none. Both are alternatives to the default
protocol and neither is on the reproduction path; if one is ever needed, the shape
is what changes.
