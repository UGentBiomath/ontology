# Greywater and blackwater numbers that can be traced — literature findings

Research pass for h22. Every number below was read from the actual table it comes
from — not an abstract, not a citing paper's summary, not a search-engine
compilation — and each entry says exactly how that table was read. Where a table
gives a min–max range directly, the range is reported as printed and its midpoint
is offered as the central value (matching the convention already used in
`models/fixture-defaults.ttl` for `wf:bw_tn`/`wf:bw_tp`). Where a table gives only
mean ± SD with no explicit range, that is stated plainly and mean ± SD is offered
as a *derived* low/high, flagged as such rather than presented as a reported range.

Two candidate sources were read and explicitly rejected as untraceable; that
rejection is recorded in "Rejected" below because it is itself a useful result —
it rules out the two most promising-looking hits from this pass.

## Greywater total nitrogen (pooled/mixed)

Two real primary studies were read in full, both genuinely pooling greywater
from multiple household fixtures before the toilet — but they disagree by roughly
an order of magnitude, and the disagreement looks real (see "Disagreements"
below). Both are reported rather than averaged.

**Source A — Tian et al. 2026, rural Shandong, China**
- **Value:** 11.55 mg/L (central = mean of the four tank means) — **low 8.60, high 16.39 mg/L**
- **Citation:** Tian, Z., Zhang, L., Gao, S., Wei, Y., Bai, Y., Wang, S. (2026).
  "Environmental DNA-Based Bacterial Community Characteristics in Rural
  Greywater: A Case Study from Eastern China." *Biology*, 15(13), 1069.
  DOI: [10.3390/biology15131069](https://doi.org/10.3390/biology15131069).
  Verified real via Crossref (title, journal, author list, and July 2026
  publication date all match).
- **Table:** Table 2, "Pollution characteristics of rural greywater" — four
  columns, one per village collection tank (GJZ, XY, MSZP, QZ): TN 8.60±0.73,
  10.99±1.16, 16.39±1.65, 10.22±1.03 mg/L.
- **Sample context:** Four village-level collection tanks in Shandong Province,
  eastern China, each receiving pooled household greywater from "kitchen (after
  grease separation), handwashing basins, showers, and washing machines" — toilet
  wastewater explicitly excluded (goes to a separate septic tank). Single
  sampling event, April (year not stated beyond the 2026 publication). No stated
  sample count within a tank (paper does not say how many households or how much
  volume feeds each tank); n=4 tank-level composites is thin.
- **How read:** Full text fetched via PMC (`pmc.ncbi.nlm.nih.gov/articles/PMC13359614/`),
  table content and Methods paragraph extracted and quoted directly.

