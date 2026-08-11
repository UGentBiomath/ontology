# Design the control-and-actuation domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Claude (closed 2026-08-11)
- **blocked by:** [[w4-time-and-dynamics-domain]], [[w7-simulation-as-activity-domain]]
- **map:** [[map]]

## Question

BSM1's closed loop is a dissolved-oxygen controller on reactor 5's kLa and a nitrate
controller on the internal recycle flow. `ontology/` has no controller, no setpoint and no
actuator — `bridges/sensing.ttl` is read-only, with `sosa:observes` and no counterpart.

The domain to design, whole:

- **What a controller is.** Not a device and not a model. It is something that reads a
  quantity and sets another, continuously, to hold a target. BFO has `function` and `role`,
  and `domain/treatment.ttl` already uses both axes for process units. Where does a control
  function sit relative to the unit whose kLa it manipulates?
- **Actuation as the mirror of sensing.** SOSA has `sosa:Actuator`, `sosa:ActuatableProperty`
  and `sosa:Actuation`, and `bridges/observation.ttl` already BFO-aligns the sensing half.
  Whether the actuation half aligns by the same moves — actuation as process, actuatable
  property as quality — or whether setting a quality is a different relation than reading one.
- **Controlled and manipulated variables.** The DO controller reads a real quality of real
  water and sets a real parameter of a real blower. In a simulation it does neither: it reads
  a state model variable and writes a model parameter. The world side and the model side of a
  control loop are different loops. Both must be expressible, and confusing them must not be.
- **Setpoints and tuning.** A setpoint is a target value of a quantity — a number attached to
  something, so it answers to the numeric-grounding domain. Gains, integral times and
  anti-windup limits are the controller's parameters; whether they are `wf:ModelParameter`
  or something else.
- **Actuator limits.** kLa is clamped between bounds and the recycle pump has a maximum.
  A saturation limit is a constraint on a value. `domain/compliance.ttl` already models
  limits on values, for regulatory purposes. Whether that machinery generalizes or whether a
  physical bound and a legal bound are genuinely different things.
- **When control acts.** The controller runs on an interval, not continuously — which makes
  it an event in the solver. What the graph says about that, if anything.

Landing this domain means a module, competency questions, negative controls, both gates green.

## What [[w1-bsm1-in-todays-vocabulary]] hit

Written out in today's vocabulary, the open-loop and closed-loop BSM1 plants are the **same
graph**. They differ only in kLa_5 and Q_int, which the parameter tiers can value but which
nothing can mark as *held by a controller* rather than supplied. Whatever this domain lands
has to make those two protocols distinguishable in the TTL, not just in the run config.

## Seam left by [[w15-model-expression-domain]] (2026-08-06)

`core/expression.ttl` carries `wf:Conditional` and the relational operators, so an on/off
controller's switching logic is expressible as an expression tree today, and its condition is
required to bottom out in a relational operator — which gives the compiler a root function
(`lhs − rhs`) to hand the integrator as an event to stop at.

What w15 deliberately did **not** mint, because they are properties of a controller rather than
of the algebra: hysteresis band, minimum dwell time, initial mode. Without them a real on/off
controller chatters around its threshold, and no amount of event detection fixes that — the
crossings are genuine. Whatever this ticket mints for them attaches to a conditional expression;
the comment at `wf:Conditional` in `core/expression.ttl` marks the join.

## Resolution (2026-08-11)

`ontology/domain/control.ttl`, two model families in `core/model.ttl`, five shapes in
`ontology/shapes/control-shapes.ttl`, fourteen competency questions (cq147–cq160) over
`ontology/tests/instances_control.ttl`. Both gates green; every shape mutation-tested.

