# Licenses & attribution

WaterFRAME's own axioms and modules are released under **CC-BY 4.0**
(© Therrien, Daneshgar, Latinis, Torfs — UGent BIOMATH).

WaterFRAME reuses external ontologies. This file records the license and
required attribution for each **imported or vendored** source, so downstream
users inherit a clear provenance chain. License facts were verified by
dereferencing on 2026-07-23.

## Currently imported

| Source | Module using it | License | Attribution / notes |
|--------|-----------------|---------|---------------------|

BFO 2020 and SOSA are both in the vendored table below, so nothing in the import
closure is fetched live.

## Vendored subsets (under `ontology/imports/`)

Upstream triples copied verbatim into this repository, regenerable from the
source by a checked-in script. Copying carries the license obligation, so each
row records it — and the reason the source is not simply `owl:imports`ed.

| File | Source | License | Regenerate with | Why vendored |
|------|--------|---------|-----------------|--------------|
| `qudt-units-subset.ttl` | QUDT 3.x `vocab/unit`, `vocab/quantitykind` | CC-BY 4.0 — QUDT.org | `support/build-qudt-subset.sh` | The QUDT **schema** is not OWL 2 DL (undeclared classes, reserved-vocabulary annotation IRIs); importing it takes the closure out of profile and breaks `validate.sh`. Nothing is lost: unit conversion in QUDT is a decimal literal on a datatype property — arithmetic a DL reasoner never touches. Loaded as `test-cqs.sh` **data**, never as `owl:imports`. Do not "helpfully" promote it to an import. |
| `prov-core.ttl` | PROV-O (`http://www.w3.org/ns/prov-o#`) | W3C Software & Document License | `support/build-imports.sh` | PROV-O as published is **not** OWL 2 DL: it puns `prov:wasRevisionOf` and `prov:specializationOf` across property types and leaves object properties undeclared. A MIREOT star extract of the six terms actually used is in profile, so this is `owl:imports`ed by `bridges/provenance.ttl`. Signature in `support/prov-terms.txt`. |
| `foaf-core.ttl` | FOAF (`http://xmlns.com/foaf/0.1/`) | CC-BY 1.0 — Brickley & Miller | `support/build-imports.sh` | FOAF is OWL Full: it declares `owl:InverseFunctionalProperty` on *datatype* properties (`foaf:mbox_sha1sum`, `foaf:jabberID`, …). The extract takes only the agent taxonomy, which is in profile, and is `owl:imports`ed by `bridges/provenance.ttl`. Signature in `support/foaf-terms.txt`. |
| `time-core.ttl` | OWL-Time (`http://www.w3.org/2006/time`), 2017 Recommendation | W3C Software & Document License | `support/build-imports.sh` | Two terms only, `time:Instant` and `time:inXSDDateTimeStamp`, which give a study's simulated t = 0 its wall-clock instant and a sensor series its origin. A STAR module of either pulls in OWL-Time's calendar and duration machinery, and the published file carries six datatype restrictions OWLAPI cannot parse, so the terms are taken MIREOT-style. `owl:imports`ed by `core/time.ttl`. Signature in `support/time-terms.txt`. |
| `probonto-subset.ttl` | ProbOnto v2.5.0 (`http://www.probonto.org/ontology`), Swat, Grenon & Wimalaratne (2016), Bioinformatics 32(17):2719-2721 | CC-BY 4.0 | `support/build-probonto-subset.py` (fetches `https://raw.githubusercontent.com/probonto/ontology/master/release/probonto-v2.5.owl`) | ProbOnto is a naming authority only: its maths is LaTeX and R strings, and the published file carries 4 839 literals typed `^^<en>` (a language tag written as a datatype), which is not valid OWL 2 DL. The extract keeps five distribution families the pipeline can sample, their parameter individuals and their names, with the defect dropped, and is `owl:imports`ed by `domain/stock.ttl`. |
| `bfo-core.ttl` | BFO 2020 (`http://purl.obolibrary.org/obo/bfo.owl`), BFO-ontology/BFO-2020 commit `9f0f663` (2025-09-12) | CC-BY 4.0 — Smith et al. | Re-fetch from `https://raw.githubusercontent.com/BFO-ontology/BFO-2020/9f0f663052b082e92088a28e18ee266fb30e0f1b/21838-2/owl/bfo-core.ttl` | Vendored **verbatim** under its own ontology IRI (not a MIREOT extract like PROV-O/FOAF) — the canonical PURL `http://purl.obolibrary.org/obo/bfo/2020` 404s, and raw GitHub is the only host, so this is Tier-2 (fragile-host, self-hosted snapshot). Already OWL 2 DL clean as published. Resolved offline via `catalog-v001.xml`; every WaterFRAME module's `owl:imports` and stub already named this IRI, so no import statement changed. |
| `sosa.ttl` | SOSA (`http://www.w3.org/ns/sosa/`), fetched 2026-09-02 | W3C Software & Document License / OGC Software License — © 2017 W3C/OGC | Re-fetch with `curl -sSL -H 'Accept: text/turtle' http://www.w3.org/ns/sosa/` | Vendored **verbatim** under its own ontology IRI, like `bfo-core.ttl` and unlike the MIREOT extracts above — SOSA is already OWL 2 DL clean, so nothing needs extracting. It was the only member of the closure still resolved over the network, which made every `validate.sh` run depend on w3.org answering. Resolved offline via `catalog-v001.xml`; `bridges/observation.ttl` still `owl:imports` the canonical IRI, so no import statement changed. |

