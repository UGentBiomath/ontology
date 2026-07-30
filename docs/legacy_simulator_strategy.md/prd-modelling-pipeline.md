# PRD: Modelling Pipeline (Coupling, Experiments, Optimization)

> **Status:** Draft — ready for implementation
> **Milestone:** Simulator Demo — Pipeline
> **Depends on:** Ontology Enhancements PRD, Simulation Pipeline Prototype (Milestone 2)
> **Blocks:** Demo PRD
> **Roadmap:** `docs/roadmap-simulator-demo.md`

---

## Problem Statement

The prototype pipeline (`src/waterFRAME/simulation/`) parses a KG, binds one model block, assembles a single ODE, solves it with scipy Radau, and writes SOSA/PROV results. It stops there. Three gaps block a workable demo:

1. **Only one block actually solves.** `EquationAssembler._apply_port_connections()` is a documented no-op, `_filter_topology()` silently drops the settler and the semantic-aggregation converter, and `StructuralAnalyzer.analyze()`'s topological order is computed and then discarded (`__init__.py:~94`). "Swap a reactor / add a plant" is impossible while blocks don't couple.
2. **Equations are invisible to the graph.** Stoichiometry is buried in the sympy factories; nothing reads a ν matrix from RDF, so the demo cannot "derive the Gujer matrix from the graph."
3. **Only dynamic ODE integration exists.** No steady-state solve, no experiment dispatch, no optimization — so simulation is the only experiment type available.

This PRD makes N blocks couple into one solvable system, drives assembly from the RDF stoichiometric matrix, and adds a small experiment executor with steady-state, design-optimization, calibration, and (thin) operational-optimization backends.

---

## Solution

Four coordinated changes, staged to match the roadmap:

1. **Multi-block coupling** — implement `_apply_port_connections()`, run the converter, wire the StructuralAnalyzer order, and validate on a 2-block plant then the BSM1 open-loop train.
2. **Matrix-driven assembly** — the assembler reads the ν grid from `equations.ttl` and multiplies it against the sympy rate factories to build dC/dt. A time-boxed `symbolic.py` spike evaluates ASM1's RDF rate-law trees and is validated against the factory oracle.
3. **Steady-state solver + experiment executor** — a root-find kernel and a dispatcher that walks `wf:Experiment` primitives (`wf:wraps` nesting) and runs each.
4. **Optimization backends** — design (deep), calibration (medium), operational (thin), all built on scipy and the steady-state kernel, driven by the `wf:Objective`/`wf:DecisionVariable`/`wf:Constraint` vocabulary.

The recycle/DAE (assimulo tearing) path is seamed but staged: the ODE-only coupled solve ships first; the DAE tear for the clarifier recycle is a clearly-marked later stage.

---

## User Stories

