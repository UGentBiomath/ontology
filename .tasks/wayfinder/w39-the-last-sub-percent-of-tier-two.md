# The last sub-percent of tier two

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w38-the-scored-count-is-not-the-tiered-bar]]
- **map:** [[map]]

## Question

After [[w34-sludge-production-reads-the-windows-ends]] every remaining tier-2 miss is within
0.25% of the Matlab column and outside a band narrower than that. Is what is left a bias in the
model, or the distance a different integrator lands at?

The misses cluster in three shapes and no longer share a cause with each other:

- **Storm particulates.** BOD5, X_BA, X_BH and X_P about 0.25% below bands roughly 0.3% wide.
  X_P misses in every closed-loop weather too, at 0.06 to 0.22%.
- **Sludge on storm, closed loop.** The three productions 0.07 to 0.10% above bands about 1%
  wide. Every sludge index in every weather and both loops reads 0.06 to 0.10% above Matlab —
  a systematic sliver that clears the wide bands and not the narrow ones.
- **Energies, closed loop, dry and rain.** Aeration 0.01% above a band whose maximum *is* the
  Matlab value, pumping 0.02% below one whose minimum is. A band with an implementation on its
  edge admits nothing on that side.

A bias and an integration difference call for different work, and the third shape suggests some
of these bands are too tight to be missed by anything but rounding. Deciding which is which is
what stands between the map and its tier-2 claim.

## Notes

- [[w38-the-scored-count-is-not-the-tiered-bar]] is answered: `scripts/bsm1_protocol` now reports
  a tier-2 count and a tier-3 count separately, and the three percentiles all pass tier 3's 25%
  bar. What is left to chase here is tier-2 misses only.
- The open loop was 89/99 and the closed loop 83/99 on the old uniform count, before the
  percentiles were split out; re-run to get each loop's tier-2-only figure.
- Run either loop with `uv run python -m scripts.bsm1_protocol --loop open|closed --ontology
  <this working tree>` from the super-repo; the submodule copy is a second checkout and is not
  what an edit here lands in.
