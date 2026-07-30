# PRD: Simulator Demo (Notebook → Interactive KG View)

> **Status:** Draft — ready for implementation
> **Milestone:** Simulator Demo — Surface
> **Depends on:** Ontology Enhancements PRD, Modelling Pipeline PRD
> **Roadmap:** `docs/roadmap-simulator-demo.md`

---

## Problem Statement

Once the ontology and pipeline changes land, WaterFRAME can couple multi-block plants, drive assembly from an RDF Gujer matrix, and run simulation / steady-state / optimization / design experiments. But there is no surface that *shows* this. The whole value proposition — "the plant is a knowledge graph, and every equation is derived from it" — is invisible without a view that renders the flowsheet from triples, lets you inspect a unit's Gujer matrix, and runs the experiment types on demand.

A stakeholder (or the author, or a reviewer) cannot today: load a plant TTL and see its flowsheet; click a reactor and watch its stoichiometric matrix and rate equations appear *from the graph*; run a design experiment that swaps in an extra reactor and compare effluent; or see a BSM1 run validated against literature. This PRD delivers that surface in two phases.

---

## Solution

Two phased surfaces over the pipeline, anchored on **BSM1** (open + closed loop, literature-validated) as the credibility hero and the existing **CAS ASM1+Takács toy plant** for the component-swap story:

1. **Phase A — marimo notebook** (`demo/waterframe_demo.py`): loads a plant TTL, renders the flowsheet with networkx, runs each experiment type, and plots results. Proves all capabilities with minimal UI effort.
2. **Phase B — interactive KG view** (marimo/Streamlit app): renders the flowsheet from the graph; selecting a unit shows its Gujer matrix and rate equations (LaTeX from sympy); buttons trigger sim / steady-state / design / calibration / operational experiments and display results. This is the "inspect the graph, derive all equations" payoff.

Phase A is the acceptance gate for the capabilities; Phase B is the demo polish.

---

## User Stories

1. As a demo viewer, I want to load a plant TTL (BSM1 or the CAS toy) and see its flowsheet rendered from the graph's components and streams, so that the topology is visibly graph-derived, not hardcoded.
2. As a demo viewer, I want to run a dynamic simulation of BSM1 open-loop and see the effluent time series plotted, so that the base simulation capability is demonstrated.
3. As a demo viewer, I want the BSM1 open-loop steady-state effluent compared against published reference values, so that the simulator's correctness is credible, not just plausible.
4. As a demo viewer, I want to select a reactor and see its stoichiometric (Gujer) matrix rendered as a table read from RDF, so that the matrix is visibly derived from the graph.
5. As a demo viewer, I want each process's rate law rendered as a LaTeX equation (from sympy, or from the RDF expression tree where the spike landed), so that "derive the equations from the graph" is shown, not asserted.
6. As a demo viewer, I want to run a design experiment that swaps in / adds a reactor (a `wf:HypotheticalSystem` derived from the baseline) and compare its effluent and cost against the canonical plant, so that the component-swap capability is demonstrated end-to-end.
7. As a demo viewer, I want to run a calibration experiment that fits kinetic parameters to boundary-condition observations and see the fitted values and residuals, so that the calibration capability is shown.
8. As a demo viewer, I want to run an operational-optimization experiment that tunes a PID DO setpoint and see the trade-off against a permit constraint, so that the operational capability and closed-loop control are shown.
9. As a demo viewer, I want the BSM1 closed-loop (PID DO control) run to match published behavior, so that control integration is validated, not just wired.
10. As the author, I want the notebook (Phase A) to run top-to-bottom non-interactively, so that the demo is reproducible and CI-checkable before any interactive layer exists.
11. As the author, I want the interactive app (Phase B) to read exclusively from the graph and the pipeline API (no bespoke duplicate logic), so that the view stays a faithful projection of the KG.
12. As a maintainer, I want the demo to depend only on already-available tooling (marimo, streamlit, networkx, matplotlib/plotly) with no new heavyweight dependency, so that it installs and runs from `uv`.

---

## Implementation Decisions

### Reference plants / data

