# Run the protocol's closed-loop legs

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (closed 2026-08-28)
- **blocked by:** —
- **map:** [[map]]

## Question

Five of the ten configurations have never been integrated past their first leg. The closed loop
matched all 110 published steady-state values in [[w27-reach-tier-1-by-the-protocols-own-run]],
and [[w29-run-the-protocols-weather-runs]] and [[w32-close-tier-2-on-the-open-loop]] then took
the *open* loop through the whole chain and scored it. Nothing has run the closed loop's warm-up
or its three weather legs.

Everything they need is authored. `wf:bsm1_steadyClosedLoopConfiguration` chains through
`wf:bsm1_dryWarmupClosedLoopConfiguration` to one scored configuration per weather file; the two
PI controllers carry their gains, integral and tracking times, offsets and saturation limits;
and the closed loop reports sixteen indices the open loop does not — five error statistics per
loop and three per manipulated variable — each with an index binding in
`ontology/examples/bsm1-benchmark.ttl`. None of the sixteen has ever been evaluated.

The ring test reports the closed loop **twice**: once on ideal sensors and once on the noisy
ones the protocol names, as the `sensors` column of `data/bsm1/ring_test.csv`. The plant as
authored has no sensor between the tank and the controller and no actuator between the
controller and the blower, so what it runs is the **ideal** column, and that is the band to
score against. The noisy column needs a domain that does not exist and is
[[w36-the-benchmarks-sensors-and-actuators]]'s.

What running has to establish:

- Where the five closed-loop legs land against `closedloop/*/ideal`, on the same footing the
  open loop is scored on, and what the chain costs.
- Whether the sixteen controller indices evaluate at all, and what they come out at. The ring
  test reports none of them, so the only reference is the published Matlab column — which is a
  **noisy** run. A gap there is expected, and is evidence for the sensor domain rather than a
  fault in the plant.
- Whether the nitrogen signature [[w33-why-the-plant-over-nitrifies]] is chasing survives a loop
  that holds oxygen at a setpoint instead of a fixed transfer coefficient. Same plant, and the
  fault has a different lever on it.


## Resolution — 2026-08-28

The closed loop runs the whole protocol and scores **41 of 99** against the ring test's ideal-
sensor column — 15/33 dry, 10/33 rain, 16/33 storm — where the open loop scores 42 of 99. Five
legs in 1537 s against the open loop's 1554 s: two PI controllers, four extra states and sixteen
extra indices cost nothing measurable.

### The oxygen loop holds, and the plant over-nitrifies anyway

Mean effluent oxygen lands within **0.02%** of the published value in all three weathers. The
controller does what it is for: kLa is no longer the 84/d the open loop pins it at but whatever
holds S_O at 2 g/m3 against a load that doubles over a day.

The nitrogen signature is unmoved.

| | dry | rain | storm | open loop, same three |
|---|---|---|---|---|
| S_NH | −6.1% | −9.7% | −11.7% | −6.5 / −9.4 / −10.8 |
| S_NO | +0.8% | +2.2% | +2.0% | +1.8 / +3.1 / +3.3 |
| X_BA | +1.6% | +3.7% | +4.3% | +2.5 / +4.7 / +5.4 |
| N_Kj | −3.5% | −5.7% | −7.0% | — |
| X_S | −1.8% | −3.8% | −4.5% | −2.5 / −4.6 / −5.1 |
| EQI | −1.1% | −2.2% | −2.6% | −2.1 / −3.3 / −4.0 |

Two loops that supply oxygen by different means over-oxidise ammonia by the same amount and
grow the same excess autotrophs. That is worth something to
[[w33-why-the-plant-over-nitrifies]]: whatever is wrong is not the oxygen the tank is given.
A fault in the transfer model, in the aeration parameters or in the open loop's fixed kLa would
have to change when a controller takes the handle, and it does not.

The three sludge indices repeat [[w34-sludge-production-reads-the-windows-ends]]'s signature at
its own magnitudes — +0.4% dry, +7.9% rain, −1.4% storm — as expected from a term that is missing
rather than mis-valued.

### All sixteen controller indices evaluate, and fifteen are the ideal case of a noisy reference

The ring test reports no controller metric, so the only reference is the published Matlab column,
and that run has sensor noise where this one has none. Every error statistic comes out **below**
the published value, which is the direction ideal sensors predict — a loop that sees the true
state instantly tracks it more closely than one reading a lagged, noisy measurement:

| | oxygen | nitrate |
|---|---|---|
| Integral absolute error | −55 to −61% | −15 to −16% |
| Mean absolute error | −55 to −61% | −15 to −16% |
| Error standard deviation | −47 to −52% | −11 to −13% |
| Maximum error | −34 to −37% | −3 to −28% |

Both means are the mean of the manipulated variable, within 1.0–3.5%. Both sample-to-sample
changes come out 30–76% low, which is the same absence read from the other end: the reference's
handle jitters between samples because its measurement does.

**One is a definition fault, not a sensor one.** The benchmark's "standard deviation of MV" is
`std(delta(KLa5))` — the spread of the variable's *increments*, not of the variable. Ours is 145%
to 545% high because a handle tracking a diurnal load has a wide spread and small increments.
Raised as [[w37-the-manipulated-variables-statistics-are-over-its-increments]], which is the
second sighting of the shape w34 found.

### What running cost, and what it did not surface

`check` cleared all five legs with nothing blocking, so no configuration needed touching.
`scripts/bsm1_protocol.py` gained a `--loop` and reads the ring test's `sensors` column, which it
had been ignoring — harmless while only the open loop ran, since its rows are all `n/a`, and
ambiguous the moment a closed-loop metric appears twice. The controller indices print against
the Matlab column separately, because a band the ring test never reported cannot be a gate.

Three maxima are bit-identical between dry and storm. The weather files diverge from dry at day
8.375 and 8.8125 and the window opens at day 7, so both extrema sit in the stretch the two files
share. Checked, benign.

The warm-up leg writes a 347 MB sample file against 2.3 MB for each scored leg: it declares no
output step, having nothing to report, so `record` writes every step the solver takes. The open
loop does the same. Nobody has decided whether a leg that reports nothing should be sampled at
all.

## Re-scored 2026-08-29

The 41/99 above was scored under the settler that
[[w33-why-the-plant-over-nitrifies]] replaced, and the closed loop had not run since. Re-run
as part of [[w34-sludge-production-reads-the-windows-ends]]'s verification, on the current
settler and the sludge production this ticket's successor corrected: **83/99**, ideal sensors,
three weathers. Dry 29/33, rain 26/33, storm 28/33.

Sixteen misses remain, none of them solids inventory. Storm carries three sludge indices
about 0.1% above a band roughly 30 kg wide, and every sludge index in every weather reads
0.06–0.10% above the Matlab column — a systematic sliver that clears the wide bands and not
the narrow ones. Aeration energy on dry and rain sits 0.01% above a band whose maximum is the
Matlab value itself, and pumping energy 0.02% below one whose minimum is.
