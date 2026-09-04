# Biological and conversion units — removal numbers from the two reference works

Research pass for h16, biological and conversion units only. Sources are the two
reference works in the library, read page-by-page from their PDFs: Tchobanoglous et al.
(2014) and Crittenden et al. (2022). Every number below carries the table and page it came
from. Where the books disagree, or where one is silent, that is said plainly rather than
smoothed over. Numbers I derived by arithmetic from two book tables are labelled
**derived** and the arithmetic is shown; nothing derived is presented as if the book
printed it.

## How the books actually express performance

This matters before any table below is read.

**Tchobanoglous does not publish percent-removal tables for suspended-growth processes.**
For activated sludge, MBR and BNR the book gives *effluent concentration ranges* after a
named level of treatment (Table 11-5), and gives *design parameters* — SRT, F/M, MLSS,
volumetric loading — for each process variant (Table 8-19). It never prints a "COD removal
= X%" cell for these units. Percent removals for them can only be inferred by pairing
Table 11-5's effluent column against its untreated-wastewater column, which is what I have
done below, marked **derived**.

**Attached-growth is the exception.** Trickling filters *are* given as percent BOD removal
(Table 9-1), because the historical rock-filter design tradition was built that way.

**Disinfection units are never given as removals at all.** Both books express disinfection
as a *dose* (CT in mg·min/L, or UV dose in mJ/cm²) required to reach a stated log
inactivation of a stated organism. Tchobanoglous is explicit that site-specific testing is
required and that tabulated CT values "often do not match what is observed in the field"
(p. 1307). The tables are kept in that form here.

**Anaerobic digesters are not given as water-quality removals either.** A digester is a
sludge stabilisation unit; its performance metric in both books is percent volatile-solids
destruction and gas yield, not BOD/TN/TP removal from a water stream.

---

## Table 11-5 — the one table that covers most of the units at once

Tchobanoglous, Table 11-5, "Typical range of effluent quality after various levels of
treatment", book p. 1128 (PDF p. 1159). All values mg/L unless noted. `<` and `≤` are as
printed in the book.

| Constituent | Untreated | Conventional AS ᵃ | Conventional AS + filtration ᵃ | AS with BNR ᵇ | AS with BNR + filtration ᵇ | Membrane bioreactor | AS + MF + RO |
|---|---|---|---|---|---|---|---|
| TSS | 130–389 | 5–25 | 2–8 | 5–20 | 1–4 | <1–5 | ≤1 |
| Colloidal solids | — | 5–25 | 5–20 | 5–10 | 1–5 | 0.5–4 | ≤1 |
| BOD | 133–400 | 5–25 | <5–20 | 5–15 | 1–5 | <1–5 | ≤1 |
| COD | 339–1016 | 40–80 | 30–70 | 20–40 | 20–30 | <10–30 | ≤2–10 |
| TOC | 109–328 | 20–40 | 15–30 | 10–20 | 1–5 | <0.5–5 | 0.1–1 |
| Ammonia N | 14–41 | 1–10 | 1–6 | 1–3 | 1–2 | <1–5 | ≤0.1 |
| Nitrate N | 0–trace | 5–30 | 5–30 | <2–8 | 1–8 | <8 ᶜ | ≤1 |
| Total nitrogen | 23–69 | 15–35 | 15–35 | 3–8 | 2–5 | <10 ᶜ | ≤1 |
| Total phosphorus | 3.7–11 | 3–10 | 3–8 | 1–2 | ≤2 | <0.3 ᵈ–5 | ≤0.5 |
| Turbidity, NTU | — | 2–15 | 0.5–4 | 2–8 | 0.3–2 | 0.1–1 | 0.01–1 |
| Total coliform, no./100 mL | 10⁶–10¹⁰ | 10⁴–10⁵ | 10³–10⁵ | 10⁴–10⁵ | 10⁴–10⁵ | <100 | <0 |
| Protozoan cysts/oocysts, no./100 mL | 10¹–10⁵ | 10¹–10² | 0–10 | 0–10 | 0–1 | 0–1 | <0 |
| Viruses, PFU/100 mL | 10¹–10⁴ | 10¹–10³ | 10¹–10³ | 10¹–10³ | 10¹–10³ | 10⁰–10³ | <0 |

ᵃ Conventional activated sludge treatment here *includes nitrification*.
ᵇ BNR = biological nutrient removal, for nitrogen and phosphorus.
ᶜ With an anoxic stage.
ᵈ With coagulant addition.

---

## Activated sludge bioreactor (conventional, with nitrification)

### Removal

The book's only stated headline removal for conventional activated sludge is the
secondary-treatment standard it was designed against: **85 percent BOD and TSS removal**
(Tchobanoglous, §8-1, "Evolution of the Conventional Activated Sludge Process", book
p. 702).

| Parameter | Form the book uses | Value | Citation |
|---|---|---|---|
| BOD | effluent conc. | 5–25 mg/L | Table 11-5, p. 1128 |
| BOD, TSS | percent | 85% (the design standard) | §8-1, p. 702 |
| COD | effluent conc. | 40–80 mg/L | Table 11-5, p. 1128 |
| TSS | effluent conc. | 5–25 mg/L | Table 11-5, p. 1128 |
| Ammonia N | effluent conc. | 1–10 mg/L | Table 11-5, p. 1128 |
| Total nitrogen | effluent conc. | 15–35 mg/L | Table 11-5, p. 1128 |
| Total phosphorus | percent | **20–25%** (assimilation into biomass only, no EBPR) | §8-8, p. 861 |
| Total phosphorus | effluent conc. | 3–10 mg/L | Table 11-5, p. 1128 |
| Turbidity | effluent conc. | 2–15 NTU | Table 11-5, p. 1128 |
| Total coliform | **percent and log** | **90–98%, i.e. 1–1.7 log** | Table 12-4, p. 1306 |

Table 12-4 ("Removal or destruction of total coliform by different treatment processes",
p. 1306) is the only place in the book that gives a treatment unit as both a percent and a
log removal for a pathogen indicator. Its footnote warns that the log-removal *credit*
allowed by regulators varies state to state.

