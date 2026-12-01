# Where the household numbers come from

- **type:** `wayfinder:research`
- **status:** closed
- **assignee:** claude (session 2026-09-03)
- **blocked by:** —
- **map:** [[map]]

## Question

[[h4-a-usage-point-is-not-a-process-unit]] needs what each appliance emits and
[[h5-treatment-as-recovery-and-removal]] needs what each unit removes, both as a typical
value with a plausible low and high and a citable source — the record shape
[[h12-what-a-parameter-value-is-worth]] settles.

Find, per fixture — shower, bath, basin, kitchen sink, laundry, toilet, dishwasher — the
published per-use volume and the concentrations the drainage carries, at minimum COD, total
nitrogen, total phosphorus, total suspended solids and a faecal indicator. Find, per unit
type — membrane bioreactor, reverse-osmosis skid, infiltration — the published recovery
fraction on the flow and removal fraction per component.

Report each number with its range and its source. Where the literature disagrees, the
disagreement *is* the range; say so rather than picking a winner.

The house's own legacy files carry no values — the previous attempt declared ~25 datatype
properties and populated none — so nothing in this repo is a source.

## Resolution

Researched 2026-09-03, findings at
[`research/h15-household-numbers.md`](research/h15-household-numbers.md).

Every fixture and unit type got at least a partial number, but the literature's own shape
turned out to matter as much as the numbers: most sources characterise greywater in
buckets — bathroom, kitchen, laundry — not per fixture, so basin and kitchen-sink-alone
concentrations mostly don't exist as standalone figures, and dishwasher water quality is
almost entirely unreported (only a post-treatment COD survives). Two real disagreements, not
noise, are called out in the file rather than averaged: blackwater TN/TP differ 5-8x between
a Jakarta characterisation study and a Western treatment-literature compilation, plausibly a
collection-method and climate difference; and MBR phosphorus removal ranges 19-40% across a
cross-study review but 84.6% in one laundry-specific study, which reads as a different
treatment configuration rather than typical MBR mechanics. Toilet and clothes-washer per-use
*volumes* specifically resisted extraction — REUWS reports them only as a share of indoor use,
not litres per event, because the source PDF wasn't machine-readable.

A second tier of numbers is flagged in the file as "indexed search synthesis" — traceable to a
named, real paper but not confirmed against its exact table because of a paywall — versus a
higher-confidence tier pulled from full-text fetches (REUWS shower/dishwasher volumes, the
Jakarta blackwater study, the MBR *Membranes* 2021 paper, the sand-filtration/coagulation IWA
and ASCE papers). Whoever populates [[h4-a-usage-point-is-not-a-process-unit]] and
[[h5-treatment-as-recovery-and-removal]] should treat the indexed-synthesis tier as needing a
primary-source check before it becomes a load-bearing family-default value under
[[h12-what-a-parameter-value-is-worth]]'s record shape.

Nothing here changes what any other ticket needs to decide — this ticket found numbers, it
didn't design anything — so no new tickets and no fog graduates.
