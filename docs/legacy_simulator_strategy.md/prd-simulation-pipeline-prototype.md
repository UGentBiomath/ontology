# PRD: Simulation Pipeline Prototype (Milestone 2)

> **Status:** Draft — ready for implementation  
> **Milestone:** Simulation Pipeline Prototype  
> **Depends on:** Simulation Layer Foundation (Milestone 1, 91/91 CQ tests passing)

---

## Problem Statement

WaterFRAME's simulation layer foundation (Milestone 1) provides a machine-readable
contract: system topology, model blocks with typed ports, parameter values, initial
conditions, and stream connections — all expressed as RDF triples and validated by
18 competency questions. But no tool yet _consumes_ that contract and produces a
running simulation.

A simulation engineer who has encoded a conventional activated sludge plant in the
KG today can query its structure but cannot do any of the following without writing
bespoke code: (1) extract the system topology and wire it into a callable ODE; (2)
automatically apply the correct kinetic parameter set from the KG to the right model
block; (3) record simulation outputs as machine-readable, provenance-linked triples
that other tools (dashboards, calibration workflows, the assembler itself for
boundary-condition reuse) can query with the same SPARQL patterns they already use
for empirical observations.

This PRD defines the first executable pipeline: a Python API that takes a KG
describing a fully-specified system and returns an enriched KG containing
`wf:SimulationResult` triples.

---

## Solution

Implement the WaterFRAME simulation pipeline prototype in three coordinated
deliverables:

1. **Ontology extension** — `ontology/submodules/simulation/simulation_results.ttl`
   defines `wf:SimulationRun`, `wf:SimulationResult`, and `wf:SimulationStudy` using
   SOSA/SSN and PROV-O as the semantic substrate. This is built before any pipeline
   code.

2. **Six-stage Python pipeline** under `src/waterFRAME/simulation/` — `GraphParser`,
   `ModelBinder`, `EquationAssembler`, `StructuralAnalyzer` (stubbed), `Solver`, and
   `ResultsWriter` — each independently unit-testable.

3. **Extended reference ABox** — `tests/data/cas_asm1_takacs.ttl` extended with a
   `wf:SimulationRun` individual and a `prov:Bundle` of `sosa:Observation` boundary
   condition nodes, validated by a new integration test that runs the full pipeline
   and asserts the expected `wf:SimulationResult` triples.

---

## User Stories

1. As a simulation engineer, I want to declare a `wf:SimulationRun` individual in my
   ABox before running the pipeline, so that the pipeline executes what I specified
   rather than deciding its own configuration at runtime.
2. As a simulation engineer, I want to set `wf:tStart`, `wf:tEnd`, and `wf:dt` on a
   `wf:SimulationRun` individual, so that the simulation time span and output step
   are part of the KG contract, not hardcoded arguments.
3. As a simulation engineer, I want to link a `wf:SimulationRun` to the `wf:System`
   it simulates via `wf:simulates`, so that the pipeline can discover which component
   sub-graph to assemble.
4. As a simulation engineer, I want to group boundary condition observations in a
   `prov:Bundle` and reference it from the `wf:SimulationRun` via `prov:used`, so
   that multiple runs can share the same input dataset and the dataset's origin is
   traceable.
5. As a simulation engineer, I want to supply influent boundary conditions as
   `sosa:Observation` instances on `wf:Component` or `wf:System` individuals, so
   that the same SOSA query pattern I use for sensor data works for simulation inputs.
6. As a simulation engineer, I want the pipeline to expose a two-phase API — model
   assembly (returns the assembled model + list of required variable IRIs) and
   simulation execution (returns the enriched graph) — so that I can validate the
   assembled model before committing to a full solve.
7. As a simulation engineer, I want `GraphParser` to extract the complete system
   topology, port graph, parameter dict, and initial conditions from the KG via
   SPARQL, so that all KG knowledge is resolved before the assembler starts and no
   live SPARQL queries occur during solve.
