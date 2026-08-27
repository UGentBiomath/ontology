# Run the BSM1 plant through the pipeline

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-08-26)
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

## Resolution (2026-08-26)

**Tier 1 is not met, and what stands in the way is speed.** The bar is the steady-state *run*
reproducing the published values, and the run does not finish: a 195-state stiff system costs about
0.1 s per integrator step, so the protocol's 100 days take hours. Tier 1 stays open, and
[[w27-reach-tier-1-by-the-protocols-own-run]] carries it.

**What is established instead is that the plant's fixed point matches.** The benchmark's steady
state is the end of a 100-day constant-input simulation, which is the same point as the root of the
right-hand side; root-finding reaches it in four seconds. On that comparison the graph matches the
published values to within **0.004%** — the thirteen ASM1 states in each of the five reactors, the
solids in all ten settler layers, the thirteen states plus solids at the overflow and the
underflow, and the flows through the recycle, the return, the wastage and the settler feed; 145
values per loop, none over 0.01%. That is strong evidence the model is right and it is not the
benchmark's own test, because the protocol names a run and this is not one.
The variables and the residuals are scaled by their starting magnitudes so one tolerance means the
same thing to a state near 1e-4 and one near 1e4.

**Nine things the pipeline could not yet do.** Each was found by running, not by reading:

1. **A feed partition refines the interior.** `build` knew only first, interior and last. A unit
   declaring `wf:feedCellOrdinal` cuts its interior in three — bulk flow runs one way above the
   feed volume and the other way below it — and the settler has a balance for each.
2. **The substance axis names the components.** The component roster was every state of every
   family with a process, which made the transfer model's generic concentration a fourteenth
   component. A component's quantity kind is qualified by a substance; a family generic in the
   transported component states its unit on the neutral scale. That distinction is what the axis
   was minted for and now it does the work.
3. **A unit binds every aspect, not two.** Only the first non-biokinetic aspect had its generic
   state aliased onto the components, so reactors carrying hydraulics, biokinetics *and* aeration
   left thirteen states each with no balance.
4. **`wf:filledByCoefficient` was declared and never read.** A settleability or transferability
   coefficient fills a generic row per component — that is what makes one settling law serve
   thirteen components and one transfer law reach only oxygen.
5. **A family declares more than a plant reads.** The two-film family carries an on/off switching
   law for tanks that have one; reactors 3 to 5 do not. A symbol with no value that nothing reaches
   is a warning and is dropped; one that a balance does reach is a build error naming it.
6. **A demand-driven join computes its own inlet.** The settler passes down whatever the return and
   wastage pumps draw, so the value travels against the stream. Wiring only ever pushed downstream,
   which left the underflow flow with nothing feeding it.
7. **`wf:drawsFromCellRegion` was ignored.** By convention an outlet exposes the last volume. The
   settler has an outlet at each end, so the effluent would have been drawn from the floor — a
   wrong answer with nothing to signal it.
8. **A conservative aggregate had no arithmetic.** `wf:aggregatesConservative` totals the
   composition matrix into solids. Genericity travels with the algebra to get there — a settling
   flux is a flux of something because the concentration under it is — and stops at the aggregate,
   which sums the component axis away.
9. **A balance sums every reacting aspect.** Only the first contributed, so the oxygen transfer
   never entered the oxygen balance and the aerated tanks ran anoxic. This is the one that made the
   first complete run numerically wrong rather than refuse to build.

**One gap was in the plant, not the code.** The oxygen controller sensed `wf:TFT_C`, the transfer
model's generic concentration, which names no component and so names no signal. It now reads
reactor 5's `wf:ASM1_S_O`, the way the nitrate loop reads reactor 2's `wf:ASM1_S_NO`.

**What the plant leaves warned rather than blocked.** Forty-five symbols have no value and nothing
reads them: the on/off aeration law the transfer family carries for other tanks, and
`wf:TFT_aerationEnergy`, which the steady-state protocol does not need and the operational cost
index does.

`tests/test_bsm1.py` in the superproject checks the fixed point of both loops against
`ontology/data/bsm1/steady_state.csv` on every published value, and `waterframe/pipeline.py` names
the plant's files as `BSM1_PLANT` beside the minimal one. It is a regression test on the algebra,
not the protocol's run; when w27 lands, the run is what the comparison should be made against.

**What is left.** Speed, and it blocks the bar this ticket was written for:
[[w27-reach-tier-1-by-the-protocols-own-run]]. The plant also declares no run individual, no
simulated horizon and no evaluation window, which every dynamic tier needs:
[[w28-author-bsm1-dynamic-runs]].
