# The scored error is against the truth, not the reading

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session)
- **blocked by:** —
- **map:** [[map]]

## Question

`perf_controller.m` computes the benchmark's published error statistics against the
**true reactor state**:

```matlab
SNO2error = SNO2refvec - reac2part(:,9);
SO5error  = SO5refvec - reac5part(:,8);
```

It loads `SO5sensorpart` and `SNO2sensorpart` two lines earlier and never uses them for the
error. The graph binds `wf:pi_e_COD` to `wf:bsm1_o2_e` — the controller's own error, which
is against the *measurement*. On the ideal flowsheet the two coincide, because
`wf:bsm1_o2_y` reads `wf:bsm1_r5_S_O` directly; on the on-instruments flowsheet from
[[w36-the-benchmarks-sensors-and-actuators]] they are two different numbers.

Nothing in the graph computes setpoint-minus-truth, and nothing can, because a setpoint is
a controller's tuning parameter today and a controller has no access to the truth.

## The design

Settled in full by grilling on 2026-09-01. Nothing here is open.

### An operating target is world-side

A setpoint is not measurable — nobody puts a meter on it — so the rule
[[w36-the-benchmarks-sensors-and-actuators]] settled ("a quantity measurable independently
of any model is a quality of the thing that bears it") does not decide the case. What
decides it is that a target is an operating decision, consulted by a controller and by an
evaluator alike, and belonging to neither.

- **`wf:OperatingTarget`** in `core/process.ttl`, `rdfs:subClassOf obo:IAO_0000030`
  (information content entity). *"An operating target is an information content entity that
  states the magnitude a quality of an operated system is intended to hold."*
- It carries `wf:hasMagnitude` and `wf:hasQuantityKind`, and reaches what it specifies
  through `obo:IAO_0000136` (is about).
- **`wf:StatedQuantity`**, also `core/process.ttl`: the union
  `wf:MeasurableQuantity ∪ wf:OperatingTarget`. *"A stated quantity is a measurable
  quantity or an operating target — anything of which one magnitude of one kind is
  stated."* `wf:MeasurableQuantity` survives unchanged beneath it, so everything keyed to
  measurability — `wf:SensorSeries`' `wf:columnTarget` restriction among them — is untouched.
- Four widenings, three of them to `wf:StatedQuantity`: the domains of `wf:hasMagnitude` and
  `wf:hasQuantityKind` (`core/process.ttl`), and the range of `wf:representsQuantity`
  (`core/model.ttl`). The fourth is `wf:boundTo` (`core/evaluation.ttl`), widened to
  `wf:ModelVariable ∪ qudt:QuantityValue ∪ wf:OperatingTarget` — **to the target
  specifically, not to `wf:StatedQuantity`**: binding an index symbol to a reactor's oxygen
  quality would mean scoring against the truth's magnitude, and that quality deliberately
  has none.

### The quality the target is about

BSM1 has no world-side individual for a reactor's oxygen concentration; the probe carries
`sosa:observes wf:DissolvedOxygenConcentration`, a quantity *kind*. Mint the missing
individuals — reactor 5's dissolved oxygen and reactor 2's nitrate nitrogen — as
`obo:BFO_0000019` qualities borne by `wf:bsm1_r5_contents` / `wf:bsm1_r2_contents` through
`wf:hasStateVariable` (`core/process.ttl:142`, present since the module was written and used
by no example). Neither carries `wf:hasMagnitude`: the run solves for it, which is what that
property's own comment already says.

`wf:bsm1_r5_S_O` and `wf:bsm1_r2_S_NO` gain `wf:representsQuantity` to those qualities. The
triangle the design turns on: the target is *about* the quality, the model variable
*represents* it, the index scores one against the other, and the index's definition mentions
neither a controller nor a model.

### The setpoint numbers move

`wf:bsm1_o2_sp_value` and `wf:bsm1_no_sp_value` are deleted from the controllers' tuning
sets; the numbers become the targets' magnitudes. All four `sp` variables — both loop
variants — gain `wf:representsQuantity` to the target. Same move as w36's six deleted
values, same reason.

### The indices

Ten indices, five per scale, keep their IRIs — `wf:MeanError_COD` and siblings — so
`wf:reportsIndex` lists, the runner's `INDEX_METRIC` and the CQs do not churn. Their labels
and definitions change: not "control error" but tracking error, *"the performance index
whose value is the time average of the signed difference between a target value and the
state it is set for, over an evaluation window."* No controller in the genus–differentia.

`wf:pi_e_COD` and `wf:pi_e_N` are **retired**, not repurposed: an IRI whose local name is
"e" denoting a quantity that has nothing to do with a loop is worse than a rename, and every
external reference to them is being rewritten anyway. In their place:

- `wf:pi_y_COD`, `wf:pi_y_sp_COD`, `wf:pi_y_N`, `wf:pi_y_sp_N` — symbol declarations, on the
  scales the suffixes name.
- `wf:pi_trackingError_COD` / `_N` — `wf:Expression`, `wf:hasOperator wf:Subtraction`,
  left `pi_y_sp`, right `pi_y`. The absolute-value and negation expressions and all ten
  `wf:hasIntegrand` lines move onto it.

In `bsm1-benchmark.ttl`, each of the ten `wf:bindsSymbol wf:pi_e_*` bindings becomes a pair:
`pi_y` to the reactor's state variable, `pi_y_sp` to the operating target.

Because the ideal loop's `e` already *is* setpoint-minus-truth, this is a numeric no-op on
every run scored today. It only bites on the on-instruments flowsheet.

### The shape

One SHACL shape on `wf:OperatingTarget`: a target states exactly one magnitude, is about
exactly one quality, and — at `sh:Violation` — its unit agrees with the quantity kind of the
quality it is about. The third is the only thing standing between this design and a
dimensionally-wrong error index that typechecks everywhere else.

### Gating

[[w38-the-scored-count-is-not-the-tiered-bar]] left five error statistics per loop printed
but ungated, on the grounds that they compare an ideal-sensor run against Matlab's
noisy-sensor column. That reason expires exactly when the basis matches: **gate them on the
noisy chain, leave them ungated on the ideal one.** The two manipulated-variable
spread/sample-change indices stay ungated regardless, on
[[w37-the-manipulated-variables-statistics-are-over-its-increments]]'s grounds. The
threshold is set from the noisy run's actual numbers, not chosen in advance — the ring test
publishes no band for these, so w38's no-band fallback (3% of Matlab) is the starting
proposal and a miss at 8% is a finding, not a threshold to loosen.

## Notes

- Not a blocker for [[w36-the-benchmarks-sensors-and-actuators]]. The ring test's `noisy`
  column carries the same 56 metrics per weather as its `ideal` column and **no** controller
  error or manipulated-variable statistic among them, so w36's settlement condition is
  reachable without any of this.
- CQs to ship: a target's unit agrees with the kind it is about (negative case included); a
  model variable and a performance index reach one target by their two different routes; an
  index that scores a target against a state names no controller.

## Resolution — 2026-09-01

Built as designed; nothing in the design changed on contact.

`wf:OperatingTarget` and `wf:StatedQuantity` are in `core/process.ttl`, the four
widenings are made, and `shapes/process-shapes.ttl` holds a target to one
magnitude, one quality, and a unit of that quality's dimension. The dimension
check compares vectors rather than quantity kinds: `wf:GM-COD-PER-M3` broadens to
`MassDensity` and `wf:DissolvedOxygenConcentration` to `MassConcentration`, so a
shared-kind test would have flagged every world quality BSM1 already states.

BSM1 mints reactor 5's dissolved oxygen and reactor 2's nitrate nitrogen with no
magnitude, the two targets set on them, and binds each index to the reactor's
state variable and to the target. The setpoint values are deleted. The ten
indices keep their IRIs. CQs 245–248, plus 216 and 249 on composition.

### The threshold, from the numbers rather than in advance

3% of Matlab, the same bar the rest of tier 2 uses, on the on-instruments chain
only — and on the ideal chain they stay reported, as w38 settled. Two exemptions,
neither about the sensor:

- The signed mean errors are **zero by construction**. A PI loop drives its mean
  tracking error to zero; Matlab's dry figure is −4.0e-4 against our +1.9e-4, and
  a percentage between two noise floors is not a test. Ungated, and named so.
- The six manipulated-variable spread, rise and range statistics are
  [[w37-the-manipulated-variables-statistics-are-over-its-increments]]'s open
  definition, which a matching basis does not settle.

That leaves eight gated. **28 of 30 pass across the three weathers**; rain and
storm are clean at 10/10. Dry weather's `IntegralAbsoluteError_N` and
`MeanAbsoluteError_N` read 3.77% and 3.78% — one quantity in two units, their
ratio the seven-day window exactly. The ticket said a miss here is a finding and
not a threshold to loosen, so it stays a recorded `NO` and leaves as
[[w42-the-nitrate-loop-tracks-a-little-worse]].
