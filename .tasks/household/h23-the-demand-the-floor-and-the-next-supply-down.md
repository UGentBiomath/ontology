# The demand, the floor, and the next supply down

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** JD
- **blocked by:** [[h1-storage-domain]], [[h2-pipeline-drains-a-tank]]
- **map:** [[map]]

## Question

A fixture asks for water. Three things have to happen that nothing in the ontology or the
pipeline does today, and they are one design:

**A demand has to reach the vessel it draws on.** `wf:VariableVolumeTank`'s `Q_out` is a
parameter — what is asked of the tank — and no stream feeds it. `build.py`'s connectivity
pass carries a value *against* a stream only when the upstream slot is unfed, and
`wf:TANK_Q_draw` is derived and defined, so a drawoff splitter's summed demand stops at the
tank's outlet and never becomes `Q_out`.

**A preference has to become arithmetic.** `wf:supplyRank` is written on the stream and read
by three CQs and one shape. `extract.py` and `build.py` do not mention it. `domain/control.ttl`
says the selection is compiled from the ranks; nothing compiles it.

**A shortfall has to fall through.** At its floor a tank yields nothing, and the fixture still
wants water. Nothing computes what was asked and not given, so nothing can hand it to the
next-ranked supply — which is the behaviour [[h7-run-the-household]] exists to demonstrate.

[[h2-pipeline-drains-a-tank]] settled where this kind of knowledge lives: the bound is
enforced in the graph, not by the compiler, because only the family knows which of its terms a
bound stops. Whether that verdict extends to the selection — a ranked-draw model family
carrying the conditionals — or whether ranks are the one thing the compiler is entitled to
read, is this ticket's decision.

## Answer

**A fourth join family, `wf:PriorityMixer`, in `domain/flowsheet.ttl`.** The three existing
joins occupy three corners of a lattice — `wf:FlowMixer` takes both inlets and derives the
outlet, `wf:FlowSplitter` and `wf:DrawoffSplitter` divide. The corner nobody had built is the
one a demand needs: **a demand given, and the inlets decided by preference**. Binary and
chained like the other three, on the same associativity argument. It mints no world-side term:
`wf:Mixer` already says nothing about arity, and a junction with two pipes into it is one
mixer.

**The selection is arithmetic in the graph, not a tree the compiler synthesises.**
`domain/control.ttl` §6 promised the opposite — that the selection is compiled from the ranks —
and that promise is withdrawn. It described a compiler that does not exist, and [[h2-pipeline-drains-a-tank]]
had already settled the principle the other way for bounds: a synthesised tree has no nodes, so
a hysteresis band or a capacity would have nowhere to hang. The ranks stay on the streams as
the world-side statement, the family carries the arithmetic, and a shape forbids a chain whose
order contradicts them — `cq277`'s shape, one construct over.

**A shortfall is measured, not predicted.** The junction asks the first supply for the whole
demand and reads back what it gave; the second is asked for `max(demand − got_a, 0)`. Nothing
is added to `wf:VariableVolumeTank`: `wf:TANK_Q_draw` already returns the ask above the floor
and zero at it, which is exactly "what you got when you opened the valve". The `max` guards a
source that is not a tank and could over-deliver; a negative ask would write a negative `Q_out`
and fill a tank through its own drain, which is [[h1-storage-domain]]'s unnamed-`max` finding a
second time.

**The ask travels as a control edge, not up a stream.** `build.py` reverse-aliases only into an
*unfed* upstream slot, and a tank's outlet slot is `wf:TANK_Q_draw` — derived and defined — so
a stream cannot carry a demand upward and no widening of the pipeline was needed to make one.
`wf:writesVariable` does it instead: `control-shapes.ttl` constrains only that a variable has one
writer and that the target is a `wf:ParameterSymbol`, and `wf:TANK_Q_out` is one. Verified in
`build.py:861`, which aliases the write target's inlet slot to the writer's outlet slot, and in
`build.py:880`, which defines a forced variable's outlet slot — so a forced demand can be the
source of a write edge, and the edge carries the component-free scalar a flow is. Nothing in
`WaterFRAME/` changes. `wf:writesVariable`'s comment widens to say a demand-driven join supplies
a parameter the way a controller does.

**The single-writer shape then does real work, and sets the topology's cost.** Five fixtures
drawing on the purified-greywater tank would be five writers on one `Q_out`. So every
multiply-drawn tank gets a `wf:DrawoffSplitter` chain summing the asks, each branch fed by a
control edge from the junction below and the chain's derived inlet writing the tank. The house
gains roughly fifteen junction units `main` never drew. Accepted as verbose rather than risky:
the alternative — one manifold per inlet with binary submodels — collapses it to seven and is
physically truer, but nests a third level of `wf:hasSubmodel` that nothing in the repo exercises,
which would surface as a wall in [[h7-run-the-household]] instead of here. It stays available as
a legibility fix once a run exists.

**A fixture owns its demand.** `wf:FixedCompositionSource` gains one parameter symbol,
`wf:SRC_Q_demand`, forced from a schedule; `wf:SRC_Q_in` stops meaning what a fixture draws and
starts meaning **what it is given**. The two are different numbers whenever a tank is at its
floor, and their difference is the house running short. It reaches whatever is upstream by the
same control edge — a junction's demand where there is one, a tank's `Q_out` where there is not
— so a single-supply fixture and a two-supply one are authored the same way. The alternative put
the kitchen sink's demand on the potable tank, which does not know why it is being drawn, and
made two fixtures on one tank sum their demands inside a CSV.

**The junction's outlet is what arrived**, `Q_a + Q_b`, not the demand. The house is allowed to
run short and does so honestly; a junction that conjured the difference would be a mass balance
that does not close. The consequence is real and worth stating: every result about how much
water this house used is a result about how much it *got*.

**No hysteresis band.** A bounded tank with a live inflow and a demand above it will chatter,
and `domain/control.ttl` §5 has the vocabulary waiting. It is still left off, on
[[h2-pipeline-drains-a-tank]]'s precedent: that ticket killed the check its design predicted and
kept the one the run actually needed. The band goes on when a trajectory shows the chatter.

**The shortfall is not a symbol.** `Q_demand − Q_out` is computable from what a run records, and
whether run-level accounting is an index or a state is [[h11-what-the-house-consumes]]'s
question, asked there about energy. Answering it here for a different quantity is how two
answers end up disagreeing.

**A rank is ranked within its consumer.** The old definition — "among those feeding one inlet
port" — was true only of a picture with no junctions; under a binary chain the rank-1 and rank-2
streams feed *different* ports, and `cq158`'s shape, which matches two streams on a shared
target port, goes vacuous. `wf:supplyRank` is rescoped to order the streams that ultimately
supply one water usage point, reached back through however many junctions intervene, and the
shape, `cq157` and `cq158` walk the chain. A new CQ answers "in what order does this appliance
draw on its supplies" for a real flowsheet rather than only for a fixture with the pipes wired
straight in.

Building it is [[h24-the-priority-mixer-lands]].
