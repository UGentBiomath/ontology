# A run cannot give two models of one family different values

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-08-25)
- **blocked by:** —
- **map:** [[map]]

## Question

Surfaced by [[w19-pipeline-stage-contracts]] while authoring a plant that two models of the same
family both start from.

`wf:configuredParameterSet` is a **functional** property, so a run configuration reaches exactly
one `wf:RunParameterSet`. A value inside that set carries `wf:forSymbol`, which names a *symbol*
and nothing else. Two models conforming to the same family therefore cannot be given different
run-tier values: the set can say what `wf:ASM1_S_NH` starts at, but not what it starts at *in
reactor 1* as against *in reactor 3*.

This is fatal for tier 1, not cosmetic. BSM1's five reactors all conform to CSTR plus ASM1, and
`data/bsm1/steady_state.csv` gives each of them thirteen distinct state values that every dynamic
run starts from. There is no way to author that today.

The instance tier does not rescue it: `wf:InstanceParameterSet` is per model, but a state value
sitting there is not an initial condition — [[w3-numeric-grounding-domain]] entails
`wf:InitialCondition` from `wf:forSymbol` reaching a state symbol inside a **run**-tier set, and
`cq92` checks that a run-supplied *parameter* value does not classify as one.

To settle:

- **Where the model goes.** On the value (a value naming both its symbol and the model it is
  for), on the set (many run sets per configuration, each `wf:parameterSetFor` one model), or by
  relaxing `wf:configuredParameterSet`'s functionality. The second looks smallest and leaves
  `wf:forSymbol` alone, but it makes the set-to-run edge many-valued, which is what was made
  functional in the first place.
- **What a steady-state run produces.** `wf:producedParameterSet` has the same shape and the same
  problem from the other side: one run settles a whole plant and the thing it hands the next run
  is per-model.
- **Whether the cell case is the same question.** [[w3-numeric-grounding-domain]] ruled the graph
  never states per-cell values, so a ten-layer settler starts from one number per symbol
  regardless. Whether per-model and per-cell are one gap or two decides whether this reopens that
  ruling.
- **What `cq85`, `cq91` and `cq96` have to become**, since all three are written over the current
  single-set shape.

## What [[w21-build-the-pipeline]] hit

The handoff does not round-trip. `record` writes the minimal
plant's nine final states as nine value nodes in one run parameter set, which is the only shape
the graph allows. Reading that set back gives three values saying `wf:forSymbol wf:MB_X` for the
models the set is for, and resolution keys on (model, symbol): the aeration tank starts from the
tank-in-series' third volume, and the tank-in-series' three volumes start from one number
between them. Both halves of the gap fire at once, so the two are one question in practice —
per-model and per-cell fail on the same missing coordinate. `waterframe.check` reports it as a
warning; the fixture's dynamic configuration starts from its own declared initial state instead.

## Resolution

**A number now carries three coordinates beyond its symbol, and the run reaches a
set per model.** `wf:configuredParameterSet` lost `owl:FunctionalProperty` — a
one-word deletion, and the smallest of the four options the ticket listed, because
everything downstream already assumed it was gone: `extract.py` read the edge with
`r.many`, `cq85`'s union already keyed run-tier precedence on `wf:parameterSetFor`,
and `wf:producesParameterSet` was never functional, so the production side could
already emit several sets while the intake could only take one. Putting the model on
the value (`wf:forModel`) was rejected as a second place to look for a coordinate
`wf:parameterSetFor` already carries; a separate `wf:configuredInitialState` edge was
rejected because `wf:InitialCondition`'s definition already tells a starting point
from an override by symbol sort, and a second edge would encode that twice and let
the two disagree.

