# When one vessel serves several fixtures

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Claude (session 2026-09-07)
- **blocked by:** [[h24-the-priority-mixer-lands]]
- **map:** [[map]]

## Question

[[h23-the-demand-the-floor-and-the-next-supply-down]] put a `wf:DrawoffSplitter` between a
multiply-drawn tank and the junctions below it, each branch fed by a control edge from one
junction and the chain's derived inlet writing the tank's `wf:TANK_Q_out`. That sums the asks
upward correctly and trips no shape. It does not carry the answer back down.

`wf:DRW_Q_a` and `wf:DRW_Q_b` are parameter symbols — a drawoff sets both branches and derives
its inlet — so the branch outlet a junction reads is the ask that junction wrote, not the water
the tank had. `wf:TANK_Q_draw` computes what the vessel actually yielded and the splitter
consumes it nowhere. This is not an authoring slip that a different wiring avoids:
`wf:DrawoffSplitterSupplyShape` requires every branch flow of a drawoff to be a parameter,
so a drawoff that divided what arrived would be rejected. A tank at its floor therefore keeps delivering every fixture its full ask,
and the flowsheet runs and returns a plausible wrong answer rather than failing.

With one fixture on a vessel the shortfall propagates correctly, because the junction's
`wf:PRI_Q_a` is fed straight from the tank's draw port. The house has five fixtures on the
purified-greywater tank, so [[h7-run-the-household]] cannot be reached through the splitter as
it stands.

What has to be decided:

- **What divides a supply that cannot meet the asks made of it.** A drawoff splitter divides
  nothing — it is a summing junction wearing a splitter's name. A distributor that takes what
  arrived and the asks, and hands each branch a share, is a different family and needs its
  rationing rule chosen: pro rata, in rank order, or something the plumbing actually does.
- **Whether that family is binary and chained**, as the other four joins are, and what a chain
  of them does to a rule that is not associative — pro-rata rationing over a chain of binary
  distributors is not the same as one n-way distribution.
- **Whether the manifold h23 set aside comes back instead.** That alternative — one manifold
  per inlet with binary submodels — collapses the house's fifteen junction units to seven and
  was left because it nests a third level of `wf:hasSubmodel` nothing exercises. If a
  distributor has to be built anyway, the two decisions are one.

## Answer

**A fifth join family, `wf:RationingSplitter`, divides a short supply in proportion to the
flows asked of it.** Named for the act rather than for the arithmetic, as `wf:PriorityMixer`
is: rationing is what dividing a supply short of its asks is called, and it names the case the
family exists for. It is the splitter dual of the priority mixer and fills the last empty corner
of the join lattice — a mixer takes both inlets as given, the two splitters divide one stream
against set branches, and here the branches ask and the supply decides their shares.

Nine symbols under `RAT_`. Parameters: `Q_in`, what the supply gave; `Q_ask_a` and `Q_ask_b`,
what each branch asks, written down by control edges exactly as a drawoff's branches are today;
`C`. Derived: `Q_ask = Q_ask_a + Q_ask_b`, written *up* to the supply; `Q_a`, `Q_b`, `C_a`, `C_b`.

    Q_a = if Q_ask > 0 then Q_in Q_ask_a / Q_ask else 0
    Q_b = Q_in - Q_a

The share is guarded as `wf:mix_guardedMean` and `wf:tank_drawRule` are — an ask is never
negative, so the sum is zero only when both are, and the test is exact rather than a tolerance.
`Q_b` is the remainder form `wf:FlowSplitter` already uses, so the branches sum to the inlet
exactly rather than to within rounding, and it alone carries `wf:MassBalanceLaw`: a drawoff's
`wf:drw_inletSum` is a balance because its branch flows are the water, but nothing flows at
`Q_ask`, which is a control signal. Two consequences stated in the module rather than left
implicit: `Q_in <= Q_ask` holds by the supply shape below, so each share is already no greater
than its own ask and no `min` is needed; and when nothing is asked `Q_a` is zero and `Q_b` is the
whole inlet, which is also zero, because the supply was asked for nothing.

