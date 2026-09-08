# What a plant tracks when nothing reacts

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-09-08, h32 grilling)
- **blocked by:** [[h35-what-a-model-carries]]
- **map:** [[map]]

## Question

How does a plant with no reaction model say which substances it carries?

`build.py`'s roster is the substance-qualified state symbols of every model family that
declares a process (`build.py:285`). BSM1 gets its thirteen components from ASM1 that way.
The household declares no biokinetics — the membrane bioreactor is an effluent ceiling and
the reverse osmosis skid a rejection fraction — so its roster comes back empty, every
concentration symbol is a single scalar, and the house tracks one unnamed constituent:
whatever its tanks were filled with. `tank.ttl`, `priority.ttl` and `rationing.ttl` all
run that way, and it is fine for them.

It is not fine for the house. [[h15-where-the-household-numbers-come-from]],
[[h16-removal-numbers-for-every-unit-kind]] and [[h22-greywater-numbers-that-can-be-traced]]
put four cited numbers behind every water in the loop — organic COD, total nitrogen, total
phosphorus, total suspended solids — and `models/fixture-defaults.ttl` and
`models/removal-defaults.ttl` publish them keyed on the conservative. A one-component house
consumes one of the four and leaves the rest as facts nothing reads.

Settled 2026-09-08: the house tracks all four. What is open is what states it.

- What declares a tracked substance where no process declaration does? A roster on the
  plant, a non-reactive family whose states name the substances, or something the
  conservatives already carry.
- Whether it is world-side or model-side. A stream *does* carry nitrogen whether or not a
  model tracks it, and [[feedback-world-side-vs-model-side]]'s rule says a number
  measurable without a model is a quality of the thing.
- What the compiler reads instead of "the states of families with processes", and whether
  that is a widening of the existing rule or a second source beside it.
- Whether the transport-only families (tank, the five joins, the fixture source, the three
  treatment families) need anything at all, or whether they are already generic in the
  component and only the roster's source changes.

**Blocked 2026-09-08.** The grilling reached a hole rather than an answer. Every candidate
for declaring a tracked substance was a workaround for the same absence: no symbol in any
model says what substance it is a quantity of, so there is no term for a tracked substance to
be an instance of. [[h35-what-a-model-carries]] lands that, and this ticket's remaining
question — how a plant states which of them it carries — comes after it.

**Settled 2026-09-08, ahead of the grilling.** The roster is stated, not inferred from the
models. A model that says nothing about a substance leaves that substance untouched, which
requires the substance to exist independently of any model mentioning it — so a roster read
off what the families declare cannot be the answer, whatever declares it. Two of the four
candidates above are dead: a non-reactive family whose states name the substances, and any
widening of "the states of families with processes". What is left open is where a stated
roster sits and what `build.py` reads instead.

What a model does with a substance it never mentions is [[h34-a-model-that-says-nothing]],
which this ticket blocks: there is no slot to leave untouched until the roster names one.

Close to [[h18-a-published-number-reaches-a-compiled-model]], which asks how a table keyed
on the conservative reaches a symbol-keyed component slot, and probably ahead of it: there
is no slot to reach until the roster names one.

Blocks [[h6-author-the-household-case]] and [[h34-a-model-that-says-nothing]].

## Resolution

Grilled 2026-09-08. **A plant states what it carries, and a component is either a symbol
or a substance quantity depending on how finely the model resolves it.**

`wf:tracksComponent` (domain `wf:MathematicalModel`, range the union of
`wf:SymbolDeclaration` and `wf:SubstanceQuantity`) carries the roster. The compiler reads
it off the configured model instead of scanning the families for substance-qualified
states; the scan goes.

**A symbol earns its existence only where a model resolves a substance more finely than
the substance quantity does.** ASM1's `S_S` is the soluble, readily biodegradable part of
the organic oxygen demand — nothing else in the graph names that, so ASM1 mints a name and
the symbol is the component. The house splits nothing: its four are organic COD, total
nitrogen, total phosphorus and suspended solids, all four already substance quantities in
`core/model.ttl`, and it names them directly.

