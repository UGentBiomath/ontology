# Mass-transfer and chemical unit removal numbers — findings from the two reference works

Research pass for h16, scope limited to mass-transfer and chemical units: carbon
adsorption (GAC and PAC), ion exchange, air/ammonia stripping, chemical
coagulation ahead of settling, and soil infiltration / soil aquifer treatment.

Sources are the two reference works only:

- **T2014** — Tchobanoglous, Stensel, Tsuchihashi & Burton (2014), *Wastewater
  Engineering: Treatment and Resource Recovery*, 5th ed., McGraw-Hill.
- **C2022** — Crittenden, Trussell, Hand, Howe & Tchobanoglous (2022), *Stantec's
  Water Treatment: Principles and Design*, updated 3rd ed., Wiley.

Both PDFs were readable. Page numbers below are **printed book pages**, not PDF
page indices. Every number is attributed. Where the two books frame a unit
differently, both framings are reported; nothing is averaged. "Not given" means
neither book states it in the sections read, not that the number doesn't exist.

**Reading note that applies to this whole scope.** Neither book publishes a
percentage-removal table for adsorbers, ion exchange columns or stripping towers
the way both publish one for primary clarifiers. For these units removal is a
*design target* that the engineer sets and then sizes the column to meet — the
books give the sizing equations (Freundlich isotherm and carbon usage rate for
adsorption; selectivity coefficients and bed volumes for ion exchange; NTU/HTU
and the stripping factor for towers) and say to run a pilot. The numbers below
are the ones that *are* stated as removals; the gaps are real and are listed at
the end.

---

## Adsorption — granular activated carbon (GAC)

| Parameter | Typical | Low | High | Form the source uses | Citation |
|---|---|---|---|---|---|
| Dissolved organic carbon (DOC) | — | 30% | 70% | percent removal | C2022 §15-6, p. 1202 ("Typically, 30 to 70 percent of the DOC can be removed using GAC") |
| Total organic carbon (TOC) | — | — | ~70% ceiling | percent removal | C2022 §15-6, p. 1206 ("it may not be reasonable to achieve more than 70 percent removal of TOC using GAC") |
| TOC, in a potable-reuse train | — | — | below RO | qualitative | C2022 Table 23-14, p. 1840 ("Less effective for TOC removal than RO") |
| COD (wastewater polishing) | — | — | effluent < 10 mg/L | absolute effluent value, not a fraction | T2014 §11-9, p. 1224 ("Under optimum conditions, it appears that adsorption can be used to reduce the effluent COD to less than 10 mg/L") |
| BOD, carbon columns in a full-scale physical-chemical plant | — | 50% | 60% | percent removal of applied total BOD | T2014 §6-3, p. 478 |
| Synthetic organic compounds (SOCs) | — | 20% | 100% | letter grade F–E, legend gives F = 20–60%, E = 90–100% | C2022 Table 20-1, p. 1533 (legend p. 1533) |
| Volatile organic compounds (VOCs) | — | 20% | 100% | letter grade F–E | C2022 Table 20-1, p. 1533 |
| Colour | — | 90% | 100% | letter grade E | C2022 Table 20-1, p. 1533 |
| Iron / manganese | — | 60% | 100% | letter grade G–E | C2022 Table 20-1, p. 1532 |
| Nitrate | — | 0% | 20% | letter grade P | C2022 Table 20-1, p. 1532 |
| Hardness | — | 0% | 20% | letter grade P | C2022 Table 20-1, p. 1532 |
| Virus / Giardia / Crypto (as BAF or BAC filter) | — | 0 log | 2 log | log reduction value (LRV) | C2022 Table 23-13, p. 1839 — and the removal is credited as *physical filtration*, not adsorption |

TN, TP, TSS and BOD5 are **not given** as GAC removal fractions anywhere in
either book. T2014 Table 11-3 (p. 1124–1125) marks adsorption as applicable to
suspended solids, colloidal solids, TOC, refractory organics, VOCs, phosphorus
and protozoan cysts, but the table is a tick-box of applicability with no numbers
attached.

**Flow recovery.** Neither book frames a GAC contactor as splitting its feed.
The losses that *are* quantified are losses of **carbon mass**, not water:

- T2014 p. 1245: about 4–10% of adsorptive capacity lost per regeneration, a
  further 2–5% lost during reactivation, and 4–8% carbon loss to attrition,
  abrasion and mishandling.
- C2022 Table 15-4, p. 1130: reactivation carbon losses of 3–5% (multiple-hearth
  furnace), 5–8% (rotary kiln), up to 12% (fluidized-bed reactor).

Backwash *is* discussed but not as a flow fraction. C2022 p. 1202 and p. 1204
report that in the Metropolitan Water District pilot the 60-min-EBCT column was
backwashed at 38 and 112 days and the 30-min column at 108 days, and that
"backwashing had essentially no impact on performance" for DOC removal. No
backwash volume as a percentage of throughput is given for carbon contactors in
either book.

**Design criteria** (context for anyone sizing the unit):

| Parameter | Value | Citation |
|---|---|---|
| Empty bed contact time (EBCT) | 5–30 min | T2014 Table 11-44, p. 1238 |
| EBCT, potable reuse | 10–20 min | C2022 Table 23-19, p. 1846 |
| Carbon depth | 1.8–4 m | T2014 Table 11-44, p. 1238 |
| Approach / loading rate | 5–15 m/h | T2014 Table 11-44, p. 1238; C2022 Table 23-19, p. 1846 |
| GAC bulk density | 350–550 kg/m³ | T2014 Table 11-44, p. 1238 |
| Bed volumes treated | 2,000–20,000 m³/m³ | T2014 Table 11-44, p. 1238 |
| Operation time between changeouts | 100–600 d | T2014 Table 11-44, p. 1238 |

