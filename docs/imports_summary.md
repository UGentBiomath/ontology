# Imports summary

This table shows the main themes included in the scope of WaterFRAME. For some, the semantic vocabulary is imported from well-established external ontologies. For others, WaterFRAME contributes fresh axioms and vocabularies.

**Status legend** (how far along we are in attaching/integrating the topic into the *current* `ontology/` on the `newstart` branch):

- 🟢 **Integrated** — present in current `ontology/`, aligned to BFO
- 🟡 **Drafted** — built in `drafts/ontology-draft-1` or `-2`; needs porting/re-alignment
- 🔵 **Evaluated** — candidate ontology downloaded & analyzed under `drafts/research/`; import/adapt decision pending
- ⚪ **Scoped** — candidate identified, no work done yet

**IRI column:** ✓ = namespace dereferences online; ⚠️ = not reliably available online (file-only distribution, offline host, TLS failure, or paper-only — sourcing risk before import). **License** flags inclusion blockers; "unknown — verify" means license was not confirmed and must be checked before any import.

**Live-fetch verification (2026-07-23):** IRIs/licenses below checked by dereferencing. Confirmed ✓: FOAF, SOSA/SSN, PROV-O, GeoSPARQL (303→OGC), QUDT (CC-BY 4.0), ENVO (CC0), WHOW (w3id), GeoNames, SAREF4WATR. Corrected: **SAREF4WATR license = ETSI Software License** (not BSD); **GeoNames = CC-BY 3.0**. Confirmed ⚠️ (do not assume a loadable URL): OntoCAPE (dead/cert), OntoAgent + InWaterSense (HTTP 403), OM (TLS cert invalid on fetch), HY_Features (only a 303 stub on the OGC def server — needs content negotiation, no plain OWL file).

