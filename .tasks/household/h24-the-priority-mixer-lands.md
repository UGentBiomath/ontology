# The priority mixer lands

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Claude (session 2026-09-06)
- **blocked by:** [[h23-the-demand-the-floor-and-the-next-supply-down]]
- **map:** [[map]]

## Question

[[h23-the-demand-the-floor-and-the-next-supply-down]] settled the design down to the symbol
names and their definitions. Nothing is left to choose; this builds it.

- `wf:PriorityMixer` in `domain/flowsheet.ttl`, beside the other three joins: eight `PRI_`
  symbols — `Q_demand`, `Q_a`, `Q_b`, `C_a`, `C_b` as parameters, `Q_ask_b` = `max(Q_demand −
  Q_a, 0)`, `Q_out` = `Q_a + Q_b`, and `C_out` guarded exactly as `wf:mix_guardedMean` is.
  No `PRI_Q_ask_a`: the first supply is asked for the whole demand, so its control edge comes
  from `Q_demand` itself.
- `wf:SRC_Q_demand` in `domain/premise.ttl`, and `wf:SRC_Q_in` redefined as the flow a device
  is **given** rather than the flow it draws.
- `domain/control.ttl`: `wf:supplyRank` rescoped to the consumer; `wf:writesVariable`'s comment
  widened to a demand-driven join; the §6 comment at line 216 rewritten — it currently promises
  a selection compiled from the ranks, and that compiler is not being built.
- `shapes/`: the agreement shape, forbidding a junction chain whose order contradicts the ranks,
  walking the chain rather than matching on a shared target port. `cq157` and `cq158` walk it
  too, and a new CQ answers what an appliance draws on through a junction.
- Every shape ships its negative fixture, per [[h17-every-shape-proves-it-fires]]; every CQ is
  mutation-verified.

The design's own claims to prove while building, since each was read off the pipeline rather
than run: that a forced variable can be the source of a `wf:writesVariable` edge; that a chain
of control edges through a `wf:DrawoffSplitter` sums asks onto one tank without tripping
`wf:SingleWriterShape`; and that `PRI_C_out`'s guard holds when both supplies give nothing.

Both gates bind. Where a wall appears, it is a ticket rather than a patch.

## Answer

**`wf:PriorityMixer` is in `domain/flowsheet.ttl`, a fourth binary join beside the other
three.** Eight symbols: `Q_demand`, `Q_a`, `Q_b`, `C_a`, `C_b` supplied, `Q_ask,b` =
`max(Q_demand − Q_a, 0)`, `Q_out` = `Q_a + Q_b`, and `C_out` the flow-weighted mean guarded on
`Q_out > 0` exactly as `wf:mix_guardedMean` is. No `Q_ask,a`: the first supply is asked for the
whole demand, so what reaches it is `Q_demand` itself. `wf:MixerModelArityShape` now targets
the priority mixer alongside the flow mixer — both are binary, and a preference among three
supplies is two of them in series.

**`wf:SRC_Q_demand` is in `domain/premise.ttl` and `wf:SRC_Q_in` now means what a device is
given.** `wf:writesVariable`'s definition dropped the word "controller" — a junction asking a
vessel for water supplies that vessel's outlet flow the same way a controller supplies a
blower's transfer coefficient, and a definition naming only the controller excluded a use the
ontology now makes. `domain/control.ttl` §6 no longer promises a selection compiled from the
ranks; it says what acts on the preference is a priority mixer per choice.

**The demonstration runs.** `ontology/examples/priority.ttl` and `priority-demand.csv` are one
appliance on a tank of reclaimed water with the mains behind it, and
`tests/test_priority.py` in `WaterFRAME/` drives it through the pipeline. The tank is filled
before the run and not refilled, so it reaches its floor inside the first two hours; from there
it yields nothing however much is asked, `Q_ask,b` carries the whole demand to the mains, and
the delivered composition steps from the tank's 50 g/m3 to the mains' 5. Two of the three
claims the design owed are demonstrated on that trajectory: **a forced variable is the source
of a `wf:writesVariable` edge** — the demand travels forcing → appliance → junction → tank's
`Q_out`, checked value by value — and **`PRI_C_out`'s guard holds when both supplies give
nothing**, over the quarter-day the demand is zero, returning the first inlet's own composition
rather than a division by zero. `validate.sh` and `test-cqs.sh` both green at 302 CQs; the
six new ones (`cq297`-`cq302`) are mutation-verified — one batched run breaking each of
them in turn failed exactly those six and nothing else — and `wf:MixerModelArityShape`
gains the negative fixture it had never had, a priority mixer wired to three supplies.

**The third claim is false, and that is the finding.** A `wf:DrawoffSplitter` between a
multiply-drawn tank and the junctions below it does sum the asks upward and does trip no shape.
It carries nothing back down: `wf:DRW_Q_a` and `wf:DRW_Q_b` are *parameter* symbols, so the
branch a junction reads is the ask that junction wrote, and `wf:TANK_Q_draw` — what the vessel
actually yielded — is consumed nowhere. A tank at its floor would keep handing five fixtures
their full asks, and the flowsheet would run and return a plausible wrong answer. With one
fixture on a vessel the shortfall propagates correctly, because `PRI_Q_a` is fed straight from
the draw port; the house has five on one tank. That is
[[h25-one-vessel-serves-several-fixtures]], and [[h7-run-the-household]] waits on it.

**The rank half is not built, because the walk it rests on is not expressible.**
[[h23-the-demand-the-floor-and-the-next-supply-down]] rescoped `wf:supplyRank` to the streams
supplying one usage point "reached back through however many junctions intervene". SPARQL 1.1
property paths cannot constrain the units a path passes through, so the hop cannot be held to
junctions, and an unrestricted walk follows the reuse loop round to other fixtures and gathers
their ranks as this one's — on the household topology, not a corner case but the topology. A
fixed depth trades one wrong answer for another, and the cycle defeats excluding a route with
`FILTER NOT EXISTS`, since a leaked node is reachable both ways round. So the agreement shape,
the rewritten `cq157`/`cq158` and the through-a-junction CQ are all
[[h26-where-a-rank-sits-when-junctions-intervene]]. The *definition* of `wf:supplyRank` is
rescoped as h23 settled — that decision stands whether or not a shape can check it — and
`wf:DistinctSupplyRankShape` is untouched.

**A stream leaving a priority mixer carries no medium.** Which grade a blend of two grades
counts as is a question `domain/compliance.ttl` will answer, and it is recorded on
[[h13-grades-jurisdictions-and-floors]] rather than guessed at here. The example states media
on the two supplies, where each has one, and none on what leaves the junction.
