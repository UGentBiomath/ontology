# The layer above the run

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** claude (session)
- **blocked by:** —
- **map:** [[map]]

## Question

`core/simulation.ttl` knows one run at a time. Nothing says that BSM1's six weather runs are one
protocol, that twenty runs are a sweep over a kLa, or that two flowsheets are two candidates for
the same plant. Claeys (2008) built exactly that layer for Tornado/WEST and shipped it; Eibeck
et al. (2020) built the isolation half for the J-Park Simulator. What of either belongs here.

## Sources

**Claeys, F. (2008)**, *A Generic Software Framework for Modelling and Virtual Experimentation
with Complex Environmental Systems*, PhD thesis, Ghent — the Tornado framework behind WEST.
Chapter 8 is the superstructure: 15 experiment types over a common `Exp` base, in two orthogonal
hierarchies — inheritance, and composition written `Exp1[Exp2[…[Model]]]`. Containment is either
*embedding* (description inline) or *referral* (a pointer); each composition edge is labelled
with how many times the child runs. `ExpStats` is an admitted fake — it reaches its inputs by
filename descriptor, not by containment, so unrelated software can feed it.

The load-bearing distinction is the **experiment variable**: a knob set between sub-experiment
runs, as against a model variable set at every time point. Typically bound to a parameter, an
input variable or an initial condition.

`ExpObjEval` is a four-level weighted objective: overall J is a weighted mean over quantities;
each quantity's J is a weighted mean of sub-objective *differences from a desired value* under
one of four error criteria; sixteen named sub-objectives, of which nine reduce one signal and
seven compare against a reference series.

**Eibeck, A. et al. (2020)**, *A Parallel World Framework for scenario analysis in knowledge
graphs*, Data-Centric Engineering 1:e6. A base world plus parallel worlds, each a scenario URL.
Granularity is the named graph — and they state the file-URL and triple-store forms are
interchangeable behind one abstraction. A scenario agent proxies every read and write; agents
swap the roles of resource URL and scenario URL, and fall back to the base world when given no
scenario. Copy-on-write by default, Independent Copies as archiving policy, tombstones for
deletes. A scenario is itself in the graph, described as "an activity or context, which
encapsulates other activities."

Their two admitted weaknesses: named-graph granularity is coarse and slow, and **there is no
lineage** — comparing a parallel world with the base world means diffing whole datasets, and
"the problem of tracing parallel worlds origins will be addressed in future versions."

## The design

Settled by grilling on 2026-09-01/02. Nothing here is open.

### The boundary

The ontology holds what was decided and what happened. Agents decide. A design study in the
graph is a record, not a program.

A **numeric** space is a datum — bounds, a rule and a count are three facts, more compact and
more checkable than the values they generate. A **structural** space is a program; only the
candidates an agent produced are recorded. That asymmetry is why a numeric variable is a term
and a structural one is not.

Consequence, stated once: a maximal superstructure with a splitter at every branch point and an
existence flag on every optional unit is a solver's internal formulation, not a knowledge
representation. Code builds it from the candidates; the graph is not shaped like it.

### A candidate is a world, and in that world its units exist

A candidate flowsheet is a document with its own ontology IRI and a per-candidate individual
prefix, exactly like `examples/bsm1-plant.ttl`. It asserts world-side `wf:ProcessUnit`s, ports
and streams alongside its models, flatly and with no modal operator. The hypothetical is not in
the logic; it is in which graphs are loaded.

This is forced rather than chosen: `wf:UnitModel` is a defined class over
`∃wf:modelOf.wf:ProcessUnit` and `wf:PlantModel` over having a unit model submodel, so a
model-side-only candidate would classify as neither.

Isolation is by document plus prefix — `bsm1-plant.ttl` and `minimal-plant.ttl` already share
zero subjects across 358 and 215 individuals. Named graphs and quads are not adopted: they buy
enforcement of a convention at the price of both gates, which reason over a merged closure.

**Two candidate worlds are never loaded together.** Candidates stay out of `index.ttl`; the
gates loop, one world per invocation.

### The vocabulary

`ontology/core/study.ttl`, importing `core/simulation.ttl` and `core/evaluation.ttl`.

