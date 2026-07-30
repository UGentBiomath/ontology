# PRD: Simulation Layer Foundation (Prototype Milestone)

> **Status:** Draft — ready for implementation  
> **Milestone:** Proof-of-Concept Prototype  
> **Depends on:** WaterFRAME core layer (CQ-001–CQ-012, all passing)

---

## Problem Statement

WaterFRAME's core layer can describe *that* a system exists, what components it has, and
what processes it enacts — but it cannot yet describe *how* those components are modelled,
what water quality variables flow between them, or how components are connected. Without
this layer, the simulation pipeline has no machine-readable contract to build against, and
domain experts have no shared vocabulary for specifying model configurations.

A water systems engineer who wants to encode a conventional activated sludge plant today
can express its topology but cannot express: which mathematical model represents the
aerobic reactor; what variables (X_BH, S_O, S_NO …) flow through which streams; that the
ASM1-to-Takacs interface requires TSS aggregation; or what kinetic parameters are assigned
to the model instance.

---

## Solution

Implement the WaterFRAME simulation layer foundation in three coordinated deliverables:

1. **Water Quality Component Taxonomy** — a multi-faceted classification of ASM1 and
   Takacs water quality constituents as named individuals typed along orthogonal axes
   (physical state, COD constituency, nitrogen speciation, organism type, activity state).

2. **Simulation Submodule Set** — four new TTL files under `ontology/submodules/simulation/`
   that together define: model variable types, port types (ASM1Port, TakacsPort), model
   blocks (ASM1ReactorModel, TakacsModel), named stream connections, semantic aggregation
   converters, and the backend binding registry.

3. **Reference ABox** — a concrete RDF encoding of a CAS system (ASM1 reactor + Takacs
   clarifier + RAS recycle + WAS stream) validated by SPARQL competency questions
   CQ-013 through CQ-018.

---

## User Stories

1. As a domain modeller, I want to classify water quality constituents by physical state (Particulate, Dissolved, Colloidal), so that the assembler can automatically derive TSS aggregations.
2. As a domain modeller, I want to classify constituents by COD constituency, so that the assembler can compute total COD from component concentrations.
3. As a domain modeller, I want to classify constituents by nitrogen speciation (Ammonium, Organic, Nitrate, Nitrite), so that the assembler can sum TN sub-fractions.
4. As a domain modeller, I want to classify constituents by organism type (Heterotroph, Autotroph, PAO) and activity state (Active, Inactive), so that the assembler can group biomass fractions for sludge production calculations.
5. As a domain modeller, I want each ASM1 constituent (X_BH, X_BA, X_P, X_S, X_I, S_S, S_I, S_O, S_NO, S_NH, S_ND, X_ND, S_ALK) declared as a named individual in the ontology, so that models reference a canonical shared vocabulary rather than bare strings.
6. As a domain modeller, I want a TypedPort class that declares which water quality constituents it carries, so that the assembler knows the interface contract without inspecting model internals.
7. As a domain modeller, I want an ASM1Port class that carries all 13 ASM1 state variables, so that any ASM1 model block can declare conformance by associating its ports with this type.
8. As a domain modeller, I want a TakacsPort class that carries the Takacs clarifier variables (Q, X_TSS and dissolved components), so that the Takacs model block has a declared interface.
9. As a domain modeller, I want InletPort and OutletPort subclasses of MaterialPort, so that the assembler can tell flow direction from port type alone.
10. As a domain modeller, I want SignalPort, MeasurementPort, and ActuationPort classes, so that control signal connections can be typed separately from mass-flow connections.
11. As a domain modeller, I want to link a Component to its mathematical model via `wf:isModeledBy`, so that the assembler can look up the model block for any component in the system.
12. As a domain modeller, I want model block classes (ASM1ReactorModel, TakacsModel) with declared inlet/outlet port type associations, so that port compatibility can be checked at the class level before any instance is asserted.
13. As a domain modeller, I want model variables typed as StateVariable, InputVariable, Parameter, Constant, or PassThroughVariable, so that the assembler knows which variables belong in the ODE state vector vs. the parameter dict.
14. As a domain modeller, I want a PassThroughVariable subclass of InputVariable, so that constituents present in the inlet stream but carrying no governing equation in the current model can propagate to outlet ports and participate in aggregations.
15. As a simulation pipeline engineer, I want `wf:targetBackend` and `wf:blockIdentifier` asserted on model block *instances*, so that the assembler can route each block to the correct solver backend without hardcoded mappings.
16. As a domain modeller, I want named stream individuals (`wf:MaterialStream`) with `wf:fromPort` and `wf:toPort` links to specific port instances, so that multi-inlet and multi-outlet components (e.g. a reactor with inlet + RAS recycle in, or a clarifier with effluent + sludge out) can be fully described.
17. As a simulation pipeline engineer, I want to SPARQL-query all streams entering and leaving a component, so that the assembler can automatically build the mass balance connections.
18. As a domain modeller, I want a SemanticAggregationConverter class that expresses TSS as the sum of all Particulate constituents carried by an upstream ASM1Port, so that the converter logic is derived from the physical taxonomy at assembly time — not hardcoded.
19. As a simulation pipeline engineer, I want to detect converter-required couplings by querying port-type mismatches, so that the assembler knows exactly which stream transitions need a conversion block inserted.
20. As a domain modeller, I want to assert Parameter individuals with literal values on a model block instance (e.g. μ_max = 6.0 d⁻¹ on a specific ASM1ReactorModel instance), so that instance-level calibration is represented in the KG.
21. As a simulation pipeline engineer, I want to retrieve all parameters for a given model block instance by SPARQL, so that the assembler can populate the solver's parameter dictionary without any code-side configuration.
22. As a domain modeller, I want to encode a complete CAS system (ASM1 aerobic reactor, Takacs clarifier, RAS recycle, WAS stream) as RDF in a reference ABox, so that the design can be reviewed, queried, and used as a validation fixture.
23. As a domain modeller, I want CQ tests (SPARQL + owlready2) for each new CQ, so that every new ontology change is regression-tested.
24. As a domain modeller, I want the `wf:isModeledBy` property range aligned to the OntoCAPE MathematicalModel class (via selective import of `ontocape/model/mathematical_model.owl`), so that WaterFRAME is compatible with the OntoCAPE modelling upper layer without importing the full OntoCAPE stack.
25. As a domain modeller, I want disjointness axioms between sibling facet classes (e.g. Particulate ⊓ Dissolved = ⊥), so that a reasoner can detect mis-classified constituents.
26. As a domain modeller, I want the wf: namespace and module structure to follow the existing import-direction rule (core ← submodules ← simulation), so that no circular imports are introduced.
27. As a simulation pipeline engineer, I want the SPARQL queries for flow-path tracing, converter detection, and parameter retrieval published as reference queries in `tests/cqs/`, so that the pipeline can reuse or extend them.

