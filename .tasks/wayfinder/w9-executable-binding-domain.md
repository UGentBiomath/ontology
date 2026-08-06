# Design the executable-binding domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
