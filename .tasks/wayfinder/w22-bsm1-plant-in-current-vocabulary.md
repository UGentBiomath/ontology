# Author BSM1's plant in the vocabulary the ontology now has

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-08-26)
- **blocked by:** —
- **map:** [[map]]

## Question

The only BSM1 plant graph is `.tasks/wayfinder/assets/w1-bsm1-plant.ttl`, and it is stale by two
whole domains. It contains no occurrence of `Mixer`, `Splitter`, `Controller`, `readsVariable`,
`AnoxicBasin`, `PreviousCell` or `supplyRank` — it was written to find the walls, and
[[w12-flowsheet-joins-domain]] and [[w8-control-and-actuation-domain]] have since knocked them
down. It is a record of a problem, not a starting point.

Tier 1 needs the real plant: five reactors, two anoxic and three aerated, the ten-layer Takács
settler, both recycles, the four joins, ASM1's full eight-row matrix, and both control loops.
[[w21-build-the-pipeline]] needs only the minimal fixture, so this is not in its way — but
nothing above tier 0 can be attempted until this exists.

Pieces already in hand, none of them yet assembled into one plant: the join topology and flows in
`instances_flowsheet.ttl`, both controllers with the benchmark's tuning in `instances_control.ttl`,
ASM1's whole matrix in `instances_expression.ttl`, and the Takács layer balances with their feed
partition. The rest is authoring, against `data/bsm1/parameters.json`.

[[w23-per-model-run-tier-values]] closed the first block: a run can now give five reactors
conforming to one family their own steady-state initial values.

[[w24-asm1-full-matrix]] closed the second: ASM1's eight rows, its fourteen components and their
composition over COD, nitrogen, charge and solids are authored, so the plant reads the matrix
rather than carrying it.

Blocked on [[w25-takacs-settler-design]]: the settler declares a settling velocity and five layer
balances, and a clarifier needs bulk flow, a feed term, the flux limiter, ten layers of solubles
and a rule for reconstructing components at the two outlets. That is a domain to design, not
content to author, and this ticket cannot assemble a plant around a hole that size.

## Resolution (2026-08-26)

**The plant exists.** `ontology/examples/bsm1-plant.ttl` — ten process units, eleven streams, two
flowsheet models, four influent files and the eight run configurations of the protocol — with
`ontology/examples/bsm1-initial-state.ttl` beside it carrying the two published steady states the
runs start from. BSM1's plant content moved out of the test ABoxes into it: `instances_flowsheet.ttl`
and `instances_control.ttl` now hold only the families they are tests of, and say where the plant
they are exercised on lives.

**The plant is one graph valued two ways, not two graphs.** Both operating modes share every unit
model; `wf:bsm1_closedLoop_model` is `wf:bsm1_openLoop_model` plus the two controller submodels and
nothing else. The two handles — the internal recycle flow and reactor 5's transfer coefficient —
sit at the **run tier on the open-loop configurations only**. A value for either at the instance
tier would be a constant the controller has to fight, so under control they have no value at any
tier and the controller output is the whole supply. That pairing is what cq201 checks.

**Six decisions taken while authoring:**

1. **An aerated basin's organics-removal function is realized in two processes** — the conversion
   and the oxygen transfer that keeps it aerobic. `wf:enacts` is a chain through the function, and
   the SHACL rule that an aerated unit's model must carry an interphase transfer law only fires if
   the unit reaches a `wf:GasLiquidTransferProcess` that way. No gas-transfer function class was
   minted: the ticket was to author in the vocabulary the ontology has.
2. **A model variable is minted only where something points at one** — a port that exposes it or a
   controller that reads or writes it. Four per reactor rather than twenty-two: everything else a
   family declares is reached through the family, and a value for it names the symbol.
3. **Both controller offsets are integrator initial conditions.** BSM1 states 144 /d and
   18500 m3/d as an offset added to the controller output; the PI law here has no offset term, and
   an integrator holding the offset at time zero is the same trajectory.
4. **The settler's initial layers are derived, and the derivation is checked.** The benchmark
   publishes one solids number per layer for a plant that carries thirteen components through it.
   Each layer's particulates are its total split in the proportions reactor 5 holds them in — where
   the solids came from — and the solubles pass through unchanged. Reproduces the published
   overflow and underflow to 1e-4 g/m3, on both loops.
5. **Ordinals run surface-down**, as w25 settled: ordinal 1 is under the weir, ordinal 10 at the
   underflow, feed at 5. The benchmark numbers them the other way, and the ordinal here follows the
   model's own `wf:DepthDownwardOrdering` rather than the file it came from.
6. **The fictional aeration switch got a tank of its own.** BSM1 has exactly two controllers; the
   on/off switch that carries the band, the dwell and the scan interval was sitting on reactor 3
   and is now `wf:demo_aerationTank` in `instances_control.ttl`, where it tests the vocabulary
   without claiming to be the benchmark.

**Seven CQs added** (cq197–cq203): the ten units, which reactors are aerated and which reduce
nitrate, every unit reaching itself through the two recycles, what closing the loop changes, the
handles being run-tier, the settler starting stratified, and no influent file leaving an ASM1 state
unsupplied. **Three existing CQs moved with the content**: cq139 now scopes its walk to mixers
(with the whole plant loaded, every stream reaches the recycle mixer — that is what a cycle means,
and it is what cq199 asks instead), cq147 follows the switch to its new tank, and cq167 finds two
stratified models rather than one.

201 CQs, both gates green.

**What this does not do: the pipeline cannot build it yet.** `waterframe/` runs the minimal plant
end to end; BSM1 is the first plant with two mixers in series, a demand-driven splitter, a
ten-layer stratified unit, a second recycle and two controllers writing into models three units
away. Raised [[w26-run-the-bsm1-plant]] for the gap between the graph and a trajectory.