---

## Implementation Decisions

### Module Structure

```
ontology/submodules/
├── water_quality_components.ttl   ← NEW: WQC taxonomy + ASM1+Takacs individuals
└── simulation/                    ← NEW subtree
    ├── model_variables.ttl        ← ModelVariable, StateVariable, InputVariable,
    │                                 Parameter, Constant, PassThroughVariable
    ├── ports.ttl                  ← TypedPort, MaterialPort, SignalPort,
    │                                 InletPort, OutletPort, MeasurementPort,
    │                                 ActuationPort, ASM1Port, TakacsPort;
    │                                 wf:MaterialStream, wf:fromPort, wf:toPort
    ├── model_blocks.ttl           ← wf:isModeledBy; MathematicalModel bridge;
    │                                 ASM1ReactorModel, TakacsModel with port
    │                                 type declarations
    └── binding_registry.ttl       ← wf:targetBackend, wf:blockIdentifier
                                      (property definitions only, no A-Box)
```

`ontology/submodules/model.ttl` is currently a stub; it will be superseded by
`simulation/model_blocks.ttl`. The stub can be left as an import redirect or removed.

### Water Quality Components — Multi-type Design (Option A)

Each WQC individual is asserted as an instance of `wf:WaterQualityComponent` **and**
simultaneously typed with one class per applicable facet axis:

```turtle
:X_BH  a wf:WaterQualityComponent, wf:Particulate, wf:HeterotrophicOrganism,
          wf:Active, wf:CODConstituent .
```

Sibling facet classes within the same axis are declared `owl:disjointWith`. This
allows `?c a wf:Particulate` to enumerate all TSS contributors without hardcoding names.

### TypedPort Declaration

A TypedPort class declares its carried constituents via `wf:declaresComponent`
(ObjectProperty, domain: TypedPort, range: WaterQualityComponent). Declaration is at
the **class** level. Port instances inherit the declaration.

### Named Stream Scheme

```turtle
:stream_aeration_settler  a wf:MaterialStream ;
    wf:fromPort   :aeration_outlet ;
    wf:toPort     :settler_primary_inlet ;
    wf:streamType wf:ASM1Port .     # optional — inferable from source port type
```

A converter is required when the `fromPort`'s declared port class ≠ the `toPort`'s
declared port class.

