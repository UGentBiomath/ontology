# Design the model-expression domain

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (session 2026-08-06)
- **blocked by:** —
- **map:** [[map]]

## Question

A model's equations have nowhere to live. `core/model.ttl` names laws (`wf:MonodGrowthLaw`,
`wf:MassBalanceLaw`, `wf:TwoFilmTransferLaw`) but a law instance carries no content: nothing
says what it computes, what it reads, or how. The graph can say a tank applies Monod growth
and cannot say what Monod growth *is*.

The scope is fixed (see the map's locked decisions): **balances and rate laws are declared in
RDF; the solver stays in Python.** A tree says what an equation is; the integrator, the tear
strategy and the linear algebra that consume it are code.

The domain to design, whole:

- **What an expression is made of.** OntoCAPE's `supporting_concepts/mathematical_relation`
  reifies a binary AST — `Node`/`InternalNode`/`Leaf`/`RootNode`, `Operator` split into
  binary/unary/functional/relational, `hasLeftChild`/`hasRightChild`/`hasParent`. Ten classes,
  six properties. Adopt the shape, or is there a leaner one for the operator set BSM1 needs?
- **What a leaf refers to.** A leaf is a literal, or a symbol declaration
  (`wf:SymbolDeclaration`), or something else. The symbol case is the join to everything w6
  landed, and it is what makes "what does this rate depend on?" a query rather than a comment.
- **What an expression is attached to.** A rate law computes a process rate; a balance computes
  a derivative of a state. Both need a left-hand side, and a derivative is not currently
  expressible at all.
- **Where an expression is declared.** On the family, once — the same factoring that put
  symbols and composition on `wf:ModelFamily` rather than per tank. Confirm this holds for
  balances, whose left-hand side is per-component and whose flow terms are per-unit.
- **The operator roster.** BSM1 needs `+ − × ÷ ^`, `exp`, `min`, `max`. Enumerated
  individuals, or an open class? An open roster the compiler does not implement is a runtime
  failure the graph claimed was fine.
- **Dimensional soundness.** Every leaf carries a unit through its symbol. An expression tree
  is therefore dimensionally checkable by SHACL or by the harness — a real check, and the
  first one that would catch a transcription error before a run rather than after.

Landing this domain means a module, competency questions, negative controls, both gates green.

## Established before this ticket opened

From the [[w5-reaction-network-domain]] grilling, 2026-08-06 (JD):

- **The DL problem is not inherited.** `mathematical_relation.owl` + `binary_tree.owl`,
  stripped of their imports and merged, pass `robot validate-profile --profile DL` clean:
  *"Ontology and imports closure in profile"*. OntoCAPE's known inconsistency lives in its
  root metamodel and `fundamental_concepts`, which the tree reaches only through its import
  chain. Re-expressing natively — the standing convention for OntoCAPE borrowings — leaves it
  behind. Source to read: `drafts/research/ontologies/ontoCAPE/OntoCAPE/supporting_concepts/`
  `mathematical_relation/` and `meta_model/data_structures/binary_tree.owl`.
- **The volume is affordable because families factor it.** Declared per family rather than per
  tank, all of BSM1 is roughly fifteen trees and ~150 nodes: ASM1's eight rate laws, the CSTR
  balance, Takács's flux terms, two-film transfer. Not thousands.
- **The compiler is the real cost.** Walking a tree per timestep is not viable; the tree is
  compiled once at pipeline time into a callable. For the operator set above that is on the
  order of 150 lines, and it is [[w9-executable-binding-domain]]'s to build, not this ticket's.

## Why this ticket exists

It was cut out of [[w5-reaction-network-domain]], which cannot place a stoichiometric
coefficient until the expression vocabulary exists. w5 now blocks on it.

## Resolution

Grilling, 2026-08-06 (JD). Fifteen questions over four rounds; the module landed in the same
session.

**Expression trees are ABox, not TBox.** They are individuals shipped with a family, so the DL
profile check bites only on the dozen classes and properties the module declares. That removed
most of the pressure to follow OntoCAPE's shape closely.

**The shape is adopted as an idea, not as a structure.** OntoCAPE reifies a binary tree — ten
classes, eight properties, `Node`/`RootNode`/`InternalNode`/`Leaf` plus a `hasParent` inverse.
All of that is dropped. What lands is `wf:Expression`, a closed operator roster, and three
operand properties: `wf:operand` (unordered, for the commutative-associative operators) and
`wf:leftOperand`/`wf:rightOperand` for the two that need order. Order sensitivity is a fact
about the operator, enforced by SHACL, rather than a convention every author has to honour.
Dropping `hasParent` also makes a shared subtree — `S_S/(K_S+S_S)` reused across three ASM1
rates — legal and harmless rather than ambiguous.

The n-ary decision is driven by one case: the CSTR balance's right-hand side is a sum of
eleven stoichiometry×rate terms, which a binary tree writes as ten nested `+` nodes.

**`wf:operand` is a subproperty of `wf:hasPart`.** Consistent with everything else in
`core/model.ttl`, and it buys the operand closure under OWL-RL plus `wf:appliesLaw`'s existing
property chain reaching *into* expressions — a plant model reaches a law applied by a subtree
several levels down with nobody asserting it. The standing hazard is stated in the file: no OWL
cardinality restriction on `wf:operand`, ever. Arity is SHACL's job, which the transitivity
does not touch.

**A symbol is the leaf.** `wf:operand` ranges over the union of `wf:Expression`,
`wf:SymbolDeclaration` and `qudt:QuantityValue`. No leaf class. A literal operand is a value
node carrying `wf:numericValue` + `wf:hasUnit` and no `wf:valueOf` — a number with no subject,
the pattern `wf:WaterDensity_20C` and `wf:CompositionCoefficient` already use. Every operand
therefore reaches a unit by one route or the other, which is what makes the dimensional check a
single rule rather than three.

**The definiendum is the RDF subject.** No `Equation` class and no `definiendum` property: the
tree hangs off the thing it defines and the left-hand side is implicit in the attachment point.

**The CSTR is a family with five symbols and one equation.** This was the sharpest question in
the ticket. `dX_i/dt = (Q_in/V)(X_in,i − X_i) + r_i` is generic over *i*, and a plain tree
cannot quantify over a state vector — so either the balance leaves RDF for the compiler, or
something binds. It binds: `wf:CSTR` declares `C`, `C_in`, `Q`, `V`, `r` the way ASM1 declares
S_NH, and carries the one equation over them. "For each component" is then a single triple
relating the CSTR aspect model to the ASM1 aspect model's state roster — not a lambda, not a
template. The binding's exact shape is [[w9-executable-binding-domain]]'s; this module leaves
the hook. `wf:TimeDerivative` is minted for the left-hand side, named for what it is: a spatial
sibling is a new class later, not a refactor, and an unused independent-variable slot on every
balance pays rent for a case that may never arrive.

**`wf:Law` demotes to a classifier.** The content is the tree, so a law is a recognisable
*form* an expression has, not a container for one — keeping both would give every rate two
homes and let them disagree. `wf:Law` spans both sorts of head, since Monod growth is a bare
rate and mass balance is derivative-headed. `wf:appliesLawDirectly` retargets to the
expression; the plant-level query survives via the property chain. Retargeting axioms live in
`core/expression.ttl`, not in `core/model.ttl` — otherwise the two modules import each other.
`core/model.ttl:580` already sets that precedent for `qudt:quantityValue`.

**The roster is closed and larger than BSM1 needs.** Walking BSM1 turned up no powers at all —
the eight ASM1 rates are sums, products and quotients, Takács is exp/min/max, and AE, PE, EQI,
OCI and sludge production are weighted sums and integrals. The initial recommendation was to
cut `^` on that basis and JD overruled it: if an operator is three triples and three lines of
compiler, implement it outright. The same argument then set the boundary — the binding
constraint is not cost to compile but cost to *integrate*, so smooth operators come in freely,
and `min`/`max` are accepted as the two non-smooth ones Takács forces.

**`if` is in, by JD's call, and it makes the language two-sorted.** A use case outside BSM1 has
a controller switching units on and off against a condition. That is a hybrid system with mode
switching, not a rough patch of right-hand side, and the honest treatment is event detection —
halt the integrator at the crossing, switch mode, restart. The concern was raised and
reaffirmed; what the design does about it is the root-function decision below. Relational
operators come in with `if`,
so expressions now have a numeric sort and a boolean sort. `wf:BooleanExpression` is disjoint
from `wf:Expression`, which is what makes the dimensional check *total*: every numeric
expression has a dimension, and boolean ones sit outside the function's domain rather than
being a branch inside it. Final roster, sixteen: `+ − × ÷ ^ exp min max` numeric,
`< ≤ = ≥ >` relational, `and or not` boolean, `if` crossing sorts.

**A condition must bottom out in relationals, so the event function is free.** `lhs − rhs` is a
root function by construction, derivable mechanically by the compiler with nothing extra in the
graph. This works *only* because a condition is a structured tree rather than an opaque string,
and it is the clearest payoff the tree design has. Explicit event declaration — hysteresis,
minimum dwell — is real and deliberately excluded: those are properties of the controller, so
they belong to [[w8-control-and-actuation-domain]]. The seam is marked in
`core/expression.ttl` at `wf:IfOperator` so w8 can find it.

**The dimensional check reaches further than it could have, and that cost a retrofit.** QUDT
dimension vectors are parseable IRIs (`A0E0L-3I0M1H0T0D0`), so dimension algebra is vector
arithmetic over eight exponents. But [[w3-numeric-grounding-domain]] substance-qualified only
the *ratio* units, where the dimension vector is null and useless. Concentrations were left
plain: ASM1's `S_S` and `S_NH` are both `unit:GM-PER-M3`, one on the COD scale and one on the
N scale, and nothing told them apart — so a dimensional check would have accepted `S_NH`
wherever `S_S` belonged, which is the transcription error people actually make in a Petersen
matrix. Substance-qualified concentration units are therefore minted here and the plant TTL and
`instances_model.ttl` retrofitted onto them. Substance becomes a real axis alongside the eight,
and one arithmetic serves both this check and the CBIM continuity check.

The check splits: SHACL takes the structural precondition (every operand reaches a unit, no
untyped leaves), the harness takes the propagation, because unit algebra is arithmetic and w3
already drew the line that the reasoner never touches it. The propagation lives in `support/`
and is invoked from `test-cqs.sh`. Shapes are hand-verified by mutation, as in w4 and w7;
[[w13-shape-regression-harness]] back-fills the regression contract for all of them and this
ticket does not wait on it.

**Delivered.** `core/expression.ttl`; substance-qualified concentration units in
`core/units.ttl`; `shapes/expression-shapes.ttl`; `tests/instances_expression.ttl` carrying
ASM1's aerobic growth rate, the CSTR balance, the two-film term and one `if`; ten CQs
(`cq116`–`cq125`), six of them negative; the dimensional checker in `support/`. Both gates
green.
