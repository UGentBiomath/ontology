# Settle the sensor noise signal for closed-loop reproduction

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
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
