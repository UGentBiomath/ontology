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
# Local WaterFRAME module IRIs resolve offline via catalog-v001.xml; external
# ontologies (BFO, …) are fetched from their canonical hosts (needs internet the
# first time — OWLAPI caches them). To run fully offline, vendor snapshots into
# ontology/imports/ and add them to the catalog.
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
# Checked one closure at a time rather than module by module: every invocation
# refetches the external imports, and eighteen of them in a row earns an HTTP 429
# from w3.org. ontology/imports/ is excluded — vendored snapshots are not ours to
# repair, and the QUDT subset is out of profile but is loaded as test data by
# test-cqs.sh, never imported.
profile_failed=0
for f in "$O/index.ttl" "$O/bridges/sewernet.ttl" \
         "$O/examples/minimal-plant.ttl" "$O/examples/bsm1-plant.ttl"; do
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
