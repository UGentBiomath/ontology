# WaterFRAME — Ontology Integration Plan

Derived from `docs/imports_summary.md` (license/IRI verification 2026-07-23).

**Framing decision — tiered imports by host durability** (decided 2026-07-23):
- **Tier 1 — direct canonical `owl:imports`** for institutionally-hosted sources that reliably
  dereference: OBO Foundry (BFO, ENVO), W3C (SOSA/SSN, PROV-O, OWL-Time), QUDT, OGC (GeoSPARQL),
  ETSI (SAREF), FOAF, GeoNames. **This is every Phase-1 external — no snapshots to maintain.**
- **Tier 2 — vendor pinned self-hosted snapshots** (into `ontology/imports/`, published on
  WaterFRAME's own site) only for fragile academic / broken hosts: OntoCAPE (dead),
  OntoAgent/OntoDerivation + InWaterSense (HTTP 403), OM (TLS cert), SewerNet (HTTP-only),
  HY_Features (def-server stub). **This is the Phase-3 set.**

**Consumer path (why this shape):** someone loads WaterFRAME online and gets the full import
closure — WaterFRAME's own modules and Tier-2 copies resolve from
`ugentbiomath.github.io/WaterFRAME/ontology`; Tier-1 imports resolve from their canonical homes. No
local download required. The OWL catalog is a **local-dev offline mirror only**, never on the consumer path.

**Namespace (decided):** base `https://ugentbiomath.github.io/WaterFRAME/ontology` — the ontology
lives under a `/ontology` route so the rest of the project can be hosted at the same site root.
Repo renamed `ontology`→`WaterFRAME`; the existing `ontology/` folder maps straight to the route
(no restructuring). Document IRIs carry a `.ttl` suffix (GitHub Pages has no content negotiation).
Host durability and license are **orthogonal** to the tier: a Tier-1 host can still be license-gated
(e.g. SAREF4WATR — solid ETSI host, but blocked pending ETSI Software License review).

**Critical path:** Phase 0 → Phase 1 → Phase 2. Phase 3 runs parallel to Phase 2 *only after*
its per-item license/foundational gate clears.

---

## Phase 0 — Scaffolding & decisions (blocks everything)
- [x] **Import strategy → tiered by host durability** (Tier-1 direct canonical; Tier-2 vendored self-hosted) — see framing
- [x] **Namespace → `https://ugentbiomath.github.io/WaterFRAME/ontology`**, `.ttl` document IRIs, `/ontology` route
- [x] Rename GitHub repo `ontology` → `WaterFRAME`; fix base IRI casing (draft-1 used lowercase `waterframe`; index.ttl uses `WaterFRAME`) and append `/ontology` to base
- [ ] **[PARKED — needs repo admin]** Stand up GitHub Pages publish so every `.../WaterFRAME/ontology/**.ttl` document IRI dereferences (Layer-A / consumer path)
- [x] **Term-IRI scheme → single flat `…/ontology#` namespace** (all modules share `wf:`; per-module rejected — no content negotiation under GH Pages)
- [x] **OWL catalog** (`ontology/catalog-v001.xml`) — offline-dev mirror mapping WaterFRAME module IRIs to local files (Tier-2 vendored files added as they land)
- [x] **Validation gate** (`validate.sh`) — ROBOT + HermiT DL reason on `index.ttl` closure; exits non-zero on inconsistency/unsatisfiable class. Verified: consistent, 0 unsatisfiable
- [x] **Reasoning toolchain reproducible** — `rdflib`/`owlrl`/`pyshacl` in `pyproject.toml` (+ ROBOT/HermiT system-installed for the gate)
- [x] **Competency-question gate** (`test-cqs.sh`) — vendored `support/audit.py` runs `.rq` CQs (inline `# cq:`/`# expect:`) + test ABox under `ontology/tests/`, OWL-RL inference + SHACL; exits non-zero on any failed CQ. Complements `validate.sh` (sound vs. answers-its-questions). System module: 6/6 CQs pass. **Every new module must ship CQs + instances here.**
- [x] **`LICENSES.md`** attribution file — CC-BY/ETSI sources (BFO, QUDT, WHOW, GeoNames 3.0, SewerNet, SAREF4WATR) recorded; blocked/unverified flagged

## Phase 1 — Clean foundational imports (all **Tier-1: direct canonical `owl:imports`**, no vendoring)
- [ ] **QUDT** (units, CC-BY 4.0) → direct import `http://qudt.org/schema/qudt/`, port draft-1 `bridges/qudt_alignment.ttl`
- [ ] **SOSA/SSN** (observations, W3C) → direct import `http://www.w3.org/ns/sosa/` + `/ssn/`, port `bridges/sosa_alignment.ttl`
- [ ] **PROV-O** (provenance, W3C) → direct import `http://www.w3.org/ns/prov#`
- [ ] **FOAF** (people, CC-BY 1.0) → direct import `http://xmlns.com/foaf/0.1/`
- [ ] Add BFO-alignment axioms for each + reasoner check (BFO already direct-imported by `core/system.ttl`)

## Phase 2 — Port native drafted modules into `ontology/` (re-align to BFO / System)
- [ ] Scenarios / **factuality** module (native — confirmed nothing importable; TWA parallel-worlds is infrastructural, not a vocabulary)
- [ ] **Control** module
- [ ] **Simulation** module
- [ ] **Derivation / information** module (consumes PROV-O from Phase 1)
- [ ] **Water quality** (`qualities.ttl`)
- [ ] **Compliance / legislation** module
- [ ] **Material entities** → split into facilities (WWTP/DWTP) + hydrography
- [ ] **Agents + capabilities** (pending OntoAgent decision in Phase 3)

## Phase 3 — Decision-gated external adoptions (all **Tier-2: vendor + self-host** under `/ontology/imports/`; clear the gate BEFORE starting each)
- [ ] **SAREF4WATR** — read ETSI Software License terms → vendor → adapt device/network terms
- [ ] **SewerNet** — decide import-vs-borrow-terms; if import, build **DOLCE↔BFO bridge** (DOLCE-Lite, won't merge cleanly); CC-BY attribution
- [ ] **Math-model layer** — evaluate OntoCAPE vs **WRC** vs **Preisig**, pick one; source working OntoCAPE copy (official URL dead)
- [ ] **OntoAgent / OntoDerivation** — vendor from GitHub (web URLs 403); decide reuse depth
- [ ] **Hydrography** — vendor HY_Features snapshot, or fall back to WHOW/ENVO
- [ ] **License verification** for all "unknown — verify" (InWaterSense, WISDOM, WRC, Preisig, OntoAqua…) — hard gate; no verified license = no import

## Phase 4 — Backlog (scoped, no candidate → custom, low priority)
- [ ] Jurisdictions (GeoNames — clean import when reached)
- [ ] Urban drainage / blue-green infrastructure (no reusable candidate → native)
- [ ] W3C Geo / GeoSPARQL (import when geographic features become active)

---

## Review
_(to be filled as phases complete)_