**Derived** percent removals, Table 11-5 untreated column against the conventional-AS
column (my arithmetic, not the book's): BOD 81–99%, COD 76–96%, TSS 81–99%, ammonia N
29–98%, TN 0–78%, TP 0–73%. The wide low ends are an artefact of pairing the weakest
influent with the worst effluent; they are not a claim that a plant ever performs that
badly on a given day.

### Design parameters (for the record — these size the unit, they do not predict removal)

Tchobanoglous Table 8-19, "Typical design parameters for commonly used activated sludge
processes", book p. 793:

| Process | SRT, d | F/M, kg BOD/kg MLVSS·d | Volumetric loading, kg BOD/m³·d | MLSS, mg/L | HRT, h |
|---|---|---|---|---|---|
| Conventional plug flow | 3–15 | 0.2–0.4 | 0.3–0.7 | 1000–3000 | 4–8 |
| Complete mix | 3–15 | 0.2–0.6 | 0.3–1.6 | 1500–4000 | 3–6 |
| Step feed | 3–15 | 0.2–0.4 | 0.7–1.0 | 1500–4000 | 3–5 |
| High-rate aeration | 0.5–2 | 1.5–2.0 | 1.2–2.4 | 500–1500 | 1–2 |
| High-purity oxygen | 1–4 | 0.5–1.0 | 1.3–3.2 | 2000–4000 | 1–3 |
| Sequencing batch reactor | 15–30 | 0.04–0.1 | 0.1–0.3 | 2000–5000 | 15–40 |

### Flow recovery

The book gives no recovery fraction. It gives the sludge-production and sludge-solids
inputs from which one follows.

- Dry solids produced: **70–100 kg per 10³ m³ wastewater treated, typical 80**
  (Table 13-7, p. 1457). Sludge specific gravity 1.05.
- Waste activated sludge solids concentration: **0.5–1.5%, typical 0.8%** with primary
  settling; 0.8–2.5%, typical 1.3% without (Table 13-8, p. 1458).

**Derived** wasted volume, using V = M/(ρ·S·P) from Eq. 13-2, p. 1459:
80/(1000 × 1.05 × 0.008) = **9.5 m³ per 1000 m³, i.e. ~0.95% of flow wasted, ~99.05%
recovered**. Bounds 70/(1000 × 1.05 × 0.015) = 4.4 m³ to 100/(1000 × 1.05 × 0.005) = 19.0 m³,
so **0.44–1.9% of flow wasted**.

---

## Activated sludge, extended aeration / oxidation ditch

Tchobanoglous describes extended aeration (Table 8-18(g), p. 789) as SRT 20–30 d, HRT ≥24 h,
generally without primary clarification, producing well-stabilised biosolids. The oxidation
ditch (Table 8-18(h), p. 789) is a ring channel at 0.25–0.30 m/s with a recirculation
flowrate 20–30× the influent, so it kinetically resembles complete-mix with plug flow along
the channel; denitrification may occur downstream of the aeration zone.

**The book publishes no separate effluent-quality column for extended aeration.** Table 11-5
has no extended-aeration entry. Table 8-20 (p. 793–794) says only "high quality effluent
possible" and "well stabilised sludge; low biosolids production" as qualitative advantages.
So for water-quality removal there is no distinct number: the conventional-AS column of
Table 11-5 is the closest the book offers, and using it for extended aeration is my
substitution, not the book's.

| Design parameter | Extended aeration | Oxidation ditch | Citation |
|---|---|---|---|
| SRT, d | 20–40 | 15–30 | Table 8-19, p. 793 |
| F/M, kg BOD/kg MLVSS·d | 0.04–0.1 | 0.04–0.1 | Table 8-19, p. 793 |
| Volumetric loading, kg BOD/m³·d | 0.1–0.3 | 0.1–0.3 | Table 8-19, p. 793 |
| MLSS, mg/L | 2000–4000 | 3000–5000 | Table 8-19, p. 793 |
| HRT, h | 20–30 | 15–30 | Table 8-19, p. 793 |

### Flow recovery

- Dry solids: **80–120 kg per 10³ m³, typical 100** (Table 13-7, p. 1457, footnote:
  assuming no primary treatment). Sludge specific gravity 1.015.
- Solids concentration, WAS without primary settling: 0.8–2.5%, typical 1.3%
  (Table 13-8, p. 1458).

**Derived**: 100/(1000 × 1.015 × 0.013) = **7.6 m³ per 1000 m³, ~0.76% of flow wasted**;
bounds 3.2–14.8 m³, i.e. **0.32–1.5% wasted**.

Note the apparent contradiction with Table 8-20's "low biosolids production" claim: extended
aeration produces *more* dry solids per m³ of wastewater in Table 13-7 (100 vs 80) than
conventional AS, because the extended-aeration figure assumes no primary clarifier ahead of
it, so the primary solids arrive at the aeration basin instead. The solids are better
stabilised, not fewer.

---

## Membrane bioreactor (MBR)

### Removal

| Parameter | Form | Value | Citation |
|---|---|---|---|
| TSS | effluent conc. | <1–5 mg/L | Table 11-5, p. 1128 |
| BOD | effluent conc. | <1–5 mg/L | Table 11-5, p. 1128 |
| COD | effluent conc. | <10–30 mg/L | Table 11-5, p. 1128 |
| TOC | effluent conc. | <0.5–5 mg/L | Table 11-5, p. 1128 |
| Ammonia N | effluent conc. | <1–5 mg/L | Table 11-5, p. 1128 |
| Total nitrogen | effluent conc. | **<10 mg/L, with an anoxic stage** | Table 11-5, p. 1128 |
| Total phosphorus | effluent conc. | **<0.3 (with coagulant addition) to 5 mg/L** | Table 11-5, p. 1128 |
| Turbidity | effluent conc. | 0.1–1 NTU | Table 11-5, p. 1128 |
| Total coliform | effluent conc. | <100 per 100 mL | Table 11-5, p. 1128 |
| Protozoan cysts/oocysts | effluent conc. | 0–1 per 100 mL | Table 11-5, p. 1128 |
| Viruses | effluent conc. | 10⁰–10³ PFU/100 mL | Table 11-5, p. 1128 |

**Derived** percent removals from Table 11-5: BOD ~98.8–99.7%, COD ~97–99%, TSS ~98.7–99.7%,
ammonia N ~88–98%, coliform ≥4 to ≥8 log.

### What the membrane alone does, separated from the biology

This is the key to the nutrient question. Tchobanoglous Table 11-31, "Expected performance
of microfiltration and ultrafiltration membranes on secondary effluent", book p. 1209 —
MBRs use MF (0.01–0.40 µm) or UF (0.01–0.10 µm) membranes (§8-12, p. 914):

| Constituent | Microfiltration | Ultrafiltration |
|---|---|---|
| TOC | 45–65% | 50–75% |
| BOD | 75–90% | 80–90% |
| COD | 70–85% | 75–90% |
| TSS | 95–98% | 96–99.9% |
| TDS | 0–2% | 0–2% |
| **NH₃-N** | **5–15%** | **5–15%** |
| **NO₃-N** | **0–2%** | **0–2%** |
| **PO₄** | **0–2%** | **0–2%** |
| SO₄²⁻ | 0–1% | 0–1% |
| Cl⁻ | 0–1% | 0–1% |
| Total coliform | 2–5 log | 3–6 log |
| Faecal coliform | 2–5 log | 3–6 log |
| Protozoa | 2–5 log | >6 log |
| Viruses | 0–2 log | 2–7 log |

The membrane removes essentially **no** dissolved nutrients. Whatever nitrogen and
phosphorus an MBR removes, it removes biologically or by coagulant addition, not by
filtration.

### MBR design and operating characteristics

Tchobanoglous Table 8-35, book p. 915, across GE Zenon / Kubota / Mitsubishi / Siemens /
Huber: pore size 0.04 µm (0.4 µm for Kubota plate), UF or MF, specific surface area
150–334 m²/m³, operational TMP 3–14 kPa (hollow fibre) or 14–55 kPa (flat plate),
pretreatment screening 1–3 mm, recovery cleaning 2–4 times per year with hypochlorite and
citric acid.

Design MLSS 8000–12,000 mg/L is most cost-effective, though systems can run at
15,000–25,000 mg/L (§8-12, p. 914). MBRs are generally designed with SRT ≥10 d; fouling
worsens below 10 d (p. 917). Membrane-zone recycle is 4–6× influent flow to prevent
excessive MLSS in the membrane compartment (p. 913) — this is internal recirculation, not a
loss of product water.

### Flow recovery

All the flow leaves as permeate except the wasted mixed liquor. The book gives no MBR row
in Table 13-7 and states no MBR recovery fraction. Table 11-30 (p. 1208) lists **85–95%
product recovery** for standalone microfiltration and ultrafiltration in wastewater, but
its footnote restricts that to cross-flow mode; MBR membranes are submerged and effectively
dead-end, and the footnote says in dead-end mode all of the water passes through the
membrane. So **the 85–95% figure should not be applied to an MBR.**

**Derived**, using the activated-sludge dry-solids yield (70–100 kg per 10³ m³, Table 13-7)
at MBR MLSS 0.8–1.2% (§8-12, p. 914): wasted volume 5.6–11.9 m³ per 1000 m³, i.e.
**~0.6–1.2% of flow wasted, ~98.8–99.4% recovered**. This pairs two tables the book never
pairs; treat as an estimate.

---

## Trickling filter / fixed-film reactor

Tchobanoglous Table 9-1, "Trickling filter process applications and representative design
parameters when treating primary effluent", book p. 950. This is the book's cleanest
percent-removal table for a biological unit.

| Design parameter | Low-rate BOD removal | High-rate BOD removal (rock) | High-rate BOD removal (plastic) | BOD removal + nitrification | Partial BOD removal (roughing) |
|---|---|---|---|---|---|
| **BOD removal efficiency** | **80–90%** | **80–90%** | **70–90%** | **85–90%** | **40–70%** |
| Packing | rock | rock | plastic | plastic or rock | plastic |
| Ventilation | natural | forced air | forced air | forced air | forced air |
| Organic loading, kg BOD/m³·d | 0.08–0.3 | 0.6–1.6 | 0.6–2.4 | 0.08–0.4 | 1.6–3.5 |
| Hydraulic loading, m³/m²·d | 1–4 | 4–40 | 15–75 | 5–16 | 40–100 |
| Recirculation ratio | 0–1 | 1–2 | 1–2 | 1–2 | 0–2 |
| Depth, m | 1–2.5 | 1–2.5 | 3–12 | 3–12 (P), 1–2.5 (R) | 0.9–6 |
| Effluent BOD | <30 mg/L | <30 | <30 | <20 | >30 |
| Effluent NH₄-N | <5 mg/L | >5 | >5 | <3 | — |

Supporting text: at 0.07–0.25 kg BOD/m³·d, "secondary treatment is achieved with 85 to 90
percent BOD removal" (p. 951); at >1.6 kg BOD/m³·d roughing filters achieve "partial BOD
removal in the range of 50 to 70 percent" (p. 953) — note this 50–70% differs from Table 9-1's
40–70% for the same column. Both are printed in the same section; the disagreement is the
book's own and is not resolved here.

**Total coliform: 90–95% removal, i.e. 1–1.3 log** (Table 12-4, p. 1306).

Tertiary nitrifying trickling filters after secondary treatment reach effluent NH₄-N
"<1.0 mg/L at warm temperatures and from <1 to 4 mg/L at cold temperatures", hydraulic
loading 0.40–1.0 L/m²·s (p. 981). Maximum ammonia-N removal flux J_N,max is
**1.1–2.9 g N/m²·d** across seven reported installations (Table 9-7, p. 983).

The book gives **no** trickling filter numbers for COD, total nitrogen, total phosphorus or
turbidity.

### Flow recovery

- Dry solids: **60–100 kg per 10³ m³, typical 70** (Table 13-7, p. 1457). Sludge specific
  gravity 1.025. Roughing filters: "included in biosolids production from secondary
  treatment processes", no separate figure.
- Trickling filter humus solids: **1–3%, typical 1.5%** (Table 13-8, p. 1458).

**Derived**: 70/(1000 × 1.025 × 0.015) = **4.6 m³ per 1000 m³, ~0.46% of flow wasted**;
bounds 2.0–9.8 m³, i.e. **0.20–0.98%**.

---

## Chlorine contact basin / disinfection contact tank

Both books give this as dose, not removal. Nothing else is credited to a chlorine contactor.

### CT required for a stated log inactivation

Tchobanoglous Table 12-5, "Relative CT values for various levels of inactivation ... in
filtered secondary effluent (pH ~7.5, ~20 °C)", book p. 1308–1309. Units mg·min/L.

| Organism class | Disinfectant | 1-log | 2-log | 3-log | 4-log |
|---|---|---|---|---|---|
| Bacteria (total coliform) | Chlorine (free) | 0.4–0.6 | 0.8–1.2 | 1.2–1.8 | 1.6–2.4 |
| Bacteria | Chloramine | 50–70 | 95–150 | 140–220 | 200–300 |
| Bacteria | Chlorine dioxide | 0.4–0.6 | 0.8–1.2 | 1.2–1.8 | 1.6–2.4 |
| Virus | Chlorine (free) | — | 1.5–1.8 | 2.2–2.6 | 3–3.5 |
| Virus | Chloramine | — | 370–400 | 550–600 | 750–800 |
| Virus | Chlorine dioxide | — | 5–5.5 | 9–10 | 12.5–13.5 |
| *Cryptosporidium* | Chlorine (free) | — | 2000–2600 | 4000–5000 | — |
| *Cryptosporidium* | Chloramine | — | 4000–5000 | 8000–10,000 | — |
| *Cryptosporidium* | Chlorine dioxide | — | 120–150 | 235–260 | 350–400 |
| *Giardia lamblia* cysts | Chlorine (free) | — | 20–30 | 45–55 | 70–80 |
| *Giardia lamblia* cysts | Chloramine | — | 400–450 | 800–900 | 1100–1300 |
| *Giardia lamblia* cysts | Chlorine dioxide | — | 5–5.5 | 9–11 | 15–16 |

Footnotes that qualify the whole table: CT values are highly temperature and pH sensitive,
and disinfection rates increase by a factor of 2 to 3 for each 10 °C rise. The 4-log column
is only for the linear part of the dose-response curve; depending on particle size
distribution, "much higher CT values may be needed". Bacterial values are for total
coliform, with "significantly lower CT values ... reported for faecal coliform and E. coli".
Free or combined chlorine "is not an effective disinfectant for *Cryptosporidium*".

### Chlorine dose required to hit an effluent coliform standard

Tchobanoglous Table 12-14, book p. 1331 — combined chlorine unless noted, 30 min contact,
decay factor 0.6. This is the closest the book comes to a per-unit-kind chlorine number.

| Feed wastewater | Initial total coliform, MPN/100 mL | Dose for 1000 | for 200 | for 23 | for ≤2.2 |
|---|---|---|---|---|---|
| Raw wastewater | 10⁷–10⁹ | 16–30 mg/L | — | — | — |
| Primary effluent | 10⁷–10⁹ | 8–12 | 18–24 | — | — |
| Trickling filter effluent | 10⁵–10⁶ | 6–7.5 | 12–15 | 18–22 | — |
| Activated sludge effluent | 10⁵–10⁶ | 5.5–7.5 | 10–13 | 13–17 | — |
| Filtered activated sludge effluent | 10⁴–10⁶ | 2.5–3.5 | 5.5–7.5 | 10–13 | 13–17 |
| Nitrified effluent ᵃ | 10⁴–10⁶ | — | 0.02–0.03 | 0.03–0.04 | 0.04–0.05 |
| Filtered nitrified effluent ᵃ | 10⁴–10⁶ | — | 0.02–0.03 | 0.03–0.04 | 0.04–0.05 |
| Microfiltration effluent ᵃ | 10¹–10³ | — | — | 0.02–0.03 | 0.03–0.04 |
| Reverse osmosis ᵃ | ~0 | — | — | — | 0.01–0.02 |
| Septic tank effluent | 10⁷–10⁹ | 16–30 | 30–60 | — | — |
| Intermittent sand filter effluent | 10²–10⁴ | 1–2 | 2–4 | 3–6 | 4–8 |

ᵃ Based on free chlorine, independent of the dose needed to reach breakpoint.

Typical chlorine residual decay in a contact basin is **2 to 4 mg/L over about one hour**
(p. 1330). A worked example (Example 12-4, p. 1331–1332) gives a total dose of 10.5 mg/L in
summer and 6.1 mg/L in winter for filtered non-nitrified secondary effluent going from
10⁷/100 mL to 23/100 mL — split as 2.0 immediate demand + 2.5 (or 1.5) decay + 6.0 (or 2.6)
required residual.

Regulatory anchor: California requires a minimum **CT of 450 mg·min/L** on combined chlorine
residual with a 90 min modal contact time at peak flow for certain reclamation
applications, assumed to give **4-log poliovirus inactivation** (p. 1308).

Crittenden Table 13-1, book p. 910–911, gives typical drinking-water doses: **free chlorine
1–6 mg/L, combined chlorine (chloramine) 2–6 mg/L, chlorine dioxide 0.2–1.5 mg/L**; and
rates effectiveness qualitatively — free chlorine excellent on bacteria and viruses, fair to
poor on protozoa, good to poor on endospores; combined chlorine good on bacteria, fair on
viruses, poor on protozoa and endospores; chlorine dioxide excellent on bacteria and
viruses, good on protozoa, fair on endospores.

Crittenden Table 13-3, book p. 925–926, gives coefficients of specific lethality Λ (base e,
25 °C) from which log inactivation per unit CT follows directly. Selected chlorine rows:

| Organism | Disinfectant | Λ_CW, L/mg·min | b, mg·min/L | Λ_CS | Source cited |
|---|---|---|---|---|---|
| E. coli | Cl₂, pH 8.5, 2–5 °C | 3.75 | 0.2 | — | Butterfield et al. (1943) |
| E. coli | NH₂Cl | 0.0375 | 10 | — | Butterfield & Wattie (1946) |
| E. coli | ClO₂ | 3.3 | 0.33 | — | Scarpino et al. (1977) |
| Total coliform (wastewater) | HOCl | — | 0.005 | 1.2 | Selleck & Saunier (1978) |
| Total coliform | OCl⁻ | — | 0.1 | 1.9 | Selleck & Saunier (1978) |
| Total coliform | NH₂Cl | — | 3.0 | 2.8 | Selleck & Saunier (1978) |
| Total coliform | ClO₂ | — | 0.9 | 2.2 | Roberts et al. (1980) |
| Poliovirus | HOCl | 0.2 | — | — | Floyd & Sharp (1979) |
| *Giardia* | Cl₂, pH 7 | — | 68 | 3.8 | Haas & Heller (1990) |
| *C. parvum* | Cl₂, pH 6 | 0.0013 | 375 | — | Driedger et al. (2000) |
| *C. parvum* | NH₂Cl | 0.00077 | 5500 | — | Rennecker et al. (2001) |

Model coefficients for non-nitrified secondary effluent in the refined Collins-Selleck form
(N/N₀ = (CT/b)⁻ⁿ): **total coliform n = 2.8, b = 4.0; faecal coliform n = 2.8, b = 3.0**
(Tchobanoglous, p. 1329, citing Roberts et al. 1980, White 1999, Black & Veatch 2010) — with
the book's own caveat that the constants should be determined for the wastewater in
question.

### Flow recovery

Neither book states one, because a chlorine contact basin does not split its feed. All flow
passes; there is no sludge draw and no reject stream. The only mass leaving other than as
treated water is chlorine consumed by demand and decay.

---

## UV reactor

### Dose required for a stated log inactivation

Tchobanoglous Table 12-5, book p. 1308–1309, UV rows, mJ/cm²:

| Organism class | 1-log | 2-log | 3-log | 4-log |
|---|---|---|---|---|
| Bacteria (total coliform) | 10–15 | 20–30 | 30–45 | 40–60 |
| Virus ᵃ | — | 40–50 | 60–75 | 80–100 |
| *Cryptosporidium* | — | 2.5–3 | 6–7 | 12–13 |
| *Giardia lamblia* cysts | — | 2–2.5 | 5.5–6.6 | 11–13 |

ᵃ Except adenovirus, which needs as much as 160–200 mJ/cm² for 4-log inactivation.

### UV dose required to hit an effluent coliform standard

Tchobanoglous Table 12-32, book p. 1397 — the direct counterpart of the chlorine Table 12-14:

| Feed wastewater | Initial coliform, MPN/100 mL | Dose for 1000 | for 200 | for 23 | for ≤2.2 |
|---|---|---|---|---|---|
| Raw wastewater | 10⁷–10⁹ | 20–50 mJ/cm² | — | — | — |
| Primary effluent | 10⁷–10⁹ | 20–50 | — | — | — |
| Trickling filter effluent | 10⁵–10⁶ | 20–35 | 25–40 | 40–60 | 90–110 |
| Activated sludge effluent | 10⁵–10⁶ | 20–30 | 25–40 | 40–60 | 90–110 |
| Filtered activated sludge effluent | 10⁴–10⁶ | 20–30 | 25–40 | 40–60 | 80–100 |
| Nitrified effluent | 10⁴–10⁶ | 20–30 | 25–40 | 40–60 | 80–100 |
| Filtered nitrified effluent | 10⁴–10⁶ | 20–30 | 25–40 | 40–60 | 80–100 |
| Microfiltration effluent | 10¹–10³ | 5–10 | 10–15 | 15–30 | 40–50 |
| Reverse osmosis | <0 | — | — | — | 5–10 |
| Septic tank effluent | 10⁷–10⁹ | 20–40 | 25–50 | — | — |
| Intermittent sand filter effluent | 10²–10⁴ | 10–20 | 15–25 | 25–35 | 50–60 |

Crittenden Table 13-1, book p. 911, gives the drinking-water typical dose as
**20–100 mJ/cm²**, consistent with the above.

### Relative UV susceptibility

Tchobanoglous Table 12-33, book p. 1398 — dose relative to the total-coliform dose:

| Organism | Relative dose | | Organism | Relative dose |
|---|---|---|---|---|
| E. coli | 0.6–0.8 | | Adenovirus | 6–8 |
| Faecal coliform | 0.9–1.0 | | Coxsackie A2 | 1.2 |
| *Pseudomonas aeruginosa* | 1.5–2.0 | | MS-2 bacteriophage | 2.2–2.4 |
| *Salmonella typhosa* | 0.8–1.0 | | Polio type 1 | 1.0–1.1 |
| *Streptococcus fecalis* | 1.3–1.4 | | Rotavirus SA 11 | 1.4–1.6 |
| Total coliform | 1.0 (reference) | | *Acanthamoeba castellanii* | 6–8 |
| *Vibrio cholerae* | 0.8–0.9 | | *Cryptosporidium parvum* | 0.4–0.5 |
| | | | *C. parvum* oocysts | 1.3–1.5 |
| | | | *Giardia lamblia* (and cysts) | 0.3–0.4 |

Footnote: relative doses are for discrete non-clumped single organisms in suspension; if
organisms are clumped or particle-associated "the relative dosages have no meaning".

### The water quality a UV reactor needs to see

UV performance is a function of transmittance, so the ontology's UV unit needs a
transmittance input, not just a dose. Tchobanoglous Table 12-29, book p. 1394, at 254 nm:

| Type of wastewater | Absorbance, a.u./cm | Transmittance, % |
|---|---|---|
| Primary | 0.70–0.30 | 20–50 |
| Secondary | 0.35–0.15 | 45–70 |
| Nitrified secondary | 0.25–0.10 | 56–79 |
| Filtered secondary | 0.25–0.10 | 56–79 |
| Microfiltration | 0.10–0.04 | 79–91 |
| Reverse osmosis | 0.05–0.01 | 89–98 |

Crittenden Table 13-10, book p. 1002, for drinking-water sources: groundwater 85–98%
UVT₂₅₄; untreated surface water 50–94%; after coagulation/flocculation/sedimentation
80–97%; after filtration 85–98%; after microfiltration 85–98%; after RO 90–99%.

Constituent effects (Tchobanoglous Table 12-30, p. 1395): BOD, COD, TOC have no or minor
effect unless humics dominate; ammonia, nitrite and nitrate have no or minor effect; **iron
and manganese are strong absorbers**; TSS both absorbs and shields embedded bacteria.
Molar absorption coefficients (Table 12-31, p. 1395): ferric iron 3069 L/mol·cm (threshold
0.057 mg/L), ferrous iron 466, NDMA 1974, ozone 3250, nitrate 3.4, NOM 80–350.

Particle shielding: in activated sludge effluents there is a **critical particle size of
about 10 µm** below which embedded organisms are inactivated as if dispersed and above which
coliform can be fully shielded, producing a residual coliform floor (p. 1396, citing Emerick
et al. 2000). The fraction of particles carrying coliform falls with SRT (Fig. 12-5,
p. 1307).

Crittenden Table 13-3, book p. 925–926, UV coefficients of specific lethality (m²/J):
E. coli 0.83; poliovirus 3; MS-2 0.96; *Giardia* 38; *C. parvum* 25; *B. subtilis* 0.004
with lag 170 J/m². Total coliform in wastewater is given in Collins-Selleck form only:
Λ_CS = 4, b = 26 J/m², sourced to Tchobanoglous et al. (2003).

### Flow recovery

Neither book states one. A UV reactor passes all its flow and rejects nothing.

---

## Ozone contactor

Both books cover it, but neither publishes a "typical ozone dose" table in the shape of the
chlorine and UV tables. Tchobanoglous is explicit that the dose to meet initial demand "is
site specific and, in most cases, will be significantly greater than the dose required for
disinfection of the coliform group", and that "bench and/or pilot-scale studies will need to
be conducted to establish the required dosage ranges" (p. 1372).

### CT required for a stated log inactivation

Tchobanoglous Table 12-5, book p. 1308–1309, ozone rows, mg·min/L:

| Organism class | 1-log | 2-log | 3-log | 4-log |
|---|---|---|---|---|
| Bacteria (total coliform) | 0.005–0.01 | 0.01–0.02 | 0.015–0.03 | 0.02–0.04 |
| Virus | — | 0.25–0.3 | 0.35–0.45 | 0.5–0.6 |
| *Cryptosporidium* | — | 4–4.5 | 8–8.5 | 12–13 |
| *Giardia lamblia* cysts | — | 0.25–0.3 | 0.45–0.5 | 0.75–0.8 |

Crittenden Table 13-1, book p. 911, gives a typical drinking-water ozone dose of
**1–5 mg/L**, and rates ozone excellent on bacteria, viruses and endospores, good on
protozoa.

Crittenden Table 13-3, ozone coefficients of specific lethality (L/mg·min, base e, 25 °C):
E. coli 8330; poliovirus 0.85; MS-2 (blank); *Giardia* 1.9; *C. parvum* 1.7 (with lag
0.22 mg·min/L) or 0.83; *B. subtilis* 2.12 (lag 4.91).

### Contactor configuration

Tchobanoglous, p. 1369: three or more compartments, water depth typically **4.6–6 m**, ozone
added to the first (or first and second) compartment, detention **2–4 min in the first
compartment** to satisfy immediate demand, **3–10 min per subsequent contact compartment**.
The first compartment is excluded from the CT calculation because it meets the immediate
demand and does not contribute to disinfection (p. 1372). Worked Example 12-9 (p. 1371)
measures an immediate ozone demand of **4 mg/L** for a typical secondary effluent, with
first-order decay C = 4.0·e^(−0.116 t) mg/L, t in min. Example 12-10 (p. 1373) computes
CT = 14.6 mg·min/L across five reaction compartments at a t₁₀/t ratio of 0.6, giving 3+ log
*Cryptosporidium* reduction.

### Flow recovery

Neither book states one. An ozone contactor passes all its flow; the off-gas requires
treatment (Table 12-6, p. 1310) but is not a water loss.

---

## Anaerobic digester

The books treat this as a sludge stabilisation unit, not a water treatment unit. Its
performance is volatile-solids destruction and gas yield.

### Volatile solids destruction

Tchobanoglous Table 13-30, "Estimated volatile solids destruction in high-rate complete-mix
mesophilic anaerobic digestion", book p. 1510:

| Digestion time, d | Volatile solids destruction |
|---|---|
| 15 | **45–50%** |
| 20 | **50–60%** |
| 30 | **50–65%** |

An empirical alternative, Eq. 13-14 (Liptak 1974), V_d = 13.7·ln(SRT) + 18.9 percent for
SRT 15–20 d — the book itself notes this "appears to overestimate volatile solids
destruction" and should be used only as a rough estimate (p. 1510).

Worked Example 13-6 (p. 1511) shows the derived total-solids reduction: sludge going from
68% volatile to 50% volatile gives 52.9% VS reduction and **36% total suspended solids
reduction**, by both the mass-balance method (Eq. 13-15) and the Van Kleeck formula
(Eq. 13-16).

### Design criteria

Tchobanoglous Table 13-28, book p. 1509, mesophilic high-rate complete-mix:

| Parameter | Value |
|---|---|
| Volume, primary sludge | 0.03–0.06 m³/capita |
| Volume, primary + trickling filter humus | 0.07–0.09 m³/capita |
| Volume, primary + activated sludge | 0.07–0.11 m³/capita |
| Solids loading rate | 1.6–4.8 kg VSS/m³·d |
| Solids retention time | 15–20 d |

Minimum SRT by temperature (Table 13-27, p. 1507, from McCarty 1964/1968): 18 °C → 11 d
minimum / 28 d design; 24 °C → 8/20; 30 °C → 6/14; 35 °C → 4/10; 40 °C → 4/10. In practice
high-rate digestion runs at **15–20 d** (p. 1507).

### Gas production

| Metric | Value | Citation |
|---|---|---|
| Total gas per unit VS destroyed | **0.75–1.12 m³/kg** (12–18 ft³/lb) | p. 1521 |
| Methane fraction of digester gas | **~65%** (range 60–70%) | p. 1521; Table 10-13, p. 1093 |
| Methane yield | 0.40 m³ CH₄/kg bCOD stabilised at 35 °C | Example 13-5, p. 1508 |
| Methane yield, std. conditions | 0.35 m³/kg COD removed | Table 10-13, p. 1093 |
| Digester gas lower heating value | ~22,400 kJ/m³ (600 Btu/ft³) | p. 1522 |
| Pure methane LHV | 35,800 kJ/m³ (960 Btu/ft³) | p. 1522 |
| Per capita gas, primary plants | 15–22 m³ per 10³ persons·d | p. 1521 |
| Per capita gas, secondary plants | ~28 m³ per 10³ persons·d | p. 1521 |
| Gas per digester volume, high-rate | ~2 volumes gas per volume digester per day | p. 1521 (citing Speece 2001) |

Anaerobic biokinetics (Table 10-13, p. 1093): synthesis yield 0.05–0.10 g VSS/g COD
(typical 0.08) overall — an order of magnitude below the aerobic heterotroph yield of
0.45 g VSS/g COD in Table 8-14 (p. 755). That low yield is the reason anaerobic units waste
so little sludge.

### Digester output solids

Table 13-8, p. 1458 — anaerobic digester output solids concentration: primary sludge only
2–5%, typical 4%; primary + WAS 1.5–4%, typical 2.5%; primary + trickling filter humus
2–4%, typical 3%.

Worked Example 13-1 (p. 1460): 500 kg dry primary sludge at 5% solids occupies 9.9 m³
before digestion and 1.2 m³ after digestion and dewatering to 20% solids with 60% VS
destroyed — an **87.8% volume reduction**. Note that most of that reduction is dewatering,
not digestion.

### Anaerobic treatment of a *water* stream (as opposed to sludge)

Where the ontology models an anaerobic reactor treating wastewater rather than sludge,
Tchobanoglous Chapter 10 applies. Key numbers:

- Anaerobic processes are capable of "very high COD conversion efficiency to methane", but
  **the book prints no COD removal percentage for UASB or any other anaerobic wastewater
  reactor.** What it gives instead is the effluent constraint: **effluent suspended solids
  50–150 mg/L**, plus a residual volatile fatty acid concentration, which is why anaerobic
  treatment alone cannot meet secondary discharge standards and needs aerobic polishing
  (p. 1091). These issues are magnified below 20 °C.
- Organic loading: **1–50 kg COD/m³·d** for anaerobic processes, against 0.5–3.2 kg COD/m³·d
  for aerobic (p. 1091).
- UASB SRT for stable domestic-wastewater treatment (Table 10-12, p. 1092): 35 °C → 25 d;
  30 °C → 30 d; 25 °C → 60 d; 20 °C → 100 d; 15 °C → 140 d.
- Anaerobic membrane reactors reach **greater than 99 percent suspended solids removal**,
  enough to meet secondary treatment levels (p. 1074, citing Visvanathan & Abeynayaka 2012).

---

## The MBR nutrient-removal disagreement

The earlier pass found MBR phosphorus removal at 19–40% (Ghaitidak & Yadav review) against
84.6% (laundry-specific study), and MBR total nitrogen at 52–63% against 77.4%.
Tchobanoglous **settles the mechanism and shows both ends are real**, rather than picking a
winner between them.

**The membrane contributes nothing.** Table 11-31 (p. 1209) gives MF and UF rejection of
PO₄ as **0–2%** and of NO₃-N as **0–2%**, with NH₃-N only 5–15%. So an MBR's nutrient
removal is entirely a property of the biology and chemistry upstream of the membrane. Two
MBRs with identical membranes and different reactor configurations will legitimately report
nutrient removals a factor of four apart.

**Plain activated sludge removes 20–25% of phosphorus.** Tchobanoglous, §8-8, p. 861:
phosphorus removal efficiencies at EBPR plants "were greater than 80 percent, compared to
typical removals of 20 to 25 percent for activated sludge treatment of domestic wastewaters
due to phosphorus needs for biomass growth from BOD removal." That is a direct corroboration
of the 19–40% figure as the correct number for an MBR with no anaerobic selector and no
coagulant. It also directly explains the 84.6% outlier: that is EBPR or chemical-addition
territory, and the book's own EBPR range (>80%) brackets it.

**Table 11-5's own MBR column reproduces the same spread, and says why.** MBR total
phosphorus is printed as **"<0.3ᵉ–5 mg/L"** where footnote ᵉ reads "with coagulant
addition". Against the untreated 3.7–11 mg/L, that spans from essentially no net removal at
the low-influent/high-effluent corner to about 97% with coagulant. MBR total nitrogen is
printed as **"<10ᵈ"** where footnote ᵈ reads "with anoxic stage" — the book will not quote a
TN number for an MBR *without* an anoxic zone. Against the untreated 23–69 mg/L that is
**derived** ≥57% to ≥86%, which sits above the 52–63% review range and at or below the 77.4%
figure. Both cited values fall inside the book's stated envelope.

**Verdict for the ontology.** The books widen rather than narrow the disagreement, and they
identify the missing variable: an MBR is not one kind of unit for nutrient purposes. If the
ontology carries one MBR removal table for phosphorus it will be wrong for half its
instances. The honest options are (a) key the MBR nutrient numbers on a configuration
qualifier — plain / with anoxic stage / with coagulant addition — or (b) carry both ranges
with the qualifier as an annotation, and never average them. The book supports:

| Configuration | TN | TP | Citation |
|---|---|---|---|
| No anoxic zone, no coagulant | not published | **20–25%** (biomass assimilation) | §8-8, p. 861 |
| With anoxic stage | effluent **<10 mg/L** | — | Table 11-5, p. 1128 |
| With coagulant addition | — | effluent **<0.3 mg/L** | Table 11-5, p. 1128 |
| EBPR (anaerobic selector) | — | **>80%** | §8-8, p. 861 |

For comparison, activated sludge with full BNR gives effluent TN 3–8 mg/L and TP 1–2 mg/L
(Table 11-5), **derived** as TN 65–96% and TP 46–91%.

One further constraint the books add, which bears on any effluent-TP target: EBPR biomass
carries **3 to 6 percent phosphorus on a dry-solids basis**, so an effluent at 10 mg/L TSS
contributes 0.3 to 0.6 mg/L of total phosphorus on its own (p. 884). Below that, filtration
or membrane separation is required regardless of how good the biology is. This is why the
MBR column can reach <0.3 mg/L and the BNR-with-clarifier column stops at 1–2 mg/L.

---

## Where the books are silent or disagree

- **No percent-removal table exists for activated sludge or MBR in either book.** The only
  percent figures Tchobanoglous prints for suspended growth are the 85% BOD/TSS
  secondary-treatment standard (p. 702), the 20–25% phosphorus assimilation and >80% EBPR
  figures (p. 861), and the 90–98% total coliform removal in Table 12-4 (p. 1306).
  Everything else must be derived from effluent-concentration ranges, which means the
  derived percentages inherit the full width of both the influent and effluent ranges and
  are much wider than any real plant's variability.
- **Extended aeration has no distinct effluent-quality entry.** Table 11-5 has no column for
  it and Table 8-20 offers only "high quality effluent possible". If the ontology needs a
  number for extended aeration it will be borrowing the conventional-AS column, and that
  borrowing should be recorded as an assumption, not a citation.
- **Trickling filter roughing removal disagrees with itself within one section.** Table 9-1
  (p. 950) says 40–70% BOD removal for the partial-BOD-removal column; the running text two
  pages later (p. 953) says roughing filters "achieve partial BOD removal in the range of
  50 to 70 percent". Not averaged. The table is the more formal source; the text is the more
  recent restatement. Both are Tchobanoglous 2014.
- **No trickling filter numbers for COD, TN, TP or turbidity.** Table 9-1 covers BOD and
  NH₄-N only. Nothing found elsewhere in Chapter 9.
- **No ozone dose table in the shape of the chlorine and UV ones.** Tchobanoglous gives
  ozone CT values in Table 12-5 and Crittenden gives a 1–5 mg/L typical drinking-water dose,
  but Tchobanoglous explicitly refuses to tabulate a required wastewater ozone dose,
  saying the immediate demand is site-specific and bench or pilot testing is required
  (p. 1372). An ontology default for ozone dose will not be sourceable from these books.
- **No flow-recovery fraction is stated for any biological unit.** None of the units in
  scope has a recovery number in either book. For activated sludge, extended aeration and
  trickling filters the wastage fraction can be derived from Tables 13-7 and 13-8 as shown
  above; for MBR it requires pairing Table 13-7's activated-sludge yield with the MBR MLSS
  range from §8-12, which the book never does. For chlorine contact basins, UV reactors,
  ozone contactors and anaerobic digesters treating sludge, the concept does not apply as
  the books frame them.
- **Table 11-30's 85–95% MF/UF product recovery is a trap for MBR modelling.** It is
  explicitly for cross-flow mode, and its footnote says that in dead-end mode all the water
  passes through the membrane. MBR membranes are submerged and effectively dead-end, so the
  85–95% figure does not describe an MBR.
- **The two books barely overlap.** Tchobanoglous is a wastewater book and carries all the
  biological units; Crittenden is a drinking-water book and carries essentially none of them
  — no activated sludge, no MBR, no trickling filter, no anaerobic digester. Crittenden
  contributes only to disinfection, where it duplicates Tchobanoglous's CT framing and adds
  kinetic constants (Λ values in Table 13-3) that Tchobanoglous does not print. On
  disinfection the two agree: UV 20–100 mJ/cm² typical, ozone 1–5 mg/L, free chlorine
  1–6 mg/L. There is no substantive disagreement between them to report.
- **Both books warn that their disinfection CT tables should not be used as design values.**
  Tchobanoglous: CT values in the literature came from ideal batch reactors with pure
  cultures in buffered particle-free fluid, so values "used for regulatory purposes often do
  not match what is observed in the field", and "site-specific testing is required"
  (p. 1307). Table 12-5's own note: "the data presented in this table are only meant to
  serve as general guide to the relative effectiveness of the different disinfection
  technologies and are not for a specific microorganism." If the ontology carries these
  numbers, that qualification belongs with them.
- **Disinfection log credits are jurisdictional, not physical.** Table 12-4's footnote:
  "The log-reduction credit allowed by regulatory agencies for these processes will vary
  from state to state." A removal-credit table is therefore a claim about a regulator, not
  about a unit — which is the same distinction h13 raised about grades and jurisdictions.

---

## Sources

All page numbers are the printed book page. PDF page numbers, where they differ, are given
in parentheses for the two Zotero attachments.

**Tchobanoglous, G., Stensel, H.D., Tsuchihashi, R., Burton, F. (2014). *Wastewater
Engineering: Treatment and Resource Recovery*, 5th ed. Metcalf & Eddy / AECOM,
McGraw-Hill.** Zotero item key `474RRWHA`. Pages read in full:

- §8-1, Evolution of the conventional activated sludge process; MBR process description and
  advantages — book pp. 702–706 (PDF 733–737)
- Table 8-1, typical domestic wastewater characterization — book p. 707 (PDF 738)
- Table 8-14, activated sludge design kinetic coefficients at 20 °C — book p. 755 (PDF 786)
- Table 8-18, description of activated sludge processes for BOD removal and nitrification
  (incl. extended aeration (g), oxidation ditch (h)) — book pp. 787–791 (PDF 818–822)
- Table 8-19, typical design parameters for commonly used activated sludge processes — book
  p. 793 (PDF 824)
- Table 8-20, advantages and limitations of activated sludge processes — book pp. 793–794
  (PDF 824–825)
- §8-8, Processes for enhanced biological phosphorus removal — process development, the
  20–25% vs >80% phosphorus figures — book p. 861 (PDF 892)
- §8-8, Process control and performance optimization; EBPR sludge phosphorus content 3–6%
  — book p. 884 (PDF 915)
- §8-12, Solids separation for membrane bioreactors; MLSS ranges, flux, fouling — book
  pp. 913–918 (PDF 944–949)
- Table 8-35, design and operating characteristics of proprietary MBR systems — book p. 915
  (PDF 946)
- Table 9-1, trickling filter process applications and representative design parameters —
  book p. 950 (PDF 981)
- Trickling filter classification narrative, incl. the 85–90% and 50–70% figures — book
  pp. 951–953 (PDF 982–984)
- Table 9-7, reported maximum ammonia-N removal flux for tertiary nitrification trickling
  filters — book p. 983 (PDF 1014)
- Tertiary nitrification effluent NH₄-N and hydraulic loading — book p. 981 (PDF 1012)
- §10-3, UASB applications for domestic wastewater; anaerobic MBR >99% SS removal — book
  p. 1074 (PDF 1105)
- §10-5, Treatment efficiency needed; anaerobic effluent SS 50–150 mg/L; organic loading
  ranges — book p. 1091 (PDF 1122)
- Table 10-12, recommended UASB SRTs by temperature — book p. 1092 (PDF 1123)
- Table 10-13, biokinetic coefficients and methane stoichiometry for anaerobic treatment —
  book p. 1093 (PDF 1124)
- Table 11-3, application of unit processes for removal of residual constituents — book
  pp. 1124–1125 (PDF 1155–1156)
- **Table 11-5, typical range of effluent quality after various levels of treatment — book
  p. 1128 (PDF 1159)** — the single most load-bearing table in this report
- Table 11-29, application of membrane technologies for removal of specific constituents —
  book p. 1207 (PDF 1238)
- Table 11-30, typical operating characteristics of membrane technologies (product recovery,
  flux, energy) — book p. 1208 (PDF 1239)
- **Table 11-31, expected performance of microfiltration and ultrafiltration membranes on
  secondary effluent — book p. 1209 (PDF 1240)**
- Fig. 12-5 and surrounding text, fraction of particles with associated coliform vs SRT —
  book p. 1307 (PDF 1337–1338)
- **Table 12-4, removal or destruction of total coliform by different treatment processes —
  book p. 1306 (PDF 1337)**
- **Table 12-5, relative CT values for various levels of inactivation in filtered secondary
  effluent — book pp. 1308–1309 (PDF 1340)**
- Table 12-6, advantages and disadvantages of chlorine, chlorine dioxide, ozone and UV —
  book pp. 1310–1311 (PDF 1341–1342)
- Refined Collins-Selleck coefficients for secondary non-nitrified effluent; chlorine decay
  2–4 mg/L per hour — book pp. 1329–1330 (PDF 1360–1361)
- **Table 12-14, typical chlorine dosages to achieve total coliform standards — book p. 1331
  (PDF 1362)**; Example 12-4 worked dose — book pp. 1331–1332 (PDF 1362–1363)
- §12-7, Effectiveness of ozone; contactor configuration and detention times — book p. 1369
  (PDF 1400)
- §12-7, Required ozone dosages; Examples 12-9 and 12-10 (immediate demand 4 mg/L, decay
  constant 0.116/min, CT 14.6 mg·min/L) — book pp. 1371–1373 (PDF 1402–1404)
- Table 12-29, absorbance and transmittance values for various wastewaters at 254 nm — book
  p. 1394 (PDF 1425)
- Table 12-30, impact of wastewater constituents on UV disinfection — book p. 1395 (PDF 1426)
- Table 12-31, UV absorbance of water and common chemicals — book p. 1395 (PDF 1426)
- Particle shielding and the 10 µm critical particle size — book p. 1396 (PDF 1427)
- **Table 12-32, typical UV dosages to achieve total coliform standards — book p. 1397
  (PDF 1428)**
- **Table 12-33, estimated relative effectiveness of UV radiation by organism — book p. 1398
  (PDF 1429)**
- Table 13-6, typical metal content in wastewater solids — book p. 1456 (PDF 1487)
- **Table 13-7, physical characteristics and quantities of sludge produced from various
  operations and processes — book p. 1457 (PDF 1488)**
- **Table 13-8, expected solids concentrations from various operations and processes — book
  p. 1458 (PDF 1489)**
- Eq. 13-1 and 13-2, sludge volume-mass relationships; Example 13-1 — book pp. 1459–1461
  (PDF 1490–1492)
- Table 13-27, suggested SRTs for complete-mix anaerobic digesters — book p. 1507 (PDF 1538)
- Example 13-5, single-stage high-rate digester volume and gas production — book p. 1508
  (PDF 1539)
- Table 13-28, typical design criteria for mesophilic high-rate complete-mix digesters —
  book p. 1509 (PDF 1540)
- Table 13-29, effect of sludge concentration and detention time on VS loading — book p. 1510
  (PDF 1541)
- **Table 13-30, estimated volatile solids destruction in high-rate mesophilic anaerobic
  digestion — book p. 1510 (PDF 1541)**
- Eq. 13-14 (Liptak 1974) and the book's own caution that it overestimates — book p. 1510
  (PDF 1541)
- Eq. 13-15, 13-16 and Example 13-6, VS reduction by mass balance and Van Kleeck — book
  pp. 1510–1511 (PDF 1541–1543)
- Gas production 0.75–1.12 m³/kg VS destroyed; per capita gas; heating values — book
  pp. 1521–1522 (PDF 1552–1553)

**Crittenden, J.C., Trussell, R.R., Hand, D.W., Howe, K.J., Tchobanoglous, G. (2022).
*Stantec's Water Treatment: Principles and Design*, updated 3rd ed. Wiley.** Zotero item key
`M348UB5U`, PDF attachment `LNDERVM9`. The PDF has no embedded outline; the printed contents
are at PDF pp. 5–6 and the arabic page offset is PDF = book + 11. Pages read:

- Chapter 13 contents — book pp. 903–904 (PDF 914–915)
- §13-2, Methods of disinfection commonly used in water treatment — book pp. 908–909
  (PDF 919–920)
- **Table 13-1, characteristics of the five most common disinfectants (effectiveness ratings,
  regulatory residual limits, by-products, typical doses) — book pp. 910–911 (PDF 921–922)**
- §13-3, Classical disinfection kinetics, Chick–Watson — book p. 912 (PDF 923)
- Table 13-2, comparison of disinfection models (Chick, Rennecker–Mariñas, Collins–Selleck)
  — book p. 924 (PDF 935)
- **Table 13-3, selected kinetic parameters (coefficients of specific lethality Λ_CW and
  Λ_CS, lag coefficients b) for E. coli, total coliform, poliovirus, MS-2, *Giardia*,
  *C. parvum*, *B. subtilis* against Cl₂, NH₂Cl, ClO₂, O₃ and UV — book pp. 925–926
  (PDF 936–937)**
- Table 13-4, activation energies for disinfection reactions — book p. 929 (PDF 940)
- §13-3, The Ct approach to disinfection; Fig. 13-5 overview of 99% inactivation
  requirements — book pp. 930–931 (PDF 941–942)
- §13-4, Disinfection kinetics in nonideal flow-through reactors (TIS, DFM, SFM) — book
  pp. 932–933 (PDF 943–944)
- §13-9, Ultraviolet light dose; influence of water quality — book pp. 999–1002
  (PDF 1010–1013)
- **Table 13-10, typical absorbance and transmittance values for various waters — book
  p. 1002 (PDF 1013)**
- Influence of UV reactor hydraulics; Fig. 13-38 turbidity effect on *G. muris* inactivation
  — book p. 1003 (PDF 1014)

Crittenden's chapter 13 points to the U.S. EPA *Surface Water Treatment Rule Guidance
Manual* (1991) for the actual regulatory CT and It tables rather than reproducing them
(book p. 932). If the ontology needs regulator-recognised log credits rather than
engineering CT values, that manual — not either of these books — is the source to go to.
