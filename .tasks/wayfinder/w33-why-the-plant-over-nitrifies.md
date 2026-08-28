# Why the plant over-nitrifies

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:**
- **map:** [[map]]

## Question

[[w32-close-tier-2-on-the-open-loop]] took the open loop to 42 of 99 metrics inside the
ring-test band and left one fault behind, with one signature in all three weathers:

| | dry | rain | storm |
|---|---|---|---|
| S_NH | −6.5% | −9.4% | −10.8% |
| S_NO | +1.8% | +3.1% | +3.3% |
| X_BA | +2.5% | +4.7% | +5.4% |
| X_P | +2.5% | +4.7% | +5.1% |
| X_S | −2.5% | −4.6% | −5.1% |
| EQI | −2.1% | −3.3% | −4.0% |

Too much ammonia is oxidised. Decomposing EQI by term against the Matlab column, the dry
gap is Kjeldahl nitrogen at −170.5 kg PU/d against +28.9 for nitrate, and TSS, COD and BOD5
together contribute −0.1: solids and carbon are right, nitrogen is not.

X_BA is the suspect the trajectory names. Reactor 5's autotrophs fall from 149.80 g COD/m3
at the open-loop steady state through 145.3 over the warm-up's first three and a half days
to 138.7 at the same weekday phase of the scored fortnight — still dropping about 0.6% a
week after 28 dynamic days, on a plant whose total solids inventory is converged to −19.5 kg
in 24 275 over the same week. Too many autotrophs is the direction that leaves too little
ammonia and too much nitrate, and X_P moving with X_BA is the decay-product signature of
the same thing.

What is unsettled is whether the transient is the protocol's or ours. The benchmark states
one warm-up fortnight from the steady state and its implementations reach the band from it,
so either their autotrophs settle faster than ours — which would make this an ASM1 or a
settler difference rather than a horizon — or the steady state we start from is not theirs
in the one state that matters. Tier 1 is met to ≤1% and 1% of X_BA is within the drift.

Rain and storm branch off the same warm-up, so they inherit the same excess and then wash
out harder, which is why the miss grows with the weather rather than being three faults.

## Notes

- A second warm-up fortnight costs about 375 s and would say directly whether the horizon
  is what is short. `scripts/bsm1_protocol.py` runs the chain.
- The declared tolerances buy a measured 0.018% at half the cost — available if iteration
  here needs to be faster, and still unspent since [[w29-run-the-protocols-weather-runs]].
- `data/bsm1/steady_state.csv` carries the published open-loop steady state per location,
  and `BSM1/openloop/olasm1init.m` carries the reference implementation's own.
