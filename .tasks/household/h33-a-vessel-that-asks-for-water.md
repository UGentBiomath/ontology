# A vessel that asks for water when it runs low

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (h33 session, 2026-09-09)
- **blocked by:** —
- **map:** [[map]]

## Question

Four draws in the house have nothing to ask on their behalf.

[[h23-the-demand-the-floor-and-the-next-supply-down]] made the ask a control edge and gave
it to fixtures: `wf:SRC_Q_demand` travels down through the junctions and the vessel answers
with what it gave. Only a fixture owns a demand. A treatment unit has none — neither
`wf:FractionalSeparator` nor `wf:CappedReducer` declares one — and a vessel has none either,
so nothing in the vocabulary lets a tank say it is running low.

The house needs exactly that in four places: the tanker refilling the potable tank, the
reverse osmosis skid drawing on the rainwater tank, the rainwater top-up of the purified
greywater tank, and the blackwater tank's drain to infiltration. Constant rates were
offered and refused on 2026-09-08 — a tanker that arrives at a steady trickle is not a
tanker, and `rw_refill_count` counts visits.

- What asks: the vessel itself gaining a demand, a separate unit that watches a level, or a
  controller in `domain/control.ttl`'s sense reading `wf:TANK_V` and writing a flow.
- What the trigger is a claim about. A refill threshold is a fact about how the house is
  operated, not about the tank's works, so it is tiered differently from
  `wf:TANK_V_min`, which is where the vessel physically stops giving.
- Whether the threshold is a volume or a share of full. Stated as "ten percent empty" it is a
  share, and [[h1-storage-domain]] declared one bound on purpose: a full vessel overflows
  through a real port, so no capacity symbol exists for a share to be a share of. Either the
  threshold is authored as a volume, or a vessel gains the maximum this map has so far refused
  it.
- Whether it needs a hysteresis band. [[h2-pipeline-drains-a-tank]] and
  [[h23-the-demand-the-floor-and-the-next-supply-down]] both refused one, but a supply that
  switches on at a threshold and off immediately above it is the case that chatters, and
  the solver detects the event either way.
- Whether a delivery is a rate or a discrete arrival, which [[h6-author-the-household-case]]
  left to the authoring and this ticket now owns: the refill count is a count of somethings,
  and the family decides what.
- Whether the blackwater drain and the skid feed are the same question. Neither is
  level-triggered on the vessel it draws from in the way a refill is triggered on the vessel
  it fills, and one answer may not cover both.

Blocks [[h6-author-the-household-case]].


## Answer

**A `wf:Controller` does the asking, through one new model family, and it mints no
world-side vocabulary.** A controller is a `wf:Component`: it takes no port and carries no
stream, so the flowsheet is untouched and this is the path `bsm1-plant.ttl` already walks.
The four asks land on parameters that already exist — the tanker's flow, the skid's feed,
the blackwater tank's `wf:TANK_Q_out`, and one ask slot of the rainwater tank's drawoff
chain — so a level trigger is simply another writer of an ask, differing from a fixture's
demand only in reading a level instead of a schedule.
[[h23-the-demand-the-floor-and-the-next-supply-down]] settled that the ask travels as
`wf:writesVariable`, and it settled that only a fixture owns a demand: a vessel gaining one
would put a symbol on every tank that three of four never use.

**`wf:LevelSwitchedFlow`, prefix `LSF_`, in a new `ontology/models/level-switch.ttl`
beside `pi-controller.ttl`.** Six symbols — `LSF_V` read, `LSF_V_on`, `LSF_V_band`,
`LSF_Q_lo`, `LSF_Q_hi`, and derived `LSF_Q`. `wf:LevelSwitch` alone would name the sensing
device, and this family's whole content is what it *sets*.

**One family, two rates, and the direction is which rate is zero.**
`Q = if V < V_on then Q_lo else Q_hi`. A refill sets `Q_hi = 0`, the blackwater drain sets
`Q_lo = 0`. Fill-when-low and empty-when-high are then the same law with the branches
authored differently, so no mode switch exists and one family covers all four asks. The
skid is the fourth: it triggers on the **potable** tank's level, not the rainwater tank it
draws from. The skid makes potable water and the tanker is the fallback when it cannot keep
up, and both writing the same tank's supply at different thresholds is what makes the
fallback count mean anything.

