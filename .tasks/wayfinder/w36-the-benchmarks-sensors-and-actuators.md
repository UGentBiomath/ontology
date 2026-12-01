# The benchmark's sensors and actuators

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session)
- **blocked by:** [[w35-run-the-protocols-closed-loop-legs]]
- **map:** [[map]]

## Question

The protocol's closed loop runs on **non-ideal** sensors and a non-ideal actuator, and the
ontology has neither. `bridges/sensing.ttl` observes, `domain/control.ttl` reads a variable and
writes one, and between the two there is nothing that lags, clips or adds noise.

What the reference implementation's `sensorinit.m` puts in the loop:

- **A dissolved-oxygen sensor**, class A: T90 = 1 min as a chain of two first-order lags,
  measuring range 0–10 g/m3, noise at 2.5% of range.
- **A nitrate sensor**, class B0: T90 = 10 min as a chain of eight lags, range 0–20 g N/m3,
  noise at 2.5% of range.
- **A transfer-coefficient actuator**: T90 = 4 min, two lags, between the controller's output
  and reactor 5's kLa.
- **Saturation limits that are the equipment's, not the controller's** — kLa5 at 360/d and
  Q_int at 92230 m3/d are blower and pump capacities the controller's anti-windup happens to
  read.

The domain to design, whole:

- **Where a lag lives.** A chain of first-order lags is a model with a state, so it could be a
  model family a sensor conforms to, exactly as a reactor conforms to ASM1. Or a property of the
  sensor that the binding layer turns into states. The first makes a sensor a modelled unit, the
  second makes it a declaration; both have to answer what T90 and n are *of*.
- **Noise as a forcing.** `data/bsm1/sensor_noise.csv.gz` is two zero-mean unit-variance
  channels at one-minute resolution, scaled by 2.5% of each sensor's range. A forcing file
  already drives a run — but an influent forcing enters the plant and this one enters an
  instrument, and its columns are per-sensor rather than per-component.
- **Range as a measurement limit.** A clip at 0 and 10 is not an actuator's saturation and not a
  quality limit; it is what the instrument can report.
- **What a controller reads, and what an index reads.** With a sensor in the loop the
  controller's error is against the *measurement*, and `perf_controller.m` computes the
  published error statistics against the **true reactor state**. The plant binds both to one
  variable today because ideal sensors make them the same number. Under noise they are two
  quantities and the index bindings in `ontology/examples/bsm1-benchmark.ttl` have to say which
  is which.
- **Whether the ideal case stays declarable.** The ring test scores both, so a plant has to be
  able to say its sensor is ideal without deleting it from the graph.

Settled by reproducing the ring test's `noisy` column where its `ideal` column is already met.

## Progress — 2026-08-31: the plant grows a world side

The grilling did not settle where a lag lives. It settled that the question was
mis-framed, and JD said so directly:

> "we were always making sure to split the model-side ontology and the real-world
> side ontology. Your set of questions seems to want to patch the real world and
> focus on the model, and that's wrong. hysteresis and max/min ranges are about a
> sensor, not its model"

The rule that came out of it: a quantity measurable independently of any model is
a quality of the thing that has it; a quantity that exists because the equations
do is the model's. A response time, a measuring range, a precision, a tank volume
and a pump's capacity are the first kind. A chain's stage count, a settler's ten
layers and ASM1's kinetics are the second. The either/or the ticket posed — a lag
as a model family or as a property of the sensor — dissolves: T90 is the probe's,
the two stages that reproduce it are the model's, and `wf:representsQuantity`
joins them.

Asked whether the retrofit could be instruments-first, JD refused: *"nope. If we
use real-life attributes in the models (which is super important!) we need to
make that happen now, not treat different entities differently."* So the reactor
volumes and the settler's area moved with the probes.

### What landed

- **`core/process.ttl`** — `wf:hasMagnitude`, a measurable quantity to its
  quantity value. Nothing in WaterFRAME gave a number to a quality before this.
  The only piece that is core: a volume, a diameter and a response time share it.
