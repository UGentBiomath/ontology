# BSM1 reference corpus

Benchmark Simulation Model no. 1 — the model definition, its influent data, and the
published results a reimplementation has to hit. This is reference data, not ontology:
nothing here is imported by `ontology/index.ttl` and neither `validate.sh` nor
`test-cqs.sh` reads it.

## Source

Pons M.N., Alex J., Benedetti L., Copp J.B., Gernaey K.V., Jeppsson U., Nopens I.,
Rosen C., Steyer J.P. and Vanrolleghem P.A. (2014). *Benchmark Simulation Model no. 1
(BSM1)*. IWA Task Group on Benchmarking of Control Strategies for WWTPs. 57 pp.
Copyright © 2014 the named authors.

Every number in `parameters.json`, `steady_state.csv` and `reference_results.csv` is
transcribed from that document. Section and table references are carried in the
`$comment` fields of `parameters.json`; the results files record their appendix in the
`source` column (`matlab` = Appendices 4 and 5, Jeppsson's Matlab/Simulink runs of
27–28 March 2008; `fortran` = Appendix 2).

The PDF is **not** vendored here. It carries a bare copyright notice with no licence
grant, so it is cited rather than redistributed. A copy is in JD's Zotero library
(item key `L2LAAKAV`, title "BSM1 spec document").

A second source arrived after the first pass: the **reference implementation from Lund
University** (Dept of Industrial Electrical Engineering and Automation, by Ulf Jeppsson and
Christian Rosen) — the Matlab/Simulink + C MEX distribution that produced the Appendix 4 and 5
results, sitting at `BSM1/` in this working tree. It is the executable authority where the
document is ambiguous, and it supplied the sensor noise signal, the controller offsets and the
actuator saturation limits, none of which the specification contains. It is **not committed**:
20 MB under an academic-use letter with no redistribution grant (see `LICENSES.md`). Only the
two derived artifacts below are.

The three influent files were supplied by JD. Their names and column order match the
spec exactly, and `Inf_dry_2006.txt` reproduces the published Influent Quality Index to
all eight printed digits (see *Verification*), so they are the canonical files. Their
licence is likewise unstated — the BSM1 distribution publishes them for the express
purpose of implementing the benchmark, but no terms accompany them.

**The `Si` column of the rain and storm files is restored, not as supplied.** As supplied
both carried a constant 30 g COD·m⁻³ while every other component was scaled by the
dry-to-weather flow ratio. S_I is inert and soluble, so rain and stormwater dilute it like
anything else: the benchmark's own files carry `S_I(t) = 30 · Q_dry(t)/Q_weather(t)` on
every diluted row — 197 in rain, 71 in storm. That is the column here, recomputed from the
`Q` columns of these files alone, and it agrees with the reference implementation's
`raininfluent.ascii` and `storminfluent.ascii` to 4·10⁻⁸ relative. Nothing else differs
between the two sets.

`Salk` is a constant 7 mol HCO₃⁻·m⁻³ in all three weathers and is meant to be: the
reference implementation's `convert.m` writes that column as a constant rather than
reading one from its data files.

`LICENSES.md` records all three, under *Reference data*.

## Files

| File | Contents |
|------|----------|
| `parameters.json` | Plant dimensions, ASM1 stoichiometry and kinetics at 15 °C, Takács settler parameters, both control loops with their tuning, sensor and actuator models, effluent limits, EQI weights, cost coefficients, evaluation protocol |
| `steady_state.csv` | 13 ASM1 states plus TSS at influent, reactor inlet, reactors 1–5, settler underflow and effluent; TSS per settler layer; flows and derived plant quantities. Open and closed loop |
| `reference_results.csv` | Published dynamic results over the evaluation window: effluent averages, IQI/EQI, sludge production, energy, OCI, 95th percentiles, violation days/percentages/counts, and closed-loop controller performance. Three weather files × open and closed loop |
| `Inf_dry_2006.txt`, `Inf_rain_2006.txt`, `Inf_strm_2006.txt` | 14 days of influent at 15-minute resolution, 1345 rows each. Columns `t Si Ss Xi Xs Xbh Xba Xp So Sno Snh Snd Xnd Salk Q`, concentrations in g·m⁻³, flow in m³·d⁻¹, time in days |
| `sensor_noise.csv.gz` | The two noise channels the default control strategy uses, from the reference implementation's `sensornoise.ascii`: 20161 rows, t = 0…14 d at 1-minute steps, zero-mean unit-variance. Multiply by 2.5% of the sensor's range maximum and add to the lagged signal |
| `ring_test.csv` | Inter-implementation spread from the 2009 BSM1 ring test — WEST, FORTRAN, Matlab, SIMBA and GPS-X on the same protocol. min/max/mean/range per metric plus the Matlab column on its own. Covers the steady state (per-location states, `weather = steady`), open loop, and closed loop with both noisy and ideal sensors |

The CSVs are long-format and share metric names, so a run's output joins against them
directly.

## Conventions

**Settler layers are numbered bottom-up**, m = 1 at the bottom to m = 10 at the top,
with the feed entering layer 6. This is the spec's own convention (§2.3.3, Tables 7–8) and
`parameters.json` and `steady_state.csv` follow it throughout. Both of the other sources
number top-down: Appendices 4 and 5 print "Settler internal (1 is top layer)", and the
reference implementation sets `feedlayer = 5` with `nooflayers = 10`. Same tank, reversed
index; those rows were flipped on the way in.

**Steady-state values come from Appendices 4 and 5**, not from Tables 6–8. The tables
are the same numbers rounded to three significant figures.