**It reads `wf:TANK_V`, not `wf:TANK_h`.** One dimension end to end — threshold, band and
`V_max` all in m3. A depth threshold would need `wf:TANK_A` to relate to anything else in
the design. `wf:TANK_h` stays for whenever an instrument gets modelled.

**A delivery is a rate that switches, not a jump.** `solvers.py` calls `solve_ivp` with no
`events=` and nothing anywhere re-integrates in segments, so an instantaneous volume added
to `wf:TANK_V` is not expressible today. It is also not what a truck does: a truck empties
at a real discharge rate and leaves. `rw_refill_count` then survives as the number of times
the trigger turns on over the week — read off the trajectory, an output rather than an
input.

**The threshold is a volume, and the ticket's reason for asking was stale.**
`wf:TANK_V_max` does exist (`flowsheet.ttl:1617`); [[h1-storage-domain]] added it for the
overflow rule, so a share of full was sayable. It was refused anyway: a set point is
authored as a set point, and a share would move every trigger whenever someone re-sizes a
tank, which is a coupling nobody asked for.

**The threshold is a parameter of the asking device's model.** Never a symbol of
`wf:VariableVolumeTank`, and never a family default — plant-level only, on
[[h12-what-a-parameter-value-is-worth]]'s rule that gains, setpoints and bounds are a
plant's. `wf:TANK_V_min` is where the vessel's works physically stop giving; a refill
threshold is how the house is operated. The two numbers now cannot sit in the same place
and be confused.

**A band is required, and the rate answer is why.** Without one the potable tank fills to
`V_on`, switches off, is drawn below, switches on, and settles pinned at `V_on` with the
tanker delivering exactly the draw rate — the steady trickle refused on 2026-09-08, reached
from the other direction. On at `V_on`, off at `V_on + band`; with `band = V_max - V_on`
the truck fills the tank and leaves, and the visit count is countable. No `wf:minimumDwell`:
a band sized to fill the vessel already prevents the restart a dwell is for.
`wf:initiallyHolds` is stated on all four, because a band makes the branch in force depend
on the branch that was in force and at the first step there is not one.

**`wf:hysteresisBand`'s range widens to admit a `wf:ParameterSymbol`.** It hangs on an
`wf:Expression`, and expressions are declared by families
(`wf:TwoFilmTransfer wf:declaresExpression wf:aeration_onOffControl`), so a band is one
constant shared by every plant using the family. The house's four switches sit on four
differently-sized tanks. h12 settled that a setpoint is a plant's; the current range
contradicts that rule for the one setting `domain/control.ttl` §5 owns. The
`qudt:QuantityValue` form stays, so `wf:TwoFilmTransfer`'s demo band is untouched.

**Four `wf:Controller` individuals, no sensors and no actuators.** A model is `wf:modelOf`
a device, so each switch wants a bearer, but nothing requires the instruments:
`shapes/control-shapes.ttl` constrains only what a controller's variables read and write,
and `wf:readsSensor`/`wf:drivesActuator` are optional. Four invented lags would be four
numbers with no source, which h12 forbids landing. The tanker's controller is honestly a
level gauge and a standing order with the supplier — still a component that reads a level
and sets a flow.

**The band forces a latch the runner does not have, and the graph already claims
otherwise.** `check.py:79` blocks a conditional when no provider declares
`wf:detectsEvents`, which is what `cq162` checks — but `solvers.py:20-35` declares
`detectsEvents: True` for both LSODA and BDF while `_integrate` passes no `events=`, and
`run.py`'s header says outright that hybrid integration is not implemented. The gate passes
on a false claim. `examples/tank.ttl` survives it because its conditional pins a state at a
floor: the right-hand side goes to zero and LSODA stiffens rather than lying. A switch that
pushes the state back across its own threshold is the case that does not survive, and the
latch `domain/control.ttl` §5 promises "the runner carries between steps" is ill-defined
under an adaptive integrator that evaluates the right-hand side at rejected steps. That is
[[h37-a-solver-that-stops-at-the-crossing]], and the family lands on top of it as
[[h38-the-level-switch-lands]].
