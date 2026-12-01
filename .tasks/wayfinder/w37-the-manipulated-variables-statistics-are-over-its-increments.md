# The manipulated variable's statistics are taken over its increments

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session)
- **blocked by:** —
- **map:** [[map]]

## Question

`wf:ManipulatedVariableStandardDeviation_perDay` and its volumetric sibling state the spread of
a manipulated variable about its own mean. The benchmark's is the spread of the variable's
**sample-to-sample change** about *its* mean — `perf_controller.m` prints it as
`std(delta(KLa5))`, over a series of absolute increments, time-weighted:

    Δu_k = |u_k − u_{k−1}|,   var = mean(Δu²) − mean(Δu)²

The two are not close and not correlated. Under [[w35-run-the-protocols-closed-loop-legs]] ours
comes out at 60.1/d against the published 9.57/d for reactor 5's transfer coefficient and
20198 m3/d against 4078 for the internal recycle — 145% to 545% high in all three weathers,
while every other index of the same run sits within a few percent or errs in the direction ideal
sensors predict. A manipulated variable swinging over a diurnal cycle has a large spread and
small increments; the benchmark is measuring how hard the controller works, not how far the
handle travels.

`wf:MaximumSampleChange` already reduces the increment series — it is the one statistic that
does — but it does so inside the statistic rather than by naming the series, so nothing else can
reach it. Three shapes are open:

- **An increment is a statistic's own business.** Mint `wf:IncrementStandardDeviation` beside
  `wf:MaximumSampleChange` and let each statistic that wants increments compute them. Cheapest,
  and it multiplies: mean, variance and integral of the increments are all published quantities.
- **An increment is a series the index names.** The integrand becomes the first difference of a
  bound variable, and the eight statistics apply to it unchanged. Puts a time operator in the
  expression language, which [[w15-model-expression-domain]] has so far kept out.
- **An increment is what the sampling rule produces.** The index reads a signal *as increments*,
  the way it already reads one under a zero-order hold.

This is the second sighting of the shape [[w34-sludge-production-reads-the-windows-ends]] found:
a published statistic that is not a reduction of the sampled integrand over the window. Whatever
settles that one constrains this one, and a shape that answers both is worth more than two that
each answer one.

Two smaller things to settle with it, both from the same file:

- `wf:MaximumSampleChange` returns the largest **absolute** step; the benchmark's `max delta` is
  `max(diff(u))`, the largest step upward. Ideal sensors hid the difference —
  [[w35-run-the-protocols-closed-loop-legs]] came out 30–76% *below* the published value because
  the noise that drives the reference's jitter is absent, which is a bigger effect than the sign
  convention and masks it.
- The benchmark also publishes `KLa5_max_variation` and `Q_int_max_variation`, the range a
  manipulated variable covers over the window. No index states it and no statistic returns it.


## Resolution

**A statistic reduces a signal; what the benchmark publishes for a manipulated variable is a
statistic of how that signal *changes*.** The derivation is named beside the statistic and
outside the expression tree — the move [[w30-where-a-performance-index-lives]] made to keep the
statistic out of the tree, applied one level down. `wf:hasSampleTransform` on the index, absent
meaning the statistic reduces the integrand's own signal.

The shape has **two axes**, and that is what makes it answer more than the ticket asked. A
change is read either as a difference or per unit of the time it spans, and either signed,
absolute, or positive-part-only. Four transforms earn a place, each declaring what it does to
time the way a statistic already declares what it does to the integrand's unit:

| transform | series | time exponent |
|---|---|---|
| `wf:SignedIncrement` | u_k − u_{k−1} | 0 |
| `wf:AbsoluteIncrement` | \|u_k − u_{k−1}\| | 0 |
| `wf:SignedRate` | (u_k − u_{k−1}) / Δt_k | −1 |
| `wf:UpwardRate` | max(u_k − u_{k−1}, 0) / Δt_k | −1 |

The two exponents compose, so a rate of change accumulated across a window is back in the
signal's own unit and `dimcheck` carries through the aggregation instead of stopping at it.

**The statistic roster shrinks from ten to eight.** Every published quantity that motivated a
bespoke statistic is now a composition of ones that already existed, exactly, at any sampling:

- `std(delta u)` — `wf:StandardDeviation` over `wf:AbsoluteIncrement`. The ticket's defect.
- `max delta` — `wf:WindowMaximum` over `wf:SignedIncrement`. Retires `wf:MaximumSampleChange`
  and fixes its sign convention by construction rather than by patching it.
