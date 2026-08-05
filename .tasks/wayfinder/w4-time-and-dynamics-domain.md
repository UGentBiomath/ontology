# Design the time-and-dynamics domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

WaterFRAME has no temporal vocabulary at all. Not one triple mentions time, and BFO's
temporal regions are not stubbed in any module. Everything dynamic is blocked on this:
influent forcing, result series, control intervals, the BSM1 evaluation window.

The domain to design, whole:

- **BFO temporal regions vs. OWL-Time.** `.tasks/todo.md` records the intended bridge — BFO
  temporal regions are the occupants, OWL-Time is the position and Allen-relation layer.
  That was a plan, never built. Is OWL-Time imported, MIREOT-extracted, or skipped entirely
  in favour of BFO plus literals?
- **Series.** A 14-day influent file at 15-minute resolution, and a result trajectory. The
  locked decision is that these stay external, referenced by URI. What names them in the
  graph, what says which column is which variable, and what asserts a series' resolution,
  span and units without materializing a single sample?
- **Forcing.** What drives a boundary — an influent time series applied at a plant inlet.
  Is a forcing an information artifact about a process, or a claim about the world?
- **The three weather files.** Dry, rain and storm are three alternative forcings of the same
  plant. That looks like modality, and modality was ruled out of scope. Check whether it
  really is, or whether a forcing can carry the distinction without a scenario machinery.
- **Intervals a run occupies.** Stabilisation window, evaluation window, control interval,
  output step. Which of these are temporal entities and which are just configuration numbers.

Landing this domain means a module, competency questions, negative controls, both gates green.

## What [[w1-bsm1-in-todays-vocabulary]] hit

The plant boundary has no representation. `wf:ModelInterface` requires exactly one
`wf:interfaceFrom` at a `wf:ModelOutletPort`, and BSM1's influent is a file — so reactor 1's
inlet is fed by nothing the graph can name. A forcing is not just a series with a URI; it is
a series standing where an upstream model port would be, and it has to satisfy whatever a
port satisfies. The attaching end belongs to [[w12-flowsheet-joins-domain]].
