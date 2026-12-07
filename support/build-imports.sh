#!/usr/bin/env bash
# Regenerates the vendored MIREOT extracts under ontology/imports/.
#
# PROV-O and FOAF are both out of the OWL 2 DL profile as published, so neither
# can be a direct owl:imports without breaking validate.sh. A STAR (SLME) extract
# of only the terms WaterFRAME actually uses *is* in profile — and it keeps the
# upstream labels and definitions instead of hand-typed stubs, which is the whole
# point: a hand-typed external IRI is how five nonexistent QUDT terms got in.
#
# Edit support/{prov,foaf}-terms.txt, re-run this, then re-run:
#   robot validate-profile --profile DL --input ontology/imports/<file>
# DL-cleanliness is a property of the signature you picked, not of the method.
set -euo pipefail

R="$(cd "$(dirname "$0")/.." && pwd)"
BASE="https://ugentbiomath.github.io/WaterFRAME/ontology/imports"

extract() {
  local name="$1" iri="$2"
  echo "extracting $name ..."
  robot extract --method STAR --input-iri "$iri" \
                --term-file "$R/support/$name-terms.txt" \
        annotate --ontology-iri "$BASE/$name-core.ttl" \
                 --output "$R/ontology/imports/$name-core.ttl"
  robot validate-profile --profile DL --input "$R/ontology/imports/$name-core.ttl"
}

extract prov http://www.w3.org/ns/prov-o#
extract foaf http://xmlns.com/foaf/0.1/

# OWL-Time's STAR module for an instant drags in its whole calendar machinery,
# so its two terms are taken MIREOT-style: the terms, their annotations and
# their class hierarchy up to time:TemporalEntity, and nothing else.
echo "extracting time ..."
robot extract --method MIREOT --input-iri http://www.w3.org/2006/time \
              --lower-terms "$R/support/time-terms.txt" \
              --upper-term http://www.w3.org/2006/time#TemporalEntity \
              --annotate-with-source false \
      annotate --ontology-iri "$BASE/time-core.ttl" \
               --output "$R/ontology/imports/time-core.ttl"
robot validate-profile --profile DL --input "$R/ontology/imports/time-core.ttl"
