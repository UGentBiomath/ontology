# The settler declares a settling velocity, not a settler

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** —
- **map:** [[map]]

## Question

`wf:Takacs1991` looks finished and is not. It declares the double-exponential settling velocity,
five layer balances and the feed partition — enough to demonstrate the cell vocabulary, which is
what it was authored for. It cannot integrate a secondary clarifier.

Everything below is missing, and none of it is authoring:

- **Bulk flow.** A layer moves solids by settling *and* by the water carrying them: upward at
  Q_e/A above the feed, downward at Q_u/A below it. Neither velocity appears in any balance, and
  neither is a parameter of the settling law — they are the settler's hydraulic aspect showing
  through into its solids aspect. Which model declares them, and how a solids balance reads a
  hydraulic model's flow, is undecided.
- **The feed term.** The feed volume takes Q_f X_f / (A z) on top of both neighbours. Nothing in
  the graph states it.
- **The three interior regions share one right-hand side.** `wf:takacs_aboveFeedBalance`,
  `wf:takacs_feedLayerBalance` and `wf:takacs_belowFeedBalance` all point at
  `wf:takacs_interiorRhs`, while the comment above them says they are separate balances precisely
  because their terms differ. The partition is real and the expressions have not caught up; the
  three become genuinely different balances only once bulk flow and the feed term exist.
- **The flux limiter.** Takács clips the flux between two layers to the smaller of what the upper
  can release and the lower can accept, below the threshold concentration. It is a `min` over two
  expressions that each read a different neighbour, and the neighbour operators are unary.
- **Ten layers of solubles.** BSM1 carries seven soluble components through the settler
  (`soluble_layers: 10`, MODELTYPE 0 in `data/bsm1/parameters.json`) — they do not settle, they
  ride the bulk flow. Whether that is a second declared family, a second aspect of one model, or
  the same balance with the settling velocity zeroed is a design question, not a transcription.
- **The two outlets carry components, not solids.** A layer holds X_TSS. The effluent and the
  underflow are ASM1 state vectors. Reconstructing eight particulate concentrations from one
  solids number needs a stated rule; [[w1-bsm1-in-todays-vocabulary]] found the CBIM matrix
  absorbs COD→TSS in one direction, which does not settle the inverse.

Discovered while claiming [[w22-bsm1-plant-in-current-vocabulary]]: that ticket reads as
authoring throughout, and this part of it is a domain that has not been designed. w22 stays
blocked on it.

## Design (settled 2026-08-26)

Two defects found before the design questions, both in the shipped tree:

- **The settling velocity is a constant.** Both exponents read the threshold parameter `X_t`
  where Takács has the excess concentration `X - f_ns*X_f`. The velocity never reads the state,
  so it returns one number in every layer. `f_ns` and the feed's solids appear nowhere.
- **The neighbour terms read the wrong velocity.** The balances say `v * prev(X)` — this layer's
  velocity times the neighbour's solids. Takács needs the flux the neighbour releases, evaluated
  at the neighbour's own concentration.

Decisions:

1. **A layer holds every component, not an aggregate.** The family becomes generic in the
   transported component the way the CSTR already is: ten layers times fifteen components rather
   than ten solids states plus a second soluble family. It is not an approximation of BSM1's
   shape — every particulate settles at one velocity read off the total, so the feed's
   composition ratios are preserved layer by layer, through the flux limiter's `min` as well,
   which picks the same layer for every component when the ratios agree. Deletes the second
   family and the outlet reconstruction rule together.
2. **Settleability is a signed per-component coefficient**, dimensionless, on the symbol
   declaration, in the shape of a composition coefficient. It multiplies the velocity, so it is a
   mobility rather than a fraction of mass. A soluble carries zero and its settling term vanishes
   by arithmetic — no compile-time branch, so `core/simulation.ttl` §7 gains nothing. The sign is
   permitted and unused: a component denser than water sinks, one lighter rises, and that is a
   property of the component rather than of the vessel. Backing a negative one needs a velocity
   law that is not Takács.
3. **The family declares its own flows.** `Q_f`, `Q_u`, `A` and `X_f` are parameter symbols of
   the family, exactly as the CSTR declares `Q` and `C_in`; `Q_e`, `v_up` and `v_dn` derive from
   them. `Q_u` arrives from the downstream drawoff splitter's derived inlet flow, which is the
   demand-driven direction w12 designed for. No cross-aspect variable read is invented.
