#!/usr/bin/env python3
"""Emit ontology/examples/household.ttl and the demand series it reads.

The house is one topology among many the same parts can be wired into, so its
layout is held here as data — the vessels, fixtures, junctions, rationing chains
and switches — and the Turtle is printed from it. Editing a table and re-running
gives a different house; editing the Turtle by hand does not.

Run from anywhere; both outputs are written next to this repository's ontology.
"""
from __future__ import annotations

import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "ontology"
OUT = ROOT / "examples/household.ttl"
CSV = ROOT / "examples/household-demand.csv"

L: list[str] = []


def w(s: str = "") -> None:
    L.append(s)


# ---------------------------------------------------------------------------
# The scenario's numbers
# ---------------------------------------------------------------------------

#: Daily volume drawn by each fixture, m3/d, for a four-person household.
DEMAND = {
    "shower": 0.260,        # 65.1 L/use, four uses a day
    "bsink": 0.048,         # 2 L per wash, six washes each
    "washer": 0.050,        # one 50 L load a day
    "dish": 0.023,          # 23.1 L/load, one load a day
    "ksink": 0.030,
    "toilet": 0.120,        # 6 L/flush, five flushes each
    "clean": 0.010,
    "garden": 0.100,
}

#: When in the day each fixture draws, as 24 hourly weights.
PROFILE = {
    "shower": [0, 0, 0, 0, 0, 1, 3, 4, 2, 1, 0, 0, 0, 0, 0, 0, 1, 2, 3, 3, 2, 1, 0, 0],
    "bsink":  [0, 0, 0, 0, 0, 1, 2, 3, 2, 1, 1, 1, 2, 1, 1, 1, 1, 2, 3, 3, 2, 1, 0, 0],
    "washer": [0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 3, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    "dish":   [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 2, 3, 1, 0, 0],
    "ksink":  [0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 1, 1, 3, 2, 1, 1, 1, 2, 3, 3, 2, 1, 0, 0],
    "toilet": [0, 0, 0, 0, 0, 1, 3, 4, 3, 2, 1, 1, 2, 2, 1, 1, 1, 2, 3, 3, 2, 1, 0, 0],
    "clean":  [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "garden": [0, 0, 0, 0, 0, 0, 2, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 2, 0, 0, 0],
}

COLUMN = {
    "shower": "Q_shower", "bsink": "Q_bathroomSink", "washer": "Q_washer",
    "dish": "Q_dishwasher", "ksink": "Q_kitchenSink", "toilet": "Q_toilet",
    "clean": "Q_cleaning", "garden": "Q_garden",
}

#: Vessel: working volume, floor, outlet cap, plan area — m3, m3, m3/d, m2.
TANKS = {
    "rwt": dict(cls="wf:StorageVessel", label="Rainwater storage tank",
                medium="wf:Rainwater", v_max=5.0, v_min=0.05, q_max=10.0, area=2.5),
    "pwt": dict(cls="wf:StorageVessel", label="Potable water storage tank",
                medium="wf:PotableWater", v_max=2.0, v_min=0.05, q_max=5.0, area=1.5),
    "pgt": dict(cls="wf:StorageVessel", label="Purified greywater storage tank",
                medium="wf:ReclaimedWater", v_max=1.0, v_min=0.02, q_max=5.0, area=1.0),
    "bwt": dict(cls="wf:StorageVessel", label="Blackwater storage tank",
                medium="wf:Blackwater", v_max=1.5, v_min=0.02, q_max=5.0, area=1.0),
}

#: Initial fill of each vessel, m3.
V0 = {"rwt": 3.0, "pwt": 1.8, "pgt": 0.6, "bwt": 0.3}

COMPONENTS = ["wf:OrganicCOD", "wf:TotalNitrogen", "wf:TotalPhosphorus", "wf:TSS"]

#: What the roof delivers, and what it carries, at the cut.
RAIN_Q = 0.20
RAIN_C = {"wf:OrganicCOD": 20.0, "wf:TotalNitrogen": 1.5,
          "wf:TotalPhosphorus": 0.15, "wf:TSS": 25.0}

FIXTURES = {
    "shower": ("wf:Shower", "Bath and shower", "wf:Greywater"),
    "bsink": ("wf:Sink", "Bathroom sink", "wf:Greywater"),
    "washer": ("wf:WashingMachine", "Washing machine", "wf:Greywater"),
    "dish": ("wf:Dishwasher", "Dishwasher", "wf:Greywater"),
    "ksink": ("wf:Sink", "Kitchen sink", "wf:Greywater"),
    "toilet": ("wf:Toilet", "Toilet", "wf:Blackwater"),
    "clean": ("wf:Sink", "Utility sink", "wf:Greywater"),
    "garden": ("wf:GardenTap", "Garden tap", None),
}

#: Fixtures on a junction, with the medium of each of the junction's two inlets.
JUNCTIONS = {
    "shower": ("wf:ReclaimedWater", "wf:PotableWater"),
    "bsink": ("wf:ReclaimedWater", "wf:PotableWater"),
    "washer": ("wf:ReclaimedWater", "wf:PotableWater"),
    "dish": ("wf:ReclaimedWater", "wf:PotableWater"),
    "toilet": ("wf:ReclaimedWater", "wf:PotableWater"),
    "clean": ("wf:Rainwater", "wf:PotableWater"),
}

#: Every switch: the vessel it reads, the threshold, the band, and the two rates.
SWITCHES = {
    "roSkid": dict(label="Reverse osmosis skid switch", tank="pwt",
                   v_on=1.5, band=0.5, q_lo=1.0, q_hi=0.0),
    "tanker": dict(label="Delivery tanker switch", tank="pwt",
                   v_on=0.4, band=1.6, q_lo=4.0, q_hi=0.0),
    "topUp": dict(label="Greywater tank top-up switch", tank="pgt",
                  v_on=0.3, band=0.7, q_lo=1.0, q_hi=0.0),
    "bwDrain": dict(label="Blackwater drain switch", tank="bwt",
                    v_on=0.5, band=0.9, q_lo=0.0, q_hi=2.0),
}

# ---------------------------------------------------------------------------
# Family shapes: which symbols a model of each family carries, and its ports
# ---------------------------------------------------------------------------

TANK_SYMS = ["Q_in", "C_in", "Q_out", "A", "r", "V_min", "V_max", "Q_max",
             "V", "M", "C", "h", "Q_draw", "Q_over"]
RAT_SYMS = ["Q_in", "C", "Q_ask_a", "Q_ask_b", "Q_ask", "Q_a", "Q_b", "C_a", "C_b"]
PRI_SYMS = ["Q_demand", "Q_a", "Q_b", "C_a", "C_b", "Q_ask_b", "Q_out", "C_out"]
MIX_SYMS = ["Q_a", "Q_b", "C_a", "C_b", "Q_out", "C_out"]
SRC_SYMS = ["Q_demand", "Q_in", "C_in", "C_out", "Q_out"]
SEP_SYMS = ["Q_in", "C_in", "r", "f", "Q_product", "Q_reject", "C_product", "C_reject"]
CAP_SYMS = ["Q_in", "C_in", "C_cap", "Q_out", "C_out"]
LSF_SYMS = ["V", "V_on", "V_band", "Q_lo", "Q_hi", "Q"]

parts: list[str] = []
submodels: list[str] = []


def n(x: str) -> str:
    return f"wf:hh_{x}"


# ---------------------------------------------------------------------------
# World-side emitters
# ---------------------------------------------------------------------------

def world(iid, cls, label, inlets=(), outlets=(), function=None, extra=()):
    """One node of the flowsheet, its function, and the process that realises it."""
    parts.append(n(iid))
    submodels.append(n(f"{iid}_model"))
    w(f"{n(iid)} a {cls} ;")
    w(f'    rdfs:label "{label}"@en ;')
    if function:
        w(f"    wf:hasFunction {n(iid + '_function')} ;")
    for line in extra:
        w(f"    {line} ;")
    if inlets:
        w("    wf:hasInletPort " + ", ".join(n(f"{iid}_{p}") for p, *_ in inlets) + " ;")
    if outlets:
        w("    wf:hasOutletPort " + ", ".join(n(f"{iid}_{p}") for p, *_ in outlets) + " ;")
    w(f"    wf:isModeledBy {n(iid + '_model')} .")
    w()
    if function:
        fcls, flabel, pcls, plabel = function
        w(f"{n(iid + '_function')} a {fcls} ;")
        w(f'    rdfs:label "{flabel}"@en ;')
        w(f"    obo:BFO_0000054 {n(iid + '_process')} .")
        w(f"{n(iid + '_process')} a {pcls} ;")
        w(f'    rdfs:label "{plabel}"@en .')
        w()
    for name, label_, medium in list(inlets) + list(outlets):
        kind = "wf:InletPort" if (name, label_, medium) in list(inlets) else "wf:OutletPort"
        w(f"{n(f'{iid}_{name}')} a {kind} ; rdfs:label \"{label_}\"@en ;")
        if medium:
            w(f"    wf:accepts {medium} ;")
        w(f"    wf:portModeledBy {n(f'{iid}_m{name[0].upper() + name[1:]}')} .")
    w()


def stream(iid, label, medium, source, target, rank=None):
    w(f"{n(iid)} a wf:Stream ;")
    w(f'    rdfs:label "{label}"@en ;')
    if medium:
        w(f"    wf:hasMedium {medium} ;")
    w(f"    wf:hasSourcePort {n(source)} ;")
    if rank is not None:
        w(f"    wf:hasTargetPort {n(target)} ;")
        w(f"    wf:supplyRank {rank} .")
    else:
        w(f"    wf:hasTargetPort {n(target)} .")
    w()


def magnitude(iid, label, kind, value, unit):
    w(f"{n(iid)} a obo:BFO_0000019 ;")
    w(f'    rdfs:label "{label}"@en ;')
    w(f"    wf:hasQuantityKind {kind} ;")
    w(f"    qudt:quantityValue {n(iid + '_val')} .")
    w(f"{n(iid + '_val')} a qudt:QuantityValue ;")
    w(f'    rdfs:label "{value} {unit.split(":")[-1]}"@en ;')
    w(f"    wf:numericValue {value} ; wf:hasUnit {unit} .")
    w()


# ---------------------------------------------------------------------------
# Model-side emitters
# ---------------------------------------------------------------------------

def model(iid, family, label, prefix, syms, ports, laws=(), process=True,
          writes=None, reads=None, unit_of=None):
    """A unit model: the family it conforms to, its ports and its variables.

    ``writes`` and ``reads`` map a symbol's short name to the model variable it
    supplies or consults.
    """
    writes = writes or {}
    reads = reads or {}
    w(f"{n(iid + '_model')} a wf:MathematicalModel ;")
    w(f'    rdfs:label "{label}"@en ;')
    w(f"    wf:conformsTo {family} ;")
    w(f"    wf:modelOf {n(unit_of or iid)} ;")
    if process:
        w(f"    wf:modelOfProcess {n((unit_of or iid) + '_process')} ;")
    if laws:
        w("    wf:appliesLawDirectly " + ", ".join(laws) + " ;")
    if ports:
        w("    wf:hasModelPort " + ", ".join(n(f"{iid}_m{p}") for p, *_ in ports) + " ;")
    w("    wf:hasModelVariable " + ",\n                        ".join(
        n(f"{iid}_{s}") for s in syms) + " .")
    w()
    for pname, direction, plabel, pvars in ports:
        kind = "wf:ModelInletPort" if direction == "in" else "wf:ModelOutletPort"
        w(f"{n(f'{iid}_m{pname}')} a {kind} ; rdfs:label \"{plabel}\"@en ;")
        w("    wf:portVariable " + ", ".join(n(f"{iid}_{v}") for v in pvars) + " .")
    w()
    for s in syms:
        w(f"{n(f'{iid}_{s}')} a wf:ModelVariable ; "
          f'rdfs:label "{s} of {label.rsplit(" model", 1)[0].lower()}"@en ;')
        tail = ""
        if s in writes:
            tail = f" ;\n    wf:writesVariable {writes[s]}"
        if s in reads:
            tail = f" ;\n    wf:readsVariable {reads[s]}"
        w(f"    wf:declaredAs wf:{prefix}_{s}{tail} .")
    w()


def pset(iid, label, for_model, values, tier="wf:InstanceParameterSet"):
    """One parameter set and the values it hands over.

    ``values`` are (localName, symbol, number, unit, conservative|None, label).
    """
    w(f"{n(iid)} a {tier} ;")
    w(f'    rdfs:label "{label}"@en ;')
    w(f"    wf:parameterSetFor {for_model} ;")
    w("    wf:hasParameterValue " + ", ".join(n(v[0]) for v in values) + " .")
    w()
    for name, symbol, number, unit, conservative, vlabel in values:
        w(f"{n(name)} a qudt:QuantityValue ;")
        w(f'    rdfs:label "{vlabel}"@en ;')
        w(f"    wf:forSymbol {symbol} ;")
        if conservative:
            w(f"    wf:forConservative {conservative} ;")
        w(f"    wf:numericValue {number} ; wf:hasUnit {unit} .")
        w()


# ===========================================================================
# 0. Header
# ===========================================================================

w("""@prefix obo:  <http://purl.obolibrary.org/obo/> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix qudt: <http://qudt.org/schema/qudt/> .
@prefix unit: <http://qudt.org/vocab/unit/> .
@prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
@prefix wf:   <https://ugentbiomath.github.io/WaterFRAME/ontology#> .

<https://ugentbiomath.github.io/WaterFRAME/ontology/examples/household.ttl>
    a owl:Ontology ;
    owl:imports <https://ugentbiomath.github.io/WaterFRAME/ontology/core/simulation.ttl> ;
    owl:imports <https://ugentbiomath.github.io/WaterFRAME/ontology/domain/control.ttl> ;
    owl:imports <https://ugentbiomath.github.io/WaterFRAME/ontology/domain/premise.ttl> ;
    owl:imports <https://ugentbiomath.github.io/WaterFRAME/ontology/models/level-switch.ttl> ;
    owl:imports <https://ugentbiomath.github.io/WaterFRAME/ontology/models/removal-defaults.ttl> ;
    owl:imports <https://ugentbiomath.github.io/WaterFRAME/ontology/models/fixture-defaults.ttl> ;
    rdfs:comment "A four-person house that reuses its own greywater: eight fixtures, four vessels, a membrane bioreactor and a reverse osmosis skid."@en .

## The house in one paragraph. Six fixtures drain to a membrane bioreactor,
## whose product fills the purified-greywater vessel that five of them draw on
## first; behind that draw stands the potable vessel, filled by a reverse
## osmosis skid on stored rainwater and, below a deeper threshold, by a delivery
## tanker. The rainwater vessel also waters the garden, feeds the utility sink
## and tops the greywater vessel up. The toilet drains to a blackwater vessel
## that empties to the ground.
##
## Four vessels means four floors, and a vessel at its floor yields nothing, so
## every draw that could run short is divided pro rata by a rationing splitter
## and every fixture with a second supply blends the two in preference order.
##
## The house tracks four substances — organic COD, total nitrogen, total
## phosphorus and total suspended solids — because that is what the
## characterisation literature reports for greywater and what the membrane
## bioreactor's effluent table is written against.
##
## Four streams here are not in the source topology: the potable supply behind
## the bathroom sink, the washing machine, the dishwasher and the toilet. See
## docs/adr/0001-the-household-case-adds-fallback-supplies.md.

## ---------------------------------------------------------------------------
## 1. The plant
## ---------------------------------------------------------------------------
""")

system_block = len(L)
w("PLACEHOLDER_SYSTEM")
w()

# --- vessels ---------------------------------------------------------------
w("## The four vessels. Each has a floor it cannot be drawn below and a weir it")
w("## spills through; the rainwater vessel's inlet is where the run cuts the")
w("## flowsheet, so what the roof delivers is a constant rather than a stream.")
w()

TANK_INLET = {"rwt": False, "pwt": True, "pgt": True, "bwt": True}
for tid, t in TANKS.items():
    inlets = [("in", f"{t['label']} inlet", t["medium"])] if TANK_INLET[tid] else []
    world(tid, t["cls"], t["label"],
          inlets=inlets,
          outlets=[("draw", f"{t['label']} draw", t["medium"]),
                   ("weir", f"{t['label']} overflow weir", t["medium"])],
          function=("wf:HydraulicFunction", f"Buffering function of the {t['label'].lower()}",
                    "wf:HydraulicTransportProcess", f"Holding of water in the {t['label'].lower()}"),
          extra=[f"wf:hasWorkingVolume {n(tid + '_capacity')}",
                 f"wf:hasSurfaceArea {n(tid + '_area')}"])

# --- treatment units -------------------------------------------------------
w("## The two treatment units. The bioreactor is published as the water it")
w("## produces and the skid as a recovery and a set of rejections, which is why")
w("## one is a capped reducer and the other a fractional separator.")
w()

world("mbr", "wf:MembraneBioreactor", "Membrane bioreactor",
      inlets=[("in", "Membrane bioreactor inlet", "wf:Greywater")],
      outlets=[("out", "Membrane bioreactor product", "wf:ReclaimedWater")],
      function=("wf:SolidsRemovalFunction", "Solids removal of the membrane bioreactor",
                "wf:HydraulicTransportProcess", "Filtration of the collected greywater"))

world("ro", "wf:ReverseOsmosisUnit", "Reverse osmosis skid",
      inlets=[("in", "Reverse osmosis skid feed", "wf:Rainwater")],
      outlets=[("product", "Reverse osmosis permeate", "wf:PotableWater"),
               ("reject", "Reverse osmosis concentrate", "wf:ReclaimedWater")],
      function=("wf:SolidsRemovalFunction", "Solids removal of the reverse osmosis skid",
                "wf:HydraulicTransportProcess", "Separation of the stored rainwater"))

w("## The tanker: a boundary the house is refilled across, not a mains")
w("## connection — this house has no utility supply.")
w()
world("tanker", "wf:ProcessUnit", "Delivery tanker",
      outlets=[("out", "Delivery tanker outlet", "wf:PotableWater")],
      function=("wf:HydraulicFunction", "Conveying function of the delivery tanker",
                "wf:HydraulicTransportProcess", "Delivery of potable water to the house"))

# --- fixtures --------------------------------------------------------------
w("## The eight usage points. The garden tap states no outlet at all, which is")
w("## how a use that returns nothing is recognised.")
w()
for fid, (cls, label, drain) in FIXTURES.items():
    outlets = [("drain", f"{label} drain", drain)] if drain else []
    world(fid, cls, label,
          inlets=[("in", f"{label} supply inlet", None)],
          outlets=outlets)

# --- junctions -------------------------------------------------------------
w("## A junction per fixture with two supplies: it is asked for the whole demand,")
w("## takes what its first-preferred supply gives and asks the second for the rest.")
w()
for fid, (ma, mb) in JUNCTIONS.items():
    label = f"{FIXTURES[fid][1]} supply junction"
    world(f"{fid}J", "wf:Mixer", label,
          inlets=[("a", f"{label} first-preferred inlet", ma),
                  ("b", f"{label} second-preferred inlet", mb)],
          outlets=[("out", f"{label} outlet", None)],
          function=("wf:HydraulicFunction", f"Joining function of the {label.lower()}",
                    "wf:HydraulicTransportProcess", f"Merging of the two supplies at the {label.lower()}"))

# --- rationing chains ------------------------------------------------------
#: chain id -> (vessel, medium, [(node, branch-a consumer label)])
RAT_CHAINS = {
    "rw": ("rwt", "wf:Rainwater",
           ["garden tap", "utility sink junction", "reverse osmosis skid"]),
    "pw": ("pwt", "wf:PotableWater",
           ["bath and shower junction", "bathroom sink junction",
            "washing machine junction", "dishwasher junction",
            "toilet junction", "utility sink junction"]),
    "pg": ("pgt", "wf:ReclaimedWater",
           ["bath and shower junction", "bathroom sink junction",
            "washing machine junction", "dishwasher junction"]),
}
#: What the last node's b-branch feeds, per chain.
RAT_TAIL = {"rw": "greywater tank top-up", "pw": "kitchen sink", "pg": "toilet junction"}

w("## The rationing splitters. A vessel serving several draws divides what it")
w("## yields in proportion to what each asked of it, and a chain of binary nodes")
w("## gives the exact n-way answer because the asks sum upward.")
w()
for chain, (tank, medium, branches) in RAT_CHAINS.items():
    for i, consumer in enumerate(branches, start=1):
        last = i == len(branches)
        label = f"{TANKS[tank]['label']} distribution node {i}"
        world(f"{chain}{i}", "wf:Splitter", label,
              inlets=[("in", f"{label} inlet", medium)],
              outlets=[("a", f"{label} branch to the {consumer}", medium),
                       ("b", f"{label} branch to the "
                             f"{RAT_TAIL[chain] if last else 'next node'}", medium)],
              function=("wf:HydraulicFunction", f"Dividing function of {label.lower()}",
                        "wf:HydraulicTransportProcess",
                        f"Division of the draw at {label.lower()}"))

# --- collection and inlet mixers -------------------------------------------
GW_DRAINS = ["shower", "bsink", "washer", "dish", "ksink", "clean"]

w("## The greywater collection manifold: six drains joined two at a time on the")
w("## way to the bioreactor.")
w()
for i in range(1, len(GW_DRAINS)):
    label = f"Greywater collection node {i}"
    world(f"gw{i}", "wf:Mixer", label,
          inlets=[("a", f"{label} first inlet", "wf:Greywater"),
                  ("b", f"{label} second inlet", "wf:Greywater")],
          outlets=[("out", f"{label} outlet", "wf:Greywater")],
          function=("wf:HydraulicFunction", f"Joining function of {label.lower()}",
                    "wf:HydraulicTransportProcess", f"Merging of the drains at {label.lower()}"))

w("## What arrives at the two reuse vessels, joined before their inlets.")
w()
world("pgin1", "wf:Mixer", "Greywater tank inlet node 1",
      inlets=[("a", "Greywater tank inlet node 1 bioreactor inlet", "wf:ReclaimedWater"),
              ("b", "Greywater tank inlet node 1 concentrate inlet", "wf:ReclaimedWater")],
      outlets=[("out", "Greywater tank inlet node 1 outlet", "wf:ReclaimedWater")],
      function=("wf:HydraulicFunction", "Joining function of greywater tank inlet node 1",
                "wf:HydraulicTransportProcess", "Merging of the product and the concentrate"))
world("pgin2", "wf:Mixer", "Greywater tank inlet node 2",
      inlets=[("a", "Greywater tank inlet node 2 treated inlet", "wf:ReclaimedWater"),
              ("b", "Greywater tank inlet node 2 top-up inlet", "wf:Rainwater")],
      outlets=[("out", "Greywater tank inlet node 2 outlet", "wf:ReclaimedWater")],
      function=("wf:HydraulicFunction", "Joining function of greywater tank inlet node 2",
                "wf:HydraulicTransportProcess", "Merging of the treated water and the top-up"))
world("pwin", "wf:Mixer", "Potable tank inlet node",
      inlets=[("a", "Potable tank inlet node permeate inlet", "wf:PotableWater"),
              ("b", "Potable tank inlet node delivery inlet", "wf:PotableWater")],
      outlets=[("out", "Potable tank inlet node outlet", "wf:PotableWater")],
      function=("wf:HydraulicFunction", "Joining function of the potable tank inlet node",
                "wf:HydraulicTransportProcess", "Merging of the permeate and the delivery"))

# --- switches --------------------------------------------------------------
w("## The four level switches. Each is a controller: it takes no port, carries no")
w("## stream, reads one vessel's volume and writes the ask of whatever fills or")
w("## empties it. Which of its two rates is zero says which of the two it does.")
w()
for sid, s in SWITCHES.items():
    parts.append(n(f"sw{sid}"))
    submodels.append(n(f"sw{sid}_model"))
    w(f"{n('sw' + sid)} a wf:Controller ;")
    w(f'    rdfs:label "{s["label"]}"@en ;')
    w(f"    wf:hasFunction {n('sw' + sid + '_function')} ;")
    w(f"    wf:partOf {n(s['tank'])} .")
    w(f"{n('sw' + sid + '_function')} a wf:ControlFunction ;")
    w(f'    rdfs:label "Control function of the {s["label"].lower()}"@en ;')
    w(f"    obo:BFO_0000054 {n('sw' + sid + '_process')} .")
    w(f"{n('sw' + sid + '_process')} a wf:HydraulicTransportProcess ;")
    w(f'    rdfs:label "Regulation by the {s["label"].lower()}"@en .')
    w()

# --- streams ---------------------------------------------------------------
w("## ---------------------------------------------------------------------------")
w("## 2. The streams")
w("## ---------------------------------------------------------------------------")
w()

# vessel draws into their chains
for chain, (tank, medium, branches) in RAT_CHAINS.items():
    stream(f"{chain}_draw", f"{TANKS[tank]['label']} draw", medium,
           f"{tank}_draw", f"{chain}1_in")
    for i in range(1, len(branches)):
        stream(f"{chain}_link{i}", f"{TANKS[tank]['label']} distribution link {i}", medium,
               f"{chain}{i}_b", f"{chain}{i + 1}_in")

# rainwater branches
stream("rw_garden", "Rainwater feed to the garden tap", "wf:Rainwater",
       "rw1_a", "garden_in", rank=1)
stream("rw_clean", "Rainwater feed to the utility sink junction", "wf:Rainwater",
       "rw2_a", "cleanJ_a", rank=1)
stream("rw_ro", "Rainwater feed to the reverse osmosis skid", "wf:Rainwater",
       "rw3_a", "ro_in")
stream("rw_topUp", "Rainwater top-up of the purified greywater tank", "wf:Rainwater",
       "rw3_b", "pgin2_b")

# potable branches
POTABLE_BRANCH = [("pw1_a", "showerJ_b", "bath and shower junction"),
                  ("pw2_a", "bsinkJ_b", "bathroom sink junction"),
                  ("pw3_a", "washerJ_b", "washing machine junction"),
                  ("pw4_a", "dishJ_b", "dishwasher junction"),
                  ("pw5_a", "toiletJ_b", "toilet junction"),
                  ("pw6_a", "cleanJ_b", "utility sink junction")]
for i, (src, tgt, label) in enumerate(POTABLE_BRANCH, start=1):
    stream(f"pw_feed{i}", f"Potable feed to the {label}", "wf:PotableWater",
           src, tgt, rank=2)
stream("pw_ksink", "Potable feed to the kitchen sink", "wf:PotableWater",
       "pw6_b", "ksink_in")

# purified greywater branches
PGW_BRANCH = [("pg1_a", "showerJ_a", "bath and shower junction"),
              ("pg2_a", "bsinkJ_a", "bathroom sink junction"),
              ("pg3_a", "washerJ_a", "washing machine junction"),
              ("pg4_a", "dishJ_a", "dishwasher junction"),
              ("pg4_b", "toiletJ_a", "toilet junction")]
for i, (src, tgt, label) in enumerate(PGW_BRANCH, start=1):
    stream(f"pg_feed{i}", f"Purified greywater feed to the {label}", "wf:ReclaimedWater",
           src, tgt, rank=1)

# junction outlets to their fixtures
for fid in JUNCTIONS:
    stream(f"{fid}_supply", f"Blended supply to the {FIXTURES[fid][1].lower()}", None,
           f"{fid}J_out", f"{fid}_in")

# greywater collection
w("## The drains, joined two at a time.")
w()
stream("gw_in1", "Bath and shower drain", "wf:Greywater", "shower_drain", "gw1_a")
stream("gw_in2", "Bathroom sink drain", "wf:Greywater", "bsink_drain", "gw1_b")
for i, fid in enumerate(GW_DRAINS[2:], start=2):
    stream(f"gw_link{i - 1}", f"Greywater collection link {i - 1}", "wf:Greywater",
           f"gw{i - 1}_out", f"gw{i}_a")
    stream(f"gw_in{i + 1}", f"{FIXTURES[fid][1]} drain", "wf:Greywater",
           f"{fid}_drain", f"gw{i}_b")
stream("gw_feed", "Collected greywater to the bioreactor", "wf:Greywater",
       "gw5_out", "mbr_in")

# treatment outlets and vessel inlets
stream("mbr_product", "Bioreactor product to the purified greywater tank",
       "wf:ReclaimedWater", "mbr_out", "pgin1_a")
stream("ro_concentrate", "Reverse osmosis concentrate to the purified greywater tank",
       "wf:ReclaimedWater", "ro_reject", "pgin1_b")
stream("pg_join", "Treated water to the purified greywater tank inlet",
       "wf:ReclaimedWater", "pgin1_out", "pgin2_a")
stream("pg_inflow", "Inflow to the purified greywater tank", "wf:ReclaimedWater",
       "pgin2_out", "pgt_in")
stream("ro_permeate", "Reverse osmosis permeate to the potable tank", "wf:PotableWater",
       "ro_product", "pwin_a")
stream("tanker_delivery", "Tanker delivery to the potable tank", "wf:PotableWater",
       "tanker_out", "pwin_b")
stream("pw_inflow", "Inflow to the potable water tank", "wf:PotableWater",
       "pwin_out", "pwt_in")
stream("bw_drain", "Toilet drain to the blackwater tank", "wf:Blackwater",
       "toilet_drain", "bwt_in")

w("## The blackwater vessel's draw and the three weirs end at ports the flowsheet")
w("## stops at: what infiltrates and what spills are outside the run.")
w()

# ===========================================================================
# 3. The models
# ===========================================================================
w("## ---------------------------------------------------------------------------")
w("## 3. The models")
w("##")
w("## The asks travel down as control edges and the water comes back up the")
w("## streams: a fixture writes its junction's demand, a junction writes the share")
w("## asked of its branch and what it needs from its second supply, and each")
w("## rationing node writes the ask of the node above it.")
w("## ---------------------------------------------------------------------------")
w()

w(f"{n('model')} a wf:MathematicalModel ;")
w('    rdfs:label "Household water-reuse flowsheet model"@en ;')
w("    wf:tracksComponent wf:OrganicCOD, wf:TotalNitrogen,")
w("                       wf:TotalPhosphorus, wf:TSS ;")
w("    wf:hasSubmodel " + ",\n                   ".join(sorted(submodels)) + " .")
w()

# --- tank models -----------------------------------------------------------
TANK_WRITE_TARGET = {}      # tank -> variable its Q_out is written by (documented only)
for tid, t in TANKS.items():
    ports = []
    if TANK_INLET[tid]:
        ports.append(("In", "in", f"{t['label']} model inlet", ["Q_in", "C_in"]))
    ports += [("Draw", "out", f"{t['label']} model draw", ["Q_draw", "C"]),
              ("Weir", "out", f"{t['label']} model weir", ["Q_over", "C"])]
    model(tid, "wf:VariableVolumeTank", f"{t['label']} model", "TANK", TANK_SYMS,
          ports, laws=["wf:tank_volumeBalance", "wf:tank_massBalance"])

# --- rationing models ------------------------------------------------------
for chain, (tank, medium, branches) in RAT_CHAINS.items():
    for i in range(1, len(branches) + 1):
        label = f"{TANKS[tank]['label']} distribution node {i} model"
        target = (n(f"{tank}_Q_out") if i == 1 else n(f"{chain}{i - 1}_Q_ask_b"))
        model(f"{chain}{i}", "wf:RationingSplitter", label, "RAT", RAT_SYMS,
              [("In", "in", f"Node {i} model inlet", ["Q_in", "C"]),
               ("A", "out", f"Node {i} model branch a", ["Q_a", "C_a"]),
               ("B", "out", f"Node {i} model branch b", ["Q_b", "C_b"])],
              laws=["wf:rat_remainder"], writes={"Q_ask": target})

# --- junction models -------------------------------------------------------
#: Which rationing node's ask each junction's two supplies land on.
FIRST_ASK = {"shower": "pg1_Q_ask_a", "bsink": "pg2_Q_ask_a",
             "washer": "pg3_Q_ask_a", "dish": "pg4_Q_ask_a",
             "toilet": "pg4_Q_ask_b", "clean": "rw2_Q_ask_a"}
SECOND_ASK = {"shower": "pw1_Q_ask_a", "bsink": "pw2_Q_ask_a",
              "washer": "pw3_Q_ask_a", "dish": "pw4_Q_ask_a",
              "toilet": "pw5_Q_ask_a", "clean": "pw6_Q_ask_a"}
for fid in JUNCTIONS:
    label = f"{FIXTURES[fid][1]} supply junction model"
    model(f"{fid}J", "wf:PriorityMixer", label, "PRI", PRI_SYMS,
          [("A", "in", f"{label} first-preferred inlet", ["Q_a", "C_a"]),
           ("B", "in", f"{label} second-preferred inlet", ["Q_b", "C_b"]),
           ("Out", "out", f"{label} outlet", ["Q_out", "C_out"])],
          laws=["wf:pri_flowSum", "wf:pri_flowWeightedMean"],
          writes={"Q_demand": n(FIRST_ASK[fid]), "Q_ask_b": n(SECOND_ASK[fid])})

# --- fixture models --------------------------------------------------------
#: What a fixture with one supply writes, and what one with a junction writes.
SOLE_ASK = {"garden": "rw1_Q_ask_a", "ksink": "pw6_Q_ask_b"}
for fid, (cls, label, drain) in FIXTURES.items():
    ports = [("In", "in", f"{label} model inlet", ["Q_in", "C_in"])]
    if drain:
        ports.append(("Drain", "out", f"{label} model drain", ["Q_out", "C_out"]))
    target = n(SOLE_ASK[fid]) if fid in SOLE_ASK else n(f"{fid}J_Q_demand")
    model(fid, "wf:FixedCompositionSource", f"{label} model", "SRC", SRC_SYMS,
          ports, process=False, writes={"Q_demand": target})

# --- treatment models ------------------------------------------------------
model("mbr", "wf:CappedReducer", "Membrane bioreactor model", "CAP", CAP_SYMS,
      [("In", "in", "Membrane bioreactor model inlet", ["Q_in", "C_in"]),
       ("Out", "out", "Membrane bioreactor model outlet", ["Q_out", "C_out"])])

model("ro", "wf:FractionalSeparator", "Reverse osmosis skid model", "SEP", SEP_SYMS,
      [("In", "in", "Reverse osmosis model feed", ["Q_in", "C_in"]),
       ("Product", "out", "Reverse osmosis model permeate", ["Q_product", "C_product"]),
       ("Reject", "out", "Reverse osmosis model concentrate", ["Q_reject", "C_reject"])],
      laws=["wf:sep_productFlow", "wf:sep_rejectFlow"])

model("tanker", "wf:FixedCompositionSource", "Delivery tanker model", "SRC", SRC_SYMS,
      [("Out", "out", "Delivery tanker model outlet", ["Q_out", "C_out"])])

# --- mixer models ----------------------------------------------------------
for i in range(1, len(GW_DRAINS)):
    label = f"Greywater collection node {i} model"
    model(f"gw{i}", "wf:FlowMixer", label, "MIX", MIX_SYMS,
          [("A", "in", f"{label} first inlet", ["Q_a", "C_a"]),
           ("B", "in", f"{label} second inlet", ["Q_b", "C_b"]),
           ("Out", "out", f"{label} outlet", ["Q_out", "C_out"])],
          laws=["wf:mix_flowSum", "wf:mix_flowWeightedMean"])

for mid, label in (("pgin1", "Greywater tank inlet node 1 model"),
                   ("pgin2", "Greywater tank inlet node 2 model"),
                   ("pwin", "Potable tank inlet node model")):
    model(mid, "wf:FlowMixer", label, "MIX", MIX_SYMS,
          [("A", "in", f"{label} first inlet", ["Q_a", "C_a"]),
           ("B", "in", f"{label} second inlet", ["Q_b", "C_b"]),
           ("Out", "out", f"{label} outlet", ["Q_out", "C_out"])],
          laws=["wf:mix_flowSum", "wf:mix_flowWeightedMean"])

# --- switch models ---------------------------------------------------------
SWITCH_WRITE = {"roSkid": "rw3_Q_ask_a", "tanker": "tanker_Q_in",
                "topUp": "rw3_Q_ask_b", "bwDrain": "bwt_Q_out"}
for sid, s in SWITCHES.items():
    model(f"sw{sid}", "wf:LevelSwitchedFlow", f"{s['label']} model", "LSF", LSF_SYMS,
          [], laws=["wf:lsf_switchRule"], process=False,
          reads={"V": n(f"{s['tank']}_V")},
          writes={"Q": n(SWITCH_WRITE[sid])},
          unit_of=f"sw{sid}")

w("## The latch every switch in this house shares. The band is the family's own")
w("## parameter, so each of the four sizes it for the vessel it reads; which")
w("## branch each starts in is read off the volume the run starts from.")
w()
w("wf:lsf_switchRule wf:hysteresisBand wf:LSF_V_band .")
w()

# ===========================================================================
# 4. The values
# ===========================================================================
w("## ---------------------------------------------------------------------------")
w("## 4. The values")
w("##")
w("## Vessel sizes, floors and outlet works are this installation's. What the")
w("## fixtures drain and what the two units achieve are published numbers the")
w("## kinds reach on their own, through models/fixture-defaults.ttl and")
w("## models/removal-defaults.ttl.")
w("## ---------------------------------------------------------------------------")
w()

for tid, t in TANKS.items():
    magnitude(f"{tid}_capacity", f"Capacity of the {t['label'].lower()}",
              "quantitykind:Volume", t["v_max"], "wf:M3")
    magnitude(f"{tid}_area", f"Surface area of the {t['label'].lower()}",
              "quantitykind:Area", t["area"], "unit:M2")

for tid, t in TANKS.items():
    values = [
        (f"{tid}_A_value", "wf:TANK_A", t["area"], "unit:M2", None,
         f"A = {t['area']} m2"),
        (f"{tid}_Vmin_value", "wf:TANK_V_min", t["v_min"], "wf:M3", None,
         f"V_min = {t['v_min']} m3"),
        (f"{tid}_Vmax_value", "wf:TANK_V_max", t["v_max"], "wf:M3", None,
         f"V_max = {t['v_max']} m3"),
        (f"{tid}_Qmax_value", "wf:TANK_Q_max", t["q_max"], "unit:M3-PER-DAY", None,
         f"Q_max = {t['q_max']} m3/d"),
        (f"{tid}_r_value", "wf:TANK_r", 0.0, "wf:GM-PER-M3-DAY", None,
         "r = 0 g/m3/d"),
    ]
    if not TANK_INLET[tid]:
        values.append((f"{tid}_Qin_value", "wf:TANK_Q_in", RAIN_Q,
                       "unit:M3-PER-DAY", None, f"Q_in = {RAIN_Q} m3/d"))
        for c, v in RAIN_C.items():
            short = c.split(":")[-1]
            values.append((f"{tid}_Cin_{short}", "wf:TANK_C_in", v, "unit:GM-PER-M3",
                           c, f"C_in({short}) = {v} g/m3"))
    pset(f"{tid}_parameters", f"{t['label']} parameters", n(f"{tid}_model"), values)

w("## The tanker delivers water of drinking quality, so what it brings is stated")
w("## at zero for all four substances the house tracks.")
w()
pset("tanker_parameters", "Delivery tanker parameters", n("tanker_model"),
     [("tanker_Cout_value", "wf:SRC_C_out", 0.0, "unit:GM-PER-M3", None,
       "C_out = 0 g/m3")])

for sid, s in SWITCHES.items():
    pset(f"sw{sid}_parameters", f"{s['label']} parameters", n(f"sw{sid}_model"),
         [(f"sw{sid}_Von", "wf:LSF_V_on", s["v_on"], "wf:M3", None,
           f"V_on = {s['v_on']} m3"),
          (f"sw{sid}_Vband", "wf:LSF_V_band", s["band"], "wf:M3", None,
           f"V_band = {s['band']} m3"),
          (f"sw{sid}_Qlo", "wf:LSF_Q_lo", s["q_lo"], "unit:M3-PER-DAY", None,
           f"Q_lo = {s['q_lo']} m3/d"),
          (f"sw{sid}_Qhi", "wf:LSF_Q_hi", s["q_hi"], "unit:M3-PER-DAY", None,
           f"Q_hi = {s['q_hi']} m3/d")])

# ===========================================================================
# 5. The run
# ===========================================================================
w("## ---------------------------------------------------------------------------")
w("## 5. The run")
w("##")
w("## One week at hourly resolution. Eight demands from one file, each entering")
w("## at a variable rather than across a port: no unit of this plant produces a")
w("## demand, and what each reaches is the fixture that asks it.")
w("## ---------------------------------------------------------------------------")
w()

# --- the CSV ---------------------------------------------------------------
rows = ["t," + ",".join(COLUMN[f] for f in DEMAND)]
for day in range(7):
    for hour in range(24):
        cells = []
        for fid, daily in DEMAND.items():
            weights = PROFILE[fid]
            total = sum(weights)
            # A rate held over the hour: the day's volume shared by weight, then
            # spread over the hour it falls in.
            cells.append(f"{daily * weights[hour] / total * 24:.5f}")
        rows.append(f"{day + hour / 24:.6f}," + ",".join(cells))
rows.append(f"7.0,{','.join('0.00000' for _ in DEMAND)}")
CSV.write_text("\n".join(rows) + "\n")
digest = hashlib.sha256(CSV.read_bytes()).hexdigest()

for fid in DEMAND:
    label = FIXTURES[fid][1]
    w(f"{n(fid + 'Demand')} a wf:Forcing ;")
    w(f'    rdfs:label "{label} demand"@en ;')
    w("    wf:hasInterpolationRule wf:ZeroOrderHold ;")
    w('    wf:samplesLocation "file:///ontology/examples/household-demand.csv"^^xsd:anyURI ;')
    w(f'    wf:contentHash "sha256:{digest}" ;')
    w(f"    wf:forcesModelVariable {n(fid + '_Q_demand')} ;")
    w(f"    wf:hasColumn {n(fid + 'DemandColumn')} .")
    w()
    w(f"{n(fid + 'DemandColumn')} a wf:SeriesColumn ;")
    w(f'    rdfs:label "{label} demand column"@en ;')
    w(f'    wf:columnHeader "{COLUMN[fid]}" ;')
    w("    wf:columnTarget wf:SRC_Q_demand ;")
    w("    wf:hasUnit unit:M3-PER-DAY .")
    w()

w(f"{n('horizon')} a obo:BFO_0000202 ;")
w('    rdfs:label "Household week"@en ;')
w(f"    wf:hasSpan {n('horizon_span')} .")
w()
w(f"{n('horizon_span')} a qudt:QuantityValue ;")
w('    rdfs:label "7 days"@en ;')
w("    wf:numericValue 7 ; wf:hasUnit unit:DAY .")
w()
w(f"{n('outputStep')} a qudt:QuantityValue ;")
w('    rdfs:label "15 minutes"@en ;')
w("    wf:numericValue 15 ; wf:hasUnit unit:MIN .")
w()

w(f"{n('config')} a wf:RunConfiguration ;")
w('    rdfs:label "Household week configuration"@en ;')
w(f"    wf:configuredModel {n('model')} ;")
w("    wf:configuredParameterSet " + ", ".join(
    n(f"{t}_initialState") for t in TANKS) + " ;")
w("    wf:hasForcing " + ",\n                  ".join(
    n(f + "Demand") for f in DEMAND) + " ;")
w(f"    wf:hasSimulatedHorizon {n('horizon')} ;")
w(f"    wf:hasOutputStep {n('outputStep')} ;")
w("    wf:solver wf:lsoda ;")
w("    wf:relativeTolerance 1e-8 ;")
w("    wf:absoluteTolerance 1e-10 .")
w()

w("## Every vessel starts with clean water in it: the run's first day is the")
w("## house filling its own loop, and what each vessel holds after that is the")
w("## trajectory's answer rather than this file's.")
w()
for tid, t in TANKS.items():
    pset(f"{tid}_initialState", f"{t['label']} initial state", n(f"{tid}_model"),
         [(f"{tid}_V0", "wf:TANK_V", V0[tid], "wf:M3", None,
           f"V(0) = {V0[tid]} m3"),
          (f"{tid}_M0", "wf:TANK_M", 0.0, "unit:GM", None, "M(0) = 0 g")],
         tier="wf:RunParameterSet")

# --- the system block, now that every part is known ------------------------
L[system_block] = ("wf:household a wf:System ;\n"
                   '    rdfs:label "Household water-reuse system"@en ;\n'
                   "    wf:hasPart " + ",\n               ".join(sorted(parts)) + " ;\n"
                   f"    wf:isModeledBy {n('model')} .")

OUT.write_text("\n".join(L) + "\n")
print(f"{OUT}: {len(L)} lines, {len(parts)} parts")
print(f"{CSV}: {len(rows)} rows, sha256:{digest}")