- **BSM1** — 5-CSTR ASM1 train + Takács clarifier + internal and RAS recycle; standard influent. Built as a TTL ABox (extends `tests/data/` toward the BSM1 layout, per the pipeline PRD). Open-loop and closed-loop (PID DO on the aerobic reactors) variants.
- **CAS toy** — the existing `tests/data/cas_asm1_takacs.ttl`, reused for the swap/add-a-reactor design experiment (`wf:HypotheticalSystem` variants).
- Published BSM1 steady-state effluent values captured as a small reference table in the demo for the validation assertions.

### Phase A — marimo notebook (`demo/waterframe_demo.py`)

- Cells: (1) load TTL → rdflib graph; (2) render flowsheet — query components + `wf:MaterialStream` edges, draw with networkx; (3) run BSM1 open-loop dynamic sim via `run(graph)`, plot effluent; (4) assert steady-state effluent vs. reference; (5) design experiment — materialize a `wf:HypotheticalSystem` adding a reactor, run, compare; (6) calibration experiment on synthetic BCs; (7) operational + closed-loop run.
- Uses only the public pipeline API (`assemble`, `run`, the experiment executor). No physics or SPARQL duplicated in the notebook.

### Phase B — interactive KG view

- marimo (preferred, single-language with Phase A) or Streamlit. Panels:
  - **Flowsheet**: nodes = components, edges = streams, from the graph; node click selects a unit.
  - **Unit inspector**: on selection, query the unit's `wf:StoichiometricMatrix` and render the ν grid as a table; render each `wf:ProcessRate`'s rate law as LaTeX (sympy `latex()`; from the RDF expression tree where the spike is present).
  - **Experiment runner**: buttons for sim / steady-state / design / calibration / operational; results shown as plots/tables. Design experiment offers a swap/add control that builds a `wf:HypotheticalSystem` and re-runs.
- Reads from the graph + pipeline API only.

### Demo assets

- New `demo/` directory: `waterframe_demo.py` (Phase A), the interactive app (Phase B), and BSM1 TTL(s) either under `demo/data/` or reused from `tests/data/`.

---

## Testing Decisions

**What makes a good test:** the notebook is itself the executable acceptance check; the interactive app gets a smoke test that its data-loading and query functions return expected shapes. `uv run` for everything.

| ID | Type | Assertion |
|----|------|-----------|
| Acceptance | notebook | `demo/waterframe_demo.py` runs top-to-bottom without error |
| Acceptance | validation | BSM1 open-loop steady-state effluent within tolerance of published reference values |
| Acceptance | validation | BSM1 closed-loop (PID DO) reproduces published qualitative behavior |
| Acceptance | design | Swap/add-a-reactor `wf:HypotheticalSystem` runs and yields a comparable effluent + cost delta vs. canonical |
| Acceptance | calibration | Calibration recovers planted parameters from synthetic BC observations |
| Smoke | app | Flowsheet query returns the expected node/edge counts for BSM1; unit-inspector query returns the ASM1 Gujer matrix (8 rows) and renders LaTeX for each rate |

---

## Out of Scope

- Authoring/editing the graph from the UI (matrix editor write-back) — read-only inspection for the demo; editing is a future view.
- Multi-user / hosting / deployment — local `uv run` only.
- ASM2d/ADM1 plants in the demo — ASM1/BSM1 only.
- 3D or animated flowsheet — static graph render is sufficient.
- Cost/TEA dashboards beyond the single design-experiment cost term.

---

## Further Notes

- Phase A is the real acceptance gate. If Phase B slips, the capabilities are still proven and reproducible by the notebook; the interactive view is polish, not proof.
- The unit inspector rendering the Gujer matrix from RDF is the single most important demo moment — it is the visible embodiment of "the plant is a knowledge graph and the equations derive from it." Prioritize it within Phase B.
- Keep the demo a thin projection: it must not re-encode physics or topology. Anything it needs should come from the graph or the pipeline API, so the demo can never drift from the model.
- BSM1 gives literature-grounded validation (the author's stated target: "validate with BSM open and closed loop"); the CAS toy gives a small, fast plant for the swap narrative. Use each for what it is best at.
