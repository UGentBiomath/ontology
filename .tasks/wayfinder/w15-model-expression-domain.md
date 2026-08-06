# Design the model-expression domain

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
