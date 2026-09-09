# The rank walk lands

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h26-where-a-rank-sits-when-junctions-intervene]]
- **map:** [[map]]

## Question

Build what [[h26-where-a-rank-sits-when-junctions-intervene]] settled. Six pieces, one commit
series:

- `wf:ultimatelySupplies` in `domain/flowsheet.ttl` — stream to the system it reaches, range
  `wf:System`, derived and never authored.
- The recursive `sh:SPARQLRule` in `shapes/flowsheet-shapes.ttl`, and `iterate_rules: True`
  on the `RuleExpandRunner` call in `support/audit.py`. Without the keyword the rule fires
  once and a depth-2 chain resolves only its last hop, which is a silent wrong answer rather
  than a failure — so the ABox below has to be deep enough to catch it.
- `wf:supplyRank`'s definition and `domain/control.ttl` §6 widened from a water usage point to
  a system.
- `cq158` and `wf:DistinctSupplyRankShape` retargeted from a shared target port to a shared
  `wf:ultimatelySupplies`, and the shape paired with the negative fixture it has never had.
- The agreement shape: for each mixer, every rank reaching it through the `PRI_Q_a` inlet
  below every rank reaching it through the `PRI_Q_b` inlet, read through `wf:portModeledBy` /
  `wf:portVariable` / `wf:declaredAs`. Its own node shape and its own fixture —
  `support/negatives.py` pairs one fixture with one node shape.
- `instances_control.ttl` rewired: the washing machine's three ranked supplies through two
  mixers, `cq157` walking the chain for the same three rows, a second fixture left wired
  straight in for the one-hop case.

A negative CQ earns its keep here more than anywhere: the failure this ticket exists to
prevent is the walk leaking round the reuse loop and gathering another fixture's ranks, and
the test ABox has the loop in it. Ask for the ranks reaching a fixture and assert the count,
not just that some row comes back.

`examples/priority.ttl` and `examples/rationing.ttl` already carry junction chains and gain
nothing but the derived triples; both gates stay green.
