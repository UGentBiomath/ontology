# Anchor the modelling vocabulary and land the model canon

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** [[w2-bsm1-reference-corpus]]
- **map:** [[map]]

## Question

`wf:ASM1Model`, `wf:CSTRModel`, `wf:PlugFlowModel`, `wf:TwoFilmTransferModel` and
`wf:TakacsSettlingModel` all carry `wf:provisional true`. They were sketched from OntoCAPE's
`process_unit_model` branch and have never been checked against the IWA Scientific and
Technical Report or the BSM references. BSM1 cannot be reproduced from sketches.

Before any of that can be settled, the vocabulary the module *speaks* has to be anchored in
the modelling literature rather than in OntoCAPE's chemical-engineering framing. Three sources
carry it: Henze et al. (2008) Ch. 14 for the model-kind taxonomy and the composition levels,
Gujer Ch. 12 for parameter/state/residual/sensitivity/identifiability, Spriet & Vansteenkiste
(1982) for Frame / Structure / Parameters and for the system-as-interface.

The domain to design, whole:

- **What a model family is.** ASM1 is a published, versioned, citable thing with a fixed
  state vector, a fixed process list and a default parameter set at a stated temperature. Is
  that a class, an individual, or both under punning? A specific tank's model is an instance
  *of* ASM1 with its own volume and parameters — what relates the two?
- **Provenance of a family.** ASM1 has an author, a year, a report, a correction history.
  `bridges/provenance.ttl` and the PROV-O extract exist. Does a family carry its citation the
  way `wf:SecondaryTreatmentStage` carries its `dc:source` ELI URI?
- **Default parameter sets.** ASM1 at 15 °C and at 20 °C are two published sets for one
  family. Where do they hang, and how does a tank's model override one?
- **Discretization as identity.** `wf:TakacsSettlingModel` is `wf:DiscretizedModel` and the
  layer count is called its defining configuration. Is a 10-layer Takács a different model
  from a 40-layer one, or the same model differently configured? `wf:ModelCell` and
  `wf:cellCount` already exist and take a position — confirm or change it.
- **Which families BSM1 actually needs**, and clear `wf:provisional` only on those. The rest
  stay provisional or are deleted; a sketch that nothing exercises is not carried forward.

Landing this domain means updating `core/model.ttl` against authoritative sources, competency
questions, negative controls, both gates green.

## Resolution

The vocabulary is anchored in `docs/design notes/modelling-vocabulary-anchor.md` — three
sources, what each supplies, and what is deliberately left on the table. The canon landed in
`ontology/core/model.ttl` with its test ABox and eleven competency questions; both gates are
green (86 CQs, SHACL conforms, HermiT consistent).

**A model family is an individual.** `wf:ASM1`, `wf:CSTR`, `wf:TwoFilmTransfer`,
`wf:Takacs1991` — four, one per aspect BSM1 needs. `wf:PlugFlowModel` is deleted; BSM1 has no
plug-flow unit. The four *aspect* classes stay classes, keep their defined-class axioms, lose
`wf:provisional` and gain a `dc:source` citing Henze p. 373. `wf:provisional` itself is
deleted, having no users left. A model reaches its family by `wf:conformsTo`.

**The family declares the symbol; the per-unit variable points at it** through
`wf:declaredAs`. Unit and composition sit on the declaration, once, so five reactors running
one model cannot disagree about what S_S is. Rejected: per-unit-only (composition drifts per
tank) and per-family-only (kills `wf:portVariable` / `wf:mapsFrom` / `wf:mapsTo`, i.e. cq27,
cq29, cq37).

**State versus parameter is a kind, not a role.** `wf:StateSymbol` and `wf:ParameterSymbol`
are disjoint, and `wf:StateModelVariable` / `wf:ModelParameter` are now *defined* over them —
class names survive, no type is asserted per tank, no existing CQ breaks (cq87, cq88). Gujer's
role argument is real but lands in calibration, which the map rules out of scope; it was
checked against the hardest BSM1 case, where `KLa_5` and `Q_int` change between loops but stay
*supplied* in both, so nothing forces a re-typing. `wf:ModelConstant` is deleted — nothing in
BSM1 earns it.

**Parameter values sit in three tiers** — `wf:FamilyDefaultSet`, `wf:InstanceParameterSet`,
`wf:RunParameterSet` — mirroring `data/bsm1/parameters.json` exactly. Precedence is
run > instance > family, resolved in code (cq85, cq86). No shape restricts what a run may
override; one shape requires a family default set to target a family rather than a model.
Grouping run sets into a run is w7's.

**Composition levels are defined classes.** `wf:UnitModel ≡ Model ⊓ ∃modelOf.ProcessUnit`,
`wf:PlantModel ≡ Model ⊓ ∃hasSubmodel.UnitModel` — derived from the flowsheet, nothing
asserted (cq83). No `wf:PlantWideModel`: BSM1 has one plant.

**`wf:hasSubmodel` split in two.** It was doing concretisation and facet decomposition at
once. `wf:hasSubmodel` keeps the flowsheet edge; the new `wf:hasAspectModel` takes the
within-unit facets. The two are siblings under BFO parthood, not nested. Demonstrated by
mutation: with the split intact, adding `wf:tank1_asm1 wf:modelOf wf:tank1` leaves cq84 false;
fold `wf:hasAspectModel` back under `wf:hasSubmodel` and the same triple turns cq84 true — a
unit model classified as a plant model, which moves the pipeline's entry point down a level
without anyone editing a pipeline.

**The settler declares its layer count; it does not materialize layers.** `wf:ModelCell`,
`wf:hasModelCell`, `wf:cellIndex`, `wf:nextCell` and `wf:DiscretizedModel` are deleted;
`wf:cellCount` is the whole of discretization in the graph. Nothing in the destination needs a
layer to be a node: ports are on the model, results are external files by URI, the feed layer
is an integer. The settler's soluble transport needs no fifth family — it is `wf:CSTR` with a
cell count carried as the settler's hydraulic aspect, which is why `settler.layer_count` and
`settler.soluble_layers` are two independent numbers in the corpus and two independent counts
in the graph (cq24). BSM1's five reactors are *not* cells: each has its own volume and kLa, so
each is a unit model.

CQs: cq24 rewritten (counts, not cells); cq25 and cq26 retired with their subject; cq21,
cq27, cq40 and cq42 re-pathed one hop through `wf:declaredAs` or `wf:hasAspectModel`; cq82–cq88
new — family round trip, plant model derived, unit-model-is-not-a-plant-model, run override,
family fallback, type read off the symbol, and no variable both state and parameter.

One boundary worth flagging: the `wf:cellCount ≥ 2` shape rules out the reference
implementation's one-layer and zero-layer soluble variants (`MODELTYPE 1`, `MODELTYPE 2`).
Neither is on the reproduction path; if one is ever needed, that shape is what changes.
