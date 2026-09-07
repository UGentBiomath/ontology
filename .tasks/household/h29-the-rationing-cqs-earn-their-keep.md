# The rationing CQs earn their keep

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

[[h27-the-rationing-splitter-lands]] left two things undone.

`cq303`–`cq309` are unverified: a CQ that passes on a graph it cannot fail on proves nothing,
and until each is shown to flip under a mutation of the axiom it asks about, the seven are
assertions rather than tests. The mutations are drafted — drop `RAT_Q_ask_a` from the asked
share, flip the guard's operator, point `RAT_Q_a` straight at the unguarded share, make the ask
sum a mass balance, drop `TANK_Q_max` from the capped draw, cut the washer junction's write, and
retype the rationing splitter as a drawoff — but the batched harness that runs them was extracting
PASS/FAIL with a pattern that matched none of `audit.py`'s output, so it reported nothing. That
extraction is the first thing to fix.

`wf:TANK_Q_max` has no value in `tests/instances_storage.ttl`, which h27 asked for. The file
carries no parameter values and no parameter set at all, so the number needs somewhere to live
before it can be given one: either the storage test instances gain an instance parameter set, or
the requirement is dropped as mis-scoped.
