# A run cannot give two models of one family different values

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

Surfaced by [[w19-pipeline-stage-contracts]] while authoring a plant that two models of the same
family both start from.

`wf:configuredParameterSet` is a **functional** property, so a run configuration reaches exactly
one `wf:RunParameterSet`. A value inside that set carries `wf:forSymbol`, which names a *symbol*
and nothing else. Two models conforming to the same family therefore cannot be given different
run-tier values: the set can say what `wf:ASM1_S_NH` starts at, but not what it starts at *in
reactor 1* as against *in reactor 3*.

This is fatal for tier 1, not cosmetic. BSM1's five reactors all conform to CSTR plus ASM1, and
`data/bsm1/steady_state.csv` gives each of them thirteen distinct state values that every dynamic
run starts from. There is no way to author that today.

The instance tier does not rescue it: `wf:InstanceParameterSet` is per model, but a state value
sitting there is not an initial condition — [[w3-numeric-grounding-domain]] entails
`wf:InitialCondition` from `wf:forSymbol` reaching a state symbol inside a **run**-tier set, and
`cq92` checks that a run-supplied *parameter* value does not classify as one.

To settle:

- **Where the model goes.** On the value (a value naming both its symbol and the model it is
  for), on the set (many run sets per configuration, each `wf:parameterSetFor` one model), or by
  relaxing `wf:configuredParameterSet`'s functionality. The second looks smallest and leaves
  `wf:forSymbol` alone, but it makes the set-to-run edge many-valued, which is what was made
  functional in the first place.
- **What a steady-state run produces.** `wf:producedParameterSet` has the same shape and the same
  problem from the other side: one run settles a whole plant and the thing it hands the next run
  is per-model.
- **Whether the cell case is the same question.** [[w3-numeric-grounding-domain]] ruled the graph
  never states per-cell values, so a ten-layer settler starts from one number per symbol
  regardless. Whether per-model and per-cell are one gap or two decides whether this reopens that
  ruling.
- **What `cq85`, `cq91` and `cq96` have to become**, since all three are written over the current
  single-set shape.

## What [[w21-build-the-pipeline]] hit

The handoff does not round-trip. `record` writes the minimal
plant's nine final states as nine value nodes in one run parameter set, which is the only shape
the graph allows. Reading that set back gives three values saying `wf:forSymbol wf:MB_X` for the
models the set is for, and resolution keys on (model, symbol): the aeration tank starts from the
tank-in-series' third volume, and the tank-in-series' three volumes start from one number
between them. Both halves of the gap fire at once, so the two are one question in practice —
per-model and per-cell fail on the same missing coordinate. `waterframe.check` reports it as a
warning; the fixture's dynamic configuration starts from its own declared initial state instead.
