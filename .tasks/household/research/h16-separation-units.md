# Physical separation units — removal numbers from the two reference works

Research pass for h16, physical separation units only. Two sources: Tchobanoglous et al.
(2014), *Wastewater Engineering: Treatment and Resource Recovery*, 5th ed. (cited below as
**T&E**) and Crittenden et al. (2022), *Stantec's Water Treatment*, updated 3rd ed. (cited
as **SWT**). Both PDFs are attached in the library and were read page-by-page; nothing here
comes from a search-engine summary.

Every number carries its table or page. Where the two books express the same thing
differently, both forms are kept — nothing is converted or averaged. "Not reported" means
the pages read did not carry that number, not that it doesn't exist.

Two things to know before reading the tables:

- **The books measure different things.** T&E is a wastewater text and reports *percent
  removal* of BOD/TSS and *effluent concentrations* in mg/L. SWT is a drinking-water text
  and almost never reports percent removal — it reports *design criteria* (loading rate,
  detention time) and *effluent turbidity targets*, because in drinking water the influent
  is too variable for a percentage to mean anything. So for clarifiers, filters and DAF,
  the percentages below are T&E's and the log-removal credits are largely SWT's.
- **TN, TP, COD and TDS are mostly absent for physical units.** Neither book tabulates
  nitrogen, phosphorus or dissolved-solids removal for gravity or granular separation,
  because these processes remove particles, and the nutrient that leaves with them is
  whatever fraction happened to be particulate. This is a real, systematic gap, not an
  oversight in the reading — see "Where the books are silent" below.

---

## Primary clarifier / primary sedimentation basin

| Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|
| BOD | % removal | 31% (1.5 h) | **34%** (2.0 h) | 37% (2.5 h) | Computed from T&E Eq. 5-45 with a = 0.018, b = 0.020 at 20 °C, p. 391, over the design detention range of T&E Table 5-19 |
| TSS | % removal | 53% (1.5 h) | **56%** (2.0 h) | 59% (2.5 h) | Computed from T&E Eq. 5-45 with a = 0.0075, b = 0.014 at 20 °C, p. 391 |
| BOD | % removal, graphed | ~25% | — | ~40% | T&E Fig. 5-51, p. 391 (Greeley, 1938) — envelope across 1–8 h detention and influent 100–300 mg/L |
| TSS | % removal, graphed | ~40% | — | ~65% | T&E Fig. 5-51, p. 391 |
| COD, TN, TP, TDS, faecal indicator | — | not reported | not reported | not reported | — |
| Turbidity | — | not reported for primary clarifiers | | | — |
| Underflow (sludge) fraction of influent flow | % of influent volume | 0.18% | **0.49%** | 1.67% | Computed from T&E Table 13-7 (110–170, typ. 150 kg dry solids per 10³ m³), Table 13-8 (primary sludge 1–6%, typ. 3% dry solids) and Eq. 13-2 with S_sl = 1.02, pp. 1457–1459 |

Design detention time 1.5–2.5 h (typical 2.0 h); overflow rate 30–50 m³/m²·d average,
80–120 m³/m²·d peak hourly (T&E Table 5-19, p. 394). Below 20 °C, detention time must be
multiplied by a temperature factor (1.38× at 10 °C) to hold the same removal (T&E
Fig. 5-53, p. 395).

SWT's equivalent (Table 10-7, p. 689) gives surface loading 30–60 m³/m²·d, depth 3–5 m,
detention 1.5–4 h for a rectangular horizontal-flow basin, and **no removal percentages at
all**.

## Secondary clarifier

| Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|
| TSS in clarified effluent | mg/L | 6 | — | 30 | T&E p. 1157 — activated sludge and trickling filter plants |
| Turbidity in clarified effluent | NTU | 3 | — | 15 | T&E p. 1157 |
| TSS, deep tank (6–7 m SWD) | mg/L | — | 3–4 or less | — | T&E p. 1158 |
| Turbidity, deep tank (6–7 m SWD) | NTU | <1 | — | 2 | T&E pp. 1157–1158 |
| BOD, COD, TN, TP, TDS, faecal indicator | % removal | not reported | | | — |
| Underflow: waste activated sludge as fraction of plant flow | % of influent volume | 0.44% | **0.95%** | 1.90% | Computed from T&E Table 13-7 (70–100, typ. 80 kg dry solids per 10³ m³ for activated sludge), Table 13-8 (WAS with primary settling 0.5–1.5%, typ. 0.8% dry solids), Eq. 13-2 with S_sl = 1.05 |
| Return activated sludge recycle ratio R = Q_R/Q | dimensionless | 0.21 | — | 0.41 | T&E worked example, p. 906 — these are two operating points in one design example, not a tabulated typical range |

Design overflow rate 16–28 m³/m²·d average / 36–56 peak for air activated sludge; 24–32 /
40–64 with selectors or BNR; 8–16 / 24–32 following extended aeration. Solids loading
4–6 kg/m²·h average, 10 peak. Sidewater depth 4.0–5.5 m (T&E Table 8-34, p. 890).