1. As a simulation engineer, I want `_apply_port_connections()` to substitute each downstream inlet InputVariable with the upstream block's outlet state symbol, so that N CSTRs in series form one coupled RHS.
2. As a simulation engineer, I want flow routing (splitter/mixer via `wf:FlowElement`-style handling) to conserve mass across multi-source/multi-sink junctions, so that recycle and bypass streams balance.
3. As a simulation engineer, I want the semantic-aggregation converter to actually run at the ASM1→Takács port-type mismatch (summing particulates into `X_TSS`), so that the settler receives a valid feed instead of being filtered out.
4. As a simulation engineer, I want `StructuralAnalyzer.analyze()`'s SCC topological order consumed by the assembler (not discarded), so that feed-forward blocks evaluate in dependency order and algebraic loops are flagged.
5. As a simulation engineer, I want the assembler to read the ν grid from `wf:StoichiometricMatrix`/`wf:StoichiometricCoefficient` triples and build dC/dt = Σ νᵢⱼ·ρⱼ, so that the stoichiometry driving the solve is the same matrix the demo renders.
6. As a simulation engineer, I want `library/asm1.py` retained as the golden oracle, so that matrix-driven assembly is proven to reproduce the hand-written factory numerically.
7. As a researcher, I want `symbolic.py` to walk ASM1's RDF rate-law expression trees into sympy and assert equality with the factory RHS over random state vectors, so that the full-KG-equations concept is proven without betting the pipeline on it (cut first if the week tightens).
8. As a simulation engineer, I want a steady-state solver that root-finds RHS=0 (`scipy.optimize.root`) on the coupled system, so that design and calibration have an inner kernel and steady-state is a first-class experiment.
9. As an experiment runner, I want an executor that parses `wf:Experiment` individuals and dispatches each primitive (simulation, steady-state, optimization, scenario), following `wf:wraps` to run nested experiments inner-first, so that experiment intent in the graph drives execution.
10. As a plant designer, I want a topology materializer that resolves a `wf:HypotheticalSystem` (`wf:derivedFrom` a baseline) into its effective part tree, so that a component swap/add produces a solvable plant without re-authoring the whole ABox.
11. As a plant designer, I want a design-optimization backend that varies a decision vector (reactor volume, add-a-stage) with an inner steady-state solve, minimizing an effluent-target + cost objective, so that "which configuration is best" is answerable from the graph.
12. As a calibration engineer, I want a calibration backend that fits kinetic parameters (`scipy.optimize.least_squares`) to the SOSA boundary-condition observations already in the ABox, so that a model can be tuned to data without external tooling.
13. As an operations engineer, I want a thin operational-optimization backend that tunes a PID setpoint (e.g. DO) against an energy/cost objective subject to a permit constraint, so that the operational experiment type is demonstrated end-to-end.
14. As a data consumer, I want every experiment to emit `wf:SimulationResult` bundles with `prov:wasGeneratedBy` and `prov:wasDerivedFrom` links, so that results carry provenance and staleness the same way across experiment types.
15. As a maintainer, I want the recycle/DAE (assimulo/IDA) tear kept behind a clear seam in `StructuralAnalyzer`/`Solver`, so that shipping the ODE-only coupled solve first does not require restructuring when the DAE path lands.
16. As a maintainer, I want no new runtime dependencies beyond the existing scipy/sympy/numpy/rdflib (assimulo stays an optional extra), so that the pipeline installs cleanly on macOS.

---

## Implementation Decisions

### Multi-block coupling (`assembler.py`, `structural.py`, `__init__.py`)