### Semantic Aggregation Converter

`wf:SemanticAggregationConverter` is a model block class (subclass of
`wf:InterfaceConverter`). Its aggregation rule is derived at SPARQL query time:
sum all `wf:Particulate` WQC constituents carried by the upstream TypedPort into the
target's X_TSS variable. Adding a new particulate WQC automatically includes it.

### OntoCAPE Integration (Selective)

Import only `ontocape/model/mathematical_model.owl` from the local
`ontology/ontocape/` copy. Assert `wf:isModeledBy rdfs:subPropertyOf
ontocape_system:isModeledBy` once in `simulation/model_blocks.ttl`.
Do **not** import the full OntoCAPE stack.

### Model Variable Layer

Variable types defined as OWL classes in `simulation/model_variables.ttl`.
Parameter individuals carry `wf:value` (xsd:decimal). StateVariable individuals carry
`wf:initialCondition` (xsd:decimal). Both linked to a model block instance via
`wf:hasVariable`.

### Reference ABox Configuration

`tests/data/cas_asm1_takacs.ttl` encodes:
- `wf:System :cas_plant` with four `wf:Component` parts
- `:aeration_reactor` — `wf:isModeledBy` an ASM1ReactorModel instance
- `:takacs_clarifier` — `wf:isModeledBy` a TakacsModel instance
- `:ras_recycle` — MaterialStream from clarifier underflow → reactor inlet
- `:was_stream` — MaterialStream from clarifier underflow → system boundary
- Port instances on each model block instance
- Full ASM1 parameter set (μ_max, K_S, Y_H, b_H, k_d, …)

---

## Testing Decisions

**What makes a good test:** Assert observable SPARQL query results over a known ABox,
not OWL axiom internals. Each CQ is a SELECT or ASK query returning expected bindings.
Pellet inference (via owlready2) required for disjointness/subclass-dependent CQs.

**New CQs:**

| ID | Name | Reasoner? | Focus |
|----|------|-----------|-------|
| CQ-013 | List ASM1 particulate components | Yes | `?c a wf:Particulate` |
| CQ-014 | TSS contributors for a TakacsPort | Yes | Particulate ∩ ASM1Port.declaresComponent |
| CQ-015 | Component–model-block mapping | No | `wf:isModeledBy` traversal |
| CQ-016 | Flow path from reactor outlet to plant outlet | No | MaterialStream chaining |
| CQ-017 | Converter-required stream couplings | No | fromPort class ≠ toPort class |
| CQ-018 | Parameters of a given model block instance | No | `wf:hasVariable` + `wf:value` |

**Prior art:** `tests/conftest.py` `load_ontology()` / `with_reasoner()` pattern and
existing CQs in `tests/cqs/` serve as templates.

---

## Out of Scope

- Discrete controller vocabulary (wf:DiscreteController, guards, transitions) — next PRD
- Observation/SOSA integration (observation.ttl expansion, wf:Sensor) — next PRD
- Forecast vocabulary (wf:Forecast, wf:ForecastingModel) — later milestone
- Simulation result/study classes (wf:SimulationResult, wf:SimulationRun) — simulation pipeline PRD
- Empirical fractionation converters (wf:LinearCombinationEquation) — next PRD
- Non-linear equation support (OntoCAPE expression tree) — later milestone
- Full OntoCAPE import — out of scope for this project
- ASM2d / ASM3 component definitions — after ASM1 prototype is validated
- Unit-of-measure (QUDT) integration on individual values — deferred (see NOTES)

---

## Further Notes

- `scripts/generate_coverage_report.py` hard-codes paths to files that don't exist
  (`dependent_continuants.ttl`, `independent_continuants.ttl`, etc.) and will crash.
  Update paths to match the actual module structure as part of this work.
- `material_phase.ttl` contains an incomplete `wf:AllComponentsOfComplexSystem` class.
  Investigate overlap with WaterQualityComponent; remove or complete it.
- The `wf:streamType` property on MaterialStream may be redundant if port instances are
  typed directly (the port instance is already a member of the ASM1Port class). Resolve
  during implementation and document the decision in CONTEXT.md.
- Import direction rule: `water_quality_components.ttl` must be imported **by**
  `simulation/ports.ttl`, not the reverse. Verify no circular imports are introduced.

---

## Verification

End-to-end: load `waterframe.ttl` (updated to import new simulation submodules) +
`tests/data/cas_asm1_takacs.ttl` into owlready2, run all CQs (CQ-001 through
CQ-018) — all must pass. Run `scripts/generate_coverage_report.py` without errors.
