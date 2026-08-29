# The scored count is not the tiered bar

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
