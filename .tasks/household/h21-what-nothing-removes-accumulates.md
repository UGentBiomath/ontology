# What nothing removes accumulates

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h7-run-the-household]]
- **map:** [[map]]

## Question

`wf:FixedCompositionSource` fixes what a fixture drains regardless of what it was fed.
For oxygen demand, nutrients, solids and pathogens that is right — using a fixture adds
far more than the reuse water arrived carrying, and the train removes the rest.

For a conservative that no unit in the train removes it is wrong by construction. Dissolved
solids are the classic closed-loop reuse failure, and they are the parameter this house's
reverse osmosis is published against (`wf:ro_f_tds` in `models/removal-defaults.ttl`): a
loop that concentrates salt every pass is exactly what an RO is there to break, and the
present family cannot show it happening.

The fix is arithmetic — `C_out = C_in + m/V`, one added term — but it is a second model
family, and it needs a load per use where the literature publishes a concentration.
Whether the house needs it is a question for after a run exists: if the salt never
approaches anything, the simpler family is the right one and this stays closed.

## Narrowed 2026-09-08 by [[h34-a-model-that-says-nothing]]

The half of this that was wrong by construction is fixed. `wf:FixedCompositionSource` now
declares `wf:SRC_C_in`, and what a fixture drains of a constituent its characterisation does
not name is what it drew. Dissolved solids pass through every fixture in the house, so a loop
that concentrates salt every pass is expressible and the reverse osmosis breaking it is
visible in a run.

What remains is the added load: a fixture that puts *more* of a constituent into the water
than it took out, `C_out = C_in + m/V`, for a constituent no characterisation covers. Still a
question for after a run exists.
