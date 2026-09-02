# [MAP] Design studies over a knowledge graph

`wayfinder:map` · tracker: local markdown · tickets are the sibling `d*.md` files.

Frontier — open, unblocked, unclaimed:

```sh
for f in .tasks/design-studies/d*.md; do
  grep -q 'status:\*\* open' "$f" || continue
  grep -q 'assignee:\*\* _unclaimed_' "$f" || continue
  unblocked=1
  for b in $(grep 'blocked by:' "$f" | grep -o '\[\[[^]]*\]\]' | tr -d '[]'); do
    grep -q 'status:\*\* closed' ".tasks/design-studies/$b.md" || unblocked=0
  done
  [ "$unblocked" = 1 ] && echo "$f"
done
```

## Destination

A knowledge graph that records design studies: a set of simulation runs varying either
numbers over one plant or whole candidate flowsheets, each candidate authored by an agent as
its own world, each traceable to what it came from, each scored against declared criteria.
`./validate.sh` and `./test-cqs.sh` stay green, per world.

## Notes

**Successor to `.tasks/wayfinder/`, not a replacement.** That map's destination is reproducing
the BSM1 protocol and is nearly met. This one inherits a working simulator; it does not compete
with one for attention. Two of that map's *Out of scope* rulings — scenario/hypothetical systems
and optimization — are superseded here, and its `map.md` says so with a pointer.

**The boundary this map is built on.** The ontology holds what was decided and what happened.
Agents decide. A design study in the graph is a record, not a program. A numeric space is a
datum and gets declared; a structural space is a program and does not — only the candidates an
agent actually produced are recorded.

**Prior art read, not ported.** Claeys (2008) for the experiment superstructure above the run;
Eibeck et al. (2020) for parallel worlds. Both informed [[d1-the-layer-above-the-run]]; neither
is a design to copy. The lineage gap Eibeck et al. name as future work is the one place this map
sets out to be strictly better.

**Both gates bind, per world.** Two candidate worlds are never loaded together.

## Decisions so far

<!-- one line per closed ticket -->

## Not yet specified

- **Sensitivity coefficients** have no term. A number per (study, variable) pair is not a value
  of a symbol, so `wf:valueOf` does not reach it. Deferred until a competency question needs one.
- **Sampling distributions** have no terms. A sampled variable names bounds and a sampling
  solver; the seven distributions Claeys enumerates wait for a study that needs one.
- **Copy-on-write candidates.** Candidates are whole self-contained documents. Reading through
  to a base plant for anything unchanged needs a resolver outside OWL — OWL is monotonic and
  cannot subtract — and is not built.
- **A structured diff between candidates.** `wf:changeSummary` is prose.

## Out of scope

- **Co-simulation.** Two coupled simulations exchanging boundary values at synchronization
  points, one halting and resuming the other. Real, prior art exists (FMI, HLA, OpenMI), needs
  `w17-buffered-storage-domain` landed first.
- **An agent ontology.** Candidates carry `prov:wasAttributedTo` and nothing more. Describing
  what an agent *is* — capabilities, interfaces, services, as JPS does with OntoAgent — is a
  domain of its own with its own competency questions.
- **Graph partitioning.** Per-agent views, quads, named-graph contexts. Infrastructure.
