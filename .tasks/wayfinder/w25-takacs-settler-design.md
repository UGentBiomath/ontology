# The settler declares a settling velocity, not a settler

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

`wf:Takacs1991` looks finished and is not. It declares the double-exponential settling velocity,
five layer balances and the feed partition — enough to demonstrate the cell vocabulary, which is
what it was authored for. It cannot integrate a secondary clarifier.

Everything below is missing, and none of it is authoring:

- **Bulk flow.** A layer moves solids by settling *and* by the water carrying them: upward at
  Q_e/A above the feed, downward at Q_u/A below it. Neither velocity appears in any balance, and
  neither is a parameter of the settling law — they are the settler's hydraulic aspect showing
  through into its solids aspect. Which model declares them, and how a solids balance reads a
  hydraulic model's flow, is undecided.
- **The feed term.** The feed volume takes Q_f X_f / (A z) on top of both neighbours. Nothing in
  the graph states it.
- **The three interior regions share one right-hand side.** `wf:takacs_aboveFeedBalance`,
  `wf:takacs_feedLayerBalance` and `wf:takacs_belowFeedBalance` all point at
  `wf:takacs_interiorRhs`, while the comment above them says they are separate balances precisely
  because their terms differ. The partition is real and the expressions have not caught up; the
  three become genuinely different balances only once bulk flow and the feed term exist.
- **The flux limiter.** Takács clips the flux between two layers to the smaller of what the upper
  can release and the lower can accept, below the threshold concentration. It is a `min` over two
  expressions that each read a different neighbour, and the neighbour operators are unary.
- **Ten layers of solubles.** BSM1 carries seven soluble components through the settler
  (`soluble_layers: 10`, MODELTYPE 0 in `data/bsm1/parameters.json`) — they do not settle, they
  ride the bulk flow. Whether that is a second declared family, a second aspect of one model, or
  the same balance with the settling velocity zeroed is a design question, not a transcription.
- **The two outlets carry components, not solids.** A layer holds X_TSS. The effluent and the
  underflow are ASM1 state vectors. Reconstructing eight particulate concentrations from one
  solids number needs a stated rule; [[w1-bsm1-in-todays-vocabulary]] found the CBIM matrix
  absorbs COD→TSS in one direction, which does not settle the inverse.

Discovered while claiming [[w22-bsm1-plant-in-current-vocabulary]]: that ticket reads as
authoring throughout, and this part of it is a domain that has not been designed. w22 stays
blocked on it.