Note the two different "underflow" numbers. The **RAS recycle** (0.2–0.4 of influent flow)
returns to the aeration basin and is internal to the biological process; the **WAS wasting
rate** (~1% of plant flow) is the stream that actually leaves the liquid train. A model
that treats a secondary clarifier as a two-outlet splitter needs the second number, not the
first — unless it also models the recycle loop explicitly.

## Dissolved air flotation cell

| Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|
| *Giardia* and *Cryptosporidium* | log removal | 2 | — | 2.5 | SWT Table 10-8, p. 703 — "depending on temperature" |
| Algae | qualitative | "excellent" removal efficiencies; no number given | | | SWT Table 10-8, p. 703 |
| Turbidity | — | effluent turbidity declines with air loading to a break point around 8–10 g air/m³; the plotted range is ~0.5–3.5 NTU | | | SWT Fig. 10-23a, p. 706 (adapted from Zabel, 1985) |
| BOD, COD, TSS, TN, TP, TDS, faecal bacteria | % removal | not reported by either book | | | — |
| Float (skimmings) as fraction of incoming flow — dissolved-air | % of influent volume | — | **<1%** | — | T&E p. 406, citing Eckenfelder (2000) |
| Float as fraction of incoming flow — dispersed-air (induced-air) | % of influent volume | 3% | — | 7% | T&E p. 406, citing Eckenfelder (2000) |
| Float solids concentration | % total solids | 2% | — | 3% | SWT Table 10-8, p. 703 |
| Pressurised recycle rate | % of influent flow | 6% | — | 12% | SWT Table 10-9, p. 714 |
| Pressurised recycle rate | % of DAF effluent | 15% | — | 120% | T&E p. 405 |

**The two books disagree on recycle rate by an order of magnitude at the top end** — see
below. Surface loading 10–20 m/h conventional, 40–45 m/h high-rate; saturator pressure
400–700 kPa gauge; air loading 6–10 g air/m³ raw water; bubble size 10–100 µm (SWT
Table 10-9, pp. 714–715).

## Granular media filter (sand / dual-media / anthracite depth filter)

| Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|
| Turbidity in filtrate, after activated sludge | NTU | 0.5 | — | 4 | T&E Table 11-12, p. 1152 |
| Turbidity in filtrate, after activated sludge with BNR | NTU | 0.3 | — | 2 | T&E Table 11-12, p. 1152 |
| TSS in filtrate, after activated sludge | mg/L | 2 | — | 8 | T&E Table 11-12, p. 1152 |
| TSS in filtrate, after activated sludge with BNR | mg/L | 1 | — | 4 | T&E Table 11-12, p. 1152 |
| Turbidity in filtrate, drinking water | NTU | — | <0.1 steady-state after ripening | 0.3 (US regulatory limit) | SWT pp. 734, 796 |
| Coliform bacteria, no chemical addition | log removal | 0 | — | 1.0 | T&E p. 1155 |
| Viruses, no chemical addition | log removal | 0 | — | 0.5 | T&E p. 1155 |
| MS2 coliphage across tertiary filters | log removal | — | **0.29 (mean)** | — | T&E Fig. 11-15, p. 1156 — full-scale plant |
| BOD, COD, TN, TP, TDS | % removal | not reported | | | — |
| Backwash water, conventional / deep-bed / pulsed / traveling-bridge / pressure | % of throughput | 4% | — | 8% | T&E Table 11-11, p. 1151 |
| Backwash water, deep-bed upflow continuous | % of throughput | 8% | — | 15% | T&E Table 11-11, p. 1151 |
| Backwash water, synthetic-medium (fuzzy) filter | % of throughput | 2% | — | 5% | T&E Table 11-11, p. 1151 |
| Backwash water, all depth filters (summary) | % of plant flow | 4% | — | 15% | T&E p. 1156 |
| Net water recovery, drinking-water rapid filter | % | — | **98.3%** | — | SWT worked design example, p. 799 — backwash + filter-to-waste = 1.7% of production |
| Recovery, rapid granular filtration (general) | % | — | >95% | — | SWT Table 12-4, p. 829 |

Filtration rate 0.08–0.24 m³/m²·min for conventional beds, up to 1.60 for the synthetic-
medium filter (T&E Table 11-11, p. 1151); 5–15 m/h in SWT Table 12-4, p. 829. Filter run
1–4 days; backwash 10–15 min; ripening 15–120 min during which filtrate goes to waste
(SWT Table 12-4, p. 829).

Two conversions T&E gives for reading TSS off turbidity, which the ontology will want if it
ever has to reconcile the two units (T&E Eqs. 11-26 and 11-27, pp. 1150–1152):
settled secondary effluent TSS ≈ (2.0–2.4) × turbidity; filter effluent TSS ≈ (1.3–1.6) ×
turbidity.

**Related but out of scope, kept because the numbers came together:** cloth/surface filters
(diskfilter, drumfilter) give turbidity 0.5–2 NTU and TSS 1–4 mg/L in the filtrate
(T&E Table 11-12, p. 1152), coliform 0–1.0 log and virus 0–0.5 log removal (T&E p. 1180 —
explicitly "similar to the values observed for depth filters"), and backwash 1–4% of
throughput (T&E Table 11-22, p. 1178, and p. 1180). Nominal screen pore size 5–40 µm.

