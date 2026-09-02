# Give both repos a CI gate, and stop the submodule drifting

- **type:** `wayfinder:task`
- **status:** open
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
