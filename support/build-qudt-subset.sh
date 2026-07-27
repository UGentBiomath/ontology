#!/usr/bin/env bash
# Regenerates ontology/imports/qudt-units-subset.ttl from the live QUDT vocabularies.
#
# Why a subset and not owl:imports: the QUDT *schema* does not parse cleanly into
# OWL 2 DL (undeclared classes, reserved-vocabulary annotation IRIs), so importing
# it would take the whole closure out of profile and break validate.sh. And there
# is nothing for a DL reasoner to do here anyway — conversion in QUDT is a decimal
# literal on a datatype property, i.e. arithmetic. So the subset is loaded as
# test-cqs.sh *data*, never as an owl:imports. See LICENSES.md for attribution.
#
# Run after editing the VALUES block in support/qudt-subset.rq. Needs curl + robot.
set -euo pipefail

R="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$R/ontology/imports/qudt-units-subset.ttl"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

for v in unit quantitykind; do
  echo "fetching qudt vocab/$v ..."
  curl -sSLf -H "Accept: text/turtle" -o "$tmp/$v.ttl" "https://qudt.org/vocab/$v/"
done

# ROBOT reads these through the OWLAPI, which logs a wall of "Entity not properly
# recognized" against the QUDT schema — the same non-DL-ness that keeps QUDT out
# of the import closure. It does not affect the CONSTRUCT, so the log is only
# surfaced when the command actually fails.
robot merge --input "$tmp/unit.ttl" --input "$tmp/quantitykind.ttl" \
      query --query "$R/support/qudt-subset.rq" "$OUT" 2> "$tmp/robot.log" \
  || { cat "$tmp/robot.log" >&2; exit 1; }

echo "wrote $OUT ($(wc -l < "$OUT") lines)"