## Screens

Neither book reports BOD/TSS removal for **coarse screens (bar racks)** — they are protective
devices, and what is tabulated is the *volume of screenings* collected, not a removal
efficiency.

| Screen kind | Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|---|
| Fine screen, fixed parabolic, 1.6 mm | BOD | % removal | 5% | — | 20% | T&E Table 5-7, p. 320 |
| Fine screen, fixed parabolic, 1.6 mm | TSS | % removal | 5% | — | 30% | T&E Table 5-7, p. 320 |
| Fine screen, rotary drum, 0.25 mm | BOD | % removal | 25% | — | 50% | T&E Table 5-7, p. 320 |
| Fine screen, rotary drum, 0.25 mm | TSS | % removal | 25% | — | 45% | T&E Table 5-7, p. 320 |
| Microscreen, 10–35 µm | TSS | % removal | 10% | **55%** | 80% | T&E p. 323 |
| Any screen | COD, TN, TP, TDS, turbidity, faecal indicator | — | not reported | | | — |

T&E's footnote to Table 5-7 is worth carrying into the ontology: "the actual removal
achieved will depend on the nature of the wastewater collection system and the wastewater
travel time." The 25–50% figure is for a fine screen *used as a substitute for primary
sedimentation* at plants up to ~0.13 m³/s, not for a headworks screen ahead of a clarifier.

**Screenings volume, which is the closest thing to a solids-side split:**

| Screen kind | Opening | Volume of screenings, L per 10³ m³ | Moisture | Source |
|---|---|---|---|---|
| Coarse bar rack | 6.0 mm | 51–100, typ. 67 | 60–90% | T&E Table 5-2, p. 311 |
| Coarse bar rack | 12.5 mm | 37–74, typ. 50 | 60–90% | T&E Table 5-2, p. 311 |
| Coarse bar rack | 25.0 mm | 15–37, typ. 22 | 50–80% | T&E Table 5-2, p. 311 |
| Coarse bar rack | 37.5 mm | 7–15, typ. 11 | 50–80% | T&E Table 5-2, p. 311 |
| Coarse bar rack | 50.0 mm | 4–11, typ. 6 | 50–80% | T&E Table 5-2, p. 311 |
| Fine bar screen | 12.5 mm | 44–110, typ. 75 | 80–90% | T&E Table 5-3, p. 312 |
| Static wedge wire | 9.0 mm | 37–85, typ. 60 | 80–90% | T&E Table 5-3, p. 312 |
| Rotary drum | 6.0 mm | 30–60, typ. 45 | 80–90% | T&E Table 5-3, p. 312 |

Combined sewers can produce up to **20 times** the average screenings rate during a
wet-weather first flush (T&E p. 311, citing WEF 2009).

## Grit chamber

T&E is unusually blunt here, and the blunt sentence should survive into any ontology
comment: *"Grit removal data are difficult to interpret because grit is poorly characterized
and almost no data exists on relative removal efficiencies… Sieve analyses are not normally
performed on grit chamber influents and effluents. For these reasons, the efficiencies of
grit removal systems cannot be compared."* (T&E p. 367.)

What is reported is **removal of grit as a function of the design sand-equivalent size (SES)**,
which is a design target, not an observed efficiency:

| Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|
| Grit removal, design SES 0.106 mm, most collection systems | % removal | — | **90%** | — | T&E p. 369 |
| Grit removal, design SES 0.106 mm, systems with fine silt | % removal | 50% | — | 65% | T&E p. 369 |
| Grit removal target requiring design SES 0.075 mm | % removal | — | 90% | — | T&E p. 369 |
| BOD, COD, TSS, TN, TP, TDS, turbidity, faecal indicator | — | not reported by either book | | | — |
| Grit quantity, separate collection system | m³ per 10³ m³ | 0.004 | — | 0.037 | T&E Table 5-15, p. 368 (aerated grit chambers) |
| Grit quantity, combined collection system | m³ per 10³ m³ | 0.004 | — | 0.20 | T&E Table 5-15, p. 368 |

Design detention 45–90 s (typical 60 s), horizontal velocity 0.25–0.4 m/s (typical 0.3),
settling velocity 1.0–1.3 m/min for 0.21 mm material and 0.6–0.9 m/min for 0.149 mm
(T&E Table 5-16, p. 371). Surface loading 0.49 m/min for SES 0.106 mm, 0.24 m/min for SES
0.075 mm — halving the design SES doubles the required chamber area (T&E pp. 369–370).

High-efficiency systems target SES 0.075–0.150 mm; traditional designs targeted clean sand
at 0.210–0.225 mm, and T&E states plainly that as a consequence "most grit passes through
the grit removal flows under normal conditions" (p. 368).

## Membrane modules

### Microfiltration (MF) and Ultrafiltration (UF)

T&E Table 11-31 (p. 1209) is the only place in either book with a full constituent-by-
constituent rejection table for low-pressure membranes. It is stated as **rejection on
secondary effluent**, so it is a wastewater-reuse table, not a drinking-water one.

