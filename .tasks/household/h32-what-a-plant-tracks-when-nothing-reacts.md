# What a plant tracks when nothing reacts

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[h35-what-a-model-carries]]
- **map:** [[map]]

## Question

How does a plant with no reaction model say which substances it carries?

`build.py`'s roster is the substance-qualified state symbols of every model family that
declares a process (`build.py:285`). BSM1 gets its thirteen components from ASM1 that way.
The household declares no biokinetics — the membrane bioreactor is an effluent ceiling and
the reverse osmosis skid a rejection fraction — so its roster comes back empty, every
concentration symbol is a single scalar, and the house tracks one unnamed constituent:
whatever its tanks were filled with. `tank.ttl`, `priority.ttl` and `rationing.ttl` all
run that way, and it is fine for them.

It is not fine for the house. [[h15-where-the-household-numbers-come-from]],
[[h16-removal-numbers-for-every-unit-kind]] and [[h22-greywater-numbers-that-can-be-traced]]
put four cited numbers behind every water in the loop — organic COD, total nitrogen, total
phosphorus, total suspended solids — and `models/fixture-defaults.ttl` and
`models/removal-defaults.ttl` publish them keyed on the conservative. A one-component house
consumes one of the four and leaves the rest as facts nothing reads.

Settled 2026-09-08: the house tracks all four. What is open is what states it.

- What declares a tracked substance where no process declaration does? A roster on the
  plant, a non-reactive family whose states name the substances, or something the
  conservatives already carry.
- Whether it is world-side or model-side. A stream *does* carry nitrogen whether or not a
  model tracks it, and [[feedback-world-side-vs-model-side]]'s rule says a number
  measurable without a model is a quality of the thing.
- What the compiler reads instead of "the states of families with processes", and whether
  that is a widening of the existing rule or a second source beside it.
- Whether the transport-only families (tank, the five joins, the fixture source, the three
  treatment families) need anything at all, or whether they are already generic in the
  component and only the roster's source changes.

**Blocked 2026-09-08.** The grilling reached a hole rather than an answer. Every candidate
for declaring a tracked substance was a workaround for the same absence: no symbol in any
model says what substance it is a quantity of, so there is no term for a tracked substance to
be an instance of. [[h35-what-a-model-carries]] lands that, and this ticket's remaining
question — how a plant states which of them it carries — comes after it.

**Settled 2026-09-08, ahead of the grilling.** The roster is stated, not inferred from the
models. A model that says nothing about a substance leaves that substance untouched, which
requires the substance to exist independently of any model mentioning it — so a roster read
off what the families declare cannot be the answer, whatever declares it. Two of the four
candidates above are dead: a non-reactive family whose states name the substances, and any
widening of "the states of families with processes". What is left open is where a stated
roster sits and what `build.py` reads instead.

What a model does with a substance it never mentions is [[h34-a-model-that-says-nothing]],
which this ticket blocks: there is no slot to leave untouched until the roster names one.

Close to [[h18-a-published-number-reaches-a-compiled-model]], which asks how a table keyed
on the conservative reaches a symbol-keyed component slot, and probably ahead of it: there
is no slot to reach until the roster names one.

Blocks [[h6-author-the-household-case]] and [[h34-a-model-that-says-nothing]].
