# Design the buffered-storage domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

Every model family in the ontology is flow-through — CSTR, flow mixer, the two splitters,
Takács. Nothing holds inventory between steps. There is no device class for a tank that fills
and empties, no state symbol for a level or a stored volume, and `wf:StreamKind` carries eight
media of which none is potable, reclaimed, greywater or rainwater.

That makes a whole class of system inexpressible, and it is the class the reuse half of
WaterFRAME exists for: a house drawing on a greywater tank until it runs dry and falling back
to potable, a reverse-osmosis skid started off a rainwater level to refill a potable tank, a
buffer tank absorbing a diurnal peak.

The domain to design, whole:

- **What a storage vessel is.** A process unit with a hydraulic function, or something else?
  Unlike every other unit it has no fixed relation between what enters and what leaves — the
  difference accumulates.
- **What the state is.** A level, a stored volume, or a stored mass per component. The choice
  decides whether a tank's contents can carry a composition and therefore whether a tank can
  sit inside a treatment train rather than only at its edges.
- **Emptiness and fullness.** "When there is no water there" is a state hitting a bound, and a
  bound on a state is not the same thing as the saturation bound on a controller output that
  [[w8-control-and-actuation-domain]] made a parameter symbol. Overflow and dry-run are the two
  edges, and a model that integrates through either is wrong rather than merely imprecise.
- **The reuse stream kinds.** Potable, reclaimed, greywater, rainwater, and whether they are
  stream kinds beside the eight or a different axis, given `domain/compliance.ttl` already
  carries a fitness-for-purpose vocabulary that says much the same thing about a water.
- **Demand.** A household draw is not a forcing at a plant boundary — it is an appliance
  pulling a flow at times of its own. Whether that is a forcing, a unit, or something new.

## Why now

[[w8-control-and-actuation-domain]] landed the vocabulary that would express the switching and
the source preference these scenarios need — `wf:supplyRank` on a stream, hysteresis and dwell
on a conditional, `wf:readsVariable` over any model variable — and demonstrated all of it on
BSM1. It is general over any model variable and will take a tank level the day one exists.
Nothing else is missing.
