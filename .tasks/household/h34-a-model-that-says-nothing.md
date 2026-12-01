# A model that says nothing about a substance

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude (h34 session, 2026-09-08)
- **blocked by:** [[h32-what-a-plant-tracks-when-nothing-reacts]]
- **map:** [[map]]

## Question

A removal is stated per substance. What does a unit do to the substances its removal table
never names?

Settled 2026-09-08: nothing. They pass through untouched — the house tracks four
constituents, the reverse osmosis skid publishes a rejection for total dissolved solids and
the membrane bioreactor an effluent ceiling for oxygen demand, and neither says anything
about the others. The water leaves carrying what it arrived with.

The pipeline does the opposite today. A `wf:FractionalReducer` instantiated over a roster of
four resolves `wf:RED_f` for the substance its table names and nothing for the other three;
each unnamed slot becomes `("unfed", None)` at `build.py:622`, and `check.py`'s `_unfed`
returns a `BLOCKING` finding — "no value at any tier, and nothing upstream, forcing or
controller supplies it". The model refuses to compile rather than leaving the substance alone.

- Where the pass-through is stated. A family declaring its own no-op default for `f` and
  `C_cap`, a rule in the compiler that a generic removal parameter defaults to the identity,
  or a claim on the plant that these are the substances no unit here touches.
- What the identity value is per family, and whether every family has one. A fractional
  reducer and a fractional separator pass through at `f = 0`; a capped reducer has no finite
  ceiling that means "unchanged", so `min(C_in, C_cap)` needs either an infinity or a
  different shape.
- What the check keeps. Blocking on a missing value is what caught real authoring errors, and
  a blanket default silences the case where a number was meant and forgotten. Whether a
  removal parameter is exempt from `_unfed` while every other parameter stays blocking, or
  whether something narrower distinguishes "deliberately not removed" from "not yet filled in".
- Whether it belongs on the graph side or in `WaterFRAME/waterframe/`. Every other tier
  decision in this map landed on the graph; this one currently has no graph-side vocabulary
  at all.

Overlaps [[h18-a-published-number-reaches-a-compiled-model]]: both are about a published
table meeting a compiled slot, and h18's filtering of rival sets decides which table is being
read before this ticket decides what its silences mean.

Around a reuse loop the pass-through is largely invisible until
[[h21-what-nothing-removes-accumulates]] lands: `wf:FixedCompositionSource` fixes what a
fixture drains regardless of what it was fed, so a substance that survives the whole train is
overwritten at the next fixture anyway.

Blocks [[h6-author-the-household-case]].

## Resolution

Settled 2026-09-08, in four parts.

**1. A published number reaches the slot for its substance.** The ticket said the compiler
resolves the substance a table names and leaves the others unfed. It did neither: a published
table says what it is about with `wf:forConservative` (a substance) or `wf:forParameter` (a
laboratory parameter), and `build.resolve` matched on `wf:forComponent` (a roster slot).
Nothing walked between them, so the four greywater numbers all extracted keyed to nothing and
offered themselves for every slot alike. `build._addresses` now matches a value's substance
against the `wf:quantifiesConservative` of the slot's symbol. The match is on the substance
and not on the scale it is read against, so a number about organic COD does not answer a slot
holding biodegradable COD even though both are grams of COD. A laboratory parameter answers no
slot at all until a plant tracks one for it, which is what makes a table of membrane
rejections silent about a house carrying nitrogen and phosphorus. `_narrowness` counts a
substance as the same coordinate a component is, so a number naming one beats a number naming
neither, and a number naming neither still means every substance.

**2. A parameter symbol says what it stands at when nothing states it.**
`wf:standsAtWhenUnstated`, ranging where `wf:definedBy` ranges — an expression, a symbol or a
number — and read only where no parameter set answers at any tier. One mechanism, four
families:

| family | symbol | stands at |
|---|---|---|
| fractional reducer | `wf:RED_f` | `0` |
| fractional separator | `wf:SEP_f` | `1 - r` |
| capped reducer | `wf:CAP_C_cap` | `wf:CAP_C_in` |
| fixed-composition source | `wf:SRC_C_out` | `wf:SRC_C_in` |

The separator's is not zero. A separator divides the flow, so a constituent it does nothing to
still has to go somewhere, and it goes where the water goes: the share of its mass in the
reject is the share of the flow in the reject. Zero would send all of it to the product and
concentrate it there, which is a separation. The capped reducer's ceiling for a substance it
never mentions is what arrived, and `min(C_in, C_in)` is `C_in` — no infinity to write.

**3. The fixed composition was a shorthand, not a law.** `wf:FixedCompositionSource` declared
no inlet composition, and `premise.ttl` drew the conclusion that a constituent no unit removes
cannot accumulate around a reuse loop in this family. That was a modelling convenience read as
a constraint. The family now declares `wf:SRC_C_in` and `wf:SRC_C_out` stands at it: a fixture
fixes the concentration of each constituent its characterisation names — a measured drain
composition already includes what the supply brought — and adds nothing to the rest, which
leave at the concentration they arrived at. `examples/rationing.ttl` wires the two fixture
inlets to carry a composition; the mains connections have no inlet, so their `SRC_C_in` is a
dead slot beside the `SRC_Q_demand` that was already one.

**4. What still catches a forgotten number.** The agreed rule was that a set naming a
substance for one symbol and omitting it for another is an omission. It cannot fire: every
shipped family declares exactly one substance-indexed removal symbol, so there is no second
symbol to omit it for. Replaced with something that does fire — `check._unstated` reports, per
model, the substances no set states a number for and the family's own algebra answered for.
Not an error; the file that forgot a removal and the file that meant to state none read the
same, and the list is where the difference shows. `_unfed` is unchanged and still blocking.

**Proof.** `cq330` (what each family says silence comes to, four rows) and `cq331` (a computed
quantity states no unstated value). Ten tests in `tests/test_unstated.py`; the substance match
and the fallback were each mutated and each broke the test that names it. 331 CQs,
`./test-cqs.sh` and `./validate.sh` green, pipeline suite green with the golden extract
regenerated — 252 pure insertions, no number moved.

**Consequences.** [[h21-what-nothing-removes-accumulates]] narrows: its motivating case, salt
concentrating around a loop the reverse osmosis is there to break, is now expressible.
[[h20-a-fixture-default-says-what-it-is-about]] gains teeth: a value on `wf:SRC_C_out` naming
no substance is no longer merely unguarded, it now claims every substance the plant tracks.
