# Run the protocol's weather runs

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w30-where-a-performance-index-lives]]
- **map:** [[map]]

## Question

The six weather configurations are declared, buildable and clear `check` with nothing blocking —
[[w28-author-bsm1-dynamic-runs]] — and none has been integrated. Each is fourteen days from the
100-day steady state the two stabilisation runs produce, which makes the protocol a chain of runs
joined at the handoff [[w23-per-model-run-tier-values]] proved round-trips, not eight independent
ones.

Two things are unmeasured. Whether fourteen forced days cost what a hundred constant ones do —
[[w27-reach-tier-1-by-the-protocols-own-run]] bought 100 days for 32 seconds against a constant
input, and a file changing every fifteen minutes is a different problem for a BDF integrator, as
are the declared tolerances w27 left alone. And whether the trajectories are right, which is what
the tier-2 and tier-3 bars ask and what [[w30-where-a-performance-index-lives]] must land first,
since an index is computed over the window rather than read off the end of the run.

**Open loop is the whole of what is takeable here.** Every tier above 1 on the *closed* loop needs
the benchmark's sensor and actuator dynamics — response lags, 2.5%-of-range noise, the non-ideal
aeration actuator — which the map still holds as fog: no vocabulary, no instances, and no decision
on whether a lag is a model family, a property of the sensor, or something the binding layer
applies. Compare open loop against `ring_test.csv`, not the published Appendix values, for storm
and rain.
