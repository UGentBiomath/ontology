# Author BSM1's dynamic runs

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-08-27)
- **blocked by:** [[w27-reach-tier-1-by-the-protocols-own-run]]
- **map:** [[map]]

## Question

`ontology/examples/bsm1-plant.ttl` carries four influent files and eight run configurations, and no
run individual at all. A `wf:DynamicRun` wants a simulated horizon and an evaluation window;
neither is declared, and today a configuration's horizon is inferred by `build` from the span of
whatever forcing file it names.

The benchmark's protocol is specific about both: each dynamic run starts from the 100-day
steady state, simulates 14 days of the weather file, and is evaluated over the **last seven** of
them. The window is not the horizon, and [[w7-simulation-as-activity-domain]] already decided the
graph declares one — so what is missing is the instances, and the decision of whether a horizon
inferred from a forcing span stays a legitimate default once a run individual can state one.

Nothing above tier 1 can be reported without this: an index is computed over the window, not over
the run.

## Resolution

**A run individual was never the missing thing.** `wf:hasSimulatedHorizon` and
`wf:hasEvaluationWindow` are properties of the **configuration**, not of the run, so both are
declarable without a run existing — and a run individual is minted by `record` when a run
actually happens, never authored. Authoring one into `bsm1-plant.ttl` would assert that a
simulation took place. The eight configurations now carry the protocol; nothing else was missing.

**A horizon inferred from a forcing span is not a legitimate default, and the inference is
deleted.** A file's span is a fact about the file. A run may cover less of one than it holds,
hold a constant one for a hundred days, or drive two files of different lengths at once — so
nothing about a run follows from one. The tell was in the repo: every constant-influent CSV in
it is two rows, the second existing only to make `build` infer the right number, and the dry
file's fourteen days coincide with the protocol's fourteen by accident rather than by
entailment. `wf:hasSimulatedHorizon` is now the only source, absent it is a **blocking** `check`
finding, and `Forcing.span` is gone.

**The two horizons are the protocol's own**: 100 days of constant influent for the
stabilisation runs, 14 days of a weather file for the six weather runs, with the evaluation
window a temporal part of the latter positioned at day 7 to day 14. The stabilisation
configurations declare **no window**, and that is the substantive half of the decision: an
evaluation window is the stretch results are reported over, and a stabilisation run reports the
state it *ends at* — the endpoint `record` already writes. Declaring it a window would have
meant reporting an average over a stretch we do not average over.

That is why `wf:DynamicRunIsBoundedShape` was **retired rather than moved**. It demanded both a
horizon and a window of every `wf:DynamicRun`, and the class is defined by a forcing being
present, so a stabilisation run is one — the shape would have forced a window that is not true.
Its replacement, `wf:RunConfigurationIsBoundedShape`, demands the horizon of every
`wf:RunConfiguration` and demands nothing about the window. It is also a strictly better gate:
targeting the configuration rather than the run means it fires on the plant file itself, where
the old shape could only ever fire on a test ABox, since no plant authors a run.

**An interval states its length with `wf:hasSpan`**, whose domain widened to the union of
`wf:TimeSeries` and `obo:BFO_0000202`. No new property: a file covers a stretch of time and so
does an interval, and BFO's own layer has nothing for an interval's length —
`wf:startOffset`/`wf:endOffset` say where an interval sits *inside* a containing one. The union
is what `cq207` guards: under the old bare domain every horizon in the graph came back entailed
as a time series, which would classify it against every shape written for a file.

**QUDT's `qudt:conversionMultiplier` is what puts two durations on one scale.** The benchmark
reports every fifteen minutes and integrates for a hundred days, and both are now authored in
the unit the source used. `_days` converts through the graph's own multiplier rather than a
table in the code. This is the pipeline's first unit conversion, so the time base it assumes is
now on `core/simulation.ttl` §7's closed list of what the graph does not declare.

`wf:hasOutputStep` was extracted and read by nothing — the caller passed a number. It now
reaches `run` through `System.output_step`, an explicit argument still overriding it, and the
minimal plant's six declared hours come back as a quarter day and set the sample times.

**Two things were found by running, not by reading.** The weather influent files are
**tab-separated** and `Forcing` parsed only commas, so no weather configuration could be built
at all — the constant CSVs are comma-separated and were the only forcings ever loaded. The
header line now picks the delimiter. And with that fixed, `check` clears **all eight**
configurations with nothing blocking, where the test had only ever covered the two stabilisation
ones; it is now parametrized over the protocol.

Four CQs (`cq204`–`cq207`), each verified by mutation: dropping a horizon trips `cq204`,
`cq205` and the new shape; dropping a window trips `cq206`; reverting the `wf:hasSpan` domain
trips `cq207`; a horizon with no span trips the shape's second clause. 205 CQs, both gates
green, 39 pipeline tests.

Nothing has yet **run** a weather configuration — [[w29-run-the-protocols-weather-runs]] — and
what a reported index is a value of is [[w30-where-a-performance-index-lives]].
