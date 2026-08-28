# The manipulated variable's statistics are taken over its increments

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
