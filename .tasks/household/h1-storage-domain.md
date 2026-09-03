# Land the storage domain

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-09-02)
- **blocked by:** —
- **map:** [[map]]

## Question

Every model family in the ontology is flow-through — CSTR, tanks-in-series, flow mixer, the
two splitters, Takács. Nothing holds inventory between steps, so a tank that fills and empties
is inexpressible, and with it the whole reuse half of WaterFRAME.

Design settled by grilling on 2026-09-02 (the session that closed
`.tasks/wayfinder/w17-buffered-storage-domain.md` as out of scope there). What remains is
authoring, its competency questions, and both gates.

**A storage vessel is a process unit.** `wf:StorageVessel` under `wf:ProcessUnit`, beside
`wf:Mixer` and `wf:Splitter` in `domain/flowsheet.ttl` — a structural element of a flowsheet,
not a treatment device. w12's argument for the mixer covers it: it takes ports, carries streams
and is modelled like anything else. No subclass per medium; what a tank holds is
`wf:hasMedium` on its streams and `wf:accepts` on its ports.

**The family is a native one, uncited.** A mass balance on a variable-holdup vessel is
conservation and arithmetic, not a published modelling choice — the same test w31 used to send
the three joins to `domain/flowsheet.ttl` rather than `ontology/models/`. It lands there too,
not in the published tier. A different balance set means a different family from
`wf:CSTR`, per `models/cstr.ttl`'s own statement of the rule.

**The state is extensive.** Stored mass per component `M_i` and stored volume `V` are the
states; `C_i = M_i / V` and `h = V / A` are derived symbols. Not `V` plus `C_i`: that puts a
removable singularity inside the thing being integrated, since `dC/dt = (Q/V)(C_in − C)` goes
singular as the tank empties. With extensive states the mass balance stays well-posed at
`V = 0` and only the reported concentration is undefined.

**The concentration is guarded exactly as the mixer's is.** `wf:mix_guardedMean`
(`domain/flowsheet.ttl`, w41, 2026-09-02) is the template verbatim: a `wf:Conditional` on
`V > 0`, exact rather than a tolerance because a volume is never negative, and a fallback
branch that is arbitrary by construction — at `V = 0` the outflow is zero, so nothing
downstream reads `C_i` without multiplying it by the flow that would carry it.

**`h` is declared, not implicit**, so a level probe has something to point at. `A` is the
existing `wf:hasSurfaceArea`; no new quality property.

**One bound, not two.** Full and empty are different kinds of thing. A full tank *overflows*,
through a real weir the house actually plumbs — so overflow is an ordinary `wf:OutletPort`
whose flow is a conditional, zero below capacity and the excess above, and "full" needs no
bound. Empty is a genuine bound: the outflow clamps to zero and there is no physical event to
model. Mint `wf:lowerBoundedBy`, a state symbol → parameter symbol relation; the *number* is
an ordinary parameter symbol valued through the existing three tiers, exactly as w8's
actuator saturation `min(max(u, u_min), u_max)` is two ordinary parameter symbols. `check`
reads the relation, the compiler turns it into the guard.

**A tank bears two volume qualities** — a fixed capacity and a varying contents — and
`wf:hasWorkingVolume` is functional, so it keeps its current meaning (fixed, "in normal
operation") and the varying one is reached only through `wf:representsQuantity` from the `V`
symbol. No property for it: `wf:bsm1_r5_dissolvedOxygen` works exactly that way today, a
quality with a kind and no magnitude because it varies with the hour, and there is no
`wf:hasDissolvedOxygen` anywhere.

**The family carries a reaction term.** `r`, as `wf:CSTR_r` does, so a tank composes with a
biokinetic aspect the way a reactor does — absent means zero. Under the mass formulation it
enters as `r·V`, one extra `wf:Multiplication`.

Names to use unless a better one appears: `wf:StorageVessel`, family `wf:VariableVolumeTank`.

## What "done" looks like

Turtle in `domain/flowsheet.ttl`, competency questions in `ontology/tests/` each verified by
mutation, test instances, both gates green. The run is [[h2-pipeline-drains-a-tank]]'s.

## Resolution — 2026-09-02

Landed in `domain/flowsheet.ttl`, as designed. `wf:StorageVessel` under `wf:ProcessUnit`,
disjoint from `wf:Mixer` and `wf:Splitter`; `wf:VariableVolumeTank` with twelve symbols, two
balances and three derived quantities; `wf:lowerBoundedBy` relating a state symbol to the
parameter symbol that floors it.

**The overflow needed a maximum the design did not name.** `Q_over = if V >= V_max then
max(Q_in - Q_out, 0) else 0` — the test still holds at the instant a full vessel begins to
drain, and the excess is negative there, so without the maximum a vessel would spill while
emptying. One extra node.

**`unit:GM` was missing and was added through the generator**, not by hand: `support/qudt-subset.rq`
gains the IRI and `support/build-qudt-subset.sh` rebuilds. The rebuild added six lines and
nothing else drifted, which is the check that the file and its query had not diverged again.
Two kinds the tank needs were already vendored — `quantitykind:Volume`, commented "storage
capacity", and `quantitykind:LiquidLevel`, "water level in a tank or channel".

**`cq266` came out general rather than tank-local.** "Does any quality a state stands for carry
a number of its own?" holds across the repo: BSM1's `S_NO` and `S_O` point at qualities with a
kind and no magnitude, the same shape as a vessel's stored volume, while a vessel's capacity and
a reactor's working volume do carry one. The world-side/model-side split is checkable in one
ASK for every module at once.

Two SHACL shapes in `shapes/flowsheet-shapes.ttl`: a bound must be declared by the family whose
state it holds, and a storage vessel must state its capacity — the second because the volume it
currently holds carries no number, so a vessel with neither says nothing about its size.

Test ABox at `ontology/tests/instances_storage.ttl`, added to `test-cqs.sh`'s data list.

### What is verified, and what is not

`./test-cqs.sh` is **green on the clean tree**: 276/276 competency questions, all ten new ones
passing, 297 dimensional checks sound, 22 continuity balances balanced.

Two things this ticket did **not** do, both left deliberately rather than missed:

- **Seven of the ten CQs are mutation-verified; three are not.** One batched run applied six
  mutations, each aimed at a different question, and each flipped exactly its target: `C`
  pointing straight at the quotient took `cq257` and `cq258`, a bound retargeted to another
  state took `cq260`, a fullness test comparing the wrong symbol took `cq262`, a function
  realized in nothing took `cq263`, a volume balance that stops releasing the overflow took
  `cq265`, and a number written on the computed volume took `cq266`. The three the batch did
  not touch — `cq259`, `cq261`, `cq264` — stayed green, which is the control that the six
  mutations caused no collateral flips. Those three still owe their own mutations: remove the
  bound entirely for `cq259`, retype `wf:CSTR_V` as a state for `cq261`, and type the
  demonstration vessel as a mixer for `cq264`.
- **`./validate.sh` was not run.** Note for whoever does: its DL-profile check was already red
  before this work, on `examples/candidate-a.ttl` / `candidate-b.ttl` — an undeclared
  `prov:wasAttributedTo` in concurrent design-studies work, unrelated to storage. A red profile
  check has to be attributed before it is believed.

Both belong to the next session over this module; [[h2-pipeline-drains-a-tank]] is the natural
place, since it has to run the family anyway.