8. As a simulation engineer, I want `ModelBinder` to resolve each component's
   `wf:blockIdentifier` to the corresponding Python sympy factory function, so that
   the mapping from KG class to executable code is inspectable and testable in
   isolation.
9. As a simulation engineer, I want `EquationAssembler` to instantiate model blocks,
   connect ports into a flat RHS callable, and manage a state-vector registry that
   maps block-local variable names to global state vector indices, so that the solver
   receives a well-formed ODE with no assembly logic leaking into the solve loop.
10. As a simulation engineer, I want the assembler to infer converter-required
    couplings from port-type mismatches already described in the KG, so that no
    hardcoded stream-type logic exists in the assembler.
11. As a simulation engineer, I want `StructuralAnalyzer` to perform a topological
    sort of the block graph (Tarjan's algorithm) and expose the sort result to the
    assembler, so that the feed-forward evaluation order is correct; in the prototype
    this stage is a passthrough that returns the sort result without full ODE/DAE
    structural classification.
12. As a simulation engineer, I want `Solver` to dispatch to `scipy.integrate.solve_ivp`
    with the Radau method for pure ODE systems in the prototype, so that stiff
    biological kinetics (ASM1) are handled correctly.
13. As a simulation engineer, I want the solver's sequential event loop — integrate,
    halt at event zero-crossing, patch state, restart — to be designed into the
    architecture from the start, even if discrete controllers are not yet wired in
    the prototype, so that adding them at the controller milestone does not require
    restructuring the solve loop.
14. As a simulation engineer, I want `ResultsWriter` to write one `wf:SimulationResult`
    triple per time step per state variable, with `prov:wasGeneratedBy` pointing to
    the `wf:SimulationRun`, so that all results are queryable as `sosa:Observation`
    instances and provenance-linked to the run that produced them.
15. As a simulation engineer, I want `sosa:hasFeatureOfInterest` on each
    `wf:SimulationResult` to point to the `wf:Component` or `wf:System` being
    modelled — not the port instance — so that the same SPARQL traversal I use for
    empirical sensor data retrieves simulation outputs without modification.
16. As a simulation engineer, I want `sosa:resultTime` on each `wf:SimulationResult`
    to carry the simulation time-step timestamp, so that time series can be queried
    by temporal range.
17. As a simulation engineer, I want simulation results grouped into a `prov:Bundle`
    and referenced from the `wf:SimulationRun`, so that all outputs of a single run
    can be retrieved or deleted as a unit.
18. As a simulation engineer, I want `wf:SimulationStudy` (subclass of
    `prov:Collection`) to group related `wf:SimulationRun` individuals via
    `prov:hadMember`, so that parameter sweeps and scenario comparisons are
    represented coherently in the KG.
19. As a domain modeller, I want `wf:SimulationResult rdfs:subClassOf sosa:Observation`
    asserted in `simulation_results.ttl`, so that the epistemic distinction between
    model-derived and empirical data is carried solely by provenance and not by a
    parallel class hierarchy.
20. As a domain modeller, I want `simulation_results.ttl` to import SOSA/SSN and
    PROV-O, so that no mirror properties (`wf:madeByModel`, `wf:simulationTime`) are
    introduced and the ontology stays lean.
21. As a simulation engineer, I want each pipeline stage to be independently
    instantiable and testable without loading any other stage, so that a test failure
    in `ResultsWriter` does not require a full end-to-end solve to reproduce.
22. As a simulation engineer, I want the state-vector registry to be owned by the
    `EquationAssembler` as an in-memory dict and not asserted back to the KG, so that
    low-level solver bookkeeping does not pollute the semantic layer.
23. As a simulation engineer, I want the pipeline to run end-to-end on the existing
    `cas_asm1_takacs.ttl` reference ABox (extended with a `wf:SimulationRun` and
    boundary conditions), so that the Milestone 1 ontology is validated as
    simulation-ready without any T-Box changes.
24. As a domain modeller, I want the 91 existing CQ tests to remain green after this
    milestone, so that T-Box additions in `simulation_results.ttl` do not break the
    foundational layer.
25. As a simulation engineer, I want `pyproject.toml` updated with the correct package
    name (replacing the `"embarassed-do-over"` placeholder) and `[tool.setuptools.packages.find]`
    configured for the `src/` layout, so that `waterFRAME` is importable as a proper
    installed package.
26. As a simulation engineer, I want `sympy`, `scipy`, and `numpy` declared as
    dependencies in `pyproject.toml`, so that the package is self-contained and
    installs correctly.

---

## Implementation Decisions

### New ontology module

`ontology/submodules/simulation/simulation_results.ttl` defines:

- `wf:SimulationRun rdfs:subClassOf prov:Activity`
  - `wf:simulates` (ObjectProperty → `wf:System`)
  - `wf:tStart`, `wf:tEnd`, `wf:dt` (DatatypeProperty, `xsd:decimal`)
  - `wf:solverConfig` (ObjectProperty → blank node, shape deferred)
  - `prov:used` (→ `prov:Bundle` of boundary condition observations)
- `wf:SimulationResult rdfs:subClassOf sosa:Observation`
  - No new properties; inherits `sosa:resultTime`, `sosa:hasFeatureOfInterest`,
    `sosa:observedProperty`, `sosa:hasSimpleResult`, `prov:wasGeneratedBy`
- `wf:SimulationStudy rdfs:subClassOf prov:Collection`
  - Uses `prov:hadMember` to reference runs

Module imports: SOSA/SSN (`sosa:`), PROV-O (`prov:`). Import direction: this module
is in `simulation/` and may import `core/` and `submodules/` — it must not be
imported by them.

### Pipeline stages

**`GraphParser`** — accepts an rdflib `Graph`. Issues a fixed set of SPARQL queries
that fully materialise: system topology dict (component IRIs and part-of edges), port
graph (ports, streams, converters), param dict (parameter IRI → float value), initial
conditions dict (state variable IRI → float), `wf:SimulationRun` metadata, and the
boundary condition `prov:Bundle`. Returns plain Python dicts and dataclasses; no
rdflib objects cross the stage boundary.

**`ModelBinder`** — accepts the topology dict. Resolves each component's
`wf:targetBackend` + `wf:blockIdentifier` to a Python callable in the model library
(`src/waterFRAME/simulation/library/`). Returns a binding dict mapping component IRI
→ factory function. Raises `UnknownBlockError` if a `(backend, identifier)` pair has
no registered factory.

**`EquationAssembler`** — accepts the binding dict, param dict, port graph, and
initial conditions. Calls each factory to obtain a sympy RHS expression; connects
ports according to the port graph (equality substitution for `wf:MaterialPort`,
parameter-assignment for `wf:SignalPort`); inserts interface converters at
port-type-mismatched couplings; builds a flat, lambdified numpy RHS callable and a
flat initial-conditions array. Owns and returns the state-vector registry: a dict
mapping `(component_iri, variable_name)` → integer index into the flat state vector.

**`StructuralAnalyzer`** — accepts the assembled model object and port graph. Runs
Tarjan's algorithm over the block graph to produce a feed-forward evaluation order.
In the prototype this stage is a passthrough: it returns the topological sort result
and does not perform full ODE/DAE structural classification or index reduction. The
stage exists as a first-class pipeline object so it can be filled in at the settler
milestone without changing the surrounding stages.

**`Solver`** — accepts the assembled RHS callable, initial-conditions array, and run
metadata (tStart, tEnd, dt, solverConfig). In the prototype: dispatches exclusively
to `scipy.integrate.solve_ivp` with `method='Radau'`. Implements a sequential solve
loop with a placeholder event registry so the architecture supports future discrete
controllers without restructuring: integrate to the next event (or tEnd), apply any
pending state patches from the event registry, restart. Returns a `SolveResult`
dataclass holding the time array and state matrix.

**`ResultsWriter`** — accepts the `SolveResult`, state-vector registry,
`wf:SimulationRun` IRI, and an rdflib `Graph`. Writes one `wf:SimulationResult`
individual per (time step, state variable), asserting `prov:wasGeneratedBy`,
`sosa:resultTime`, `sosa:hasFeatureOfInterest` (the component IRI, not the port),
`sosa:observedProperty`, and `sosa:hasSimpleResult`. Groups all result individuals
into a new `prov:Bundle` and asserts `prov:generated` from the run to the bundle.
Returns the mutated graph.

### Two-phase public API

```python
# Phase 1 — assembly only (no solve)
model, required_variables = assemble(graph)
# required_variables: list of IRIs for state variables (need initial conditions)
#                     and input variables (need boundary condition time series)

# Phase 2 — full solve + write
enriched_graph = run(graph)
```

Each phase is independently callable. `assemble()` is idempotent.

### Model library

`src/waterFRAME/simulation/library/asm1.py` — provides `asm1_aerobic_rhs()`, a
sympy factory returning the 13-variable ASM1 RHS expression keyed by the
`wf:blockIdentifier` value `"asm1_aerobic"`.

`src/waterFRAME/simulation/library/takacs.py` — provides `takacs_1d_rhs()`, a sympy
factory for the Takács 1D settler, keyed by `"takacs_1d"`.

The model library is a required artefact alongside the ontology. The KG describes
_which_ model to use and _what_ its parameters are; the library encodes the physics.

### Package structure

```
src/
└── waterFRAME/
    └── simulation/
        ├── __init__.py        # exports: assemble, run
        ├── parser.py          # GraphParser
        ├── binder.py          # ModelBinder
        ├── assembler.py       # EquationAssembler
        ├── structural.py      # StructuralAnalyzer (stubbed)
        ├── solver.py          # Solver (scipy Radau)
        ├── writer.py          # ResultsWriter
        └── library/
            ├── __init__.py    # registry: (backend, identifier) → factory
            ├── asm1.py
            └── takacs.py
```

`pyproject.toml` changes:
- Package name updated from `"embarassed-do-over"` placeholder to `"waterFRAME"`
- `[tool.setuptools.packages.find]` with `where = ["src"]`
- New runtime dependencies: `sympy`, `scipy`, `numpy`
- `assimulo` added as an optional dependency, not required in prototype

### Equation assembly strategy

Hardcoded sympy factories in the model library; the KG supplies parameter values and
initial conditions. `wf:blockIdentifier` is the semantic bridge. Full KG-driven
equation generation (via OntoCAPE's `mathematical_relation.owl` expression tree) is
a known extension point, not a prototype blocker.

### DAE handling

`scipy.integrate.solve_ivp` (Radau) for pure ODE in the prototype. The ASM1 aerobic
CSTR is a pure ODE system. `assimulo`/IDA (SUNDIALS) for index-1 DAE systems (the
Takács settler with algebraic recycle loop) is deferred to the settler milestone.
The `StructuralAnalyzer` stub already reserves the stage where ODE/DAE dispatch will
be decided.

### Reference ABox extension

`tests/data/cas_asm1_takacs.ttl` is extended with:
- `cas:sim_run_01` — a `wf:SimulationRun` individual with `wf:tStart`,
  `wf:tEnd`, `wf:dt`, and `wf:simulates cas:cas_plant`
- `cas:bc_bundle_01` — a `prov:Bundle` referenced by `cas:sim_run_01` via
  `prov:used`
- Feed stream boundary condition `sosa:Observation` individuals (Q_in and
  per-component concentrations for the influent) inside `cas:bc_bundle_01`

The existing ABox triples (topology, model blocks, ports, parameters, initial
conditions) are unchanged.

---

## Testing Decisions

**What makes a good test:** Assert observable outputs against known inputs — SPARQL
query results for ontology tests, return-value assertions for Python unit tests.
Do not test internal data structures or implementation choices; test the public
contract of each module. Prior art: `tests/cqs/` SPARQL-based CQ pattern and
`tests/conftest.py` `load_ontology()` fixture.

**New test matrix:**

| ID | Type | Stage | Assertion |
|----|------|-------|-----------|
| CQ-019 | SPARQL/owlready2 | Ontology | `wf:SimulationResult rdfs:subClassOf sosa:Observation` — reasoner confirms |
| CQ-020 | SPARQL | Ontology | `wf:SimulationRun rdfs:subClassOf prov:Activity` — ASK query on T-Box |
| CQ-021 | SPARQL | Ontology | T-Box for `simulation_results.ttl` loads without import errors alongside existing T-Box |
| Unit | Python | GraphParser | Parsing `cas_asm1_takacs.ttl` + run extension returns correct topology dict, 14 parameters, 13 initial conditions, run metadata |
| Unit | Python | ModelBinder | `wf:blockIdentifier "asm1_aerobic"` resolves to `asm1_aerobic_rhs` factory |
| Unit | Python | EquationAssembler | RHS callable for single ASM1 block returns numpy array of shape `(13,)` given valid state vector |
| Unit | Python | StructuralAnalyzer | Topological sort on CAS topology returns feed → reactor → settler order |
| Unit | Python | Solver | Integrating single ASM1 block for 1 day returns non-negative state vector at all time steps |
| Unit | Python | ResultsWriter | Written triples include `wf:SimulationResult` instances with valid `prov:wasGeneratedBy`, `sosa:resultTime`, and `sosa:hasFeatureOfInterest` |
| Integration | Python | Full pipeline | CAS ABox + run extension → enriched graph; all 13 ASM1 state variables present as `wf:SimulationResult` triples on `cas:aeration_reactor` |

Existing CQ-001 through CQ-018 must continue to pass unchanged.

---

## Out of Scope

- CLI entry point — deferred
- SUMO and WEST adapters — ports-and-adapters seam designed in, not built
- pyomo.dae optimization backend — explicitly rejected for this milestone (ADR-004)
- Full symbolic equation generation from KG triples — deferred (ADR-003)
- Discrete controller wiring (`wf:DiscreteController`, event dispatch) — deferred to
  controller milestone; architecture reserves the slot
- assimulo/IDA DAE solver — deferred to settler milestone
- ASM2d and ASM3 model blocks — after ASM1 prototype is validated
- `wf:Trajectory` compact time-series objects — known extension point, deferred
- Filter API for result granularity (verbose output is the only mode in prototype)
- `wf:PolicyTransition` (algorithm-swap controller) — deferred
- CompoundGuard negation (`wf:NOT`) — deferred

---

## Further Notes

- `wf:madeByModel` and `wf:simulationTime` must not be defined anywhere in this
  milestone. Their roles are filled by `prov:wasGeneratedBy` and `sosa:resultTime`
  per ADR-002.
- The solver's sequential event loop must be scaffolded in this milestone even though
  no discrete controllers are wired. Retrofitting event handling into a solve loop
  that was not designed for it is expensive; designing the slot now is cheap.
- `assimulo` is a compile-time dependency (SUNDIALS C library required). It must be
  declared as an optional extra in `pyproject.toml` rather than a required dependency
  so the prototype installs cleanly on machines without SUNDIALS.
- `sosa:hasFeatureOfInterest` pointing to `wf:Component` (not the port instance) is
  a load-bearing design choice. The port instance is ephemeral bookkeeping; the
  component is the durable identity. SPARQL queries that join observations to the
  physical topology should never need to route through ports.
- The `wf:SimulationRun` is pre-declared in the ABox by the user; the pipeline does
  not mint a new one. This keeps the pipeline side-effect-free with respect to the
  graph's activity provenance.
