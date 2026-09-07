# A unit names the substance it measures

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude
- **blocked by:** —
- **map:** [[map]]

## Question

`wf:GM-COD-PER-M3` hangs off `wf:CODConcentration`, which is qualified
`wf:qualifiedBySubstance [ wf:forConservative wf:COD ]` — the signed
electron-equivalent balance that counts dissolved oxygen and nitrate as negative demand.
It is also the declared unit of every total of `wf:OrganicCOD` and of `wf:BiodegradableCOD`
in `domain/flowsheet.ttl`, of `wf:pi_C_bCOD` in `domain/performance.ttl`, and of the
composition coefficients in `models/asm1.ttl`. Three conservatives share one unit, and the
unit names one of them.

Nothing checks that a symbol's `wf:aggregatesConservative` agrees with the substance its
unit is qualified by, which is why the disagreement has never surfaced.
`wf:ValueSymbolUnitAgreementShape` and `wf:SeriesColumnUnitAgreementShape` check dimension,
not substance, and the dimension is identical for all three.

Two things to settle, in order:

- **Whether a substance-agreement shape is right at all.** `wf:substanceExponent` exists so
  that a gram of one substance cannot be applied to a gram of another unnoticed, which is
  the same claim a shape would make. If it is right, it is a new shape with a negative
  fixture, and it fires against the graph as it stands.
- **What the substance-correct units are.** `wf:GM-OrganicCOD-PER-M3` and
  `wf:GM-bCOD-PER-M3` with their own quantity kinds is the obvious answer and it repoints
  every COD-bearing symbol in three modules. Whether `wf:CODConcentration` stays the signed
  one or becomes a parent of three is the choice underneath it.

Found while widening the join roster in [[h28-every-join-totals-every-conservative]], which
added twelve more `wf:COD` totals on that unit and did not create the disagreement.

## Resolution

**There was no live error.** A probe over the whole graph found zero mismatches — every
symbol's declared unit and every composition coefficient already agreed with the
conservative it names, under the convention the ticket read as a disagreement. The
convention had simply never been stated, and never been checked.

**The collision is four cases, not three, and it is deliberate.** The ticket named the COD
rows; `wf:MIX_N_Kj_a` and its siblings are the same shape on the nitrogen side — Kjeldahl
nitrogen totalled on `wf:GM-N-PER-M3`, whose kind is qualified by `wf:TotalNitrogen`. A
fraction that shares its parent's scale shares its parent's unit; a quantity read on a
scale of its own has a unit of its own. BOD5 settles which of the two relations is doing
the work: it *is* a fraction of the organics and a gram of it is *not* a gram of COD, so it
carries `wf:GM-BOD5-PER-M3` and a `wf:BOD5PerCODRatio` to convert. Being a fraction of
something and being stated on its scale are different claims, and only the second is what a
unit check wants.

**New units were the wrong fix.** `instances_model.ttl` already states biodegradable-COD
composition coefficients as `1.000 g COD/g COD`. Minting `wf:GM-bCOD-PER-M3` with a quantity
kind of its own would assert that a gram of bCOD is not a gram of COD, contradicting a
number already in the graph, and would repoint 28 symbols to say something false.

**What landed instead** is the missing statement plus the check that rests on it:

- `wf:statedOnScaleOf` in `core/model.ttl` — a functional object property from a
  conservative to the conservative whose measurement scale its amounts are stated on.
  **Total, not fractions-only**: all ten conservatives name a scale, reflexively for the
  seven that own theirs. That is what lets an omission be read as unfinished work rather
  than as a conservative that happens to measure itself — with a fractions-only assertion
  the shape needs a fallback branch, and a missing scale passes through it silently.
- `wf:SymbolSubstanceAgreementShape` in `shapes/units-shapes.ttl`, targeting subjects of
  `wf:aggregatesConservative`. Fires on a unit naming a substance other than the scale, and
  on a conservative naming no scale at all. Negative fixture at
  `ontology/tests/violations/SymbolSubstanceAgreementShape.ttl` carries both cases.
- `cq314`-`cq316`. `cq316` was written existential and rewritten universal after a mutation
  failed to flip it: one surviving family satisfied the ASK.

**Four mutations, each flipping exactly its target and nothing else**: dropping organic
COD's scale flips `cq314`; pointing it at TSS flips `cq315`; stating the mixer's BOD5 total
on the COD unit flips `cq315` and `cq316`; stating its organic-COD total on the BOD5 unit
flips the same pair through `cq316`'s other disjunct. 283 CQs, `test-cqs.sh` and
`validate.sh` both green.

**The composition-coefficient check was scoped out** rather than folded in. Most
coefficients are exponent-0 self-ratios (`GM-COD-PER-GM-COD` is a `wf:CODPerCODRatio`,
exponent 0) — 34 of them carry no `+1` substance at all, so a numerator check has nothing to
compare against on the majority of its targets. It reaches the minority stated as
cross-substance ratios, which is a narrower shape than it first appeared. Filed as
[[h31-a-coefficient-is-stated-on-a-basis]].
