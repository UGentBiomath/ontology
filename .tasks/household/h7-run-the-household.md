# Run the household

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h2-pipeline-drains-a-tank]], [[h6-author-the-household-case]]
- **map:** [[map]]

## Question

The house integrated end to end over a realistic span, with results written back into the
graph: tanks filling and emptying, the greywater tank running dry and the draw falling back to
potable, the overflow firing, and the external-refill count and excess-rainwater volume the
old draft named as outputs coming out as numbers.

There is **no reference result** — unlike BSM1, nothing published says what this house does.
So the bar is not a tiered numeric one. What this run has to demonstrate is that the graph
alone determines the trajectory, and that the storage edges behave: no volume goes negative,
no concentration goes undefined, and mass closes.

How that is checked, and against what, is this ticket's first decision.