- **The qualities themselves went to the module owning the bearer**, following
  `sewer.ttl`'s `wf:hasCategory` and `treatment.ttl`'s `wf:hasStage`: a unit's
  working volume and surface area to `treatment.ttl`; an instrument's response
  time, range limits and precision to `sensing.ttl`; an actuator's setting limits
  to `control.ttl`. Both modules gain a function branch — measuring, and setting —
  so the objective axis covers what an instrument is for.
- **`core/model.ttl` + `tests/instances_instrument.ttl`** — three lag-chain
  families, two stages in oxygen, eight in nitrogen, two per day for the blower.
  Three and not one because a family fixes its symbols' units and its state
  vector's length. `c`, the stage constants in one ninety-percent response, is the
  bridge between the instrument's T90 and the model's chain: 3.8897 and 11.7709.
- **The forcing widened.** `wf:forcesModelVariable` supplies a model at one
  variable, for a signal no unit produces; the class definition is now *a series
  supplying a run with values it does not solve for*, of which a port-shaped
  influent is one case.
- **BSM1** states five reactor volumes, the settler's area, the two probes'
  response times, ranges and precisions, and what the blower and recycle pump can
  deliver. Six parameter values were deleted, not mirrored: the parameters reach
  the qualities. The controllers' `u_min`/`u_max` now reach the equipment's limits
  rather than carrying tuning constants that happened to equal them.
- **`wf:bsm1_closedLoopOnInstruments_model`** — the same units with the probes and
  the blower between the controllers and the plant. Two more controller models,
  because a controller model reads one variable and a loop closed on an instrument
  is not the same model as a loop closed on the truth.
- **One writer per parameter became one writer per flowsheet.** Two variants of a
  plant legitimately drive the same handle from different places; only two writers
  assembled into the same system are the error. `cq148` moved with the shape.

Answering the ticket's last sub-question: the ideal case stays declarable, and the
mechanism is flowsheet membership. The probes are in the graph with all their
qualities whichever loop a run assembles; `cq238` holds that.

CQs 232–238, each mutation-verified. Both gates green but for `cq216`, which is
red at HEAD from the previous commit and untouched here.

### What was left, and what closed it — 2026-09-01

All three landed, and the noisy column is scored.

- **The noise forcings and the noisy run configurations.** `wf:bsm1_sensorNoise`
  supplies each probe at one variable rather than across a port, from a pinned
  gzip of the reference noise; five more run configurations carry the protocol
  over the on-instruments flowsheet. Each loop variant starts its own
  integrator, a state belonging to one model and a value to one parameter set.
- **The controller-error indices scored the wrong error.** Settled and built as
  [[w40-the-scored-error-is-against-the-truth]]: an operating target is
  world-side, the ten indices integrate a target against the reactor's own
  state, and no controller appears in their definitions.
- **The pipeline resolves `wf:representsQuantity`.** `_days()` generalised to
  `_converted()`, a ratio of QUDT multipliers, so a datasheet's minutes reach a
  symbol declared in days.

**The settlement condition, met.** The closed loop on the instruments scores
**73/90 tier-2, 9/9 tier-3 (82/99)** across the three weathers, against the ring
test's noisy column — beside the ideal column's own 83/99. Its tracking errors
are gated on the matching basis for the first time, 28 of 30 controller indices
inside 3% of Matlab. The two misses are one quantity, the nitrate loop's
absolute tracking error, carried out as
[[w42-the-nitrate-loop-tracks-a-little-worse]].

`cq216` is no longer red: its claim that composition is one layer deep was the
wrong one, and it now asks that no index reaches itself.

### The original list, for the record

- The noise forcings and the noisy run configurations, in `bsm1-benchmark.ttl`:
  `wf:bsm1_do_w` and `wf:bsm1_nos_w` have no supply yet, which is correct for a
  plant file and is the run's business.
- **The controller-error indices still score the wrong error.** `perf_controller.m`
  computes them against the true reactor state; with a probe in the loop the
  controller's own `e` is against the measurement. Nothing in the graph computes a
  setpoint-minus-truth error — an index declaring its own `y` and `y_sp` would,
  and that is a `performance.ttl` design of its own.
- **The pipeline resolves no `wf:representsQuantity`.** A parameter with no value
  in a set has to follow it to the quality's magnitude, converting units on the
  way: a probe states its response time in minutes, as a datasheet does, and the
  symbol is declared in days.
