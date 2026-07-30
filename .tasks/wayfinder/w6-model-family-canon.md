# Establish the model-family canon

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** [[w2-bsm1-reference-corpus]], [[w5-reaction-network-domain]]
- **map:** [[map]]

## Question

`wf:ASM1Model`, `wf:CSTRModel`, `wf:PlugFlowModel`, `wf:TwoFilmTransferModel` and
`wf:TakacsSettlingModel` all carry `wf:provisional true`. They were sketched from OntoCAPE's
`process_unit_model` branch and have never been checked against the IWA Scientific and
Technical Report or the BSM references. BSM1 cannot be reproduced from sketches.

The domain to design, whole:

- **What a model family is.** ASM1 is a published, versioned, citable thing with a fixed
  state vector, a fixed process list and a default parameter set at a stated temperature. Is
  that a class, an individual, or both under punning? A specific tank's model is an instance
  *of* ASM1 with its own volume and parameters — what relates the two?
- **Provenance of a family.** ASM1 has an author, a year, a report, a correction history.
  `bridges/provenance.ttl` and the PROV-O extract exist. Does a family carry its citation the
  way `wf:SecondaryTreatmentStage` carries its `dc:source` ELI URI?
- **Default parameter sets.** ASM1 at 15 °C and at 20 °C are two published sets for one
  family. Where do they hang, and how does a tank's model override one?
- **Discretization as identity.** `wf:TakacsSettlingModel` is `wf:DiscretizedModel` and the
  layer count is called its defining configuration. Is a 10-layer Takács a different model
  from a 40-layer one, or the same model differently configured? `wf:ModelCell` and
  `wf:cellCount` already exist and take a position — confirm or change it.
- **Which families BSM1 actually needs**, and clear `wf:provisional` only on those. The rest
  stay provisional or are deleted; a sketch that nothing exercises is not carried forward.

Landing this domain means updating `core/model.ttl` against authoritative sources, competency
questions, negative controls, both gates green.
