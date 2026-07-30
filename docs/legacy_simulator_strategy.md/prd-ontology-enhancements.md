# PRD: Ontology Enhancements (Behavioral & Experimental Spine)

> **Status:** Draft — ready for implementation
> **Milestone:** Simulator Demo — Ontology
> **Depends on:** Simulation Pipeline Prototype (Milestone 2)
> **Blocks:** Modelling Pipeline PRD, Demo PRD
> **Roadmap:** `docs/roadmap-simulator-demo.md`

---

## Problem Statement

WaterFRAME's structural spine is committed and reasoner-tested: systems, mereology, typed ports, streams/couplings, model blocks, the exhaustive vaclauderiable partition, the water-quality-component (WQC) facet taxonomy, and SOSA/PROV simulation results. Its **behavioral and experimental spine is not**. `CONTEXT.md` documents an `equations.ttl`, controller vocabulary, `CanonicalSystem`/`HypotheticalSystem` variants, and optimization concepts — but grepping the `wf:` modules returns nothing for any of them. Meanwhile the four-simulator study (`docs/research/`) and the World Avatar research converge on three moves this ontology has not yet made: represent the Petersen/Gujer matrix as first-class RDF, make component composition vectors queryable, and collapse experiment types to a few primitives that compose by nesting.

The result: the pipeline can assemble a single reactor but the graph cannot express *which processes act on which components with which stoichiometry*, *what experiment is being run*, or *how a what-if plant differs from the real one*. This PRD closes the TBox gaps so the pipeline and demo have a contract to consume.

---

## Solution

Add four ontology modules and two `core/` extensions, each validated by competency questions before pipeline code consumes them:

1. **`ontology/submodules/simulation/equations.ttl`** — the Gujer matrix as RDF (stoichiometry in triples, rate laws referenced by identifier), plus the `wf:correspondsToQuantity` bridge and provenance/staleness properties on `wf:SimulationResult`.
2. **`ontology/submodules/simulation/experiments.ttl`** — experiment primitives composing via `wf:wraps`, plus the objective/decision-variable/constraint vocabulary.
3. **`ontology/submodules/simulation/control_algorithms.ttl`** + **`ontology/core/controller.ttl`** — a minimal PID controller vocabulary for operational optimization and BSM1 closed loop.
4. **`ontology/core/system.ttl` extension** — `wf:CanonicalSystem`, `wf:HypotheticalSystem`, `wf:derivedFrom` for design/scenario variants.
5. **`ontology/submodules/water_quality_components.ttl` extension** — generalize the conserved-quantity aggregation pattern (COD/N/P/TSS) so model-to-model conversion is a queryable SPARQL SUM.

Each module is added to `ontology/waterframe.ttl` imports. No equivalence axioms to OntoCAPE (subclass/subproperty only, per ADR-001).

---

## User Stories

