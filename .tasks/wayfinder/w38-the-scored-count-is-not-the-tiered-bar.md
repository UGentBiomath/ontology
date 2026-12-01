# The scored count is not the tiered bar

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session)
- **blocked by:**
- **map:** [[map]]

## Question

`scripts/bsm1_protocol` scores every one of the thirty-three metrics the same way — inside the
ring-test band or not — and reports one count, "89/99". The map's destination holds the work to
a bar that is not that: tier 2 is band membership, tier 3 is *reported, within 25%*, and tier 4
is reported and never gated, on the reasoning that an integer count of threshold crossings on a
noisy trajectory is not a reproducible quantity.

The two disagree in a way that matters now that the misses are few. Three of the ten open-loop
misses are 95th percentiles — tier 3 — at 0.36 to 0.57% off. The uniform count calls them
failures; the bar the destination states passes them with two orders of magnitude to spare.
The closed loop's percentile miss is the same.

So the number the map has been quoting since [[w32-close-tier-2-on-the-open-loop]] is stricter
than the bar it claims to be tracking, and nobody reading "89/99" can tell which misses are
real. The decision is what the runner should report: the tiered gate the destination names,
both numbers side by side, or the uniform count with the tier marked per row.

## Notes

- The bar is in the map's **Numeric bar** table. Tier 0 is exact, tier 1 is ≤1% per value,
  tier 2 is the band, tier 3 is within 25%, tier 4 is ungated.
- `INDEX_METRIC` in the runner already names every index; what it does not carry is the tier
  each one belongs to.

## Resolution

**`report()` now applies each metric's own tier's rule and drops the uniform band-only count.**
`TIER3_INDICES` names the three percentiles; everything else in `INDEX_METRIC` is tier 2.
Tier 2 passes inside the ring-test band, or within 3% of Matlab if a metric ever lacks a band
(no metric currently does — the fallback is real but unexercised). Tier 3 passes within 25% of
Matlab regardless of band membership. The per-row table gained a `tier` column, and the summary
line reads `<n>/30 tier-2, <n>/3 tier-3 (<n>/33 total)` in place of the old `<n>/33 inside the
ring-test band`.

JD's call on the two controller-index questions raised while grilling this: `report_controller`
now gates the two manipulated-variable means (`wf:MeanManipulatedVariable_perDay`/`_flow`) at 3%
of Matlab — they already land within 1–3.5% and aren't confounded by anything — and leaves the
other fourteen (five error statistics per loop, plus MV standard-deviation and sample-change)
reported with a per-row reason rather than gated: the error statistics are offset by comparing
an ideal-sensor run against Matlab's noisy-sensor column, and the two spread/sample-change
indices are compared under a benchmark definition this codebase doesn't implement yet
([[w37-the-manipulated-variables-statistics-are-over-its-increments]]). Gating those now would
fail a correct implementation on an artifact of the comparison basis, not a defect.

`tests/test_bsm1.py`'s own regression test carried the same tier-blind rule — a hard-coded
band-membership assert for every non-independent metric — and got the matching fix: a
`TIER3_INDICES` branch asserting 25% of Matlab ahead of the band-membership `else`.

Verification surfaced two things unrelated to this ticket's scope: the WaterFRAME superproject's
`ontology` submodule is pinned nine commits behind (still at [[w32-close-tier-2-on-the-open-loop]],
missing all of [[w33-why-the-plant-over-nitrifies]] and
[[w34-sludge-production-reads-the-windows-ends]]) — already tracked by
[[w20-ci-and-submodule-staleness]], not new; and with the tier bug fixed and the correct ontology
checkout used, `test_the_open_loop_dry_protocol_lands_in_the_ring_test_band` still fails, now on
a real tier-2 miss (`wf:MeanConcentration_X_P`, −0.10% off Matlab against a band about 0.09% wide)
— exactly the shape [[w39-the-last-sub-percent-of-tier-two]] exists to chase, not a regression
from this change.

The runner's own output confirms the fix: for open-loop dry weather, all three tier-3 percentiles
now read `yes` (S_NH at +0.38%, previously a band miss), and the one real miss
(`MeanConcentration_X_P`) is correctly still flagged, tier 2, `NO`. 29/30 tier-2, 3/3 tier-3.
[[w39-the-last-sub-percent-of-tier-two]] is now unblocked.
