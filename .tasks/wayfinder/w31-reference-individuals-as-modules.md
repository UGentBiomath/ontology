# Published reference individuals belong in modules

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** Jean-David Therrien
- **blocked by:** [[w30-where-a-performance-index-lives]]
- **map:** [[map]]

## Question

`wf:ASM1`, `wf:CSTR`, `wf:TwoFilmTransfer`, `wf:Takacs1991`, the three join families and both
BSM1 controller families are declared as individuals in `ontology/tests/instances_*.ttl`. A
family is not plant content, so `ontology/examples/bsm1-plant.ttl` cannot be handed to anyone
without the test directory beside it — it reuses eight families declared there, and
`minimal-plant.ttl` declares four of its own.

[[w30-where-a-performance-index-lives]] settled the category this hangs on: a model family is
an individual (w6), and so is a performance index, so the question was never TBox against
ABox. The category is **published reference individuals inside modules**, which the ontology
already ships — `wf:DWD_MercuryLimit` under "Limits in force" in `domain/compliance.ttl`, the
nineteen operators in `core/expression.ttl`, the solver roster, the stream kinds. w30 authored
its own indices that way, in `domain/performance.ttl`.

What is open is the move itself: which module or modules the families land in, what that does
to the roster at the foot of `core/model.ttl`, and whether a family whose equations are
BSM1-specific belongs beside one whose equations are published literature. The move touches
every test ABox, `minimal-plant.ttl` and `bsm1-plant.ttl` at once, which is why w30 left it.

## Resolution — design settled 2026-09-01

### The premise, corrected

The twelve family individuals have been in `core/model.ttl` §5 since [[w6-model-family-canon]],
carrying label, definition and citation. What is in `ontology/tests/` is each family's **body** —
its symbols, expression trees, derivatives and stoichiometry. The defect is not that families are
test data; it is that a family is **cited in one file and executable in another**.

| Family | Body | ~Lines |
|---|---|---|
| ASM1 | `instances_model.ttl` §symbols + `instances_expression.ttl` rows 1–8 | 1000 |
| CSTR, TwoFilmTransfer, Takács | `instances_expression.ttl` | 600 |
| the three joins | `instances_flowsheet.ttl` §1 | 200 |
| the two PI controllers | `instances_control.ttl` §1–2 | 330 |
| the three instrument families | `instances_instrument.ttl` — the whole file | 544 |

### The module is the citation

A new fourth tier, **`ontology/models/`**, beside `core/`, `domain/` and `bridges/`. A published
model family is neither core vocabulary nor water-domain vocabulary, and half of what moves is not
water at all — a CSTR, a tanks-in-series train and two-film transfer are chemical engineering.
One file per published source:

`asm1.ttl` · `takacs1991.ttl` · `cstr.ttl` · `tanks-in-series.ttl` · `two-film.ttl` ·
`point-settler.ttl` · `pi-controller.ttl` (both BSM1 PI families, one Åström & Hägglund citation) ·
`instrument-dynamics.ttl` (all three instrument families)

The file boundary is the citation boundary, so a family with no paper behind it is visibly the odd
one out rather than quietly filed beside ASM1. The three join families go to
`domain/flowsheet.ttl` instead, beside the join vocabulary already there: they have no citation and
no equations beyond arithmetic.

`instrument-dynamics.ttl` holds three families under two citations. The two probes are Rieger et
al. 2003; the actuator has no source, because a blower lag is not anybody's paper. They share one
structure — a chain of identical first-order lags then a clamp — and splitting the actuator out to
honour a citation it does not have would be the heuristic overriding the cohesion it serves.

### The header follows the body

`core/model.ttl` keeps `wf:ModelFamily`, `wf:conformsTo` and `wf:hasConformingModel`; §5 becomes a
header comment naming the tier and saying that a family invented for one plant may stay in that
plant's file. **No roster** — a list of eight filenames in a comment goes stale and the directory
is the roster. The named law leaves in §4 (`wf:MonodGrowthLaw`, `wf:SolidsFluxLaw`, …) stay: they
are classes, and this ticket's category is published reference *individuals*.

### CSTR and tanks-in-series are two families

