# Licenses & attribution

WaterFRAME's own axioms and modules are released under **CC-BY 4.0**
(© Therrien, Daneshgar, Latinis, Torfs — UGent BIOMATH).

WaterFRAME reuses external ontologies. This file records the license and
required attribution for each **imported or vendored** source, so downstream
users inherit a clear provenance chain. License facts were verified by
dereferencing on 2026-07-23 (see `docs/imports_summary.md`).

Rule of thumb: **CC-BY / ETSI sources require attribution and must appear
below before we import them.** "unknown — verify" sources are a hard gate — no
verified license, no import.

## Currently imported (in `ontology/`)

| Source | Module using it | License | Attribution / notes |
|--------|-----------------|---------|---------------------|
| **BFO 2020** (Basic Formal Ontology) | `core/system.ttl` (upper ontology) | CC-BY 4.0 | Smith et al. — `http://purl.obolibrary.org/obo/bfo.owl` |

## Attribution-required sources planned for import (CC-BY / ETSI)

Add the row's attribution to any published artifact that includes the source.

| Source | License | Namespace | Where |
|--------|---------|-----------|-------|
| **QUDT** | CC-BY 4.0 | `http://qudt.org/schema/qudt/` | Phase 1 — units |
| **GeoNames** ontology | CC-BY 3.0 | `https://www.geonames.org/ontology#` | Phase 4 — jurisdictions |
| **WHOW-KG** | CC-BY 4.0 | `https://w3id.org/whow/` | Phase 3 — hydrography / water quality fallback |
| **SewerNet** v1.1 | CC-BY 4.0 | `http://sewernet.hsm.umontpellier.fr/SewerNet#` | Phase 3 — sewer networks (DOLCE-aligned; needs BFO bridge) |
| **SAREF4WATR** | ETSI Software License | `https://saref.etsi.org/saref4watr/` | Phase 3 — devices/networks (**gate: read ETSI terms first**) |

## Permissive / open (attribution light or none)

| Source | License | Namespace |
|--------|---------|-----------|
| FOAF | CC-BY 1.0 | `http://xmlns.com/foaf/0.1/` |
| SOSA/SSN | W3C Software & Document License | `http://www.w3.org/ns/sosa/`, `.../ssn/` |
| PROV-O | W3C | `http://www.w3.org/ns/prov#` |
| OWL-Time | W3C | `http://www.w3.org/2006/time#` |
| GeoSPARQL | OGC (open) | `http://www.opengis.net/ont/geosparql#` |
| ENVO | CC0 (public domain) | `http://purl.obolibrary.org/obo/envo.owl` |
| OntoAgent / OntoDerivation / OntoKin | MIT (The World Avatar) | `https://www.theworldavatar.com/kg/…` |

## Blocked — do NOT import

| Source | Reason |
|--------|--------|
| **WaWO+** | Restricted/proprietary — design reference only, not importable |
| InWaterSense, WISDOM, WRC, Preisig, OntoAqua, OntoCAPE, OM, … | License "unknown — verify" — must confirm a license before any import (Phase 3 gate) |
