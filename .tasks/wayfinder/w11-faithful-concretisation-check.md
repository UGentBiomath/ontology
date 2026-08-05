# Land Spriet's faithful-concretisation rule as a flowsheet check

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
- **blocked by:** —
- **map:** [[map]]

## Question

Spriet & Vansteenkiste (1982) treat a system as *an interface*: what a model is, for the
purpose of composing it with others, is the set of variables it exposes at its boundaries. A
concretisation — replacing one model by a more detailed one — is faithful only when the
replacement exposes the same interface. Substitute a ten-layer settler for a lumped one and
the flowsheet must not notice.

[[w6-model-family-canon]] anchored the rule and deliberately did not implement it: it
constrains ports and the flowsheet that connects them, not the model canon.
`ontology/core/model.ttl` now has everything the check would read — `wf:ModelPort`,
`wf:portVariable`, `wf:declaredAs` out to the family symbol, `wf:ModelInterface` — and nothing
that states the rule.

The domain to design, whole:

- **What "the same interface" means** when two models conform to different families. Same
  symbols? Same quantity kinds? Same conservatives, i.e. the CBIM continuity cq27 already
  checks, hoisted from a single interface to a substitution?
- **Where it belongs.** A SHACL shape over a flowsheet is the obvious home, but a rule about
  *substitutability* has no subject until someone proposes a substitution. Is the subject a
  pair of models, a port, or a declared claim that one model may stand in for another?
- **Whether BSM1 exercises it at all.** The settler is the only unit with an obvious lumped
  alternative. If nothing in the destination proposes a substitution, the honest answer may be
  that the rule is documented and not implemented — in which case say so and close.
- **The relationship to `wf:portModeledBy`.** A physical port already matches a model port
  (cq37). Does the concretisation rule generalise that, or is it a separate axis?

## What [[w1-bsm1-in-todays-vocabulary]] hit

Every SHACL violation the prototype produced — 14, all one shape — is
`wf:VariableMappingKindShape` failing on the settler's variables, because the check reaches a
model variable's quantity kind only through `wf:representsStateVariable`, i.e. through a
world-side quality. A per-layer variable has no world-side quality to point at. **A model
variable that stands for nothing physical is unverifiable**, and a concretisation that adds
detail adds exactly such variables — which is this ticket's subject seen from the check side.