`core/model.ttl` currently comments on `wf:CSTR` that "a cell count above one makes it a
tanks-in-series train". That was true before `wf:TanksInSeries` existed. It does not survive
inspection: CSTR's body is one balance, `dC/dt = (Q/V)(C_in − C) + r`, with `C_in` supplied;
TanksInSeries' body is three balances over the first/interior/last cell regions, the interior ones
reading the previous volume. Different symbol rosters, different balance sets — the ontology's own
criterion for a family. Levenspiel agrees: a CSTR is an ideal reactor, tanks-in-series is a
residence-time-distribution model built from N of them. Both stay, as sibling files, and the
sentence goes.

### What moves out of `minimal-plant.ttl`, and what does not

`wf:TanksInSeries` and `wf:PointSettler` are textbook chemical engineering and citable, so they
join the tier — JD's call against the first reading, which had them as fixture. `wf:MiniBiokinetics`
and `wf:SludgeFlowPIController` are invented for the fixture and stay in the file that invented
them. That `wf:SludgeFlowPIController` sits in an example while `models/pi-controller.ttl` exists
is the rule working: the category is *published* reference individuals, and a third PI family with
no source is not one. One comment line in each file says so.

### The examples state their own dependencies

The examples declare **no `owl:imports` today and have no catalog entries** — `bsm1-plant.ttl` is a
bare graph that loads only if you already know the list. Moving the families out fixes what it
depends on and leaves what it *says* it depends on untouched, which is the same complaint one step
along. So the examples gain imports and catalog lines: `minimal-plant.ttl` imports
`models/tanks-in-series.ttl` and `models/point-settler.ttl`; `bsm1-plant.ttl` imports the six it
uses; `bsm1-benchmark.ttl` and `bsm1-initial-state.ttl` import `bsm1-plant.ttl`, putting in the
graph the relationship their headers currently carry only in prose. Both examples join
`validate.sh`'s DL-profile loop.

### Imports, measured from what each body references

| Module | `owl:imports` |
|---|---|
| `models/asm1.ttl` | `core/reaction.ttl`, `core/units.ttl` |
| the other seven | `core/expression.ttl`, `core/units.ttl` |
| `domain/flowsheet.ttl` (gains) | `core/expression.ttl`, `core/units.ttl` |

`core/expression.ttl` imports `core/model.ttl` and `core/reaction.ttl` imports
`core/expression.ttl`, so two lines cover each. ASM1 alone needs `core/reaction.ttl`, for the seven
terms its eight rows use. **No `bfo.owl` import on any of them**: no family half states an axiom
over a BFO term, and the only external term is `obo:IAO_0000115`, stub-declared per module as
everywhere else. Checked, not assumed — neither the PI families nor the instrument families touch
any of `domain/control.ttl`'s sixteen terms, and `sosa:` in `instances_instrument.ttl` is a prefix
declared and never used.

### `index.ttl` imports the tier, and the reasoner can take it

`domain/performance.ttl` is 820 lines of published individuals and is already imported; a family is
the same category, and a module nobody imports is a module nobody validates. Cost measured by
merging all five test ABoxes into `index.ttl`'s closure and running HermiT: **22s → 44s**. It
doubles and stops — no blow-up from the `wf:appliesLaw` chain over thousands of expression nodes.

### What survives in `ontology/tests/`

The new modules ship **no test ABox of their own**. A family module is published individuals, not a
TBox awaiting a fixture, and its fixture already exists: `instances_model.ttl`'s aeration tank
exercises ASM1 + CSTR + two-film, its settler exercises Takács, `minimal-plant.ttl` exercises
tanks-in-series and the point settler, `bsm1-plant.ttl` exercises all eight. No `.rq` moves —
`ontology/tests/` is flat and the runner globs it; what changes is which module a CQ is *about*.

- `instances_instrument.ttl`, `instances_flowsheet.ttl`, `instances_expression.ttl` —
  **deleted**, all three family content end to end
- `instances_model.ttl`, `instances_control.ttl` — keep their acceptance fixtures, lose their
  family halves

### Load lists stay explicit

`test-cqs.sh`'s three passes and `WaterFRAME/waterframe/pipeline.py`'s two lists each name the
families that plant actually uses — minimal-plant two, BSM1 six. Not a glob: a glob would silently
load ASM2d into a run that never asked for it the day it lands, and rdflib does not follow
`owl:imports` anyway.

### Commits