---

## Adsorption — powdered activated carbon (PAC)

| Parameter | Typical | Low | High | Form the source uses | Citation |
|---|---|---|---|---|---|
| MIB (taste-and-odour compound), at 50 mg/L PAC dose | — | ~35% | >60% | percent removal, spread across five commercial carbons | C2022 p. 1164, citing Graham et al. (2000) |
| Geosmin, at 50 mg/L PAC dose | — | ~50% | ~90% | percent removal, spread across five commercial carbons | C2022 p. 1164 |
| Geosmin, dose to reach an 80% removal target | 34 mg/L PAC (best of five carbons) | — | — | dose for a stated percent removal | C2022 p. 1160, Fig. 15-11 |
| SOCs | — | 20% | 100% | letter grade P–E | C2022 Table 20-1, p. 1533 |
| VOCs | — | 0% | 90% | letter grade P–G | C2022 Table 20-1, p. 1533 |
| Colour | — | 60% | 100% | letter grade G–E | C2022 Table 20-1, p. 1533 |
| Arsenic (+3 and +5) | — | 0% | 60% | letter grade P–F | C2022 Table 20-1, p. 1532 |
| Nitrate, hardness | — | 0% | 20% | letter grade P | C2022 Table 20-1, p. 1532 |

**Doses**, which is how the books actually parameterise PAC:

- Water treatment: 5–25 mg/L as a suspension; a 1994 US utility survey found 90%
  of plants dosing 0.5–18 mg/L with an average of 5.1 mg/L (C2022 p. 1163).
- Wastewater, PAC added to activated sludge (the PACT process): 20–200 mg/L
  (T2014 p. 1244).

**Two penalties on PAC performance that the books quantify:**

- Adding an oxidant (chlorine, permanganate) simultaneously with the PAC cuts MIB
  removal efficiency by **50–75%** and geosmin removal by **20–40%**; add PAC
  before the oxidant (C2022 p. 1165, citing Graham et al. 2000).
- Natural organic matter competes for adsorption sites and blocks pores, so
  single-solute isotherms measured in organic-free water overpredict capacity in
  a real water (C2022 p. 1165–1166).

**Flow recovery.** Not applicable and not framed that way. PAC is dosed into the
water and removed downstream with the sludge; T2014 p. 1245 notes only that "PAC
contributes directly to the residuals solid loading."

---

## Ion exchange

### Nitrate (strong-base anion resin, chloride form)

| Parameter | Typical | Low | High | Form the source uses | Citation |
|---|---|---|---|---|---|
| Nitrate | — | 60% | 100% | letter grade G–E | C2022 Table 20-1, p. 1532 |
| Nitrate leakage tolerated with partial regeneration | — | — | 10 mg/L | absolute effluent value | C2022 p. 1598 |
| Blended product-water nitrate target (IX effluent blended with raw bypass) | 7–8 mg/L | — | — | absolute value, below the 10 mg/L MCL | C2022 p. 1598 |
| Run length to nitrate breakthrough | — | 100 BV | 500 BV | bed volumes, water-quality dependent | C2022 p. 1598 |
| Same, at 21.5 mg/L influent nitrate | — | 180 BV (at 310 mg/L sulfate) | 400 BV (at 43 mg/L sulfate) | bed volumes | C2022 p. 1598, citing Clifford (1999) |
| Run length, full scale | 260 BV (McFarland CA) / 400 BV (Binic FR) | — | — | bed volumes | C2022 Table 20-15, p. 1598 |
| Water treated per unit resin, conventional resin, sulfate-free feed | 1,086 L water / L resin | — | — | worked example | T2014 Example 11-18, p. 1271 |
| Same feed but with 79 mg/L sulfate | 284 L water / L resin | — | — | worked example — a 3.8× penalty from sulfate competition alone | T2014 Example 11-18, p. 1273 |

**Flow recovery — this is the one unit in scope where both books give a real
number.** C2022 Table 20-15 (p. 1598) reports full-scale spent-regenerant
wastewater volume as a percentage of blended product water:

| Plant | Regenerant waste | Raw-water bypass | NaCl use |
|---|---|---|---|
| McFarland, California (well water) | **3.4%** of blended product water | 24% | 1,130 kg/d for 3.8 ML/d |
| Binic, France (surface water) | **1.4%** of blended product water | 0% | 1,150 kg/d for 3.8 ML/d |

With biological denitrification of the spent brine and brine reuse (pilot scale
only), C2022 p. 1599 reports 70% more water treated per run, 23% less salt, and
**60% less wastewater** than conventional partial regeneration.

Two structural warnings the books attach to nitrate ion exchange:

- **Nitrate dumping / chromatographic peaking.** Standard type 1 and type 2
  resins prefer sulfate > nitrate > bicarbonate > chloride. Run past nitrate
  breakthrough and sulfate displaces nitrate off the resin: "the ion exchange
  effluent nitrate concentration can reach as high as **130 percent of the
  influent concentration**" (C2022 p. 1596; the same phenomenon at T2014
  p. 1270). A removal fraction is not a safe model of this unit past
  breakthrough.
