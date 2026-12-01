# Close tier 2 on the open loop

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Jean-David Therrien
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

## Resolution — 2026-08-28

Both faults are one fault. The benchmark's effluent averages are flow-weighted, and reading
them as time averages is what makes the vendored influent files look wrong *and* what makes
dry weather look biased.

### The official influent files dilute S_I per row, and S_ALK not at all

`BSM1/influent_files/` holds the Lund reference implementation's own influent data.
`raininfluent.ascii` and `storminfluent.ascii` carry a varying `Si` column — 10.0 at the
rain minimum, 7.708 at the storm minimum — and it is exactly `30 · Q_dry(t)/Q_weather(t)`
on every row, to 5e-9 absolute. Per row, not one window-constant factor.

`S_ALK` is not a second fault. `convert.m` builds the state vector with
`ones(m,1)*7` in the alkalinity column for all three weathers, so the vendored files'
undiluted `Salk` is what the benchmark specifies.

Column by column against the vendored files, `Si` is the *only* difference: every other
column matches to <1e-7 (one storm `Q` value differs by 1e-5, text rounding). The vendored
files also carry a wrap-around row at t=14 the ascii files do not.

`S_I = 30·Q_dry(t)/Q_w(t)` recomputed from the `Q` columns of the files already in git
reproduces the official column to 4e-8 relative — the fix needs nothing from the
non-redistributable `BSM1/` tree.

The arithmetic that made this look unsettled resolves the same way as the dry bias. Over
days 7–14 the restored column's *flow-weighted* mean is 22.874 (rain) and 26.298 (storm),
against effluent bands of 22.80–22.87 and 26.28–26.33. Its *time* average is 25.51 and
28.31. The reported quantity is the flow-weighted one.

### Every mean concentration is declared as the wrong statistic

`perf_plant.m` computes each effluent average as `load/flow` — it prints them under
"Effluent average concentrations based on load" — and `data/bsm1/README.md` has recorded
the rule since w2: `Z̄ = ∫Q·Z dt / ∫Q dt`. Every `wf:MeanConcentration_*` in
`domain/performance.ttl` declares `wf:TimeAverage` over the bare concentration.

Rescoring the recorded dry open-loop trajectory under the flow-weighted rule (the
trajectory does not depend on how it is read, so this is what a corrected pipeline
reports):

| | declared | flow-weighted | band |
|---|---|---|---|
| TSS | −3.28% | **+0.06%** | in |
| X_I | −3.25% | **+0.10%** | in |
| COD | −1.18% | **−0.00%** | in |
| BOD5 | −3.33% | −0.43% | |
| X_BH | −3.74% | −0.46% | |
| X_S | −5.52% | −2.48% | |
| X_ND | −5.42% | −2.33% | |

Everything the ticket listed as "particulates low, and every aggregate that reads them low
with them" is the statistic, not the plant.

Three other index definitions are wrong the same way, all read off `perf_plant.m`:
`wf:MeanFlow` stays a plain time average (correct today); `SludgeProductionForDisposal`
omits the change in solids inventory over the window that the reference adds to the wasted
load; and the reference's percentile is over the 15-minute samples, which the six scored
configurations already declare.

The reference settler is *not* a third fault worth acting on. It transports TSS alone and
reconstructs each particulate in the effluent as `X_i,feed(t) · TSS_top(t)/TSS_feed(t)`,
where w25 transports all thirteen components. Scoring our trajectory under the reference's
rule instead moves nothing by more than 0.3 percentage points (X_S −2.48% → −2.17%).

### What is left is one thing: the plant over-nitrifies

After flow-weighting, the whole remaining EQI gap is nitrogen. Decomposed by term against
the Matlab column: Kjeldahl N −170.5 kg PU/d, nitrate +28.9, and TSS, COD and BOD5 together
−0.1.

Effluent S_NH reads 4.450 against a band of 4.738–4.821 (−6.5%) and S_NO 8.984 against
8.797–8.860 (+1.8%). X_BA and X_P read +2.5% at the effluent where X_I and X_BH read zero,
so the autotroph inventory is high relative to the rest of the solids.

The plant has not reached the dynamic cycle. Reactor 5's X_BA falls from 149.80 at the
steady state through 145.3 (warm-up days 0–3.5) to 139.5 and 138.7 at the same weekday
phase of the scored fortnight — still dropping about 0.6% per week after 28 dynamic days,
which is the direction that leaves too many autotrophs and too little ammonia. Total solids
inventory, by contrast, is converged: −19.5 kg over the scored week on 24 275 kg.

### What landed

`data/bsm1/Inf_rain_2006.txt` and `Inf_strm_2006.txt` carry the diluted `S_I` column, and
`data/bsm1/README.md` records what the files hold and how the column was restored.

`core/evaluation.ttl` gained `wf:hasWeight` and an eighth statistic,
`wf:WeightedTimeAverage`: an index may state a second expression, read through the same
bindings, and only that statistic uses it. The weight's unit cancels, so it carries the same
exponents as a plain time average and the dimensional check passes through unchanged. The
eighteen mean concentrations in `domain/performance.ttl` weigh by the flow, which the plant
binds to the settler's effluent flow — the same slot `wf:MeanFlow` already read. Mean flow,
the quality indices and the loads and energies stay plain time averages, which is what
`perf_plant.m` computes them as.

Three competency questions, each mutation-verified: what an effluent average is taken over,
and the two halves of the pairing — no weight beside a statistic that ignores one, no
weighted average with nothing to weigh by. `cq211` already refused an unbound index symbol
and now covers the weight for free, since the weight is a symbol the index declares.
Both gates green: 224 competency questions pass, 204 sound.

### The bar, open loop

**42 of 99, from 29.** Every rain and storm miss the ticket named is closed: effluent S_I
lands in band for all three weathers (30, 22.85, 26.32), effluent COD lands in band for all
three, and IQI is exact for all three — the +0.33% and +0.14% tier-0 misses are gone. TSS is
in band for rain and storm and 0.06% outside it for dry. Tier 3 still passes everywhere.

What is left is one fault with one signature, and it grows with the weather:

| | dry | rain | storm |
|---|---|---|---|
| S_NH | −6.5% | −9.4% | −10.8% |
| S_NO | +1.8% | +3.1% | +3.3% |
| X_BA | +2.5% | +4.7% | +5.4% |
| X_P | +2.5% | +4.7% | +5.1% |
| X_S | −2.5% | −4.6% | −5.1% |
| EQI | −2.1% | −3.3% | −4.0% |

Raised as [[w33-why-the-plant-over-nitrifies]].

The sludge indices are a second, separate gap, raised as
[[w34-sludge-production-reads-the-windows-ends]]: the reference adds the change in the
plant's solids inventory over the window to the wasted load, and three indices here average
the wasted load alone. Adding the term post hoc moves rain from 2539.8 to 2366.1 kg/d,
**inside** its 2350–2433 band, and storm from 2564.9 to 2610.4 against 2586–2607.
