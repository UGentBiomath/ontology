# [MAP] The household water-reuse system, simulated

`wayfinder:map` · tracker: local markdown · tickets are the sibling `h*.md` files.

Frontier — open, unblocked, unclaimed (a ticket is unblocked when every ticket it
lists is closed). The `blocked by:` field is read one line at a time, so it stays on
one line however long it gets:

```sh
for f in .tasks/household/h*.md; do
  grep -q 'status:\*\* open' "$f" || continue
  grep -q 'assignee:\*\* _unclaimed_' "$f" || continue
  unblocked=1
  for b in $(grep 'blocked by:' "$f" | grep -o '\[\[[^]]*\]\]' | tr -d '[]'); do
    grep -q 'status:\*\* closed' ".tasks/household/$b.md" || unblocked=0
  done
  [ "$unblocked" = 1 ] && echo "$f"
done
```

## Destination

A knowledge graph of a household water-reuse system builds and runs an executable
simulation of it — storage with levels and bounds, demand-driven draws, ranked sources,
dynamic models for the treatment units, and the electrical energy they consume —
demonstrated by reproducing the household case-1 topology from a house TTL, with results
written back into the graph. `./validate.sh` and `./test-cqs.sh` stay green throughout.

## Notes

**Domain.** BFO-2020-aligned OWL ontology for water(-reuse) systems. Turtle serialization,
OWL DL + SHACL, one flat `wf:` namespace. Both gates (`validate.sh`, `test-cqs.sh`) bind
every change; every module ships competency questions and test instances.

**Skills every session consults.** `ontology` (Stanford 7-step + rdflib/pyshacl/owlrl
harness) for module design; `ontoread` for resolving BFO/OBO/QUDT CURIEs offline;
`grilling` + `domain-modeling` for the design sessions themselves. Comment hygiene rules
in `CLAUDE.md` are non-negotiable on anything that lands in `ontology/`.

**This map carries execution.** Wayfinder is plan-only by default; this effort overrides
that, on the same terms as `.tasks/wayfinder/`. The destination is a running simulation,
not a specification of one.

**Execution is licensed for a settled design, never for settling one.** A ticket may build
without asking only when nothing is left to choose. Naming terms, writing their definitions,
or deciding what a term's content is are choices, whatever the ticket is labelled — those
are grilled with JD first, and a `wayfinder:task` whose remaining work contains one is
mis-typed and gets re-typed rather than executed.

**Decisions that invent rather than express get an ADR.** `docs/adr/` starts here, with
`0001-the-household-case-adds-fallback-supplies.md`: the authored house gives four
purified-greywater-fed fixtures a potable fallback that `main`'s topology does not draw, because
on the source topology a reuse house fails closed and the map's own demonstration cannot happen.
Every claim about how often the house falls back to potable rests on that addition.

**Design in domains, not concepts.** A ticket that lands a module designs the whole domain
it names, rather than porting one concept at a time.

**Successor to `.tasks/wayfinder/`, sibling of `.tasks/design-studies/`.** That map's
destination is reproducing the BSM1 protocol and is substantially met; this one inherits a
working simulator and the vocabulary underneath it. It is where the *reuse* half of
WaterFRAME gets built — the half `CLAUDE.md` names and BSM1 never exercised. Two of that
map's tickets moved here rather than being resolved there, because buffered storage and
named situations both sit past its destination.

**The old draft is a scenario specification, not a design to port.** `main` carries
`household_case1.ttl` and `index.ttl` from the previous attempt: a topology of four tanks,
three treatment units and eight usage points, plus ~25 `owl:DatatypeProperty` declarations
naming what a house run needs — minimum potable level, maximum refill and purge rates,
external refill count, excess rainwater, per-fixture greywater concentrations, roof capture
and area, recovery and removal efficiencies, heads and pump efficiency. It carries **no
values and no equations**, and the legacy Python under the superproject's
`src/case_studies/household/` integrates no level anywhere — treatment is three microservices
applying fixed removal fractions. Read those files for what the house *is*; take no structure
from them.

**Energy is in scope as consumption, not as supply.** Pump power from head, flow and
efficiency, and energy per unit volume treated, attach to units this map builds. Optimising
over that number is `.tasks/design-studies/`'s business.

**The handoff bar, set 2026-09-08.** The frontier had begun widening away from the
destination — hardening tickets, cross-module refactors and a monitoring surface, each
spawned by the last. The bar every ticket is now judged against is: *can someone else take
`ontology/examples/household.ttl` and run it?* A ticket earns a place on the route only if
its absence stops that. Four were ruled out of scope under this bar; the dynamic-model,
energy and salt-accumulation tickets stay in scope but sit behind the run and are not
touched before it exists.

## Decisions so far

<!-- one line per closed ticket -->

- [Land the storage domain](h1-storage-domain.md) — `wf:StorageVessel` and
  `wf:VariableVolumeTank` in `domain/flowsheet.ttl`: the CSTR with its volume promoted to a
  state and the balance rewritten over **stored mass**, because `dC/dt = (Q/V)(C_in - C)`
  divides by a quantity that reaches zero as the vessel drains and a vessel that can empty
  therefore cannot carry concentration as its state. `C = M/V` is guarded exactly as
  `wf:mix_guardedMean` is, the test exact rather than a tolerance since a volume is never
  negative. **One bound, not two**: a full vessel overflows through a real port whose flow is a
  conditional, so only the lower edge is declared, by a new `wf:lowerBoundedBy` from a state
  symbol to the parameter symbol that floors it — the number itself an ordinary parameter,
  tiered like `domain/control.ttl`'s actuator limits. The overflow needed a `max` the design had
  not named, because the fullness test still holds as a full vessel begins to drain. `h` is
  declared so a level probe has something to point at, over the existing `wf:hasSurfaceArea`.
  `unit:GM` added through the subset generator, which added six lines and drifted nothing;
  `quantitykind:Volume` and `quantitykind:LiquidLevel` were already vendored for a tank that did
  not exist. `cq266` came out general rather than tank-local — no quality a state stands for
  carries a number, true of BSM1's `S_NO` and `S_O` as much as of a stored volume. Ten CQs
  (`cq257`-`cq266`), two shapes, 276 CQs, `test-cqs.sh` green. Seven of the ten
  mutation-verified in one batched run, each of six mutations flipping exactly its target and
  the three untouched staying green; `cq259`, `cq261` and `cq264` still owe theirs, and
  `validate.sh` was not run — both left to [[h2-pipeline-drains-a-tank]].