- Nitrate-selective resins are indicated when sulfate exceeds 25% of the
  sulfate-plus-nitrate sum in meq/L (T2014 p. 1270), or above 200 mg/L sulfate if
  brine reuse is practised (C2022 p. 1597).

### Hardness (softening)

| Parameter | Typical | Low | High | Form the source uses | Citation |
|---|---|---|---|---|---|
| Hardness, cation exchange | — | 90% | 100% | letter grade E | C2022 Table 20-1, p. 1532 |
| Hardness, anion exchange | — | 0% | 20% | letter grade P | C2022 Table 20-1, p. 1532 |
| Barium, radium, uranium, chromium(+3), copper | — | 60–90% (G) to 100% (E) | | letter grades, per row | C2022 Table 20-1, p. 1532 |
| Synthetic resin exchange capacity | 2–10 eq/kg resin | — | — | capacity, not a removal | T2014 p. 1264 |
| Zeolite exchange capacity (water softening) | 0.05–0.1 eq/kg | — | — | capacity | T2014 p. 1264 |
| Resin volume in practice vs. the exchange-capacity calculation | 1.1–1.4× | — | — | design safety factor for leakage | T2014 p. 1265 |

For comparison, **lime precipitation softening** (a chemical unit, not ion
exchange) is graded E, 90–100%, for hardness in the same C2022 table, and is
covered under "Chemical coagulation and precipitation" below.

### Ammonium (clinoptilolite zeolite)

T2014 §11-11 (p. 1262, 1270) describes clinoptilolite as "one of the best natural
exchange resins" for ammonium and gives the full flow diagram — zeolite bed,
lime regeneration, high-pH air stripping of the regenerant, acid scrubbing
(Fig. 11-71, p. 1270). **No removal percentage is given.** The only quantity
attached is the worked example at T2014 p. 1265: 13,700 kg of resin (19.6 m³) to
treat 4,000 m³ of water at 18 mg/L ammonium.

### Dissolved organic carbon (MIEX magnetic anion resin)

| Parameter | Typical | Low | High | Form the source uses | Citation |
|---|---|---|---|---|---|
| DOC | — | — | 80% | percent removal, "reported values have been as high as" | C2022 p. 1307 |
| TOC, West Palm Beach FL pilot | 67% | — | — | percent removal | C2022 p. 1307 |
| TOC, enhanced coagulation on the same water, for comparison | 57% | — | — | percent removal | C2022 p. 1307 |

MIEX flow recovery: 5–10% of the settled resin beads are withdrawn per pass for
regeneration in ~10% w/w NaCl for 30 min (C2022 p. 1307). Coagulant use and
sludge production fell about 80% relative to enhanced coagulation alone
(C2022 p. 1307).

### Total dissolved solids (mixed or paired cation/anion beds)

No removal fraction given. Application rates only: 0.20–0.40 m³/m²·min, bed
depths 0.75–2.0 m (T2014 p. 1275). T2014 notes that ion exchange for TDS "has had
limited application because of the extensive pretreatment required, concerns
about the life of the ion exchange resins, and the complex regeneration system
required" (p. 1275).

---

## Air stripping / ammonia stripping

This is the weakest unit in the scope for removal numbers, and the weakness is
structural: **removal efficiency is the design input, not a published output.**

| Parameter | Value | Form the source uses | Citation |
|---|---|---|---|
| Ammonia, worked design example | 40 → 1 mg/L, i.e. **97.5% removal** | design target driving tower height (4.68 m total, 3.73 m diameter, 4,000 m³/d) | T2014 Example 11-16, p. 1259–1260 |
| VOCs | 60–100% | letter grade G–E | C2022 Table 20-1, p. 1533 |
| MTBE, TTHMs | 60–100% | letter grade G–E | C2022 Table 20-1, p. 1533 |
| Iron | 20–90% | letter grade F–G | C2022 Table 20-1, p. 1532 |
| Manganese | 0–90% | letter grade P–G | C2022 Table 20-1, p. 1532 |
| Arsenic, barium, nitrate, hardness, radium, uranium, SOCs, colour | 0–20% (and 0–60% for SOCs) | letter grades P and P–F | C2022 Table 20-1, p. 1532–1533 |
| Ammonia stripped from a *stripping tower off-gas* by thermocatalytic oxidation | up to **98%** oxidised, ~95% selectivity to N₂ | percent destruction of the stripped ammonia, not percent removal from the water | T2014 §15-5, p. 1692 |
| Steam stripping of digester sidestream | practical floor of **100 mg N/L** in the stripped sidestream | absolute effluent value; the limit is energy cost, not chemistry | T2014 §15-5, p. 1691 |

**Design criteria that make ammonia a hard case** (T2014 Table 11-45, p. 1257):

| Item | VOC removal | Ammonia removal |
|---|---|---|
| Liquid loading rate | 600–1,800 L/m²·min | 40–80 L/m²·min |
| Air-to-liquid ratio | 20–60 : 1 | **2,000–6,000 : 1** |
| Stripping factor | 1.5–5.0 | 1.5–5.0 |
| Wastewater pH | 5.5–8.5 | **10.8–11.5** |
| Packing depth | 1–6 m | 2–6 m |