`ontology/core/units.ttl` is **not** in this category: it holds WaterFRAME's own
units, minted only where QUDT leaves a gap (currently `wf:KiloW-HR-PER-DAY`).
No QUDT triple is copied into it — the QUDT terms it names are declared as bare
stubs and their numeric values stay in the subset above, so it carries no
attribution obligation beyond the `dc:source` links it already asserts. The
minting rules are in that file's header.

DL-cleanliness is a property of the **signature you chose**, not of the method —
re-run `robot validate-profile --profile DL` on any extract whose term file
changes. `support/build-imports.sh` does this automatically.

## Attribution required (CC-BY / ETSI)

Any published artifact that includes one of these sources must carry its
attribution.

| Source | License | Namespace |
|--------|---------|-----------|
| **QUDT** | CC-BY 4.0 | `http://qudt.org/schema/qudt/` |
| **GeoNames** ontology | CC-BY 3.0 | `https://www.geonames.org/ontology#` |
| **WHOW-KG** | CC-BY 4.0 | `https://w3id.org/whow/` |
| **SewerNet** v1.1 | CC-BY 4.0 | `http://sewernet.hsm.umontpellier.fr/SewerNet#` |
| **SAREF4WATR** | ETSI Software License | `https://saref.etsi.org/saref4watr/` |

## Permissive / open (attribution light or none)

| Source | License | Namespace |
|--------|---------|-----------|
| FOAF | CC-BY 1.0 | `http://xmlns.com/foaf/0.1/` |
| SOSA/SSN | W3C Software & Document License | `http://www.w3.org/ns/sosa/`, `.../ssn/` |
| PROV-O | W3C | `http://www.w3.org/ns/prov#` |
| OWL-Time | W3C | `http://www.w3.org/2006/time#` |
| GeoSPARQL | OGC (open) | `http://www.opengis.net/ont/geosparql#` |
| ENVO | CC0 (public domain) | `http://purl.obolibrary.org/obo/envo.owl` |
| ChEBI | CC-BY 4.0 — EMBL-EBI | `http://purl.obolibrary.org/obo/chebi.owl` |
| NCBITaxon | CC0 (public domain) — NCBI | `http://purl.obolibrary.org/obo/ncbitaxon.owl` |
| OntoAgent / OntoDerivation / OntoKin | MIT (The World Avatar) | `https://www.theworldavatar.com/kg/…` |

