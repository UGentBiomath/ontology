# A vessel holds one inventory per component

- **type:** `wayfinder:grilling`
- **status:** open
- **assignee:** _unclaimed_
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
