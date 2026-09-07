# A unit names the substance it measures

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
