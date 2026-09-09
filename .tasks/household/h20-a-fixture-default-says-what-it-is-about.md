# A fixture default says what it is about

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (h20 session, 2026-09-09)
- **blocked by:** [[h4-a-usage-point-is-not-a-process-unit]]
- **map:** [[map]]

## Question

`wf:StatedPerformanceShape` catches a stated removal that names neither a conservative
nor a water quality parameter — a number about nothing. A fixture's drainage
composition is the same kind of number and has no such guard, so a value on
`wf:SRC_C_out` with no conservative would pass every gate.

Widening that shape means naming a `domain/premise.ttl` symbol inside
`shapes/treatment-shapes.ttl`. The alternative is a `premise-shapes.ttl` that exists to
hold one constraint. Which of the two, and whether the shapes files are meant to mirror
the modules one-for-one at all, is the decision.

Whatever lands ships its negative fixture, per [[h17-every-shape-proves-it-fires]].

## Resolution

`wf:StatedCompositionShape` in `ontology/shapes/treatment-shapes.ttl`, beside the removal
shape it mirrors. **No `premise-shapes.ttl`, and no rule that `shapes/` mirrors the module
tree** — every shapes file is merged into one graph and none carries `owl:imports`, so a
shape may name any module's terms and `treatment-shapes.ttl` already names `wf:forSymbol`
(`core/model.ttl`) and `wf:forConservative` (`core/units.ttl`). The mirror was never kept
in the first place: `observation-shapes.ttl` stands for `bridges/observation.ttl`, and nine
modules have no shapes file at all. The convention is now written down in `CLAUDE.md` so the
near-symmetry does not read as a rule.

**A separate node shape, not a fourth arm on `wf:StatedPerformanceShape`** — and on a
mechanical ground, not an aesthetic one. `support/negatives.py` pairs one fixture with one
*node shape*, matching on `sh:sourceShape`, so an arm added to a shape that already has a
fixture ships with the harness reporting it covered and no proof it fires. The same fact is
recorded in `CLAUDE.md`.

**The obligation attaches to publishing, not to the number.** Written universal, the shape
fired on six committed values, and the split was exact: all ten values inside a
`wf:FamilyDefaultSet` name a conservative, and all six inside a `wf:InstanceParameterSet`
(`examples/rationing.ttl`, `examples/priority.ttl`) name none. Those two examples contain the
string `Conservative` zero times — they allocate flow between two fixtures on one tank and
track a single unnamed component, and the numbers were chosen to be legible rather than to be
COD. So the shape reaches only values a `wf:FamilyDefaultSet` holds, the line
[[h12-what-a-parameter-value-is-worth]] already drew for provenance: a default is a claim
offered to every fixture of a kind, a binding is local.

Two constraints, not three. *Names neither* and *names both* transfer from the removal shape;
*states no scale* does not — a removal is a share or a log credit, a concentration is neither.
`wf:SRC_C_out` only: `wf:SRC_C_in` is what the flowsheet hands the fixture, and
`wf:standsAtWhenUnstated wf:SRC_C_in` makes a stated `C_in` default a different defect, of
which zero instances exist.

The guard stays a hand-kept symbol enumeration rather than a marker on the symbol or a walk
over substance-qualified units. Deriving it from the unit would sweep in `SRC_C_in` and every
other `GM-PER-M3` symbol; a marker would mint a term to hold what four symbols already say.

**`wf:StatedPerformanceShape` was left universal.** `wf:SEP_f`, `wf:RED_f` and
`wf:CAP_C_cap` appear nowhere outside `models/removal-defaults.ttl` and two violation
fixtures, so it has never met an instance-level removal — it is green by coverage, not by
design. Narrowing it now on a case that has never occurred would loosen a gate for free; the
first instance-level removal is the moment to decide, with a real example on the table.

One negative fixture (`tests/violations/StatedCompositionShape.ttl`) and `cq332`, the mirror
of `cq289`. Both arms mutation-verified in one batched run: stripping the conservative from
`wf:gw_cod` fired arm one and flipped `cq332`, adding a `wf:forParameter` beside the
conservative on `wf:gw_tn` fired arm two, each on its own node, and `cq285`, `cq286` and
`cq289` stayed green throughout. 332 CQs, 74 node shapes, 16 negative fixtures;
`test-cqs.sh` and `validate.sh` both green.