The two-orders-of-magnitude air requirement follows from ammonia's Henry's law
constant of 0.75 atm; T2014 classes it as "only marginally strippable"
(Table 11-45 footnote c, p. 1257) and says outright that "ammonia is often not
considered amenable or suitable for stripping at ambient temperatures and is
seldom done" (p. 1260). Section 11-10's Air Stripping Applications (p. 1261)
lists the three operating problems that killed the practice: holding the pH,
calcium carbonate scaling in the tower and feed lines, and cold-weather icing.
Where it *is* practised it is on concentrated return flows from biosolids
handling, not on the main stream.

For sidestream recovery, T2014 §15-5 (p. 1686–1693) describes the air
stripping–acid absorption process at VEAS, Oslo (3.5 m³/s), producing ammonium
sulfate 1996–1998 and ammonium nitrate since. At 25–35 °C a pH of 11 or higher
shifts nearly 100% of ammonium to ammonia (p. 1687, Fig. 15-6). The absorption
column is roughly 80% of the stripping column height (p. 1690). Steam stripping
consumes 0.15–0.18 kg low-pressure steam per kg of sidestream to reach the
100 mg N/L floor (p. 1691).

**Flow recovery.** Not framed that way in either book. A packed tower passes
essentially all its water; what leaves separately is an ammonia-laden air stream
(2,000–6,000 volumes of air per volume of water) that then goes to an acid
scrubber, a thermocatalytic oxidiser, or odour control. If the ontology needs a
number, 100% liquid pass-through with a gas-phase product side is the honest
reading of T2014 Fig. 11-68 (p. 1261) and Fig. 15-5 (p. 1687), not a sourced
recovery fraction.

C2022's air-stripping chapter (Ch. 14) is entirely design theory — Henry's law,
stripping factor, NTU/HTU, Onda correlation, Eckert pressure-drop curves — and
publishes no removal table at all. Its one operational statement of the right
shape: "When removals less than 90 percent are required, both spray and diffused
aeration systems, including mechanical aeration, may be economically attractive"
(p. 1037); above that, packed towers. Ammonia appears once, in Table 14-1
(p. 1036), listed under desorption with the objective "nutrient removal."

---

## Chemical coagulation / precipitation ahead of settling

T2014 gives this unit as a step with its own removal numbers, and states them
against a plain-primary baseline, which is exactly the comparison the ontology
wants.

| Parameter | Chemically enhanced primary treatment (CEPT) | Plain primary sedimentation, same book, same sentence | Form | Citation |
|---|---|---|---|---|
| TSS | **80–90%** | 50–70% | percent removal | T2014 §6-3, p. 477 |
| BOD | **50–80%** | 25–40% | percent removal | T2014 §6-3, p. 477 |

Worked example in the same chapter, at a slightly less aggressive dose: TSS
removal rising from 60% (no chemicals) to **85%** with 40 kg FeCl₃ per 1,000 m³
(T2014 Example 6-1, p. 479); and from 60% to **75%** where the ferric chloride is
dosed for phosphorus rather than solids (T2014 Example 6-2, p. 484).

**Doses.** FeCl₃ for coagulation of raw or screened wastewater: **15–40 mg/L**,
followed after a short reaction time by anionic polymer at **0.1–1 mg/L** to
build floc (T2014 p. 477). For phosphorus removal, metal-to-phosphorus molar
ratios of **1–3** where the target residual P in secondary effluent is about
0.5 mg/L, rising to about **3.3** for a 0.1 mg/L target (T2014 p. 484 and
Fig. 6-13; Example 6-2, p. 485). Lime for phosphorus precipitation:
**1.4–1.5 × the total alkalinity as CaCO₃** (T2014 p. 484).

**Phosphorus.** Neither book gives a percent-P-removal figure for coagulation as
a step. Both give it as an influent-to-residual pair driven by the metal dose:
Example 6-2 runs 5 mg/L orthophosphate-P down to 0.1 mg/L (98% of the
orthophosphate, T2014 p. 484), which lands total P at 2.1 mg/L from 7 mg/L
(70%, T2014 p. 485). C2022 Table 20-1 grades coagulation/sedimentation/granular
filtration G–E (60–100%) for arsenic(+5), F–E (20–100%) for iron and manganese,
F–G (20–90%) for colour, P–G (0–90%) for SOCs (p. 1532–1533).

**Organic carbon — enhanced coagulation.** C2022 reports the US Stage 1 D/DBP
Rule treatment technique: required **TOC removal of 15 to 50 percent**, depending
on raw-water TOC and alkalinity (C2022 §9-5, p. 584). A worked jar-test result
from the Elsinore Valley Municipal Water District on a 9 mg/L TOC, 160 mg/L
alkalinity water: **35% TOC reduction at 90 mg/L alum** with no acid addition
(settled pH ~7.0), or the same 35% at **60 mg/L alum** with 50 mg/L sulfuric acid
pre-added (settled pH ~6.5) — a 33% cut in coagulant for identical removal
(C2022 p. 585–586). Optimum NOM removal with alum sits at pH 5.5–6.5. Iron is
the most effective coagulant for NOM, then alum, then PACl (C2022 p. 584).

**Lime precipitation softening** (chemical precipitation, reported here because
it is the chemical alternative to ion-exchange softening):