| Constituent | Form | Microfiltration | Ultrafiltration | Source |
|---|---|---|---|---|
| TOC | % | 45–65 | 50–75 | T&E Table 11-31, p. 1209 |
| BOD | % | 75–90 | 80–90 | T&E Table 11-31, p. 1209 |
| COD | % | 70–85 | 75–90 | T&E Table 11-31, p. 1209 |
| TSS | % | 95–98 | 96–99.9 | T&E Table 11-31, p. 1209 |
| **TDS** | % | **0–2** | **0–2** | T&E Table 11-31, p. 1209 |
| NH₃-N | % | 5–15 | 5–15 | T&E Table 11-31, p. 1209 |
| NO₃-N | % | 0–2 | 0–2 | T&E Table 11-31, p. 1209 |
| PO₄³⁻ | % | 0–2 | 0–2 | T&E Table 11-31, p. 1209 |
| SO₄²⁻ | % | 0–1 | 0–1 | T&E Table 11-31, p. 1209 |
| Cl⁻ | % | 0–1 | 0–1 | T&E Table 11-31, p. 1209 |
| Total coliform | **log** | 2–5 | 3–6 | T&E Table 11-31, p. 1209 |
| Faecal coliform | **log** | 2–5 | 3–6 | T&E Table 11-31, p. 1209 |
| Protozoa | **log** | 2–5 | >6 | T&E Table 11-31, p. 1209 |
| Viruses | **log** | 0–2 | 2–7 | T&E Table 11-31, p. 1209 |

The virus row is the one to be careful with. T&E states in prose that "the major distinction
between UF and MF is that UF can remove viruses whereas MF cannot" (p. 1204), and the
table's own footnote records four different UF membranes on the same water giving mean
virus log removals of 3.8, 5.0, 6.5 and 7.5 (Sakaji, 2006). Virus rejection is a property
of the specific membrane, not of the class.

**Turbidity and TSS in the permeate** (T&E Table 11-32, p. 1210): MF and UF both give
0.1–0.4 NTU and 0–1 mg/L TSS.

**Flow recovery:**

| Parameter | Form | Low | Typical | High | Source |
|---|---|---|---|---|---|
| MF product recovery, vacuum type, feed TDS 800–1200 mg/L | % | 85 | — | 95 | T&E Table 11-30, p. 1208 |
| MF product recovery, pressure type | % | 85 | — | 95 | T&E Table 11-30, p. 1208 |
| UF product recovery | % | 85 | — | 95 | T&E Table 11-30, p. 1208 |
| MF/UF recovery, drinking water | % | — | >95 | — | SWT Table 12-4, p. 829, and Table 12-1, p. 824 |

T&E's footnote to Table 11-30 matters for anyone modelling a household unit: the 85–95%
figures are for **cross-flow** mode. "In dead end mode all of the water passes through the
membrane" — i.e. recovery is 100% less the backwash, and most small drinking-water
installations are dead-end.

Operating pressure 34–200 kPa (MF pressure type), 68–350 kPa (UF); flux 40–60 L/m²·h;
energy 0.2–0.3 kWh/m³ (T&E Table 11-30, p. 1208). SWT gives transmembrane pressure
0.2–1 bar and flux 30–170 L/m²·h (Table 12-1, p. 824). Filtration cycle 30–90 min,
backwash 1–3 min, no ripening period (SWT Table 12-4, p. 829).

SWT's summary line for the whole class: removal efficiency of targeted impurities
"frequently 99.9999% or greater" (Table 12-1, p. 824) — a straining process, so the
efficiency is a property of pore size and membrane integrity, not of operating conditions.

### Nanofiltration (NF)

| Constituent | Form | NF | "Loose" RO | Source |
|---|---|---|---|---|
| Total dissolved solids | % | 40–60 | — | T&E Table 11-33, p. 1211 |
| Total organic carbon | % | 90–98 | — | T&E Table 11-33, p. 1211 |
| Colour | % | 90–96 | — | T&E Table 11-33, p. 1211 |
| Hardness | % | 80–85 | — | T&E Table 11-33, p. 1211 |
| Sodium chloride | % | 10–50 | 70–95 | T&E Table 11-33, p. 1211 |
| Sodium sulfate | % | 80–95 | 80–95 | T&E Table 11-33, p. 1211 |
| Calcium chloride | % | 10–50 | 80–95 | T&E Table 11-33, p. 1211 |
| Magnesium sulfate | % | 80–95 | 95–98 | T&E Table 11-33, p. 1211 |
| Nitrate | % | 80–85 | 85–90 | T&E Table 11-33, p. 1211 |
| Fluoride | % | 10–50 | — | T&E Table 11-33, p. 1211 |
| Arsenic (V) | % | <40 | — | T&E Table 11-33, p. 1211 |
| Atrazine | % | 85–90 | — | T&E Table 11-33, p. 1211 |
| Bacteria | **log** | 3–6 | 3–6 | T&E Table 11-33, p. 1211 |
| Protozoa | **log** | >6 | >6 | T&E Table 11-33, p. 1211 |
| Viruses | **log** | 3–5 | 3–5 | T&E Table 11-33, p. 1211 |
| Divalent ions (Ca²⁺, Mg²⁺) | % | 80–95 | — | SWT p. 1341 |

