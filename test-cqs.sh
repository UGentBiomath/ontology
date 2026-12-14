#!/usr/bin/env bash
# WaterFRAME competency-question gate. Complements validate.sh:
#   validate.sh  — is the ontology logically sound?  (ROBOT + HermiT, OWL-DL)
#   test-cqs.sh  — does it answer its competency questions? (OWL-RL + SPARQL)
#
# The four passes below are independent, so they run concurrently and their
# reports are stitched back together in order. Materialised closures and the
# SHACL verdict are cached under .cache/ (see support/reason.py), so a run that
# changes only a competency question reuses both.
#
# Loads each module + its test ABox, materializes OWL-RL inferences, and runs
# the *.rq competency questions in ontology/tests/ against their inline
# `# expect:` assertions. Exits non-zero if any CQ fails — so it's a CI gate.
#
# The harness is vendored at support/audit.py (PEP 723 inline deps; uv runs it
# with no venv setup). See the `ontology` skill for the authoring method.
set -euo pipefail

R="$(cd "$(dirname "$0")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

{ uv run "$R/support/audit.py" \
  --ontology "$R/ontology/imports/bfo-core.ttl" \
             "$R/ontology/core/system.ttl" \
             "$R/ontology/core/units.ttl" \
             "$R/ontology/core/process.ttl" \
             "$R/ontology/core/model.ttl" \
             "$R/ontology/core/expression.ttl" \
             "$R/ontology/core/reaction.ttl" \
             "$R/ontology/core/time.ttl" \
             "$R/ontology/core/evaluation.ttl" \
             "$R/ontology/core/simulation.ttl" \
             "$R/ontology/core/study.ttl" \
             "$R/ontology/bridges/observation.ttl" \
             "$R/ontology/bridges/provenance.ttl" \
             "$R/ontology/bridges/sensing.ttl" \
             "$R/ontology/imports/prov-core.ttl" \
             "$R/ontology/imports/foaf-core.ttl" \
             "$R/ontology/imports/time-core.ttl" \
             "$R/ontology/domain/sewer.ttl" \
             "$R/ontology/domain/treatment.ttl" \
             "$R/ontology/domain/qualities.ttl" \
             "$R/ontology/domain/compliance.ttl" \
             "$R/ontology/domain/flowsheet.ttl" \
             "$R/ontology/domain/control.ttl" \
             "$R/ontology/domain/performance.ttl" \
             "$R/ontology/models/asm1.ttl" \
             "$R/ontology/models/cstr.ttl" \
             "$R/ontology/models/two-film.ttl" \
             "$R/ontology/models/takacs1991.ttl" \
             "$R/ontology/models/pi-controller.ttl" \
             "$R/ontology/models/instrument-dynamics.ttl" \
             "$R/ontology/models/tanks-in-series.ttl" \
             "$R/ontology/models/point-settler.ttl" \
             "$R/ontology/models/otterpohl-freund1992.ttl" \
             "$R/ontology/models/mannina-uf2025.ttl" \
             "$R/ontology/models/removal-defaults.ttl" \
             "$R/ontology/domain/cost.ttl" \
             "$R/ontology/models/cost-forms.ttl" \
             "$R/ontology/models/cost-gillot-1999.ttl" \
             "$R/ontology/models/cost-capdet-1982.ttl" \
             "$R/ontology/models/cost-household-network.ttl" \
             "$R/ontology/domain/premise.ttl" \
             "$R/ontology/models/fixture-defaults.ttl" \
             "$R/ontology/domain/place.ttl" \
             "$R/ontology/imports/probonto-subset.ttl" \
             "$R/ontology/domain/stock.ttl" \
             "$R/ontology/models/surface-runoff.ttl" \
             "$R/ontology/models/level-switch.ttl" \
             "$R/ontology/models/power-draw.ttl" \
             "$R/ontology/models/household-to-asm1.ttl" \
             "$R/ontology/models/overflow-chamber.ttl" \
             "$R/ontology/models/rwqm1.ttl" \
             "$R/ontology/models/asm1-to-rwqm1.ttl" \
             "$R/ontology/library/river-segment.ttl" \
             "$R/ontology/library/neighbourhood.ttl" \
             "$R/ontology/depiction.ttl" \
  --data     "$R/ontology/tests/instances.ttl" \
             "$R/ontology/tests/instances_process.ttl" \
             "$R/ontology/tests/instances_observation.ttl" \
             "$R/ontology/tests/instances_provenance.ttl" \
             "$R/ontology/tests/instances_sensing.ttl" \
             "$R/ontology/tests/instances_sewer.ttl" \
             "$R/ontology/tests/instances_model.ttl" \
             "$R/ontology/tests/instances_time.ttl" \
             "$R/ontology/tests/instances_simulation.ttl" \
             "$R/ontology/tests/instances_study.ttl" \
             "$R/ontology/tests/instances_reference_bound.ttl" \
             "$R/ontology/tests/instances_evaluation.ttl" \
             "$R/ontology/tests/instances_treatment.ttl" \
             "$R/ontology/tests/instances_units.ttl" \
             "$R/ontology/tests/instances_qualities.ttl" \
             "$R/ontology/tests/instances_compliance.ttl" \
             "$R/ontology/tests/instances_control.ttl" \
             "$R/ontology/tests/instances_binding.ttl" \
             "$R/ontology/tests/instances_storage.ttl" \
             "$R/ontology/tests/instances_premise.ttl" \
             "$R/ontology/tests/instances_place.ttl" \
             "$R/ontology/tests/instances_stock.ttl" \
             "$R/ontology/tests/instances_cost.ttl" \
             "$R/ontology/tests/instances_library.ttl" \
             "$R/ontology/examples/minimal-plant.ttl" \
             "$R/ontology/examples/tank.ttl" \
             "$R/ontology/examples/priority.ttl" \
             "$R/ontology/examples/rationing.ttl" \
             "$R/ontology/examples/level-switch.ttl" \
             "$R/ontology/examples/household.ttl" \
             "$R/ontology/examples/conventional-premise.ttl" \
             "$R/ontology/examples/bsm1-plant.ttl" \
             "$R/ontology/examples/bsm1-benchmark.ttl" \
             "$R/ontology/examples/bsm1-initial-state.ttl" \
             "$R/ontology/examples/candidate-b.ttl" \
             "$R/ontology/examples/bsm1-inlet-fractionation.ttl" \
             "$R/ontology/examples/urban-demo-prices.ttl" \
             "$R/ontology/imports/qudt-units-subset.ttl" \
  --queries  "$R/ontology/tests/" \
  --shapes   "$R/ontology/shapes/model-shapes.ttl" \
             "$R/ontology/shapes/expression-shapes.ttl" \
             "$R/ontology/shapes/reaction-shapes.ttl" \
             "$R/ontology/shapes/observation-shapes.ttl" \
             "$R/ontology/shapes/treatment-shapes.ttl" \
             "$R/ontology/shapes/units-shapes.ttl" \
             "$R/ontology/shapes/compliance-shapes.ttl" \
             "$R/ontology/shapes/time-shapes.ttl" \
             "$R/ontology/shapes/simulation-shapes.ttl" \
             "$R/ontology/shapes/flowsheet-shapes.ttl" \
             "$R/ontology/shapes/control-shapes.ttl" \
             "$R/ontology/shapes/process-shapes.ttl" \
             "$R/ontology/shapes/study-shapes.ttl" \
             "$R/ontology/shapes/premise-shapes.ttl" \
             "$R/ontology/shapes/place-shapes.ttl" \
             "$R/ontology/shapes/stock-shapes.ttl" \
             "$R/ontology/shapes/cost-shapes.ttl" \
  > "$TMP/1-audit.md"; } & p1=$!

