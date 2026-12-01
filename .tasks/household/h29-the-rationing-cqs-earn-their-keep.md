# The rationing CQs earn their keep

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** Claude (session 2026-09-07)
- **blocked by:** —
- **map:** [[map]]

## Question

[[h27-the-rationing-splitter-lands]] left two things undone.

`cq303`–`cq309` are unverified: a CQ that passes on a graph it cannot fail on proves nothing,
and until each is shown to flip under a mutation of the axiom it asks about, the seven are
assertions rather than tests. The mutations are drafted — drop `RAT_Q_ask_a` from the asked
share, flip the guard's operator, point `RAT_Q_a` straight at the unguarded share, make the ask
sum a mass balance, drop `TANK_Q_max` from the capped draw, cut the washer junction's write, and
retype the rationing splitter as a drawoff — but the batched harness that runs them was extracting
PASS/FAIL with a pattern that matched none of `audit.py`'s output, so it reported nothing. That
extraction is the first thing to fix.

`wf:TANK_Q_max` has no value in `tests/instances_storage.ttl`, which h27 asked for. The file
carries no parameter values and no parameter set at all, so the number needs somewhere to live
before it can be given one: either the storage test instances gain an instance parameter set, or
the requirement is dropped as mis-scoped.

## Resolution

All seven CQs flip, each under a mutation of the axiom it asks about, and the cap is left out
of `tests/instances_storage.ttl` as h27 reported it should be.

### The extraction was looking for a word the harness never writes

`support/audit.py` reports a competency question as a ✅ or ❌ bullet naming the query file, with
the row count or ASK answer on the following line; the strings `PASS` and `FAIL` appear nowhere near a CQ. The batched
harness grepped for them, matched nothing, and reported nothing.

The mutations below were run through the real gate — mutate one file, `./test-cqs.sh`, read the
`❌` lines out of its report, `git checkout` the file — rather than through a reduced graph. One
run is about a minute, the closure and SHACL caches being cold for a changed file.

### The seven mutations

| CQ | mutation | file | flipped to |
|---|---|---|---|
| `cq303` | the asked share is `Q_in` alone — drop `RAT_Q_ask_a` from `wf:rat_askedShare` | `domain/flowsheet.ttl` | 2 rows (want 3) |
| `cq304` | the guard tests `Q_ask < 0` — `wf:GreaterThan` → `wf:LessThan` on `wf:rat_askPresent` | `domain/flowsheet.ttl` | ASK False (want True) |
| `cq305` | `RAT_Q_a wf:definedBy wf:rat_proRataShare`, the unguarded quotient | `domain/flowsheet.ttl` | ASK True (want False) |
| `cq306` | `wf:rat_askSum` typed `wf:MassBalanceLaw` as well as `wf:Expression` | `domain/flowsheet.ttl` | 2 rows (want 1) |
| `cq307` | the capped draw has no cap — drop `TANK_Q_max` from `wf:tank_cappedDraw` | `domain/flowsheet.ttl` | 0 rows (want 1) |
| `cq308` | the washer junction writes no branch ask — drop its `wf:writesVariable` | `examples/rationing.ttl` | 1 row (want 2) |
| `cq309` | `wf:rt_splitter_model wf:conformsTo wf:DrawoffSplitter` | `examples/rationing.ttl` | ASK True (want False) |

Two of them say something beyond their own CQ.

The `cq305` mutation fells `cq304` as well, which is the pair working as designed: `cq304` reads
the guard through `RAT_Q_a`'s definition, so pointing the branch flow straight at the quotient
takes the guard out of `cq304`'s reach at the same time as it puts the unguarded division back.
Neither is redundant — `cq304` fails alone under the operator flip.

The `cq309` mutation also takes SHACL from PASS to FAIL, on `wf:DrawoffSplitterBoundedSupplyShape`
(the splitter draws on a vessel whose `TANK_V` is held at a floor) and twice on
`wf:DrawoffSplitterSupplyShape` (both branch flows are derived rather than supplied). The shape and
the CQ catch the same defect from opposite sides, which is what the pair was for.

### The cap stays out of the storage test instances

Dropped as mis-scoped, on h27's reading.

`tests/instances_storage.ttl` answers `cq263` — a vessel bears a hydraulic function, that function
is realized in a process, and `wf:enacts` closes the gap. Everything in the file serves that: the
vessel's capacity and area as qualities, and a model whose two variables, `V` and `h`, point back
at world-side qualities through `wf:representsQuantity`. It binds no parameter of the
`wf:VariableVolumeTank` family — not `A`, `V_min`, `V_max`, `C_in` or `r` either — and nothing
reads it but that one query. `wf:demo_bufferTank` appears in no other file.

Giving `Q_max` a value there means one of two things: an `wf:InstanceParameterSet` holding a single
arbitrary number while its six siblings stay unbound, or a full seven-value set for a model no run
compiles. No shape asks for one — the gate is green with every parameter absent — and
`waterframe/build.py` resolves parameters per compiled model, returning `None` for an unbound
symbol, so an uncompiled model has no consumer to disappoint. `examples/tank.ttl` and
`examples/priority.ttl`, which do run, carry the cap already.

Both gates green: 309 CQs pass and SHACL conforms; `validate.sh` is untouched by this ticket,
which changed no file under `ontology/`.
