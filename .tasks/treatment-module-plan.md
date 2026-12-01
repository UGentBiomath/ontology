# WaterFRAME — Treatment domain module (`domain/treatment.ttl`)

## Context

WaterFRAME needs to support **design scenarios**: build treatment chains from
process units, wire them together, and swap units to test alternatives. A prior
survey distilled Metcalf & Eddy (wastewater) and Crittenden (drinking water)
into two concept banks (`docs/design notes/treatment_processes_{ww,dw}.yaml`).

Re-baselining the codebase revealed the **model side is already built**
(`core/model.ttl`: `MathematicalModel`, model ports, `ModelInterface`/CBIM
continuity, `model-shapes.ttl`; `instances_model.ttl` wires `plant1` from
`ProcessUnit` parts) and `core/system.ttl` already declares
**`wf:ProcessUnit ⊑ wf:System`** as the flowsheet primitive, with
`core/process.ttl` carrying a partial effect-on-stream process taxonomy.

**This task builds the missing *world side*** — a `domain/treatment.ttl`
(sibling of `domain/sewer.ttl`) holding the physical device taxonomy under
`ProcessUnit`, their objective-Functions, physical ports, and physical
connectivity — and **wires it to the existing model side**. Intended outcome:
one can query "which units do the same job" (swap), "what ports does a unit
have", "what connects to what", "what flows downstream", and "what is
measurable in a unit", end-to-end and BFO-consistently.

## Design decisions (settled with the user)

Three orthogonal axes, cross-linked so the reasoner does the work:
- **Function = treatment objective** (interchangeability axis): `SolidsRemoval`,
  `NutrientRemoval`, `OrganicsRemoval`, `Disinfection`, `Softening`,
  `Stabilization`… — BFO `function`, borne by units.
- **Process = effect on the stream** (mechanism): `Separation` / `MassTransfer`
  / `Conversion` / `Transport` — BFO `process`.
- **Unit = device** (flat named classes under `ProcessUnit`): `Clarifier`,
  `DAFUnit`, `GranularMediaFilter`, `MembraneModule`, `Adsorber`,
  `IonExchangeColumn`, `Digester`, `AerationBasin`, `ContactBasin`,
  `StrippingTower`, `UVReactor`… Each axiomatized `bears some Function` +
  `enacts some Process`. Groupings ("all solids-removal units") fall out of the
  reasoner — no single-inheritance carve.

Link: unit **bears** a Function; Function **realized-in** a Process (3-part BFO).
`enacts` (unit→process) re-derived from `hasFunction ∘ realized-in`.

Other settled points:
- **System redefinition**: `System ≡ object aggregate ⊓ (has_part some material
  entity) ⊓ (bearer_of some Function)`; add `wf:hasFunction ⊑ RO:bearer_of`.
  Units and trains are both Systems; a unit in a train is an inferred `Subsystem`.
- **Ports**: physical ports are fiat parts of the unit; **clean names
  `InletPort`/`OutletPort`/`hasPort` go to the world side**, and `model.ttl`'s
  model ports are **renamed** `ModelInletPort`/`ModelOutletPort`/`hasModelPort`.
  Each physical port corresponds to its model port (correspondence property).
- **Streams**: first-class `wf:Stream ⊑ material entity` links an OutletPort to
  an InletPort, bears a `StreamKind` medium, carries StateVariables, and
  `isModeledBy` a `ModelInterface`. World-side mirror of the model layer.
- **Flow topology unified**: hoist transitive `conveysTo`/`conveysFrom` up into
  `core/system.ttl` (domain/range = material entity). Sewer's node/conduit
  incidence and treatment's unit/stream incidence both become seeding
  subproperties → flow traceable sewer → plant → outfall.
- **Constituents**: minimal, **stub-and-align to ENVO/ChEBI** (BFO-safe OBO), no
  full import. Reuse `CHEBI:28938 ammonium`, `nitrate`, `phosphate`, `N₂O`;
  `ENVO` `sewage`/`sludge`/`activated sludge`/`particulate matter`/`organic
  matter`/`pathogen`/`disinfectant`. Native `wf:` only for gaps (suspended
  solids, coagulant). Functions **target** constituents; reuse `consumes`/`produces`.
- **WW vs DW**: one `domain/treatment.ttl`; applicability as a lightweight tag.
- **Compatibility**: SHACL (`shapes/treatment-shapes.ttl`) for medium/wiring
  checks + minimal OWL disjointness guards (InletPort⊓OutletPort, StreamKind sets).
- **Named configs** (CAS/Bardenpho…): **deferred**; a train is any connected
  `System` of `ProcessUnit`s.
- **Measurements**: reuse the existing observation bridge; no new machinery.

## Changes by file

**`core/system.ttl`** (refactor)
- Add `wf:Function` stub (`⊑ BFO:0000034 function`) + `wf:hasFunction ⊑ RO:0000053 bearer_of`.
- Redefine `System` equivalentClass: replace `enacts some process` conjunct with
  `bearer_of some Function`.
