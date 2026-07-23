# WaterFRAME — working notes for Claude

WaterFRAME is a modular, BFO-2020-aligned OWL ontology for water(-reuse) systems.
It reuses established external ontologies where they fit and adds native modules
where they don't. Serialization is Turtle; reasoning is OWL DL + SHACL.

## Design workflow (follow this for every ontology change)

1. **Design with the `ontology` skill.** It carries Stanford's 7-step method
   (competency questions → reuse check → class/property design → axioms) and a
   Python harness (rdflib/pyshacl/owlrl). Use it when adding or reshaping a module,
   not just freehand Turtle.
2. **Resolve terms with the `ontoread` skill.** BFO/OBO/QUDT CURIEs
   (`BFO_0000027`, `RO_0002577`, …) are opaque numbers — use `ontoread` to look up
   labels/definitions and inline them, offline, before committing to a term.
3. **Track the work in `.tasks/todo.md`.** It's the plan of record (phased import
   strategy, per-module status). Check items off as they land; add new ones rather
   than keeping them only in your head.
4. **Validate with `./validate.sh` after every change.** It runs a DL reasoner
   (ROBOT + HermiT) over the full import closure and exits non-zero on any
   inconsistency or unsatisfiable class. A change isn't done until this passes.

Commit with `/sc` (semantic, atomic commits).

## Conventions

- **Namespace:** one flat term namespace, `wf:` =
  `https://ugentbiomath.github.io/WaterFRAME/ontology#`. All modules share it —
  no per-module namespaces (GitHub Pages has no content negotiation).
- **Document IRIs** carry a `.ttl` suffix, e.g.
  `…/WaterFRAME/ontology/core/system.ttl`, and are the `owl:imports` targets.
- **Upper ontology is BFO 2020.** New classes hang off a BFO parent; use numeric
  BFO IRIs (`obo:BFO_0000XXX`) with a stub declaration + label so each module reads
  standalone.
- **Imports are tiered.** Institutionally-hosted sources (OBO, W3C, QUDT, OGC, …)
  are imported directly from their canonical hosts. Fragile/broken hosts get a
  pinned snapshot vendored under `ontology/imports/` and self-hosted.
- **Offline resolution:** `ontology/catalog-v001.xml` maps WaterFRAME module IRIs
  (and any vendored snapshots) to local files so the closure loads without network.
- **Attribution:** any imported source with a license goes in `LICENSES.md` before
  it's imported. No verified license → no import.

## Layout

```
ontology/
  index.ttl            root ontology; owl:imports each module
  core/system.ttl      System / Component / Subsystem (BFO-aligned)
  catalog-v001.xml     offline IRI→file map for reasoners/Protégé
validate.sh            consistency gate (ROBOT + HermiT)
LICENSES.md            import attribution + license record
.tasks/todo.md         integration plan / status
docs/                  imports survey, design notes
```

Open `ontology/index.ttl` in Protégé (the catalog next to it resolves the local
modules; external imports fetch from their hosts on first load).