- [Teach the pipeline the tank, and drain one dry](h2-pipeline-drains-a-tank.md) — one tank
  fills, spills, drains and holds at its floor through the whole pipeline
  (`ontology/examples/tank.ttl`). Two balances per family needed no code: `_derivative_for`
  already keys on `wf:derivativeOf`. **The bound is enforced in the graph, not by the
  compiler** — a clamp on the bounded state's derivative drains the mass with no water
  leaving, and nothing generic tells the compiler which terms of a right-hand side are the
  outflow, so a derived `wf:TANK_Q_draw = if V > V_min then Q_out else 0` says it in the
  family, where the knowledge of which term a bound stops lives, and both balances read the
  draw through it. `cq277` forbids a bound no conditional ever tests. Event detection needed
  no new rule: `check._supply` already blocks a conditional-bearing model whose solver
  detects none. The `check` finding the ticket named was already dead — [[h1-storage-domain]]
  put the overflow in the family — replaced by `_floors`, blocking a state whose initial
  condition sits below its own bound. `wf:lowerBoundedBy` reaches the pipeline in one
  `extract.py` line. `cq259`/`cq261`/`cq264` mutation-verified, `validate.sh` green (the old
  red was another effort's, since fixed); 280 CQs, pipeline suite green.

- [The reuse waters are stream kinds](h3-the-reuse-waters-are-stream-kinds.md) — five new
  `wf:StreamKind` individuals — potable, reclaimed, greywater, blackwater, rainwater — added to
  `domain/treatment.ttl` and the `owl:AllDifferent` extended to thirteen. **A medium is a bare
  label fixed by origin.** The grilling put the alternative properly on trial: greywater and
  blackwater *are* separable by the concentrations they carry, and those ranges are what permits
  and legislation are written against. Defining a medium by a band was designed over two rounds
  and then deleted, because the machinery already exists elsewhere — a family-default parameter
  value *is* the typical number and an instance override *is* this house — and because a
  concentration is a property of the fixture that produced the water, not of the label. **Numbers
  live on units, never on media**: a usage point's model carries what it emits, a treatment unit's
  what it removes, mirror images. Asking what greywater typically carries stays a seven-pattern
  walk rather than a materialised shortcut, on the same grounds the axes were split in the first
  place. One greywater, kitchen included. `wf:Influent` gave up its `skos:closeMatch` to ENVO's
  sewage, whose definition — wastewater contaminated with faeces or urine — is blackwater exactly;
  ENVO has no greywater, blackwater or reclaimed-water term at all, verified against label *and*
  exact synonym. Four tickets came out of the round:
  [[h12-what-a-parameter-value-is-worth]], [[h13-grades-jurisdictions-and-floors]],
  [[h14-the-asset-register-and-the-process-side]],
  [[h15-where-the-household-numbers-come-from]]; [[h4-a-usage-point-is-not-a-process-unit]] and
  [[h5-treatment-as-recovery-and-removal]] widened rather than splitting. Three CQs
  (`cq279`-`cq281`) and one negative fixture; `cq281` walks the `owl:AllDifferent` list by hand
  because OWL-RL does not materialise `owl:differentFrom` from it, verified rather than assumed.
  All three mutation-verified in one batched run — each mutation flipped exactly its own CQ and
  `cq157`/`cq158`, which read the same ranked-supply example, stayed green. 281 CQs,
  `test-cqs.sh` and `validate.sh` both green.

  The process failure is on the record and in `.tasks/lessons.md`: this ticket was labelled
  `task`, its leftovers named five terms and their definitions, and a first pass built them
  without asking. The map's execution licence is now bounded in **Notes** — building without
  asking requires that nothing is left to choose.

- [Where the household numbers come from](h15-where-the-household-numbers-come-from.md) —
  literature numbers for what each fixture emits and each unit type recovers/removes, at
  [`research/h15-household-numbers.md`](research/h15-household-numbers.md), for
  [[h4-a-usage-point-is-not-a-process-unit]] and [[h5-treatment-as-recovery-and-removal]] to
  populate. Per-fixture concentration data barely exists in the literature — studies pool
  fixtures into bathroom/kitchen/laundry buckets, and dishwasher water quality is almost
  entirely unreported. Two disagreements reported as ranges rather than averaged: blackwater
  TN/TP differ 5-8x between a Jakarta study and Western treatment literature, and MBR
  phosphorus removal is 19-40% by review but 84.6% in one laundry-specific study. A tier of
  numbers is flagged lower-confidence (paywall-blocked primary-source checks) and should be
  verified before landing as a load-bearing default under
  [[h12-what-a-parameter-value-is-worth]].

- [What a parameter value is worth, and where it came from](h12-what-a-parameter-value-is-worth.md)
  — `wf:plausibleLow`/`wf:plausibleHigh` on the value node and `wf:holdsUnder` on the set, in
  `core/model.ttl`. **A spread is variation in the world, not confidence in a number** — the
  h15 findings had real scatter, unverified compilations and source disagreements all wearing
  one set of clothes, and only the first is what a spread claims; a number too poorly known to
  bracket carries none, and verification stays a gate on landing rather than a grade to
  publish, so no confidence vocabulary exists. Minted fresh rather than widening
  `core/study.ttl`'s bounds, which are a sweep instruction a run generator reads. Both ends are
  bare decimals sharing the node's own unit. `wf:holdsUnder` was forced by agreeing that
  *selection* belongs to the consumer: two competing sets were distinguishable only by a
  bibliographic string, which no agent can select on. Its range is open — a temperature, a
  place, a collection method. `wf:asm1_defaults` now states what was true and unstated, that
  its numbers are ASM1's at 15 °C, cited to the BSM1 manual they actually come from.
  Provenance is `dc:source` as `domain/compliance.ttl` already does it, required on every
  family default and satisfied by a citation on the value or on its set; the invented teaching
  values in `examples/minimal-plant.ttl` say they were invented. **Disagreement is found, not
  forbidden** — `build.py` ranks two disagreeing family defaults by nothing and takes the lower
  by sort order, but the graph still publishes both, because that is the honest state until
  somebody names what separates the sources; teaching a *run* to choose is noted on
  [[h7-run-the-household]]. Three shapes, three negative fixtures, and a real bug caught by
  them: `$this` inside a `UNION` in `sh:select` binds nothing, so one shape conformed on data
  built to violate it and its sibling fired for the wrong reason — both split into separate
  `sh:sparql` constraints, lesson recorded. Five CQs (`cq282`-`cq286`): the medium-to-values
  walk returns both greywater claims with their sources, one hop from a single source returns
  one number, the junction returns three sources and four claims rather than an average, and
  `cq285` permanently forbids a stream kind carrying a number. 286 CQs and all six fixtures
  green, `validate.sh` green.

- [The removal numbers for every unit kind](h16-removal-numbers-for-every-unit-kind.md) —
  page-cited removal and recovery numbers for every unit in `domain/treatment.ttl` and for
  units neither book names, in three files under `research/`. Three findings shaped
  [[h5-treatment-as-recovery-and-removal]]: some units are published as an effluent quality
  rather than as a removal, rejection is published by species rather than by aggregate
  parameter, and several unit kinds have no published number at all.

- [The treatment units as recovery and removal fractions](h5-treatment-as-recovery-and-removal.md)
  — **three model families carved by what a unit does to a stream, not by what device it is**:
  a fractional separator (a feed divided into a product and a reject, removals as shares of
  *mass*, both outlet compositions guarded against their own outlet running dry), a fractional
  reducer (one outlet, removals as shares of *concentration*, nothing balancing across it), and
  a capped reducer (`min(feed, ceiling)`, for the units the books publish as an effluent quality
  because the fraction moves with every feed — the minimum rather than the ceiling so a clean
  feed is never made dirtier). **The arrow points from the kind to the numbers**: a typical
  performance is true of a kind and of no particular unit, so a published set hangs off the class
  by an `owl:hasValue` restriction on `wf:drawsDefaultsFrom` and reaches every unit and every
  subkind through the reasoner — prototyped against four candidate shapes and the only one the
  reasoner materialises. A removal names what it is a removal of on one of two rosters, and the
  books make the water quality parameter the ordinary case and the conservative the special one,
  because rejection is published by species. Tables for reverse osmosis and the membrane
  bioreactor in `models/removal-defaults.ttl`, with two conventions stated in the module rather
  than left implicit: a midpoint where a source gives a range and no typical, and
  `f = 1 - r(1 - R)` where a source publishes a rejection and the family wants a mass share. No
  clarifier table (it needs kinds nobody has minted), no log credits (a log on a mass-share
  symbol is a number the arithmetic cannot honour). Four CQs (`cq287`-`cq290`), all four
  mutation-verified in one batched run that also fired three of the four new shapes; `cq136` was
  scoped to the plant it asks about, having counted every bioreactor in the graph. 290 CQs,
  `validate.sh` and `test-cqs.sh` green.

  Two tickets came out of it. [[h17-every-shape-proves-it-fires]]: `negatives.py` has an
  `--enforce-pairing` flag the gate does not pass, and 59 of 65 constraint-bearing shapes have no
  fixture, so a shape that silently stops matching passes forever — which is how both the `UNION`
  and the `VALUES` bug got through. [[h18-a-published-number-reaches-a-compiled-model]]: nothing
  consumes the tables yet, because they key on the conservative while the pipeline's component
  coordinate keys on a symbol, and one family serving many kinds needs the unit's
  `wf:drawsDefaultsFrom` as a filter the pipeline does not read.

  The harness gained a check of its own: `support/audit.py` now reports `DID NOT RUN` and fails
  when pyshacl hands back an exception in place of a report graph, or when the shapes graph
  declares no node shape. An aborted validation checked nothing, which is not the same as a run
  that checked everything and found violations.

- [A usage point is not a process unit](h4-a-usage-point-is-not-a-process-unit.md) —
  `domain/premise.ttl`, the water-using side of a building: `wf:WaterUsagePoint` under
  `wf:System`, six kinds, and `domain/treatment.ttl`'s port machinery widened to
  `wf:System` so a shower and a clarifier connect the same way. **A fixture emits a
  composition, not a load** — the added-load form is the only one that lets a constituent
  accumulate around a reuse loop, and it lost to the sources, which publish concentrations
  and rarely the per-use volume a load needs. **A kind is a class**, reversing the
  2026-09-02 call: a stream kind is *pointed at* by a property and a fixture *is* a
  shower, and since the kind started carrying numbers it wants exactly the `owl:hasValue`
  restriction [[h5-treatment-as-recovery-and-removal]] already uses. Each kind states what
  it drains as a universal over its outlet ports; the garden tap states
  `∀wf:hasOutletPort.owl:Nothing`, so a use that returns nothing is recognised rather than
  flagged — an axiom sharp enough that giving one a drain is a contradiction, not a wrong
  answer. `wf:FixedCompositionSource` is a fourth family beside h5's three, its `C_out` a
  parameter because what it claims is that the composition is given. **The numbers are
  thin, and that is the finding**: h12's rule applied strictly to h15's findings leaves
  four values in `models/fixture-defaults.ttl`, four kinds sharing the one greywater set,
  and no microbiology, no blackwater oxygen demand and no volumes at all. Two older CQs
  were repaired rather than worked around — `cq282` counted every unit reaching a family,
  `cq286` compared two numbers without asking what each was a number of. Six CQs
  (`cq291`-`cq296`), all mutation-verified in two clean batches except `cq294`, whose only
  mutation makes the graph inconsistent and so fires every guard at once. 296 CQs,
  `validate.sh` and `test-cqs.sh` green. Four tickets came out of it:
  [[h19-one-greywater-family-not-two]],
  [[h20-a-fixture-default-says-what-it-is-about]],
  [[h21-what-nothing-removes-accumulates]],
  [[h22-greywater-numbers-that-can-be-traced]].

- [The demand, the floor, and the next supply down](h23-the-demand-the-floor-and-the-next-supply-down.md)
  — **a fourth join family**, `wf:PriorityMixer` in `domain/flowsheet.ttl`: a demand given and the
  inlets decided by preference, which is the corner of the join lattice the flowsheet never had.
  Binary and chained like the other three, minting no world-side term because `wf:Mixer` already
  says nothing about arity. `domain/control.ttl` §6's promise that the selection is compiled from
  the ranks is **withdrawn** — it described a compiler nobody built, and a synthesised tree has no
  nodes for a band or a capacity to hang on. **A shortfall is measured, not predicted**: the first
  supply is asked for the whole demand and `wf:TANK_Q_draw` already answers with what it gave, so
  the tank family needed nothing added. **The ask travels as a control edge**, because `build.py`
  reverse-aliases only into an unfed upstream slot and a tank's outlet is derived and defined;
  `wf:writesVariable` carries it with no change in `WaterFRAME/`, verified at `build.py:861` and
  `:880`. The single-writer shape then sets the topology's cost — five fixtures on one tank means a
  `wf:DrawoffSplitter` chain summing the asks, and roughly fifteen junction units `main` never drew,
  accepted as verbose rather than risky over a manifold that would nest an unexercised third level
  of `wf:hasSubmodel`. **A fixture owns its demand**: `wf:SRC_Q_demand` is new and `wf:SRC_Q_in`
  now means what a fixture is *given*, so the two differ exactly when a tank is at its floor. The
  junction's outlet is what arrived, so the house may run short and every result about how much
  water it used is a result about how much it got. No hysteresis band, on
  [[h2-pipeline-drains-a-tank]]'s precedent. The shortfall is not a symbol —
  [[h11-what-the-house-consumes]] owns the index-versus-state question. **A rank is ranked within
  its consumer**, not within a port: under a junction chain the ranked streams feed different
  ports, which made `cq158`'s shape vacuous. Building it is [[h24-the-priority-mixer-lands]].

- [The priority mixer lands](h24-the-priority-mixer-lands.md) — `wf:PriorityMixer` is in
  `domain/flowsheet.ttl` with its eight symbols, `wf:SRC_Q_demand` is in `domain/premise.ttl`
  and `wf:SRC_Q_in` now means what a device is *given*, and `wf:writesVariable`'s definition
  dropped the word "controller" — a junction supplies a vessel's outlet flow the way a
  controller supplies a blower's. `ontology/examples/priority.ttl` runs it end to end through
  the pipeline (`tests/test_priority.py` in `WaterFRAME/`): a tank filled and not refilled
  reaches its floor in two hours, the ask falls through to the mains, and the delivered
  composition steps from 50 g/m3 to 5. Two of the design's three claims are demonstrated on
  that trajectory — **a forced variable is the source of a `wf:writesVariable` edge**, and
  **`PRI_C_out`'s guard holds when both supplies give nothing**. Six CQs (`cq297`-`cq302`), all
  mutation-verified in one batched run, and a first negative fixture for
  `wf:MixerModelArityShape`; both gates green at 302 CQs.

  **The third claim is false**: `wf:DRW_Q_a` and `wf:DRW_Q_b` are parameters, so a drawoff
  splitter hands each junction back the ask it wrote and consumes `wf:TANK_Q_draw` — what the
  vessel actually gave — nowhere. A tank at its floor would serve five fixtures their full asks
  and return a plausible wrong answer. That is [[h25-one-vessel-serves-several-fixtures]], and
  [[h7-run-the-household]] waits on it. **The rank half is unbuilt**: h23's walk back through
  the junctions is not expressible — SPARQL cannot hold a property path to junctions, and an
  unrestricted walk follows the reuse loop round to other fixtures' ranks — so the agreement
  shape and the rewritten `cq157`/`cq158` are
  [[h26-where-a-rank-sits-when-junctions-intervene]]; the rescoped *definition* stands. What
  grade a blend of two grades counts as went to [[h13-grades-jurisdictions-and-floors]].

- [When one vessel serves several fixtures](h25-one-vessel-serves-several-fixtures.md) — **a
  fifth join family**, `wf:RationingSplitter`: a short supply divided in proportion to the flows
  asked of it, filling the last empty corner of the join lattice as the splitter dual of
  `wf:PriorityMixer`. Nine symbols under `RAT_`, the share guarded exactly as
  `wf:mix_guardedMean` is and the second branch a remainder so the two sum to the inlet exactly —
  which is also why the remainder alone carries `wf:MassBalanceLaw`: nothing flows at `Q_ask`,
  which is a control signal, not water. **Pro rata is associative over a binary chain**, because
  the asks already sum upward the way `wf:DRW_Q_in` does, so each node knows the total ask below
  it and a chain of binary nodes gives the exact n-way answer — [[h23-the-demand-the-floor-and-the-next-supply-down]]'s
  worry does not apply to this rule, and the manifold stays set aside. Rank order lost because it
  would need a world-side claim ordering *consumers*, which nothing in the vocabulary says and no
  house does; a bare gate lost because it is the same arithmetic minus the general case.
  `wf:DrawoffSplitter` keeps BSM1, where a settler cannot refuse the return and wastage pumps,
  and stops being used in the house. **A vessel gains a maximum draw rate, because without one no
  rationing rule is testable** — until now a tank gave everything or nothing, so every candidate
  rule collapsed to the same step function and no trajectory could tell them apart;
  `wf:TANK_Q_max` takes no family default, a cap being a fact about one outlet's works rather
  than about vessels. Two shapes with negative fixtures: a rationing splitter's inlet must be fed
  by the unit its `Q_ask` writes to, or pro rata hands each branch more than it asked; and a
  drawoff whose ask-chain reaches a lower-bounded vessel is forbidden outright, the guard walking
  `wf:writesVariable` rather than the stream graph, which exercises
  [[h26-where-a-rank-sits-when-junctions-intervene]]'s acyclic-control-edge move at one family's
  scale first. Building it is [[h27-the-rationing-splitter-lands]], and it needs no compiler
  change.

  The aggregate totals were found skinny in the direction of BSM1 — a mixer's outlet composition
  carries none at all — and widening them went to
  [[h28-every-join-totals-every-conservative]]: the full `wf:Conservative` roster uniform across
  all five families, totals wherever the number is distinct, and an aggregate that compiles to no
  terms omitted rather than reading zero. One claim made during the grilling and withdrawn:
  `build.py:_aggregate_terms` does return an empty sum when nothing maps the conservative, but
  the BSM1 plant builds 75 aggregates with none of them empty. The silent zero is insurance
  against the wide roster, not a live bug.

- [The rationing splitter lands](h27-the-rationing-splitter-lands.md) — `wf:RationingSplitter` is
  in `domain/flowsheet.ttl` with its nine `RAT_` symbols and eight aggregate totals, `wf:TANK_Q_max`
  caps a vessel's outlet and `wf:tank_drawRule` reads `if V > V_min then min(Q_out, Q_max) else 0`,
  and `ontology/examples/rationing.ttl` runs the whole thing through the pipeline
  (`tests/test_rationing.py` in `WaterFRAME/`). One 6 m³/d tank, one rationing splitter, two
  priority-mixer junctions with a mains each — two mains rather than one, because
  `wf:SingleWriterShape` forbids two junctions writing one variable. **Pro rata is demonstrated
  rather than asserted**: asks of 12 and 6 against a 6 m³/d cap are served 4 and 2, which is
  `Q_max · ask / Σask` exactly, and each junction covers its own shortfall of 8 and 4 from the
  mains; under the cap the asks are met whole with no mains flow, at zero demand the guard holds,
  and at the floor the vessel gives nothing. No compiler change, as h25 predicted —
  `RATIONING_PLANT` in `pipeline.py` is the only addition. Both shapes fire against their negative
  fixtures, `wf:RationingSplitterSupplyShape` walking from the branch ask through `wf:writesVariable`
  and back down the stream graph to the splitter's own inlet. Seven CQs (`cq303`-`cq309`), 309 green,
  `validate.sh` green; `cq291` and `cq301` were rescoped rather than worked around, having counted
  every fixture drain and every fallback ask in the graph. Two leftovers went to
  [[h29-the-rationing-cqs-earn-their-keep]]: the seven CQs owe their mutation verification, and
  `wf:TANK_Q_max` has nowhere to land in `tests/instances_storage.ttl`, which carries no parameter
  values at all.

- [The rationing CQs earn their keep](h29-the-rationing-cqs-earn-their-keep.md) — **all seven flip.**
  Each of `cq303`-`cq309` was mutated at the axiom it asks about and run through the real gate: drop
  `RAT_Q_ask_a` from the asked share, flip the guard to `<`, point `RAT_Q_a` at the unguarded
  quotient, type the ask sum a mass balance, drop `TANK_Q_max` from the capped draw, cut the washer
  junction's write, retype the splitter a drawoff. The batched harness had reported nothing because
  it grepped for `PASS`/`FAIL`, which `audit.py` writes nowhere near a CQ. Two mutations say more
  than their own CQ: the unguarded-share mutation fells `cq304` too, and the drawoff retyping also
  trips `wf:DrawoffSplitterBoundedSupplyShape` and `wf:DrawoffSplitterSupplyShape`, the shape and
  the CQ catching one defect from opposite sides. `wf:TANK_Q_max` stays out of
  `tests/instances_storage.ttl`: that file answers `cq263` and binds no parameter of the tank family
  at all, so a set for one number would be arbitrary and a full one would be for a model no run
  compiles. No ontology file changed; 309 CQs green.

- [Every join totals every conservative](h28-every-join-totals-every-conservative.md) —
  **the roster is ten, not six.** `wf:Conservative` has six direct instances and four more
  through `wf:ReactionConservative`, so the ticket's own motivation — the phosphorus
  `models/removal-defaults.ttl` states its numbers against — was not among the six it named.
  Every instance is in: no other reading draws a line the vocabulary can defend, and a total
  nothing computes costs nothing once it is omitted rather than zeroed. Six new symbol stems,
  each already the abbreviation its own unit uses or its own module's label — `BOD5`, `PU`,
  `N_tot`, `P_tot`, `CHG`, and `COD_e` for the signed electron-equivalent balance, `COD_a`
  being taken by `wf:OrganicCOD`, which is what a COD test returns. **Twelve slots, 120
  totals, 107 new**: a mixer's two inlets and its outlet are three different waters, while a
  splitter's inlet and branches are one number under three names, so the branches carry the
  roster and the inlet does not. Emitted by a throwaway script and committed; the script was
  not kept. `wf:PhosphorusConcentration` and `wf:GM-P-PER-M3` are the only new vocabulary the
  wider roster forced. **The omission is explicit**: `build.py` left a total nothing maps
  compiling to zero, and now leaves it out of the model, with `check.py` reporting one
  `WARNING` per model rather than one per slot — the minimal plant compiles three `COD_e`
  totals and omits twenty-seven. Four CQs (`cq310`-`cq313`), each mutation-verified in its own
  run; `cq310` reaches the reaction conservatives only through the subclass axiom, and the
  `cq313` mutation also fells `cq27`, interface continuity catching the same defect from the
  other side. Two pipeline tests, `golden_extract.json` regenerated with additions only. 313
  CQs, `validate.sh` green, `WaterFRAME/tests` 67 passed — **which needs
  `WATERFRAME_ONTOLOGY` set**: the suite's default root is a submodule pinned 29 commits back,
  under which it reports `45 passed, 19 skipped` and the tank, priority and rationing tests
  never run. Lesson recorded. One ticket came out of it,
  [[h30-a-unit-names-the-substance-it-measures]]: `wf:GM-COD-PER-M3` is qualified for `wf:COD`
  and is the declared unit of every `wf:OrganicCOD` and `wf:BiodegradableCOD` total across
  three modules, and nothing checks that a symbol's `wf:aggregatesConservative` agrees with
  its unit's substance.

- [A unit names the substance it measures](h30-a-unit-names-the-substance-it-measures.md) —
  **no live error: the probe over the whole graph found zero mismatches.** The collision the
  ticket read as a bug is a convention applied consistently in four places, never written
  down and never checked. A fraction stated on its parent's scale shares its parent's unit —
  organic COD and biodegradable COD on `wf:GM-COD-PER-M3`, and Kjeldahl nitrogen on
  `wf:GM-N-PER-M3`, which the ticket did not name. BOD5 is what separates the two candidate
  relations: it *is* a fraction of the organics and a gram of it is *not* a gram of COD, so
  **"is a fraction of" and "is stated on the scale of" are different claims** and only the
  second is what a unit check wants. The ticket's own fix was refused: `instances_model.ttl`
  already states bCOD composition coefficients as `1.000 g COD/g COD`, so minting
  `wf:GM-bCOD-PER-M3` would repoint 28 symbols to contradict a number already in the graph.
  What landed is the missing statement and the check resting on it — `wf:statedOnScaleOf`
  (functional, conservative to conservative) and `wf:SymbolSubstanceAgreementShape`. **Total,
  not fractions-only**: all ten conservatives name a scale, reflexively for the seven that own
  theirs, so a conservative given none fires the shape instead of passing through a fallback
  branch indistinguishable from self-scaling. `cq316` was written existential and rewritten
  universal after a mutation failed to flip it — one surviving family satisfied the ASK. Four
  mutations, each flipping exactly its target; 283 CQs, both gates green. The
  composition-coefficient check was scoped out on measurement rather than taste: 34 coefficients
  are exponent-0 self-ratios with no numerator to compare against, so it reaches a minority of
  its targets — [[h31-a-coefficient-is-stated-on-a-basis]].

- [Greywater numbers that can be traced](h22-greywater-numbers-that-can-be-traced.md) — four of six
  gaps closed against tables actually read; greywater nitrogen and solids come back as two
  primary sources disagreeing by an order of magnitude. A second pass then superseded both
  with the Helsingborg dataset, and verified that the one greywater number already in the
  graph rests on an untraceable table. Blackwater's only microbiological number is faecal
  coliform, which the ontology has no term for.

- [What a model carries, and what it is a quantity of](h35-what-a-model-carries.md) —
  `core/model.ttl` and `domain/qualities.ttl` landed. **`wf:Conservative` was misnamed —
  five of its ten instances were fractions**, not conservatives: OrganicCOD,
  BiodegradableCOD, KjeldahlNitrogen, BOD5 and PollutionUnit don't balance across
  reactions, so they are `a wf:Fraction` now, not `a wf:Conservative`. New common parent
  `wf:SubstanceQuantity` (ICE), with `wf:Conservative` and `wf:Fraction` disjoint under
  it. Three new properties: `wf:quantifiesConservative` (functional object property,
  symbol → substance quantity, the structural link a symbol IS), `wf:fractionOf`
  (functional, fraction → substance quantity, nested — BiodegradableCOD fractionOf
  OrganicCOD fractionOf COD), and `wf:splitBy` (annotation, like `wf:quantifies`,
  pointing at BFO disposition/function classes). `wf:aggregatesConservative` became a
  subproperty — totalling is a kind of quantifying — and its range widened to
  `wf:SubstanceQuantity`. `wf:statedOnScaleOf` and `wf:forConservative` domains widened
  likewise. **BFO-anchored axes** in `domain/qualities.ttl`: `wf:Solubility` and
  `wf:Biodegradability` are subclasses of `obo:BFO_0000016` (disposition);
  `wf:MetabolicFunction` is a subclass of `obo:BFO_0000034` (function). Seven value
  subclasses (Soluble, Particulate, ReadilyBiodegradable, SlowlyBiodegradable,
  NonBiodegradable, Heterotrophic, Autotrophic). `wf:splitBy` is annotation because the
  values are classes — the same trade-off `wf:quantifies` already made for constituents.
  **ASM1 retrofitted**: 28 triples on the fifteen existing symbol individuals, no new
  IRIs, no golden fixture changes. Two existing CQs (`cq310`, `cq314`) rescoped from
  `wf:Conservative` to `wf:SubstanceQuantity`. Nine new CQs (`cq317`–`cq325`), both
  gates green at 325 CQs. Left to [[h18-a-published-number-reaches-a-compiled-model]]
  (how a removal keyed on a lump reaches fraction-keyed symbols) and
  [[h32-what-a-plant-tracks-when-nothing-reacts]] (how a plant states its roster).

- [What a plant tracks when nothing reacts](h32-what-a-plant-tracks-when-nothing-reacts.md) —
  a plant **states** what it carries, through `wf:tracksComponent` on its flowsheet model
  (range the union of `wf:SymbolDeclaration` and `wf:SubstanceQuantity`), and the compiler's
  scan for substance-qualified states of families with processes goes. **A symbol earns its
  existence only where a model resolves a substance more finely than the substance quantity
  does**: ASM1's `S_S` is the soluble readily-degraded part of the organic oxygen demand and
  nothing else names that, so its thirteen symbols are its components; the house splits
  nothing, so its four components are `wf:OrganicCOD`, `wf:TotalNitrogen`,
  `wf:TotalPhosphorus` and `wf:TSS` themselves. A first pass proposed four shadow symbols to
  keep the range uniform and JD rejected them — the only thing they could carry is a unit,
  and a unit is already reachable from a substance quantity through the quantity kind it
  qualifies, while `models/fixture-defaults.ttl` had already keyed every number on the
  conservative. So no new symbols, no new class, and `wf:StateSymbol` needed no widening.
  The transport-only families need nothing: they declare neutral-unit concentrations, so
  `_generic_symbols()` already makes them per-component and `wf:SEP_f`/`wf:RED_f` become a
  removal fraction per component, which is what `models/removal-defaults.ttl` publishes. A
  plant stating nothing stays legal and carries one unnamed component, which is what
  `tank.ttl`, `priority.ttl` and `rationing.ttl` want. Three CQs (`cq326`-`cq328`), all
  mutation-verified in one batched run; 328 CQs, both gates green. **The compiler edit landed
  too**: `extract.py` reads the property, `roster()` returns what the configured model tracks,
  the golden fixture gains eleven empty `tracksComponent` lists and nothing else. The
  pipeline suite reads its ontology through a submodule pinned 71 commits back;
  `tests/conftest.py` parameterises that as `WATERFRAME_ONTOLOGY`, a first run here forgot
  to set it, and three failures from the stale pin were briefly recorded as real red. Green
  against the live checkout either side of the change. The pin now has to move with it,
  which waits on the ontology branch being pushed.

- [A published number reaches a compiled model](h18-a-published-number-reaches-a-compiled-model.md)
  — one model family serves many kinds of unit, so `wf:parameterSetFor` alone was never the
  entitlement and `build.py` saw every separator's and every fixture's published set at once.
  `wf:drawsDefaultsFrom` is the filter and the pipeline reads it now: `extract.py` walks
  `rdf:type/rdfs:subClassOf*` to the `owl:hasValue` restriction on the kind — a property path
  rather than a reasoner, since `load()` is a bare parse and nothing in `waterframe/` had ever
  read a class hierarchy — and `build.resolve` narrows the family tier to the sets this
  model's unit draws for *this* family before ranking what is left. **A unit entitled to
  nothing takes the family's offers as they stand**, which keeps `wf:asm1_defaults` reaching
  BSM1 and is `cq286`'s own rule, so the graph and the compiler now say the same thing. Kind
  specificity is the one piece not built: `treatment.ttl` promised a subkind's set beats its
  parent's and `_narrowness` ties instead, so `cq329` forbids the arrangement until a ranker
  exists rather than leaving a warning nobody reads. Four tests in
  `tests/test_entitlement.py`, both halves mutation-verified; 71 pipeline tests green.
  [[h19-one-greywater-family-not-two]] folded in and closed with it — a model family invented
  for one test file gave way to `wf:FixedCompositionSource`, its two disagreeing greywater COD
  claims kept rivals by the supply drawing both sets, `cq282` and `cq283` gaining the
  entitlement hop and every `# expect:` unchanged. 329 CQs, both gates green.

- [A model that says nothing about a substance](h34-a-model-that-says-nothing.md) — A
  published table is written for the substances someone measured, and a unit does nothing to
  the rest. Two things were in the way. A published number says which *substance* it is about
  (`wf:forConservative`, `wf:forParameter`) and the compiler matched on which *slot*
  (`wf:forComponent`), so a table of four numbers reached every slot alike and none of them
  correctly; `build.resolve` now matches a substance against the roster slot that stands for
  it, exactly, so a number about organic COD does not answer a slot holding biodegradable COD,
  and a laboratory parameter answers no slot until a plant tracks one for it. Then **a
  parameter symbol says what it stands at when nothing states it**, as an expression over its
  own family's symbols: a reducer's removal stands at zero, a separator's at `1 - r` — the
  share of the flow it diverts, because a constituent it does nothing to goes where the water
  goes and zero would concentrate it in the product — a capped reducer's ceiling at `C_in`,
  which spares it an infinity it has no way to write. `wf:FixedCompositionSource` gained
  `wf:SRC_C_in` and the same fallback: **the family's fixed composition was a shorthand, not a
  law**, and a fixture fixes what its characterisation names and adds nothing to the rest.
  `check` reports the substances each model leaves alone, because a forgotten removal and a
  deliberate one read the same in the file. `cq330`, `cq331`, ten tests in
  `tests/test_unstated.py` with both halves mutation-verified; 331 CQs, both gates green.

- [A fixture default says what it is about](h20-a-fixture-default-says-what-it-is-about.md) —
  `wf:StatedCompositionShape` in `shapes/treatment-shapes.ttl`, beside the removal shape it
  mirrors. **No `premise-shapes.ttl`, and `shapes/` does not mirror the module tree** — the
  files merge into one graph, carry no `owl:imports`, and `treatment-shapes.ttl` already names
  `core/model.ttl` and `core/units.ttl` terms; the near-symmetry was never a rule and is now
  written down as not one in `CLAUDE.md`. **A separate node shape rather than a fourth arm**,
  on a mechanical ground: `support/negatives.py` pairs one fixture with one node shape, so an
  arm added to a shape that already has a fixture ships reported-as-covered and unproven.
  **The obligation attaches to publishing** — written universal the shape fired on six
  committed values, and the split was exact: every value in a `wf:FamilyDefaultSet` names a
  conservative, every value in a `wf:InstanceParameterSet` names none, because
  `examples/rationing.ttl` and `examples/priority.ttl` allocate flow over a single unnamed
  component and contain the word `Conservative` zero times. So the shape reaches only family
  defaults, the line [[h12-what-a-parameter-value-is-worth]] already drew for provenance. Two
  constraints, not three — scale does not transfer to a concentration — and `wf:SRC_C_out`
  alone. `wf:StatedPerformanceShape` left universal: no instance-level removal exists anywhere
  in the repo, so it is green by coverage, and the first one is the moment to decide. One
  negative fixture and `cq332`; both arms mutation-verified in one batched run, each firing on
  its own node, with `cq285`/`cq286`/`cq289` green throughout. 332 CQs, 74 node shapes, both
  gates green.

- [Where a rank sits when junctions intervene](h26-where-a-rank-sits-when-junctions-intervene.md)
  — **the walk is expressible; the premise it was blocked on was wrong twice over.** Property
  paths cannot type the units they cross, but that rules out only `+` over the hop, and one hop
  is plain SPARQL because `wf:Mixer` is a real class. The model-side alternative was never
  available as described: `wf:writesVariable` is functional, so `writesVariable+` is a single
  spine reaching only the first-preferred supply. **The rank stays world-side** — a flowsheet
  with no model still states what it draws on first. **`wf:ultimatelySupplies`**, stream to the
  system it reaches, derived by a recursive `sh:SPARQLRule` walking *forward* through mixers
  only, so the reuse loop exits at the first non-mixer and gathers no other fixture's ranks;
  demonstrated on a two-junction chain with the loop wired in before the call was made. Costs
  one keyword, `iterate_rules`, on a `RuleExpandRunner` the harness already runs. **No depth
  bound** — the unrolling on the table was refused because its number would have been the
  household's, not the domain's. **A rank orders the supplies of a system**, not of a water
  usage point: [[h33-a-vessel-that-asks-for-water]] already has a tank with two. The agreement
  shape is a **bridge check** — which inlet is asked first is a model-side fact — and
  `instances_control.ttl` gains the junctions its wired-straight-in fixture never exercised.
  Building it is [[h36-the-rank-walk-lands]].

- [A vessel that asks for water when it runs low](h33-a-vessel-that-asks-for-water.md) — **a
  `wf:Controller` on one new model family, minting no world-side vocabulary.**
  `wf:LevelSwitchedFlow` in `ontology/models/level-switch.ttl`, prefix `LSF_`, six symbols and
  one law: `Q = if V < V_on then Q_lo else Q_hi`. **The direction is which rate is zero** — a
  refill sets `Q_hi = 0`, the blackwater drain sets `Q_lo = 0` — so fill-when-low and
  empty-when-high are one family with no mode switch, and all four of the house's asks are
  covered. A controller is a `wf:Component`, takes no port and carries no stream, so the
  flowsheet is untouched; the ask lands on parameters that already exist and is another writer
  of `wf:writesVariable`, differing from a fixture's demand only in reading a level instead of a
  schedule. It reads `wf:TANK_V`, not `wf:TANK_h`, for one dimension end to end. **A delivery is
  a rate that switches, not a jump**: `solve_ivp` is called with no `events=` and nothing
  re-integrates in segments, and a truck empties at a real rate anyway, so `rw_refill_count`
  becomes the count of on-transitions — a result, not an input. The threshold is a **volume**
  and a **parameter of the asking device**, never of `wf:VariableVolumeTank` and never a family
  default, on h12's rule that setpoints are a plant's; the ticket's reason for asking was stale,
  since `wf:TANK_V_max` has existed since [[h1-storage-domain]] added it for the overflow.
  **A band is required, and the rate answer is why**: without one the tank settles pinned at the
  threshold with the tanker delivering exactly the draw rate, which is the steady trickle refused
  on 2026-09-08 reached from the other direction. `wf:hysteresisBand`'s range therefore widens to
  admit a `wf:ParameterSymbol` — it hangs on a family-declared expression, so today one band is
  shared by every plant using a family, and the house's four switches sit on four differently-sized
  tanks. Four `wf:Controller` individuals, no sensors and no actuators: nothing requires them and
  four invented lags would be four numbers with no source. The skid triggers on the **potable**
  tank, not the rainwater one it draws from. **The band forces a latch the runner does not have,
  and the graph already claims otherwise** — `solvers.py` declares `detectsEvents: True` for LSODA
  and BDF while `_integrate` passes no `events=`, so `check.py`'s conditional gate and `cq162` pass
  on a false claim; `examples/tank.ttl` survives only because its branch pins a state at a floor.
  That is [[h37-a-solver-that-stops-at-the-crossing]], with
  [[h38-the-level-switch-lands]] on top of it, and h6 now waits on the pair.

- [A solver that stops at the crossing](h37-a-solver-that-stops-at-the-crossing.md) — **a
  band is what makes a conditional latch, and the latch is carried between segments rather
  than decided inside the right-hand side.** Only a `wf:Conditional` carrying a
  `wf:hysteresisBand` becomes a switch, so `examples/tank.ttl`'s floor clamp and BSM1's
  minimum and maximum arms compile as before and no trajectory moves. `build.Switch` puts
  the branch in force, a margin closure and a band closure on the `System`; `run` integrates
  to the horizon with one terminal event per switch, flips the switch that fired and
  restarts at the crossing, joining the samples across segments. Nothing in the right-hand
  side chooses a branch, because an adaptive integrator evaluates it at rejected steps and at
  times it later walks back. **The crossing is a signed distance, not a boolean** — `_margin`
  is `left - right` signed positive where the condition holds, which needs the condition to be
  a comparison, and `check` blocks a band on anything else. The event is `margin + band`
  falling to zero while the branch is held and `margin` rising to zero while it is not, which
  is [[h33-a-vessel-that-asks-for-water]]'s asymmetry read generally: **a condition in force
  keeps holding until it is violated by the band; out of force it takes force the moment it is
  satisfied.** The demo band's comment in `instances_control.ttl` described the other
  convention and was corrected. **The band, not a counter, stops the chatter** — after a flip
  a switch sits a full band from its next root, so 10 000 restarts means a switch with nothing
  holding it and the run says so. A latch stated against the state a run begins in gives way
  outside the band and stands inside it, which is also how two switches crossing at one instant
  both take effect, and an unstated `wf:initiallyHolds` is read off the initial state rather
  than being an error. The band reads as either a `qudt:QuantityValue` or a
  `wf:ParameterSymbol` through the same `_node_closure`, so
  [[h38-the-level-switch-lands]]'s range widening needs no second pass over the Python.
  **`wf:minimumDwell` is refused, not faked**: a dwell is a time and `build` converts no
  units, so `check` blocks an expression stating one — the vocabulary keeps it, this
  deployment does not offer it. `detectsEvents: True` for LSODA and BDF is now a claim
  `_integrate` honours, so `check`'s conditional gate and `cq162` rest on something real.
  Eleven tests in `tests/test_switch.py` on a hand-written System; `validate.sh`,
  `test-cqs.sh` and the pipeline suite green.

- [The level switch lands](h38-the-level-switch-lands.md) — **built what
  [[h33-a-vessel-that-asks-for-water]] settled, on the runner
  [[h37-a-solver-that-stops-at-the-crossing]] gives it, nothing more.**
  `ontology/models/level-switch.ttl` declares `wf:LevelSwitchedFlow`'s six symbols and
  the structural law alone; `wf:hysteresisBand` and `wf:initiallyHolds` are a
  deployment's, asserted onto the same shared expression from `examples/level-switch.ttl`,
  exactly where `models/two-film.ttl`'s switch already puts them in
  `instances_control.ttl`. `wf:hysteresisBand`'s range now admits a `wf:ParameterSymbol`
  alongside `qudt:QuantityValue`; the demo band keeps its literal form. The example is one
  vessel, one `wf:Controller` with no port and no stream, `V_band = V_max - V_on` so a
  burst fills the vessel and stops; run against the actual solver rather than assumed, it
  drains 0.6 days then cycles refill/drain, three bursts landing inside the six-day
  horizon. Two shapes catch what `wf:SwitchingOnConditionalShape` does not —
  `wf:LevelSwitchNoZeroRateShape` and `wf:LevelSwitchBandWithinCapacityShape` — each with a
  negative fixture, plus three CQs. No compiler change needed, confirming h37's claim;
  `waterframe/pipeline.py` gained `LEVEL_SWITCH_PLANT` and `tests/test_level_switch.py`
  runs the example end to end. `validate.sh`, `test-cqs.sh`, pipeline suite green.
  [[h6-author-the-household-case]] is unblocked — this was its last open dependency.

- [A substance quantity is a component the compiler can use](h39-a-substance-quantity-is-a-component.md)
  — **a substance quantity now says the two things a symbol says, and a component is
  whichever kind of thing says them.** `wf:concentrationKind` names the scale, stated on
  the seven substances that own theirs, so the lookup is `wf:statedOnScaleOf` then
  `wf:concentrationKind` for all ten alike and organic COD is read at COD's kind without
  restating anything. Deriving it from the substance exponents was refused on measurement:
  four TSS kinds carry a lone exponent of +1, and the three fractions carry none.
  `wf:standsForSubstance` carries the identity, with `wf:quantifiesConservative` beneath it
  — quantifying is a way of standing for — rather than widening a property whose definition
  would then have been false. Two shapes with fixtures, three CQs mutation-verified, 342
  CQs, both gates green. The house went from `KeyError: 'wf:OrganicCOD'` inside `check` to
  a clean build: 35 fixture compositions and 4 effluent caps resolve where none did, and
  `check` names one untouched substance instead of every fixture. 105 pipeline tests green.
  [[h6-author-the-household-case]] now waits on [[h40]] alone.

- [A vessel holds one inventory per component](h40-a-vessel-holds-one-inventory-per-component.md)
  — **a vessel's inventory is a concentration, so the rule already in the compiler
  resolves it.** `wf:TANK_M` and `wf:TANK_r` are gone; `wf:TANK_C` is the state and
  `dC/dt = Q_in (C_in - C) / V`, guarded on `V > 0`. Both outlets carry the vessel's own
  concentration and cancel, so only the volume balance names what leaves. A mass density
  is what marks a symbol as one per component, so no vocabulary and no compiler change
  was needed — the house went from 8 states to 20. `wf:TANK_M` was the only extensive
  state in the repository, and the four small tank plants track no components, which is
  why the rule had never met the case. The real failure was frozen, not equal: `dM/dt`
  compiled at component `None` and read slots no step instantiated, which the compiler
  minted holding zero. `_blind` seeded from the definitions while `live()` reached
  through the balances too; it now seeds from both, and the mismatch is a `BuildError`.
  `r` was `0.0` in all eight places it was ever valued — a vessel that reacts gets a
  biokinetic aspect, which already resolves per component. 343 CQs, both gates green.
  [[h6-author-the-household-case]] is unblocked — this was its last open dependency.

- [Author the household case in the current vocabulary](h6-author-the-household-case.md) —
  **the house runs without workarounds, so the ticket closed on its own condition.**
  `ontology/examples/household.ttl` (printed from `support/gen-household.py`) and its
  one-week demand series extract, `check` clean (no blocking finding), `build` to 20 states
  — four concentrations and a volume in each of four vessels — and `run` integrates `0 → 7`
  days in ~3.8 s, finite throughout. Both blockers landed as real fixes, not patches:
  [[h39]] made a substance quantity a component the compiler resolves, and [[h40]] made the
  vessel's inventory a concentration. Both gates green at the close: `validate.sh` and
  `test-cqs.sh` at 343 CQs. Two findings came out of verification: the garden tap's
  ambiguous `SRC_C_out` (no kind narrows it, two disagreeing greywater compositions both
  reach it; nothing reads it) is [[h41-a-kind-that-draws-no-defaults]], already open; and
  `examples/tank.ttl` no longer terminates at its declared 1e-8 / 1e-10 tolerances after
  h40's `M → C` rewrite — the tank's bare floor/overflow conditionals have no band, so
  `build.Switch` does not latch them and LSODA chases the discontinuity the C-state's `1/V`
  stiffened. The household is unaffected (it runs in ~3.8 s) and the other small plants still
  run in ~0 s. It does not block the destination but blocks
  h40's "pipeline suite green" claim, which never ran `tests/test_tank.py`; raised as
  [[h42-the-tank-fixture-hangs-at-its-declared-tolerances]], an open grilling ticket, not
  fixed here. [[h7-run-the-household]] is about the trajectory now, not the wiring.

- [Run the household](h7-run-the-household.md) — **the house runs for 360 days under
  rainfall, with the storage edges behaving.** `support/gen-household.py` was widened to a
  12-month, rainfall-driven scenario (`SCENARIO = "jds_exp"`, default): a roof forcing
  (20 m² capture area, 0.81 rain coefficient, 12 monthly rainfall depths from the
  colleague's 5-year series), an `rw_refill` unit and `sw_rwRefill` level switch on the
  rainwater vessel, and 360-day horizon with BDF at 1e-6 / 1e-8. The stiffness that blocked
  the 7-day run at the vessel floors was fixed in two moves: **`wf:TANK_V_band`** — a
  hysteresis band parameter on the tank family's draw rule (`tank_drawRule`), latched via
  `wf:hysteresisBand` + `wf:initiallyHolds true`, so a vessel that drains to its floor does
  not chatter the solver — and **BDF instead of LSODA**, because LSODA hangs at the overflow's
  bare `V >= V_max` conditional (the discontinuity at V_max stiffened by the `1/V` in the
  concentration balance). The overflow stays a plain conditional: a vessel at its ceiling is
  stable (`dV/dt = 0` when `Q_over = Q_in - Q_draw`), so the solver needs no band there.
  `wf:hysteresisBand`, `wf:minimumDwell` and `wf:initiallyHolds` moved from `control.ttl` to
  `core/expression.ttl`, where the `wf:Expression` class they range over lives — both
  `flowsheet.ttl` and `control.ttl` already import it, so no new edge was added. Five tests
  in `tests/test_household.py` check the invariants: every volume finite and non-negative,
  every concentration finite and non-negative, the full 360-day horizon reached, the
  rainwater vessel drains and refills, and the refill keeps it above its floor. 729 states, 9
  switches, 34 561 samples, ~150 s; `validate.sh` and `test-cqs.sh` both green at 343 CQs.
  The rwRefill switch fired 38 times; the rainwater vessel drained from 20 m³ to ~1.0 m³ and
  refilled to ~2.9 m³. The rwRefill switch's `q_lo` / `q_hi` were swapped (it refilled when
  the tank was OK, not when it was low) — fixed. **`h42` is the open dependency**: the tank
  fixture (`examples/tank.ttl`) hangs at LSODA because its bare overflow conditional stiffens
  the `1/V` in the concentration balance; the household is unaffected (BDF handles it), and
  the small plants run in ~0 s, but `tests/test_tank.py` needs the solver or the overflow
  latched the same way.
- [[h42-the-tank-fixture-hangs-at-its-declared-tolerances]]: floor and weir both latched on `TANK_V_band`; the draw stops at V_min and resumes at V_min + band; every vessel fixture states a band, and an unstated band now blocks.

## Not yet specified

- **The rainwater supply side.** Roof capture as a forcing — area, capture coefficient, a
  rainfall series — is arithmetic the language already writes, but nothing has decided
  whether a roof is a unit, a forcing, or a quality of the house.
- **Infiltration as a real model.** The house's infiltration unit takes blackwater and
  purified-greywater overflow and puts them in the ground. Whether that is a unit with a
  balance, a boundary the run cuts at, or a loss term is undecided.
- **The electrical supply side.** `household_energy_timeseries.ttl` on `main` carries a
  grid, a 3 kWp rooftop PV array, an electrical panel and ports in a second commodity.
  A whole second flowsheet; nothing in the water side needs it first.
- **Demo surface.** Inherited from `.tasks/wayfinder/`: notebook and/or interactive
  flowsheet. In scope, shape unknown.

## Out of scope

Ruled beyond this destination. Returns only as a fresh effort, if the destination is redrawn.

- **Optimisation** of any kind, over energy or anything else — `.tasks/design-studies/`.
- **Sewer-coupled or multi-plant simulation** — inherited from `.tasks/wayfinder/`.
- **Third-party backend adapters** — SUMO, WEST/Tornado, QSDsan.
- **A condition being met as a nameable thing** — [[h8-named-situations]]. Monitoring
  surface, not simulator; a run never asks what is going on right now.
- **Grades, jurisdictions and the floor on a limit** — [[h13-grades-jurisdictions-and-floors]].
  A run consults storage bounds, ranks and removal fractions, never a legal limit. The
  settled calls in the ticket stand as the design for whenever compliance reopens.
  A faecal coliform parameter belongs with it: it is the microbiological number the
  traceable literature reports for both greywater and blackwater, and nothing in a run
  consults one.
- **Unifying the asset register with the process side** — [[h14-the-asset-register-and-the-process-side]].
  A cross-module refactor, and the household has no sewer assets in it.
- **A shape checking a coefficient's basis** — [[h31-a-coefficient-is-stated-on-a-basis]].
  Zero violations exist in the graph and the shape would reach a third of the coefficients.
- **Proving every shape fires** — [[h17-every-shape-proves-it-fires]]. Gate hardening across
  every shapes module (59 of 65 constraint-bearing shapes lack a negative fixture), not the
  household; its absence doesn't stop someone else running `household.ttl`, only risks a
  future silent regression. `wf:StatedPerformanceShape`'s reach belongs here too: no
  instance-level removal exists anywhere in the repo, so whether it should be narrowed to
  family defaults as `wf:StatedCompositionShape` is cannot be decided until one does.
