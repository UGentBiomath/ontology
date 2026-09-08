# Greywater numbers that can be traced

- **type:** `wayfinder:research`
- **status:** closed
- **assignee:** claude (session 2026-09-08)
- **blocked by:**
- **map:** [[map]]

## Question

`models/fixture-defaults.ttl` carries one greywater number — organic COD — and one
blackwater pair. Everything else [[h15-where-the-household-numbers-come-from]] found was
either an untraced search-engine compilation or an abstract-only reading of a paywalled
paper, and [[h12-what-a-parameter-value-is-worth]] makes verification a gate on landing
rather than a grade to publish, so none of it is in the graph.

The gaps that matter for a house that treats its greywater: nitrogen, phosphorus and
suspended solids for pooled greywater; oxygen demand for blackwater; and a microbiological
indicator for both. The last needs a parameter the ontology does not have — `domain/qualities.ttl`
carries an *E. coli* count and no faecal coliform — so a number found for it comes with a
term to mint.

Traced to a table in a paper that can actually be read, or reported as still missing.

## Resolution

Researched 2026-09-08, findings at
[`research/h22-greywater-numbers.md`](research/h22-greywater-numbers.md).

Four of the six gaps closed against a table that was read rather than cited: pooled greywater
nitrogen, phosphorus and suspended solids, and blackwater oxygen demand. The greywater
microbiological indicator is an *E. coli* count, so it lands on `wf:EscherichiaColiCount`
with nothing minted.

Nitrogen and solids came back as **two primary sources that disagree by roughly an order of
magnitude**, and the disagreement reads as a real difference in what was sampled — piped,
grease-separated collection against discharge in informal settlements — rather than noise.
Both are kept. Phosphorus rests on one source, four tanks, a single sampling event, and is
thin enough to say so where it lands.

The blackwater oxygen demand comes from the same Jakarta table `wf:bw_tn` and `wf:bw_tp`
already cite, read directly this pass; the nitrogen and phosphorus already in the graph check
out against it.

Still missing and reported as missing: a second source for greywater phosphorus, any pooled
greywater that includes a dishwasher, and blackwater *E. coli*. A 2024 review carried exactly
the wanted numbers in clean tables and was rejected — its cells carry no per-row citation back
to the studies it compiles, which is h15's failure mode again. Several open-access papers were
confirmed open but unreachable behind bot walls; a browser would likely get them.

Two things follow, both choices rather than mechanics, so neither is taken here:

- **Blackwater's only microbiological number is faecal coliform**, which `domain/qualities.ttl`
  has no term for. Minting one is a design decision.
- **Two disagreeing default sets** is what [[h12-what-a-parameter-value-is-worth]] built the
  machinery for and what [[h7-run-the-household]] already flags as the case where a run must
  say which set it wants. Whether the household lands both or picks one decides whether that
  bites.
