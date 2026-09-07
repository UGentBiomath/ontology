# Where a rank sits when junctions intervene

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