# Candidate flowsheets are loaded one world per invocation, never two at once:
# they share the flat wf: namespace and are kept apart by document and prefix
# alone. The candidate above is the one the study competency questions are
# written against; its sibling carries no CQs of its own and is checked for
# consistency by validate.sh.

# Dimensional soundness is arithmetic over dimension and substance exponents,
# not entailment and not a shape, so it runs as its own pass over the same
# graph. The shapes above check the structure it depends on.
{ uv run "$R/support/dimcheck.py" \
  "$R/ontology/core/units.ttl" \
  "$R/ontology/core/expression.ttl" \
  "$R/ontology/core/evaluation.ttl" \
  "$R/ontology/imports/qudt-units-subset.ttl" \
  "$R/ontology/models/asm1.ttl" \
  "$R/ontology/models/cstr.ttl" \
  "$R/ontology/models/two-film.ttl" \
  "$R/ontology/models/takacs1991.ttl" \
  "$R/ontology/models/pi-controller.ttl" \
  "$R/ontology/models/instrument-dynamics.ttl" \
  "$R/ontology/models/tanks-in-series.ttl" \
  "$R/ontology/models/point-settler.ttl" \
  "$R/ontology/models/otterpohl-freund1992.ttl" \
  "$R/ontology/models/mannina-uf2025.ttl" \
  "$R/ontology/models/level-switch.ttl" \
  "$R/ontology/models/power-draw.ttl" \
  "$R/ontology/models/household-to-asm1.ttl" \
  "$R/ontology/models/rwqm1.ttl" \
  "$R/ontology/models/asm1-to-rwqm1.ttl" \
  "$R/ontology/domain/flowsheet.ttl" \
  "$R/ontology/domain/premise.ttl" \
  "$R/ontology/domain/place.ttl" \
  "$R/ontology/domain/stock.ttl" \
  "$R/ontology/models/surface-runoff.ttl" \
  "$R/ontology/tests/instances_model.ttl" \
  "$R/ontology/tests/instances_control.ttl" \
  "$R/ontology/examples/minimal-plant.ttl" \
  "$R/ontology/examples/level-switch.ttl" \
  "$R/ontology/examples/household.ttl" \
  "$R/ontology/examples/conventional-premise.ttl" \
  "$R/ontology/examples/bsm1-plant.ttl" \
  "$R/ontology/examples/bsm1-benchmark.ttl" \
  "$R/ontology/examples/river-segment.ttl" \
  "$R/ontology/examples/river-inflows.ttl" \
  "$R/ontology/domain/performance.ttl" \
  "$R/ontology/models/cost-forms.ttl" \
  "$R/ontology/tests/instances_evaluation.ttl" \
  > "$TMP/2-dimcheck.md"; } & p2=$!

