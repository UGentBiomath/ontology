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

### Second pass, 2026-09-08

Five papers that the first pass could not reach were read after JD added them to Zotero.
Two of them change what should land.

**Helsingborg supersedes the first pass's greywater entries.** Hall et al. 2024 characterises
a real apartment-building greywater collection system over roughly two years — weekly
flow-proportional 24-hour composites, up to 116 samples per parameter — and reports oxygen
demand, nitrogen, phosphorus and solids from one Table 1. It is pooled household greywater
feeding a treatment plant, which is the household's own case, and every other greywater source
found in either pass is smaller, less pooled, or both. Its bounds are mean±SD; the paper states
no minimum or maximum.

**The greywater number already in the graph fails the project's own bar.** `wf:gw_cod` cites
Ghaitidak & Yadav 2013, whose greywater characterisation table carries a single group citation
to six studies for the whole table and no attribution per cell — the failure mode this ticket
used to reject a 2024 review. Read directly this pass, so verified rather than suspected.

Delhiraja & Philip 2020 adds a second independent pooled reading of nitrogen, solids and
faecal coliform. Perumpully et al. 2023 turned out to report only pH, conductivity and
turbidity. Friedler 2004's per-fixture table is an image in the PDF and did not extract; a
person reading the PDF could recover it.

Faecal coliform rather than *E. coli* is now the pattern in two independent sources across
both greywater and blackwater, which strengthens the term-minting question without changing
that nothing in a run consults the number.
