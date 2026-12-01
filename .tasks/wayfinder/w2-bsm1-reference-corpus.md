# Assemble the BSM1 reference corpus

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** —
- **map:** [[map]]

## Question

Nothing to decide; the validation gate is blocked until this exists. Get the authoritative
BSM1 definition and its published results into the repo, with provenance and licence
recorded the same way `LICENSES.md` records an ontology import.

Needed:

- The BSM1 specification itself — plant dimensions, flow rates, the ASM1 parameter set at
  15 °C, the Takács settler parameters and layer count, both control loops with their tuning.
- The three influent files (dry, rain, storm) — 14 days at 15-minute resolution.
- The published steady-state table: 13 ASM1 states across the five reactors plus the settler.
- The published dynamic results: effluent averages, effluent quality index, violation counts,
  per weather file, open and closed loop.
- The evaluation protocol — the 100-day stabilisation run, the 14-day evaluation window, and
  exactly how EQI and violations are computed.

Record what could not be sourced. The answer names where each artifact landed, its licence,
and any number the map will have to treat as unavailable.

## Resolution

The authoritative source is Pons et al. (2014), *Benchmark Simulation Model no. 1 (BSM1)*,
IWA Task Group on Benchmarking of Control Strategies for WWTPs, 57 pp — in JD's Zotero as
`L2LAAKAV`. It carries everything the ticket asked for: plant layout, ASM1 at 15 °C, the
Takács settler, both control loops with tuning, the steady state, the published dynamic
results for all three weather files in open and closed loop, and the evaluation protocol.

Landed under `data/bsm1/`:

- `parameters.json` — plant dimensions, ASM1 stoichiometry and kinetics, settler parameters,
  both PI loops with gains and anti-windup constants, sensor and actuator models, effluent
  limits, EQI weights, cost coefficients, evaluation protocol.
- `steady_state.csv` — 13 states plus TSS at influent, reactor inlet, reactors 1–5, settler
  underflow and effluent; TSS per settler layer; flows and derived plant quantities. Open and
  closed loop, at the full precision of Appendices 4–5 rather than the 3-figure tables.
- `reference_results.csv` — effluent averages, IQI/EQI, sludge production, energy, OCI, 95th
  percentiles, violation days/percentages/counts, and closed-loop controller performance,
  for dry/rain/storm × open/closed loop. Open-loop dry also carries the FORTRAN column.
- `README.md` — provenance, licence status, conventions, the protocol, and the gaps.
- The three influent files, already present, verified canonical.

**Licence: none stated, for either the document or the influent files.** The PDF carries a
bare 2014 copyright with no grant, so it is cited and not vendored. Recorded in `LICENSES.md`
under a new *Reference data* section, with the note that publishing this repository with the
influent files needs a licence check first.

**Verified, not just transcribed.** Every derived quantity was reconstructed from the states
it is defined over — TSS, CODtot, BOD5, Kjeldahl N, total N, OCI — at each steady-state
location and in each of the six dynamic runs: 60 identities, all closing within the printed
rounding. Separately, integrating `Inf_dry_2006.txt` under the protocol reproduces the
published dry-weather Influent Quality Index to all eight printed digits. That single check
pins the influent file, the EQI weighting, the evaluation window and the integration rule
simultaneously, and is the cheapest first target for any reimplementation.

**Unavailable, and what it costs:**

- ~~`sennoise.asc`, the 25-column sensor noise signal.~~ **Resolved** — JD added the Lund
  reference implementation, which carries it. See [[w10-bsm1-sensor-noise-signal]], which also
  brought the 2009 ring test and with it a corrected view of the numeric bar.
- `First_day.txt` and any effluent time series. Only aggregates over days 7–14 are published,
  so the numeric bar is aggregate-level; there is no reference trajectory to match point by
  point.
- Nitrate controller anti-windup constant is printed two ways (1.015 d in Appendix 3,
  0.015 d in all three Appendix 5 runs). Taken as 0.015 d.
- The published rain-weather IQI is the dry-weather value copied — a misprint. The true value
  is 52253.8005 kg poll.units·d⁻¹. The published storm IQI is 0.14% off the computed value
  under either rectangle convention, unexplained. Effluent-side numbers are unaffected in
  both cases.