# Continuity is arithmetic over evaluated expressions — a cell is -1/Y_H, not a
# number — so it is neither entailment nor a shape either. Same pass structure
# as the dimensional check above.
{ uv run "$R/support/continuity.py" \
  "$R/ontology/core/model.ttl" \
  "$R/ontology/core/reaction.ttl" \
  "$R/ontology/models/asm1.ttl" \
  "$R/ontology/models/two-film.ttl" \
  "$R/ontology/models/rwqm1.ttl" \
  "$R/ontology/models/asm1-to-rwqm1.ttl" \
  "$R/ontology/models/cstr.ttl" \
  "$R/ontology/examples/river-segment.ttl" \
  "$R/ontology/examples/river-inflows.ttl" \
  "$R/ontology/tests/instances_model.ttl" \
  "$R/ontology/examples/minimal-plant.ttl" \
  "$R/ontology/examples/bsm1-plant.ttl" \
  > "$TMP/3-continuity.md"; } & p3=$!

# Nothing above proves a shape still *rejects* what it claims to: the graph the
# harness validates has to conform, so no committed ABox can trip one. This pass
# runs the mirror image — one fixture per shape, built to violate it, checked to
# see the shape fire. See support/negatives.py.
{ uv run "$R/support/negatives.py" \
  --ontology "$R/ontology/imports/bfo-core.ttl" \
             "$R/ontology/core/system.ttl" \
             "$R/ontology/core/units.ttl" \
             "$R/ontology/core/process.ttl" \
             "$R/ontology/core/model.ttl" \
             "$R/ontology/core/expression.ttl" \
             "$R/ontology/core/reaction.ttl" \
             "$R/ontology/core/time.ttl" \
             "$R/ontology/core/evaluation.ttl" \
             "$R/ontology/core/simulation.ttl" \
             "$R/ontology/core/study.ttl" \
             "$R/ontology/bridges/observation.ttl" \
             "$R/ontology/bridges/provenance.ttl" \
             "$R/ontology/bridges/sensing.ttl" \
             "$R/ontology/imports/prov-core.ttl" \
             "$R/ontology/imports/foaf-core.ttl" \
             "$R/ontology/imports/time-core.ttl" \
             "$R/ontology/imports/qudt-units-subset.ttl" \
             "$R/ontology/domain/sewer.ttl" \
             "$R/ontology/domain/treatment.ttl" \
             "$R/ontology/domain/qualities.ttl" \
             "$R/ontology/domain/compliance.ttl" \
             "$R/ontology/domain/flowsheet.ttl" \
             "$R/ontology/domain/control.ttl" \
             "$R/ontology/domain/performance.ttl" \
             "$R/ontology/models/asm1.ttl" \
             "$R/ontology/models/cstr.ttl" \
             "$R/ontology/models/two-film.ttl" \
             "$R/ontology/models/takacs1991.ttl" \
             "$R/ontology/models/pi-controller.ttl" \
             "$R/ontology/models/instrument-dynamics.ttl" \
             "$R/ontology/models/tanks-in-series.ttl" \
             "$R/ontology/models/point-settler.ttl" \
             "$R/ontology/models/otterpohl-freund1992.ttl" \
             "$R/ontology/models/mannina-uf2025.ttl" \
             "$R/ontology/models/removal-defaults.ttl" \
             "$R/ontology/domain/cost.ttl" \
             "$R/ontology/models/cost-forms.ttl" \
             "$R/ontology/models/cost-gillot-1999.ttl" \
             "$R/ontology/models/cost-capdet-1982.ttl" \
             "$R/ontology/models/cost-household-network.ttl" \
             "$R/ontology/domain/premise.ttl" \
             "$R/ontology/models/fixture-defaults.ttl" \
             "$R/ontology/domain/place.ttl" \
             "$R/ontology/imports/probonto-subset.ttl" \
             "$R/ontology/domain/stock.ttl" \
             "$R/ontology/models/surface-runoff.ttl" \
             "$R/ontology/models/level-switch.ttl" \
             "$R/ontology/models/power-draw.ttl" \
             "$R/ontology/models/household-to-asm1.ttl" \
             "$R/ontology/models/rwqm1.ttl" \
             "$R/ontology/models/asm1-to-rwqm1.ttl" \
  --shapes   "$R/ontology/shapes/"*.ttl \
  --violations "$R/ontology/tests/violations/" --enforce-pairing \
  > "$TMP/4-negatives.md"; } & p4=$!

# `wait` on each pid rather than bare `wait`, so one failed pass fails the gate
# instead of being masked by the last one to finish.
failed=0
for pid in $p1 $p2 $p3 $p4; do wait "$pid" || failed=1; done
cat "$TMP"/[1-4]-*.md | tee "$R/ontology/tests/audit-report.md"
[ "$failed" = 0 ] || { echo "FAIL: see the report above." >&2; exit 1; }

echo "OK: all competency questions passed (see ontology/tests/audit-report.md)."