| Parameter | Typical | Low | High | Form | Citation |
|---|---|---|---|---|---|
| Hardness | — | 90% | 100% | letter grade E | C2022 Table 20-1, p. 1532 |
| Finished-water hardness | 80–100 mg/L as CaCO₃ (historical goal) | 50 mg/L | 150 mg/L | absolute product-water value | C2022 p. 1570 |
| TOC ("enhanced softening") | — | **40%** | **80%** | percent removal, pH-dependent | C2022 p. 1570 |
| Excess lime above stoichiometric, for Mg(OH)₂ precipitation | — | 30 mg/L as CaCO₃ | 70 mg/L as CaCO₃ | dose, not removal | C2022 p. 1572 |
| Iron, manganese, barium, radium, uranium, chromium(+3), copper, lead | — | 60% | 100% | letter grades G–E | C2022 Table 20-1, p. 1532 |
| Nitrate | — | 0% | 20% | letter grade P | C2022 Table 20-1, p. 1532 |

**Flow recovery.** Coagulation does not split its feed; what it produces is
sludge, and both books quantify that instead:

- Sludge from chemical precipitation "often reach[es] 0.5 percent of the volume
  of wastewater treated when lime is used" (T2014 p. 479).
- Worked case: 132.0 kg/d and 2.13 m³/d of sludge without chemicals, rising to
  213.4 kg/d and 2.71 m³/d with 40 kg FeCl₃ per 1,000 m³ (T2014 Example 6-1,
  p. 481) — a **62% mass increase and 27% volume increase** for the CEPT gain
  above.
- Dosing FeCl₃ for phosphorus instead: 501.6 → 886.9 kg/d dry solids, 8.1 →
  11.3 m³/d (T2014 Example 6-2, p. 486) — **77% more sludge mass**.
- Recommended clarifier surface loading with chemical floc: 30–70 m³/m²·d typical
  and 80 m³/m²·d peak hour for alum and iron floc; 35–80 and 90 for lime floc —
  the same range as untreated wastewater for alum/iron (T2014 Table 6-4, p. 477).

---

## Soil infiltration / soil aquifer treatment (SAT)

**The earlier pass was looking in the wrong book.** T2014 has no land-treatment
or soil-infiltration chapter at all — the 5th edition dropped it, and the word
"infiltration" appears only as sewer infiltration/inflow (§3-2). But **C2022
frames SAT in removal-fraction terms twice**, in Chapter 23 (Potable Reuse):

| Parameter | Typical | Low | High | Form the source uses | Citation |
|---|---|---|---|---|---|
| TOC, aerobic conditions | — | **65%** | **70%** | percent removal, stated as an average across recent studies | C2022 §23-6, p. 1847 (citing Trussell et al. 2017, 2018a,b; Qu et al. 2020; Shabani et al. 2020) |
| TOC | — | **65%** | **75%** | percent removal, "although some projects report higher removal" | C2022 Table 23-14, p. 1840 |
| Virus | — | 1 log | >6 log | log reduction value | C2022 Table 23-13, p. 1839 |
| Giardia | — | 1 log | >6 log | log reduction value | C2022 Table 23-13, p. 1839 |
| Cryptosporidium | — | 1 log | >6 log | log reduction value | C2022 Table 23-13, p. 1839 |
| Virus, as a regulatory credit | **1 log per month of underground residence** | — | — | credited LRV under California regulations | C2022 Table 23-13, p. 1839 |

C2022 also states that SAT gives "excellent removal of many organic compounds,
including NDMA" (Table 23-14, p. 1840) — notable because NDMA is one of the
compounds reverse osmosis rejects poorly (19–82% across membranes that all meet
the 99.2% NaCl rejection spec, C2022 p. 1843).

The book's definition of the unit: "the biological and physiochemical processes
that collectively remove constituents from wastewater as it passes through the
soil column and subsequently through aquifer systems beneath the soil"
(C2022 p. 1847, after Idelovitch 1978). Named field sites are the Dan region
(Israel), Tucson, Berlin, and Montebello CA.

**Flow recovery.** Not given, and the framing does not exist in C2022 either.
SAT is one leg of a recharge scheme — water goes to spreading basins, percolates,
and is later withdrawn — so the book quantifies *residence time* (the 1-log
virus credit per month) rather than a flow split. The Orange County GWRS case
study (C2022 p. 1847–1848) shows purified water discharged to spreading basins
and injection wells with no recovery fraction attached to the infiltration step.

BOD5, COD, TSS, TN, TP and hardness are **not given** for SAT in either book.

---

## Where the books are silent or disagree

