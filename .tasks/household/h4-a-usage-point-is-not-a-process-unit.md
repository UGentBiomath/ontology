# A usage point is not a process unit

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-09-04)
- **blocked by:** [[h12-what-a-parameter-value-is-worth]], [[h15-where-the-household-numbers-come-from]]
- **map:** [[map]]

## Question

`core/system.ttl` defines `wf:ProcessUnit` as "a system that carries out one identifiable step
of a treatment or conveyance train". A kitchen sink does neither, and going down a list of
process units to find a sink in it reads as a defect. `instances_control.ttl` types the
washing machine as one today; that is the defect, not a precedent.

Settled 2026-09-02:

- **`wf:WaterUsagePoint` under `wf:System`**, a sibling of `wf:ProcessUnit`.
- **The port machinery widens to `wf:System`.** Six `rdfs:domain wf:ProcessUnit` in
  `domain/treatment.ttl`, *and* the `wf:Port ⊑ ∃wf:partOf.wf:ProcessUnit` restriction, which
  would otherwise entail an anonymous process unit behind every sink's port. Widening a domain
  is monotone — nothing that was a process unit stops being one — so no existing CQ can break.
  `cq34` is evidence this is what was meant all along: it runs a plant's inlet to its outfall,
  and a plant is a `wf:System`.
- **One class, with a `wf:UsagePointKind` individual roster** — shower, sink, toilet, washing
  machine, dishwasher, garden. Individuals rather than subclasses, the call `wf:StreamKind` and
  `wf:WaterUsePurpose` both already made. A toilet differs from a shower in what stream kind
  its outlet carries, which `wf:hasMedium` states; that is not a class distinction.
- **A consumptive draw is a legal dead end.** Garden irrigation returns nothing. Whether a
  usage point consumes is *derived* from having no outlet port, never declared — w12 already
  ruled the graph boundary-free by construction, and a flag restating the closure of the edges
  is the argument this map's predecessor used five times.
- **Demand is a forcing supplying a flow variable.** A washing machine is a real device that
  exists whether or not it is running; its schedule is a time series. `wf:mayBeSuppliedBy`
  (w36, `cq239`) already joins the two. The one thing to check is whether a *draw* needs a
  sign convention the graph states.

**Widened 2026-09-03.** A usage point also carries **what it emits**: the drainage volume
and the concentrations that come off that fixture, as family-default parameter values with
the plausible range and citation [[h12-what-a-parameter-value-is-worth]] settles, and
per-house instance overrides where a house is measured. This is the mirror image of
[[h5-treatment-as-recovery-and-removal]] — a usage point puts constituents in, a treatment
unit takes them out — and it is why the stream kinds stayed bare labels: greywater is
greywater by where it came from, and the numbers that distinguish it from blackwater hang
off the fixtures that produced it. [[h15-where-the-household-numbers-come-from]] supplies
the values.


## Resolution

`domain/premise.ttl` — the water-using side of a building — plus
`models/fixture-defaults.ttl` for what its fixtures drain, and the port machinery
of `domain/treatment.ttl` widened from `wf:ProcessUnit` to `wf:System` so a shower
and a clarifier connect the same way.

**A fixture emits a composition, not a load.** The alternative was tried on its
merits: a load added over the feed (`C_out = C_in + m/V`) is the only form that
lets a constituent accumulate around a reuse loop, and reuse is what this map
exists to simulate. It was dropped because the sources publish concentrations and
converting one to a load needs a per-use volume half of them never report, while
what a use adds dominates what the reuse water arrived with. The cost is stated
in the module rather than hidden: for a conservative that nothing in a train
removes — dissolved solids, the parameter this house's reverse osmosis is
published against — a fixed outlet composition cannot show accumulation, and
showing it needs the added-load term, which is a different family.