- A stock's change across a window — `wf:TimeIntegral` over `wf:SignedRate`, since
  Σ Δt·(Δu/Δt) = u_n − u_1. Retires `wf:WindowChange`.
- The rate it changed at — `wf:TimeAverage` over `wf:SignedRate`. Retires `wf:MeanRateOfChange`.
- A count of limit crossings — `wf:TimeIntegral` over `wf:UpwardRate`, each rise contributing
  the width of its interval divided by that same width, so what accumulates is one per occasion.

The one genuinely new statistic is `wf:WindowRange`: max less min reads two samples of the whole
window, so it is a reduction rather than a per-sample map. It states the two published
`max_variation` figures, which no index had.

**A change belongs to an interval, not to an instant.** A series of n samples yields n − 1
changes, each carried by the gap it spans, which is what makes the time-weighted statistics
reproduce `perf_controller.m` line for line rather than one sample off.

**[[w34-sludge-production-reads-the-windows-ends]] is subsumed rather than split.** Its two
statistics were minted because an endpoint difference is not a reduction of every sample; under
the second axis both are ordinary reductions of the rate series, and their differing units now
*derive* from the composition (M TSS and M T⁻¹ TSS) instead of being asserted per statistic. The
recomposition is numerically inert: the open-loop dry protocol returns bit-identical values.

JD overruled deferring the count of limit crossings to the fog. That was the right call and the
reason is specific: reaching for it turned up `perf_plant.m`'s definition — the number of maximal
runs of consecutive violating samples, i.e. the number of up-crossings — and it was that
definition, not the spread, that forced the second axis. Deferred, the shape would have been
`wf:SampleSum` and one axis, which subsumes neither w34 nor the count.

**Two smaller things the ticket carried.** `max delta` is `max(diff(u))`, the largest step
*upward*, so the index is renamed `wf:ManipulatedVariableLargestRise_*` and reads the signed
series. `max−min` gets `wf:WindowRange` and two indices. All four manipulated-variable indices
were renamed and redefined: the two spreads said "about its own mean", which was false of what
the benchmark prints. A sweep found the misreading confined to those four —
`wf:ErrorStandardDeviation_*` next door is correct, `std(e)` being over the raw error.

### Verification

`validate.sh` green — consistent, satisfiable, every module in the OWL 2 DL profile.
`test-cqs.sh` green — **254 CQs**, SHACL conforms, **281 dimensional checks sound, 0 unsound**.
Six CQs carry this ticket: `cq230` rewritten onto the composition, `cq250` (both spreads read
increments), `cq251` (a rate accumulated returns the signal's own unit), `cq252` (a crossing
count needs no new mechanism), `cq253` (four transforms, each stating its time exponent), and
`cq254` — the negative — that the range reduces no series of changes.

Closed loop on ideal sensors, three weathers, **84/99** against 83/99 at w34:

| index | dry | rain | storm | published (dry) |
|---|---|---|---|---|
| kLa₅ increment std | 5.5606 | 4.8494 | 5.3053 | 9.5682 |
| Q_int increment std | 904.12 | 1025.8 | 1053.7 | 4078.5 |

Both were 145–545% **high** and are now 42–78% **low** — no longer a different quantity, but the
same ideal-sensor deficit the `LargestRise` siblings have always shown, which is
[[w36-the-benchmarks-sensors-and-actuators]]'s. The control is `wf:WindowRange` on the same
variable in the same run: −5.8% and −9.7% on the recycle flow in rain and storm, against −75%
for the increment statistic. Two statistics of one signal, one nearly right and one badly under,
which is what the ticket meant by not close and not correlated.

**Two things found in passing, neither this ticket's to fix.** `WaterFRAME/ontology` is a
submodule checkout, so the pipeline tests read a *pinned* ontology and ran new code against an
old graph until `WATERFRAME_ONTOLOGY` was pointed at the working tree — an ordinary-workflow
instance of [[w20-ci-and-submodule-staleness]]. And
`test_the_open_loop_dry_protocol_lands_in_the_ring_test_band` is red on main:
`wf:MeanConcentration_X_P` reads 1.75545 against a band of 1.75617–1.75769, the single dry miss
[[w39-the-last-sub-percent-of-tier-two]] named and left. Verified identical at HEAD in a
worktree, so the suite ships one failing assertion for a residual that was accepted.