- **Neither book publishes a removal-percentage table for adsorbers, ion exchange
  columns, or stripping towers.** This is not an oversight in the reading; it is
  how these chapters are written. For a clarifier both books tell you what
  fraction comes out; for an adsorber both books give you the Freundlich
  isotherm, the carbon usage rate, and instructions to run a rapid small-scale
  column test, because the removal depends on the adsorbate, the influent
  concentration, the competing NOM, and the EBCT you choose. T2014 says it
  outright for adsorption ("Regardless of the adsorbent selected for a particular
  application, pilot testing will be necessary for determination of process
  performance and design parameters", p. 1224), for ion exchange ("pilot testing
  will usually be required", p. 1270), and for stripping ("Quite often the
  required K_La value must be determined in the field, using pilot scale
  facilities", p. 1260). **An ontology that keys a removal fraction to a unit
  kind will be putting a number on these units that the reference works
  deliberately refuse to put there.** The C2022 Table 20-1 letter grades are the
  closest thing to a defensible default and they are bands 20 to 40 percentage
  points wide.

- **C2022's Table 20-1 letter grades are the single most useful artifact in scope
  and they are quantified.** The legend (p. 1533) reads: P = poor, 0–20% removal;
  F = fair, 20–60%; G = good, 60–90%; E = excellent, 90–100%; NA = not
  applicable / insufficient data. The table covers 16 inorganic and 6 organic
  constituents against 12 process columns including aeration/stripping, ion
  exchange (anion and cation separately), lime softening, GAC, PAC, granular
  ferric hydroxide, and activated alumina. Its own caveat, on p. 1534, is that
  "constituents that comprise background water matrices can vary widely… and can
  impact treatment process performance", and that processes used in combination
  are not considered. Its references date largely from the 1970s–1990s.

- **The two books disagree, mildly, with themselves on SAT TOC removal.**
  C2022 Table 23-14 (p. 1840) says 65–75%; the body text 7 pages later (p. 1847)
  says "65 to 70 percent" under aerobic conditions, citing five studies from
  2017–2020. Both are the same authors in the same chapter. Reported as a range
  of 65–75% with the narrower 65–70% flagged as the more recently sourced
  figure; not averaged.

- **Ammonia stripping is described by T2014 as a practice that has largely been
  abandoned for mainstream wastewater.** "For the reasons cited above and cost,
  ammonia stripping from wastewater is seldom done" (p. 1261). The reasons are
  pH control, calcium carbonate scaling, and cold-weather performance loss.
  Where it survives is on concentrated sidestreams from biosolids handling, and
  T2014 §15-5 covers that separately. An ontology unit kind called "ammonia
  stripping tower" that carries a mainstream-wastewater removal default would be
  representing something the reference work says is not built.

- **Ion exchange nitrate removal is not monotonic in time and a fraction cannot
  represent it.** Past breakthrough, sulfate displaces accumulated nitrate and
  effluent nitrate reaches **130% of influent** (C2022 p. 1596). A removal
  fraction models this unit correctly only within its run length, which is itself
  water-quality dependent by a factor of more than two (180 vs 400 BV for the
  same influent nitrate at two sulfate levels, C2022 p. 1598).

- **Flow recovery exists as a published number for exactly one unit in this
  scope: ion exchange regenerant waste.** 1.4% and 3.4% of blended product water
  at two full-scale nitrate plants (C2022 Table 20-15, p. 1598). Everything else
  — GAC backwash, PAC dosing, stripping towers, coagulation, infiltration — is
  either not a flow split at all or is quantified as a *mass* loss (carbon
  attrition, sludge production) rather than a water fraction. If the ontology
  needs recovery fractions for those units they will have to be defined
  conceptually, not sourced from these two books.

- **BOD5, COD, TSS, TN and TP are almost entirely absent for the mass-transfer
  units.** The only two exceptions found: T2014's "effluent COD to less than
  10 mg/L" for adsorption (p. 1224, an absolute value, not a fraction) and the
  50–60% BOD removal by carbon columns in full-scale physical-chemical plants
  (p. 478, which the same paragraph uses as evidence that those plants *failed*
  to meet secondary standards). Everything else in the mass-transfer chapters is
  keyed to DOC/TOC, specific named organics, specific ions, or pathogens —
  because both books are aimed at reclaimed and drinking water, where the
  aggregate wastewater parameters are already low by the time the water reaches
  these units.

- **Chemical coagulation is the exception to all of the above** and gives clean,
  well-bracketed numbers against an explicit baseline (T2014 p. 477). It is also
  the only unit in scope whose residual stream is quantified as a fraction of the
  treated flow (0.5% by volume with lime, T2014 p. 479).

---

## Sources

### Tchobanoglous, Stensel, Tsuchihashi & Burton (2014), *Wastewater Engineering: Treatment and Resource Recovery*, 5th ed., McGraw-Hill. Zotero item key 474RRWHA.

- §6-2, p. 473 — importance of rapid initial mixing of metal salts.
- §6-3, p. 474–479 — chemical precipitation; Table 6-3 (p. 474) coagulant chemicals; **p. 477 CEPT removals: 80–90% TSS and 50–80% BOD with chemicals vs 50–70% TSS and 25–40% BOD for plain primary; FeCl₃ dose 15–40 mg/L; anionic polymer 0.1–1 mg/L**; Table 6-4 (p. 477) clarifier surface loading rates by floc type; p. 478 independent physical-chemical treatment, activated carbon columns removing only 50–60% of applied BOD; p. 479 lime sludge at 0.5% of treated volume; Example 6-1 (p. 479–482) sludge mass and volume without vs with FeCl₃.
- §6-4, p. 481–486 — chemical phosphorus removal; p. 484 Al/Fe molar ratios of 1–3 for 0.5 mg/L residual P, lime at 1.4–1.5× total alkalinity; Fig. 6-13 (p. 484) metal:P molar ratio vs residual soluble P; Example 6-2 (p. 484–486) Fe/P = 3.3 for 0.1 mg/L residual, TSS removal 60% → 75%, sludge 501.6 → 886.9 kg/d.
- §11-3, p. 1123–1128 — Table 11-3 (p. 1124–1125) applicability of unit processes to residual constituents (tick-box, no numbers); Table 11-5 (p. 1128) typical effluent quality after various levels of treatment.
- §11-9 Adsorption, p. 1224–1245 — p. 1224 applications, effluent COD below 10 mg/L, pilot testing required; Table 11-40 (p. 1225) readily vs poorly adsorbed organics; Table 11-41 (p. 1226) GAC/PAC/activated alumina/GFH properties, GAC surface area 700–1300 m²/g and PAC 800–1800 m²/g; Table 11-42 (p. 1229) Freundlich constants for 25 organic compounds; Table 11-43 (p. 1236–1237) contactor configurations; **Table 11-44 (p. 1238) typical GAC contactor design values**; Example 11-12 (p. 1239–1240) TCE bed life; Example 11-14 (p. 1243–1244) PAC dose from isotherm; p. 1244 PACT dosages 20–200 mg/L; **p. 1245 carbon regeneration losses 4–10%, reactivation 2–5%, attrition 4–8%**; p. 1245 adsorption process limitations.
- §11-10 Gas Stripping, p. 1245–1261 — p. 1246 Henry's-law volatility classes (>0.1 atm volatile, 0.001–0.1 semi-volatile, <0.001 not strippable); Fig. 11-62 (p. 1249) ammonia equilibrium curves; **Table 11-45 (p. 1257) design parameters for VOC vs ammonia stripping towers, including air:liquid 2,000–6,000:1 and pH 10.8–11.5 for ammonia**; **Example 11-16 (p. 1259–1260) ammonia 40 → 1 mg/L, 4.68 m tower**; p. 1260 comment that ammonia "is often not considered amenable or suitable for stripping at ambient temperatures and is seldom done"; **p. 1261 Air Stripping Applications — pH control, CaCO₃ scaling, cold weather; Fig. 11-68 flow diagram**.
- §11-11 Ion Exchange, p. 1261–1275 — Table 11-46 (p. 1263) resin classification; p. 1264 exchange capacities (2–10 eq/kg synthetic, 0.05–0.1 eq/kg zeolite); Example 11-17 (p. 1264–1265) capacity determination and resin volume, plus the 1.1–1.4× practical factor (p. 1265); **p. 1270 nitrogen control — clinoptilolite for ammonium with lime regeneration (Fig. 11-71), nitrate dumping, nitrate-selective resins above 25% sulfate**; Example 11-18 (p. 1271–1274) 1,086 vs 284 L water per L resin without and with sulfate; p. 1274 heavy-metal removal; p. 1275 TDS removal application rates 0.20–0.40 m³/m²·min, bed depths 0.75–2.0 m, and the limited-application caveat.
- §15-5, p. 1686–1693 — physiochemical ammonia recovery; p. 1687 VEAS Oslo air stripping–acid absorption, pH 11 at 25–35 °C; Fig. 15-6 (p. 1688) NH₃/NH₄⁺ equilibrium vs pH and temperature; p. 1689 caustic vs lime for pH adjustment; p. 1690 absorption column ≈80% of stripper height, 70 °C limit; **p. 1691 steam stripping — 100 mg N/L practical floor, 0.15–0.18 kg steam per kg sidestream**; **p. 1692 thermocatalytic destruction — up to 98% of ammonia oxidised, ~95% selectivity to N₂**.

*Not in this book:* no land-treatment, rapid-infiltration-basin, or soil-aquifer-treatment chapter. The 5th edition's chapter list runs from wastewater characteristics through to energy considerations with no land-application-of-effluent chapter; "infiltration" appears only as sewer infiltration/inflow (§3-2, p. 200).

### Crittenden, Trussell, Hand, Howe & Tchobanoglous (2022), *Stantec's Water Treatment: Principles and Design*, updated 3rd ed., Wiley. Zotero item key M348UB5U.

- §9-5 Coagulation of Dissolved Constituents, p. 583–590 — **p. 584 enhanced coagulation, Stage 1 D/DBP Rule TOC removal requirement of 15–50% depending on raw TOC and alkalinity**; p. 584 iron > alum > PACl for NOM; **p. 585–586 Elsinore Valley jar tests, 35% TOC removal at 90 mg/L alum without acid or 60 mg/L with 50 mg/L H₂SO₄**; Fig. 9-15 (p. 585) turbidity vs DOC coagulant demand; Fig. 9-16 (p. 585) TOC removal vs alum dose at four pH tracks; Table 9-8 (p. 587) Edwards (1997) DOC-removal model coefficients for iron and aluminium.
- §14 Air Stripping and Aeration, p. 1033–1107 — **Table 14-1 (p. 1036) applications, listing NH₃ desorption under "nutrient removal"**; p. 1037 towers vs aerators, "when removals less than 90 percent are required, both spray and diffused aeration systems… may be economically attractive"; p. 1090–1091 design variables (stripping factor ≈3.5 optimal, gas pressure drop 50–400 (N/m²)/m); p. 1092 design procedure. **No removal-efficiency table anywhere in the chapter.**
- §15 Adsorption, p. 1117–1252 — Table 15-2 (p. 1122) commercial adsorbent properties; **Table 15-3 (p. 1123) principal uses of GAC vs PAC**; p. 1124 SOC concentrations 1–500 µg/L against DOC of 0.5–20 mg/L (typically 1–3); **Table 15-4 (p. 1130) reactivation carbon losses, 3–5% multiple hearth, 5–8% rotary kiln, up to 12% fluidized bed**; Fig. 15-11 (p. 1160) PAC dose–response curves for MIB and geosmin, 34 mg/L for 80% geosmin removal; Fig. 15-14 (p. 1163) PAC:GAC dose ratio vs percent removal; **p. 1163 PAC doses 5–25 mg/L, 1994 survey 0.5–18 mg/L with 5.1 mg/L average**; Table 15-10 (p. 1164) five commercial PACs; **p. 1164 at 50 mg/L PAC, MIB removal ~35% to >60% and geosmin ~50% to ~90%**; Table 15-11 (p. 1165) points of PAC addition; **p. 1165 oxidant interference cutting MIB removal 50–75% and geosmin 20–40%**; p. 1198 series operation reducing GAC needed by 25–50%; **p. 1202 "Typically, 30 to 70 percent of the DOC can be removed using GAC"** and backwashing not an issue for DOC duty; p. 1204–1206 MWD/MWH/Michigan Tech pilot on State Project and Colorado River water (TOC 2.64 and 2.52 mg/L), Fig. 15-25 and 15-26; **p. 1206 "it may not be reasonable to achieve more than 70 percent removal of TOC using GAC"**.
- §16 Ion Exchange, p. 1263–1334 — p. 1299–1300 co-current vs countercurrent regeneration; Table 16-8 (p. 1301) methods to prevent particle movement in upflow; p. 1303–1306 UPCORE, Bayer–Lewatit, Calgon ISEP continuous systems; **p. 1306–1307 MIEX magnetic resin — DOC removal up to 80%, West Palm Beach pilot 67% TOC vs 57% for enhanced coagulation, 5–10% of resin withdrawn per pass and regenerated in ~10% NaCl for 30 min, coagulant and sludge down ~80%**; Table 16-9 (p. 1308) engineering considerations including "maximum allowable waste volume" as a design goal.
- §20 Removal of Selected Constituents, p. 1529–1613 — **Table 20-1 (p. 1532–1533) general effectiveness of 12 treatment processes against 22 constituents, with the P/F/G/E legend quantified as 0–20 / 20–60 / 60–90 / 90–100% removal**; p. 1534 caveat on background matrices and process combinations; **§20-4 Softening, p. 1569–1591 — p. 1570 finished hardness 50–150 mg/L, historical goal 80–100 mg/L, and enhanced softening TOC removals "as high as 40 to 80 percent depending upon the pH"; p. 1572 excess lime 30–70 mg/L as CaCO₃ for Mg(OH)₂; p. 1575 flocculation ~20 min and sedimentation 1–2 h, 20–30 min for Ca²⁺ precipitation**; **§20-5 Nitrate, p. 1591–1600 — p. 1596 anion preference sulfate > nitrate > bicarbonate > chloride and effluent nitrate up to 130% of influent; Table 20-14 (p. 1597) commercial nitrate-selective resins; p. 1598 partial regeneration with 10 mg/L leakage tolerance, blend target 7–8 mg/L, breakthrough 100–500 BV and the 400 → 180 BV sulfate effect; Table 20-15 (p. 1598) full-scale McFarland CA and Binic FR — wastewater volume 3.4% and 1.4% of blended product water, bypass 24% and 0%, run length 260 and 400 BV; p. 1599 brine denitrification and reuse — 70% more water per run, 23% less salt, 60% less wastewater; Table 20-16 (p. 1600) comparison of nitrate removal techniques**; Table 20-12 (p. 1593) and Table 20-13 (p. 1595) biological denitrification performance, included for contrast.
- §23 Potable Reuse, p. 1805–1874 — **Table 23-13 (p. 1839) pathogen LRVs for AWTF processes, including BAF/GAC 0 to 0–2 log and soil aquifer treatment 1 to >6 log with California's 1-log-virus-per-month credit**; **Table 23-14 (p. 1840) chemical removal capabilities — RO >95% TOC, Ozone/BAF 40–70% TOC, GAC "less effective for TOC removal than RO", soil aquifer treatment 65–75% TOC**; Table 23-15 (p. 1842) MF design criteria, water recovery 90–95%; Table 23-16 (p. 1843) RO design criteria, water recovery >75%, and the 19–82% NDMA rejection spread; Table 23-18 (p. 1845) ozone/BAF criteria, BAF EBCT 10–20 min; **Table 23-19 (p. 1846) GAC criteria for potable reuse, EBCT 10–20 min, loading 5–15 m/h**, and the Vaidya et al. (2020) result of 96 CECs below detection to 10,000 BV; **p. 1847 soil aquifer treatment — "average TOC reduction for the process under aerobic conditions to range from 65 to 70 percent"**, naming the Dan region, Tucson, Berlin and Montebello studies; p. 1847–1848 Orange County GWRS case study, including Water Factory 21's original 1975 train of lime coagulation, clarification, **ammonia stripping**, recarbonation, mixed-media filtration, GAC adsorption and chlorination.

### Note on source confidence

Every number above was read directly off the page of one of the two books; none
came from an abstract, a search summary, or a secondary compilation. What limits
confidence is not provenance but the books' own hedging: C2022 Table 20-1's
letter-grade bands are 20–40 percentage points wide and rest on references mostly
from the 1970s–1990s, and both books repeatedly say the removal a real column
achieves is a pilot-test result, not a table lookup. The numbers safe to treat as
load-bearing defaults are the ones stated as ranges in prose with a mechanism
attached — GAC DOC 30–70%, SAT TOC 65–75%, enhanced softening TOC 40–80%,
enhanced coagulation TOC 15–50%, CEPT 80–90% TSS and 50–80% BOD, and the ion
exchange regenerant waste at 1.4–3.4% of product water.
