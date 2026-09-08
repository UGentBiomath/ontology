# A model that says nothing about a substance

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h32-what-a-plant-tracks-when-nothing-reacts]]
- **map:** [[map]]

## Question

A removal is stated per substance. What does a unit do to the substances its removal table
never names?

Settled 2026-09-08: nothing. They pass through untouched — the house tracks four
constituents, the reverse osmosis skid publishes a rejection for total dissolved solids and
the membrane bioreactor an effluent ceiling for oxygen demand, and neither says anything
about the others. The water leaves carrying what it arrived with.

The pipeline does the opposite today. A `wf:FractionalReducer` instantiated over a roster of
four resolves `wf:RED_f` for the substance its table names and nothing for the other three;
each unnamed slot becomes `("unfed", None)` at `build.py:622`, and `check.py`'s `_unfed`
returns a `BLOCKING` finding — "no value at any tier, and nothing upstream, forcing or
controller supplies it". The model refuses to compile rather than leaving the substance alone.

- Where the pass-through is stated. A family declaring its own no-op default for `f` and
  `C_cap`, a rule in the compiler that a generic removal parameter defaults to the identity,
  or a claim on the plant that these are the substances no unit here touches.
- What the identity value is per family, and whether every family has one. A fractional
  reducer and a fractional separator pass through at `f = 0`; a capped reducer has no finite
  ceiling that means "unchanged", so `min(C_in, C_cap)` needs either an infinity or a
  different shape.
- What the check keeps. Blocking on a missing value is what caught real authoring errors, and
  a blanket default silences the case where a number was meant and forgotten. Whether a
  removal parameter is exempt from `_unfed` while every other parameter stays blocking, or
  whether something narrower distinguishes "deliberately not removed" from "not yet filled in".
- Whether it belongs on the graph side or in `WaterFRAME/waterframe/`. Every other tier
  decision in this map landed on the graph; this one currently has no graph-side vocabulary
  at all.

Overlaps [[h18-a-published-number-reaches-a-compiled-model]]: both are about a published
table meeting a compiled slot, and h18's filtering of rival sets decides which table is being
read before this ticket decides what its silences mean.

Around a reuse loop the pass-through is largely invisible until
[[h21-what-nothing-removes-accumulates]] lands: `wf:FixedCompositionSource` fixes what a
fixture drains regardless of what it was fed, so a substance that survives the whole train is
overwritten at the next fixture anyway.

Blocks [[h6-author-the-household-case]].
