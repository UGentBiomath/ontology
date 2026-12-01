# A vessel holds one inventory per component

- **type:** `wayfinder:grilling`
- **status:** closed
- **assignee:** claude
- **map:** [[map]]

## Question

A symbol is instantiated once per component when its quantity kind is one of the
concentration or rate kinds the tracked components stand under, or when genericity reaches
it along `wf:definedBy`. `wf:TANK_C` qualifies: grams per cubic metre is a mass density.
`wf:TANK_M` does not: grams is `quantitykind:Mass`, which is neutral, and a state symbol is
given by a law over its derivative rather than by a definition.

So a vessel carrying four substances gets four concentrations over one mass. `TANK_C = M/V`
then hands every substance the same number, and nothing reports it — the house builds,
runs seven days and holds four vessels between their floors and their weirs while its
inventories are wrong.

Every plant before the house stated its inventory as a concentration, which is why the rule
has held so far. An extent of a component — a mass, a load, a count — is neutral in kind
and generic in fact, and what marks one is undecided: genericity could travel backwards
from a derived symbol to the operands it is written over, or a symbol could say which
component it is an extent of, or the mass balance could be read per component from the
conservative it balances.

In the sibling `WaterFRAME` repository. Blocks [[h7-run-the-household]]: a trajectory whose
concentrations are wrong is not one to reason about.

## Resolution

**A vessel's inventory is a concentration, so the rule that was already there
resolves it.** `wf:TANK_M` is gone and `wf:TANK_C` is the state, with

    dC/dt = if V > 0 then Q_in (C_in - C) / V else 0

Both outlets carry the vessel's own concentration, so what they remove is
already in proportion to what is stored and cancels; only the volume balance
names what leaves. The state's unit is a mass density, which is what marks a
symbol as one per component, so the component axis lands where it belongs
without new vocabulary and without a compiler change. The house went from 8
states to 20 — four concentrations and a volume in each of four vessels.

`wf:TANK_M` was the only extensive state symbol in the repository; every other
family states its inventory as a concentration. The rule had never met a plant
that both tracked components and held an extent, because the four small tank
plants track no components at all and everything else is already intensive.

**The failure was not four equal numbers, it was four frozen ones.** `dM/dt`
compiled at component `None`, so its `C_in` and `C` leaves resolved to slots no
step instantiated; the compiler minted them holding zero and every vessel held
its initial inventory for the whole seven days. `_blind` seeded from the
definitions alone while `live()` reached through the balances too, so a slot
only a balance read could never be found blind. It now seeds from both, and
that mismatch is `BuildError: nothing feeds …`.

**`wf:TANK_r` is gone with it.** It was `0.0` in all eight places it was ever
valued, across all five plants, and its kind stands under
`quantitykind:MassConcentrationRateOfChange`, which the concentration axis does
not reach — marking it would have meant a new property, two new quantity kinds
and seven triples for a number that has never been anything but zero. A vessel
that reacts gets a biokinetic aspect, which already resolves per component.

Landed: `wf:VariableVolumeTank` rewritten in `ontology/domain/flowsheet.ttl`;
`M` and `r` variables, values and initial conditions stripped from
`tank.ttl`, `level-switch.ttl`, `priority.ttl`, `rationing.ttl` and
`household.ttl`, each vessel's initial condition now one `C(0) = 0 g/m3`
naming no component, which the language already reads as addressing every
component. `cq257` follows the guard to its new home, `cq265` is replaced by
its negative — a component balance names no outflow — and `cq343` asserts a
vessel's inventory reaches a mass density. Two pipeline tests: the house holds
four concentrations per vessel, and a family left deliberately half-generic
raises `BuildError`.

The blackwater tank ends the run at 375 g/m3 organic COD, 496 g/m3 total
nitrogen and 14 g/m3 total phosphorus, and 2.2 g/m3 TSS — the last because the
blackwater default set states no TSS, which `check` already reports as
"nothing states a number for TSS".