| Topic | Water? | Modelling? | Observations? | Candidate ontology / source | License | IRI / namespace | Import, adapt or create | Status |
|-------|--------|-----------|---------------|-----------------------------|---------|-----------------|-------------------------|--------|
| People | Weak | Weak | Medium | **FOAF** (`foaf:Agent/Person`) | CC-BY 1.0 (open) | `http://xmlns.com/foaf/0.1/` ✓ | import | ⚪ Scoped |
| Geographic features | Medium | Medium | Medium | **W3C Geo** (WGS84 lat/long); GeoSPARQL if geometry needed | W3C Document License / OGC (open) | `http://www.w3.org/2003/01/geo/wgs84_pos#` ✓ · GeoSPARQL `http://www.opengis.net/ont/geosparql#` ✓ | import | ⚪ Scoped |
| Hydrography | Strong | Medium | Medium | **OGC HY_Features** (primary); **WHOW-KG** `hydrography.ttl`, **ENVO** as fallbacks | OGC open · WHOW CC-BY 4.0 · ENVO CC0 | HY_Features `http://www.opengis.net/def/appschema/hy_features/hyf/` — registered on OGC def server (303, content-negotiated) ⚠️ · WHOW `https://w3id.org/whow/` ✓ · ENVO `http://purl.obolibrary.org/obo/envo.owl` ✓ | import | 🟡 Drafted — water bodies in draft-1 `material_entities.ttl`; HY_Features itself not yet resolved |
| Jurisdictions (city, province, …) | Medium | Weak | Weak | **GeoNames** ontology / admin-boundary vocab (W3C Geo insufficient) | CC-BY 3.0 | `https://www.geonames.org/ontology#` ✓ | import | ⚪ Scoped |
| Wastewater treatment plants | Strong | Medium | Medium | **WaWO+** (license-blocked, reference only), **SAREF4WATR** for equipment; custom facility taxonomy | WaWO+ restricted/proprietary · SAREF4WATR ETSI Software License | WaWO+ ⚠️ (not public) · SAREF4WATR `https://saref.etsi.org/saref4watr/` ✓ | create (adapt SAREF for devices) | 🟡 Drafted — treatment plants/units in draft-1 `material_entities.ttl` |
| Drinking water plants | Strong | Medium | Medium | Same as WWTP (custom facility taxonomy; SAREF4WATR devices) | SAREF4WATR ETSI Software License | `https://saref.etsi.org/saref4watr/` ✓ | create | 🟡 Drafted — draft-1 `material_entities.ttl` |
| Sewer networks | Strong | Medium | Medium | **SewerNet** (sewer/stormwater structure & elements, v1.1) primary; **SAREF4WATR** for devices | SewerNet CC-BY 4.0 · SAREF4WATR ETSI Software License | SewerNet `http://sewernet.hsm.umontpellier.fr/SewerNet#` ✓ (HTTP only — HTTPS cert mismatch) · SAREF4WATR `https://saref.etsi.org/saref4watr/` ✓ | import / adapt — ⚠️ **DOLCE-aligned, not BFO** (needs foundational bridge) | 🔵 Evaluated — OWL located & downloaded (v1.1, Haydar/Chahinian/Keet) |
| Water distribution networks | Strong | Medium | Medium | **SAREF4WATR** (valve/pump/pipe); WISDOM, Water-Supply Ontology as references | SAREF4WATR ETSI Software License · WISDOM unknown — verify | SAREF4WATR `https://saref.etsi.org/saref4watr/` ✓ · WISDOM ⚠️ (no public namespace) | adapt | 🔵 Evaluated — SAREF4WATR downloaded & analyzed in `drafts/research/ontologies/SAREF4WATER` |
| Urban drainage / blue-green infrastructure | Strong | Medium | Medium | No strong reusable candidate; Urban Hydrological Simulation Ontology Library as reference | n/a (native) | — (WaterFRAME native) | create | ⚪ Scoped |
| Systems composition & systems analysis | Weak | Strong | Weak | — (WaterFRAME native, BFO-grounded) | WaterFRAME (own) | `https://ugentbiomath.github.io/WaterFRAME#` ✓ | create module | 🟢 Integrated — `ontology/core/system.ttl`, BFO-aligned |
| Mathematical models | Weak | Strong | Medium | **OntoCAPE** (meta-model / mathematical-model layer) | free for research (no OSI license stated) — verify | `http://www.owl-ontologies.com/OntoCAPE/` ⚠️ (file-distributed, not dereferenceable) | import / adapt | 🔵 Evaluated — full analysis in `drafts/research/ontologies/ontoCAPE`; stubbed in draft-2 |
| Simulation | Weak | Strong | Medium | — (WaterFRAME native) | WaterFRAME (own) | `https://ugentbiomath.github.io/WaterFRAME#` ✓ | create module | 🟡 Drafted — started in draft-2 |
| Control | Weak | Strong | Medium | — (no import found; created, not imported) | WaterFRAME (own) | `https://ugentbiomath.github.io/WaterFRAME#` ✓ | create module | 🟡 Drafted — draft-1 `modules/control.ttl` (custom, not an external import) |
| Observations | Weak | Medium | Strong | **SOSA/SSN** (W3C) | W3C Software & Document License (open) | `http://www.w3.org/ns/sosa/` ✓ · `http://www.w3.org/ns/ssn/` ✓ | import | 🔵 Evaluated — downloaded & tested; bridge in draft-1 `bridges/sosa_alignment.ttl` |
| Factuality (actual, hypothetical) | Weak | Medium | Medium | **BFO** has no factuality primitive; **TWA parallel-worlds** is infrastructural (named graphs + scenario-agent proxy), *not* a reusable vocabulary → WaterFRAME scenario/modal module | WaterFRAME (own) · BFO CC-BY 4.0 | BFO `http://purl.obolibrary.org/obo/bfo.owl` ✓ · TWA scenario = URL context, no OWL class | create module | 🟡 Drafted — draft-1 `modules/scenarios.ttl` |
| Provenance | Weak | Medium | Strong | **PROV-O**; OntoDerivation (Cambridge CARES) as reference for derivation chains | PROV-O W3C (open) · OntoDerivation MIT | PROV-O `http://www.w3.org/ns/prov#` ✓ · OntoDerivation `https://www.theworldavatar.com/kg/ontoderivation/` ⚠️ (resolvability varies) | import | 🟡 Drafted — draft-1 `modules/derivation.ttl` / `information.ttl` |
| Water demand and supply | Strong | Strong | Medium | **SAREF4WATR** (partial); custom usage/demand taxonomy | SAREF4WATR ETSI Software License | `https://saref.etsi.org/saref4watr/` ✓ | create (adapt SAREF) | 🟡 Drafted — water-usage classes in draft-1 |
| Water quality | Strong | Strong | Strong | **WaWO+** (license-blocked → reference only), **InWaterSense** (pollutants/regulations), **WHOW-KG** water-indicator | WaWO+ restricted · InWaterSense unknown — verify · WHOW CC-BY 4.0 | WaWO+ ⚠️ · InWaterSense `http://inwatersense.uni-pr.edu/ontologies/` ⚠️ (academic host) · WHOW `https://w3id.org/whow/` ✓ | create | 🟡 Drafted — draft-1 `modules/qualities.ttl`; InWaterSense evaluated |
| Units of measure | Weak | Medium | Strong | **QUDT** | CC-BY 4.0 | `http://qudt.org/schema/qudt/` ✓ · units `http://qudt.org/vocab/unit/` ✓ | import | 🔵 Evaluated — `qudt-units.ttl` downloaded & tested; bridge in draft-1 `bridges/qudt_alignment.ttl` |
| Software and Agents | Weak | Strong | Medium | **OntoAgent** (Cambridge CARES TWA) | MIT (TheWorldAvatar) | `https://www.theworldavatar.com/kg/ontoagent/` ⚠️ (resolvability varies; GitHub source authoritative) | import / adapt | 🔵 Evaluated — extensive analysis in `drafts/research/ontologies/OntoAgent`; draft-1 `agents.ttl` + `capabilities.ttl` |
| Legislation, permits, limits | Medium | Medium | Medium | No adequate existing ontology (per legislation analysis); **InWaterSense** regulations as reference | InWaterSense unknown — verify · else native | InWaterSense `http://inwatersense.uni-pr.edu/ontologies/` ⚠️ | create | 🟡 Drafted — draft-1 `modules/compliance.ttl`; analysis in `research/ontologies/water_legislation_analysis.md` |

