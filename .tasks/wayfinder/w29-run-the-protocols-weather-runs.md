# Run the protocol's weather runs

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Jean-David Therrien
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

## Resolution — 2026-08-27

The protocol is now declared as the chain it is, run as one, and scored. Tier 3 clears
everywhere; tier 2 does not, and the rain and storm misses have a single named cause that is
not the simulator.

### The chain is declared between configurations, not between runs

A configuration cannot name a parameter set no run has produced yet, so a protocol cannot be
stated by pointing each leg at the values it starts from. `wf:continuesFrom` relates a run
configuration to the configuration whose run leaves the state it starts at, and `extract`
resolves it the other way round: the predecessor, the runs recorded of it, and what those runs
produced. The values appear once the earlier leg has been run and not before.

No sequence or protocol entity was minted. One would restate the closure of the edges and could
then disagree with it — the argument [[w7-simulation-as-activity-domain]] made against a result
class, [[w8-control-and-actuation-domain]] against a control-loop class, and
[[w9-executable-binding-domain]] against a declared recycle.

A predecessor no run has been recorded of blocks, and so does one with several runs recorded:
two runs of one configuration each offer their own final state and nothing ranks them. While a
leg waits on its predecessor, `check` reports that one fact and suppresses the 195 missing
initial conditions it causes, which would otherwise bury it.

BSM1 grew two warm-up configurations and lost six declared initial states: only the two
stabilisation configurations still state where they start. Ten configurations, five per loop.
The three weather files branch off the one warm-up, so the open-loop protocol is five legs.

### What a forced fortnight costs

Fourteen forced days cost **twenty times** what a hundred constant ones do: 375 s against 32 s,
about 27 s per forced day. The five-leg open-loop chain is **1554 s**.

The zero-order hold is not the driver. Capping `max_step` at one 15-minute interval left the
right-hand-side count identical at 71954, so the solver was already stepping below the interval;
segmenting the integration at the hold's breakpoints saved 3%. The lazy restart-at-every-
breakpoint optimisation is refused on measurement.

The declared tolerances cost about half the time and buy nothing measurable. Over two forced
days: 1e-8/1e-10 in 53.4 s at 141443 evaluations; 1e-6/1e-8 in 27.3 s with a worst state
deviation of 0.018%; 1e-5/1e-7 in 18.8 s at 0.043%. Both deviations sit two orders under the
tier-1 gate and inside the tier-2 band, so loosening them is available and was not taken —
[[w27-reach-tier-1-by-the-protocols-own-run]] chose 1e-8/1e-10 deliberately and nothing here
argues against it. Recorded as a lever, not spent.

### The bar, open loop

**Tier 3 passes.** All nine 95th percentiles are within 7% of the Matlab column against a 25%
bar, and seven of the nine sit inside the ring-test band outright.

**Tier 2 does not.** 29 of 99 metrics land inside the band. Dry weather is close and biased one
way: every effluent average within 3.9%, particulates low (X_BH −3.7%, X_S −5.5%, TSS −3.3%)
and the aggregates that read them low with them (BOD5 −3.3%, N_Kj −3.3%, S_NH −3.8%), EQI −2.1%,
OCI +0.4%. That is a real gap and it is this simulator's to close.

Everything the run's own inputs fix is exact: aeration, pumping and mixing energy, mean flow,
external carbon, and dry-weather IQI to all printed digits.

### Rain and storm are the influent files, not the plant

Effluent S_I comes out at exactly 30 g COD/m3 for all three weathers. S_I is inert and soluble,
so effluent S_I is influent S_I, and every vendored file carries a constant column of 30.

In `Inf_rain_2006.txt` and `Inf_strm_2006.txt`, exactly two columns are never diluted: `Si` and
`Salk`. Every other component scales by precisely `Q_dry(t)/Q_weather(t)` on every diluted row —
197 rows in rain, 71 in storm. Storm's `Xi`, `Xs`, `Xbh` and `Xnd` depart from that on 20 rows,
which is the specified first-flush resuspension rather than a defect.

The ring test's own numbers say the implementations that produced them dilute S_I: 30 scaled by
the dry-to-weather mean flow ratio is 22.88 for rain and 26.30 for storm, against reported bands
of 22.80–22.87 and 26.28–26.33.

That single column explains the rain and storm misses as one fault. S_I is 30 of roughly 48
g COD/m3 at the effluent, so carrying it undiluted inflates effluent COD (+10.5% rain, +3.1%
storm — the only two averages that came out high while every other component came out low) and
inflates IQI through its COD weight (+0.33% and +0.14%, the only two tier-0 misses). Dry weather
has no dilution and is untouched, which is why dry alone reproduced IQI exactly.

Unsettled, and left for the ticket that closes tier 2: whether the official file dilutes S_I
per row or by one window-constant factor. A per-row load-preserving column time-averages to
25.52 over the scored window, not 22.84; the flow-ratio-of-means gives 22.88. The gap between
them is Jensen's, and which side the real file sits on needs the plant's own dynamics. `Salk`
is a separate question — rainwater carrying alkalinity may well be deliberate.

### What landed

`core/simulation.ttl` gained `wf:continuesFrom`. `examples/bsm1-benchmark.ttl` gained two
warm-up configurations and lost six declared initial states. `extract` resolves the chain,
`build` takes the inherited sets alongside the configuration's own, `check` refuses a
predecessor that has been run zero or several times. `pipeline.protocol` runs a chain, recording
each leg before the next is extracted, which is the only thing that resolves the handoff.
`scripts/bsm1_protocol.py` drives the open-loop protocol and scores it against the ring test.

Three competency questions, each mutation-verified: what a continued leg starts from, that no
chain of legs loops, and that a continued leg does not restate a start its predecessor already
supplies. `cq204` and `cq206` follow the count from eight configurations to ten. Both gates
green; 45 tests pass, one of which now runs the dry open-loop chain end to end against the
ring-test band.

**Open loop is the whole of what was takeable, as the question said.** The closed loop still
waits on the benchmark's sensor and actuator dynamics, which the map holds as fog.