TDS in permeate 50–100 mg/L, TOC 1–5 mg/L, turbidity 0.01–0.1 NTU (T&E Table 11-32,
p. 1210). Product recovery **85–90%** at feed TDS 800–1200 mg/L; operating pressure
700–1400 kPa; flux 14–20 L/m²·h; energy 0.4–0.5 kWh/m³ (T&E Table 11-30, p. 1208). SWT
gives NF feed pressure 5–10 bar (p. 1345).

T&E's footnote on the microbial rows: "Theoretically all microorganisms should be removed.
The reported values reflect integrity concerns." The log figures are what a real module
with real seals achieves, not what the pore size implies.

### Reverse osmosis (RO)

| Constituent | Form | Low | High | Source |
|---|---|---|---|---|
| Total dissolved solids | % | 90 | 98 | T&E Table 11-34, p. 1212 |
| Total organic carbon | % | 90 | 98 | T&E Table 11-34, p. 1212 |
| Colour | % | 90 | 96 | T&E Table 11-34, p. 1212 |
| Hardness | % | 90 | 98 | T&E Table 11-34, p. 1212 |
| Sodium chloride | % | 90 | 99 | T&E Table 11-34, p. 1212 |
| Sodium sulfate | % | 90 | 99 | T&E Table 11-34, p. 1212 |
| Calcium chloride | % | 90 | 99 | T&E Table 11-34, p. 1212 |
| Magnesium sulfate | % | 95 | 99 | T&E Table 11-34, p. 1212 |
| Nitrate | % | 84 | 96 | T&E Table 11-34, p. 1212 |
| Fluoride | % | 90 | 98 | T&E Table 11-34, p. 1212 |
| Arsenic (V) | % | 85 | 95 | T&E Table 11-34, p. 1212 |
| Atrazine | % | 90 | 96 | T&E Table 11-34, p. 1212 |
| Bacteria | **log** | 4 | 7 | T&E Table 11-34, p. 1212 |
| Protozoa | **log** | >7 | | T&E Table 11-34, p. 1212 |
| Viruses | **log** | 4 | 7 | T&E Table 11-34, p. 1212 |

TDS in permeate 25–50 mg/L, TOC 0.1–1 mg/L, turbidity 0.01–0.1 NTU (T&E Table 11-32,
p. 1210).

**Flow recovery — this is where the two books diverge most sharply, and correctly so,
because they are describing different feed waters:**

| Feed water | Recovery, % | Source |
|---|---|---|
| Wastewater, TDS 800–1200 mg/L | 80–85 | T&E Table 11-30, p. 1208 |
| Low-pressure RO / colored groundwater | ~90 | SWT p. 1344 and Table 12-1, p. 824 |
| Brackish groundwater, TDS 1000–5000 mg/L | intermediate; SWT notes design differs from seawater but gives no single figure | SWT p. 1341 |
| Seawater, TDS ~35,000 mg/L | 30–55 (T&E) / ~50 (SWT) | T&E Table 11-30, p. 1208; SWT p. 1344, Table 12-1, p. 824 |

Operating pressure 800–1900 kPa on wastewater, 4800–6900 kPa on seawater; flux
14–20 L/m²·h; energy 0.5–0.65 kWh/m³ on wastewater without energy recovery versus
9–12 kWh/m³ on seawater without recovery (T&E Table 11-30, p. 1208). SWT gives 10–30 bar
for low-pressure and brackish RO, 55–85 bar for seawater (p. 1345). Energy recovery devices
recover 25–45% (Pelton wheel) or 45–65% (isobaric) of retentate energy, but because
wastewater RO runs at low feed pressure the *overall* process energy reduction is only
6–12%; in seawater desalination it is 30–75% (T&E p. 1211).

**Not reported anywhere for RO:** BOD, COD, TSS, TN as a whole, or TP as a whole. T&E gives
rejection by *species* (nitrate, sulfate, chloride) rather than by aggregate parameter,
which is the honest way to state it for a diffusion-controlled process — but it means the
ontology cannot key an RO removal table to "total nitrogen" from these sources.

### Train-level effluent quality (useful for cross-checking any composed model)

T&E Table 11-5 (p. 1128) is the one table that puts every level of treatment side by side.
It is *effluent quality*, not removal, and it is the right table to validate a simulated
train against.

| Constituent | Unit | Untreated | Conv. AS | Conv. AS + filtration | AS + BNR | AS + BNR + filtration | MBR | AS + MF + RO |
|---|---|---|---|---|---|---|---|---|
| TSS | mg/L | 130–389 | 5–25 | 2–8 | 5–20 | 1–4 | <1–5 | ≤1 |
| BOD | mg/L | 133–400 | 5–25 | <5–20 | 5–15 | 1–5 | <1–5 | ≤1 |
| COD | mg/L | 339–1016 | 40–80 | 30–70 | 20–40 | 20–30 | <10–30 | ≤2–10 |
| Total nitrogen | mg N/L | 23–69 | 15–35 | 15–35 | 3–8 | 2–5 | <10 | ≤1 |
| Total phosphorus | mg P/L | 3.7–11 | 3–10 | 3–8 | 1–2 | ≤2 | <0.3–5 | ≤0.5 |
| Turbidity | NTU | — | 2–15 | 0.5–4 | 2–8 | 0.3–2 | 0.1–1 | 0.01–1 |
| **TDS** | mg/L | 374–1121 | **500–700** | **500–700** | **500–700** | **500–700** | **500–700** | **≤5–40** |
| Total coliform | no./100 mL | 10⁶–10¹⁰ | 10⁴–10⁵ | 10³–10⁵ | 10⁴–10⁵ | 10⁴–10⁵ | <100 | <0 |
| Protozoan cysts/oocysts | no./100 mL | 10¹–10⁵ | 10¹–10² | 0–10 | 0–10 | 0–1 | 0–1 | <0 |
| Viruses | PFU/100 mL | 10¹–10⁴ | 10¹–10³ | 10¹–10³ | 10¹–10³ | 10¹–10³ | 10⁰–10³ | <0 |