- `enacts`: add `owl:propertyChainAxiom ( wf:hasFunction <realized-in> )`; **drop
  `propertyDisjointWith supports`** (DL-safety: non-simple property can't be
  disjoint). Verify `realized-in` IRI via `ontoread` (BFO_0000054).
- Hoist transitive `wf:conveysTo`/`wf:conveysFrom` here (domain/range
  `BFO_0000040`); add inverse pair.
- Update `ProcessUnit` rdfs:comment (its rationale referenced the old enacts-based
  System def).

**`core/process.ttl`** (extend)
- Add `wf:SeparationProcess`, `wf:MassTransferProcess` (⊑ process); re-parent
  `SedimentationProcess ⊑ SeparationProcess`, `GasLiquidTransferProcess ⊑
  MassTransferProcess`. Keep existing class **names** unchanged so `model.ttl`'s
  aspect equivalences keep resolving. `Conversion`/`HydraulicTransport` already present.

**`core/model.ttl`** + `instances_model.ttl` + `shapes/model-shapes.ttl` (rename)
- `InletPort→ModelInletPort`, `OutletPort→ModelOutletPort`, `hasPort→hasModelPort`
  (mechanical, all occurrences). Add port correspondence property (physical
  `Port` ↔ `ModelPort`), e.g. `wf:portModeledBy`.

**`domain/treatment.ttl`** (NEW — imports `core/system.ttl`, `core/process.ttl`)
- `TreatmentFunction ⊑ BFO:function` + objective subtree; `realized-in`-typed to
  the effect processes.
- `ProcessUnit` device subclasses (flat) with `bears`/`enacts` axioms +
  applicability tag.
- `Port ⊑ BFO:fiat object part` (part_of some ProcessUnit); `InletPort`/`OutletPort`
  disjoint subclasses; `hasPort ⊑ BFO:has_part`; a `PortMedium`/`StreamKind` the
  port accepts.
- `Stream ⊑ material entity`; `StreamKind` categories (Influent/Effluent/Sludge/
  Biogas/ChemicalDose/Backwash/Air…, disjoint sets); stream incidence properties
  (`hasSourcePort`/`hasTargetPort`) ⊑ the hoisted `conveysTo` seeding.
- `Constituent` stubs aligned to ENVO/ChEBI; `targets` (Function→Constituent);
  fold the loose `Ammonium`/`Nitrate` process instances under it.
- Disjointness guards.

**`shapes/treatment-shapes.ttl`** (NEW) — SHACL: outlet-stream medium must match
accepting inlet; flag illegal wirings.

**`ontology/tests/`** (NEW) — `instances_treatment.ttl` + `cqNN_*.rq` (see below).

**`ontology/index.ttl`** — add `owl:imports domain/treatment.ttl`. (Also note:
`core/model.ttl` is not yet imported by index — flag/confirm during execution.)

**`ontology/catalog-v001.xml`** — add new module IRI→file mappings.

**`.tasks/todo.md`** — mark treatment module status; keep as plan of record.

## Competency questions (gate the module)

1. **Swap/interchangeability**: units bearing `SolidsRemovalFunction` → clarifier,
   DAF, filter (`rows >= 2`).
2. **Effect**: a clarifier enacts a `SeparationProcess` (`ask true`).
3. **Ports**: unit X's inlet+outlet ports (`rows >= 2`).
4. **Connectivity + medium**: clarifier sludge outlet connects to a digester
   inlet (`ask true`).
5. **Reachability (unified)**: outfall is downstream of plant inlet through the
   train (`ask true`).
6. **Cross-domain reachability**: flow from a sewer inlet reaches a treatment
   unit (`ask true`) — exercises the hoisted `conveysTo`.
7. **Measurement**: ammonium is measurable in the aeration tank (its contents
   bear that StateVariable) (`ask true`).
8. **World↔model wiring**: unit X's physical ports correspond to its model's
   ports (`ask true`).
9. **Negative**: `InletPort`/`OutletPort` disjoint — nothing is both
   (`ask false`); medium mismatch flagged by SHACL.
10. **Function→process realization**: `SolidsRemoval` realized-in a
    `SeparationProcess` (`ask true`).

## Verification

- **Resolve BFO/RO CURIEs with `ontoread`** before committing terms
  (`realized-in`, `bearer_of`, fiat object part) — inline labels.
- `./validate.sh` — HermiT over the full closure: consistent, 0 unsatisfiable.
  Watch the `enacts` chain / dropped-disjointness change and the System
  redefinition (must not misclassify or explode).
- `./test-cqs.sh` — all CQs pass, including the **existing** `cq01`–`cq20` (system
  `cq04`–`cq06` after the System/enacts refactor) and `model.ttl`'s CQs after the
  port rename.
- Confirm `instances_model.ttl` still validates after rename; units get a
  `TreatmentFunction` so the new function-based `System` definition is exercised.

## Open flags to resolve during execution (not blockers)
- Exact BFO `realized-in` IRI + whether a `realizes`/`realized-in` stub is needed
  in `system.ttl`.
- Port↔model-port correspondence property home (`model.ttl` vs `treatment.ttl`).
- Whether to also add `core/model.ttl` to `index.ttl` while there.