4. **The neighbour operators stay over bare symbols.** The settling flux becomes a derived
   symbol, so the limiter reads `min(J, next(J))` rather than shifting an expression. The
   semantics this fixes: `next(S)` means *S evaluated one control volume over*, shifting the
   whole definition including any neighbour reads inside it — not a textual substitution.
5. **Three interior trees, and the partition is purely hydraulic.** With the axis fixed, solids
   always move toward ordinal 1, so the settling subtree is identical in every region. Only the
   bulk term is partitioned, and it differs by which neighbour the water arrives from — which is
   a fact about which outlet the region drains toward. Flow-relative neighbour operators were
   rejected: a second operator pair one ticket after w9 settled the first, to delete one tree.
6. **Field-driven separation is a positive process genus.** Between `wf:SeparationProcess` and
   `wf:SedimentationProcess`, with flotation as its sibling so `wf:DAFUnit` stops hanging off the
   bare genus. The cut is against barrier-driven separation — filtration, membranes, screening —
   and it earns its place as the line between the units a layered one-dimensional model applies
   to and the ones that have no axis to discretise along. "Unmixed tank" was rejected: it is an
   absence, which w12 ruled against, and it collects plug flow, which separates nothing.
7. **The world side states the driving acceleration.** A quality inhering in the unit's contents,
   valued through w3's ordinary value node — 9.81 m/s² for a settler, some thousands of times
   that for a centrifuge. Nothing model-side reads it and after w3 that is not suspicious: world
   and model numbers are never the same assertion. Takács' `v_0` has absorbed g into a calibrated
   constant, which is a fact about Takács rather than a reason for the plant graph to be mute
   about the force acting in the basin. An acceleration and not a force, so it stays one number
   per unit rather than one per component. No field individual — BFO has no home for one, and a
   native class under nothing is the stub w14 spent a ticket deleting.
8. **An outlet port names the control volume it draws from.** `wf:FirstCell`/`wf:LastCell`
   already partition the cells; the model outlet port carries one. Found while checking: the
   minimal plant's tank in series exposes its state symbol at its outlet with nothing saying it
   means the last volume — a silent convention that had nothing to say about a unit with an
   outlet at each end of its axis. Inlets stay silent, `wf:feedCellOrdinal` already fixing where
   the inflow lands.
9. **Ordinal 1 is at the floor**, matching BSM1's own numbering, so the feed layer 6 and any
   per-cell initial condition from the reference implementation transcribe unchanged. The roster
   carries only a depth-downward ordering today, so this is one new ordering individual.

## Landed so far (2026-08-26)

Vocabulary that does not depend on the two open items below. Both gates green, 187 CQs.

- `core/process.ttl` — `wf:FieldDrivenSeparationProcess` between `wf:SeparationProcess` and
  `wf:SedimentationProcess`, with `wf:FlotationProcess` as its sibling.
- `domain/treatment.ttl` — `wf:DAFUnit` re-parented off the bare genus onto flotation;
  `wf:SeparationDrivingAcceleration` minted as a quality of a unit's contents.
- `core/model.ttl` — `wf:SettleabilityCoefficient` and `wf:hasSettleabilityCoefficient`;
  `wf:drawsFromCellRegion` on the model outlet port.
- `support/qudt-subset.rq` and `ontology/imports/qudt-units-subset.ttl` — `unit:M-PER-SEC2` and
  `quantitykind:Acceleration`, regenerated with no drift in the other 50 terms.

## The reference implementation, read (2026-08-26)

`BSM1/settler1dv4.c` with `BSM1/settler1dinit.m`. Three findings, two of which correct decisions
taken above.

**The array runs top to bottom, and `wf:DepthDownwardOrdering` already fits.** Settling carries
solids toward increasing index — a layer gains the flux at the interface below it and loses the
one above, with both outer interfaces pinned to zero — and the bulk term above the feed brings
material up from the next index. Ordinal 1 is the surface, ordinal 10 the floor. So decision 9 is
withdrawn: no new ordering individual is needed, the overflow draws from the first cell and the
underflow from the last, and the feed sits at ordinal 5.

**Nothing in the corpus is wrong.** `settler1dinit.m` sets `feedlayer = 5` while
`data/bsm1/parameters.json` records 6; the two count from opposite ends and agree. The published
layer table in `steady_state.csv` numbers from the floor — its layer 1 carries the underflow's
solids exactly and its layer 10 the effluent's — which is the reverse of the array, so a per-cell
initial condition transcribes reversed whichever ordering is chosen.