The TDS row is the giveaway that no separation process short of RO touches dissolved
solids: it is flat at 500–700 mg/L across six treatment levels and only drops at the RO
step.

---

## Where the books are silent or disagree

- **Nutrients and dissolved organics are simply not tabulated for gravity or granular
  separation.** For the primary clarifier, secondary clarifier, DAF cell, granular filter,
  screen and grit chamber, neither book gives a COD, TN, TP or TDS removal figure. This is
  consistent rather than accidental — these units remove particles, and whatever N or P
  they remove rides on the particles. If the ontology needs a TN or TP removal for a
  clarifier, it will have to be derived from a particulate-fraction assumption about the
  influent, and that assumption must be recorded as a modelling choice, not attributed to
  either book. The one clean cross-check available is T&E Table 11-5 (above), which shows
  TN essentially unchanged (15–35 mg/L) across conventional AS with and without filtration
  — filtration adds nothing to nitrogen removal.
- **DAF has almost no published removal efficiency in either book.** SWT gives one hard
  number (2–2.5 log *Giardia* and *Cryptosporidium*) and one qualitative claim ("excellent
  algae removal"); T&E's DAF section is entirely about air-to-solids ratio and rise
  velocity and gives no constituent removals at all. Both books say the same thing about
  why: performance depends on the surface chemistry of the particulate matter, so
  "laboratory and pilot-plant tests should be performed to yield the necessary design
  criteria" (T&E p. 406). A DAF removal table in the ontology will be thinner than the
  others, and that should be visible rather than papered over.
- **DAF recycle rate: 6–12% (SWT) versus 15–120% (T&E).** This looks like a contradiction
  and is not one, but the ontology must not merge the ranges. SWT's 6–12% is drinking-water
  practice with a properly sized saturator at 400–700 kPa. T&E's 15–120% is wastewater and
  sludge-thickening practice, where the feed carries far more solids and far more air must
  be delivered per unit of flow. They are the same parameter measured on two different
  applications of the same equipment. Report both with their application labelled; do not
  take a midpoint.
- **Grit removal efficiency effectively does not exist as a measured quantity.** T&E states
  outright that the efficiencies of grit removal systems cannot be compared, because sieve
  analyses are not run on chamber influent and effluent and everything known about grit
  comes from what was collected rather than what arrived (p. 367). The 90% and 50–65%
  figures are *design outcomes* keyed to a chosen sand-equivalent size, not observations.
  A grit-chamber removal table keyed to a water-quality parameter would be inventing a
  quantity the literature does not measure; keying it to a design SES is defensible.
- **Coarse screens have no removal efficiency in either book, by design.** They are
  reported by screenings volume (L per 10³ m³) and moisture content. If the ontology wants
  a "removal" for a bar rack, the honest quantity is a volumetric solids capture rate, not
  a percentage of a water-quality parameter.
- **Primary clarifier BOD/TSS removal is a formula, not a table.** T&E gives Fig. 5-51 (a
  graph from Greeley, 1938) and Eq. 5-45, a rectangular hyperbola R = t/(a + bt) fitted to
  it. The typical/low/high values in the table above are computed from that equation over
  T&E's own design detention range, not read off a published table, and they are marked as
  such. T&E adds a warning worth carrying: the removal curves "do not account for the
  transformation in wastewater characteristics that actually occurs" — larger, slowly
  biodegradable solids settle first, so primary effluent is *more* volatile than the
  removal percentage implies. A percent-removal model of a primary clarifier is
  systematically wrong about what it passes on to the biological stage.
- **Secondary clarifier removal is reported as an effluent concentration, never as a
  percentage.** T&E gives 6–30 mg/L TSS and 3–15 NTU from activated sludge and trickling
  filter plants (p. 1157). The percentage is undefined because the clarifier's influent is
  mixed liquor at 2000–4000 mg/L, so a "removal efficiency" would be 99%+ and would tell
  you nothing about effluent quality. For a clarifier the effluent concentration is the
  meaningful quantity, and the ontology's removal-table design should be able to express
  that as an alternative to a percentage — otherwise secondary clarifiers cannot be
  represented honestly.
- **Two RAS/underflow numbers that must not be conflated.** See the secondary clarifier
  section. The 0.21–0.41 recycle ratio is from a single worked example (T&E p. 906), not a
  typical-values table — no table of typical RAS ratios was found in the sections read
  (Chapters 5, 8 and 13). The ~1% waste-activated-sludge fraction is computed from Tables
  13-7 and 13-8 and is the fraction that actually leaves the liquid train.
- **The two books measure filter performance in incompatible units.** T&E reports depth
  filter output as TSS in mg/L and turbidity in NTU on secondary effluent; SWT reports it
  as turbidity alone against a 0.1 NTU goal and a 0.3 NTU regulatory limit on raw surface
  water. Both are right for their feed. T&E's Eqs. 11-26 and 11-27 give the conversion
  factors, but note that the conversion is different for settled secondary effluent
  (2.0–2.4×) than for filtrate (1.3–1.6×) — one number cannot be used for both sides of
  the same unit.
- **Microbial removal is reported as log reduction by both books and should stay that
  way.** Every microbial figure above (MF/UF/NF/RO, depth filters, surface filters, DAF) is
  a log removal in the source. Only the microscreen (10–80% TSS) and fine screens
  (5–50% BOD/TSS) are percentages, and those are solids removals, not microbial. Converting
  a log removal to a percentage in the ontology would lose the information that matters —
  the difference between 4 log and 7 log is invisible at percentage precision.
- **Membrane virus rejection varies by more than an order of magnitude within one
  membrane class.** T&E's own footnote to Table 11-31 records four UF membranes on the same
  water giving mean virus log removals of 3.8, 5.0, 6.5 and 7.5. A single "UF removes
  viruses at N log" statement in the ontology would be false for most real modules; the
  2–7 log range is the honest published value, and the range is a property of the class,
  not measurement noise.
- **RO removal is stated by chemical species, not by aggregate parameter.** T&E gives
  nitrate 84–96%, sulfate 90–99%, chloride 90–99% — but no TN, no TP, no COD, no BOD, no
  TSS. Any RO table keyed to "total nitrogen" would be a modelling extrapolation. This is
  the same gap the h15 pass flagged from the primary literature (RO permeate reported as
  non-compliant with ISO 30500 for nitrogen), and the two findings agree: RO rejects
  charged nitrogen species well and small uncharged ones poorly, so an aggregate TN
  rejection number is not a well-defined quantity.
- **Nothing was found for faecal indicator removal by primary or secondary clarifiers.**
  The train-level table (T&E Table 11-5) shows total coliform going from 10⁶–10¹⁰ in raw
  wastewater to 10⁴–10⁵ after conventional activated sludge, but that is the whole
  biological train including the clarifier, not the clarifier alone.

---

## Sources

Both are books in the user's Zotero library, read directly from the attached PDFs. Page
numbers below are the **printed book page** as it appears in the running head, which is
what a reader will find in the index. For anyone re-reading the PDFs: in T&E the PDF page
is the book page + 31; in SWT the PDF page is the book page + 12.

**Tchobanoglous, G., Stensel, H.D., Tsuchihashi, R., Burton, F.L. (2014). *Wastewater
Engineering: Treatment and Resource Recovery*, 5th ed. Metcalf & Eddy / AECOM,
McGraw-Hill.** Zotero item key `474RRWHA`.

- Ch. 5, §5-1 Screening: Table 5-2 (coarse screenings quantities), p. 311; Table 5-3 (fine
  screenings quantities), p. 312; Table 5-4 (bar rack design), p. 313; Table 5-6 (screening
  device classification), p. 320; **Table 5-7 (BOD and TSS removal with fine screens
  replacing primary sedimentation)**, p. 320; microscreens (TSS 10–80%, avg. 55%), p. 323.
- Ch. 5, §5-5 Grit Removal: grit composition and the "efficiencies cannot be compared"
  statement, p. 367; **Table 5-15 (grit quantities, separate vs. combined sewers)**, p. 368;
  sand equivalent size and the 90% / 50–65% removal figures, p. 369; surface loading rates
  per SES, pp. 369–370; **Table 5-16 (horizontal-flow grit chamber design)**, p. 371.
- Ch. 5, §5-6 Primary Sedimentation: **Fig. 5-51 and Eq. 5-45 (BOD and TSS removal vs.
  detention time, empirical constants a and b)**, pp. 391–392; **Table 5-19 (design
  information)**, p. 394; Table 5-20 (dimensions), p. 394; Fig. 5-53 (cold-weather detention
  multiplier), p. 395.
- Ch. 5, §5-8 Flotation: DAF description and recycle 15–120% of DAF effluent, p. 405;
  **float skimmings <1% (dissolved-air) vs. 3–7% (dispersed-air) of incoming flow**, p. 406,
  citing Eckenfelder (2000); A/S ratio 0.005–0.060 and Eqs. 5-47/5-48, pp. 406–407.
- Ch. 8, §8-10/8-11 Secondary clarifiers: worked example with R = 0.205 and 0.41, p. 906;
  **Table 8-34 (secondary clarifier overflow rate, solids loading, sidewater depth)**,
  p. 890; SVI and sludge blanket discussion, pp. 891–893.
- Ch. 11, §11-3: **Table 11-5 (typical range of effluent quality after various levels of
  treatment)**, p. 1128.
- Ch. 11, §11-5 Depth filtration: Table 11-10 (filter type descriptions), pp. 1147–1149;
  **Table 11-11 (operational characteristics incl. backwash percentage)**, p. 1151;
  **Table 11-12 (effluent quality variability, depth and surface filtration)**, p. 1152;
  Eqs. 11-26/11-27 (TSS–turbidity conversions), pp. 1150–1152; **coliform 0–1.0 log and
  virus 0–0.5 log removal without chemicals; MS2 mean 0.29 log across tertiary filters
  (Fig. 11-15)**, pp. 1155–1156; backwash 4–15% of plant flow, p. 1156; secondary effluent
  TSS 6–30 mg/L and turbidity 3–15 NTU, p. 1157; deep clarifiers <2 NTU, pp. 1157–1158.
- Ch. 11, §11-6 Surface filtration: **Table 11-22 (surface filter operational
  characteristics incl. 2–5% backwash)**, p. 1178; coliform 0–1.0 log and virus 0–0.5 log,
  p. 1180.
- Ch. 11, §11-7 Membrane filtration: Table 11-28 (applications), p. 1206; Table 11-29
  (constituent applicability by membrane class), p. 1207; **Table 11-30 (product recovery,
  operating pressure, flux, energy — wastewater and seawater)**, p. 1208; **Table 11-31
  (expected MF and UF performance on secondary effluent)**, p. 1209; **Table 11-32 (effluent
  quality variability, MF/UF/NF/RO/ED)**, p. 1210; **Table 11-33 (NF and loose-RO rejection
  rates)**, p. 1211; **Table 11-34 (RO performance)**, p. 1212; energy recovery device
  efficiencies, p. 1211; Table 11-35 (NF/RO design considerations), p. 1213.
- Ch. 13, §13-1: **Table 13-7 (dry solids produced per 10³ m³ by unit process)**, p. 1457;
  **Table 13-8 (expected solids concentrations by unit process)**, p. 1458; Eqs. 13-1/13-2
  (sludge specific gravity and volume), pp. 1458–1459.

**Crittenden, J.C., Trussell, R.R., Hand, D.W., Howe, K.J., Tchobanoglous, G. (2022).
*Stantec's Water Treatment: Principles and Design*, updated 3rd ed. Wiley.** Zotero item
key `M348UB5U`, PDF attachment `LNDERVM9`. The PDF has **no embedded outline**, so
navigation was by the printed contents page (p. vi–vii) and the +12 page offset.

- Ch. 10 Gravity Separation: Fig. 10-1 (settling type classification), p. 644; Example 10-7
  (plate settler flow patterns), pp. 685–686; **Table 10-7 (typical design criteria for
  sedimentation processes — rectangular, upflow, solids contact)**, p. 689; **Table 10-8
  (DAF advantages and disadvantages — 2–2.5 log *Giardia*/*Cryptosporidium*, 2–3% float
  solids, 10–20 m/h loading)**, p. 703; Fig. 10-23a (air loading vs. effluent turbidity),
  p. 706; **Table 10-9 (DAF design criteria — 6–12% recycle, 400–700 kPa saturator,
  6–10 g air/m³, 10–100 µm bubbles)**, pp. 714–715.
- Ch. 11 Granular Filtration: filter effluent turbidity <0.1 NTU after ripening and
  ripening 15 min–2 h, p. 734; backwash delivery systems (Table 11-9), p. 792; **rapid
  filter design example with net water recovery 98.3%**, pp. 796–799; **Table 11-10 (design
  criteria summary for the example filter)**, p. 799; biofiltration DOC removal 35–40%,
  p. 801.
- Ch. 12 Membrane Filtration: **Table 12-1 (membrane filtration vs. reverse osmosis —
  removal efficiency "frequently 99.9999% or greater" for MF/UF vs. "typically 50–99%" for
  NF/RO; recovery >95% vs. 50–90%; transmembrane pressure; flux)**, p. 824; Table 12-3
  (membrane configurations and packing densities), p. 828; **Table 12-4 (operating
  characteristics of membrane vs. rapid granular filters — flux, pressure, cycle duration,
  recovery >95% for both)**, p. 829.
- Ch. 17 Reverse Osmosis: Table 17-2 (seawater composition), p. 1340; **NF removes 80–95%
  of divalent ions with low monovalent removal**, p. 1341; **recovery ~50% (seawater) to
  ~90% (low-pressure RO)**, p. 1344; **feed pressure 5–10 bar (NF), 10–30 bar (low-pressure
  and brackish RO), 55–85 bar (seawater RO)**, p. 1345; pretreatment requirements (5 µm
  cartridge minimum), p. 1345.

### Note on what was not read

Only the sections listed above were opened. In particular: T&E Ch. 6 (chemical
precipitation, which would carry the chemical-P-removal numbers that a clarifier with
coagulant addition achieves), Ch. 12 (disinfection log credits), and Ch. 15 (sidestream
treatment) were not read, nor were SWT Ch. 9 (coagulation and flocculation) or Ch. 13
(disinfection). If the ontology later needs coagulant-assisted clarifier performance or
regulatory log-removal credits under the US Surface Water Treatment Rule, those chapters
are where they live and this pass did not cover them.