1. As a domain modeller, I want a `wf:StoichiometricMatrix` linked to a `wf:MathematicalModel`, so that a reaction model's Gujer matrix is a first-class graph object I can query and render.
2. As a domain modeller, I want `wf:ProcessRate` individuals (one per Gujer row) each carrying a `wf:blockIdentifier` that references its sympy rate factory, so that the graph names *which* rate law applies without encoding the law itself (matches TWA "math in code").
3. As a domain modeller, I want `wf:StoichiometricCoefficient` individuals linking a `wf:ProcessRate` × a `wf:WaterQualityComponent` to a ν value, so that the matrix cells are explicit triples the assembler multiplies against rates.
4. As a domain modeller, I want `wf:correspondsToQuantity` (ModelVariable → WaterQualityComponent) committed, so that a state variable is bound to its physical constituent and the assembler can resolve which ν column a state belongs to.
5. As a researcher, I want a slim expression-tree vocabulary (`wf:Expression`, `wf:BinaryOperator`, `wf:Leaf`) so that ASM1's rate laws *can* be encoded in RDF for the spike, without importing the Pellet-hanging `mathematical_relation` tree (ADR-001 Decision 5).
6. As a data consumer, I want `prov:wasDerivedFrom` on `wf:SimulationResult` pointing at the input streams/boundary conditions, and a run timestamp, so that a result whose inputs changed can be detected as stale (TWA pattern).
7. As an experiment designer, I want `wf:SimulationExperiment`, `wf:SteadyStateExperiment`, `wf:OptimizationExperiment`, and `wf:ScenarioExperiment` as sibling primitives, so that experiment intent is explicit and not conflated with the model.
8. As an experiment designer, I want `wf:wraps` (Experiment → Experiment) so that an optimization experiment nests an objective-evaluation over a simulation experiment (Tornado's `ExpOptim ⊃ ExpObjEval ⊃ ExpSimul`) — composition by nesting, not a 15-class enum.
9. As an experiment designer, I want `wf:Objective` with `wf:ObjectiveTerm` individuals carrying an aggregation kind (`wf:Mean`, `wf:Max`, `wf:Integral`, `wf:EndValue`, `wf:TIC`) over an observed property, so that objectives are declarative and reusable across experiment types.
10. As an experiment designer, I want `wf:DecisionVariable` (points at a parameter or a topology choice) and `wf:Constraint` (bound on an observed property), so that design/operational optimization problems are fully specified in the graph.
11. As a plant modeller, I want `wf:CanonicalSystem` (the real plant) and `wf:HypotheticalSystem` with `wf:derivedFrom`, so that a what-if configuration records its lineage from a baseline.
12. As a plant modeller, I want a hypothetical system to express added/removed/swapped components relative to its baseline, so that "add a reactor / swap the settler" is representable as a graph delta, not a whole new hand-authored plant.
13. As a control engineer, I want `wf:PIDController` (in `control_algorithms.ttl`) and `wf:ControlDevice` with `wf:usesAlgorithm` (in `controller.ttl`), so that a controller is an exogenous node in the system graph wired to a measurement port and an actuation port.
14. As a domain modeller, I want the conserved-quantity aggregation generalized so that summing all `wf:CODConstituent` (or N/P/TSS) components is a SPARQL SUM over facet types, not a hardcoded component list, so that adding a component propagates automatically and model-to-model conversion is queryable.
15. As a maintainer, I want `wf:controls`/`wf:controlledBy` in `core/process.ttl` corrected (their domain, range, inverse, and comment currently copy `wf:treats`/`wf:treatedBy`), so that the control relation is actually usable.
16. As a domain modeller, I want every new module imported by `ontology/waterframe.ttl` and loading cleanly alongside the existing TBox with no reasoner regressions, so that the foundation stays green.

---

## Implementation Decisions

### `equations.ttl` (matrix-defined)

- `wf:StoichiometricMatrix` — links to its `wf:MathematicalModel` via `wf:hasStoichiometricMatrix`.
- `wf:ProcessRate` — one per Gujer row; `wf:blockIdentifier` (reuse existing datatype property) references the sympy rate factory. **Does not** encode the rate expression (per ADR-005 / TWA).
- `wf:StoichiometricCoefficient` — reified matrix cell: `wf:forProcess → wf:ProcessRate`, `wf:forComponent → wf:WaterQualityComponent`, `wf:nu` (`xsd:decimal`). Absent cells = ν 0.
- `wf:correspondsToQuantity` (ObjectProperty, `wf:ModelVariable → wf:WaterQualityComponent`) — the documented-but-missing bridge.
- **Spike vocabulary (ASM1 only):** `wf:Expression` with `wf:BinaryOperator` (carrying `wf:operator` ∈ +, −, ×, ÷) and `wf:Leaf` (referencing a `wf:ModelVariable` or a literal). Hand-rolled in the `wf:` namespace; no OntoCAPE `mathematical_relation` import. Encode ASM1's 8 rate laws so the tree→sympy evaluator (pipeline PRD) can be validated against the factory oracle. **This vocabulary and its population are cut first if the window tightens** — matrix-defined does not depend on it.
- **Provenance/staleness:** `prov:wasDerivedFrom` (`wf:SimulationResult → wf:MaterialStream` / boundary-condition observation) and reuse of a run timestamp on `wf:SimulationRun`. No new staleness *machinery* — just the links that make staleness a query.

### `experiments.ttl`

- Primitives all `rdfs:subClassOf wf:Experiment` (new, `prov:Activity` subclass): `wf:SimulationExperiment`, `wf:SteadyStateExperiment`, `wf:OptimizationExperiment`, `wf:ScenarioExperiment`.
- `wf:wraps` (ObjectProperty, `wf:Experiment → wf:Experiment`), transitive; the nesting relation.
- Objective machinery: `wf:Objective`, `wf:ObjectiveTerm` (`wf:aggregation` → one of the aggregation individuals; `wf:overProperty` → observed property; `wf:weight` `xsd:decimal`), `wf:DecisionVariable` (`wf:varies` → parameter IRI or a `wf:componentChoice`), `wf:Constraint` (`wf:boundsProperty`, `wf:lowerBound`, `wf:upperBound`).
- An `wf:OptimizationExperiment` references its `wf:Objective` (`wf:hasObjective`), its decision variables, and constraints, and `wf:wraps` the inner simulation/steady-state experiment it evaluates.

### `control_algorithms.ttl` + `controller.ttl`

- `wf:ControlAlgorithm` with subclass `wf:PIDController` (`wf:setpoint`, `wf:kp`, `wf:ki`, `wf:kd` — `xsd:decimal`). PID only for the demo.
- `wf:ControlDevice` (subclass of a system component); `wf:usesAlgorithm` (→ `wf:ControlAlgorithm`); wired to a `wf:MeasurementPort` and a `wf:ActuationPort` (existing port types). Control is an exogenous I/O node in the system graph.

### `core/system.ttl` extension

- `wf:CanonicalSystem rdfs:subClassOf wf:System`; `wf:HypotheticalSystem rdfs:subClassOf wf:System`.
- `wf:derivedFrom` (ObjectProperty, `wf:HypotheticalSystem → wf:System`).
- Deltas expressed by the hypothetical system asserting its own `wf:hasPart` set (added/swapped components present, removed components absent). The materializer (pipeline PRD) resolves the effective part tree; the ontology only needs the lineage link and the standard mereology.

### `water_quality_components.ttl` extension

- Keep the existing facet typing (`wf:Particulate`, `wf:CODConstituent`, etc.). Add/confirm facet axes for N and P conserved quantities so a single SPARQL SUM per conserved quantity works. No hardcoded lists; the `wf:Particulate → X_TSS` pattern is the template.

### `core/process.ttl` fix

- Correct `wf:controls`/`wf:controlledBy`: domain `wf:Control` / range the controlled process or parameter, `owl:inverseOf` each other, and fix the copied comments.

### Imports

Add the four new modules to `ontology/waterframe.ttl` `owl:imports`. Import direction unchanged: `simulation/` may import `core/` and `submodules/`, never the reverse.

---

## Testing Decisions

**What makes a good test:** SPARQL ASK/SELECT against the loaded TBox/ABox and reasoner-confirmed subclass axioms, following `tests/cqs/` and the `load_ontology()` fixture. Assert the query interface, not internal structure.

| ID | Type | Assertion |
|----|------|-----------|
| CQ-023 | SPARQL | A `wf:StoichiometricMatrix` for the ASM1 model returns 8 `wf:ProcessRate` rows and non-zero ν cells for the expected components |
| CQ-024 | SPARQL | `wf:correspondsToQuantity` resolves each ASM1 state variable to exactly one `wf:WaterQualityComponent` |
| CQ-025 | SPARQL | Every `wf:OptimizationExperiment` `wf:wraps` at least one inner experiment and `wf:hasObjective` exactly one `wf:Objective` |
| CQ-026 | SPARQL | `wf:HypotheticalSystem` instances resolve a `wf:derivedFrom` baseline and a part set that differs from it |
| CQ-027 | SPARQL/reasoner | `wf:PIDController rdfs:subClassOf wf:ControlAlgorithm`; a `wf:ControlDevice` connects a `wf:MeasurementPort` to a `wf:ActuationPort` |
| CQ-028 | SPARQL | Conserved-quantity SUM over `wf:CODConstituent` (and N, P) returns the expected constituents with no hardcoded list |
| CQ-029 | SPARQL | `wf:controls`/`wf:controlledBy` have correct domain/range/inverse (regression on the bug fix) |
| CQ-030 | SPARQL | `wf:SimulationResult` `prov:wasDerivedFrom` links reach the run's boundary-condition bundle |
| Spike | Python | (with pipeline) ASM1 rate-law expression trees in `equations.ttl` evaluate to the sympy factory RHS — see Modelling Pipeline PRD |

CQ-001 through CQ-022 must continue to pass. Regenerate `tests/reports/coverage_report.md` and `cq_coverage_report.md`.

---

## Out of Scope

- Full-KG rate-law encoding for models other than ASM1 (ASM2d/ADM1) — structure only if time.
- MPC / model-predictive control vocabulary — PID only.
- Discrete controllers, guards, transitions (`wf:PolicyTransition`, `wf:NOT`) — deferred (pipeline reserves the slot).
- Cost/TEA ontology (QSDsan-style economic performance) — noted as a future axis, not this milestone.
- QUDT unit individuals on quantities — the facet taxonomy carries conserved-quantity semantics for now.

---

## Further Notes

- The spike vocabulary (`wf:Expression`/`wf:BinaryOperator`/`wf:Leaf`) is the *only* place equations enter the graph, and only for ASM1. Everything else references sympy factories by identifier. This is the deliberate ADR-005 line: stoichiometry in RDF, rate math in code, with a bounded proof-of-concept for full-KG rate laws.
- `wf:CanonicalSystem`/`wf:HypotheticalSystem` deliberately reuse the standard mereology rather than inventing an "add/remove operation" vocabulary. A variant is just a system with a different part set plus a `wf:derivedFrom` link — the delta is computed, not asserted as edit operations.
- Keep experiment primitives to the four listed. The research's sharpest warning is Tornado's 15-class sprawl; resist adding a class per experiment shape — compose with `wf:wraps`.
