# Give both repos a CI gate, and stop the submodule drifting

- **type:** `wayfinder:task`
- **status:** closed
- **assignee:** claude (session)
- **blocked by:** —
- **map:** [[map]]

## Question

Neither repository has any CI. There is no `.github/workflows` in this repo and none in the
`UGentBiomath/WaterFRAME` superproject that carries this one as a submodule; the only
automation anywhere is a docs-generation hook. `validate.sh` and `test-cqs.sh` are gates only in
the sense that a person remembers to run them.

The superproject pins this repo at a commit, and that pin is already five commits behind. Once
[[w21-build-the-pipeline]] lands, pipeline code in the superproject reads a vocabulary defined in
the submodule, so a vocabulary change here can break code there — and with the pin stale, the
break surfaces whenever someone next bumps it rather than when it is made.

To settle:

- **Workflows for both repos.** This one runs `validate.sh` and `test-cqs.sh`. Both need ROBOT,
  Java and `uv`, and `validate.sh` fetches external imports over the network, which is a
  flakiness source worth deciding about — vendoring more, or caching.
- **Which commit the superproject tests against.** The usual discipline is the pin, for
  reproducibility. The failure actually worth catching is the ontology drifting out from under
  the pipeline, and testing the pin hides exactly that. A floating build against `newstart`
  catches it at the time the change is made; both can run.
- **Whether the pin bump becomes the checkpoint** that runs the pipeline gate, or whether that
  is automated separately.

## Resolution — 2026-09-02

Both repositories now have a GitHub Actions workflow, and the closure no longer
touches the network.

**The ontology's gate.** `.github/workflows/gates.yml` runs `validate.sh` and
`test-cqs.sh` on pushes to `main` and `newstart` and on every pull request:
Temurin 21, ROBOT pinned at `v1.9.10`, `uv` via `astral-sh/setup-uv`. About five
minutes — 51 s for the reasoner and the four profile checks, 4 min 13 s for the
competency questions plus the dimensional and continuity passes. The audit report
`test-cqs.sh` writes is gitignored, so it is kept as a build artifact rather than
read out of the log.

**The network was one import.** The flakiness the question worried about came
down to SOSA: BFO 2020 was already vendored and catalogued, and SOSA was the only
IRI in the closure still resolved over the wire, which is what made eighteen
profile checks in a row earn a 429 from w3.org. It is now vendored verbatim at
`ontology/imports/sosa.ttl` under its canonical IRI — the BFO pattern, not the
MIREOT-extract pattern, because SOSA is already OWL 2 DL clean — mapped in
`catalog-v001.xml` and recorded in `LICENSES.md` (W3C Software & Document /
OGC Software, redistributable with attribution). `bridges/observation.ttl` still
imports `<http://www.w3.org/ns/sosa/>`; no axiom changed. Verified offline:
`validate.sh` passes with the JVM pointed at a dead proxy, and the same proxy
refuses a live fetch of that IRI. Nothing in either gate reaches a host now, so
there is no caching decision left to make.

**Which commit the superproject tests against: both.** `pinned` checks out the
submodule at its recorded commit and blocks the merge — the reproducible build.
`floating` checks out `UGentBiomath/ontology@newstart` into `_ontology`, points
`WATERFRAME_ONTOLOGY` at it, and reports without blocking. The failure worth
catching is a vocabulary change the pipeline cannot read, and testing the pin is
exactly what hides it; blocking on it would let an ontology change in flight
red-light an unrelated pipeline pull request. JD's call.

**The pin bump is not the checkpoint.** The superproject is private, so the
ontology's own workflow cannot reach into it without a stored credential — which
means a vocabulary change landing here with no pipeline push alongside it has
nothing to trigger. `floating` therefore also runs on a nightly schedule. The
alarm is the floating job, not a bot that bumps the pin: drift surfaces within a
day, and a human bumps the pin when the pipeline is ready for it.

**Two things the suite needed said out loud.** A bare `pytest` in the superproject
collects `src/case_studies/`, which no longer imports — seventeen collection
errors before a single test runs. Both jobs scope to `tests/`. And every path the
tests read, including `data/bsm1/`, is taken relative to the ontology root the
`ontology` fixture and `scripts/bsm1_protocol` resolve from `WATERFRAME_ONTOLOGY`,
so the floating job needs no other change.

**The red test resolved itself mid-session.** The suite was failing on
`wf:MeanConcentration_X_P`, and JD's call was to `xfail` it with a pointer to
[[w39-the-last-sub-percent-of-tier-two]] so the gate would not be born red. w39
closed while this was being built and held the five settler-split indices to
Matlab at 0.5% instead of band membership, so the marker is unnecessary:
`tests/` is 46 green in 6 min 25 s.

**Left for the push.** Neither workflow has run yet. The ontology's fires as soon
as this branch is pushed. The superproject's cannot: `refactor-ontology`, which
carries the whole pipeline, exists only locally — `origin/main` there has no
pipeline and no submodule. The pin is three commits behind (`bd8360d`; the three
are wayfinder bookkeeping, this CI work and the SOSA vendoring, no vocabulary
among them) and was deliberately not bumped, because a pin pointing at an unpushed
commit is a build nobody else can reproduce. Push both branches, then bump.