**The flux limiter.** With `J(m)` the settling flux leaving control volume `m` toward the floor:

    J = the volume's own flux                     above the feed, when the volume below is at or under X_t
    J = min(own flux, the flux below)             everywhere else

The limit is the *normal* case and the unlimited pass is the exception, which is the opposite of
the reading the structure alone suggests. Both branches are a comparison against the *next*
volume under the depth-downward ordering, so the neighbour operator is unary and one-sided
throughout, and the conditional's test bottoms out in a relational as w15 requires.

Two further details the tree has to carry: the settling velocity's floor is `f_ns` times the
**feed's** total solids, supplied to the block as an input rather than computed from any layer;
and the first and last volumes differ from their regions only in that the settling flux across
the outer interface is zero, not in their bulk term.

## Open

Nothing. **An aggregate totals a family's state**, which is what resolves the double count a
generic family would otherwise have: the layer's solids are its internals and the feed's are an
input, and the reference block confirms it by taking the feed's total solids as an argument
rather than computing one. No new property — `wf:aggregatesConservative`'s definition narrows to
the state symbols it always meant, which leaves ASM1 where it was, every composition-bearing
symbol of ASM1 being a state.

Remaining is authoring: the corrected velocity and its feed-derived floor, the derived settling
flux and its limiter, the bulk-flow and feed terms, the five regional balances, the settleability
coefficients on ASM1's components, the outlet ports' cell regions, and the CQs.

## Resolution (2026-08-26)

Authored. Both gates green, 194 CQs, 152 dimensional trees sound, 22 rows balanced.

`wf:Takacs1991` is now generic in the transported component, exactly as the CSTR is. `wf:Takacs_C`
is a concentration of any component; the settling velocity reads `wf:Takacs_X_TSS`, a derived
aggregate over the family's state, against a floor that is `f_ns` times the feed's solids — a
parameter of the family, which is what keeps the layer's own solids from being counted twice. The
component's own mobility enters once, as `f_s` in the settling flux `f_s v_s C`.

Two flux symbols and not one: `wf:definedBy` is functional, so a flux whose definition changes
across the feed partition has to be two symbols. `wf:Takacs_J_t` is the thickening flux,
`min(J_s, next(J_s))` unconditionally; `wf:Takacs_J_c` is the clarification flux, which passes the
volume's own flux when the volume below is at or under `X_t` and falls back to the same minimum
otherwise. Each of the five regional balances says which flux it releases and which it receives,
and the feed volume is the seam — it receives the clarification flux from above and releases the
thickening one below.

Bulk flow derives from the family's own flows: `Q_e = Q_f - Q_u`, then `v_in`, `v_up` and `v_dn`
over the surface `A`. Above the feed the water carries solids up toward the overflow, below it
down toward the underflow, and that difference is the whole content of the partition — the
settling terms are identical in every region.

Per-component settleability landed on all thirteen ASM1 components, the two outlet ports name the
volumes they draw from, and `wf:feedCellOrdinal` is 5 under the depth-downward ordering, which the
published layer profile confirms: the uniform block between the feed and the underflow runs
top-down ordinals 5 through 9.

Corrections the authoring forced:

- **`wf:aggregatesConservative` narrows to state symbols.** A generic family that carries the
  feed's solids as a parameter would otherwise total the arriving solids into the volume's own.
- **The neighbour shapes walked through definitions.** `wf:FirstRegionHasNoPreviousShape` and
  `wf:LastRegionHasNoNextShape` followed `wf:definedBy` inside their closure, so the first balance
  to read a neighbour's *derived* quantity rather than its state tripped them: the walk reached
  into `J_t`'s own definition and found the neighbour operator there. Both now cross `wf:definedBy`
  exactly once, at the start, which is what makes a symbol usable under a neighbour operator —
  under `next(S)` the definition is evaluated one volume over and belongs to that volume's frame.
  `cq165` had the same path and the same fix.
- **The per-cell initial conditions were fabricated.** Five of the ten held numbers appearing
  nowhere in `data/bsm1/steady_state.csv`. They now carry each component's share of the solids
  arriving at the settler, applied to the published profile, and are stated per component rather
  than as a solids total.

Seven CQs added (`cq190`–`cq196`), each mutation-tested: break the graph the way the CQ is written
against and the CQ goes red. Three CQs retargeted to the renamed state symbol (`cq164`, `cq165`,
`cq177`).

[[w22-bsm1-plant-in-current-vocabulary]] is unblocked.
