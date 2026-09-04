# The removal numbers for every unit kind

- **type:** `wayfinder:research`
- **status:** closed
- **assignee:** claude (session 2026-09-04)
- **blocked by:** —
- **map:** [[map]]

## Question

[[h5-treatment-as-recovery-and-removal]] settles that a published table of typical
removal numbers hangs off a **kind** of process unit, keyed to the water-quality
parameter it is a removal of, with a plausible low and high and a citation. That design
admits a table for every unit kind the ontology defines; h5 itself only needs three.

This ticket collects the rest: for every process unit in `domain/treatment.ttl` — and for
any unit the two reference works describe that the ontology does not yet name — the
typical, low and high removal for each parameter, the flow recovery where the unit splits
its feed, and the citation each number came from.

The sources are the two reference works in the library rather than the primary literature:
Tchobanoglous et al. (2014), *Wastewater Engineering: Treatment and Resource Recovery*,
and Crittenden et al. (2022), *Stantec's Water Treatment*. Where they disagree, both are
reported with their page references; nothing is averaged.

The value runs past this map. Design optimisations over unit selection need a number for
every candidate that could stand in a slot, and a roster with holes silently rules out the
units that have them.

Findings land under `research/`, one file per group of units.

## Resolution

Three files under `research/`, one per group of units, with page-level citations
throughout and nothing averaged where the two works disagree:

- [`h16-separation-units.md`](research/h16-separation-units.md) — clarifiers, dissolved-air
  flotation, granular and membrane filtration, reverse osmosis, screens, grit removal.
- [`h16-biological-units.md`](research/h16-biological-units.md) — activated sludge in its
  variants, membrane bioreactors, biofilm processes, digesters.
- [`h16-mass-transfer-units.md`](research/h16-mass-transfer-units.md) — adsorption, ion
  exchange, stripping, disinfection.

Three findings shaped [[h5-treatment-as-recovery-and-removal]]:

**Some units are published as an effluent quality, not as a removal.** A membrane
bioreactor's tables give the water it produces because that number holds across a wide band
of feeds while the fraction does not. This is why h5 carries a capped reducer family
alongside the two fractional ones.

**Rejection is published by species, not by aggregate parameter.** Reverse osmosis has
numbers for nitrate, sulfate, chloride, total dissolved solids and total organic carbon,
and none for oxygen demand, total nitrogen or total phosphorus. A removal table therefore
cannot be keyed to the conservatives alone, which is why h5 keys on the water quality
parameter as the ordinary case.

**Several unit kinds have no published numbers at all.** Neither work reports removals for
adsorbers, ion exchange columns or stripping towers as a fraction of what arrives; the
primary clarifier's removal is a formula over detention time rather than a table. A roster
with holes is the honest state, and h5 publishes no table where the books publish no number.