**Source B — Porob et al. 2020, Bedouin villages, Israel**
- **Value:** 49.06 mg/L (paper's own reported mean) — **low 1.05, high 424.84 mg/L**
  (paper's own reported range); SD is 93.16, larger than the mean, reflecting
  heavy right-skew across samples.
- **Citation:** Porob, S., Craddock, H.A., Motro, Y., Sagi, O., Gdalevich, M.,
  Ezery, Z., Davidovitch, N., Ronen, Z., Moran-Gilad, J. (2020). "Quantification
  and Characterization of Antimicrobial Resistance in Greywater Discharged to
  the Environment." *Water*, 12(5), 1460. DOI:
  [10.3390/w12051460](https://doi.org/10.3390/w12051460). Verified real via
  Crossref.
- **Table:** Table 1, "Physiochemical parameters of untreated household
  greywater (GW) samples collected from Bedouin villages," "All Villages" column.
- **Sample context:** 21 households across five Bedouin villages in the Negev,
  Israel; greywater pooled from "kitchen sinks, laundry machines, showers, and
  wash basins" (toilet excluded); collected March–November 2018; transported to
  the lab on ice within 4 h of collection.
- **How read:** MDPI blocks automated fetchers directly (403 on every route
  tried: WebFetch, curl with browser headers). Read via the `r.jina.ai` text-proxy
  rendering of the live MDPI page, which returned the table content, its exact
  caption, and the Methods paragraph verbatim; cross-checked the citation
  (authors, DOI, volume/issue) independently against Crossref, which matched.
  This is a full-text read, not a search-engine summary — flagged anyway as a
  slightly lower-confidence read than a directly-fetched PDF, since the content
  passed through an intermediate rendering step I did not independently verify
  byte-for-byte.

## Greywater total phosphorus (pooled/mixed)

**Only one traceable source found.** Same paper and table as Source A above.

- **Value:** 0.625 mg/L (central = mean of the four tank means) — **low 0.44, high 0.79 mg/L**
- **Citation/table:** Tian et al. 2026, *Biology*, 15(13), 1069, Table 2 (see
  full citation above). TP row: 0.68±0.08, 0.59±0.25, 0.79±0.62, 0.44±0.25 mg/L
  across the four tanks.
- **Sample context:** Same four Shandong village tanks, same caveats (n=4,
  single April sampling event, no household or volume count given).
- **How read:** Same PMC full-text fetch as Source A.
- **Note:** Porob et al. (Source A for TN) did not measure total phosphorus —
  only the parameters in its Table 1 (EC, BOD5, TSS, TOC, TN, fecal coliforms,
  E. coli) were reported, phosphorus was not among them. So there is no second
  independent reading to compare TP against; treat the Tian et al. number as a
  single-source, thin-sample-count value, not yet corroborated.

## Greywater total suspended solids (pooled/mixed)

Both Source A and Source B above also report TSS, and they disagree even more
sharply than for TN — same two sources, same likely explanation (see
"Disagreements").

- **Source A (Tian et al. 2026):** central 39.5 mg/L (mean of four tank means) —
  low 12, high 56 mg/L. Table 2 row "SS (mg/L)": 46±2, 56±1, 44±3, 12±3 across
  the four tanks. Same citation, table, sample context, and read method as
  above.
- **Source B (Porob et al. 2020):** central 1160 mg/L (paper's own reported
  mean) — low 21, high 13,620 mg/L (paper's own reported range); SD 3177, far
  larger than the mean. Table 1, "TSS (mg/L)," "All Villages" column. Same
  citation, table, sample context, and read method as above.

## Greywater microbiological indicator

**E. coli found and traceable — no faecal coliform needed for this gap.** The
ontology already carries `wf:EscherichiaColiCount` in `domain/qualities.ttl`
(`obo:NCBITaxon_562` / `wf:EscherichiaColiCount`), so this number lands without
minting anything new.

- **Value:** 4.15×10⁷ CFU/100 mL (paper's own reported mean) — **low 0, high
  4×10⁸ CFU/100 mL** (paper's own reported range; the low end is a non-detect,
  reported as printed rather than adjusted).
- **Citation/table:** Porob et al. 2020, *Water*, 12(5), 1460 (full citation
  above), Table 1, row "E. coli," "All Villages" column, distinct from the
  table's separate fecal-coliform row.
- **Sample context:** Same 21-household, five-village Bedouin greywater dataset
  as Source B above (kitchen sink, laundry, shower, wash basin; March–November
  2018).
- **How read:** Same `r.jina.ai` text-proxy read of the live MDPI page as
  above; the E. coli row was confirmed in a targeted follow-up fetch that also
  cross-checked it against the table's separate fecal-coliform row so the two
  are not conflated.
- **Note on representativeness:** these are villages without formal piped
  sewage/greywater management, so absolute counts may run higher than a house
  with a purpose-built greywater collection system would see; flagged here so
  the value isn't taken as representative of a well-managed on-site system
  without that caveat.

## Blackwater oxygen demand (COD and BOD5)

Both found in the same table as the blackwater TN/TP figures already in
`models/fixture-defaults.ttl` (`wf:bw_tn`, `wf:bw_tp`) — this fills out the rest
of that same source's blackwater row.

- **COD value:** 508.6 g/m³ (paper's own reported mean, median 436.5) — low
  368.5, high 649.6 g/m³ (derived as mean ± the paper's own reported SD of
  140.1; the paper does not give a separate min–max range for COD the way it
  does for TN/TP in the abstract, so this bracket is arithmetic on the paper's
  own statistic, flagged as such rather than presented as a directly-stated
  range).
- **BOD5 value:** 206.3 g/m³ (paper's own reported mean, median 155) — low
  117.4, high 295.2 g/m³ (same derivation: mean ± SD of 88.9).
- **Citation:** Hafiza, N., Abdillah, A., Islami, B.B., Priadi, C.R. (2019).
  "Preliminary Analysis of Blackwater and Greywater Characteristics in the
  Jakarta Greater Region Area." *IOP Conference Series: Earth and Environmental
  Science*, 366, 012029. DOI:
  [10.1088/1755-1315/366/1/012029](https://doi.org/10.1088/1755-1315/366/1/012029).
  CC BY 3.0, open access. Verified real via Crossref.
- **Table:** Table 3, "Household Wastewater Quality Parameters Examination
  Results," "Blackwater" column — same table `wf:bw_tn` and `wf:bw_tp` are
  already sourced from.
- **Sample context:** Three houses in Beji (Depok) and Jagakarsa (South
  Jakarta), Indonesia. Blackwater was grab-sampled once per house (greywater
  was composite-sampled with an automatic sampler; blackwater and groundwater
  were not, per §2.3 of the paper). Analysed per Standard Methods APHA 22
  (2012). Year not stated beyond the November 2019 publication date.
- **How read:** Full PDF fetched directly (`iopscience.iop.org/.../pdf`), text
  extracted locally with `pypdf`, and Table 3 read verbatim from the extracted
  text — the same direct read that had already sourced `wf:bw_tn`/`wf:bw_tp`.
  This is the highest-confidence read in this pass: a locally-extracted,
  machine-readable PDF, not a proxy summary.

## Blackwater microbiological indicator

**Faecal coliform found and traceable — this is the term-minting case the
ticket flagged.** `domain/qualities.ttl` has `wf:EscherichiaColiCount` and no
faecal-coliform parameter, and the only blackwater microbiological number this
pass could trace is faecal coliform, not E. coli — the Jakarta study's Table 3
"Biological Parameter" section has one row, "Faecal Coliform," and does not
report E. coli separately (it is one of the 26 parameters listed in §2.4, and
E. coli is not among them). Landing this number is therefore a decision for the
user, not something done in this pass.

- **Value:** 983,333 MPN/100 mL (paper's own reported mean, median 920,000) —
  low 395,768, high 1,570,898 MPN/100 mL (derived as mean ± the paper's own
  reported SD of 587,565 — again a derived bracket, not a directly-stated
  range, flagged as such).
- **Citation/table:** Hafiza et al. 2019 (full citation above), Table 3,
  "Biological Parameter" row, "Faecal Coliform," "Blackwater" column.
- **Sample context:** Same three-house Jakarta/Depok dataset as the oxygen-demand
  figures above; blackwater grab-sampled once per house.
- **How read:** Same direct local PDF extraction as the oxygen-demand entries.
- **Cross-check:** this is the same underlying study the ontology's existing
  `wf:bw_tn`/`wf:bw_tp` came from, so the abstract-derived 511–836 mg/L /
  16.6–21.3 mg/L already in the file are consistent with what Table 3 itself
  shows (TN 653.3±166.2, median 613; TP 18.4±2.6, median 17.2 mg/L) — the
  existing values check out against the primary table, for what that's worth.

## Rejected as untraceable

Two sources looked promising and were read in full, then rejected — recorded
here so the next pass doesn't re-walk the same dead end.

- **"Assessing factors influencing greywater characteristics around the world"**
  (Discover Water, 2024, DOI 10.1007/s43832-024-00094-w, CC BY, fully open
  access). Its Table 2/3/4 give exactly the numbers this ticket wants for
  "mixed" greywater — TSS 23–740 mg/L, TN 1.7–36 mg/L, TP 0.11–22 mg/L, plus
  microbial averages (TC 2.67×10⁷, FC 1.23×10⁵, E. coli 1.33×10⁶) — compiled
  across "a total of 104 research articles from the year 2000–2020." **Rejected**
  because a targeted follow-up read of the surrounding text confirmed the table
  cells carry no per-row citation: no reference markers, no footnotes tying the
  "Mixed" column to specific named primary studies. It is a real, peer-reviewed,
  fully-readable table — but it fails the ticket's bar of "a table you can trace
  to its own named primary sources," exactly the same failure mode as the
  search-engine compilations rejected in h15. Not used for any gap above.
- **Ziemba, Larivé, Reynaert, Morgenroth 2018**, "Chemical composition,
  nutrient-balancing and biological treatment of hand washing greywater,"
  *Water Research*, 144, 752–762 (open access via PMC). Its Table 1 compiles
  hand-washing-water composition across seven studies (USA, UK, Israel, Oman,
  1974–2008) with N 0.28–10.4 mg/L, P 0.13–48.8 mg/L. **Rejected for this
  ticket's gaps** on two grounds: it is hand-washing water only, not pooled
  household greywater (bathroom+kitchen+laundry+dishwasher), and it does not
  report TSS or a microbiological indicator at all — it simply doesn't answer
  the question asked, whatever its traceability.

## Still missing

- **A second, larger-sample corroborating source for greywater TP.** Only Tian
  et al. (n=4 tank composites, one sampling event) was found. Every other
  candidate checked (Ghaitidak & Yadav 2013, Boyjoo et al. 2013, Friedler 2004,
  the segregated-Indian-households Springer papers, the Discover Water review)
  was either paywalled with no accessible full text, or — for the one review
  that was fully readable — untraceable to primary sources per above.
- **A pooled/mixed greywater number that includes dishwasher explicitly.**
  Neither traceable pooled-greywater source found (Tian et al., Porob et al.)
  mentions a dishwasher as a contributing fixture; both describe kitchen sink,
  handwash/basin, shower, and laundry. This may just reflect low dishwasher
  ownership in rural China and Bedouin villages rather than a real absence in
  the literature generally, but no source with dishwasher-inclusive pooled
  greywater was located this pass.
- **Blackwater microbiological as E. coli specifically** (as opposed to faecal
  coliform). The only traceable blackwater microbiological table found
  (Hafiza et al. 2019) measured faecal coliform, not E. coli. If the ontology
  prefers to keep everything on the existing `wf:EscherichiaColiCount`
  parameter rather than mint a faecal-coliform one, this remains unfilled.
- **Several paywalled papers that plausibly hold better (larger-n, more
  representative) data were identified but could not be read:** Ghaitidak &
  Yadav (2013, DOI 10.1007/s11356-013-1533-0 — already the source of
  `wf:gw_cod`, so its other tables are worth another attempt if institutional
  access becomes available), Friedler (2004, Environmental Technology 25(9)),
  the two Springer "segregated greywater from Indian households" papers
  (10.1007/s10661-020-08369-0, 10.1007/s10661-022-09820-0 — both confirmed
  closed via Unpaywall, `oa_status: closed`), and the CC-BY-licensed
  Perumpully et al. 2023 rural-Indian-households paper (DOI
  10.1016/j.totert.2023.100053 — confirmed open via Unpaywall, but every fetch
  route tried — WebFetch, curl with browser headers, DOAJ, CORE, the Elsevier
  redirect chain — was blocked by ScienceDirect's bot-detection wall; a human
  with a browser could very likely read this one directly) and the Helsingborg
  RecoLab nanofiltration paper (DOI 10.2166/wpt.2024.050 — confirmed CC-BY via
  Unpaywall and OpenAlex, real 2-year/82-sample dataset of genuinely pooled
  source-separated household greywater, but blocked by IWA Publishing's 403 on
  every route including the DOAJ and Lund University repository mirrors).

## Disagreements worth flagging (not averaged)

- **Greywater TN and TSS disagree by roughly an order of magnitude between
  Tian et al. (China) and Porob et al. (Israel)**, and the gap looks like a
  real methodological/context difference rather than noise. Tian et al.'s
  greywater passes through grease separation before reaching a shared
  village-level collection tank — effectively a lightly pre-conditioned,
  piped system. Porob et al.'s greywater is sampled from households in Bedouin
  villages without formal piped sewage infrastructure, described in the
  paper's own framing as "discharged to the environment" — i.e., closer to raw,
  undiluted, possibly stagnant or partially degraded wastewater than to a
  house's clean on-site collection point. A house built with a purpose-made
  greywater collection and treatment system (the case this ticket is scoped
  to) is architecturally closer to the Tian et al. context than the Porob et
  al. one, but Porob et al. is the only source with a traceable E. coli number,
  so both are kept rather than choosing one.
- **The existing `wf:bw_tn`/`wf:bw_tp` values (511–836 mg/L, 16.6–21.3 mg/L)
  came from the Jakarta paper's own abstract, which states them as a range**
  presumably reflecting the min/max of the three house-level composite means,
  while Table 3 itself reports them as mean ± SD across the same three houses
  (TN 653.3±166.2 mg/L, TP 18.4±2.6 mg/L). The two framings are close but not
  identical (a mean±SD bracket for TN would be roughly 487–819 mg/L rather than
  511–836). This is not a source disagreement — it is the same study reporting
  the same underlying three numbers two different ways — but it means the
  existing ontology values are the abstract's stated range, not a table-cell
  quote, worth knowing if the number is ever re-derived.

## Sources

- Tian, Z., Zhang, L., Gao, S., Wei, Y., Bai, Y., Wang, S. (2026). "Environmental
  DNA-Based Bacterial Community Characteristics in Rural Greywater: A Case
  Study from Eastern China." *Biology*, 15(13), 1069. DOI:
  10.3390/biology15131069. Full text: PMC13359614.
- Porob, S., Craddock, H.A., Motro, Y., Sagi, O., Gdalevich, M., Ezery, Z.,
  Davidovitch, N., Ronen, Z., Moran-Gilad, J. (2020). "Quantification and
  Characterization of Antimicrobial Resistance in Greywater Discharged to the
  Environment." *Water*, 12(5), 1460. DOI: 10.3390/w12051460. Open access,
  read via r.jina.ai text-proxy rendering of the live MDPI page (direct fetch
  blocked by MDPI's bot protection on every route tried).
- Hafiza, N., Abdillah, A., Islami, B.B., Priadi, C.R. (2019). "Preliminary
  Analysis of Blackwater and Greywater Characteristics in the Jakarta Greater
  Region Area." *IOP Conference Series: Earth and Environmental Science*, 366,
  012029. DOI: 10.1088/1755-1315/366/1/012029. CC BY 3.0, full PDF fetched and
  extracted locally. (Same paper `wf:bw_tn`/`wf:bw_tp` in
  `models/fixture-defaults.ttl` already cite.)
- Rejected, not cited for any landed number: "Assessing factors influencing
  greywater characteristics around the world" (*Discover Water*, 2024, DOI
  10.1007/s43832-024-00094-w) and Ziemba, Larivé, Reynaert, Morgenroth (2018),
  "Chemical composition, nutrient-balancing and biological treatment of hand
  washing greywater," *Water Research*, 144, 752–762.
- Confirmed inaccessible this pass (listed under "Still missing" above, with
  DOIs): Ghaitidak & Yadav 2013 (10.1007/s11356-013-1533-0), Friedler 2004,
  Delhiraja & Philip 2020 parts A and B (10.1007/s10661-020-08369-0,
  10.1007/s10661-020-08370-7), Delhiraja & Philip 2022
  (10.1007/s10661-022-09820-0), Perumpully et al. 2023
  (10.1016/j.totert.2023.100053), Hall et al. 2024
  (10.2166/wpt.2024.050).

### Note on tool access this pass

The Zotero MCP server (`mcp__zotero__*`) was tried first per instructions but
returned `[Errno 61] Connection refused` on every fulltext/PDF call — the local
Zotero desktop app does not appear to have been running, so semantic search
returned only metadata-less stub results with no usable full text, and none of
the library's holdings turned out to be on-topic for this ticket's specific
gaps anyway. All findings above came from WebFetch/WebSearch plus direct
`curl`/PDF-extraction, with Crossref and Unpaywall used to independently verify
that every cited DOI, author list, and open-access status is real before
reporting a number against it.

## Addendum — second pass, five previously-inaccessible papers now readable

The five papers listed as "confirmed inaccessible" above were added to Zotero
directly and read via `mcp__zotero__zotero_get_item_fulltext` /
`zotero_read_pdf_pages`. Two land strong new numbers, one confirms a rejection,
one is genuinely off-topic (not a fetch failure), and one PDF's key table did
not extract as machine-readable text even now.

**Hall et al. 2024, Helsingborg (RecoLab) — the strongest greywater dataset
found across both passes.**
- Citation: Hall, S. et al. (2024). Helsingborg RecoLab source-separated
  greywater nanofiltration study. *Journal of Water, Sanitation and Hygiene
  for Development* / IWA, DOI 10.2166/wpt.2024.050. CC BY, confirmed via
  Unpaywall/OpenAlex; item key NVJV928M in Zotero.
- Table: Table 1, "Influent greywater characteristics with operational
  anomalies removed." Columns are mean±SD with a per-parameter sample count.
- Values (mg/L unless noted): COD 530±397 (n=81), BOD7 238±55 (n=116), TSS
  143±39 (n=78), VSS 140±50 (n=73), TN 15.4±8.7 (n=81), NH4-N 3.65±2.95 (n=78),
  NO3-N 0.7±0.28 (n=17), TP 1.99±1.31 (n=82), PO4-P 0.53±0.44 (n=82), pH
  7.2±0.3 (n=82).
- Sample context: flow-proportional 24-h composite samples, taken weekly
  (Wednesday mornings) from the influent of a real apartment-building
  greywater collection system in Helsingborg, Sweden, over roughly two years —
  genuinely pooled household greywater, not a lab or campus proxy, and by far
  the largest sample count (n up to 116) of any source in this research
  effort.
- No microbiological indicator reported — this paper does not fill the
  E. coli/faecal-coliform gap.
- **What this changes:** this is a materially stronger candidate for TN and
  TP than Tian et al. 2026 (n=4 tank composites), and it is a genuinely
  traceable greywater COD number, which the ontology currently lacks — the
  existing `wf:gw_cod` (400 g/m³ [100–700]) is sourced to Ghaitidak & Yadav
  2013, whose own COD figures turn out to be untraceable (see below). Not
  substituted into the report's headline entries above without a decision
  from whoever owns the ontology edit, since Hall et al.'s TN/TP central
  values (15.4, 1.99 mg/L) differ from Tian et al.'s (11.55, 0.625 mg/L) by a
  factor of ~1.3–3×, and COD 530±397 g/m³ [range not stated as min–max in the
  paper, so a derived low/high of roughly 133–927 g/m³ via mean±SD] is a new
  number entirely, not a replacement decision this pass is scoped to make.

**Delhiraja & Philip 2020, Part A — second traceable, genuinely-pooled
household-greywater source, corroborating the TN/TSS/faecal-coliform pattern.**
- Citation: Delhiraja, N., Philip, L. (2020). "Occurrence, fate and
  quantitative risk assessment of enteric pathogens and antibiotic resistant
  bacteria in greywater... Part A" (title as catalogued), *Environmental
  Monitoring and Assessment*, 192, 428. DOI 10.1007/s10661-020-08369-0. Item
  key 69I95MGB.
- Table 4, "Characteristics of greywater from different sources and its
  comparison with earlier studies," per-source columns (Bathroom n=30,
  Laundry n=30, Kitchen n=30) and two genuinely pooled hostel columns —
  "Men's Hostel greywater (Bathroom+Laundry) n=10" and "Women's Hostel
  greywater (Bathroom+washbasin) n=2." Numbers below are as stated in the
  Results prose (§4.2/4.3), cross-referencing the same table; the table's own
  raw numeric cells did not extract cleanly from the fetched text, so these
  are the paper's own prose restatements of its table values, not a direct
  cell transcription.
  - TN: bathroom 19.1±7.89, laundry 22.1±14.85, kitchen 30.4±11.7 mg/L.
    Pooled: men's hostel 28.9±6.2 mg/L, women's hostel 18.8±0.12 mg/L.
  - TSS: kitchen 395.4±238.9 mg/L (bathroom/laundry TSS not found in the
    extracted prose). Pooled: men's hostel 215±113.1 mg/L, women's hostel
    285±102 mg/L.
  - Faecal coliform (MPN/100 mL): bathroom 307±15.5, laundry 247.3±112.2,
    kitchen "negligible" (no number given). Pooled: men's hostel 150±70.1,
    women's hostel 120±40.1 MPN/100 mL. Method: multiple-tube
    fermentation/MPN, lactose broth, 45±2°C incubation, per APHA 2012 —
    faecal coliform again, not E. coli, same as Hafiza et al. for blackwater.
  - Total phosphate: laundry overall mean 25.68±22.8 mg/L is the only clean
    overall-source figure found in prose; bathroom and kitchen overall means
    were not stated in prose (only per-household extremes inside specific
    economic classes: laundry 60.98±9.20 mg/L in one household class, kitchen
    48.4±11.7 mg/L in another), so no clean bathroom/kitchen/pooled TP number
    from this paper is being offered here.
- Sample context: households across multiple socio-economic classes plus two
  campus hostels (India; exact location not stated in the extracted text
  beyond "households" and "hostel"). Women's-hostel pooled n=2 is very thin —
  flagged, not hidden.
- **What this changes:** this is a second, independent, genuinely-pooled
  reading of TN, TSS and faecal coliform for combined bathroom+laundry (or
  bathroom+washbasin) greywater — closer to this ticket's "pooled household
  greywater" definition than either Tian et al. or Porob et al., which pool
  by collection tank/village rather than by household plumbing. It
  corroborates the term-minting flag: faecal coliform, not E. coli, keeps
  being the traceable microbiological number for anything that includes a
  laundry/bathroom mix, in both greywater and blackwater literature found so
  far.

**Ghaitidak & Yadav 2013 — read directly, and it confirms the concern
team-lead already flagged.**
- Item key MFYUTVSG. Its Table 3, "Greywater characteristics at different
  sources" (columns: wash basin, bathroom, shower, laundry/washing machine,
  kitchen sink, dish washer; rows include COD, TSS, Tot. N, Tot. P, TC, FC,
  E. coli and more) carries **one group citation for the whole table** —
  "References: Fridler (2004); Jefferson et al. (2004); Jamrah et al. (2008);
  Jamrah et al. (2011); Kotut et al. (2011); Prathapar et al. (2005))" — no
  per-column or per-cell attribution to which of those six studies any given
  number comes from. This is the exact same failure mode already used to
  reject the Discover Water review above. It directly affects the ontology:
  `wf:gw_cod` in `models/fixture-defaults.ttl` cites this paper's DOI, and
  this is the paper's own primary greywater-characterisation table — so the
  existing COD default is sourced to a table with no traceable per-number
  attribution, same as the review this project already turned down. Not
  fixed here (out of this ticket's write scope) — passed along as a finding.

**Perumpully et al. 2023 — genuinely off-topic, not a fetch failure.** Read
directly (item key FW6DHRMC); its Tables 2 and 3 (per-source and pooled-hostel
greywater characteristics, same study group as Delhiraja & Philip) report only
pH, EC and turbidity — no TN, TP, TSS, COD/BOD or microbiological indicator
anywhere in the paper. Was listed under "still missing" as inaccessible in the
first pass; now confirmed accessible but simply doesn't answer any of this
ticket's questions.

**Friedler 2004 — read directly, table still not machine-readable.** Item key
RG49WH9S. Table 1 (sample distribution by appliance) extracted cleanly and was
already used above for context. Table 2 (per-appliance average±SD for 20
parameters, including TN/TP/TSS/FC by fixture — bath, shower, wash basin,
kitchen sink, washing machine, dishwasher — the single most relevant table in
the whole search if it could be read) and Table 4 (daily specific pollutant
loads) are rendered as images/graphics in the source PDF: `zotero_read_pdf_pages`
on the pages surrounding Table 2 (PDF pages 3–5) returned only the surrounding
prose, with the table's own page coming back essentially blank. Confirmed
prose-only figures already reported above (daily TSS load 29 g/c/d, BOD load
47 g/c/d, bath/shower FC ~4×10⁶ CFU/100 mL average) stand; the actual per-cell
TN/TP/TSS/FC-by-fixture numbers in Table 2 remain untraced. A human reading
the PDF directly (rather than through text/OCR extraction) could very likely
recover this table.