Three, because there is no green intermediate state inside the move itself:

1. The eight modules, `domain/flowsheet.ttl`, `core/model.ttl` §5, the five test ABoxes, the
   catalog, `index.ttl`, `test-cqs.sh`. Atomic by necessity — pull ASM1 out and every gate fails
   until its module exists and every load list names it.
2. The examples' `owl:imports`, their catalog lines and the DL-profile loop. Changes nothing about
   what loads, only about what the files say, so it bisects on its own.
3. `pipeline.py` in the superproject — a different repo.

### Implementation checklist

- [ ] `ontology/models/` — eight modules, each with its own header, stub-declared IAO and the two
      import lines
- [ ] `domain/flowsheet.ttl` gains the three join families and two imports
- [ ] `core/model.ttl` §5 reduced to a header comment; the tanks-in-series sentence cut
- [ ] `instances_instrument.ttl` deleted; four other ABoxes shrunk to their fixtures
- [ ] Catalog: eight `<uri>` lines for the tier, four for the examples
- [ ] `index.ttl` imports the eight
- [ ] `test-cqs.sh`: all three passes re-pointed
- [ ] Examples gain `owl:imports`; `validate.sh`'s DL-profile loop gains both
- [ ] `WaterFRAME/waterframe/pipeline.py`: both load lists
- [ ] Both gates green; CQ count unchanged


## Resolution — implemented 2026-09-01

Landed as designed, in the three commits the plan called for
(`refactor(models)`, `feat(examples)`, and `refactor(pipeline)` in the superproject).
Four things the move found that the design had wrong or had not seen.

### Three ABoxes empty, not one

The design expected `instances_flowsheet.ttl` to keep its join totals and
`instances_expression.ttl` to keep the aeration switch. Neither survives inspection: the
totals are `wf:FlowMixer wf:declaresSymbol` and the switch is
`wf:TwoFilmTransfer wf:declaresExpression`, both family content by the same test as the rest.
All three files are deleted. `core/expression.ttl` therefore ships no test ABox — its
instances are the family modules, which is what the no-new-ABox decision already implied.

### The solver roster had the same defect

`wf:lsoda`, `wf:bdf`, `wf:cvode` and `wf:rk4` were in `instances_simulation.ttl`, so an
example naming a solver could not state where the name resolves. w30's resolution had
already cited "the solver roster" as a published reference individual the ontology ships
inside a module; it did not. Moved to `core/simulation.ttl`, each with a definition. The
providers stay in `instances_binding.ttl` — a Python locator is deployment, not reference.

### Two-film contributes a stoichiometric row

The import table in the design gave `core/reaction.ttl` to ASM1 alone, derived from the
eight rows. Two-film transfer contributes a row of its own and needs it too. The imports are
now derived from each module's actual term usage rather than by hand, which also showed
`core/units.ttl` is redundant everywhere: `core/expression.ttl` reaches it through
`core/model.ttl` → `core/process.ttl`. Every module ends at one import line.

### A shared literal cannot be split

`wf:mini_one` and `wf:mini_minusOne` were two bare dimensionless nodes shared between the
minimal plant's point settler and its biokinetic family. The move put them in different
files, and the continuity check caught it. Each family now owns its own literal — an operand
is a part, so one node shared between two families makes each a part of the other's tree,
the same argument the tanks-in-series balances were already written out twice for.

### Verification

Both gates green: consistent, all classes satisfiable, every module in the OWL 2 DL profile,
**254/254 CQs** (the same 254 `.rq` files as before — none moved, none lost), 281 dimensional
checks sound, 22 continuity balances.

The pipeline suite is the sharper evidence that nothing moved numerically. The golden extract
of the minimal plant differs from its pre-move self by exactly one node — `wf:ps_one`, the
split literal — and in nothing else. `wf:MeanConcentration_X_P` still misses the ring-test
band by the same 1.75545 against [1.75617, 1.75769] it missed at HEAD, which is
[[w39-the-last-sub-percent-of-tier-two]]'s residual and unchanged by any of this.

### One thing to know about the history

A concurrent session committed `260d136` while this was in progress and swept in the three
ABox deletions, which were staged. That commit is red on its own — the files are gone and
the modules that replace them arrive in `6118f98`. Bisect across the pair, or squash them.
