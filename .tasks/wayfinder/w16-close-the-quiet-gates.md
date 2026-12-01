# Close the two quiet gates

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Claude (closed 2026-08-07)
- **blocked by:** —
- **map:** [[map]]

## Question

Two defects shipped and no gate said so. Both were found by hand, both are repaired at the
source, and neither is covered — so the next one is just as quiet.

### Hole 1 — `validate.sh` never runs the profile check

`validate.sh` runs `robot reason --reasoner hermit` and nothing else. Consistency and
satisfiability are gated; **OWL 2 DL profile conformance is not**. That check was failing on
16 axioms while both gates stayed green, found by [[w5-reaction-network-domain]] only because
someone ran `robot validate-profile` by hand.

The work is adding the check to `validate.sh`. What has to be settled while doing it:

- **Which profile, and what counts as a violation.** DL is the one `CLAUDE.md` claims. Whether
  the gate fails on any violation or on a named allowlist is the call — an allowlist that grows
  is the same silence with extra steps.
- **What the check runs over.** Profile conformance is per-module against that module's *own*
  imports closure, not the merged one (`CLAUDE.md`'s standing rule about `owl:imports
  bfo.owl`). A single check on `index.ttl` may not catch what a per-module loop would.
- **Whether the vendored imports are in or out.** Vendored BFO/PROV/QUDT are not ours to
  repair; if they carry violations the gate has to exclude them without also excluding a
  WaterFRAME axiom that happens to sit in the same file.

### Hole 2 — the QUDT-IRI guard inspects the wrong predicates

`cq41` is the regression guard against unbacked external IRIs — it asks whether any unit or
quantity kind in use lacks a `qudt:hasDimensionVector`. Its three patterns cover objects of
`wf:` predicates, `wf:hasUnit`, and `wf:hasQuantityKind`. It never inspects
**`qudt:hasQuantityKind`**, which is the predicate `core/units.ttl` actually uses on all 54 of
its native-unit declarations. That is how a fabricated `quantitykind:MassDensityRate` survived
in a shipped module.

Widening is not a one-line edit, and the reason is the substance of this ticket. Probed over
the current `ontology/` tree, the naive widening — adding a `?s qudt:hasQuantityKind ?term`
pattern — flags **45 quantity kinds**, and almost none of them are ours:

| Subject | Unbacked kinds it declares |
|---|---|
| `unit:SEC` | 14 |
| `unit:K` | 12 |
| `unit:DEG_C` | 8 |
| `unit:DAY` | 4 |
| `unit:MIN`, `unit:KiloGM-PER-M3` | 3 each |

Those are **QUDT's own triples on vendored units**. `unit:SEC` genuinely declares fourteen
quantity kinds; `ontology/imports/qudt-units-subset.ttl` vendors one of them. So the subset is
not closed under quantity-kind reference, and the guard as widened would fail on the vendored
snapshot rather than on anything WaterFRAME authored.

The decision inside this ticket:

- **Scope the guard to WaterFRAME-authored assertions**, so a vendored file's own incompleteness
  is not our failure — and establish how the query tells authored from vendored, given one flat
  namespace and a merged closure.
- **Or close the vendored subset** under every quantity kind its units reference, and keep the
  guard global.

The first is smaller; the second makes `cq42`/`cq46` see more. Whichever wins, it has to hold
when the subset is next re-generated.

### The generating query is gone

`qudt-units-subset.ttl` was produced by a SPARQL query against QUDT that is not recorded
anywhere in the repo, and the file had drifted from it. Re-vendoring against today's QUDT
churns terms QUDT has since renamed, so a blind refresh is not safe. Recording the query — or
whatever reproducible procedure replaces it — belongs here, because both halves above depend on
being able to regenerate the subset deliberately.

Closing this ticket means: `validate.sh` fails on a DL profile violation, `cq41` (or its
successor) fails on a fabricated quantity kind asserted through `qudt:hasQuantityKind`, both
failures demonstrated by mutation, the vendored subset reproducible, and both gates green.

## Resolution

Both gates closed, each verified by a mutation that reinstates the defect it was blind to.

### The profile check is one invocation, not seventeen

`validate.sh` now runs `robot validate-profile --profile DL` after the reasoner, and the two
checks are independent — the mutations below leave the ontology consistent and out of profile
at the same time, which is exactly the state that shipped.

The ticket asked what the check should run over, expecting a per-module loop. It doesn't need
one. ROBOT attributes every violation to the module that **declares** the axiom and checks it
against that module's own imports: with the `wf:forConservative` stub removed from
`core/units.ttl`, a single run on `index.ttl` reports the violation against `core/units.ttl`
even though `core/model.ttl` — in the same closure — declares the property. Per-document
granularity comes free.

A loop is also actively worse. Every invocation refetches the external imports, and eighteen
in a row earns an HTTP 429 from w3.org for `sosa` — a gate that fails on the network is not a
gate. The loop was written, measured at 11s, rate-limited, and cut.

What one invocation does miss is a module nothing imports. `bridges/sewernet.ttl` is outside
`index.ttl`'s closure **by design** (its header gives the reason: SKOS-only crosswalk, kept out
so DOLCE's disjointness can't reach a BFO closure), so it gets its own invocation, and the
comment says any future standalone crosswalk belongs on that list.

`ontology/imports/` is excluded. The three vendored ontologies that are imported are all in
profile anyway; `qudt-units-subset.ttl` is **not** in profile, and is loaded by `test-cqs.sh` as
data and never `owl:imports`-ed, which is what makes that safe.

Two bugs in the gate itself, both found by the mutations rather than by reading: `grep -q "in
profile"` also matches `NOT in profile`, and ROBOT's non-zero exit on a violation killed the
script under `set -e` before the report could be printed.

Verified by mutation:

- **Removing the `wf:forConservative` stub** from `core/units.ttl` — the original 16-axiom
  defect — fails the gate (exit 1) while `robot reason` still passes.
- **An undeclared property in `bridges/sewernet.ttl`** fails the gate, proving the orphan
  invocation earns its place.

### The QUDT guard is scoped by subject, not widened

`cq41` gains a fourth pattern: objects of `qudt:hasQuantityKind` — QUDT's own predicate, which
is what `core/units.ttl` actually uses on all 18 of its native-unit declarations, and which the
existing three patterns all skip because they key on `wf:` predicates.

The pattern is **scoped to `wf:` subjects**, and that scoping is the whole decision. Unscoped,
it reports 45 unbacked quantity kinds, and none of them are ours: `support/qudt-subset.rq`
copies each vendored term's `qudt:hasQuantityKind` triples, so `unit:SEC` alone brings in 14
quantity kinds of which the subset vendors one. Those are QUDT's assertions about QUDT's terms,
and the snapshot not being closed under quantity-kind reference is not a WaterFRAME defect.

The alternative — closing the subset under every kind its units reference — was rejected: it
grows the snapshot to serve a guard rather than a user, and every added term is one more thing
to re-vendor against a QUDT that renames.

Scoping by subject namespace is exact here rather than merely convenient: all 18 authored
triples on this predicate have `wf:` subjects, all in `core/units.ttl`, because a native unit is
minted in `wf:` and nothing in WaterFRAME asserts a quantity kind for a QUDT unit. The ceiling
is stated in the query — if a module ever does assert one, the guard won't see it.

Verified by mutation: pointing `wf:GM-PER-M3-DAY` back at `quantitykind:MassDensityRate` — the
fabrication that shipped — fails `cq41`. Restored, 144 CQs pass.

### The generating query was never gone

That section of this ticket was wrong on both counts. `support/qudt-subset.rq` (the `VALUES`
block *is* the term list) and `support/build-qudt-subset.sh` are both in the repo and
documented. Checked for drift offline: 50 terms in `VALUES`, 50 subjects in the file, nothing a
rebuild would add or drop. w5 had already repaired it.

No drift guard was added. The direction that matters — a term added to `VALUES` without
rebuilding — already fails `cq41` the moment something references it; the other direction is
harmless.

Both gates green: `validate.sh` exit 0 on both checks, `test-cqs.sh` 144/144.