**A kind is a class, not an individual.** This reverses the 2026-09-02 settlement.
The precedent it rested on does not transfer: a `wf:StreamKind` is *pointed at* by
a property, and a port is not a greywater, which is what made individuals right
there. A fixture *is* a shower. And since the 2026-09-03 widening the kind carries
numbers, which is the job an `owl:hasValue` restriction on a class does — so
[[h5-treatment-as-recovery-and-removal]]'s arrow from kind to published set works
unchanged, with no property chain and no non-simple property.

Six kinds under `wf:WaterUsagePoint`: shower, sink, toilet, washing machine,
dishwasher, garden tap. Each states what it drains as a universal over its outlet
ports, so a house writes the fixture and the medium arrives from the class.
**The garden tap states the opposite** — `∀wf:hasOutletPort.owl:Nothing` — which
is how a use that returns nothing is recognised, no flag restating the closure of
the edges. That axiom turned out to be sharper than expected: giving a garden tap
a drain is not a wrong answer but a contradiction, which is why its competency
question had to be mutation-verified by deleting the fixture rather than by wiring
one.

**`wf:FixedCompositionSource`**, a fourth model family beside the three h5 carved:
`Q_out = Q_in`, and `C_out` a *parameter* rather than a derived symbol, because
the claim the family makes is that the outlet composition is given. Three symbols,
no expression — the flow definition is one symbol naming another, as
`wf:RED_Q_out` already is.

**The numbers are thin, and that is the finding.**
[[h15-where-the-household-numbers-come-from]] reported that per-fixture
concentrations essentially do not exist — studies pool fixtures into bathroom,
kitchen and laundry — and applying [[h12-what-a-parameter-value-is-worth]]'s rule
strictly leaves four values across two sets: mixed greywater COD from a
cross-study review, and blackwater nitrogen and phosphorus from one
characterisation campaign. Everything else h15 found was flagged as an untraced
compilation or an abstract-only reading, so it is absent rather than stated
weakly. Four kinds share the one greywater set; a set arrives the day someone
meters a fixture alone, and no kind changes for it to.

No microbiology: the campaign reports faecal coliform and the ontology has only
an *E. coli* count, and minting a parameter is a naming decision this ticket had
no mandate for. No blackwater oxygen demand: its range came from the untraced
compilation.

Volumes are not here at all. What a fixture draws is a forcing, and what drains is
what was drawn — so a drainage volume would be a third statement of what the
demand series and the port topology already say.

`instances_control.ttl`'s washing machine is retyped and given the drain it always
had; `wf:WaterUsagePoint` is asserted disjoint from `wf:ProcessUnit`, `wf:Stream`
and `wf:Port`, so that defect is now detectable rather than editorial.

Two existing competency questions were repaired rather than worked around.
`cq282` counted every unit reaching a family, and a family serving many kinds is
reached by many units — scoped to the supply it asks about, on the precedent h5
set with `cq136`. `cq286` compared two numbers of one symbol without asking what
each was a number *of*, so two sets about different constituents read as a
disagreement; it now requires the conservative to match.

Six CQs (`cq291`-`cq296`), all six mutation-verified. Two batched runs came out
clean — `cq291`/`cq293` in one, `cq292`/`cq295`/`cq296` in the other. `cq294`
fires under the only mutation available to it, typing a fixture as a process unit,
which by construction makes the graph inconsistent and therefore fires every other
guard question at the same time. 296 CQs, `test-cqs.sh` and `validate.sh` green.

### Left behind

- `instances_control.ttl` still carries `wf:house_greywaterComposition`, a local
  model family that says what `wf:FixedCompositionSource` now says generally. It
  was built to exercise two disagreeing default sets and `cq282`-`cq286` are
  written against it, so repointing it is real work with real breakage risk and
  was not attempted here.
- No shape guards a fixture default that names no constituent, the way
  `wf:StatedPerformanceShape` guards a stated removal. Widening that shape would
  put a premise symbol in `treatment-shapes.ttl`, and there is no
  `premise-shapes.ttl` to put it in instead.
