# 2. Served models are admitted; the graph guarantees their interface, not their insides

Date: 2026-10-27

## Status

Accepted. Reopens the "Models served over the network" entry of the closed list in
`core/simulation.ttl` §7, and the matching out-of-scope entry of `.tasks/wayfinder/map.md`.

## Context

The executable-binding work (w9, `.tasks/wayfinder/w9-executable-binding-domain.md`) split
a solver from the code that provides it, and ruled models served over the network out:
*"a model whose equations live behind [a URI] is not — the graph would name a black box
and stop building the simulation it claims to."* It placed the ruling on §7's closed list,
whose rule is that anything on it that later wants a term reopens the boundary rather than
extending a property.

The urban network demo (main repo, `working-docs/wayfinder/urban-network-demo/`) needs
exactly that: a subsystem represented by an outside service — BSM1 behind a service, a
rainwater-tank stub inside a sharing loop. The decision is recorded in the main repo's
ticket "Declaring an agent-backed subsystem and its callback contract"
(`tickets/06-agent-backed-subsystem.md`, point 10). Ticket "Choosing a model per
subsystem" (`tickets/05-model-selection.md`) had already admitted models without equations
in the graph — replayed precomputed series — and required every model to state the same
description, whatever computes it.

The w9 argument has two halves. "The graph would stop building the simulation it claims
to" holds: for a served model nothing is compiled. "The graph would name a black box" holds
only if the graph claims to know what the box computes. It need not.

## Decision

A served model (`wf:ServedModel ⊑ wf:MathematicalModel`) is admitted as a library model
like any other. The graph guarantees its **interface**, not its insides:

- **Plugs**: `wf:hasModelPort` / `wf:portVariable`, reused as they are. Each port variable
  carries the representation it is in, so load conversions are placed on its edges as on
  any other model's.
- **Parameters** it reads, valued from the graph and sent on every call.
- **Exchange interval** (`wf:hasExchangeInterval`): how often the run and the service trade
  values; outputs are held between exchanges.
- **Reported outputs** (`wf:reportsVariable`): values recorded beyond the outlet ports.
- **How it computes**: being served is that facet's value, recorded by the class itself.

`wf:ServedModelDescriptionShape` makes the interval and at least one port with at least one
variable mandatory. A service states all of this about itself, in this vocabulary; a
description failing the shape keeps the service out of the library.

What the graph cannot see — whether the box computes the right thing — is covered by
**recorded comparisons**: an error measured against a native model on a run, kept beside
the model and never part of its description.

The deployment is a **provider**. `wf:Provider` becomes the superclass of
`wf:SolverProvider` and the new `wf:ModelProvider` (`wf:providesModel`), and
`wf:locator` / `wf:implementationVersion` move their domain to it, so stating where a
model is served no longer infers a solver provider. A run records the model providers it
reached on `prov:used`, as it does solver providers.

**Describing agents and what they can do is in scope**, and this vocabulary is expected to
grow: the terms above are the first ones, sized to the demo. When a service cannot say
something true about itself in these terms, the gap is closed by extending the vocabulary,
never by the service working around it.

Two things stay out, and they are narrow:

- **The call mechanics.** HTTP method, path, content type and authentication are the
  pipeline's contract with the service, as a solver's internals are the pipeline's. They
  say how to reach a capability, not what it is.
- **The old module's design.** The deleted `wf:ComputationalAgent` module is not brought
  back as it was: its operations with free-text pre/postconditions, its HTTP groundings,
  and its agent class that merged the model with its deployment. What it was for —
  finding agents by what they can do — is what the terms above now carry, with the model
  and its provider kept apart.

## Consequences

- The closed list in §7 loses one entry and the rule stands: this reopening is the
  precedent for the next. Served models, and describing what agents can do, are now
  inside the graph's boundary.
- A plant whose subsystem is served is no longer fully derivable from the graph. The
  build says so: the served subsystem's ports are boundaries of the compiled system, and
  continuity is checked on its edges, not inside it.
- A service's description is only as honest as the service. The comparisons are what make
  a served model trustworthy, so a selection rule that names an error excludes a served
  model with no recorded comparison.
- Wrong inference fixed: under the old domains a model provider stating a locator would
  have been a solver provider. `cq350` holds that it is not.