**`Q` at `settler_underflow`** is Qr + Qw = 18831 m³·d⁻¹, derived from eq. 30 rather
than printed in the appendix.

**Violation rows appear only where the document prints them.** The Matlab appendices
print a limit only when it was crossed, so an absent row means no violation — the
FORTRAN table in Appendix 2 states the zeros explicitly for the open-loop dry case and
they are carried here.

## Evaluation protocol

1. Stabilise for 100 days on the constant influent (`influent_constant` in
   `parameters.json` — the flow-weighted averages of the dry-weather file), closed
   loop, no measurement noise. Or solve for steady state directly. Ten times the sludge
   age is deemed sufficient.
2. Run 14 days on `Inf_dry_2006.txt` to set up the dynamics. Discard; keep the final
   state as the initial condition for step 3.
3. Run 14 days on the weather file under test. **Evaluate over days 7–14 only.**
4. Sample at 15-minute intervals and integrate by rectangle (zero-order hold). Averages
   are flow-weighted: `Z̄ = ∫Q·Z dt / ∫Q dt`.
5. A violation is counted each time a limit is crossed from below.

Open loop holds Qint = 55338 m³·d⁻¹ and KLa₅ = 84 d⁻¹. Closed loop runs both PI
controllers with noisy sensors; its steady state (step 1) uses ideal sensors and
actuators.

## Verification

The transcription was checked by reconstructing every derived quantity from the
individual states it is defined over — TSS, CODtot, BOD5, Kjeldahl N, total N and OCI,
at each steady-state location and in each of the six dynamic runs. All 60 identities
close to within 0.2%, which is the rounding in the printed source.

Integrating the influent files under the protocol above reproduces the published
Influent Quality Index for dry weather exactly (52081.3952 kg poll.units·d⁻¹), which
pins the influent file, the EQI weighting, the evaluation window and the integration
rule all at once. It is the cheapest end-to-end check available and worth running first
in any reimplementation.

## What the ring test says about the numeric bar

Five independent implementations run the same protocol in `ring_test.csv`. Their spread is the
honest tolerance — matching any single column to four digits is not the target.

| Quantity | Spread across implementations |
|----------|-------------------------------|
| Effluent quality index (EQI) | 0.8–1.5% |
| Operational cost index (OCI) | 0.2–2.6%, with one closed-loop rain outlier at 11% |
| Effluent average concentrations | under 1% for most states; ammonia 2–9% |
| Steady-state values | 0.01% median, 0.6% worst — far tighter than anything dynamic |
| **Violation counts** | **30–95%** — closed-loop storm total N ranges from 4 to 8 |

Violation counts are not a reproducible target. They are integer counts of threshold crossings
on a noisy signal, so a fractional difference in the trajectory moves them by whole units. Hold
the aggregate indices tightly and treat violation counts as order-of-magnitude agreement.

Checking the published Matlab column of `reference_results.csv` against the band it belongs to:
223 of 252 values land inside. The 29 that do not are not scattered — see the next section.

## Corrections the reference implementation forced

- **KLa₅ saturates at 360 d⁻¹, not 240.** Section 5.1 constrains KLa₅ to 0–10 h⁻¹, but the code
  that produced the published results uses `KLa5_max = 360`, and the published KLa₅ range
  exceeds 240. `parameters.json` takes 360 and records the conflict.
- **The PI controllers carry an output offset** — 144 d⁻¹ for oxygen, 18500 m³·d⁻¹ for nitrate
  — that the specification never mentions. Without it the controllers start far from setpoint.
- **The nitrate anti-windup constant is 0.015 d.** Appendix 3's 1.015 d is a typo; the code
  settles it.
- **Reactor and settler initial conditions in the code differ from the appendix** in the fifth
  or sixth significant figure. Both are the same steady state; the CSVs keep the published
  values.

## The open-loop storm results are stale

For dry weather the two sources agree to the last printed digit — Appendix 4's Matlab column and
the ring test's Matlab column are the same run. For **open-loop storm** they are not: effluent
flow still matches to seven digits, so the hydraulics and the influent file are identical, but
every water-quality number differs by 0.2–6%, and EQI by 2.2% (8197.72 published against 8021.73
in the ring test). Open-loop rain shows the same effect on three metrics.

The 2009 ring test is the later run and the one five implementations were checked against.
Where the two disagree, prefer `ring_test.csv`. `reference_results.csv` keeps the published
Appendix values so the document stays citable, and the `matlab` column of `ring_test.csv`
carries the newer figure alongside the band.

Closed loop is unaffected: every published closed-loop value sits inside the ring-test band.

## Gaps

Sourced from the sources above; the following could not be:

- **`First_day.txt`** — the open-loop first-day trajectory at 15-minute resolution,
  offered by the spec as an implementation check. Only the steady state it starts from
  is in the document.
- **Effluent time series.** Only aggregates over days 7–14 are published; there is no
  reference trajectory to compare against point by point.
- **Published rain-weather IQI is wrong.** Both appendices print 52081.3952
  kg poll.units·d⁻¹ for rain — the dry-weather value. The rain file integrates to
  52253.8005. Use the computed value; the effluent quality numbers for rain are
  unaffected.
- **Published storm-weather IQI is 0.14% off.** 54061.497 published against 54139.400
  computed, under either rectangle convention. Unexplained; too small to be a wrong
  file, too large to be rounding. The ring test's storm IQI spans 54061–54139, so both
  numbers sit inside the implementation spread.
- **Controller performance rows are excluded from `ring_test.csv`.** The FORTRAN and SIMBA
  entries implement different controllers (discrete PI at K = 180000 and K = 8000 against the
  reference K = 10000), so that block measures strategy differences, not implementation spread.