A first pass proposed four `wf:LUMP_*` shadow symbols so the roster's range could stay
uniform, and JD rejected them. They were ceremony. The only content they would have
carried is a unit, and a unit is already reachable from a substance quantity: grams-N-per-
cubic-metre has quantity kind nitrogen concentration, which is qualified by total nitrogen
at power one. Organic COD takes one further hop through the scale it is stated on. The
graph had also already written the answer — `models/fixture-defaults.ttl` keys every number
`wf:forSymbol wf:SRC_C_out ; wf:forConservative wf:OrganicCOD`, so the component coordinate
the house wants is the conservative and always was.

Consequences of the shape:

- **The transport-only families need nothing.** Tank, the five joins, the fixed-composition
  source and the three treatment families declare their concentrations in neutral
  `unit:GM-PER-M3`, so `_generic_symbols()` already makes them per-component. With four
  components they instantiate four ways instead of one, which makes `wf:SEP_f` and
  `wf:RED_f` a removal fraction per component — exactly what `models/removal-defaults.ttl`
  publishes.
- **A plant stating nothing stays legal** and carries one component its statements never
  name. `tank.ttl`, `priority.ttl` and `rationing.ttl` are about levels and routing and
  should not have to name a chemistry.
- **BSM1 states its thirteen** on each of its three flowsheet models.
- `wf:StateSymbol` needed no widening and no new class was minted, both of which the
  shadow-symbol shape would have forced.

**Landed in `ontology/`:** `wf:tracksComponent` in `core/model.ttl`; the thirteen on BSM1's
three flowsheet models; a reactive and a non-reactive plant in `tests/instances_model.ttl`;
`cq326` (every carried component reaches a substance quantity), `cq327` (no carried symbol
goes undeclared), `cq328` (published numbers meet a substance carried whole). 328 CQs,
`test-cqs.sh` and `validate.sh` both green, all three mutation-verified in one batched run —
each mutation flipped exactly its target and the other two stayed green.

**Landed in `WaterFRAME/waterframe/`:** `extract.py` reads `wf:tracksComponent` onto the
model record; `roster()` returns what the configured model tracks and the family scan goes.
`tests/golden_extract.json` regenerated — the whole diff is eleven `"tracksComponent": []`
lines, one per minimal-plant model, none of which tracks anything.

Two graphs needed work the shape exposed. `examples/minimal-plant.ttl` declares a
single-substrate teaching family of its own, so its roster is `wf:MB_S` and `wf:MB_X` and it
has to state them; a first pass asserted no example declared processes, on a grep of
`models/` and `domain/` alone, and the suite came back 13-red on that plant. Neither symbol
carried `wf:quantifiesConservative` — a gap [[h35-what-a-model-carries]]'s ASM1 retrofit left
in the teaching family, which nothing exposed until a roster had to say what its components
are quantities of. They now mirror ASM1: the substrate quantifies `wf:BiodegradableCOD`, the
biomass `wf:OrganicCOD`, and neither carries `wf:splitBy` because the family splits neither.

The suite reads its ontology through a git submodule pinned 71 commits behind this branch,
and `tests/conftest.py` already parameterises that as `WATERFRAME_ONTOLOGY`. A first run
here forgot to set it, reported three failures expecting `wf:MIX_COD_e_out` — a symbol only
this branch has — and this ticket briefly recorded that as real red. Against the live
checkout the suite is green, before and after the change.

Because the pinned ontology has no `wf:tracksComponent`, a default run of the suite now
gives BSM1 an empty roster. The pin has to move with this change; it can only move once
the ontology branch is pushed, which is 275 commits behind on `origin/newstart`.

Unblocks [[h6-author-the-household-case]] and [[h34-a-model-that-says-nothing]], which now
has a slot to leave untouched. Narrows [[h18-a-published-number-reaches-a-compiled-model]]:
its component-coordinate mismatch is gone for the house.
