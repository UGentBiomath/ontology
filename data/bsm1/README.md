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

The three influent files were supplied by JD. Their names and column order match the
spec exactly, and `Inf_dry_2006.txt` reproduces the published Influent Quality Index to
all eight printed digits (see *Verification*), so they are the canonical files. Their
licence is likewise unstated — the BSM1 distribution publishes them for the express
purpose of implementing the benchmark, but no terms accompany them.

`LICENSES.md` records both, under *Reference data*.

## Files

| File | Contents |
|------|----------|
| `parameters.json` | Plant dimensions, ASM1 stoichiometry and kinetics at 15 °C, Takács settler parameters, both control loops with their tuning, sensor and actuator models, effluent limits, EQI weights, cost coefficients, evaluation protocol |
| `steady_state.csv` | 13 ASM1 states plus TSS at influent, reactor inlet, reactors 1–5, settler underflow and effluent; TSS per settler layer; flows and derived plant quantities. Open and closed loop |
| `reference_results.csv` | Published dynamic results over the evaluation window: effluent averages, IQI/EQI, sludge production, energy, OCI, 95th percentiles, violation days/percentages/counts, and closed-loop controller performance. Three weather files × open and closed loop |
| `Inf_dry_2006.txt`, `Inf_rain_2006.txt`, `Inf_strm_2006.txt` | 14 days of influent at 15-minute resolution, 1345 rows each. Columns `t Si Ss Xi Xs Xbh Xba Xp So Sno Snh Snd Xnd Salk Q`, concentrations in g·m⁻³, flow in m³·d⁻¹, time in days |

Both CSVs are long-format (`…,metric,value,unit`) so a run's output can be joined
against them directly.

## Conventions

**Settler layers are numbered bottom-up**, m = 1 at the bottom to m = 10 at the top,
with the feed entering layer 6. This is the spec's own convention (§2.3.3, Tables 7–8)
and it is what `steady_state.csv` uses. Appendices 4 and 5 print the same layers
top-down under the heading "Settler internal (1 is top layer)"; those rows have been
reversed on the way in.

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

## Gaps

Sourced from the document; the following could not be:

- **`sennoise.asc`** — the 25-column normally-distributed noise signal, 14 days at
  1-minute sampling, linearly interpolated. The closed-loop dynamic results were
  produced with it (oxygen sensor on column 1, nitrate on column 2). Without it the
  published closed-loop numbers are approachable but not exactly reproducible. It is
  distributed separately by the IWA Task Group.
- **`First_day.txt`** — the open-loop first-day trajectory at 15-minute resolution,
  offered by the spec as an implementation check. Only the steady state it starts from
  is in the document.
- **Effluent time series.** Only aggregates over days 7–14 are published; there is no
  reference trajectory to compare against point by point.
- **Nitrate controller anti-windup time constant.** Appendix 3 prints τt = 1.015 d;
  Appendix 5 prints Tt = 0.015 d in all three weather runs. `parameters.json` takes
  0.015 d.
- **Published rain-weather IQI is wrong.** Both appendices print 52081.3952
  kg poll.units·d⁻¹ for rain — the dry-weather value. The rain file integrates to
  52253.8005. Use the computed value; the effluent quality numbers for rain are
  unaffected.
- **Published storm-weather IQI is 0.14% off.** 54061.497 published against 54139.400
  computed, under either rectangle convention. Unexplained; too small to be a wrong
  file, too large to be rounding.
