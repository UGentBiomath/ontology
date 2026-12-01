# Land Spriet's faithful-concretisation rule as a flowsheet check

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** jeandavidt (this session)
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

## Resolution

**The rule is implemented, and not in the ontology.** It is enforced where a flowsheet becomes
equations, by the wiring rule in `build`: a stream joins an upstream outlet port to a downstream
inlet port, and their variables are matched by **quantity kind and substance**, never by symbol
name. A variable no upstream port supplies is unfed; an unfed variable an equation reads is an
error and the flowsheet does not build. Replace a unit's model with one that reads a quantity the
plant does not supply, or one that stops supplying a quantity downstream reads, and that error is
what reports it. Nothing here needed minting.

**"The same interface" means the same quantities, not the same symbols.** Matching on what a
number *is* rather than on what it is called is what lets ASM1's reactors hand the Takács settler
concentrations of the same components under different symbols with no conversion between them.
Symbol identity was considered and rejected: it would forbid that join and force a conversion
table at every family boundary.

**The subject of a substitution claim was not minted, because there is none to have.** A pairwise
"model B may stand in for model A" needs both in one graph. `.tasks/design-studies/` decided a
candidate flowsheet is a whole world and two candidate worlds are never loaded together, so the
pair never co-exists. The substitution that *is* real — swapping the model a unit is built to —
has the flowsheet as its subject, and the flowsheet is what the wiring rule reads.

**BSM1's one candidate substitution is faithful by construction.** Cells are shape and never
variables, so the ten-layer settler and a lumped one declare the same symbols and the same ports
and differ in `wf:cellCount` alone.

**`wf:portModeledBy` is a second axis, and the substitution preserves it for free.** World↔model at
one boundary, deliberately not one-to-one. `build` reaches a model port only through the physical
port, so a replacement that drops a mapped port disconnects the stream and unfeeds the downstream
variable — the same error, no separate rule.

**The interface machinery stays.** `wf:ModelInterface` and its mappings have no instances in
`ontology/examples/bsm1-plant.ttl`; they carry the case the wiring rule cannot see, where two
models agree on quantity kind and disagree on composition, and `cq27` holds that case to a mass
balance. `wf:ModelInterface`'s comment now says BSM1 declares none.

### What landed

- `docs/design notes/modelling-vocabulary-anchor.md` — the *system as an interface* paragraph now
  states the rule and its enforcement instead of deferring to this ticket.
- `ontology/core/model.ttl` — section 10's block comment carries what a port is matched on and
  what that makes replaceable; `wf:ModelInterface` records that BSM1 declares none.

No terms minted, no shapes added, no CQs added. Both gates green.
