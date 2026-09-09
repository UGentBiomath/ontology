# Where a rank sits when junctions intervene

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (h26 session, 2026-09-09)
- **blocked by:** [[h24-the-priority-mixer-lands]]
- **map:** [[map]]

## Question

[[h23-the-demand-the-floor-and-the-next-supply-down]] rescoped `wf:supplyRank` to order the
streams supplying one water usage point, "reached back through however many junctions
intervene", and gave three consumers of that walk: a shape forbidding a junction chain whose
order contradicts the ranks, `cq157` and `cq158` rewritten to walk it, and a new CQ answering
what an appliance draws on through a junction. [[h24-the-priority-mixer-lands]] left all four
unbuilt, because the walk is not expressible.

The walk hops from a port to the inlet ports of the unit feeding it. SPARQL 1.1 property paths
cannot constrain the units a path passes through, so the hop cannot be held to junctions, and
an unrestricted walk follows the reuse loop — a fixture's drain, the collection tank, the
treatment train, the storage tank — round to *other* fixtures and gathers their ranks as this
one's. On the household topology that is not a corner case; it is the topology. Bounding the
walk to a fixed depth trades one wrong answer for another, and cycles rule out excluding a
route with `FILTER NOT EXISTS`, since a leaked node is reachable both ways round the loop.

What has to be decided:

- **Which chain a rank is read along.** The world-side stream graph is cyclic. The control
  edges are not: `wf:writesVariable` runs from an appliance's demand down through its junctions
  to its supplies and nowhere else, so `wf:writesVariable+` names exactly the supplies of one
  fixture, acyclically. Reading a world-side statement along a model-side chain is a real
  change to what the rescoping meant, and either it is the answer or the rank moves.
- **Or where the rank sits instead.** On the stream entering the junction rather than on the
  ultimate supply, the agreement check is local to one junction and needs no walk at all — but
  the stream out of an inner junction then carries no rank, and a three-supply chain goes
  unchecked above its first level unless intermediate streams are ranked too, which needs a
  meaning.
- **What `cq157` and `cq158` ask once that is settled.** Both are written against three streams
  wired straight into one appliance, which is the case with no junction in it. `cq158`'s shape,
  `wf:DistinctSupplyRankShape`, still matches on a shared target port and goes vacuous under a
  chain; it is untouched and unpaired with a negative fixture.

## Answer

**The walk is expressible, and the premise it was blocked on was wrong twice over.** SPARQL
1.1 property paths genuinely cannot type the units a path crosses, but that only rules out
`+` over the hop; one hop is plain SPARQL, because `wf:Mixer` is a real class and
`wf:isInletPortOf`/`wf:isOutletPortOf` are real inverses. And the model-side alternative was
never available in the form the ticket described: `wf:writesVariable` is functional, so
`wf:writesVariable+` from a fixture's demand is a single spine reaching only the
first-preferred supply — in `examples/priority.ttl` it stops at `fb_tank_Q_out` and never
reaches `fb_mains_Q_in`, which hangs off the junction's sibling variable `Q_ask_b`.

**The rank stays world-side, and is read along a world-side walk.** The control chain is how a
preference is enacted; it is not what the preference is. A flowsheet with no model still states
what it draws on first, and `cq157` still answers from topology alone.

**`wf:ultimatelySupplies`, derived by an iterated SHACL rule.** Stream to the system it
reaches, directly or through however many junctions, declared in `domain/flowsheet.ttl` with
range `wf:System` and minted by a `sh:SPARQLRule` in `shapes/flowsheet-shapes.ttl`:

```sparql
CONSTRUCT { $this wf:ultimatelySupplies ?point } WHERE {
  { $this wf:hasTargetPort/wf:isInletPortOf ?point .
    FILTER NOT EXISTS { ?point a wf:Mixer } }
  UNION
  { $this wf:hasTargetPort/wf:isInletPortOf ?jn . ?jn a wf:Mixer ; wf:hasOutletPort ?op .
    ?next wf:hasSourcePort ?op ; wf:ultimatelySupplies ?point . }
}
```

The recursion runs *forward* through mixers only, so the reuse loop leaves at the first
non-mixer and the closure never gathers another fixture's ranks. Demonstrated before the
decision was taken: a three-supply, two-junction chain with the loop wired in
(`washer → treat → tank → washer`) resolves all five supply-side streams to the washer, the
drain to the treatment unit, and leaks nothing. No depth bound — the alternative on the table
was a fixed unrolling, refused because the number would have been the household's and not the
domain's.

**One keyword in the harness.** `support/audit.py` already runs
`pyshacl.RuleExpandRunner(advanced=True, inplace=True)` before the competency questions, and
three shapes files already carry `sh:rule`; it does not pass `iterate_rules`, which pyshacl
supports and a recursive rule needs. Two mechanisms were weighed and dropped: an authored
transitive `wf:continuesInto` closes under OWL-RL and so is visible to HermiT, but costs two
redundant triples per junction that a shape must then police; and `owl:hasSelf` in a property
chain, the textbook way to type an intermediate node, is implemented by `owlrl` only in
`OWLRLExtras`, and `support/reason.py` runs base `OWLRL_Semantics`. `wf:ultimatelySupplies` is
therefore derived inside the CQ and SHACL harness and invisible to `validate.sh`, which runs no
SHACL. Nothing asserts an axiom over it, so nothing is lost.

**A rank orders the supplies of a system, not of a water usage point.** h23 scoped it to a
usage point, which was the household's case and not the term's: `wf:hasInletPort` has domain
`wf:System`, a usage point is a `wf:System` and not a `wf:ProcessUnit`, and
[[h33-a-vessel-that-asks-for-water]] already has a tank fed by a greywater train and a rainwater
top-up. Widening now costs a definition edit; narrow, it would have cost a second preference
relation under another name.

**`cq158` and `wf:DistinctSupplyRankShape` retarget from a shared target port to a shared
`wf:ultimatelySupplies`.** That is the rescoping h23 asked for and h24 could not build. The
shape gains the negative fixture it has never had.

**The agreement shape is a bridge check.** Which inlet of a junction is asked first is nowhere
on the world side — an inlet port is first-preferred only because its model port's variable is
`wf:PRI_Q_a`, reached by `wf:portModeledBy` / `wf:portVariable` / `wf:declaredAs`. So the shape
compares a world-side rank against a model-side wiring: for each mixer, every rank reaching it
through the `PRI_Q_a` inlet is below every rank reaching it through the `PRI_Q_b` inlet. An
unmodelled flowsheet has no wiring to contradict and is not its business. The world side does
not gain a way to name a preferred inlet: that is `wf:supplyRank` a second time.

**`instances_control.ttl` gains the junctions.** The washing machine's three ranked supplies
are wired straight into its inlet there, which is the case the walk does not exercise — under
the retargeted shape and `cq157` it would pass without the recursion ever firing. The three
supplies gain the two mixers a real house puts between them, so `cq157` walks a depth-2 chain
and returns the same three rows; a second fixture stays wired straight in, so the one-hop case
is covered too.

Building it is [[h36-the-rank-walk-lands]].