**A controller is a device and a model family, and its law is an expression tree.** Not a
rules engine (draft-1, and Katsiri's DiHydro), not a block diagram (OntoCAPE), not a device
holding a named algorithm and three bare gains (the legacy PRD). All three put the control
law outside the equations, and since [[w15-model-expression-domain]] landed the operator
roster that is no longer necessary. BSM1's own loops prove it is not sufficient either: both
are PI *with anti-windup and a tracking time constant*, which is an equation with an
integrator state, not a name with three numbers.

- **wf:ControlLaw** joins the law taxonomy — the only law there that states a regularity of
  how a plant is operated rather than of its physics.
- **The integrator is a `wf:StateSymbol` with a `wf:TimeDerivative`.** So closing the loop
  enlarges the plant's state vector by two, which is exactly what the reference
  implementation has, and the open-loop and closed-loop BSM1 graphs are now structurally
  different rather than the same graph valued twice. That closes w1's WALL 8 (cq150/cq151).
- **Saturation is `min(max(u, u_min), u_max)` over two parameter symbols.** No limit entity;
  `domain/compliance.ttl` bounds a water for a legal purpose and shares nothing with a bound
  on a device.

**Signals bind variable to variable.** `wf:readsVariable` and `wf:writesVariable`, both
functional, both between `wf:ModelVariable`s. No signal port is minted: dissolved oxygen in a
reactor is internal to that reactor's model, and a port for it would mean the reactor differs
between a plant that controls on oxygen and one that does not. A cascade is the same edge. No
class for a controlled or a manipulated variable — those are the objects of the two relations.

**No control-loop class.** A loop is the closure of the edges, and a loop entity can disagree
with them — the argument [[w7-simulation-as-activity-domain]] used to mint no result class.
The label a person points at is the **controller**, which is one individual per loop by
construction; a cascade is two.

**Actuation mirrors sensing and stops where sensing stops.** `wf:Actuator ≡ sosa:Actuator`,
`wf:sets` mirroring `sosa:observes`, `wf:ControlFunction` as the third branch of the objective
axis. No actuator taxonomy — the same reason `bridges/sensing.ttl` mints no device types.
`sosa:Actuation` and `sosa:ActuatableProperty` are skipped. A controller reaches the unit it
acts on through its actuator's `wf:partOf`, never directly (cq150). What a blower *sets* is an
air flow; kLa is the model's parameter for it, and the two meet at the controller's output
variable rather than by an identity.

**Switching.** `wf:hysteresisBand`, `wf:minimumDwell` and `wf:initiallyHolds` on a conditional
expression, closing the seam w15 marked. The latch — which branch is currently held — is
runner state, on the same line that keeps a trajectory's samples out of the graph.
`wf:executionInterval` is optional on a controller model; absent means continuous, so BSM1
pays nothing for it.

**Source preference is `wf:supplyRank` on the stream.** A preference among the supplies of one
inlet is a fact about the plumbing and holds whether a run realizes it as a blend drawing what
each source can give or as a valve on one source at a time. The ranks are authored and the
selection tree is compiled from them, so there is one statement rather than two that can drift.

### What this ticket did not settle

- **A controller gain has no QUDT quantity kind.** Its dimension is what is set over what is
  read — m3/(g COD·d) for the oxygen loop — and QUDT has nothing at that dimension, so minting
  one would strand it and fail `cq55`. The gain is therefore quoted against a reference error
  symbol, which keeps every unit one that already exists and states out loud what the published
  number is per. It also means a family fixes its signal units, which is why BSM1's two loops
  are two families rather than one.
- **Storage.** The decentralized-reuse scenarios this ticket was asked to make expressible —
  greywater appliances falling back to potable when a tank empties, an RO unit run off a
  rainwater level — turn on a tank level that fills and empties, and no module ships a buffered
  storage device, a storage model family, or the reuse stream kinds. The ranking and switching
  vocabulary is general over any model variable and will take a level the day one exists.
  Raised as [[w17-buffered-storage-domain]].
- **Named situations.** Katsiri & Makropoulos (2016) name the condition itself — *tank needs
  topping up*, *garden needs irrigation* — as a queryable thing between the threshold and the
  action. That is a monitoring affordance rather than a simulation one, and it is not minted
  here. Raised as [[w18-named-situations]].
