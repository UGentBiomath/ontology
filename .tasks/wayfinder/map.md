# [MAP] From ontology to executable simulation

`wayfinder:map` · tracker: local markdown · tickets are the sibling `w*.md` files.

Frontier — open, unblocked, unclaimed (a ticket is unblocked when every ticket it
lists is closed):

```sh
for f in .tasks/wayfinder/w*.md; do
  grep -q 'status:\*\* open' "$f" || continue
  grep -q 'assignee:\*\* _unclaimed_' "$f" || continue
  unblocked=1
  for b in $(grep 'blocked by:' "$f" | grep -o '\[\[[^]]*\]\]' | tr -d '[]'); do
    grep -q 'status:\*\* closed' ".tasks/wayfinder/$b.md" || unblocked=0
  done
  [ "$unblocked" = 1 ] && echo "$f"
done
```

## Destination

A knowledge graph of a water system builds and runs an executable simulation of it,
demonstrated by reproducing the **full BSM1 protocol** from a plant TTL: steady state,
dry/rain/storm dynamic runs, both control loops — with results written back into the graph
and held to the tiered numeric bar below. `./validate.sh` and `./test-cqs.sh` stay green
throughout.

## Notes

**Domain.** BFO-2020-aligned OWL ontology for water(-reuse) systems. Turtle serialization,
OWL DL + SHACL, one flat `wf:` namespace. Both gates (`validate.sh`, `test-cqs.sh`) bind
every change; every module ships competency questions and test instances.

**Skills every session consults.** `ontology` (Stanford 7-step + rdflib/pyshacl/owlrl
harness) for module design; `ontoread` for resolving BFO/OBO/QUDT CURIEs offline;
`grilling` + `domain-modeling` for the design sessions themselves. Comment hygiene rules
in `CLAUDE.md` are non-negotiable on anything that lands in `ontology/`.

**This map carries execution.** Wayfinder is plan-only by default; this effort overrides
that. The destination is a running simulation, not a specification of one — the diagnosed
failure of the previous attempt was drafts that looked sound and could not run.

**Design in domains, not concepts.** A ticket that lands a module designs the whole domain
cohesively. Terms are not minted one at a time as the pipeline demands them.

**The drafts are unsalvageable.** `drafts/ontology-draft-1`, `drafts/ontology-draft-2` and
the `waterFRAME.simulation` test suite are history, not a starting point. Nothing is ported.
They may be read for what a problem *was*, never for a solution to reuse.
`docs/legacy_simulator_strategy.md/` is the same: prior context, not a plan of record.

**Decisions locked while charting (2026-07-30):**

- *Executable content is hybrid.* The stoichiometric (Petersen/Gujer) matrix lives in RDF —
  it is tabular data and CBIM already needs it. Independently reached by the previous effort,
  and it survives the rebuild. **Amended 2026-08-06** by
  [[w5-reaction-network-domain]]: the boundary moved. Balances and rate laws are declared in
  RDF as expression trees; only the solver stays in Python. A tree says what an equation is;
  the integrator, the tear strategy and the linear algebra that consume it are code. Two
  facts moved it — declared per family rather than per tank, all of BSM1 is roughly fifteen
  trees, and OntoCAPE's expression modules pass an OWL 2 DL profile check once their import
  chain is dropped. See [[w15-model-expression-domain]].
- *The graph declares, code resolves.* The KG names a law or model family and its
  configuration; a Python registry resolves the name to an implementation. Time series stay
  as external files referenced by URI, not materialized as triples. Solver metadata is a
  small declared hint, not OntoCAPE's full equation-system taxonomy. **Narrowed 2026-08-06**
  to the solver: a rate law's algebra is now in the graph, so what code resolves is how to
  integrate an equation, not what the equation says. The graph builds the simulation rather
  than configuring one, which is what the destination claims.
- *Numeric bar is the real BSM1 protocol*, not a reduced one. Reproduction, not plausibility.
  Refined 2026-07-30 once the ring test arrived: the **protocol** stays full — all three weather
  files, both loops, every published quantity computed — but the **tolerances** are now the ones
  the benchmark community actually achieves. See *Numeric bar* below.

**Numeric bar.** The 2009 ring test in `data/bsm1/ring_test.csv` runs five independent
implementations — WEST, FORTRAN, Matlab, SIMBA, GPS-X — through the same protocol. Their
disagreement is the floor on what any reimplementation can honestly be held to, so it sets the
gate per tier:

| Tier | Compared | Gate |
|------|----------|------|
| 0 | Influent quality index, dry weather | **Exact**, to all 8 printed digits. No model is involved, so a deviation can only be the influent file, the EQI weights, the evaluation window or the integration rule |
| 1 | Steady state — 13 states at reactor inlet, reactors 1–5, settler underflow and effluent, both loops | **≤1%** per value. Ring-test spread is 0.01% median, 0.6% worst |
| 2 | Dynamic aggregates — effluent averages, EQI, OCI, sludge production, energy; three weather files × both loops | **Inside the ring-test min/max band**; within 3% of the Matlab column where no band exists |
| 3 | 95th percentiles of effluent SNH, Ntot, TSS | Reported, within 25%. Ring-test spread is 6% median, 24% worst |
| 4 | Violation counts and durations | **Reported, never gated.** Ring-test spread is 30% median, 143% worst — an integer count of threshold crossings on a noisy trajectory is not a reproducible quantity, and holding the map to one would fail a correct simulator |

Tiers 0 and 1 are where correctness is actually proved: both are deterministic and tight, and a
model error shows up there first. Tiers 2–4 confirm the dynamics and the control loops behave,
at the only precision the benchmark itself achieves.

For open-loop **storm** and **rain**, compare against `ring_test.csv` rather than
`reference_results.csv` — the published Appendix values for those two predate the ring test and
differ from it by up to 6% at identical flows.

## Decisions so far

<!-- one line per closed ticket -->

- [Assemble the BSM1 reference corpus](w2-bsm1-reference-corpus.md) — Pons et al. (2014) carries
  the whole specification and all published results; corpus landed under `data/bsm1/` as
  `parameters.json` + two long-format CSVs, transcription verified by 60 derived-quantity
  identities and by reproducing the dry-weather IQI exactly. No licence on the source, so it is
  cited, not vendored. The sensor noise file is the one real gap.
- [Settle the sensor noise signal for closed-loop reproduction](w10-bsm1-sensor-noise-signal.md) —
  the Lund reference implementation supplied it, plus the controller offsets and the KLa5
  saturation limit the spec omits. The 2009 ring test came with it: five implementations on the
  same protocol, so the numeric bar is now a **band**, not a column — aggregate indices to 1–2%,
  violation counts unreproducible at 30–95% spread. Distribution stays out of git (academic-use
  licence).
- [Anchor the modelling vocabulary and land the model canon](w6-model-family-canon.md) — the
  vocabulary now rests on Henze Ch. 14, Gujer Ch. 12 and Spriet & Vansteenkiste, recorded in
  `docs/design notes/modelling-vocabulary-anchor.md`. A model family is an **individual**
  (roster of four); the family declares the symbol and carries its unit and composition, the
  per-unit variable points at it. State and parameter are defined over the symbol, not asserted
  per tank. Parameter values sit in three tiers, run > instance > family, resolved in code.
  `wf:hasSubmodel` split into flowsheet and facet edges. Cells deleted — the settler declares a
  count, and its two aspects declare two.
- [Express BSM1's plant in today's vocabulary](w1-bsm1-in-todays-vocabulary.md) — 754 lines of
  plant TTL at `.tasks/wayfinder/assets/w1-bsm1-plant.ttl`, no new terms, ten walls. Devices,
  cell counts and the parameter tiers held; the CBIM matrix absorbs COD→TSS so the ASM1 →
  Takács boundary needs **no** interface conversion. Four walls are one hole — no mixer, no
  splitter, no unaerated reactor, no mixed liquor — and under them the root wall: a merge is a
  **flow-weighted mixing rule**, not a constant coefficient, and a split is the same thing
  reversed. That hole is now [[w12-flowsheet-joins-domain]]. The remaining walls were routed to
  w3, w4, w5, w8, w9 and w11, each of which now names a concrete BSM1 demand.
- [Design the numeric-grounding domain](w3-numeric-grounding-domain.md) — one value node, one
  functional `wf:valueOf` naming its subject (a world quantity or a model symbol), `wf:forSymbol`
  a subproperty and `qudt:quantityValue` the inverse. World-side and model-side numbers are
  **never** the same assertion — both sides keep their own, `wf:representsQuantity` links them,
  nothing forces equality, which is what keeps optimization runs and pre-construction designs
  legal. The graph states a discretization's *shape* and never its contents: count, ordering
  roster, no per-cell values, cell individuals permitted but never load-bearing. Ratio
  quantities got seven substance-qualified units and minted kinds, made checkable by a
  null-dimension kind-identity shape that must never walk `wf:broaderKind` upward. Value
  identity is subject + occasion; an initial condition is a defined class. No new module.
  Two pieces routed to w5; the harness gap became [[w13-shape-regression-harness]].
- [Ground WaterFRAME in real BFO](w14-ground-waterframe-in-real-bfo.md) — `bfo-core.ttl`
  vendored verbatim; every hand-typed stub deleted. Two IDs turned out fictitious —
  `BFO_0000144` and `BFO_0000050`/`051` don't exist in real BFO — retired as native
  `wf:ProcessProfile`/`wf:partOf`/`wf:hasPart` rather than repaired. Incidentally found
  a live `propertyDisjointWith` typo (silently dropped by ROBOT since it shipped) and
  the same naked-stub gap one level down in `RO_0000087`, closed by sub-propertying it
  off the newly-real `BFO_0000196` instead of vendoring RO. Both gates green,
  [[w4-time-and-dynamics-domain]] now unblocked.
