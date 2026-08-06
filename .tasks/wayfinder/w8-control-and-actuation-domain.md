# Design the control-and-actuation domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
