# Design the executable-binding domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude
- **blocked by:** [[w5-reaction-network-domain]], [[w6-model-family-canon]], [[w7-simulation-as-activity-domain]]
- **map:** [[map]]

## Question

The locked decision is that the graph declares and code resolves. Nothing in `ontology/`
declares anything resolvable: there is no relation from `wf:MonodGrowthLaw` or `wf:ASM1Model`
to an implementation, and no statement of what an implementation must satisfy.

This is the seam the whole hybrid architecture rests on, and it is the one most likely to
rot — a binding that drifts from its implementation is worse than no binding.

The domain to design, whole:

- **What is bound.** A law, a model family, a whole block, or a solver step? The reaction-
  network and model-family domains will have decided what entities exist; this decides which
  of them designate a computation.
- **How a designation is expressed.** An opaque string a registry looks up, a URI in a
  scheme the code owns, or something the graph can reason about. An opaque string is the lazy
  option and probably correct — establish what is lost by taking it.
- **The contract.** What an implementation promises: signature, argument order, units of its
  inputs and outputs, whether it may allocate, whether it is pure. A binding that does not
  state its contract is a name, not an interface.
- **Verification.** How a mismatch is caught. The graph says a model has thirteen state
  variables in a stated order; the Python function expects a vector. Something must check
  those agree, and a competency question is a better place for it than a runtime crash.
- **Versioning and drift.** The implementation changes; the graph does not. What records
  which code version a binding was valid against, and how a stale binding is detected.
- **What is *not* bound.** Topology, wiring, stoichiometry and configuration all come from the
  graph. Naming the boundary explicitly is what stops the binding growing into a back door
  through which the model quietly returns to being hardcoded.

Landing this domain means a module, competency questions that catch a mismatch rather than
merely record a name, negative controls, both gates green.

## What [[w1-bsm1-in-todays-vocabulary]] hit

**Two unstated contracts, both between graph and pipeline.**

The settler's `wf:cellCount 10` and its per-component state variables are related only by a
convention nobody has written down — the pipeline must know to expand one variable into ten.
That is exactly the mismatch this ticket's verification section exists to catch.

Separately: the transitive closure over `wf:conveysTo` is consistent under a recycle but
useless for ordering. All 26 nodes inside BSM1's loop convey to themselves. The graph will
never say what to compute first, so the tear (or the simultaneous solve) is the pipeline's,
and the binding has to be honest about that being outside what the graph declares.

## Seam handed over by [[w7-simulation-as-activity-domain]]

Solver **selection** is declared: `wf:RunConfiguration` carries `wf:solver` pointing at an
individual of `wf:Solver`, plus `wf:relativeTolerance`/`wf:absoluteTolerance` and
`wf:hasOutputStep`. Solver **characterization** — differential index, stiffness, linearity,
the DAE/ODE/PDE taxonomy still noted unmapped at the foot of `core/model.ttl` — was
deliberately not built, on the grounds that a graph naming its solver never needs one
inferred from stiffness.

The one thing that could reopen it is tearing. If deciding whether an algebraic loop must be
torn turns out to need a declared DAE flag, it attaches to `wf:Solver`'s neighbourhood in
`core/simulation.ttl` — as a property of the *model* rather than of the run — and nothing
w7 decided has to move.


## Resolution (2026-08-25)

**The ticket's premise had moved under it.** It was written when a law needed an
implementation. [[w15-model-expression-domain]] put algebra in the graph and
[[w5-reaction-network-domain]] put stoichiometry there, so the audit that opened this session
was of the eighteen-operator roster against everything BSM1 needs — ASM1's rate laws, the CSTR
balance, two-film transfer, flow mixing and splitting, both PI laws with anti-windup. Every one
is expressible. There is no `wf:MonodGrowthLaw → implementation` left to design, and the
roster of what a name resolves to in code is **the solver, and nothing else**.

**A solver and a provider of one are separate entities.** `wf:Solver` stays the method — CVODE
is the same method next year, and naming it is what makes two runs a decade apart comparable.
`wf:SolverProvider` is a deployment of a method at a `wf:locator`, with a
`wf:implementationVersion` and one capability claim. The split is what makes the eventual HTTP
surface a substitution rather than a reshape: today the locator is `python:waterframe.solvers.cvode`,
tomorrow it is a URL, and no plant graph and no run configuration changes. It is also where the
versioning-and-drift bullet finally landed — the version belongs on the provider because that is
the thing that has one, and a **run** records the provider it resolved to on `prov:used` while
its configuration names only the method. A configuration exists before any run of it, so it
cannot hold what a particular execution reached.

**The one capability declared is event detection**, because it is the only mismatch that is
silent. A model whose expressions contain a conditional follows one branch until the condition
flips; an integrator that steps across the flip without halting returns a plausible wrong answer
and no error. Both halves are already in the graph, so the pairing is checkable before the run.
Order, step control and stiffness range narrow nothing a graph can check and none is declared —
the same argument [[w7-simulation-as-activity-domain]] used against solver characterization.

**Models served over the network are out of scope**, recorded on the map. A provider provides a
solver; the equations stay in the graph. The provider split is the hook a served model would
hang off later, which is why admitting one now would be the back door this ticket exists to close.

