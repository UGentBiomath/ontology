# Express BSM1's plant in today's vocabulary

- **type:** `wayfinder:prototype`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** —
- **map:** [[map]]

## Question

Write BSM1's physical plant — five reactors in series, the secondary settler, the sludge
recycle and the internal nitrate recycle — as a plant TTL using only what `ontology/` ships
today (`core/system.ttl`, `core/process.ttl`, `core/model.ttl`, `domain/treatment.ttl`).
Do not add terms. Where the vocabulary runs out, stop and record what was reached for.

What breaks, and in what order? Specifically: does `wf:ProcessUnit`'s device axis cover an
aerated CSTR and a 1-D layered settler; can `wf:conveysTo` express a recycle without the
transitive closure making every unit upstream of itself; do `wf:hasPort` / `wf:accepts` /
`wf:StreamKind` carry a split (settler underflow to recycle vs. waste) and a merge (influent
+ RAS + internal recycle into reactor 1); and does `wf:ModelInterface` + `wf:VariableMapping`
have anything to say about an ASM1 → Takács boundary.

The output is the partial TTL plus a list of the specific walls hit. It exists to make the
seven domain-design tickets answer to a concrete demand rather than to a guess about one.

## Resolution

BSM1's plant is written out at `.tasks/wayfinder/assets/w1-bsm1-plant.ttl` — 754 lines, zero
new terms, ten numbered `## WALL n` markers where the vocabulary ran out. It is a prototype:
not shipped, not imported by `index.ttl`, not loaded by `test-cqs.sh`. It parses, HermiT finds
the closure consistent, and SHACL returns 14 violations from a single shape (below).

**What held, with no friction.** `wf:AerationBasin` for reactors 3–5 and `wf:Clarifier` for the
settler carry both the device axis and the enacted process without argument. `wf:cellCount`
takes two independent resolutions on two aspects of the same settler. The three parameter tiers
absorb per-tank volumes exactly as w6 designed them. The CBIM composition matrix absorbs the
COD→TSS factor: with 0.75 g SS/g COD declared on each of the five particulates, the ASM1 →
Takács boundary needs **no interface conversion at all**, which was the open question in the
ticket and is the strongest positive result here.

**The recycle does not break the reasoner — it breaks the query.** No irreflexivity or
asymmetry axiom exists anywhere in `core/system.ttl`, so the transitive closure over
`wf:conveysTo` is consistent. It is also useless for ordering: all 26 nodes inside the loop
convey to themselves, `bsm1_r1` has 30 nodes downstream and 27 upstream, and the only node
with no upstream is the influent stream. The graph cannot say what to compute first, and the
closure is what destroys the information. This is a pipeline/solver problem, not an ontology
inconsistency.

### The walls

Grouped by what now owns them.

**A missing domain — the flowsheet's joins.** Four walls are one hole seen from four sides,
and they are the reason [[w12-flowsheet-joins-domain]] exists.

1. **No unaerated bioreactor.** (WALL 1) `wf:AerationBasin` asserts a gas–liquid transfer the
   anoxic tanks do not have, and would trip `wf:AeratedUnitModelShape`. Reactors 1–2 fall back
   to bare `wf:ProcessUnit` with hand-asserted function and processes, which surrenders the
   device axis: nothing groups the two anoxic compartments as a kind.
2. **No splitter.** (WALL 2, WALL 3) Reactor 5's two withdrawals and the underflow's RAS/WAS
   division are two `wf:OutletPort` individuals each. Ports carry topology; nothing carries the
   ratio. `treatment-shapes.ttl` already tells the user that "splitting happens at a splitter
   unit" — pointing at a class that does not exist.
3. **No mixed liquor.** (WALL 4) The `wf:StreamKind` roster is seven `owl:AllDifferent`
   individuals and none of them fits the five internal streams or the nitrate recycle.
   `wf:hasMedium` is functional, so `wf:Sludge` is a wrong answer rather than a rough one, and
   leaving the medium off silences `wf:StreamMediumShape` on exactly the connections most worth
   checking.
4. **Flowsheet symbols have no declarer.** (WALL 5) Q_int, Q_r and Q_w take `wf:ParameterSymbol`
   and can be valued through the three tiers, but `wf:declaresSymbol` has domain
   `wf:ModelFamily`, so a plant model cannot declare its own. They dangle: nothing connects
   Q_int to the recycle stream whose flow it is.

**The root wall — merge and split are the same missing thing.** (WALL 6) `wf:ModelInterface`
requires exactly one `wf:interfaceFrom` and one `wf:interfaceTo`, so the three-way merge at
reactor 1 is three interfaces landing on one inlet port with nothing saying they *sum* rather
than overwrite. `wf:mappingCoefficient` is a functional `xsd:decimal`, but concentrations mix
flow-weighted: the coefficient is `Q_source / ΣQ`, two of which are the WALL 5 handles and the
third comes from a time series. **A constant linear combination is only the degenerate case of
a flow-weighted mixing rule.** The file writes 1.0 to stay loadable; cq27's continuity check
passing on those coefficients demonstrates the wall rather than reassuring anyone.

**Walls that belong to tickets already open.**

5. **X_TSS is derived.** (WALL 7) Neither solved for nor supplied — it is 0.75 × the sum of the
   five particulates, and the composition matrix already holds every number. Nothing states that
   a symbol *is* an aggregate over a conservative. → [[w5-reaction-network-domain]].
6. **Closed-loop kLa_5 has no expression.** (WALL 8) Nothing relates a parameter to a
   controller, setpoint, measurement or saturation bound. The graph cannot tell the open-loop
   and closed-loop protocols apart, and they differ *only* there. → [[w8-control-and-actuation-domain]].
7. **A layered model's state is one variable standing for ten numbers.** (WALL 9) Only
   `wf:cellCount` hints at it, and the relationship between the count and the variable is an
   unstated contract between graph and pipeline. → [[w9-executable-binding-domain]] for the
   contract, [[w3-numeric-grounding-domain]] for whether an ordered collection is ever a thing
   in the graph.
8. **The plant boundary is unrepresented.** (WALL 10) `wf:ModelInterface` requires a
   `wf:ModelOutletPort` at its source, and the influent is a file. No term holds the URI or
   attaches it to reactor 1's inlet. → [[w4-time-and-dynamics-domain]].

**One wall the harness found.** All 14 SHACL violations are `wf:VariableMappingKindShape`:
mappings whose source variable carries no `wf:representsStateVariable`, so no quantity kind can
be compared. The check reaches a model variable only through its world-side quality, which means
**a model variable that stands for nothing physical is unverifiable** — and a layered settler's
per-layer variables are exactly that. → [[w11-faithful-concretisation-check]].
