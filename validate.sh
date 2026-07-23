#!/usr/bin/env bash
# WaterFRAME validation gate. Run before every merge / after every new import.
# Loads the root ontology (index.ttl) + its full import closure and runs a DL
# reasoner (HermiT). Exits non-zero if the ontology is inconsistent or any class
# is unsatisfiable — so it works as a CI gate.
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
