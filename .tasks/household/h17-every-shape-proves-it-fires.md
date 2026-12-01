# Every shape proves it fires

- **type:** `wayfinder:task`
- **status:** closed (out of scope)
- **assignee:** JD (scoped out 2026-09-08)
- **blocked by:** —
- **map:** [[map]]

## Question

`support/negatives.py` exists so a shape cannot pass by never matching: one fixture per
shape under `ontology/tests/violations/`, each a graph built to violate exactly that
shape, checked to see the shape fire. It carries an `--enforce-pairing` flag that fails
the run when a constraint-bearing shape has no fixture.

`test-cqs.sh` does not pass that flag, and **59 of the 65 constraint-bearing shapes have
no fixture**. Those 59 are checked only against graphs that conform, so a shape whose
SPARQL silently stops matching — a renamed term, a `$this` that binds nothing inside a
`UNION`, an operator that no longer exists — passes every gate forever. Two such bugs have
already been found by hand rather than by the gate ([[h12-what-a-parameter-value-is-worth]]
and [[h5-treatment-as-recovery-and-removal]]).

The work is a fixture per shape, then `--enforce-pairing` added to `test-cqs.sh` so the
backlog cannot grow again. Shapes whose only content is `sh:rule` are exempt and the
harness already knows it.

Not a decision — nothing here is chosen, only written — but it is not one session's
work either, and it touches every module rather than the household. Sizing it into
batches by shapes file is the first act.

## Unpaired shapes

`model-shapes`, `expression-shapes`, `reaction-shapes`, `observation-shapes`,
`treatment-shapes`, `units-shapes`, `compliance-shapes`, `time-shapes`,
`simulation-shapes`, `flowsheet-shapes`, `control-shapes`, `process-shapes`,
`study-shapes` — the roster is whatever this prints:

```sh
uv run --with "rdflib>=7" python -c "
import sys, pathlib; sys.path.insert(0,'support')
from negatives import constraint_bearing, load
g = load(sorted(pathlib.Path('ontology/shapes').glob('*.ttl')))
cb = {str(s).split('#')[-1] for s in constraint_bearing(g)}
fx = {p.stem for p in pathlib.Path('ontology/tests/violations').glob('*.ttl')}
print(len(cb - fx), 'unpaired:', *sorted(cb - fx), sep='\n')"
```

## Out of scope

Scoped out 2026-09-08, against the handoff bar: a ticket earns a place on the route only if
its absence stops someone else from taking `household.ttl` and running it. This is gate
hardening across every shapes module, not the household — the 59 unpaired shapes still fire
correctly against today's graph, they are just unproven against a graph built to violate
them. Its absence risks a future silent regression, not today's run. Returns as a fresh
effort if wanted; the unpaired-shapes roster and the counting script above still work
unchanged whenever it does.