- [Design the time-and-dynamics domain](w4-time-and-dynamics-domain.md) — `core/time.ttl`
  landed against real BFO's temporal layer with zero stubs: a time series states its
  shape (resolution, span, reified columns) and never materializes a sample, sensor
  series and model series are told apart by column target and classified with
  `someValuesFrom` only (the OWL-RL harness can't see through `allValuesFrom`), a
  forcing stays a primitive subclass of time series rather than a role. One correction
  to the grilling: a mixed-target series classifies as **both** kinds under
  `someValuesFrom`, not neither — homogeneity is enforced by a SHACL shape, verified by
  mutation, not by the OWL definition. Sensor-to-model provenance rides
  `prov:wasGeneratedBy`/`wasDerivedFrom`, reusing the vendored PROV extract as-is. Nine
  CQs (`cq98`–`cq106`), both gates green. [[w7-simulation-as-activity-domain]] now
  unblocked.
- [Design the simulation-as-activity domain](w7-simulation-as-activity-domain.md) —
  `core/simulation.ttl` landed. A run is a BFO process and a `prov:Activity`, explicitly
  **disjoint** with `sosa:Observation`: the analogy breaks on causation, and the two meet
  at `wf:representsQuantity` without needing subsumption. Identity moves off the run and
  onto `wf:RunConfiguration` — every execution is a distinct process, so the recipe is
  what has an identity, and the run never names a model itself. Retention got its line:
  **the graph holds what one run hands another, files hold what only people and plots
  consume** — a trajectory stays external, a steady-state result is in-graph parameter
  values because BSM1 starts every dynamic run from it. One correction to w4: the
  evaluation window is a temporal part of the **simulated horizon**, not of the run's
  wall-clock interval. Solver selection declared, characterization skipped. No index term
  minted — EQI and OCI turn out not to be compliance's business either. Nine CQs
  (`cq107`–`cq115`), four shapes verified by mutation, both gates green.

- [Design the model-expression domain](w15-model-expression-domain.md) — `core/expression.ttl`
  landed. OntoCAPE's binary AST is adopted as an idea and not as a structure: no
  `Node`/`Leaf`/`RootNode`/`hasParent`, n-ary operands for the commutative operators (the CSTR
  balance's RHS is one node instead of ten nested `+`), and a **symbol is the leaf** — no wrapper
  class, with a literal riding the existing subjectless value-node pattern. `wf:operand` is a
  subproperty of `wf:hasPart`, so the dependency closure materializes and `wf:appliesLaw`'s chain
  reaches into a tree; the standing hazard is that no OWL cardinality may ever go on it. **The
  definiendum is the RDF subject** — no equation entity. The CSTR became a family with five
  generic symbols and one equation, which is how a balance generic over thirteen components stays
  one tree; `wf:TimeDerivative` is its left-hand side and the per-component binding is
  [[w9-executable-binding-domain]]'s hook. `wf:Law` demoted to a classifier *of* expressions.
  Roster closed at sixteen: JD overruled cutting `^` (three triples and three compiler lines is
  an argument to implement, not to defer), which then set the real boundary — cost to
  **integrate**, not to compile. `if` is in by JD's call for an on/off controller, making the
  language two-sorted; the mode-switching cost is answered by requiring a condition to bottom out
  in relationals, so `lhs − rhs` is a root function the compiler derives for free. Hysteresis and
  dwell are marked as [[w8-control-and-actuation-domain]]'s seam at `wf:MathematicalOperator`'s
  conditional. The dimensional check found w3's substance qualification stopped at the *ratio*
  units, so `S_S` and `S_NH` were both `unit:GM-PER-M3` and a check would have accepted either
  where the other belonged; substance-qualified concentration units are minted and substance is
  now a declared ninth axis, verified by mutation — swapping the two fails on substance while the
  QUDT vector stays identical. Ten CQs (`cq116`–`cq125`), six shapes each verified by mutation,
  both gates green.

- [Design the reaction-network domain](w5-reaction-network-domain.md) — `core/reaction.ttl`
  landed. A stoichiometric coefficient is a **sibling** of `wf:CompositionCoefficient`, not a
  reuse: same owner/target/content shape, every slot different, and not a value node at all
  since its content is a tree. What generalises is the content slot — `wf:definedBy`'s range
  widened to `wf:operand`'s union, so composition, stoichiometric and mapping coefficients all
  state an expression, a bare symbol or a literal, which is the fix for the `i_XB` drift
  [[w3-numeric-grounding-domain]] routed here. A row's rate is a **symbol** (ASM1's rho_j), so
  it has a unit and a column becomes dimensionally checkable; `wf:DerivedSymbol` widened to
  *computed rather than solved for or supplied*, with X_TSS the aggregate case. No property
  records what a rate reads — `wf:operand` rides parthood and the closure already is the
  dependency set. `wf:mappingCoefficient` retired onto `wf:definedBy`. `S_N2` became
  `wf:UntrackedSymbol`, a fourth disjoint kind: dropping it misses anoxic COD by 19.7%.
  Continuity runs in `support/continuity.py` at 0.5% of the row's largest term, because the
  published matrix is rounded — the anoxic row closes to 0.033%, all of it ASM1's 2.86 standing
  in for 40/14, and authoring the exact ratio would move the model *away* from every ring-test
  implementation. Three of ASM1's eight rows are in the test ABox by design; the rest is
  authoring. Ten CQs (`cq126`–`cq135`), five shapes verified by mutation, both gates green.
  Incidentally found a fabricated `quantitykind:MassDensityRate` shipped in `core/units.ttl`,
  a vendored QUDT subset that had drifted from the query generating it, and an OWL 2 DL profile
  check that had been failing on 16 axioms — all three repaired.

- [Design the flowsheet-joins domain](w12-flowsheet-joins-domain.md) — `domain/flowsheet.ttl`
  landed, and with it the four walls that were one hole. **A join is a process unit**: a mixer
  bears a hydraulic function and enacts a hydraulic transport process, so it takes ports,
  carries streams and is modelled like anything else — which is what dissolves the root wall,
  because the flow-weighted mixing rule becomes its model's balance, `(Q_a C_a + Q_b C_b) /
  (Q_a + Q_b)`, and every `wf:ModelInterface` stays one port to one port. `wf:VariableMapping`
  is untouched. Joins are **binary at the model and unbounded in the world**: a junction with
  three pipes is one mixer, but a three-way merge is two mixer models in series, exact rather
  than approximate because flow-weighted mixing is associative — so the expression language
  needed no indexed-sum binder. The two splitter families exist because a split is either
  demand-driven (both branches pumped, inlet derived — BSM1's settler underflow) or
  supply-driven (inlet from upstream, one branch set, other the remainder — reactor 5), and
  since symbol typing is a property of the family, that is two families on one device class.
  The flowsheet declares **flows and never fractions**; a ratio is a `wf:Division` over two
  flow symbols for anyone who wants one. Q_int, Q_r and Q_w stop dangling as ordinary
  parameter symbols of those families, valued through the existing three tiers, so
  `wf:declaresSymbol` did not widen. `wf:Bioreactor` split out as the parent of
  `wf:AerationBasin`, with `wf:AnoxicBasin` axiomatized on a new
  `wf:DenitrificationProcess` — anoxia is what the vessel *enacts*, not an absence. The two
  are **disjoint**, JD's call against the grilling: a tank is aerobic or anoxic, and one typed
  as both is a modelling error rather than a plant running simultaneous
  nitrification–denitrification. `wf:MixedLiquor` joins the stream-kind roster. One correction to the
  grilling, JD's: a boundary entity in the plant graph would obstruct simulating a subgroup of
  a plant, which is a design goal — so no boundary class was minted, and `wf:forcesModelPort`
  puts the cut on the **run configuration** instead. The plant graph is boundary-free by
  construction and nothing in it marks a unit as first or last. Ten CQs (`cq136`–`cq145`),
  seven shapes verified by mutation, both gates green. Incidentally narrowed `cq131`, whose
  dangling-coefficient check was written against `wf:definedBy` unscoped and so also caught the
  ordinary case of one symbol standing for another.
  [[w9-executable-binding-domain]] now unblocked.

- [Close the two quiet gates](w16-close-the-quiet-gates.md) — `validate.sh` now runs
  `robot validate-profile --profile DL` after the reasoner, and the two checks are independent:
  the mutation that reinstates the original 16-axiom defect leaves the ontology consistent and
  out of profile at once. **One invocation, not a per-module loop** — ROBOT attributes each
  violation to the module that *declares* the axiom and checks it against that module's own
  imports, so `index.ttl` alone reports a `core/units.ttl` violation even though
  `core/model.ttl` in the same closure declares the property. The loop is also worse: eighteen
  invocations refetch the external imports and earn an HTTP 429 from w3.org, and a gate that
  fails on the network is not a gate. `bridges/sewernet.ttl` gets its own invocation because
  nothing imports it by design. `cq41` gains a fourth pattern for `qudt:hasQuantityKind` —
  QUDT's own predicate, which `core/units.ttl` uses on all 18 native-unit declarations and
  which the other three patterns skip — **scoped to `wf:` subjects**, because unscoped it
  reports 45 unbacked kinds that are all QUDT's own assertions about vendored terms
  (`unit:SEC` alone brings 14, the subset vendors one). Closing the subset under those was
  rejected: it grows the snapshot to serve a guard. Three mutations verified — the missing
  `wf:forConservative` stub, an undeclared property in the orphan bridge, and
  `quantitykind:MassDensityRate` reinstated. One correction to the ticket: the QUDT subset's
  generating query was never missing — `support/qudt-subset.rq` and `build-qudt-subset.sh` are
  both present, and the file is in sync at 50 terms. Both gates green, 144 CQs.

- [Design the control-and-actuation domain](w8-control-and-actuation-domain.md) —
  `domain/control.ttl` landed, and with it w1's WALL 8. **A controller is a device and a model
  family, and its law is an expression tree** — not a rules engine (draft-1, and Katsiri's
  DiHydro), not a block diagram (OntoCAPE), not a device holding a named algorithm and three
  bare gains (the legacy PRD). All three put the control law outside the equations, which
  [[w15-model-expression-domain]] made unnecessary and which BSM1's own spec makes insufficient:
  both loops are PI *with anti-windup and a tracking time constant*, an equation with an
  integrator state rather than a name with three numbers. The integrator is a `wf:StateSymbol`
  with a `wf:TimeDerivative`, so closing the loop **enlarges the plant's state vector by two** —
  exactly what the reference implementation has — and the open-loop and closed-loop BSM1 graphs
  are now structurally different rather than one graph valued twice. Saturation is
  `min(max(u, u_min), u_max)` over two parameter symbols; JD's call that a physical bound and a
  legal one are different things, so `domain/compliance.ttl`'s machinery does not generalize.
  **Signals bind variable to variable** — `wf:readsVariable`/`wf:writesVariable`, both functional
  — rather than through minted signal ports: what a controller reads is internal to another
  model, and a port for it would make a reactor differ between a plant that controls on oxygen
  and one that does not. WEST mints a top-level variable with its own ports; the cost of not
  doing so lands on the builder, which re-resolves an edge from (unit, symbol) after a family
  swap. **No control-loop class** — a loop is the closure of the edges and a loop entity can
  disagree with them, the argument w7 used against a result class — and no controlled- or
  manipulated-variable class either, those being the objects of the two relations. The label a
  person points at is the **controller**, one per loop by construction; a cascade is two.
  Actuation mirrors sensing and stops where sensing stops: `wf:Actuator ≡ sosa:Actuator`,
  `wf:sets` mirroring `sosa:observes`, `wf:ControlFunction` as the third branch of the objective
  axis, and no actuator taxonomy. A controller reaches the unit it acts on **through its
  actuator's `wf:partOf`**, never directly; what a blower sets is an air flow, and kLa is the
  model's parameter for it. `wf:hysteresisBand`, `wf:minimumDwell` and `wf:initiallyHolds` close
  w15's seam on the conditional, with the latch kept as runner state; `wf:executionInterval` is
  optional and absent means continuous, so BSM1 pays nothing. Source preference is
  `wf:supplyRank` on the **stream** — a fact about the plumbing, true whether a run realizes it
  as a blend or as a valve — authored once and compiled into the selection tree, JD having
  pushed back on deriving it from arithmetic alone. One thing the ticket could not have:
  a controller gain's dimension is what is set over what is read, QUDT has **no kind at that
  dimension**, and minting one would strand it against `cq41`/`cq55` — so a gain is quoted
  against a reference-error symbol, which also means a family fixes its signal units and BSM1's
  two loops are two families. Fourteen CQs (`cq147`–`cq160`), five shapes verified by mutation,
  both gates green, 158 CQs. Two tickets raised: [[w17-buffered-storage-domain]] and
  [[w18-named-situations]].

- [Design the executable-binding domain](w9-executable-binding-domain.md) — the ticket's premise
  had moved: with algebra and stoichiometry in the graph, the eighteen-operator roster expresses
  everything BSM1 needs, so **the solver is the only thing a name resolves to in code**. A solver
  is the method and a `wf:SolverProvider` is a deployment of one at a `wf:locator` with a version
  — the type/token split that makes the eventual HTTP surface a substitution rather than a
  reshape, and that finally gives the version a home, since a **run** records the provider it
  resolved to on `prov:used` while its configuration names only the method. One capability is
  declared, event detection, because a conditional stepped over by a fixed-step integrator is the
  only mismatch that is silent; the rest of w7's solver characterization stays unbuilt. The audit
  found what the roster could *not* say: **Takács' layer balance reads its neighbours**, and w1's
  unstated `wf:cellCount 10` was hiding it. Binding the settler to Python was rejected — it puts
  the escape hatch where tier 1 and tier 2 are most sensitive — as were ten authored trees and
  ten real units. What landed is `wf:PreviousCell`/`wf:NextCell` plus a **partition** of the
  control volumes: first/interior/last, refined into before-feed/feed/after-feed where a feed is
  declared, because bulk flow runs one way above it and the other below. Disjoint and exhaustive,
  so no precedence rule exists to get wrong; absent means every volume, so the CSTR pays nothing.
  Index arithmetic was the alternative and would have made the language integer-sorted one ticket
  after w15 made it boolean-sorted. A **recycle stays derived, never declared** — the third use of
  w7's argument that an entity restating the closure of the edges can disagree with it — so the
  tear is code's and w7's DAE flag stays unbuilt. Interpolation between forcing samples is a
  property of the **time series**, tier 0 being an integral over exactly that signal. No new
  module: four extended, and the boundary of what the graph does not declare is `core/simulation.ttl`
  §7. The manifest is a hand-authored fixture, so the demand-against-supply queries are proved
  before a registry exists to generate one. Ten CQs (`cq161`–`cq170`), six shapes verified by
  mutation, both detection CQs verified by mutating the fixture the other way, and the neighbour
  rule added to `dimcheck.py` verified by removing it. One correction to my own work, caught by
  mutation: the first-region shape did not walk `wf:definedBy` and so never descended from a
  derivative into its tree. Both gates green, 168 CQs.
  [[w19-pipeline-stage-contracts]] graduates from the fog.

- [Design the pipeline's stages and what each hands the next](w19-pipeline-stage-contracts.md) —
  **four stages, three intermediates**: `extract` → Extract → `build` → System → `run` →
  Trajectory → `record`, with a `check` between the first two that the ticket had not named.
  The seam that fixes the count is that **`extract` and `record` are translations and only
  `build` and `run` decide anything** — every item on `core/simulation.ttl` §7's list of what
  the graph does not declare falls in one of those two, so §7 is their job description rather
  than a list of caveats. The graph is read once and never after; `run` is a pure function, which
  is what makes "the pipeline reads the graph correctly" testable at all. **No tear was built**,
  and the reason is not that BSM1 lacks a loop but that the vocabulary cannot express one: a
  tank's outlet composition *is* a state, so the integrator cuts the composition cycle, and w12's
  flows-and-never-fractions stops the flow cycle. A hand-authored tree can still make one, so the
  topological sort — which is the detector, free — stops and prints it. No steady-state stage
  either: BSM1's own protocol makes steady state a run with constant forcing and a 100-day
  horizon. Hybrid integration is refused rather than built, back in scope directly after BSM1.
  `check` exists because neither gate asks whether a *particular plant graph says enough to
  build from*, and most of what it asks is run-relative and so cannot be a SHACL shape; blocking
  findings are exactly those absences that would otherwise be an exception inside `build`.
  Expression trees compile to plain closures — no sympy, nothing needing a symbolic Jacobian once
  the algebraic solves are gone — keeping both a per-symbol closure and the assembled whole-vector
  function, because tracing a wrong number back to a triple is where tier 1's time goes. The
  registry never generates ontology content: the pipeline emits its provider roster as Turtle and
  it is merged in before `extract`. Contracts at `docs/simulation-pipeline.md` in the superproject.
  Landed here: `ontology/examples/minimal-plant.ttl` — aeration tank, three-volume tank in series,
  point settler, recycle, PI controller, nine states — authored with **no new class or property**,
  which is the first evidence that the declared surface really is closed. JD's point settler is
  the fixture's sharpest part: the only unit with no state, without which the dependency sort is
  a no-op. Six CQs (`cq171`–`cq176`), each verified by mutation, one of which caught `cq172`
  counting balances instead of distinct regions. `cq138` and `cq152` had to be scoped — unscoped
  `rows == N` counts break the moment a second plant shares the flat namespace. Both gates green,
  174 CQs. Four tickets raised: [[w20-ci-and-submodule-staleness]], [[w21-build-the-pipeline]],
  [[w22-bsm1-plant-in-current-vocabulary]], [[w23-per-model-run-tier-values]] — the last being a
  gap this ticket found: a run configuration reaches exactly one parameter set and a value names
  only its symbol, so BSM1's five reactors cannot be given five different steady states.

- [Build the pipeline, and run the minimal plant end to end](w21-build-the-pipeline.md) —
  `waterframe/` in the superproject: one module per stage, and the minimal plant integrates its
  nine states with the loop holding biomass on setpoint and the influent file driving a fortnight.
  Two steps the contract did not have. **Component expansion is a fifth build step**, JD's call —
  every family is generic in the transported component and the plant carries two, and what makes
  it a step rather than a guess is that both the roster and the test come out of the graph:
  [[w15-model-expression-domain]]'s substance axis, minted to catch a dimensional error, is what
  tells a generic concentration from a particular one. Beside it the **aspect binding** — a
  biokinetic aspect supplies the stoichiometry-weighted sum of its rates per component, and the
  hydraulic aspect consumes it at the symbol carrying the matching generic rate unit, which is also
  where the two aspects' states are identified. Both are now on `core/simulation.ttl` §7. **Wiring
  is ports pointing at ports**, JD's call against an interface per stream: `wf:portModeledBy` was
  already there and unused, so a stream's model-side edge is derived rather than restated — the
  fourth use of the argument against an entity that can disagree with the closure of the edges —
  and a `wf:ModelInterface` is authored only where the conversion is not the identity, which the
  minimal plant needs nowhere. **Absent and zero are told apart by a policy**, JD's call: an
  unsupplied component is a warning entering at zero by default and blocking under `strict`, so a
  graph need not carry a column of zeros for every component a stream lacks. The fixture could not
  be read in four ways, three of them found by `check` on its first outing: no model-side wiring at
  all, the controller's signals hung off the device rather than its variables (which
  `wf:readsVariable`'s own domain forbids and `cq147` was silently missing), `wf:CSTR_Q` typed as a
  state with no balance, and a steady-state configuration with no influent — now a constant one
  held for a hundred days, which is what the contract says a steady state is.
  `wf:ForcingCompletenessShape` widened: a column names the component it carries, and which
  components a run leaves unsupplied moved to `check`, where run-relative questions belong.
  `wf:lsoda` minted beside cvode and rk4, scipy added, and the pipeline emits its own provider
  roster as Turtle, merged before `extract` and held to the same shapes by a test; `run` imports
  what the locator names, so the locator is load-bearing. **The two-run chain does not round-trip**
  — `record` writes nine states into the one parameter set the graph allows and reading it back
  collapses three volumes into one number, which is [[w23-per-model-run-tier-values]] firing on
  both halves at once, so per-model and per-cell are one gap. Fifteen tests, a golden Extract
  fixture, both gates green, 174 CQs.

- [A run cannot give two models of one family different values](w23-per-model-run-tier-values.md)
  — **a number now carries three coordinates beyond its symbol**, and a run reaches a
  parameter set per model. `wf:configuredParameterSet` lost its functionality, which was a
  one-word deletion the rest of the stack had already assumed: the extractor read the edge
  as many-valued, `cq85`'s union already keyed run-tier precedence on `wf:parameterSetFor`,
  and `wf:producesParameterSet` was never functional, so the two directions come back into
  symmetry rather than out of it. Per-model and per-cell turned out to be **two gaps**,
  against what w21 reported — the model coordinate existed and was unreachable, the cell
  coordinate did not exist — and `wf:forCellOrdinal` closes the second without reopening
  [[w3-numeric-grounding-domain]], because `wf:feedCellOrdinal` already names a volume by
  ordinal: the ban is on expressions naming a cell, not on the graph stating one. Absent
  means every volume, so a lumped model pays nothing. JD overruled deferring the third
  coordinate, so `wf:forComponent` widened from stoichiometric coefficients to value nodes
  — a domain union, not a second property — for the hydraulic model with a state and no
  biokinetic aspect to canonicalise onto, which BSM1 never has. **A set may still serve
  several models, for settings only**, JD's call: a growth rate is one number and five
  copies drift, a state is never shared, and a shape refuses the mixture. What falls out is
  **narrower beats broader** inside the run tier — coordinate first, then reach — the tier
  rule one level down rather than a new one, with an equal-reach disagreement a `check`
  finding because nothing ranks it. No name for the plant's settled condition: the fifth
  use of the argument against an entity that restates the closure of the edges. None of
  `cq85`, `cq91`, `cq92` or `cq96` had to change, because each was already written over the
  coordinate rather than over the single-set shape. **The handoff round-trips**, which is
  what w21 could not do, verified by mutating both halves. One real bug on the way: `build`
  read every run-tier set in the graph rather than the ones the configuration names, which
  is harmless until a second run is recorded and then mixes two runs' states. Incidentally
  found a settler aspect with four control volumes and no cell ordering, and the minimal
  plant carrying its cell count on one aspect of two. Eight CQs (`cq177`–`cq184`), five
  shape branches verified by mutation, both gates green, 182 CQs, seventeen pipeline tests.
  The superproject's submodule pointer still lags — [[w20-ci-and-submodule-staleness]].
  [[w22-bsm1-plant-in-current-vocabulary]] now unblocked.

- [Complete ASM1's eight-row matrix](w24-asm1-full-matrix.md) — all eight rows authored, 22
  conservative columns balanced and none unbalanced: nitrogen and charge close exactly, the two
  approximate COD columns close to 0.03%, which is the precision the published 2.86 and 4.57
  carry against the exact 40/14 and 64/14. Split out of
  [[w22-bsm1-plant-in-current-vocabulary]], because a reaction matrix is family content and the
  plant only reads it. **Alkalinity is a charge-scale state**, moles of charge per cubic metre
  with a composition of −1, the way S_O is carried on the negative COD scale — so every
  alkalinity cell is a nitrogen coefficient times 1/14 mol CHG/g N and the charge column closes
  by construction rather than by transcription. Four units and four kinds minted, including the
  nitrogen-basis conversion rate the map's fog had been waiting on ammonification for. Two
  shipped checks were wrong and are corrected: **`cq55` cannot demand a QUDT ancestor** for a
  kind at a dimension QUDT 3.1.4 carries no term for (L³M⁻¹T⁻¹, the ammonification rate
  constant), so the rule now binds where QUDT has something to name; and **`cq27` held every
  interface to a balance over every conservative**, vacuous while nothing carried a solids
  coefficient and false the moment something did — solubilising particulate COD destroys
  suspended solids while conserving every element in them, so the check is scoped to reaction
  conservatives like `support/continuity.py` already was. Five CQs added, five corrected; 187
  CQs, both gates green. Raised [[w25-takacs-settler-design]] on the way past:
  [[w22-bsm1-plant-in-current-vocabulary]] reads as authoring throughout, but its settler is a
  domain nobody has designed — the layer balances have no bulk flow, no feed term and no flux
  limiter, the three interior regions share one right-hand side, and nothing says how ten layers
  of solubles ride through or how eight particulate concentrations come back out of one solids
  number. w22 is unclaimed again and blocked on it.
- [The settler declares a settling velocity, not a settler](w25-takacs-settler-design.md) —
  Takács is now **generic in the transported component**, like the CSTR: one balance carries every
  component through the layers, the velocity reads a derived aggregate of the family's state
  against a floor that is `f_ns` times the **feed's** solids, and how fast a component rides that
  velocity is one dimensionless settleability per component — a mobility, not a mass fraction, so
  a soluble carries zero and its settling term vanishes by arithmetic. That deletes both the
  second soluble family and the rule that would have had to reconstruct eight particulates from
  one solids number. The limiter is **two flux symbols and not one**: `wf:definedBy` is
  functional, so a flux that changes definition across the feed partition cannot be one symbol —
  thickening takes the minimum against the volume below unconditionally, clarification passes the
  volume's own flux when the one below is at or under `X_t`. Each of the five regional balances
  names which flux it releases and which it receives, and the feed volume is the seam. Bulk flow
  derives from the family's own `Q_f`, `Q_u` and `A`, and is the *only* thing the partition
  changes — gravity carries solids the same way in every region. Three corrections came out of
  it: **`wf:aggregatesConservative` totals state symbols only**, or a generic family counts the
  feed's solids into the volume's own; the **neighbour shapes walked through `wf:definedBy`**, so
  the first balance to read a neighbour's derived quantity tripped them — under `next(S)` the
  definition is evaluated one volume over and belongs to that volume's frame, so the walk crosses
  `wf:definedBy` once and never again; and **five of the ten per-cell initial conditions were
  fabricated**, now each component's share of the published profile. Decision 9 was withdrawn
  against the reference implementation — the array runs surface to floor, the existing
  depth-downward ordering fits, the feed sits at ordinal 5. Seven CQs added, each mutation-tested;
  194 CQs, both gates green. [[w22-bsm1-plant-in-current-vocabulary]] unblocked.

- [Author BSM1's plant in the vocabulary the ontology now has](w22-bsm1-plant-in-current-vocabulary.md) —
  The plant is `ontology/examples/bsm1-plant.ttl`: ten units, eleven streams, two flowsheet models,
  four influent files, the eight configurations of the protocol, with the two published steady
  states in `bsm1-initial-state.ttl` beside it. It is **one graph valued two ways** — closed loop is
  open loop plus two controller submodels — and the two handles sit at the **run tier on the
  open-loop configurations only**, because a constant at the instance tier is one the controller has
  to fight. Six decisions: an aerated basin's organics-removal function is realized in *two*
  processes so `wf:enacts` reaches the gas-liquid one the SHACL aeration rule looks for, and no
  gas-transfer function class was minted; a model variable is minted only where a port or a
  controller points at one, four per reactor rather than twenty-two; both controller offsets are
  integrator initial conditions, which is the same trajectory as an offset term the law does not
  have; the settler's ten layers are the published solids profile split in reactor 5's proportions,
  checked against the published overflow and underflow to 1e-4 g/m3; ordinals run surface-down per
  w25, not the benchmark's numbering; and the fictional aeration switch moved off reactor 3 onto a
  tank of its own, since BSM1 has exactly two controllers. BSM1's plant content left the test
  ABoxes, which now hold only the families they test. Seven CQs added, three moved with the content;
  201 CQs, both gates green. Raised [[w26-run-the-bsm1-plant]]: the pipeline runs the minimal plant,
  and nothing has yet tried to put this one through it.

- [Run the BSM1 plant through the pipeline](w26-run-the-bsm1-plant.md) —
  **Tier 1 is not met: the protocol's 100-day run does not finish in usable time.** What is
  established is that the plant's **fixed point** — the root of the right-hand side, the same point
  the run converges to, reached in four seconds — matches the published steady state to **0.004%**
  across the 145 values the benchmark publishes: thirteen states in each of five reactors, solids in
  all ten settler layers, both settler outlets, and every flow. That is evidence the algebra is
  right, not the benchmark's test, which names a run. Nine things `build` could not yet do, every one found by running: a **feed ordinal**
  refines the interior into before/at/after; the **substance axis** separates a component from a
  family's generic transported state, so the roster is thirteen and not fourteen; a unit binds
  **every** aspect rather than two; `wf:filledByCoefficient` fills a generic row per component;
  an unfed symbol nothing reaches is a warning and one a balance reaches is an error; a
  **demand-driven** join pushes its inlet upstream; `wf:drawsFromCellRegion` decides which end an
  outlet draws from — ignoring it drew the effluent off the floor, silently; a conservative
  aggregate totals the composition matrix and genericity travels the algebra to reach it; and a
  balance sums **every** reacting aspect, which is what was keeping oxygen transfer out of the
  oxygen balance and the aerated tanks anoxic. One gap was in the plant: the oxygen loop sensed the
  transfer model's generic concentration, which names no component, and now reads reactor 5's
  `wf:ASM1_S_O`. Both loops are a test — `tests/test_bsm1.py` against
  `ontology/data/bsm1/steady_state.csv` — and `BSM1_PLANT` names the plant's files beside the
  minimal one — a regression test on the algebra, not the protocol. Tier 1 itself passes to
  [[w27-reach-tier-1-by-the-protocols-own-run]], which carries the unmet bar as well as the speed
  that blocks it; [[w28-author-bsm1-dynamic-runs]] holds the missing run individual, horizon and
  evaluation window every dynamic tier needs.

- [Reach tier 1 by the protocol's own run](w27-reach-tier-1-by-the-protocols-own-run.md) —
  **Tier 1 is met, the benchmark's way.** `run` over both steady configurations, 100 simulated days
  of constant input from the benchmark's initial state, matches every one of the 110 published
  values on both loops: worst deviation **0.0040%** open-loop and 0.0036% closed-loop against a 1%
  gate. Open loop takes 32 seconds and closed loop 10, where the run took hours. Two changes did it,
  and they are separable. **The algebra evaluates over a flat array** — every slot at a fixed
  position, states then constants then derived slots in computation order, each leaf closure
  reading its operands by position instead of hashing a `Slot` into a dict — which took one
  right-hand side from 1.01 ms to 0.293 ms, **3.4x**. **The solver is handed the sparsity pattern,
  computed from the algebra rather than probed**: the read graph carried down in computation order
  and projected onto the state vector. It declares 3080 nonzeros where the true Jacobian has 1087
  — deliberately a superset, since both branches of a conditional count — and colours into **29
  groups against 195 columns**, so a day at rtol 1e-6 costs 13 905 right-hand-side calls under BDF
  where LSODA needs 148 698, 4.7 seconds against 44.8. This is what the switch to `wf:bdf` was for:
  SciPy's LSODA wrapper takes a bandwidth, and the plant's two recycles make its half-bandwidth 182
  of 195. `System` traded `order`/`closures`/`derivatives`/`constants` for
  `index`/`template`/`steps`/`derivative_steps`/`sparsity`; `environment` still returns the
  slot-keyed instant, computed through the array. `run` also draws a progress bar with an ETA when
  stderr is a terminal. The declared tolerances, 1e-8 and 1e-10, cost 3.6x on the first simulated
  day and buy nothing the 1% bar needs — left alone, worth revisiting under a dynamic horizon.

- [Author BSM1's dynamic runs](w28-author-bsm1-dynamic-runs.md) — **the horizon is the
  configuration's, and a forcing file's span never implied it.** A file's span is a fact about the
  file: a run may cover less of one than it holds or hold a constant one for a hundred days, and
  the tell was that every constant-influent CSV in the repo is two rows whose second exists only
  to make `build` infer the right number. The inference is deleted, `wf:hasSimulatedHorizon` is
  the only source, and its absence is a blocking `check` finding. The ticket's premise was wrong
  in one way: **a run individual was never the missing thing** — both properties sit on the
  *configuration*, so neither needs a run to exist, and `record` mints the run when one actually
  happens. The eight configurations now carry the protocol, 100 days for the two stabilisation
  runs and 14 for the six weather ones, evaluated over days 7 to 14. The stabilisation
  configurations declare **no window**, which is the substantive half: a window is the stretch
  results are reported *over*, and a stabilisation run reports the state it *ends at*. That
  retired `wf:DynamicRunIsBoundedShape` rather than moving it — it demanded a window of every
  dynamic run, and a run with constant forcing is one — for
  `wf:RunConfigurationIsBoundedShape`, which also fires on the plant file itself where the old
  shape could only ever reach a test ABox. An interval states its length with `wf:hasSpan`, whose
  domain widened to a union rather than minting a property, since BFO's own layer has nothing for
  an interval's length and the offsets say where one *sits*; `cq207` guards the union, because
  under the bare domain every horizon came back entailed as a time series. QUDT's
  `qudt:conversionMultiplier` puts fifteen minutes and a hundred days on one scale, so both are
  authored in the unit their source used — the pipeline's first unit conversion, and the time
  base it assumes is now on `core/simulation.ttl` §7's closed list. `wf:hasOutputStep` stopped
  being extracted and read by nothing. Two things found by running: the weather influent files
  are **tab-separated** and `Forcing` parsed only commas, so no weather run could be built at all;
  and with that fixed `check` clears **all eight** configurations, where the test had covered only
  the two. Four CQs (`cq204`–`cq207`), each mutation-tested, 205 CQs, both gates green, 39
  pipeline tests. Two tickets raised: [[w29-run-the-protocols-weather-runs]] and
  [[w30-where-a-performance-index-lives]].

- [Where a performance index lives](w30-where-a-performance-index-lives.md) — **an index is a
  published recipe, and a plant supplies its symbols by binding them.** Not a symbol, because
  `wf:SymbolDeclaration` names a quantity *of a model family* and an influent quality index —
  an aggregate over a forcing, no model involved — would need one minted to hold it. So
  `wf:PerformanceIndex` is an information content entity stating two halves: an **integrand**,
  an expression tree over w15's existing nineteen operators, and a **statistic** sitting outside
  the tree, so the expression language gains no operator and no sort. Seven statistics, each
  declaring what it does to the integrand's *unit*, which is what lets `dimcheck` check an index
  end to end instead of stopping at the tree. An index **never states its subject**: which plant
  an EQI is of is walked — binding to variable to model to unit — the same refusal w7, w8 and w9
  each made against a stated one. The window is the **run configuration's**, so one EQI serves
  all six weather runs and, later, a calendar month for a permit. Aeration energy binds `V` and
  `kLa` five times over, which is what tells five tanks apart without the tree knowing they
  exist. **One deviation from the design settled in the ticket:** it refused composition of
  indices on the linearity of time-averaging, and that is arithmetically right but structurally
  impossible — an operating cost sums per-tank energies against per-plant sludge and carbon, and
  one integrand over one binding cannot hold both multiplicities. `wf:CompositeIndex` was minted;
  the refusal survives where it was aimed, since no index's *tree* may reference another index's
  value (`cq217`) and a composite of composites is refused (`cq216`). Pollution unit joined w15's
  substance axis, so EQI's weights are substance conversions and one authored with `B_NKj` on a
  COD concentration fails the check rather than returning a plausible number. `evaluate` is a
  sixth pipeline stage reading the file `record` wrote — an expensive integration is durable
  before anything can throw, and Q8's sampling rule means the aggregation's input *is* that file.
  The unit conversion is walked, not stated: EQI's integrand computes g PU/d and is read in
  kg PU/d, mixing energy computes kilowatts and is read in kW⋅h/d, and branches of a sum or a
  conditional that disagree on scale are refused — which forced `unit:KiloW` into the vendored
  QUDT subset. Two shipped bugs surfaced: a **held forcing read one sample late for the whole
  run**, because a time from `numpy.arange` is not bit-identical to the same time parsed from the
  file, and a **composition coefficient that was algebra silently read as zero**, which no row
  had been until Kjeldahl nitrogen and biodegradable COD arrived. With the first fixed, the
  indices the influent alone fixes — mean flow, influent quality — match the published table to
  seven figures, and aeration, pumping and mixing energy to five; the effluent averages sit
  1–7% off because the protocol reaches its dynamic cycle by running fourteen days of dry weather
  *before* the fourteen it scores, which is [[w29-run-the-protocols-weather-runs]]'s to chain.
  Thirteen CQs (`cq208`–`cq220`), each mutation-verified, 204 sound, both gates green, 44
  pipeline tests. Raised [[w31-reference-individuals-as-modules]]: the category this settled —
  published reference individuals inside modules — is what the model families in
  `ontology/tests/` are in the wrong place for.

- [Run the protocol's weather runs](w29-run-the-protocols-weather-runs.md) — **a protocol is a
  chain declared between configurations, not between runs.** A configuration cannot name a
  parameter set no run has produced yet, so `wf:continuesFrom` points a leg at the configuration
  whose run leaves the state it starts at, and `extract` resolves it the other way round —
  predecessor, runs recorded of it, sets those runs produced. No sequence entity was minted; one
  restating the closure of the edges could disagree with it, the refusal w7, w8 and w9 each made.
  A predecessor run zero or several times blocks, since nothing ranks two runs of one
  configuration, and while a leg waits on one `check` reports that instead of the 195 missing
  initial conditions it causes. BSM1 is now ten configurations, five per loop, and the three
  weather files branch off one warm-up. **Cost:** fourteen forced days are twenty times a hundred
  constant ones — 375 s against 32 s — and the five-leg open-loop chain is 1554 s; the zero-order
  hold is not the driver (identical evaluation count with `max_step` capped at one interval, 3%
  saved by segmenting on the breakpoints) and the declared tolerances cost half the time for a
  0.018% state deviation, measured and left unspent. **Tier 3 passes** — all nine percentiles
  within 7% against a 25% bar. **Tier 2 does not**, 29/99 inside the band, and the two faults
  under it are separate: rain and storm are the influent files, whose `Si` and `Salk` columns are
  never diluted while every other component scales by the flow ratio, which accounts for the
  effluent COD and IQI misses exactly; dry weather needs no dilution and still runs solids low by
  3–5% with every aggregate that reads them low with it, a dynamic error over a steady state
  already met to 1%. Both graduated as [[w32-close-tier-2-on-the-open-loop]].

- [Close tier 2 on the open loop](w32-close-tier-2-on-the-open-loop.md) — **both faults were
  one fault: the benchmark's effluent averages are flow-weighted, and reading them as time
  averages is what made the influent files look wrong and dry weather look biased.** The Lund
  implementation's own `raininfluent.ascii`/`storminfluent.ascii` dilute `S_I` per row by
  exactly `30·Q_dry(t)/Q_w(t)`, and `S_ALK` is a constant 7 in all three weathers by
  `convert.m`'s own hand, so the vendored files' undiluted alkalinity was never a fault.
  Recomputing the column from the `Q` columns already in git reproduces the official one to
  4e-8. w29's objection — that a per-row column time-averages to 25.5, not 22.84 — dissolves
  the same way: its *flow-weighted* mean over the scored window is 22.874. `core/evaluation.ttl`
  gained `wf:hasWeight` and `wf:WeightedTimeAverage`, an eighth statistic whose weight is read
  through the index's own bindings and whose unit cancels; the eighteen mean concentrations
  weigh by the flow, and mean flow, the quality indices and the loads stay plain averages.
  **42 of 99, from 29.** Effluent S_I and COD land in band for all three weathers and IQI is
  exact for all three. What is left is one signature that grows with the weather — S_NH −6.5
  to −10.8%, X_BA +2.5 to +5.4% — raised as [[w33-why-the-plant-over-nitrifies]]; and the
  three sludge indices, which omit the change in solids inventory the reference adds to the
  wasted load, raised as [[w34-sludge-production-reads-the-windows-ends]].

- [Run the protocol's closed-loop legs](w35-run-the-protocols-closed-loop-legs.md) — **41 of 99
  against the ring test's ideal-sensor column, where the open loop scores 42, and the controllers
  cost nothing**: five legs in 1537 s against 1554 s. The ring test reports the closed loop twice,
  ideal sensors and noisy, and a plant with nothing between the tank and the controller runs the
  ideal column. Mean effluent oxygen lands within 0.02% everywhere, so the loop holds — and the
  nitrogen signature is unmoved from the open loop's, S_NH −6.1 to −11.7% with X_BA +1.6 to +4.3%.
  Two loops supplying oxygen by different means over-oxidise ammonia by the same amount, which
  says [[w33-why-the-plant-over-nitrifies]]'s fault is not the oxygen the tank is given. All
  sixteen controller indices evaluate; every error statistic comes out below the published Matlab
  column by 3–61%, the direction ideal sensors predict against a noisy reference, and both
  manipulated-variable means land within 3.5%. One is a definition fault rather than a sensor
  one: the benchmark's "standard deviation of MV" is the spread of the variable's *increments*,
  raised as [[w37-the-manipulated-variables-statistics-are-over-its-increments]]. The sludge trio
  repeats [[w34-sludge-production-reads-the-windows-ends]]'s signature. `check` cleared all five
  legs untouched; the ring-test reader had been ignoring the `sensors` column, which is harmless
  while only the open loop runs and ambiguous the moment a closed-loop metric appears twice.

- [Why the plant over-nitrifies](w33-why-the-plant-over-nitrifies.md) — **answered, and the open
  loop is at 79 of 99, from 41**. A numpy transcription of `asm1.c` and `settler1dv4.c` that
  reproduces the published steady state scores 22/23 where ours scored 7/23, and differencing the
  two right-hand sides on recorded states put the whole disagreement in one rule: BSM1's settler
  rebuilds every particulate at its outlets from the feed's composition scaled by the layer's
  share of the feed's solids, while ours reported what the layer held. Not a defect on either
  side — BSM1's settler conserves only total solids and cannot carry composition into the
  blanket; ours conserved every component and did, and under the diurnal cycle a 0.1% bias in a
  return stream carrying four times the influent flow integrates over a nine-day sludge age. The
  module is now the total-solids model it is named after: `X_TSS` is the suspension state, `C`
  stands for what is in solution, and an outlet's composition is derived. 195 states become 145.
  `wf:lumpedByCoefficient` is the one new predicate — a state symbol names the coefficient whose
  non-zero value marks a component it carries no state for — and the numbers it does not fix are
  [[w34-sludge-production-reads-the-windows-ends]]'s three, which carry every remaining miss.

- [Sludge production reads the window's ends](w34-sludge-production-reads-the-windows-ends.md) —
  **answered, and the open loop is at 89 of 99, from 79**. A production is a balance over the
  window, and the vocabulary states it as one without a second reduction mechanism beside
  `wf:AggregationStatistic`: that class already reduces windows it does not read every sample
  of — a maximum reads one, a sample-to-sample change reads pairs — so an endpoint difference
  bends nothing. `wf:WindowChange` and `wf:MeanRateOfChange` are minted because the benchmark
  publishes the production both as a mass and as a rate, and the three published productions
  become composites of a wasted-load term and an inventory term over `C_TSS · V`, at unit
  weight, on the machinery the operating cost already uses. Two observables the plant could
  not reach: four of the five reactors had no MLSS — `wf:ASM1_X_TSS` existed and was hung on
  nothing — and a Takács layer had no volume, `A` and `z` both being parameters whose product
  the law used and nothing named. Fifteen volumes now carry the inventory, each read twice off
  one pair of symbol bindings. All four sludge indices land in band in all three weathers,
  within 0.1% of Matlab; the storm `SolidsDisposedOf` miss is a ring-test artifact, its band
  drawn from four implementations where the identical per-day figure's is drawn from five.
  Closed loop re-run on the current settler at the same time: **83 of 99, from a stale 41**,
  refreshing [[w35-run-the-protocols-closed-loop-legs]]. 231 CQs, both gates green.

- [The scored count is not the tiered bar](w38-the-scored-count-is-not-the-tiered-bar.md) —
  `scripts/bsm1_protocol`'s `report()` now applies each metric's own tier's rule instead of one
  band-membership check for all: tier 2 passes inside the ring-test band (3% of Matlab where no
  band exists, unexercised today), tier 3 passes within 25% of Matlab regardless of band. The
  uniform `<n>/33 inside the ring-test band` line is gone, replaced by `<n>/30 tier-2, <n>/3
  tier-3`. JD's call: `report_controller` gates only the two manipulated-variable means at 3% —
  the fourteen indices confounded by the ideal-vs-noisy sensor comparison or by
  [[w37-the-manipulated-variables-statistics-are-over-its-increments]]'s open definition stay
  reported with a reason, not gated on a placeholder tolerance. `tests/test_bsm1.py` carried the
  same tier-blind assertion and got the matching fix. Verification surfaced the WaterFRAME
  submodule sitting nine commits stale — already [[w20-ci-and-submodule-staleness]], not new —
  and, once run against the real checkout, confirmed the fix: all three tier-3 percentiles now
  read `yes`, the sole open-loop dry-weather miss left is a genuine tier-2 one
  (`wf:MeanConcentration_X_P`), which is exactly [[w39-the-last-sub-percent-of-tier-two]]'s to
  chase. [[w39-the-last-sub-percent-of-tier-two]] now unblocked.

- [The benchmark's sensors and actuators](w36-the-benchmarks-sensors-and-actuators.md), first
  pass — the plant grows a world side. A quantity measurable without a model is a quality of the
  thing that has it (`wf:hasMagnitude` in `core/process.ttl`, the qualities themselves in the
  module owning the bearer); a quantity that exists because the equations do stays the model's.
  BSM1's five reactor volumes, the settler's area and the instruments' response times, ranges,
  precisions and capacities moved onto the devices, and six parameter values were deleted rather
  than mirrored — the parameters reach them by `wf:representsQuantity`. Three lag-chain families,
  a forcing that may enter a model at one variable, and
  `wf:bsm1_closedLoopOnInstruments_model` as a third flowsheet: an ideal instrument is a run's
  choice of flowsheet, not a setting on a controller, so the probes stay declared either way.
  One writer per parameter became one writer per flowsheet. CQs 232–238, both gates green but
  for `cq216`, red at HEAD before this. **Not settled:** the noisy column is not scored — the
  noise forcings, an index that scores the true error rather than the measured one, and a
  pipeline that follows `wf:representsQuantity` are all still owed.

- [The last sub-percent of tier two](w39-the-last-sub-percent-of-tier-two.md) — **a bias, not an
  integrator difference, and the chase is declined.** The open loop scores 84/90 tier-2, 9/9
  tier-3 (93/99); rain is clean, dry misses only `wf:MeanConcentration_X_P` at −0.10%, and the
  other five misses are all storm, all 0.23–0.25% low but for `wf:SolidsDisposedOf` at +0.10%
  high. Four independent particulate species biased the same way by the same amount is not what a
  different integrator produces; effluent low against waste high is the settler's split rather
  than the mass; and X_P missing at −0.10% dry and −0.24% storm scales the effect with hydraulic
  load. Consistent with the Takács discretisation under storm's overflow rate. Closing it would
  mean tuning that discretisation until the numbers sit where the ring test's participants sat —
  fitting to the benchmark, not modelling it — and it yields no term. The six stay reported, not
  gated, on the argument the map already made for tier 4.

- [The manipulated variable's statistics are taken over its increments](w37-the-manipulated-variables-statistics-are-over-its-increments.md)
  — **a statistic reduces a signal, so a statistic of how the signal changes names the
  derivation beside it.** `wf:hasSampleTransform`, outside the tree, which is w30's argument for
  keeping the statistic out of it applied one level down. The shape has **two axes** — a change
  read as a difference or per unit of the time it spans, and signed, absolute or positive-part —
  and that is what makes it answer more than the ticket asked. Four transforms, each declaring
  what it does to time the way a statistic declares what it does to the integrand's unit, and the
  two exponents compose so `dimcheck` carries through the aggregation instead of stopping at it.
  **The statistic roster shrinks from ten to eight**: `std(delta u)` is
  `StandardDeviation ∘ AbsoluteIncrement`, `max delta` is `WindowMaximum ∘ SignedIncrement`
  (retiring `wf:MaximumSampleChange`, its sign convention fixed by construction rather than
  patched), a stock's change is `TimeIntegral ∘ SignedRate` since `Σ Δt·(Δu/Δt) = u_n − u_1`, and
  the rate it changed at is `TimeAverage ∘ SignedRate` — so
  [[w34-sludge-production-reads-the-windows-ends]]'s pair is **subsumed rather than split**, its
  differing units now derived from the composition instead of asserted, and numerically inert
  (the open-loop dry protocol returns bit-identical values). `wf:WindowRange` is the one new
  statistic: max less min reads two samples of the whole window, so it is a reduction and not a
  per-sample map, and it states the two published `max_variation` figures no index had. A change
  belongs to an **interval and not an instant** — n samples yield n − 1 changes, each carried by
  the gap it spans — which is what reproduces `perf_controller.m` line for line rather than one
  sample off. JD overruled deferring the count of limit crossings to the fog, and that is what
  produced the second axis: `perf_plant.m` counts maximal runs of violating samples, so a count
  is `TimeIntegral ∘ UpwardRate`, and the deferred shape would have been a one-axis `SampleSum`
  subsuming neither w34 nor the count. All four manipulated-variable indices were renamed and
  redefined — the two spreads said "about its own mean", false of what the benchmark prints — and
  a sweep found the misreading confined to those four, `wf:ErrorStandardDeviation_*` next door
  being correct. Six CQs (`cq230` rewritten, `cq250`–`cq254`, one negative), 254 CQs, 281
  dimensional checks sound, both gates green. Closed loop **84/99** from 83: kLa₅ and Q_int were
  145–545% high and are now 42–78% low, no longer a different quantity but the same ideal-sensor
  deficit the largest-rise siblings always showed, which is
  [[w36-the-benchmarks-sensors-and-actuators]]'s — the control being `wf:WindowRange` on the same
  variable in the same run at −5.8%. Two things found in passing, neither this ticket's:
  `WaterFRAME/ontology` is a submodule, so the pipeline tests read a **pinned** ontology and ran
  new code against an old graph until `WATERFRAME_ONTOLOGY` was repointed, an ordinary-workflow
  instance of [[w20-ci-and-submodule-staleness]]; and the open-loop dry test is **red on main** on
  `wf:MeanConcentration_X_P`, the residual [[w39-the-last-sub-percent-of-tier-two]] named and
  left, verified identical at HEAD.

- [Published reference individuals belong in modules](w31-reference-individuals-as-modules.md) —
  **the module is the citation.** A new fourth tier `ontology/models/`, beside `core/`, `domain/`
  and `bridges/`, one file per published source: ASM1, Takács, CSTR, tanks-in-series, two-film, the
  point settler, both PI controllers under one Åström & Hägglund citation, all three instrument
  families under Rieger's. The three joins go to `domain/flowsheet.ttl` instead — no citation, no
  equations beyond arithmetic. The premise needed correcting first: families have been individuals
  in `core/model.ttl` since [[w6-model-family-canon]], and what sits in `ontology/tests/` is each
  family's *body*, so the defect was a family cited in one file and executable in another. The
  header follows the body out and §5 becomes a comment with no roster; the directory is the roster.
  JD's call moved `wf:TanksInSeries` and `wf:PointSettler` out of `minimal-plant.ttl` as textbook
  models, leaving the two genuinely invented families behind — which is the rule working, since the
  category is *published* reference individuals. Three things found by checking rather than
  assuming: `wf:CSTR` and `wf:TanksInSeries` are two families and `core/model.ttl`'s sentence
  saying otherwise is false; the examples declare **no imports and have no catalog entries**, so
  they gain both — a file that stops depending on the test directory but still cannot state its
  dependencies has only moved the undocumented load list; and HermiT over the whole tier in
  `index.ttl`'s closure costs **22s → 44s**, measured, so the reasoner is not a constraint on any
  of this. Lands in three commits, the first atomic by necessity. **Implemented the same day**,
  with four corrections the move itself found: all three of `instances_expression.ttl`,
  `instances_flowsheet.ttl` and `instances_instrument.ttl` empty rather than one, since a
  join's totals and the aeration switch are declared on their families like everything else;
  the solver roster had the same defect and moved to `core/simulation.ttl`; two-film
  contributes a stoichiometric row so it needs `core/reaction.ttl` too, and deriving imports
  from term usage rather than by hand cut every module to one import line; and two bare
  dimensionless literals shared between the minimal plant's settler and its biokinetic family
  could not be split, which the continuity check caught. Both gates green at 254 CQs, and the
  minimal plant's golden extract differs from its pre-move self by exactly the one renamed
  literal — the evidence that no equation moved.

- [The benchmark's sensors and actuators](w36-the-benchmarks-sensors-and-actuators.md) —
  **closed: the noisy column is scored.** The three items the first pass left owed all
  landed. `wf:bsm1_sensorNoise` supplies each probe at one model variable rather than
  across a port, out of a pinned gzip of the reference noise, and five run configurations
  carry the protocol over the on-instruments flowsheet; the pipeline follows
  `wf:representsQuantity` to a quality's magnitude and reads it in whatever unit the
  symbol was declared in, `_days()` having generalised to a ratio of QUDT multipliers; and
  the error indices score the right error, which was [[w40]]'s design. The closed loop on
  the instruments scores **73/90 tier-2, 9/9 tier-3 (82/99)** against the ring test's noisy
  column, beside the ideal column's 83/99.

- [The scored error is against the truth, not the reading](w40-the-scored-error-is-against-the-truth.md) —
  **a setpoint is a statement, not a quality of anything.** Nobody puts a meter on a
  setpoint, so w36's world-side rule does not reach it; what does is that a target is an
  operating decision a controller and an evaluator consult alike and neither owns.
  `wf:OperatingTarget` is an information content entity carrying a magnitude and reaching
  what it specifies through `obo:IAO_0000136`; `wf:StatedQuantity` unions it with
  `wf:MeasurableQuantity` and becomes the domain of `wf:hasMagnitude`. The triangle the
  design turns on: the target is *about* a quality, the model variable *represents* it, and
  the index scores one against the other while naming no controller. `wf:pi_e_COD` and
  `wf:pi_e_N` retired — an IRI reading "e" cannot denote a quantity with no loop in it.
  Unit agreement is checked as dimension vectors, not shared quantity kinds: broadening puts
  `wf:GM-COD-PER-M3` under `MassDensity` and `wf:DissolvedOxygenConcentration` under
  `MassConcentration`, so the obvious test would have flagged every world quality BSM1
  already states. The gate is the same 3% the rest of tier 2 uses, on the matching chain
  only, with two exemptions named for reasons that are not the sensor — a signed mean
  tracking error is zero by construction, and six manipulated-variable statistics are
  [[w37-the-manipulated-variables-statistics-are-over-its-increments]]'s open definition.
  28 of 30 gated.

- [The nitrate loop tracks a little worse](w42-the-nitrate-loop-tracks-a-little-worse.md) —
  opened, not chased. The nitrate loop's absolute tracking error reads 2.4-3.8% above
  Matlab in all three weathers while every oxygen-scale statistic sits inside 0.8% and
  changes sign between them. One quantity, not two: the integral and the mean differ by
  exactly the seven-day window. A consistent one-scale bias is a finding, so it is gated
  and reads `NO` on dry weather rather than being fitted around.

- [Give both repos a CI gate, and stop the submodule drifting](w20-ci-and-submodule-staleness.md) —
  both gates now run on GitHub Actions. The ontology's workflow runs `validate.sh` and
  `test-cqs.sh` on every push and pull request (~5 min, ROBOT pinned at v1.9.10), and the
  network flakiness turned out to be **one import**: SOSA was the last IRI in the closure
  still fetched live, now vendored verbatim under its canonical IRI beside BFO and proved
  offline against a dead proxy. The superproject runs its suite twice — `pinned` against the
  recorded submodule commit, blocking; `floating` against ontology `newstart` HEAD,
  reporting — because testing the pin is exactly what hides the ontology drifting out from
  under the pipeline. The pin bump is **not** the checkpoint: the superproject is private, so
  the ontology cannot trigger it without a stored credential, and `floating` runs nightly
  instead. Neither workflow has fired yet — see the resolution for what the push needs.

- [The mixer divides by a flow that can be zero](w41-the-mixer-divides-by-a-flow-that-can-be-zero.md)
  — `wf:MIX_C_out` now reaches the flow-weighted mean through a `wf:Conditional` guarding on
  `wf:MIX_Q_out > 0`, falling back to `wf:MIX_C_a` when both inlets are dry; the plain quotient
  already handled the single-dry-inlet case on its own. The condition reads the mixer's own
  output-flow symbol rather than a third copy of `Q_a + Q_b` — a symbol is a leaf and may stand
  as an operand in more than one tree, unlike the internal `Expression` nodes the file's own
  comment warns against duplicating. `wf:drw_inletSum` carries the same bare-sum shape but
  nothing divides by it today, so it is not fixed, only flagged. Two CQs (`cq255`, `cq256`),
  256 CQs, both mutation-verified. [[w17-buffered-storage-domain]] is what will make this hazard
  live; nothing here unblocks it, since a mixer's inputs going dry is that ticket's design to
  make and not this one's to anticipate further.

- [Land Spriet's faithful-concretisation rule as a flowsheet check](w11-faithful-concretisation-check.md)
  — **the rule is implemented, and not in the ontology.** It is the wiring rule in `build`: a
  stream matches an upstream outlet port's variables to a downstream inlet's by **quantity kind
  and substance, never by symbol name**, and a variable no port supplies that an equation reads is
  an unfed error the flowsheet does not build through. Swap a unit's model for one that reads a
  quantity the plant does not supply, or one that stops supplying a quantity downstream reads, and
  that error reports it. Matching on what a number *is* rather than what it is called is what lets
  ASM1's reactors feed the Takács settler with no conversion; symbol identity was rejected for
  forbidding exactly that. **No substitution subject was minted, because there is none to have** —
  a pairwise claim needs both models in one graph, and `.tasks/design-studies/` made a candidate a
  whole world that never loads beside its sibling. BSM1's one candidate substitution is faithful by
  construction: cells are shape, so the ten-layer settler and a lumped one differ in `wf:cellCount`
  alone. `wf:portModeledBy` is a second axis and holds for free — `build` reaches a model port only
  through the physical one. `wf:ModelInterface` **stays** unexercised: it carries the case the
  wiring rule cannot see, two models agreeing on quantity and disagreeing on composition, which is
  `cq27`'s job. No terms, no shapes, no CQs; the design note and `core/model.ttl`'s section 10
  carry the rule. Both gates green.

- [Give SHACL shapes a regression test](w13-shape-regression-harness.md) —
  `support/negatives.py` runs as a third pass inside `test-cqs.sh`, alongside `dimcheck` and
  `continuity`, never as a third gate. A fixture is
  `ontology/tests/violations/<ShapeName>.ttl` and **the filename is the assertion**: it passes
  when a validation result names that shape as its `sh:sourceShape`. Not exclusive — a mutation
  routinely trips two shapes, and demanding one would make most fixtures unwritable. A fixture
  stands **alone** on the ontology + shapes closure with OWL-RL run after it loads, so it stays
  meaningful when `instances*.ttl` moves and so shapes targeting entailed classes can fire at
  all. Extending `# expect:` was rejected: that runner's graph must conform and this one must
  not. Pairing is enforced by `--enforce-pairing`, with `sh:rule`-only shapes exempt, and stays
  off until the back-fill lands. Blast radius measured: **59 constraint-bearing shapes, 2 with
  a fixture** — every "verified by mutation" in this map was a throwaway script. The other 57
  are [[w43-back-fill-the-negative-fixtures]], printed by name into the generated audit report
  on every run. Both gates green.

## Not yet specified

- **Violation counts and durations.** Tier 4, reported and never gated. The reduction is no
  longer the open part: a duration is a time integral of an indicator and a count is that same
  integral over `wf:UpwardRate`, both proved by
  [[w37-the-manipulated-variables-statistics-are-over-its-increments]] against a toy index. What
  remains is `domain/compliance.ttl`'s `wf:QualityLimit`/`wf:unmetLimit` machinery — which limits
  a plant is held to, and what the graph should say about a crossing — plus the boundary
  convention, the reference counting a window that opens in violation as an occasion where an
  up-crossing does not. The aggregate half of this patch graduated as
  [[w30-where-a-performance-index-lives]].
- **Trajectories in the graph.** w7 kept run output external behind `wf:samplesLocation`,
  on the line that the graph holds only what one run hands another. Whether a trajectory
  should later be materialized — for querying a run's behaviour rather than plotting it —
  is open; `wf:samplesLocation` can gain a sibling without reshaping what w7 decided.
- **Substance qualification is retrofitted as far as BSM1 reaches.** Concentrations, ratios,
  COD-basis rates and — since [[w24-asm1-full-matrix]] — nitrogen-basis rates and charge-per-COD
  ratios all carry it. TSS-basis rates still have no unit, and will not until a family states a
  rate on that scale. w24 also found the ceiling: a minted kind can sit at a dimension QUDT has
  no term for, so `wf:broaderKind` cannot always reach QUDT and `cq55` no longer demands it
  where there is nothing to name.
- **The superproject's main line.** The whole pipeline lives on a local, unpushed
  `refactor-ontology`; `origin/main` there carries neither the pipeline nor the submodule, and
  `src/case_studies/` is legacy that no longer imports. Nothing gates any of it until that
  branch is published, which is what [[w20-ci-and-submodule-staleness]] left open. What becomes
  the superproject's main line, and what happens to `main`'s current contents when it does, is
  repo governance rather than a step on the route — but the route runs through it.

- **Demo surface.** Notebook and/or interactive flowsheet with matrix drill-down. In scope,
  shape unknown until there is a pipeline to surface.
- **`docs/imports_summary.md` is now stale.** Its 🟡 Drafted statuses point at dead drafts and
  its integrated set is well behind `ontology/`. Needs rewriting or retiring; not yet decided which.
- **Publishing.** GitHub Pages so document IRIs dereference is parked in `.tasks/todo.md`
  pending repo admin. Whether the simulator path needs it resolved is unknown.
- **Sensor-series extraction detail.** Surfaced by [[w4-time-and-dynamics-domain]]:
  resampling and gap handling, calendar-to-offset alignment as a declared relation, and
  column-to-column correspondence between a sensor series and what a model series
  extracts from it. All three need a real dataset to design against rather than the one
  ammonium column `core/time.ttl`'s own test instances exercise.

## Out of scope

Ruled beyond this destination. Returns only as a fresh effort, if the destination is redrawn.

- **Scenario / hypothetical systems** — `CanonicalSystem`/`HypotheticalSystem`, design
  variants, component-swap experiments. Excluded while charting: a run is not a scenario, and
  the slice proves itself without modal machinery. **Superseded 2026-09-02** for a successor
  effort, not for this one: `.tasks/design-studies/map.md` admits candidate flowsheets, and does
  it without modal machinery — a candidate is a document, and the hypothetical is which graphs
  are loaded rather than an operator in the logic. This map's destination is unchanged and
  candidates stay out of `index.ttl`.
- **Optimization** of any kind — design, calibration, operational. **Superseded 2026-09-02** on
  the same terms, by `.tasks/design-studies/d1-the-layer-above-the-run.md`. Still out of scope
  here.
- **Model families beyond BSM1's needs** — ASM2d, ADM1, and the 31 unmapped OntoCAPE law
  classes listed at the foot of `core/model.ttl`.
- **Sewer-coupled or multi-plant simulation.** `domain/sewer.ttl` exists and flow is traceable
  sewer → plant → outfall, but nothing upstream of the plant inlet is simulated here.
- **Models served over the network.** A solver reached at a URI is in; a model whose equations
  live behind one is not — the graph would name a black box and stop building the simulation it
  claims to. Ruled out by [[w9-executable-binding-domain]]; the solver-provider split is the hook
  it would hang off as a fresh effort. **Reopened 2026-10-27** by `docs/adr/0002-served-models-are-admitted.md`
  (`wf:ServedModel`, `wf:Provider`): served models and describing what agents can do are now in
  the ontology's scope, carried by the main repo's urban-network-demo map. This map's BSM1
  destination does not need them.
- **Third-party backend adapters** — SUMO, WEST/Tornado, QSDsan.

- **Buffered storage and the reuse half.** Tanks that fill and empty, the reuse stream kinds,
  household demand, usage points. BSM1 has no tank, so none of it serves this destination.
  **Ruled out 2026-09-02** after the design was settled rather than deferred: closed
  [[w17-buffered-storage-domain]] carries the decisions, and the work continues at
  `.tasks/household/map.md`, whose destination is the household water-reuse system.
- **The monitoring surface.** Whether "this condition currently holds" is a nameable thing —
  DiHydro's named predicates, and the alerts, operator logs and maintenance records that would
  hang off one. **Ruled out 2026-09-02** with the storage work its case depends on; closed
  [[w18-named-situations]], continues as `.tasks/household/h8-named-situations.md`.
