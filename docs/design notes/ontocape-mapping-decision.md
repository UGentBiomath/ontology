# OntoCAPE: mapped, not imported

**Decided 2026-07-27.** Applies to `ontology/core/model.ttl`.

## The question

OntoCAPE's `model/` package is the obvious source for describing what goes on
inside a treatment or conveyance unit: it has `MathematicalModel`, `Submodel`,
`ModelVariable`, `ModelPort`, `Coupling`, a 36-class taxonomy of physical laws,
and unit-model patterns (`CSTRModel`, `PFRModel`, `TrayModel`) that map almost
one-for-one onto activated sludge, plug flow and layered settlers. A copy sits in
`drafts/ontology-draft-2/ontocape/`.

Can WaterFRAME `owl:imports` it, or does it need the SewerNet treatment — a
native re-expression in BFO terms?

## Verdict: map it

Six blockers, in order of how hard they bite.

### 1. Root metamodel clash (fatal on its own)

OntoCAPE's top class is `fc:Object`, one bucket holding "all the (physical and
abstract) entities that exist in an application domain"
(`meta_model/fundamental_concepts/fundamental_concepts.ttl:180`). Beneath it,
`system:Model ⊑ system:System ⊑ fc:Object`, disjoint from `Property` and `Value`.

WaterFRAME's `wf:System ⊑ obo:BFO_0000027` (object aggregate) — a *material*
entity (`ontology/core/system.ttl:43`). Import OntoCAPE and a mathematical model
becomes a material entity. BFO puts a model where it belongs: `BFO_0000031`,
generically dependent continuant, specialized by IAO's information content
entity. There is no subsumption that reconciles the two; you would have to sever
`Model ⊑ System`, which is load-bearing in OntoCAPE (it is what `isModeledBy`
ranges over and what `Submodel` decomposes through).

### 2. The variable/quality conflation

`:ModelVariable ⊑ system:PhysicalQuantity ⊑ system:Property`, held by the model
via `hasModelVariable ⊑ system:hasProperty`, with `correspondsToQuantity` bolted
on to reach the real quantity of the `ModeledObject`
(`OntoCAPE/model/mathematical_model.ttl:59,257`).

Under BFO a quality inheres in an independent continuant, so a variable of a
model cannot be a quality. WaterFRAME already draws the line correctly:
`wf:StateVariable` is the quality inhering in the reactor contents
(`core/process.ttl:42`), and `core/model.ttl` adds `wf:ModelVariable` as the
information artifact that `wf:representsStateVariable` — `is about` it. Importing
OntoCAPE would mean carrying two incompatible answers to the same question.

This distinction is not pedantry. It is what lets a measured
`sosa:ObservableProperty` and a modelled state be recognized as the same quality
of the same bearer, which is the whole basis of `bridges/observation.ttl`.

### 3. OWL Full, and already known-inconsistent

`contains`, `hasSubsystem`, `isConnectedTo` and `comprises` are each declared
`owl:TransitiveProperty` while cardinality restrictions elsewhere in the same
closure apply to them (`OntoCAPE/upper_level/system.ttl:99,195,232,451`). That
violates OWL DL's simplicity condition. A prior test in this repo
(`drafts/research/ontologies/ontoCAPE/FINDINGS.md`, 2025-12-17) loaded 64/64
files and got, from Pellet:

```
WARNING: Ignoring transitivity axiom due to existing cardinality restriction for property contains
ERROR: Ontology is inconsistent
```

plus malformed RDF lists and a cyclic subclass on `StoichiometricCoefficient`.
`validate.sh` would go red on import day and stay red.

This is also the one bug worth learning from directly. `core/model.ttl` splits
the law relation in two for exactly this reason: `wf:appliesLawDirectly` is
asserted and simple (safe in cardinality restrictions), while `wf:appliesLaw`
carries the property chain over BFO `has part` and is non-simple by construction.
The comment in the file says so, so nobody re-introduces the bug.

### 4. Import closure is broken and disproportionate

`mathematical_model.ttl` imports the whole `upper_level/system.owl`. Its siblings
import `file:///C:/OntoCAPE/...` Windows paths, and `process_unit_model` and
`cost_model` pull in `chemical_process_system`, `chemical_reactor` and
`economic_performance`. Sixty-four files to obtain roughly a dozen useful terms.

### 5. Host

The IRIs resolve to `thewaternetwork.com/ontocape/...` — itself a re-host of a
canonical source that no longer answers. Vendoring under `ontology/imports/` was
always going to be required, so "import it outright" was never actually on the
table.

### 6. License

Every module carries GPL-3.0 (`mathematical_model.ttl:12`). Copyleft in the
import closure of a CC-BY ontology published for reuse is a live problem, and
`LICENSES.md` had no OntoCAPE entry — which under the project's own rule ("no
verified license → no import") settles it. Re-expressing the concepts in native
terms with attribution avoids the derivative-work argument entirely.

## What was taken, and what was added

Mapped across: the model/submodel/port/variable nucleus, the
state/parameter/constant trichotomy, five branches of the `laws.ttl` taxonomy,
and the discretized-unit pattern (OntoCAPE's `TrayByTrayDistillationColumnModel`
+ `TrayModel` is structurally the same thing as a layered Takács settler).

Deliberately **not** taken:

- **`Submodel` as a class.** BFO's transitive continuant parthood already does
  it; OntoCAPE needed the class only because it reused `isDirectSubsystemOf`.
- **`PortIndex`.** An `array:Index` subclass with an `indexValue`, used to match
  port variables by position — a pre-OWL-2 workaround for ordered lists, and
  position is exactly what breaks between heterogeneous models.
- **`ModelVariableSpecification`.** QUDT plus the observation bridge already
  cover value and unit.
- **`equation_system.ttl`'s solver metadata** (DAE index, stiffness, linearity).
  Nothing here needs to say how a model is *solved* yet.

Added, because OntoCAPE has no equivalent:

- **`wf:ModelInterface` / `wf:VariableMapping`.** OntoCAPE's `Coupling` only
  expresses equality between index-matched variables of two ports — fine for
  connecting two copies of one model, useless across ASM1 → ADM1, where the
  state vectors differ in length and meaning. Here the conversion is a
  first-class entity made of explicit, coefficient-weighted variable mappings.
- **Composition over conservatives** (`wf:CompositionCoefficient`,
  `wf:Conservative`). Each model variable declares how much COD, N, P, charge and
  TSS a unit of it carries — the composition row of the Petersen matrix. This is
  what makes an interface conversion *checkable*: `cq27` sums
  `coefficient × composition` on both sides of every interface and fails if a
  conservative does not close. It is the ontological form of the Continuity-Based
  Interfacing Method (Vanrolleghem, Volcke, Nopens).

## Open item

The model *family* taxonomy (`wf:ASM1Model`, `wf:CSTRModel`, `wf:PlugFlowModel`,
`wf:TwoFilmTransferModel`, `wf:TakacsSettlingModel`) is a working draft sketched
from OntoCAPE's `process_unit_model` and common practice, not from an
authoritative water-domain source. Each carries `wf:provisional true`, so the
current list is one query:

```sparql
SELECT ?t WHERE { ?t wf:provisional true }
```

The 31 unmapped OntoCAPE law classes are listed in a comment block at the foot of
`core/model.ttl` rather than left in someone's memory.
