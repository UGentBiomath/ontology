# 4. Geography is places a system is located in, not systems

Date: 2026-10-29

## Status

Accepted. Supersedes the "neighbourhood" of the urban network demo's glossary (a set of
premises under one rain gauge) and moves `wf:hasRoofArea` / `wf:hasRunoffCoefficient`
off `wf:Premise`.

## Context

The urban network demo (main repo, `working-docs/wayfinder/urban-network-demo/`, ticket
"Neighbourhood area and rain gauge", `tickets/11-neighbourhood-area-rain-gauge.md`)
needs one rain series to apply over many roofs and paved surfaces, including premises a
population derives and nobody authors. The graph had no area or catchment class: only
`wf:Geometry` in `sewer.ttl`, and forcings bound one by one to model ports or variables.

The literature (`research/urban-catchment-ontologies.md` beside that ticket) treats an
urban sewershed as contributing surfaces plus a network, identified by its outlet
(HY_Features). SWMM assigns rain per subcatchment, independently of drainage. None of
the RDF vocabularies surveyed has a first-class surface draining to an inlet.

Three options were on the table:

- make the neighbourhood a `wf:System` and have rain, populations and binning walk
  system parthood;
- locate everything with coordinates and GeoSPARQL topology;
- a separate partonomy of places, linked to systems by location and holding no
  coordinates.

## Decision

- **`wf:Place` ⊑ BFO site** (`BFO_0000029`), `skos:relatedMatch geo:Feature`. Places nest
  by `wf:partOf`. A system or surface is linked to a place by BFO *located in*
  (`BFO_0000171`), and that location passes down its parts. A place is not a system. A
  geometry is optional and the build never reads one.
- **`wf:Neighbourhood` ⊑ Place**, with nothing more to it.
- **`wf:Catchment` ⊑ Place** with exactly one `wf:hasOutlet`, `skos:closeMatch
  hyf:HY_Catchment`. Its contents are whatever conveys to the outlet, or whatever the
  modeller names. Named contents count, and a disagreement with the flow is a warning.
  A catchment whose outlet conveys to another's is part of it.
- **`wf:Surface` ⊑ Subsystem** bears plan-area and runoff-coefficient qualities (the world
  side). Model parameters point at those qualities with `wf:representsQuantity` (the
  model side). A roof is a surface that is part of its premise.
- **A rain forcing names a place** through `sosa:hasUltimateFeatureOfInterest`, and a
  gauge is an optional `sosa:Sample`. Each surface takes the forcing of its nearest
  enclosing place. Two different forcings reaching one surface through places where
  neither contains the other is an error.
- Alignments to `hyf:`, CityGML and SWMM are SKOS annotations only. These vocabularies
  are experimental or unofficial, so none are `owl:imports`.

## Consequences

- Places can overlap: a premise may sit in a neighbourhood, a city and two nested
  catchments at once. This is why the conflict rule exists, and why the same forcing
  reached by two routes is fine.
- A model can be built without coordinates. Adding geometry later enriches the graph
  but changes nothing the build derives.
- Populations name the place their premises are located in and, separately, the system
  they join. Archetype runs are keyed by forcing and sewer inlet, so places that differ
  only in bin counts share runs.
- A catchment's contents may disagree with the flow when they are named. The flow is
  then a check, not the source of truth.
- `wf:TimeSeries` (an IAO information entity) now uses a SOSA property. Bridging the
  two properly is left open.
