# Every join totals every conservative

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Claude (session 2026-09-07)
- **blocked by:** [[h27-the-rationing-splitter-lands]]
- **map:** [[map]]

## Question

The join families are skinny in the direction of BSM1. `wf:FlowMixer` declares aggregate totals
for four conservatives on its first inlet only, so a mixer's *outlet* composition — the thing
every downstream unit reads — has no totals at all. `wf:PriorityMixer` declares none.
`wf:FlowSplitter` declares none. `wf:DrawoffSplitter` declares one, `wf:DRW_X_TSS_b`, because
BSM1's wastage stream needed it. An ontology should be equally developed to meet any flowsheet's
need, not developed toward the one case that has been run.

Settled in [[h25-one-vessel-serves-several-fixtures]]:

- **The roster goes to all six `wf:Conservative` members, uniform across every join family.**
  The reuse half of WaterFRAME needs BOD5 and the phosphorus that `models/removal-defaults.ttl`
  and `models/fixture-defaults.ttl` already reach for, which BSM1 never asked of a join.
- **Totals go where the number is distinct.** A mixer's `C_a`, `C_b` and `C_out` are three
  different numbers and each gets the roster. Every splitter's `C`, `C_a` and `C_b` are one
  number under three names, so the branches get it and the inlet does not.
- **An aggregate that compiles to no terms is omitted from the model rather than reading
  zero.** `build.py:_aggregate_terms` returns an empty sum when no component maps the
  conservative, and unmodelled then looks exactly like clean. Failing the build instead would
  reject every plant that does not model phosphorus, which is every plant there is. `check`
  reports which totals a given binding cannot answer.

What has to be decided first: **the symbol labels for BOD5 and PollutionUnit.** The existing
four fix the pattern — `X_TSS`, `COD`, `N_Kj`, `bCOD` — and the two new conservatives have no
abbreviation in the vocabulary yet. Agree those, then execute.

Roughly forty new symbols, the omission change in `build.py`, and the CQs that prove a total
reaches a compiled model — including a negative one for a total no binding can compute.

## Resolution

**The roster is ten, not six.** `wf:Conservative` has six direct instances, and four more
reach it through `wf:ReactionConservative`, which is a subclass of it — so the ticket's own
motivation, the phosphorus `models/removal-defaults.ttl` and `models/fixture-defaults.ttl`
state their numbers against, was not among the six it named. Every instance is in, on the
grounds that no other reading draws a line the vocabulary can defend, and an aggregate
nothing computes costs nothing once it is omitted rather than zeroed.

The two new symbol stems are `BOD5` and `PU`, both already the abbreviation their own unit
uses in `core/units.ttl`. Four more came with the wider roster: `N_tot` (as
`models/takacs1991.ttl` already labels it), `P_tot`, `CHG`, and `COD_e` for the signed
electron-equivalent balance — `COD_a` being taken by `wf:OrganicCOD`, which is what a COD
test returns and what a reader of a flowsheet expects. A stem carrying its own subscript
takes a comma before the slot, a bare stem an underscore.

**Twelve slots, 120 totals, 107 of them new.** A mixer's two inlets and its outlet are three
different waters; a splitter's inlet and its two branches are one number under three names,
so the branches carry the roster and the inlet does not. `wf:FlowSplitter` names its slots
`branch`/`remainder` rather than `a`/`b`, and its totals follow. The Turtle was emitted by a
throwaway script and committed; the script was not kept, since the roster moves about once a
year and `domain/flowsheet.ttl` is what a reader opens.

`wf:PhosphorusConcentration` and `wf:GM-P-PER-M3` are new in `core/units.ttl`, mirroring
nitrogen — the one piece of vocabulary the wider roster forced. Every other conservative
already had its unit.

**The omission is now explicit.** `build.py:_aggregate_terms` returned an empty sum when
nothing mapped the conservative and the slot compiled to zero; it is now left out of the
model and recorded on the builder, and `check.py:_aggregates` reports one `WARNING` per model
naming the conservatives its binding cannot total. Per model rather than per symbol: a plant
that models neither phosphorus nor charge would otherwise say so once per slot. The minimal
plant is the demonstration — its components carry `wf:COD` alone, so three `COD_e` totals
compile and twenty-seven are omitted across its mixer and splitter.

Four CQs (`cq310`-`cq313`), each mutation-verified in its own run. `cq310` walks
`?conservative a wf:Conservative`, so the reaction conservatives reach it only through the
subclass axiom; retargeting both rationing-splitter phosphorus totals fells it and nothing
else. `cq311` forbids a total over a splitter's inlet, `cq312` and `cq313` are the positive
and negative of a total reaching a component that can compute it. The `cq313` mutation —
giving `wf:ASM1_X_BH` a phosphorus composition coefficient — also fells `cq27`, interface
continuity catching the same defect from the other side. Two pipeline tests in
`tests/test_pipeline.py` hold the build and check halves, and `tests/golden_extract.json` was
regenerated: the diff is additions only, 46 symbols, 4 units, 5 kinds, no value moved.

313 CQs green, `validate.sh` green, `WaterFRAME/tests` 67 passed.

**A trap worth naming.** `WaterFRAME/tests/conftest.py` defaults its ontology root to
`WaterFRAME/ontology`, a submodule pinned 29 commits behind `newstart`. The suite must be run
as `WATERFRAME_ONTOLOGY=<ontology checkout> uv run pytest tests` or it reads the pin and
reports `45 passed, 19 skipped` — the skips being the tank, priority and rationing tests,
whose examples do not exist at that commit. Recorded in `.tasks/lessons.md`.

One ticket came out of it: [[h30-a-unit-names-the-substance-it-measures]].
`wf:GM-COD-PER-M3` is qualified for `wf:COD` and is the declared unit of every
`wf:OrganicCOD` and `wf:BiodegradableCOD` total, in `models/asm1.ttl` and
`domain/performance.ttl` as much as in the flowsheet. Nothing checks that a symbol's
`wf:aggregatesConservative` agrees with its unit's substance, which is why it has never
fired; that shape is the ticket's real deliverable. The disagreement predates this ticket,
which added twelve more totals on that unit and did not create it.
