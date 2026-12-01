# The last sub-percent of tier two

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session)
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

## Resolution

**A bias, not an integrator difference, and it lives in the settler's solids split at high
hydraulic load.** The residual is diagnosed and the chase is declined.

The open loop scores **84/90 tier-2, 9/9 tier-3 (93/99)** on the current working tree. Rain is
clean at 30/30. The six tier-2 misses are one in dry weather and five in storm:

| index | weather | ours | band | off Matlab |
|---|---|---|---|---|
| `MeanConcentration_X_P` | dry | — | band ~0.09% wide | −0.10% |
| `MeanConcentration_BOD5` | storm | 3.2190 | 3.2203–3.2290 | −0.24% |
| `MeanConcentration_X_BA` | storm | 0.5870 | 0.58787–0.59096 | −0.25% |
| `MeanConcentration_X_BH` | storm | 11.852 | 11.857–11.890 | −0.23% |
| `MeanConcentration_X_P` | storm | 1.9091 | 1.9109–1.9226 | −0.24% |
| `SolidsDisposedOf` | storm | 18213 | 18093–18200 | +0.10% |

Four facts settle the ticket's question:

- **The sign is consistent across independent species.** BOD5, X_BA, X_BH and X_P are four
  distinct state variables with distinct rate expressions, and all four read low by 0.23–0.25%.
  An integrator landing at a different point scatters; it does not bias four species the same
  way by the same amount.
- **The directions are opposite between effluent and waste.** Effluent particulates read low
  and `SolidsDisposedOf` reads high. Solids are leaving by the underflow rather than over the
  weir — the split differs, not the mass produced. (The two indices are on different bases —
  one cumulative, one per day — so the balance is not closed numerically here; only the
  directions are read.)
- **It scales with hydraulic load.** X_P is the one index that misses in both weathers, at
  −0.10% dry and −0.24% storm. Storm is the high-overflow-rate case, which is where a settler's
  discretisation matters most.
- **Several bands are narrower than the miss.** `X_BA` misses the minimum by 0.0009 on a band
  0.0031 wide; BOD5 by 0.0013 on a band 0.0087 wide. A band that narrow admits only
  implementations that discretise the settler the same way the ring-test participants did.

Consistent with the Takács layer discretisation under storm's overflow rate, though that is
inferred from the pattern rather than demonstrated; sweeping the layer count and watching
whether the storm offset moves while dry stays put would test it.

**Why the chase is declined.** Driving five indices inside a 0.3%-wide band would mean tuning
the settler's discretisation until the numbers land where the ring test's participants landed.
That is fitting to the benchmark, not modelling it, and it yields no ontology term. The same
argument the map already made for tier 4 applies here at a smaller scale: the ring test's own
spread is the floor on what a reimplementation can honestly be held to, and at 0.24% against
bands of comparable width this reimplementation is at that floor.

The six misses stay reported, not gated. `scripts/bsm1_protocol` already prints them per row
with their tier, which is the whole of what tier 4 gets and is enough.
