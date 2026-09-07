#!/usr/bin/env bash
# WaterFRAME validation gate. Run before every merge / after every new import.
# Two checks, both blocking:
#   1. Consistency — loads index.ttl + its full import closure and runs a DL
#      reasoner (HermiT). Fails if the ontology is inconsistent or any class is
#      unsatisfiable.
#   2. OWL 2 DL profile conformance — fails if any module uses an entity its own
#      imports closure does not declare. A reasoner does not object to this, so
#      the two checks are independent: an ontology can be consistent and out of
#      profile at the same time.
#
# The whole import closure resolves offline through catalog-v001.xml: WaterFRAME
# module IRIs map to files in this checkout, and the two external ontologies the
# closure needs — BFO 2020 and SOSA — are vendored under ontology/imports/ and
# mapped to their canonical IRIs. No step of this script touches the network.
set -euo pipefail

O="$(cd "$(dirname "$0")/ontology" && pwd)"

OUT="$(mktemp -d)/wf-reasoned.ttl"
trap 'rm -rf "$(dirname "$OUT")"' EXIT

robot reason \
  --reasoner hermit \
  --catalog "$O/catalog-v001.xml" \
  --input "$O/index.ttl" \
  --output "$OUT"

echo "OK: WaterFRAME is consistent and all classes are satisfiable."

# Candidate flowsheets are outside index.ttl and each gets its own invocation.
# They share the flat wf: namespace and are kept apart by document and prefix,
# so two of them in one closure would be one plant with two of everything —
# consistent, and not what either document says. One world at a time is the
# whole isolation mechanism, and this loop is where it is enforced.
for c in "$O"/examples/candidate-*.ttl; do
  robot reason \
    --reasoner hermit \
    --catalog "$O/catalog-v001.xml" \
    --input "$c" \
    --output "$OUT"
  echo "OK: ${c#"$O"/} is consistent on its own."
done

# Profile conformance is judged per declaring module, not against the merged
# closure: an axiom in core/units.ttl is checked against what core/units.ttl
# itself imports, so a term another module declares does not count. One check on
# index.ttl therefore covers every module it imports, each at its own
# granularity — a violation is reported against the module that declares it.
#
# What index.ttl does not import needs its own invocation: bridges/sewernet.ttl,
# imported by nothing (deliberately — see its header), and the two worked
# examples, which import the ontology rather than being part of it. Any future
# crosswalk that index.ttl does not import belongs on this list too.
#
# ontology/imports/ is excluded — vendored snapshots are not ours to repair, and
# the QUDT subset is out of profile but is loaded as test data by test-cqs.sh,
# never imported.
profile_failed=0
for f in "$O/index.ttl" "$O/bridges/sewernet.ttl" \
         "$O/examples/minimal-plant.ttl" "$O/examples/bsm1-plant.ttl" \
         "$O/examples/tank.ttl" "$O/examples/priority.ttl" \
         "$O/examples/rationing.ttl" \
         "$O/examples/candidate-a.ttl" "$O/examples/candidate-b.ttl"; do
  # ROBOT exits non-zero on a violation, so the `|| true` keeps `set -e` from
  # killing the run before the report is read. Failure is matched on "NOT in
  # profile" — the success string contains "in profile" as a substring.
  report="$(robot validate-profile --profile DL --catalog "$O/catalog-v001.xml" --input "$f" 2>/dev/null || true)"
  if grep -q "NOT in profile" <<<"$report"; then
    echo "PROFILE VIOLATION in ${f#"$O"/}:" >&2
    grep -v "^OWL 2 DL Profile Report" <<<"$report" | grep -v '^$' | head -10 >&2
    profile_failed=1
  fi
done
[ "$profile_failed" = 0 ] || { echo "FAIL: not in the OWL 2 DL profile." >&2; exit 1; }

echo "OK: every module is in the OWL 2 DL profile."