- `_apply_port_connections()`: for each `wf:MaterialStream` (outlet→inlet), map the downstream block's inlet InputVariables to the upstream block's corresponding outlet state symbols. For a CSTR the tank state *is* the outlet, so substitution is direct; use `wf:correspondsToQuantity` to align variable↔component across the coupling.
- Flow routing: handle splitters (one outlet → many streams, flow-fraction split) and mixers (many streams → one inlet, flow-weighted concentration mix). Mass balance is the acceptance check.
- Converter execution: at a port-type mismatch with a `wf:hasConverter`, run the semantic-aggregation converter (existing `wf:SemanticAggregationConverter`) instead of identity pass-through; stop `_filter_topology()` from dropping converter/settler components.
- StructuralAnalyzer: replace the discarded `analyze()` call with real consumption of the SCC topological order; keep the algebraic-loop warning (a recycle produces a loop — expected; that's the DAE seam, not an error).

### Matrix-driven assembly (`assembler.py`, new `symbolic.py`)

- Assembler resolves each component's `wf:StoichiometricMatrix`, reads `wf:StoichiometricCoefficient` cells (process × component → ν), and builds dC/dt = Σ νᵢⱼ·ρⱼ where ρⱼ comes from the sympy factory referenced by the `wf:ProcessRate`'s `wf:blockIdentifier`.
- `library/asm1.py` stays the oracle: a unit test asserts matrix-driven RHS ≡ factory RHS numerically.
- **Spike — `src/waterFRAME/simulation/symbolic.py`:** a recursive `wf:Expression` tree → sympy evaluator for ASM1's rate laws. Validated to equal the factory ρ over random states. Time-boxed; if cut, matrix-driven assembly still ships (rates come from factories).

### Steady-state solver (`solver.py`)

- Add a steady-state mode: `scipy.optimize.root` on the coupled RHS(y)=0 from a supplied or default initial guess. Returns a `SolveResult` compatible with `ResultsWriter`. This is the inner kernel reused by design and calibration.

### Experiment executor (new module, e.g. `src/waterFRAME/simulation/experiments.py`)

- Parse `wf:Experiment` individuals; dispatch by primitive type. Follow `wf:wraps` to execute nested experiments inner-first (an optimization wraps an objective evaluation over a simulation/steady-state run).
- Objective evaluation: read `wf:Objective`/`wf:ObjectiveTerm` (aggregation kind over an observed property, weighted) and compute a scalar from a `SolveResult`. This is the reusable artifact (Tornado's `ExpObjEval`).

### Topology materializer

- Given a `wf:HypotheticalSystem` and its `wf:derivedFrom` baseline, compute the effective part tree (baseline parts ∪ added ∖ removed, with swaps as remove+add) and hand a normal solvable topology to the assembler. No changes to the assembler's block logic — it sees an ordinary system.

### Optimization backends (`experiments.py` + small solver helpers)

- **Design (deep):** `scipy.optimize.minimize` over a decision vector from `wf:DecisionVariable` individuals (continuous params like volume; discrete topology choices via the materializer), inner steady-state solve, objective = effluent target + cost, `wf:Constraint` as bounds/penalties.
- **Calibration (medium):** `scipy.optimize.least_squares` fitting `wf:DecisionVariable` parameters to residuals against SOSA boundary-condition observations.
- **Operational (thin):** tune a `wf:PIDController` setpoint against an energy/cost objective subject to a permit `wf:Constraint`; requires the controller wired as an exogenous node and a closed-loop dynamic run.

### Recycle / DAE seam (staged, not built now)

- The ODE-only coupled solve ships first. The clarifier recycle (algebraic loop) is where `assimulo`/IDA tearing lands. Reserve the dispatch in `StructuralAnalyzer` (ODE vs index-1 DAE classification) and `Solver` (Radau vs IDA), matching ADR-004. Do not implement IDA in this milestone; mark the seam and the BSM1-with-recycle case that will exercise it.

---

## Testing Decisions

**What makes a good test:** return-value assertions on public stage contracts and end-to-end integration on reference ABoxes; `uv run pytest` for everything.

| ID | Type | Assertion |
|----|------|-----------|
| Unit | assembler | 2-block ASM1→ASM1 series: coupled RHS length = sum of block states; downstream inlet = upstream outlet symbol |
| Unit | assembler | Matrix-driven RHS ≡ `asm1.py` factory RHS over 100 random state vectors (tolerance 1e-9) |
| Unit | converter | Semantic-aggregation converter sums particulate components into `X_TSS` at the ASM1→Takács interface |
| Unit | structural | SCC order on a plant with a recycle flags the loop and orders the feed-forward part correctly |
| Unit | symbolic (spike) | ASM1 RDF rate-law trees evaluate to the factory ρ over random states (skipped/xfail if spike cut) |
| Unit | solver | Steady-state root-find on a single ASM1 CSTR returns RHS≈0 and matches the long-time ODE limit |
| Unit | materializer | A `wf:HypotheticalSystem` adding one reactor resolves to a part tree with N+1 reactors |
| Unit | experiments | Objective evaluation returns the correct weighted aggregate for a known `SolveResult` |
| Integration | pipeline | **BSM1 open-loop 5-CSTR train + clarifier** integrates to a stable effluent within tolerance of published steady-state values |
| Integration | design opt | A design experiment over reactor volume returns a configuration meeting the effluent constraint at lower cost than baseline |
| Integration | calibration | A calibration experiment recovers known planted parameters from synthetic BC observations |
| Regression | pipeline | Single-block ASM1 result unchanged vs. Milestone 2 (the refactor moved nothing) |

Existing `tests/simulation/` and `tests/cqs/` suites stay green.

---

## Out of Scope

- assimulo/IDA DAE tearing for the clarifier recycle — seamed, deferred (ADR-004).
- Full-KG rate laws for models beyond ASM1.
- MPC / pyomo optimization — scipy only.
- ASM2d/ASM3 blocks.
- Multi-objective / Pareto optimization — single scalarized objective for the demo.
- CLI entry point.

---

## Further Notes

- Keep `library/asm1.py` as the oracle even after matrix-driven assembly works — it is the regression anchor and the fallback if the spike is cut.
- The recycle loop is the one place WaterFRAME must exceed The World Avatar (whose coupling is an acyclic derivation DAG). Do the tear in the solver, never as a graph dependency — the graph holds the cyclic *topology* as data, the solver does the fixed-point.
- Port-type matching stays validation/auto-wiring over an explicit topology, not a planner. Do not build a composition planner; the streams in the ABox are the source of truth.
- Every experiment path funnels through `ResultsWriter` so provenance/staleness links are uniform regardless of experiment type.