**Pro rata is associative over a binary chain, so the manifold stays set aside.** The asks
already sum upward — `wf:DRW_Q_in` does exactly that today — so each node knows the total ask
below it, and splitting `Q_in` between the two sides and splitting each side again gives
`ask_i x Q_in / sum(ask)` at every leaf, identical to one n-way distribution. That was the open
worry in [[h23-the-demand-the-floor-and-the-next-supply-down]] and it does not apply to this
rule. Binary and chained like the other four; five fixtures on the purified-greywater tank means
four distributor nodes and no third level of `wf:hasSubmodel`.

**Rank order was rejected and so was a bare gate.** Rationing in rank order would need a
world-side claim ordering *consumers*, which the vocabulary does not have and
[[h26-where-a-rank-sits-when-junctions-intervene]] is not about; five open taps on a falling
main share by conductance, and no house serves the shower ahead of the garden tap. A gate
(`Q_in > 0 ? ask_i : 0`) is all today's tank can distinguish, and is the same arithmetic minus
the general case.

**`wf:DrawoffSplitter` keeps BSM1 and stops being used in the house.** A settler cannot refuse
the return and wastage pumps, so both branches being supplied is right there. A vessel that can
refuse is a different unit.

**A vessel gains a maximum draw rate, because without one no rationing rule is testable.**
`wf:tank_drawRule` becomes `if V > V_min then min(Q_out, Q_max) else 0` over a new
`wf:TANK_Q_max` parameter (`wf:Minimum` already exists — h5's capped reducer uses it). Until
now a vessel gave everything or nothing, so pro rata, rank order and the gate all collapse to
the same step function and no trajectory could tell them apart. The parameter takes no family
default, since a cap is a fact about one vessel's outlet works and not about vessels; the three
files carrying a tank (`examples/tank.ttl`, `examples/priority.ttl`,
`tests/instances_storage.ttl`) each gain a value. `main`'s draft already hangs `max_refill_rate`
and `max_purge_rate` off the house rather than off a pump, and there is no pump family to hang
it on without opening a second domain.

**Two shapes, each with a negative fixture.** `wf:RationingSplitterSupplyShape`: the unit
feeding a rationing splitter's inlet must be the unit its `Q_ask` writes to. An author is
otherwise free to wire the inlet to a treatment unit's outlet, which does not read the ask and
gives what it gives — pro rata would then hand every branch more than it asked, which is water
pushed into a closed tap. The check is local and needs no property walk: `Q_ask` carries a
`wf:writesVariable` edge, and the inlet port's feeding unit must own the written variable. Mass
with nowhere to go is a wiring error, not a runtime case.

`wf:DrawoffSplitterBoundedSupplyShape`: a drawoff whose ask-chain reaches a lower-bounded
vessel is the configuration this ticket exists because of, and it passed every gate. The guard
walks `wf:writesVariable`, which is acyclic and consumer-local, rather than the stream graph,
which is neither — the same move [[h26-where-a-rank-sits-when-junctions-intervene]] has to
make, exercised here first at one family's scale.

**Aggregate totals are symmetric across branches.** Every splitter's `C`, `C_a` and `C_b` are
one number under three names, so a total on either branch is the same value and cannot be
wrong; the rationing splitter declares them on `C_a` and `C_b` and not on the inlet, which no
port reads. It ships at the four conservatives `wf:FlowMixer` already declares, matching
today's families exactly rather than shipping wide and needing a compiler change in the same
diff to make it safe.

The wider question that opened underneath it went to
[[h28-every-join-totals-every-conservative]]: the roster goes to all six `wf:Conservative`
members uniformly across all five join families, a mixer's genuinely distinct `C_a`, `C_b` and
`C_out` all get totals where today only `C_a` does, and an aggregate that compiles to no terms
is omitted from the model rather than reading zero. One fact checked and corrected during the
grilling: `build.py:_aggregate_terms` does return an empty sum when no component maps the
conservative, but building the BSM1 plant gives 75 aggregates and none of them empty — the
graph maps OrganicCOD, KjeldahlNitrogen and BiodegradableCOD after all. The silent zero is
insurance against the wide roster, not a live bug.

Building this is [[h27-the-rationing-splitter-lands]]. It needs no compiler change: the control
edge up, the stream down, and the derived-writes-a-parameter mechanism are all in place and were
verified by [[h24-the-priority-mixer-lands]].
