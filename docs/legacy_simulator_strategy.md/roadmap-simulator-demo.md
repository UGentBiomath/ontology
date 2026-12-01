# WaterFRAME → Semantic Model-Based Simulator Demo — Roadmap

> **Status:** Approved — feeds three PRDs (ontology, pipeline, demo)
> **Window:** ~3 weeks, solo + agent assistance
> **Anchor:** BSM1 (open + closed loop, literature-validated) + the existing CAS ASM1+Takács toy plant

## Context

`docs/research/` analyzes four wastewater simulators (QSDsan, PeePyPoo/Thetis.jl — open source; SUMO, WEST/Tornado — commercial). All four converge on the same lesson: **they nailed execution (compiled solvers) and model content (calibrated biokinetics), but left the data substrate implicit** — no queryable knowledge graph, no result-to-source traceability, no versioned model identity. That void is WaterFRAME's entire value proposition.

Today the WaterFRAME ontology has a solid *structural* spine (systems, ports, streams, model blocks, variable taxonomy, WQC facet taxonomy, SOSA/PROV results) but a **thin behavioral/experimental spine**: equations are hardcoded sympy (ADR-003 hybrid), only a *single* ASM1 block solves end-to-end (settler + converter are filtered out), and `CONTEXT.md` documents vocabulary — `equations.ttl`, controllers, `CanonicalSystem`/`HypotheticalSystem`, optimization — that is **not committed to the TBox**.

Goal: a **workable demo** of a semantic model-based simulator that (1) shows the system graph and derives every equation from it into a Gujer/Petersen matrix view, and (2) runs simulation, optimization, and design (component-swap) experiments.

### Decisions locked (from grilling + The World Avatar research)

- **Equations → matrix-defined + a 1-model spike.** The stoichiometric ν matrix (process × component → coefficient) lives in RDF and renders as the Gujer matrix; rate laws ρ stay as sympy factories. Additionally, encode **only ASM1's rate laws** as RDF expression trees as a time-boxed research spike, validated against the sympy oracle. Non-reaction blocks (Takács settler, flow routing) stay hybrid sympy. Amends ADR-003.
  - *Rationale (TWA):* The World Avatar — the most mature OntoCAPE-native stack — keeps rate math in code, not the KG; no primary source instantiates OntoCAPE's `mathematical_relation` vocab to drive solving. Matrix-defined still delivers the "derive the Gujer matrix from the graph" demo (the ν grid is genuinely graph-derived; sympy renders ρ to LaTeX), keeps the 3-week window safe, and already puts us ahead of TWA (which doesn't graph reactions at all). The spike proves the full-KG concept without betting the roadmap on it.
- **Design variants → `wf:CanonicalSystem` / `wf:HypotheticalSystem` / `wf:derivedFrom`** (already sketched in CONTEXT.md).
- **Optimization → all three, staged by depth**: design optimization (deep), calibration (medium), operational (thin).
- **Demo surface → both, phased**: marimo/notebook first, interactive KG flowsheet view second.

### Lessons from The World Avatar (fold into the design)

TWA (Cambridge CARES, OntoCAPE-derived) solved the same coupling problem; primary-source findings:

- **Recycles are where WaterFRAME must exceed TWA.** TWA's coupling is a `isDerivedFrom` **DAG with no in-graph fixed-point solver**. Our topology is cyclic (RAS/internal recycle → clarifier → reactor), so tearing/simultaneous solve **must** live in our assembler/solver — confirms the BSM1 + assimulo/DAE direction below.
- **Steal provenance + staleness cheaply.** TWA's `isDerivedFrom` + `Requested→InProgress→Finished` + timestamp-staleness maps ~1:1 onto our SOSA/PROV `SimulationResult`. Add `prov:wasDerivedFrom` input-stream links + a run timestamp so downstream analyses can detect stale results. Low-risk.
- **Port-type matching = validation/auto-wiring, not a planner.** Use SPARQL over typed ports to validate couplings and auto-derive the connection graph over an explicit topology — TWA found pure semantic composition hard enough to leave reasoning unimplemented.
- **Skip the agent-federation weight.** OntoAgent / Flask-per-agent exists because TWA federates many services; we are one pipeline. Adopt the provenance graph, skip the distributed-agent machinery.

### Feasibility verdict (3-week solo window)

Matrix-in-RDF + assembler wiring is the spine; the ASM1 rate-tree spike is time-boxed and cut first if it slips. Multi-block coupling (currently broken) is the hard prerequisite. The three optimization types are staged by depth, not all built deep. The interactive view is phased last. This fits 3 heavy-session weeks; building full-KG rate trees for every model + all optimization types deep + a polished view in the same window would not.

## Roadmap at a glance

- **Week 1 — Foundation + KG-equation spine:** multi-block coupling (the broken prerequisite), StructuralAnalyzer wiring, converter execution, matrix-in-RDF assembler, ASM1 rate-tree spike, ADR-005. Validate on 2-block then BSM1 open-loop train.
- **Week 2 — Experiments + variants + optimization:** `experiments.ttl` (`wf:wraps` primitives + objective machinery), steady-state solver, Canonical/Hypothetical variants + topology materializer, design optimization (deep), calibration (medium).
- **Week 3 — Demo surface + validation + cleanup:** marimo notebook (phase A), interactive flowsheet with Gujer-matrix drill-down (phase B), operational optimization (thin) + PID controller vocab, BSM1 closed-loop validation, repo/task_plan cleanup.

## Three PRDs

1. `docs/prd-ontology-enhancements.md` — the TBox additions.
2. `docs/prd-modelling-pipeline.md` — the pipeline changes that consume them.
3. `docs/prd-demo.md` — the two demo surfaces and their acceptance criteria.

## Out of scope

ASM2d/ADM1 as KG-encoded matrices (structure only if time); full SUMO/WEST backend adapters; MPC / pyomo optimization; Takács as a Petersen matrix (it's a spatial discretization — stays hybrid).
