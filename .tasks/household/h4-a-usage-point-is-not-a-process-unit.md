# A usage point is not a process unit

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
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
