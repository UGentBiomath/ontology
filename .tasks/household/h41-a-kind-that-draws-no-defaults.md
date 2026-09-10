# A kind entitled to no defaults draws every one of them

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **map:** [[map]]

## Question

`wf:drawsDefaultsFrom` says which family default sets a unit's kind is entitled to. A unit
whose kind states none is entitled to nothing, and `_entitled` returning empty is read by
`resolve` as "take the family's offers as they stand" — every set published for that family
at once.

The garden tap is such a unit. It conforms to `wf:FixedCompositionSource`, and the two sets
published for that family are the mixed-greywater and the blackwater compositions, which
disagree on organic COD, total nitrogen and total phosphorus. `check` reports
`hh_garden_model.SRC_C_out` as ambiguous, and the compiler takes the smaller of the two.

Silence means two different things and the vocabulary conflates them: a family no kind
narrows, where every unit takes what the family publishes, and a kind that draws nothing,
where the garden tap belongs — it has no drain, so no drain composition is about it. The
question is which of these the graph should say and where:

- A statement on the kind that it draws no defaults, against a rule in `resolve` that a
  family some kind narrows gives an unentitled unit nothing.
- A `wf:GardenTap` entitlement to a set of its own, which would be a table of what a garden
  tap drains — a table of nothing.
- A shape refusing a model whose unit's kind is unentitled under a family that any kind
  narrows.

Nothing in the household run reads `SRC_C_out` on the garden — the tap has no outlet port
and no drain stream — so this changes no number in the house's trajectory. It is a warning
today and a wrong number on the first plant that gives an unentitled unit an outlet.

Surfaced by [[h6-author-the-household-case]].
