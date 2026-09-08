# A vessel that asks for water when it runs low

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

Four draws in the house have nothing to ask on their behalf.

[[h23-the-demand-the-floor-and-the-next-supply-down]] made the ask a control edge and gave
it to fixtures: `wf:SRC_Q_demand` travels down through the junctions and the vessel answers
with what it gave. Only a fixture owns a demand. A treatment unit has none — neither
`wf:FractionalSeparator` nor `wf:CappedReducer` declares one — and a vessel has none either,
so nothing in the vocabulary lets a tank say it is running low.

The house needs exactly that in four places: the tanker refilling the potable tank, the
reverse osmosis skid drawing on the rainwater tank, the rainwater top-up of the purified
greywater tank, and the blackwater tank's drain to infiltration. Constant rates were
offered and refused on 2026-09-08 — a tanker that arrives at a steady trickle is not a
tanker, and `rw_refill_count` counts visits.

- What asks: the vessel itself gaining a demand, a separate unit that watches a level, or a
  controller in `domain/control.ttl`'s sense reading `wf:TANK_V` and writing a flow.
- What the trigger is a claim about. A refill threshold is a fact about how the house is
  operated, not about the tank's works, so it is tiered differently from
  `wf:TANK_V_min`, which is where the vessel physically stops giving.
- Whether the threshold is a volume or a share of full. Stated as "ten percent empty" it is a
  share, and [[h1-storage-domain]] declared one bound on purpose: a full vessel overflows
  through a real port, so no capacity symbol exists for a share to be a share of. Either the
  threshold is authored as a volume, or a vessel gains the maximum this map has so far refused
  it.
- Whether it needs a hysteresis band. [[h2-pipeline-drains-a-tank]] and
  [[h23-the-demand-the-floor-and-the-next-supply-down]] both refused one, but a supply that
  switches on at a threshold and off immediately above it is the case that chatters, and
  the solver detects the event either way.
- Whether a delivery is a rate or a discrete arrival, which [[h6-author-the-household-case]]
  left to the authoring and this ticket now owns: the refill count is a count of somethings,
  and the family decides what.
- Whether the blackwater drain and the skid feed are the same question. Neither is
  level-triggered on the vessel it draws from in the way a refill is triggered on the vessel
  it fills, and one answer may not cover both.

Blocks [[h6-author-the-household-case]].