## Notes on candidate resolution

Full resolution tracking for ~55 surveyed ontologies lives in `drafts/research/notes/ontology_resolution_tracking.csv`. Key outcomes:

- **Downloaded & evaluated** (in `drafts/research/ontologies/`): SOSA/SSN, QUDT, SAREF4WATR, OntoCAPE, WaWO+, InWaterSense, OntoAgent, ENVO, plus WHOW-KG (`drafts/research/whokg/`).
- **License-blocked**: WaWO+ — usable only as a design reference, not importable.
- **Unresolved / not located as loadable OWL**: HY_Features (only an OGC def-server 303 stub), HyFO, WER, several wastewater-specific ontologies (ViWaT, OntoWEDSS) — need manual sourcing or custom modelling.
- **SewerNet** — *now located*: loadable OWL at `http://sewernet.hsm.umontpellier.fr/SewerNet.owl` (plain HTTP only; HTTPS cert is for a different host). CC-BY 4.0, v1.1, DOLCE-Lite-aligned, imports OWL-Time, conforms to INSPIRE + RAEPA. Downstream cost: it's DOLCE-based, so reuse needs a DOLCE↔BFO alignment rather than a direct import.
- **Factuality / scenarios — checked The World Avatar (2026-07-23):** TWA handles hypothetical/what-if via a *Parallel World Framework* ([Data-Centric Engineering 2020](https://www.cambridge.org/core/journals/data-centric-engineering/article/parallel-world-framework-for-scenario-analysis-in-knowledge-graphs/DD0F7F959AFE921A41A6F2F26E94A696)) — scenarios are **named-graph containers** at `.../jps/scenario/<name>`, separated by a scenario-agent proxy with copy-on-write, *not* OWL classes. Nothing importable for the factuality primitive; keep it as a WaterFRAME `create` module. The named-graph-per-scenario pattern is worth reusing at the **data/deployment layer** if runtime what-if is needed later.
- **Everything except the System module is currently in `drafts/`, not yet ported into the active `ontology/` on this branch.**

## Additional candidates surfaced from the Zotero library

Semantic search of the Zotero library surfaced candidates **not in `ontology_resolution_tracking.csv`** — worth evaluating:

| Candidate | Theme(s) it covers | Why it's interesting | License | IRI / namespace | New? |
|-----------|--------------------|--------------------------|---------|-----------------|------|
| **Water Resources Component ontology (WRC)** — Elag & Goodall 2013 | Mathematical models · Simulation · Systems | OWL ontology purpose-built for *component-based water-resource models* and their capabilities/coupling — directly on-target for the modelling axis, lighter than OntoCAPE | unknown — verify | ⚠️ paper-only; no published resolvable namespace | ✅ new |
| **Ontology-Based Process Modelling** — Preisig 2021 | Systems · Simulation · Math models | Topology + basic-entity + balance-equation approach ("model-granules"), digital-twin oriented — an alternative/companion to OntoCAPE for equation-based system modelling | unknown — verify | ⚠️ paper-only | ✅ new |
| **OM — Ontology of units of Measure** — Rijgersberg et al. | Units of measure | Mature alternative to **QUDT**; notably it's what WHOW-KG uses. Compare before locking in QUDT | CC-BY 4.0 | `http://www.ontology-of-units-of-measure.org/resource/om-2/` ⚠️ (host TLS cert fails on fetch) | ✅ new |
| **OntoAqua** — Koufakis et al. 2021 | Water distribution · Water quality · Monitoring | Water safety/security context ontology that *reuses SAREF4WATER* + ISO 15975 — a worked example of the SAREF-adapt path | unknown — verify | ⚠️ paper-only | ✅ new |
| **Water Resource Monitoring Ontology** — Ospan et al. 2023 | Observations · Water quality | Integrates SSN + OWL-Time + socio-economic module; recent | unknown — verify | ⚠️ paper-only | ✅ new |
| **Decentralized water management WSN framework** — Katsiri & Makropoulos 2016 | Water distribution · Monitoring | Dual-layer ontology for WSN-based decentralized water management | unknown — verify | ⚠️ paper-only | ✅ new |
| **OntoKin** — Farazi et al. 2020 (Cambridge CARES) | (Treatment) process kinetics | Reaction-mechanism ontology; relevant if biokinetic/reaction models need semantic capture. Same TWA ecosystem as OntoAgent | MIT (TheWorldAvatar) | `https://www.theworldavatar.com/kg/ontokin/` ⚠️ (GitHub source authoritative) | ✅ new |
| **J-Park Simulator (JPS)** — Eibeck et al. 2019 / Zhou et al. 2017 | Simulation · Agents (ecosystem) | The platform that ties **OntoAgent + OntoDerivation + OntoCAPE** together via a cross-domain KG — reference architecture for our agent/simulation/provenance stack | MIT (TheWorldAvatar) | n/a (platform, not a single ontology) | ✅ new (context) |
| **WHOW-KG** — Lippolis et al. 2025 | Hydrography · Water quality · Monitoring | Backing papers for the WHOW-KG already in `research/whokg/`; uses OM for units | CC-BY 4.0 | `https://w3id.org/whow/` ✓ | already have TTLs |
| **HyFO (Hydrologic Flow Ontology)** — Stephen & Hahmann | Hydrography | Paper for the HyFO entry that was "unreachable" in the CSV — now sourced | unknown — verify | ⚠️ paper-only | in CSV (unreachable) |
| **OntoWEDSS** — Ceccaroni et al. 2004 | WWTP · Water quality | Paper for the OntoWEDSS CSV entry (WWTP decision-support, terminology) | unknown — verify | ⚠️ paper-only | in CSV (unreachable) |
| **WISDOM** — Howell, Rezgui & Beach 2017 | Water distribution · Systems | Paper for the WISDOM CSV entry; building+urban system-of-systems semantics | unknown — verify | ⚠️ paper-only | in CSV |

**Takeaways for the table above:**
- For **Mathematical models / Simulation**, evaluate **WRC (Elag & Goodall)** and **Preisig** alongside OntoCAPE — both are more directly water/model-component oriented and lighter-weight.
- For **Units of measure**, do a **QUDT vs OM** comparison rather than defaulting to QUDT.
- For infrastructure rows (WWTP, distribution, sewer), **OntoAqua** is a concrete precedent for the "adapt SAREF4WATR" strategy.