**The study and its design.** `wf:Study`, a process, holding its runs through `obo:BFO_0000117`;
`wf:StudyDesign`, an information content entity, reached by functional `wf:hasStudyDesign`. The
occurrent/continuant split mirrors `wf:SimulationRun`/`wf:RunConfiguration` for the same reason:
two sweeps of one design are two events and one recipe. `wf:Study` and `wf:SimulationRun` are
disjoint — a study of one run is not a study, and softening the definition to admit one would
leave it with no differentia.

**The numeric variable.** `wf:DesignVariable` carries `wf:variableSymbol` (a
`wf:SymbolDeclaration`), `wf:lowerBound` and `wf:upperBound` (quantity values, following
`wf:maxValue` in `domain/compliance.ttl`), `wf:hasSpacing` over a two-individual roster
(`wf:LinearSpacing`, `wf:LogarithmicSpacing`), and `wf:pointCount`.

Deliberately not taken from Claeys: the interval-based variant of each spacing and its three
policies for a range that does not divide evenly — a count-based grid has no remainder;
explicit placement — a list of values is the runs' own assignments, and declaring it separately
states the same numbers twice; the seven sampling distributions — a sampled variable names its
bounds and a sampling solver.

**Criteria.** One class, `wf:StudyCriterion`, over a five-individual sense roster —
`wf:Minimise`, `wf:Maximise`, `wf:Report`, `wf:AtMost`, `wf:AtLeast`. It points at a
`wf:PerformanceIndex`, carries a value for the two bound senses, and may name a
`wf:QualityLimit` as the value's source. Direction lives here and not on the index: OCI is
minimised in a design study and merely reported in a protocol run, and an index carrying
"minimise" would be wrong in the second case.

A calibration objective is this same machinery over a residual — the residual being an
expression tree, since `y − ŷ`, `|y − ŷ|` and `(y − ŷ)²` are three trees and Claeys' four error
criteria are four things he hard-coded because C++ offered no better. Bound violations need no
new mechanism: `wf:UpwardRate` accumulated over an indicator already counts the occasions it
rose.

**Results.** `wf:bestRun`, study to run, not functional — a Pareto front is several such edges,
which is why this is an edge and not a class. Retention follows `core/simulation.ttl`'s existing
rule without amendment: an optimum is a design point and a design point is what the next run
consumes, so it is in the graph; an ensemble mean trajectory is a trajectory and stays external.

**Lineage.** `wf:derivedFromCandidate`, a transitive sub-property of `prov:wasDerivedFrom`
between plant models, plus `wf:changeSummary`. This is the deliberate improvement on Eibeck et
al., whose open problem it is, and it is semantic where a container diff is syntactic — "B is A
with a denitrification stage added" rather than "these four graphs differ". Authorship is
`prov:wasAttributedTo` a `prov:SoftwareAgent` — the agent is `wf:waterframe_runner`, but the
property is new to the closure: the vendored PROV extract carried `wasAssociatedWith` and not
`wasAttributedTo`, so the term list gains an IRI and the extract is regenerated.

**Solvers widen.** `wf:Solver` becomes the plug-in role Claeys made it — every experiment type
free to introduce its own reading — with `wf:IntegrationSolver` (taking the tolerances and
`wf:detectsEvents`, and the four existing individuals), `wf:RootSolver`, `wf:SamplingSolver` and
`wf:OptimizationSolver` beneath. A bare `wf:Solver` carrying a relative tolerance cannot be
defined by genus and differentia, because a sampling design has none. Touches
`core/simulation.ttl`; `wf:SolverProvider` and `wf:locator` already generalize.

### What is not minted

- **A world or scenario term.** The candidate is a plant model, the world is its document IRI,
  the activity is `wf:Study`. A storage container has no genus here.
- **A structural variable.** Each run's configuration already names its `wf:configuredModel`,
  and lineage says how the candidates relate.
- **A design requirement.** A roster of alternatives implies it — every member bears the same
  treatment function.
- **`wf:PassThrough`, existence flags, splitters at every branch.** All belonged to the
  superstructure formulation.
- **A sequence term.** `wf:continuesFrom` already declares a chain between configurations and
  resolves it once the earlier run exists, which is `ExpSeq`'s state handoff as content rather
  than transport. A study whose children form a chain is ordered; one whose children share a
  design is not.
