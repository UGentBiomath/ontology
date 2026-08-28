# Sludge production reads the window's ends

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