## Reference data (under `data/`)

Numeric corpora used to check a simulation, not axioms. Nothing here enters the
import closure or is read by `validate.sh` / `test-cqs.sh`.

| Source | Lives in | License | Attribution / notes |
|--------|----------|---------|---------------------|
| **BSM1 specification** — Pons M.N., Alex J., Benedetti L., Copp J.B., Gernaey K.V., Jeppsson U., Nopens I., Rosen C., Steyer J.P. and Vanrolleghem P.A. (2014) *Benchmark Simulation Model no. 1 (BSM1)*, IWA Task Group on Benchmarking of Control Strategies for WWTPs | `data/bsm1/parameters.json`, `steady_state.csv`, `reference_results.csv` | **None stated** — "Copyright © 2014" plus the ten author names, no licence grant | Parameter values and published results are transcribed with their section and appendix references; the PDF itself is cited, never redistributed. Cite the document in any publication using these numbers. |
| **BSM1 reference implementation** — Matlab/Simulink + C MEX distribution by Ulf Jeppsson, Christian Rosen and others, Dept of Industrial Electrical Engineering and Automation, Lund University. The models themselves are property of the IWA Task Group | `BSM1/` (**not committed** — see `.gitignore`) | **Academic-use letter, no redistribution grant** — "provided for free in a true academic spirit", 21 May 2009, conditional on feeding back errors, sharing resulting papers, and **acknowledging the Lund work in any publication it influences** | Consulted as the executable authority behind the published results. Two derived artifacts are committed: `data/bsm1/sensor_noise.csv.gz` (two of its 25 noise channels) and `data/bsm1/ring_test.csv` (summary statistics of the 2009 ring test). The acknowledgement obligation travels with them. |
| **BSM1 influent files** `Inf_dry_2006.txt`, `Inf_rain_2006.txt`, `Inf_strm_2006.txt` — originally Vanhooren & Nguyen (1996), adjusted by Copp (1999), distributed with BSM1 | `data/bsm1/` | **None stated** | Published by the IWA Task Group for implementing the benchmark. Verified canonical: the dry file reproduces the spec's Influent Quality Index exactly. |

None of the three carries a public licence, so none meets the bar for an `owl:imports`
or a vendored ontology subset. They are cited data kept for the reproduction target,
and would need a licence check before this repository is published with them. The Lund
distribution is the strictest of the three: its letter grants academic use only, so the
directory itself stays out of git and only summary artifacts derived from it are
committed.

## Conceptually mapped, NOT imported

Sources WaterFRAME learned from and re-expressed in its own BFO-grounded terms.
No axioms are copied and nothing enters the import closure, so no license
obligation is inherited — but the intellectual debt is real and recorded here.

| Source | License | Mapped into | Why not imported |
|--------|---------|-------------|------------------|
| **OntoCAPE 2.0**, `model/` package (`mathematical_model`, `process_model`, `process_unit_model`, `laws`) | GPL-3.0 — © 2009 Andreas Wiesner; OntoCAPE by Morbach, Wiesner & Marquardt, RWTH Aachen | `core/model.ttl` | Root metamodel conflicts with BFO (`Model ⊑ System`, `ModelVariable ⊑ Property`); upper level is OWL Full and reasoner-inconsistent; import closure carries dead `file:///C:/` paths and a defunct host. GPL-3.0 copyleft in the closure of a CC-BY ontology would also be a problem. See `docs/design notes/ontocape-mapping-decision.md`. |
| **SewerNet** v1.1 | CC-BY 4.0 | `bridges/sewernet.ttl`, `domain/sewer.ttl` | DOLCE-Lite dependency — a rival upper ontology on the core path. Kept as an optional standalone crosswalk. |