- **A reduction axis for statistics.** Context determines it: an index bound to one model and
  evaluated on one run has only time to reduce over; a statistic a study computes has only runs.
- **Claeys' callbacks, logs, managers, plots, controls, input/output acceptor taxonomy, and the
  flattened `Q = P ∪ T ∪ U ∪ Y ∪ X ∪ W`.** Runner concerns, and a union type C++ forced on him.
  His signal generators become expression trees — a step is a `wf:Conditional` on the
  independent variable — so `wf:hasForcing` accepts a tree as well as a file URI. Sampled
  forcing stays external: a realization of a stochastic process is a file.

### The limits, named

- **Across candidate worlds you get a ranking, not attribution.** Two flowsheets sharing no
  units have no coordinate to differ along. Lineage carries the reason instead of a coordinate,
  which is the better answer to the same question, but it is prose.
- **No agent can discover a candidate nobody wrote.** Whatever an agent generates is what the
  graph holds.
- **OWL cannot subtract.** "Candidate B is the base plant minus reactor 5" is not expressible by
  importing, which is why candidates are whole copies and why copy-on-write would need a
  resolver outside OWL.

## Competency questions

Numbering continues the shared pool, from cq267 — the storage-vessel work took 255 through 266
while this was being built.

| # | Question | Expect |
|---|---|---|
| cq267 | Which simulation runs make up a given study? | `rows >= 3` |
| cq268 | Which symbol does a study vary, over what bounds, under what spacing? | `rows >= 1` |
| cq269 | Is any run assigned a value outside its design variable's declared bounds? | `ask false` |
| cq270 | From which candidates does a candidate descend, transitively? | `rows >= 2` |
| cq271 | Which run did a study find best, and against which index? | `rows == 1` |
| cq272 | Which of a study's criteria take their bound from a regulatory limit? | `rows >= 1` |
| cq273 | Is any study composed of a single run? | `ask false` |
| cq274 | Is any candidate flowsheet without an authoring agent? | `ask false` |
| cq275 | Which studies target a given performance index, and in which sense? | `rows >= 2` |
| cq276 | Do a candidate world's models classify as unit models and its whole as a plant model? | `ask true` |

cq270 and cq276 are the two that earn the reasoner its keep — a transitive chain, and the
defined classes of `core/model.ttl` still firing inside a candidate world. cq269, cq273 and
cq274 are the negatives.

## Work

- [x] `ontology/core/study.ttl` — the vocabulary above.
- [x] `ontology/core/simulation.ttl` — widen `wf:Solver`. Only the four subclasses and the
      retyping of CVODE, LSODA, BDF and RK4 were needed: `wf:relativeTolerance` and
      `wf:absoluteTolerance` were already on `wf:RunConfiguration` and `wf:detectsEvents`
      already on `wf:SolverProvider`, so nothing had to be reparented. `wf:solver`'s range
      narrows to `wf:IntegrationSolver`, and one sampling individual is minted for
      `wf:studySolver` to point at.
- [x] `ontology/shapes/study-shapes.ttl` — a criterion carries a value iff its sense is a
      bound; a design variable's lower bound is below its upper, and both bounds are in the
      unit their symbol is declared in. **Not** the candidate prefix rule: which document a
      triple came from is not in the merged graph a validator sees, so that one is enforced by
      the gates loading one world at a time.
- [x] `ontology/tests/` — cq267–cq276 with `instances_study.ttl`, plus `examples/candidate-a.ttl`
      and `examples/candidate-b.ttl`, a two- and a three-stage aerated train.
- [x] `validate.sh` / `test-cqs.sh` — validate.sh reasons over each candidate document in its
      own invocation; test-cqs.sh loads the one candidate its CQs are written against.
- [x] `support/prov-terms.txt`, `ontology/imports/prov-core.ttl` — `prov:wasAttributedTo`
      added to the MIREOT signature and the extract regenerated. Entity-to-agent attribution
      was not in the vendored extract, and a hand-typed stub is what that generator exists to
      prevent.
- [x] `ontology/catalog-v001.xml`, `ontology/index.ttl` — `core/study.ttl` registered and
      imported; candidates registered in the catalog for offline resolution and **not**
      imported by `index.ttl`.