**Per-model and per-cell are two gaps, not one**, against what
[[w21-build-the-pipeline]] reported. The model coordinate existed and was merely
unreachable; no value could state a cell at all. `wf:forCellOrdinal` closes the
second — a positive integer on the value node, absent meaning every volume, which is
what `build.py` already did with its `for cell in range(...)` loop and what leaves a
lumped model paying nothing. It does not reopen
[[w3-numeric-grounding-domain]]'s ruling: the precedent is already in
`core/model.ttl`, where `wf:feedCellOrdinal` names a control volume by ordinal, so
the ban is on *expressions* naming a cell, not on the graph stating an ordinal. No
cell individual is minted and `cq93` still holds. The ordered-collection and
cell-individual alternatives were both rejected on w3's own grounds.

**JD overruled the third coordinate's deferral.** `wf:forComponent` widened from
stoichiometric coefficients to value nodes — a domain union rather than a second
property, since both name a component and neither is a number *of* one, which is
what the existing comment against subpropertying `wf:valueOf` already said. BSM1
never reaches it: every reactor has a biokinetic aspect whose component symbols
carry their own substance, and the settler's state symbol is TSS itself. It is
reached by a hydraulic model with a state and no biokinetic aspect beside it — a
holding tank, a pipe with delay — where `_alias_aspects` has nothing to canonicalise
the generic slot onto.

**A set may still serve several models, for settings only.** JD's call against one
set per model flat: a growth rate is the same number in every tank and writing it
five times is five copies that drift, while a state is never shared.
`wf:StateBundleLocalityShape` refuses a run-tier set that carries a state symbol's
value and serves more than one model. The rule that falls out of it is **narrower
beats broader**, inside the run tier, on two keys in order: a value naming this
component or this volume beats one leaving the coordinate open, then a set serving
this model alone beats one serving several. That is the tier rule applied one level
down, not a new one, and two offers equally narrow that disagree are a `check`
finding because nothing ranks them.

**No name for the plant's settled condition** — the fifth use of the argument that
an entity restating the closure of the edges can disagree with it (against a result
class in [[w7-simulation-as-activity-domain]], a control-loop class in
[[w8-control-and-actuation-domain]], a declared recycle in
[[w9-executable-binding-domain]], an interface per stream in w21). The run is the
handle; "the open-loop steady state" is everything that run produced.

**None of `cq85`, `cq91`, `cq92` or `cq96` had to change.** The ticket expected all
four to, and the reason they did not is that each was already written over the
coordinate rather than over the single-set shape — `cq85`'s union, and
`wf:InitialCondition` being defined over symbol sort and set tier with the
coordinates beside it rather than inside it (`cq181` pins that).

**The handoff round-trips**, which is what w21 could not do. `record` writes one set
per model with the component and ordinal each slot names; the replay configuration
picks them all up and `build` starts every state from the number that run left it,
to the last digit. Verified by mutation both ways: dropping the ordinal collapses the
three volumes and dropping the per-model split collapses the two models, each
reported as an equal-reach ambiguity.

**One real bug found on the way.** `build` read *every* run-tier set in the graph,
not only the ones the configuration names. Harmless while a graph held one run's
worth; the moment `record` writes a second, two runs' states mix. Now scoped to
`wf:configuredParameterSet`, and the round-trip test is what exposed it.

**One incidental find.** `wf:settler1_solubles` declared four control volumes and no
`wf:hasCellOrdering`, so an ordinal against it picked out nothing — caught by the new
shape, which now requires an ordering wherever a value names an ordinal. The same gap
in `ontology/examples/minimal-plant.ttl`: the tank in series carried its cell count on
the hydraulic aspect only, though `core/model.ttl` already says an aspect that
resolves the vessel carries the count too.

Eight CQs (`cq177`–`cq184`), five shape branches each verified by mutation, 182 CQs,
both gates green. Seventeen pipeline tests against the live ontology tree.

**Not landed, and JD's call:** the superproject's `ontology` submodule still points
at the commit before this one, so `uv run pytest` there fails four tests until the
pointer is bumped — [[w20-ci-and-submodule-staleness]]'s standing problem, not
worked around here.

[[w22-bsm1-plant-in-current-vocabulary]] now unblocked.
