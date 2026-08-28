# Close tier 2 on the open loop

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:**
- **map:** [[map]]

## Question

[[w29-run-the-protocols-weather-runs]] ran the open-loop protocol as the chain it is and scored
it against `ring_test.csv`. Tier 3 cleared; tier 2 did not, with 29 of 99 metrics inside the
band. Two separate faults sit underneath that, and only one of them is the simulator's.

**The influent files.** Effluent S_I comes out at exactly 30 g COD/m3 for every weather, because
`Inf_rain_2006.txt` and `Inf_strm_2006.txt` never dilute their `Si` and `Salk` columns while
scaling every other component by exactly `Q_dry(t)/Q_weather(t)`. The implementations behind the
ring test do dilute S_I: 30 scaled by the dry-to-weather mean flow ratio gives 22.88 for rain and
26.30 for storm, against reported bands of 22.80–22.87 and 26.28–26.33. Since S_I is 30 of
roughly 48 g COD/m3 at the effluent, the undiluted column is a complete account of the rain and
storm outliers — effluent COD high (+10.5%, +3.1%) while every other component reads low, and IQI
outside the band by +0.33% and +0.14% when dry weather reproduces it to all printed digits.

What is unsettled is which correction the official file carries. A per-row load-preserving column
time-averages to 25.52 over the scored window; the flow-ratio-of-means gives 22.88. The gap
between them is Jensen's, and choosing needs the plant's own dynamics rather than arithmetic over
the file. `Salk` is its own question: rainwater carrying alkalinity may be deliberate, and the
ring test's rain S_ALK band (5.137–5.172 against our 4.89) has to be explained either way.
Whatever is decided, `data/bsm1/README.md` has to record what the vendored files hold and how
they differ from the ones the ring test was run on.

**The dry-weather bias.** Dry weather needs no dilution and still misses the band, one way:
particulates low (X_BH −3.7%, X_S −5.5%, TSS −3.3%) and every aggregate that reads them low with
them (BOD5 −3.3%, N_Kj −3.3%, S_NH −3.8%), EQI −2.1%, OCI +0.4%. Tier 1 is met to ≤1% on the
steady state, so this is a dynamic error, not a plant error: something about how the forced
trajectory is integrated, sampled or aggregated loses solids that a correct run keeps. The
suspects w29 did not separate are the settler under forcing, the zero-order hold's rectangular
integration rule at the evaluation stage, and the warm-up leg being one fortnight rather than
however many the benchmark's implementations actually needed to reach a repeating cycle.

Tier 2 is the last bar the open loop can be held to without the sensor and actuator dynamics the
map still holds as fog, so this is what open-loop reproduction comes down to.

## Notes

- `scripts/bsm1_protocol.py` runs and scores the whole chain; five legs, 1554 s.
- Loosening the declared tolerances from 1e-8/1e-10 to 1e-6/1e-8 halves the cost at a worst
  state deviation of 0.018%, which is two orders under this bar. w29 measured it and left it
  unspent; it is available if the iteration here needs to be faster.
