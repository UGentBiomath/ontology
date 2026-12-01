# Complete ASM1's eight-row matrix

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session 2026-08-26)
- **blocked by:** —
- **map:** [[map]]

## Question

`instances_expression.ttl` carried three of ASM1's eight rows — aerobic and anoxic growth of
heterotrophs and heterotrophic decay — chosen for the mechanisms they exercise rather than for
the model they make. Nothing in the graph can run a nitrifying plant on three rows, and BSM1 is
nothing but a nitrifying–denitrifying plant.

Split out of [[w22-bsm1-plant-in-current-vocabulary]], which bundled it with the plant. The
matrix is family content and belongs to ASM1 wherever ASM1 is declared; the plant is a separate
graph that reads it.

What the five missing rows need beyond authoring:

- **Five components.** S_I, X_I, X_BA, S_ND and S_ALK, with the composition each carries.
- **Two conservatives with no coefficients yet.** Solids are stated on nobody, so `X_TSS`
  aggregates over an empty sum; charge is stated on nobody, so no alkalinity cell can balance.
- **Two rates counted in nitrogen.** Ammonification and the hydrolysis of organic nitrogen are
  written on the nitrogen scale, which needs a nitrogen-basis conversion-rate unit that does not
  exist, and a rate constant read per unit COD concentration per unit time, which needs a
  quantity kind at a dimension QUDT has no term for.

## Resolution

**All eight rows are authored, and every row balances every conservative it touches.**
`support/continuity.py` reports 22 balanced columns, 0 unbalanced: nitrogen and charge close
exactly on every row, and the two COD columns that close only approximately do so to 0.03% —
the precision the published 2.86 and 4.57 carry against the exact 40/14 and 64/14.

Four units and four quantity kinds were minted: a nitrogen-basis conversion rate
(`wf:GM-N-PER-M3-DAY`), the second-order rate constant ammonification is written over
(`wf:M3-PER-GM-COD-DAY`), and a charge-per-COD ratio for the alkalinity cells of the three
growth rows (`wf:MOL-CHG-PER-GM-COD`).

Three findings the authoring forced, each a correction to something already shipped:

- **A minted quantity kind cannot always reach QUDT.** `cq55` held that every native kind names
  a QUDT ancestor. QUDT 3.1.4 carries no kind at dimension L³M⁻¹T⁻¹, so the rate constant
  ammonification needs cannot have one. The rule now binds where QUDT has a term at that
  dimension to name — which is where the rule protects anything — and is checked against the
  dimension vector rather than asserted flat.
- **Solids are conserved by transport, not by conversion.** `cq27` held every model interface to
  a balance over every conservative, which was vacuous while no component carried a solids
  coefficient. Once they do, the settler→digester interface fails it correctly: solubilising
  particulate COD destroys suspended solids while conserving every element in them. The check is
  now scoped to reaction conservatives, matching the question it states and matching
  `support/continuity.py`.
- **Alkalinity is a charge-scale state, not a molar one.** S_ALK is carried in moles of charge
  per cubic metre with a composition of −1, exactly as S_O is carried on the negative COD scale.
  Every alkalinity cell in the matrix is then a nitrogen coefficient times one number, 1/14 mole
  of charge per gram of nitrogen, and the charge column closes by construction rather than by
  transcription.

Five CQs added (`cq185`–`cq189`) and five corrected (`cq27`, `cq55`, `cq126`, `cq132`, `cq135`).
187 CQs, both gates green.
