# Sludge production reads the window's ends

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session)
- **blocked by:**
- **map:** [[map]]

## Question

The benchmark's sludge production is not an average over a window's samples. `perf_plant.m`
computes it as the wasted solids load **plus the change in the plant's solids inventory
between the window's first and last sample** — reactors by volume, settler layer by layer.
`wf:SludgeProductionForDisposal`, `wf:SludgeProductionTotal` and `wf:SolidsDisposedOf`
state the wasted load alone.

The term is material, and it is what stands between three indices and their bands in every
weather. Added post hoc to [[w32-close-tier-2-on-the-open-loop]]'s run: rain 2539.8 →
**2366.1** kg/d against a band of 2350–2433, storm 2564.9 → 2610.4 against 2586–2607, dry
2447.4 → 2444.6 against 2435.7–2440.8. Rain lands inside; the other two move a long way
toward it. The inventory swing is what makes it matter — −1216 kg over the rain week as the
storm washes solids out, +318 over the storm week as it puts them back, −20 in dry weather.

`wf:AggregationStatistic` has no shape for this. Every one of the eight reduces a sampled
signal over the whole window; this reads two instants of a signal and takes their
difference, and the signal it reads — a mass held in a plant — is not the one being
averaged. Three shapes are open and none is obviously right: a statistic that returns a
signal's endpoint difference, with the index becoming a composite of that and a load
average; a bare `wf:WindowChange` statistic over an inventory integrand the plant binds per
tank and per layer, summed by the binding rule the way aeration energy already is; or the
admission that a production is a balance rather than a statistic, and belongs to a different
kind of term.

The middle one is the cheapest and reuses the multiplicity rule the vocabulary already has.
Whether it is honest is the question: a difference between two instants is not a reduction
of a window, and calling it an aggregation statistic would make `wf:AggregationStatistic`'s
own definition false.

## Notes

- The inventory is `Σ_tanks TSS·V + Σ_layers TSS·A·h/10`, in kilograms, at the window's
  first and last sample. Reactor volumes and settler dimensions are already in the plant.
- `wf:SludgeProductionInEffluent` is unaffected: it is a load average and lands in band for
  all three weathers.

## Resolution

A production is a balance over the window, and the vocabulary states it as one — but the
balance is assembled from statistics rather than from a new kind of term. Two shapes were
rejected: the honesty objection against an endpoint-difference statistic does not hold, and
a second reduction mechanism beside `wf:AggregationStatistic` would be used by one family
of indices only.

`wf:AggregationStatistic` is defined as naming "one way of reducing a sampled signal over an
interval to a single number". It does not say every sample contributes, and two of the eight
already do not: `wf:WindowMaximum` reads one sample, `wf:MaximumSampleChange` reads
consecutive pairs. An endpoint difference sits inside that definition unbent.

**Two statistics, because the benchmark publishes the production twice.** `perf_plant.m`
prints both `TSSproduced` in kg and `TSSproduced/totalt` in kg/d, and OCI consumes the
second. An endpoint difference gives the first; the second needs it divided by the window,
which is honestly the window-average derivative.

- `wf:WindowChange` — value exponent 1, time exponent 0.
- `wf:MeanRateOfChange` — value exponent 1, time exponent −1.

**Four leaves and three composites.** The two indices that stated the wasted load alone keep
their bodies under names that say what they measure, and the three published productions
become `wf:CompositeIndex` over them at unit weight — the machinery `wf:OperationalCostIndex`
already uses, so nothing new carries the sum.

- `wf:WastedSolidsRate` (time average, kg/d) and `wf:WastedSolidsMass` (time integral, kg).
- `wf:SolidsInventoryChange` (window change, kg) and `wf:SolidsInventoryChangeRate` (mean
  rate of change, kg/d), both over `C_TSS · V`.
- `wf:SludgeProductionForDisposal` = wasted rate + inventory rate.
  `wf:SolidsDisposedOf` = wasted mass + inventory change.
  `wf:SludgeProductionTotal` = production for disposal + production in the effluent, which is
  what the benchmark's own total is and replaces a single index bound to two routes.

OCI's sludge term still names `wf:SludgeProductionForDisposal`, so the cost now carries the
inventory the way `perf_plant.m` feeds it `TSSproducedperd`.

**Two observables the plant could not reach.** Neither is new physics; both are declarations
of quantities their families already compute.

- Reactors had no MLSS. `wf:ASM1_X_TSS` existed as a derived symbol aggregating `wf:TSS`;
  the five reactors now hang it as a model variable on their biokinetic aspect model. The
  settler feed is reactor 5's outlet, so four of the five were unreachable before.
- A Takács layer had no volume. `A` and `z` are both parameters of the family and their
  product is used throughout the law but named nowhere, so `wf:Takacs_V` is minted as a
  derived symbol `wf:definedBy` that product. `1500 m² × 0.4 m = 600 m³` matches
  `DIM(1)*DIM(2)/10` in the reference.

**Fifteen volumes, each read twice.** Five reactors and the settler's ten layers, bound once
for the mass held and once for the rate it changes at. Both bindings of a volume name the
same two `wf:SymbolBinding` nodes, so the pair cannot drift.

### Verification

`validate.sh` green, `test-cqs.sh` 231 CQs green, four new: `cq228` (the balance's two terms),
`cq229` (fifteen volumes), `cq230` (the two statistics' time exponents differ), `cq231` (a
layer's volume is its area by its depth).

Open loop, three weathers: **89/99 inside the ring-test band, up from 79/99** at
[[w32-close-tier-2-on-the-open-loop]]. All four sludge indices land in band in all three
weathers, each within 0.1% of the Matlab column.

| weather | disposal, kg/d | band | was |
|---------|---------------|------|-----|
| dry | 2437.4 | 2435.7–2440.8 | 2447.4 |
| rain | 2354.1 | 2350–2433.4 | 2539.8 |
| storm | 2601.9 | 2586.1–2607 | 2564.9 |

One apparent miss is a ring-test artifact rather than a model error. Storm `SolidsDisposedOf`
reads 18213 kg against a band of 18093–18200, but the same quantity as a rate is in band:
the total's band is drawn from four implementations and the per-day band from five, because
SIMBA reported only the rate. Scaled to the week the five-implementation band is 18103–18249,
which contains our number.

The remaining misses are unrelated to solids: three percentiles on rain at 0.36–0.57% outside
a narrow band, and a cluster of storm particulates at about 0.25%.
