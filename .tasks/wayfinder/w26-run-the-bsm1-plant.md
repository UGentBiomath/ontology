# Run the BSM1 plant through the pipeline

- **type:** `wayfinder:task`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

[[w21-build-the-pipeline]] built `extract` → `check` → `build` → `run` → `record` in the
superproject and ran the minimal plant end to end on it. [[w22-bsm1-plant-in-current-vocabulary]]
authored the real plant. Nothing has tried to put the second through the first.

BSM1 is the first plant that has any of these, and the minimal fixture exercises none of them:

- two mixers in series, so a three-way merge has to resolve as two binary joins;
- a **demand-driven** splitter, whose inlet flow is the sum of its branches rather than a
  remainder — the minimal plant only has the supply-driven kind;
- a unit resolved into ten layers with a **feed partition**, whose regional balances reach both
  neighbours and whose two outlets draw from opposite ends of the axis;
- a second recycle, so the flowsheet has two cycles over units rather than one and `build`'s
  ordering step has more than one edge to break;
- two controllers writing into models that are not their own — one three units away — and neither
  target exposed at a port;
- thirteen components rather than two, so component expansion runs over a real state vector, and
  a settleability or transferability coefficient decides per component what a generic row does;
- four forcings and eight configurations off one plant graph.

What has to end up true is the tier-1 bar: the steady-state run reproduces the published steady
state to within 1%, on both loops. What is in the way is unknown until something tries — the first
work of this ticket is to run `check` over `ontology/examples/bsm1-plant.ttl` and read what it
says, then `build`, and enumerate what each stage cannot yet do rather than guessing now.

Two things are known to be missing from the graph rather than the code, and may or may not belong
here: the plant declares no simulated horizon or evaluation window (`wf:DynamicRun` wants both, and
no run individual exists yet), and the sensor and actuator dynamics of the benchmark's Section 7 —
response times, noise, the non-ideal aeration actuator — are not authored at all. The steady-state
protocol uses ideal actuators and no noise, so tier 1 does not need them; tiers 2 and above do.