### What the audit actually found

**Takács' layer balance reads its neighbours, and the expression language could not say so.**
The settling flux below the feed is `min(J_s(j), J_s(j+1))` and every layer's balance takes flux
from *j+1* and gives to *j−1*, with the top, the feed layer and the bottom all different.
[[w12-flowsheet-joins-domain]] had decided no indexed binder was needed, correctly, because a
three-way merge is two mixers in series — but cell-to-cell coupling *inside* one unit is a
different demand, and w1's unstated `wf:cellCount 10` contract was hiding it.

Four ways out were on the table. **Binding the settler to Python** — rejected: it puts the escape
hatch at exactly the place BSM1's numbers are most sensitive, since the settler drives effluent
TSS and that is gated at tier 1 *and* tier 2. **Ten real units wired by ports** — genuinely
cheap, no new machinery, but it makes the plant author discretize and reverses w3's line that a
discretization is a shape. **Ten authored trees** — out. What landed is **two unary operators
plus a partition of the control volumes**: `wf:PreviousCell` and `wf:NextCell` take the value a
symbol has in the adjacent volume, read under the cell ordering the graph already declares, and
`wf:appliesToCellRegion` says which part of the partition a balance holds in.

**The regions are physics, not an encoding trick**, which is what decided them over index
arithmetic. The alternative was making the ordinal readable as a value and writing boundaries as
`if j == 1`, `if j == feedLayer` — a for-loop's guts in RDF, and a language made integer-sorted
one ticket after w15 made it boolean-sorted. Instead: `wf:FirstCell`/`wf:InteriorCell`/`wf:LastCell`
where no feed is declared, and `wf:BeforeFeedCell`/`wf:FeedCell`/`wf:AfterFeedCell` refining the
interior where one is — a genuine partition, because bulk flow runs toward the effluent above the
feed and toward the underflow below it. Disjoint and exhaustive, so **no precedence rule exists to
get wrong**, and a rule nobody can see in the graph is the back door again. Absent means every
control volume, so the CSTR and every family resolving no cells pay nothing.

The only position the graph states is `wf:feedCellOrdinal`, one number on the model, meaningless
without the ordering it is counted under — which is why `cq167` reads the two together. Everything
else is reached as a region or as a neighbour. A volume at either end has no neighbour on that
side and **no value is defined for one**: that is a shape violation rather than a defined value,
which is what the regions exist to make unnecessary.

**A recycle is derived, never declared.** WEST inserts loop breakers automatically and something
must find the sites, but a recycle is the closure of `wf:conveysTo` and cycle detection is
trivial and unambiguous. A `wf:RecycleStream` someone forgets to mark is a silently wrong
flowsheet — the argument w7 used against a result class and
[[w8-control-and-actuation-domain]] used against a control-loop class, now used a third time.
Which edge to tear has no plant-side truth to record, so it is code's, and w7's reopenable DAE
flag stays unbuilt.

**Interpolation is a property of the time series**, not of the run and not of the binding. It
states what the data means between samples, and tier 0 is an integral over exactly that signal
gated to eight printed digits, so zero-order hold versus linear is not a coin flip to leave to
the stepper.

### What landed, and where

**No new module.** Five provider terms sit beside `wf:Solver` in `core/simulation.ttl`, the two
operators and the region slot in `core/expression.ttl`, the region roster and the feed ordinal
beside `wf:cellCount` in `core/model.ttl`, the interpolation rule in `core/time.ttl`. Splitting a
solver from the thing that provides it across two files is strictly worse for whoever opens
either. The domain this ticket lands is a boundary, and the boundary is `core/simulation.ttl` §7:
computation order, tear placement and recycle detection; the expansion of a cell count into a
state vector; the latch a switching controller carries between steps; solver internals; the
steady-state strategy; models served over the network. Anything on that list that later wants a
term reopens the boundary rather than extending a property.

The manifest is a **hand-authored fixture** at `ontology/tests/instances_binding.ttl`, so the
queries checking demand against supply are written and proved before there is a registry to
generate from — and the registry is then built against a check rather than the reverse. An
unbound solver is a **finding, not a shape violation**: a plant graph is legitimately authored
before any implementation is in hand, and only a query over both sides tells the two apart.

Ten CQs, `cq161`–`cq170` (w8 had taken 146–160). Six shapes, each verified by mutation, and both
detection CQs verified by mutating the fixture the other way — giving the unprovided solver a
provider, and letting the fixed-step provider claim event detection. `support/dimcheck.py` gained
the neighbour rule; removing it fails the gate on all five balances, so the rule is load-bearing.
Both gates green, 168 CQs.

**One correction to my own work, caught by mutation.** `wf:FirstRegionHasNoPreviousShape` walked
`wf:operand` and `wf:condition` but not `wf:definedBy`, so it never descended from a derivative
into its right-hand side and the violation was being caught by `cq165` alone. Fixed; both
neighbour shapes now report their own message.

Incidentally: `wf:cellCount`'s comment claimed nothing in the graph refers to a control volume.
Relative reference makes that false, and it was rewritten to what is now true — no expression
names a volume by index, and the one position stated is where the inflow enters.
