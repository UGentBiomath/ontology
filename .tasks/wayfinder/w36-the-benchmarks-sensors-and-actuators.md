# The benchmark's sensors and actuators

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
