# Settle the sensor noise signal for closed-loop reproduction

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** —
- **map:** [[map]]

## Question

BSM1's published closed-loop dynamic results were produced with `sennoise.asc` — 25 columns
of independent unit-variance noise, 14 days at 1-minute sampling, linearly interpolated, with
the oxygen sensor drawing column 1 and the nitrate sensor column 2. The spec describes it but
does not contain it, and it did not come with the corpus assembled in
[[w2-bsm1-reference-corpus]].

Either obtain the file from the IWA Task Group distribution, or establish what the closed-loop
numeric bar becomes without it — which of the published closed-loop figures survive a
different noise realisation and which are realisation-specific. Effluent averages and EQI are
likely robust; violation counts and the controller variance figures are the ones at risk.

Resolved when the corpus either contains the file or states, per metric, the tolerance the
closed-loop comparison is held to.

## Resolution

Resolved on arrival: JD added the Lund University reference implementation to the working tree,
and `BSM1/influent_files/sensornoise.ascii` is the file — 20161 rows, t = 0…14 d at 1-minute
steps, 25 independent zero-mean unit-variance channels.

The two channels the default strategy uses are committed as `data/bsm1/sensor_noise.csv.gz`
(`noise_oxygen`, `noise_nitrate`). The reference implementation reads them as file columns 2 and
3 — `NOISEDATA_SO5 = SENSORNOISE(:,[1 2])` and `NOISEDATA_SNO2 = SENSORNOISE(:,[1 3])`, column 1
being time — so the spec's "column 1 / column 2" counts noise channels, not file columns.

The fallback the ticket asked for — what the closed-loop bar becomes without the file — is
answered anyway, and better, by the ring test now in `data/bsm1/ring_test.csv`: five
implementations on the same protocol, plus closed-loop runs with ideal sensors. Aggregate
indices agree to 1–2%; violation counts vary by 30–95% and are not a reproducible target at all.
That band, not any single published column, is the bar.

The full distribution is **not committed** — 20 MB under a Lund academic-use letter with no
redistribution grant, `.gitignore`d and recorded in `LICENSES.md`.
