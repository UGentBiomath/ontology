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

**Foundational-alignment decision — BFO stays as upper** (decided 2026-07-23, after re-litigating
BFO vs SAREF vs DOLCE). The most rigorous consumers are **mathematical modelers** of WWTPs, DWTPs and
sewer networks — they reason about *conversion processes, state variables, stoichiometry/kinetics and
flowsheet topology*, and WaterFRAME must **bridge those models to real sensor/observation data**.
- **BFO is confirmed**, not switched. It grounds processes (occurrents), reactor contents (material
  entities) and state variables (qualities) natively, and — critically — gives the *identity criterion*
  (quality inheres in bearer) that lets a measured `ObservableProperty` and a modelled `StateVariable`
  be recognized as the **same quality of the same bearer**. That is the observation↔model bridge.
- **SAREF is NOT an upper ontology** and is *demoted to an optional Tier-3 device adapter* (SAREF4WATR),
  not a foundation or alignment target. Its device/IoT worldview has no home for a rate law or a
  stoichiometric coefficient; forcing ASM into it would be the mistake. **DOLCE: rejected** — a lateral
  move from BFO with no payoff for this domain (and SewerNet's DOLCE-Lite dependency is a *cost*, not a reason).
- **SOSA-core is the observation lingua franca** for this audience (W3C/OGC, bridges cleanly to BFO),
  *not* SAREF; SAREF4WATR merely cross-walks to SOSA if the ETSI device layer is ever needed.
- **The modelling axis is carried by native content + QUDT**, since no external ontology hands you
  ASM2d, a Petersen/Gujer matrix or a Monod term. QUDT is the real workhorse (state-variable units).
- **Landed on branch (skeletal, both gates green):** `core/process.ttl` (ConversionProcess,
  StateVariable, consumes/produces, has-state-variable) and `bridges/observation.ttl` (SOSA-core stubs
  BFO-aligned + `wf:constrains` = hasFeatureOfInterest ∘ hasStateVariable). 13/13 CQs (cq07–cq13).
- **Modelling axis completed** by `core/model.ttl` (2026-07-27) — mathematical models as information
  content entities *about* processes, composed by BFO parthood, coupled by first-class CBIM interfaces.
  This is what the BFO decision was for: the quality/ICE split is what lets a sensor reading, a modelled
  state and a coupling coefficient all refer to one quality of one bearer. 29/29 CQs.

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
- [~] **SOSA/SSN** (observations, W3C) → **the observation lingua franca for the modeller audience, chosen over SAREF.** SOSA-core stubbed + BFO-aligned in `bridges/observation.ttl` (Observation→process, Sensor→material entity, ObservableProperty→quality, FeatureOfInterest→material entity, Result→ICE); no SSN→DUL. **Remaining:** swap stubs for the real direct import `http://www.w3.org/ns/sosa/`, port remaining `bridges/sosa_alignment.ttl` sensor/parameter terms
- [ ] **PROV-O** (provenance, W3C) → direct import `http://www.w3.org/ns/prov#`
- [ ] **FOAF** (people, CC-BY 1.0) → direct import `http://xmlns.com/foaf/0.1/`
- [ ] Add BFO-alignment axioms for each + reasoner check (BFO already direct-imported by `core/system.ttl`)

## Phase 2 — Port native drafted modules into `ontology/` (re-align to BFO / System)
- [~] **Process / model module** (`core/process.ttl`) — the modelling-axis core. Skeletal version landed:
      ConversionProcess, StateVariable, consumes/produces (⊑ has-participant), has-state-variable (⊑ bearer-of).
      **Remaining:** stoichiometric coefficient (reified role, Petersen/Gujer matrix), kinetic rate as a
      process quality, QUDT quantity-kind/unit on every StateVariable, reactor/flowsheet topology + links.
- [~] **Observation bridge** (`bridges/observation.ttl`) — SOSA↔BFO↔model. Skeletal landed: `wf:constrains`
      (observation → state variable of its feature of interest). **Remaining:** Result/quantity-value carrying
      the QUDT value, sensor↔component attachment, tie observed value ↔ modelled value at the same instant.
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
- [x] **SewerNet** — **DECIDED (2026-07-24): borrow concepts, home-grown BFO version (strategy C)**, not import.
      SewerNet commits to DOLCE-Lite; cross-foundational bridging into BFO is the collapse case Khan & Keet
      document (foundational disjointness → unsatisfiable classes, 85 alignments → 43 mappings). So: read
      SewerNet for modelling ideas, declare native `wf:` sewer terms under BFO parents, no `owl:imports` of
      DOLCE. Drop to a narrow bridge module (strategy B) *only* at a data-exchange boundary if SewerNet-tagged
      data ever needs ingesting. CC-BY attribution still required (concept reuse).
      **LANDED (2026-07-24, both gates green):**
      - `domain/sewer.ttl` — **full re-grounding of all ~90 SewerNet v1.1 classes** under BFO parents (imports
        `core/system.ttl` only, zero DOLCE). Backbone: `SewerNetwork ⊑ wf:System`; NetworkElement/Node/Conduit/
        Structure/Apparatus ⊑ material entity; SewerWater/Material ⊑ material entity; qualities/status/defects ⊑
        quality; ConduitCategory ⊑ role, ConduitFunction ⊑ function; Inspection/Incident/Repair ⊑ process.
        **Directed flow topology** = `hasUpstreamNode`/`hasDownstreamNode` seeding a transitive `conveysTo`/
        `conveysFrom`, so "all elements upstream of X" is a reasoner query.
      - `bridges/sewernet.ttl` — **standalone, NOT imported by index.ttl**. SKOS `closeMatch`/`broadMatch` only
        (annotation props) → loading it adds zero logical axioms, so it can never import DOLCE disjointness. The
        strategy-B data-exchange crosswalk.
      - 7 CQs cq14–cq20 (topology reachability, subclass inference, occurrent↔element, negative disjoint-water
        check) + `tests/instances_sewer.ttl`. **20/20 CQs pass; HermiT: consistent, 0 unsatisfiable.**
      - **Deferred integrations (noted, routed not duplicated):** QUDT quantity-kind+unit on the quality classes
        (Phase 1 QUDT); geometry classes `skos:closeMatch` GeoSPARQL (Phase 4); social-object roles → agents module.
- [x] **Math-model layer** — evaluated OntoCAPE; **decision: map, do not import** (2026-07-27). Root metamodel
      conflicts with BFO (`Model ⊑ System`, `ModelVariable ⊑ Property`), upper level is OWL Full and
      reasoner-inconsistent, closure carries `file:///C:/` paths + dead host, GPL-3.0 vs WaterFRAME's CC-BY.
      Landed `core/model.ttl` natively instead — see `docs/design notes/ontocape-mapping-decision.md`.
      **No Tier-2 vendoring needed**; drop OntoCAPE from the Phase-3 snapshot set. WRC/Preisig not evaluated —
      reopen only if `core/model.ttl` proves insufficient.
      - Model (ICE/GDC) + aspects as *defined* classes over the process kind (biokinetic / hydraulic /
        mass transfer / settling), so one unit model carries all of them at once and the reasoner types them.
      - Discretization: `wf:ModelCell` is model-side, not a material portion — N layers exist because the
        modeller chose N. `wf:DiscretizedModel` is defined at ≥2 cells.
      - `wf:appliesLawDirectly` (simple) vs `wf:appliesLaw` (property chain over BFO has-part, non-simple):
        deliberate split so cardinality never lands on the chained property. **Never put cardinality on
        `wf:appliesLaw`** — that is precisely the bug that makes OntoCAPE OWL Full.
      - `wf:ModelInterface` + `wf:VariableMapping` are first-class, replacing OntoCAPE's index-matched
        `Coupling`; conversions are driven by CBIM composition over conservatives (COD, N, P, charge, TSS).
      - 9 CQs cq21–cq29 + 3 SHACL shapes + `tests/instances_model.ttl`. **29/29 CQs pass, SHACL conforms;
        HermiT: consistent, 0 unsatisfiable.** All four negative controls verified to fail when their
        axiom/datum is removed.
- [ ] **Model family taxonomy → authoritative sources.** `wf:ASM1Model`, `wf:CSTRModel`, `wf:PlugFlowModel`,
      `wf:TwoFilmTransferModel`, `wf:TakacsSettlingModel` are a working draft sketched from OntoCAPE's
      `process_unit_model`; each carries `wf:provisional true` (query `?t wf:provisional true` for the live
      list). Revisit parents + structural axioms against IWA STR / BSM references. Also: 31 unmapped
      OntoCAPE law classes listed in the comment block at the foot of `core/model.ttl`.
- [x] **Treatment domain module** (`domain/treatment.ttl`, 2026-07-27) — the world side of a treatment
      train, wired to the model side. Plan of record: `.tasks/treatment-module-plan.md`.
      - **Three orthogonal axes, cross-linked so the reasoner groups things:** objective
        (`wf:TreatmentFunction` ⊑ BFO function — solids removal, disinfection, …), mechanism (the process
        kinds of `core/process.ttl`, extended with `SeparationProcess` / `MassTransferProcess`), device
        (11 flat classes under `wf:ProcessUnit`, each axiomatized `hasFunction some F` + `enacts some P`).
        "Which units do the same job" is a query, not a branch someone had to carve.
      - **`wf:System` redefined**: the third conjunct is now `bearer_of some wf:Function`, not
        `enacts some process` — a unit that is off-line is still a unit. `wf:enacts` gains the property
        chain `hasFunction ∘ realized-in`, and **lost its `propertyDisjointWith wf:supports`**: a chained
        property is non-simple, and disjointness on it is OWL Full. Never put cardinality on it either.
      - **Flow topology hoisted** into `core/system.ttl` (`wf:conveysTo`/`conveysFrom`, domain+range
        material entity). Sewer incidence and treatment unit/port/stream incidence are now both seeding
        subproperties of one transitive relation, so flow is traceable sewer → plant → outfall (cq35).
      - **Physical ports vs model ports**: `InletPort`/`OutletPort`/`hasPort` are the world-side names;
        `core/model.ttl`'s were **renamed** `ModelInletPort`/`ModelOutletPort`/`hasModelPort`, linked by
        `wf:portModeledBy`. Mechanical rename — check it if an old query stops resolving.
      - **Constituents reuse the OBO IRI directly** (CHEBI ammonium/nitrate/phosphate/dinitrogen/
        disinfectant, ENVO organic material/waterborne particulate matter), re-parented under
        `wf:Constituent`; only suspended solids, coagulant and pathogen are native gaps. No ENVO import.
      - `wf:StreamKind` is seven **individuals** (Influent, Effluent, Sludge, Biogas, ChemicalDose,
        Backwash, Air), following `wf:Conservative` — ports `wf:accepts` them, streams `wf:hasMedium` them.
      - 10 CQs cq30–cq39 + `shapes/treatment-shapes.ttl` + `tests/instances_treatment.ttl` (which extends
        the *same* individuals as `instances_model.ttl`). **39/39 CQs pass, SHACL conforms; HermiT:
        consistent, 0 unsatisfiable.** Both shapes verified to fire on a deliberately mis-wired stream.
      - Whole closure is now **in the OWL 2 DL profile** — every module declares the annotation properties
        its own header uses (`robot validate-profile --profile DL` was failing on nothing but `dc:title`).
      - **Deferred:** named configurations (CAS, Bardenpho) — a train is any connected `System` of units;
        the `Stream ↔ ModelInterface` link, until a CQ needs it.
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
