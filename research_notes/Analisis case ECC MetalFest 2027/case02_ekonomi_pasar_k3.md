# Case 02 – Economics, Market and HSE/Regulation of Refining Crude Sn-Pb Solder (waste TV boards) into Higher-Purity Tin, Indonesia

Scope: market and price structure, cost and energy benchmarks, scale, value split, Indonesian HSE and regulation. These notes feed a purity-staged NPV model and a scale break-even analysis. Case parameters (LME cash 24 Nov 2026: Sn US$40,825/t, Pb US$1,786/t, Cu US$12,035/t; Rp18,275/US$; I-3/TM tariff Rp1,114.74/kWh; 7.5 t solder/month; 300 d/yr; WACC 12%; 10 yr) come from the case brief, not from external sources.

Research date: 30 Nov 2026. Many vendor and market numbers are indicative. Each one is labelled. In the source column, "snippet" means the number came from a search-engine snippet of that page and the full page was not opened.

---

## Q0. Sanity calc: contained Sn and Pb value at case prices (7.5 t/month solder, 43.39% Sn, 40.05% Pb)

### Takeaway
At case prices, 7.5 t/month of crude solder contains about US$132.9k/month of Sn and only US$5.4k/month of Pb. Sn is **96.1%** of the combined Sn+Pb value, so the claim that Sn ≈ 95% is confirmed and slightly understated. Each 10 percentage points of payable lost on Sn is worth about **US$159k/yr (≈Rp2.9 bn/yr)**. This number is the main lever for deciding whether refining is worth it.

### Cited Findings
- Case inputs: 43.39% Sn and 40.05% Pb in solder; LME Sn US$40,825/t, Pb US$1,786/t, Cu US$12,035/t; Rp18,275/US$; 7.5 t solder/month — case brief (ECC MetalFest ITB 2027, Case 02), not externally verifiable.
- Calculation (own arithmetic from the case inputs, done in Python):

| Item | Monthly | Annual (12 mo) |
|---|---|---|
| Contained Sn | 3.254 t | 39.05 t |
| Contained Pb | 3.004 t | 36.05 t |
| Contained Cu (4.6%) | 0.345 t | 4.14 t |
| Sn value @ US$40,825/t | US$132,855 (Rp2.428 bn) | US$1.594 M (Rp29.14 bn) |
| Pb value @ US$1,786/t | US$5,365 (Rp0.098 bn) | US$64.4 k (Rp1.18 bn) |
| Cu value @ US$12,035/t (if paid) | US$4,152 | US$49.8 k |
| Sn share of (Sn+Pb) value | **96.12%** | |
| Sn share of (Sn+Pb+Cu) value | 93.32% | |
| Contained Sn+Pb value per kg solder | US$18.43/kg (≈Rp336,800/kg) | |
| Value of 10 pp Sn payable | US$13.3k/mo | **US$159k/yr (Rp2.91 bn/yr)** |
| Solder throughput at 300 d/yr | **0.30 t/day** | 90 t/yr |
| Pb produced per t Sn | 0.923 t Pb ≈ US$1,649 per t Sn | |
| Electricity price | Rp1,114.74/kWh = US$0.0610/kWh | |
| Operator wage | Rp5.4 M/mo ≈ US$295/mo | |

### Inferences
- Pb is a by-product of minor value (about 4% of metal value). The purity decision is almost entirely about how much of the LME Sn price the plant captures. The Pb product only needs to be clean enough to be sold or accepted, for example as soft lead or lead bullion to a secondary lead smelter, or to avoid being classified as B3 waste. Pb purity has little effect on NPV.
- Because 0.30 t/day is very small, most purchasable industrial units (5–30 t/day, see Q2) would run only a few days per month. CAPEX per tonne is the binding constraint, not OPEX. This points toward batch equipment, toll refining, or a hub model.
- Energy cost per tonne of Sn is negligible whichever route is chosen (US$6–75/t Sn, see Q4). Compare that with US$40,825/t of Sn value: price, payable and recovery assumptions dominate the sensitivity analysis, not the electricity tariff.
- Al (9.9%) and Cu (4.6%) report mainly to drosses, slags and slimes. Al has no payable value in Sn-Pb trading and acts as a dilutant and penalty element.

### Gaps
- Whether Cu in drosses is paid by any buyer at this scale. Treat it as 0 in the base case.

---

## Q1. How are tin-bearing secondary materials priced (dross, crude solder, crude tin, Sn-Pb solder ingot, refined Sn 99.85%/99.9%+)?

### Takeaway
No public schedule gives standard "payable %" or TC/RC terms for tin dross or crude solder. These are negotiated and set by assay, and buyers usually require a minimum Sn content (for example ≥60% Sn for solder-maker reclaim programmes). Public Chinese (SMM) price points let the team bracket the price ladder. On that ladder, finished Sn-Pb solder bar trades at roughly 60–65% of the pure-tin price on a per-tonne basis. That is close to its contained-metal value, which shows the main discount applies to impure and off-spec material.

### Cited Findings
- **Refined/pure tin, Chinese scrap market:** SMM "Tin Scrap / Pure Tin Block" quoted at **US$40.64/kg** (+1.59%). No date was shown on the page when fetched on 30 Nov 2026. It is therefore roughly at LME parity with the case price of US$40.825/kg — [SMM Tin Scrap page](https://metal.com/Tin-Scrap) (fetched).
- **Lead-containing tin dross (China):** **CNY 145–147/kg (avg 146)** on 21 Nov 2024. The Sn content of the grade is not stated — [SMM Tin Scrap](https://metal.com/Tin-Scrap) (snippet; 2024 data).
- **Sn-Pb solder bar (China, SMM), 16 May 2025:** Solder Bar 60A US$20,951.93–21,380.77/t (avg **US$21,166/t**); 63A avg **US$22,085/t**; lead-free solder US$33,296/t — [SMM base-metals / tin pages](https://www.metal.com/price/Base-Metals/Tin), [SMM news](https://metal.com/en/newscontent/103286769) (snippet; pages are dynamic).
- **Sn-Pb solder bar, Dec 2025:** 60A **US$26,372–26,811/t**; 63A US$27,080–27,519/t (17 Dec 2025) — [SMM](https://www.metal.com/en/newscontent/103243279) (snippet).
- **Assay-based purchase of solder dross:** Indium Corp buys dross outright after assay. Both the metallic fraction (dross contains oxygen as metal oxide plus flux organics) and the composition of the metal are measured. Dross with more metal is worth more — [Indium Corp, Reclaim & Recycle: Solders](https://www.indium.com/reclaim-and-recycle/solders/); [Indium, solder dross](https://indium.com/products/reclaim-and-recycle/solder-dross).
- **Minimum Sn threshold:** AIM Solder accepts dross and pot residues only from solder alloys with **≥60% Sn by weight** — [AIM Dross Reclamation](https://aimsolder.com/services/dross-reclamation).
- Solder-maker reclaim (closed loop): low-contamination alloy gives "high metallic return" — [MacDermid Alpha Reclaim Guide, Jan 2022](https://www.MacDermidAlpha.com/sites/default/files/2022-01/ALPHA-Reclaim-Guide-Reclaim-EN-Europe-10Jan22-BR.pdf).
- **Chinese secondary tin dependence:** SMM reports that Jiangxi smelters run at low rates and depend mainly on scrap tin recycling, with some cutting output because scrap is short. This indicates competitive demand for tin scrap in China — [SMM base metals](https://metal.com/en/markets/5) (snippet).
- **Refined-tin standard:** a Chinese patent on co-producing Pb and Sn from solder-type feed by vacuum distillation targets Sn **≥99.95%**, the grade of GB/T 728-2010 — [US patent appl. "Co-production of lead and tin products"](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12060626).

### Inferences
- **Price ladder for the purity-staged model**, as fraction of LME Sn value per tonne of contained Sn. These are indicative numbers to be stress-tested, not quotes:
  1. Crude solder with ~10% Al and 4.6% Cu, sold as is: Sn content (43%) is below the ≥60% Sn reclaim threshold, so a buyer would apply a large deduction. The case states it is sold "at a large discount". A base case of about 50–70% payable on contained Sn, with zero for Pb, is a defensible assumption. **It is not a published figure** and must be shown as a sensitivity range.
  2. Cleaned Sn-Pb alloy after liquation/drossing (Al and Cu removed, Sn:Pb ≈ 52:48): close to standard Sn50/Sn60 composition. SMM 60A solder bar at US$21–27k/t implies the market pays roughly the contained-metal value for **on-spec** solder. Payable on contained Sn could plausibly reach 80–90% after treatment and freight deductions. This is an inference only.
  3. Crude tin (90–99% Sn) from vacuum distillation: sold to a refiner with deductions for Pb and impurities. Assume 85–95% payable (inference).
  4. Refined tin ≥99.85% (LME grade) or ≥99.9/99.95%: about 97–100% of LME minus freight and premium/discount. The SMM pure tin block at US$40.64/kg is roughly at LME parity.
- The largest jump in value capture is from step 1 to step 2 (removing Al and Cu and reaching an on-spec Sn-Pb alloy that solder makers accept). Going from step 3 to step 4 adds only about 2–10 percentage points of payable, or about US$32–160k/yr at 7.5 t/month. That is unlikely to pay for an electrorefining cell house at this scale. This is the central argument for the feasibility frontier on purity.
- The Chinese "lead-containing tin dross" price of CNY146/kg (about US$20/kg at ~7.2 CNY/US$) was quoted when SHFE tin was around CNY 250k/t (not verified here). That would imply about 58% of refined-tin value per kg of dross, but the Sn grade of that dross is unknown. Use it only as a qualitative signal that Sn-bearing drosses are bought at substantial values.

### Gaps
- No published payable % or TC/RC for tin dross, crude solder or crude tin from PT Timah, Thaisarco, MSC or Chinese refiners was found. They negotiate privately. Recommend presenting the purity stages as a payable-% sensitivity.
- No Indonesian domestic price list for solder scrap or crude solder was found. The LME tin price on the SMM solder-bar dates (May and Dec 2025) was not retrieved, so the solder-bar to LME ratio could not be calculated from the same dates.

---

## Q2. Indicative CAPEX and energy/OPEX: vacuum distillation, liquation/drossing kettles, tin electrorefining, fume extraction; published TEA

### Takeaway
Chinese vacuum distillation furnaces for Pb-Sn and Pb-Sn-Sb alloys are listed at about **US$40k–70k per unit** for 5–10 t/day of feed, which is 15–30× the case throughput. Industrial units run at ≤10 Pa. Lab and pilot electrorefining of crude solder in fluosilicic acid reports **~98 kWh/t at 0.24 V cell voltage** and >97.8% current efficiency. One unverified industry claim of 800–1,200 kWh/t should be treated with caution. No full TEA of solder refining was found.

### Cited Findings
- **Vacuum distillation furnace (VDF) for Pb, Sn and Sb alloys:** list price **US$40,000**. Feed: soldering tin, Pb-Sn alloy, Pb-Sn-Sb alloy. Capacity **5–10 t/day** of raw material. INDICATIVE vendor listing; terms and scope of supply not stated — [china.org.ru listing](https://china.org.ru/product/1600513258579).
- **"Noble lead" vacuum distillation furnace:** 10–15 t/day, **250 kW**, no price. INDICATIVE — [china.org.ru listing](https://china.org.ru/product/62059421138).
- Vacuum distillation furnace for metal purification on Made-in-China: **US$70,000**, MOQ 1 set, Jiangsu; capacity not stated. INDICATIVE — [madeinchina.com listing](https://www.madeinchina.com/mall/show-Vacuum-Furnace-Vacuum-Distillation-Furnace-for-Metal-Purification_353434.html).
- Patent on a vacuum refining furnace for Pb-Sn alloys: **20–30 t/day**, vacuum **≤10 Pa**. Sn-rich feeds give mainly tin and Pb-rich feeds give mainly lead — [US patent 9540709](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9540709).
- Pilot vacuum processing of Sn-Pb material: actual power draw **~62.5 kW**. Throughput was not given in the snippet, so kWh/t cannot be derived — [core.ac.uk 417409387](https://core.ac.uk/download/417409387.pdf) (snippet).
- Vacuum distillation of Chinese crude tin: residue grade **98.67% Sn** (not a recovery; direct yield 97.60–97.80% at 1473 K, 99.41–99.99% at 1173 K) and 84% of As removed (corrected 2026-12-03 after full-text read) — [Materials Transactions 59(2), 2018, J-STAGE](https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en).
- Vacuum metallurgy is generally promoted for lower energy use and pollution than conventional routes (qualitative) — [Total Materia, Metal Vacuum Distillation Process Part 1](https://www.totalmateria.com/articles/metal-vacuum-distillation-process-1).
- **Electrorefining crude solder in H2SiF6** with gelatin and sodium lignosulfonate additives: current efficiency **>97.8%**, smooth dense cathode, **average cell voltage 0.24 V**, energy **98.15 kWh/t** after 120 h — [Materials 18(17):4122, 2025, MDPI](https://www.mdpi.com/1996-1944/18/17/4122) (also [PMC12429588](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12429588/); full text blocked, figures from abstract/snippet).
- Electrorefining Sn from used lead-free solder in H2SO4 + HCl: **0.151 kWh/kg Sn (151 kWh/t)**, current efficiency 92.2% — [OneMine, "Recovery of Tin from Used Lead-Free Solder by Electro-Refining in Sulfuric Acid Solutions"](https://onemine.org/documents/recovery-of-tin-from-used-lead-free-solder-by-electro-refining-in-sulfuric-acid-solutions).
- Pb electrorefining in H2SiF6 (comparison): 99% current efficiency, **30–40 kWh/t** at 100 A/m² — [doi:10.1007/BF02914881](https://doi.org/10.1007%2FBF02914881).
- Claimed industrial tin electrorefining energy: **800–1,200 kWh/t** refined Sn. WEAK source (patent-analytics page) and inconsistent with the lab data above — [PatSnap Eureka](https://eureka.patsnap.com/report-electrorefining-tin-reducing-energy-use-with-innovative-cathodes).
- ITA's "TinAI" project covers low-carbon tin production (context only, no numbers retrieved) — [ITA](https://www.internationaltin.org/?p=33668).

### Inferences
- **Indicative CAPEX stack for a small purity-staged plant.** Equipment lines are anchored on the listings above. Install, civil and other factors are standard estimating assumptions, NOT sourced, and should be stated as such in the model:
  - Stage A, liquation/drossing kettle plus casting (removes Al and Cu to make clean Sn-Pb alloy): small melting kettle, burner or induction heating, stirrer, molds. Order of magnitude US$20–60k (assumption; no source found).
  - Stage B, vacuum distillation (Pb overhead, crude Sn 90–99% in the bottoms): US$40–70k FOB China per unit (indicative). Apply an installed-cost factor of about 2–3× for freight, duties, foundations, cooling water, vacuum pumps, electrics and commissioning (assumption).
  - Stage C, electrorefining cell house (99.9%+ Sn): no vendor price found. Needs cells, rectifier, electrolyte circulation and filtration, anode casting, slime handling and an acid-mist scrubber.
  - Fume extraction and baghouse: needed for every melting step (Pb fume). No price found; treat as a separate CAPEX line.
- **Energy per t Sn** at the case tariff (US$0.061/kWh): 98 kWh/t gives Rp109k/t (US$6); 151 kWh/t gives Rp168k/t (US$9). An assumed ~480 kWh/t for vacuum distillation, derived from the 250 kW / 10–15 t/day lead VDF (≈ 250×24/12.5), gives Rp535k/t (US$29). The unverified 1,200 kWh/t gives Rp1.34 M/t (US$73). All are below 0.2% of Sn value. Melting and holding heat (fuel or electric) is the larger energy line but is still small.
- Capacity mismatch: a 5–10 t/day VDF processing 0.30 t/day of solder would run about 1–2 days per month. This supports either (a) batch campaigns with a smaller furnace, or (b) aggregating feed from other recyclers (hub), see Q3.

### Gaps
- No peer-reviewed TEA (CAPEX/OPEX, NPV) of solder or tin-scrap refining was found within the search budget. Recommend that the team build its own TEA and state assumptions explicitly.
- No verified kWh/t for industrial Pb-Sn vacuum distillation. No price for liquation kettles, electrorefining cell houses or baghouses.
- Current density and electrolyte composition for the H2SiF6 solder study were not retrieved because the full text was blocked.

---

## Q3. Economies of scale, hub/toll-refining, Indonesian e-waste volumes

### Takeaway
Indonesia generated about **1.9 Mt of e-waste in 2022**, the most in Southeast Asia and fourth in Asia. There is no documented formal collection or recycling rate. The feedstock pool for a solder-refining hub is therefore large in principle, but it is informal and unmeasured. Industrial Pb-Sn vacuum units are sized at 5–30 t/day, against the case's 0.3 t/day. The minimum economic scale for a dedicated refinery is likely to be one to two orders of magnitude above a single recycler's output.

### Cited Findings
- Indonesia e-waste generated, 2022: **1,886 million kg (≈1.89 Mt)**; largest in SE Asia, fourth in Asia after China, India and Japan. Formal documented collection and recycling is listed as **N/A** — [ITU Indonesia country page](https://www.itu.int/en/ITU-D/Environment/Pages/Priority-Areas/E-waste/Country%20Pages/Indonesia.aspx). Note: the page labels "1886" as kg/capita, which is an apparent mislabel; it is the total in million kg.
- Global e-waste in 2022: **62 Mt, average 7.8 kg/capita** — [ITU/UNITAR Global E-waste Monitor 2024 press release](https://www.itu.int/en/mediacentre/pages/pr-2024-03-20-e-waste-recycling.aspx); [GEM 2024](https://www.itu.int/en/ITU-D/Environment/Pages/Publications/The-Global-E-waste-Monitor-2024.aspx).
- Industrial unit sizes: VDF 5–10 t/day (US$40k), 10–15 t/day (250 kW), patent 20–30 t/day — see Q2 sources ([china.org.ru](https://china.org.ru/product/1600513258579), [china.org.ru](https://china.org.ru/product/62059421138), [US 9540709](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9540709)).
- Toll and closed-loop reclaim models already exist commercially. Solder makers (Indium, AIM, Alpha) take back dross and solder for assay-based credit — [Indium](https://www.indium.com/reclaim-and-recycle/solders/), [AIM](https://aimsolder.com/services/dross-reclamation), [Alpha](https://www.MacDermidAlpha.com/sites/default/files/2022-01/ALPHA-Reclaim-Guide-Reclaim-EN-Europe-10Jan22-BR.pdf).

### Inferences
- Indonesia's average is about 6.9 kg e-waste per capita (1,886 kt ÷ ~275 M people; own calculation).
- **Scale scenarios for the break-even analysis**, in tonnes of boards per month at 2.5% solder yield: 300 (case, 7.5 t solder/month), 1,200 (30 t/month ≈ 1 t/day, the smallest practical VDF load), 3,000 (75 t/month ≈ 3 t/day) and 6,000+ (≥150 t/month ≈ 5–10 t/day, matching a standard Chinese VDF). Even 6,000 t/month of boards is about 72 kt/yr, or about 4% of Indonesia's 2022 e-waste. TV and PCB fractions are not separately reported, so the real share of board-type e-waste would be higher. These figures are illustrative.
- **Hub logic:** fixed costs (furnace CAPEX, baghouse, permits, lab and assay, B3 storage, HSE staff) are roughly independent of throughput. Cost per kg Sn therefore falls almost hyperbolically with throughput, while variable costs (energy, reagents, labour per batch) are small. The break-even scale is mainly fixed-cost recovery divided by the incremental margin per t Sn from the purity uplift (Q0: about US$4k per t Sn for each 10 pp of payable).

### Gaps
- No Indonesia-specific statistics for waste TV or PCB volumes, or for solder recovered from them. No published "minimum economic scale" for tin refining. No information on any existing Indonesian solder toll refiner.

---

## Q4. Energy and emissions: kWh/t Sn and Indonesian grid emission factor

### Takeaway
Electrorefining energy reported for solder or tin is about 98–151 kWh/t at lab scale. No verified kWh/t was found for Pb-Sn vacuum distillation. No official current ESDM grid emission factor (tCO2/MWh) was retrieved. CO2 per tonne of Sn will be small in any case (well under 1 t CO2/t Sn for the electrical stages).

### Cited Findings
- Electrorefining: 98.15 kWh/t ([MDPI Materials 2025](https://www.mdpi.com/1996-1944/18/17/4122)); 151 kWh/t ([OneMine](https://onemine.org/documents/recovery-of-tin-from-used-lead-free-solder-by-electro-refining-in-sulfuric-acid-solutions)); 800–1,200 kWh/t (unverified, [PatSnap](https://eureka.patsnap.com/report-electrorefining-tin-reducing-energy-use-with-innovative-cathodes)).
- ESDM's grid emission factor is the **combined margin (CM) per interconnected system**, calculated and published by KESDM. Mitigation projects use the lower of ex-post and ex-ante CM — [ESDM Gatrik methodology](https://gatrik.esdm.go.id/assets/uploads/download_index/files/70542-6.-metodologi-konversi-dari-pembangkit-single-cycle-menjadi-combined-cycle.pdf); [Pedoman Inventarisasi GRK Ketenagalistrikan, rev. Jan 2019](https://apple-gatrik.esdm.go.id/public/pdf/Pedoman_Penghitungan_dan_Inventarisasi_GRK_Sub_Bidang_Ketenagalistrikan%20_Revisi_Jan_2019.pdf) (values not extracted).
- Fossil generation was about **81% (285 TWh)** of Indonesian electricity in 2023 — [Ember 2024 report](https://ember-energy.org/app/uploads/2024/10/EN-Report-Indonesias-expansion-of-clean-power-can-spur-growth-and-equality.pdf).
- Jamali is about 70% of national electricity production — [Kontan](https://industri.kontan.co.id/news/pln-tingkatkan-efisiensi-kelistrikan-jamali-demi-tekan-emisi).
- ETS intensity benchmark (not a grid average): **1.089 tCO2e/MWh** for captive mine-mouth coal plants of 100 MW or more — [ICAP Indonesia ETS](https://icapcarbonaction.com/zh/ets-pdf-download/104).

### Inferences
- CO2 formula for the model: CO2 (t/yr) = Σ kWh/yr × EF. For example, with an *assumed* EF of 0.8–0.9 tCO2/MWh (an assumption pending the official figure): 39 t Sn/yr × 150 kWh/t × 0.85 ≈ 5 t CO2/yr for electrorefining. Melting and holding heat dominates the footprint.

### Gaps
- Official latest KESDM grid emission factor for Jamali or national (tCO2/MWh). The team should cite the KESDM/Gatrik "Faktor Emisi GRK Sistem Ketenagalistrikan" publication directly. Verified kWh/t for vacuum distillation was also not found.

---

## Q5. Indonesian regulation: B3 waste (PP 22/2021, Permen LHK 6/2021), smelting emission standards, OHS exposure limits, tin export rules

### Takeaway
**Verified from the primary text of Permenaker 5/2018 (BN 2018 No. 567, Lampiran):** NAB for inorganic lead is **0.05 mg/m³** (A3, with BEI). NAB for tin metal and inorganic compounds is **2 mg/m³**, organic tin compounds 0.1 mg/m³ (skin). The biological exposure index (IPB) for **lead in blood is 30 µg/100 mL** (sampling at any time). This is stricter than the OSHA return-to-work value of 40 µg/dL. Exporting refined tin requires trading on an exchange (ICDX/JFX since 2013), and the regime is moving to ICOMEX from 1 Jan 2027, with possible DSI single-window control later. Exact B3 waste codes and Pb stack-emission limits were not extracted.

### Cited Findings
**OHS (K3) – Permenaker 5/2018 (in force; it revoked Permenakertrans 13/2011):**
- "Timbal hitam dan persenyawaan anorganik, sebagai Pb (7439-92-1)": **NAB 0.05 mg/m³; A3; BEI**; health effects: central and peripheral nervous system disorders, haematological effects — [Permenaker 5/2018, BN 2018 No. 567, pp. 114–115](https://peraturan.go.id/files/bn567-2018.pdf) (read from scanned Lampiran).
- Lead chromate (as Pb) 0.05 mg/m³, A2, BEI; lead arsenate 0.15 mg/m³ — same source, p. 115.
- "Timah (7440-31-5) dan komponen anorganik, tidak termasuk Timah Hidrida, sebagai Sn": metal **2 mg/m³**, oxide and inorganic compounds **2 mg/m³** (pneumoconiosis/stannosis); organic compounds as Sn **0.1 mg/m³**, A4, skin — same source, p. 115.
- **Indeks Pajanan Biologi:** Lead (7439-92-1), determinant lead in blood, sampling "kapan saja" (any time): **30 µg/100 mL** — same source, p. 122.
- Fluorides (relevant to H2SiF6 electrolyte): urine **2 mg/L before shift, 3 mg/L end of shift** — same source, p. 122.
- Status: Berlaku (in force) — [JDIH Kemnaker](https://jdih.kemnaker.go.id/peraturan/detail/1546).
- Comparison: Safe Work Australia 8-h TWA for inorganic lead is 0.05 mg/m³ — [Safe Work Australia](https://safeworkaustralia.gov.au/safety-topic/hazards/lead/overview); WorkSafeBC lead TWA 0.05 mg/m³ — [WorkSafeBC](https://elimit.online.dv.worksafebc.com/substance/lead-elemental-as-pb/). In the US, workers removed for lead exposure may return when blood lead is below 40 µg/dL — [CDC/ATSDR](https://archive.cdc.gov/www_atsdr_cdc_gov/csem/leadtoxicity/safety_standards.html); [NIOSH BLL guidance](https://www.cdc.gov/niosh/lead/bll-reference/index.html).

**Emission standards:**
- Permen LH 4/2014 (BN 2014 No. 1535) sets stationary-source emission standards for mining. Processing of **tin ore** must meet **Lampiran III**, and supporting machinery Lampiran VI. It replaced the relevant lampiran of Kep-13/MENLH/03/1995 — [Permen LH 4/2014](https://peraturan.go.id/files/bn1535-2014.pdf) (body text read; the Lampiran tables are scanned and the numbers were not extracted).
- Permen LHK 12/2021 sets emission standards for lithium battery recycling, including pyrometallurgical melting and reduction. It is a possible analogue for secondary metal smelting — [Permen LHK 12/2021](https://ppkl.menlhk.go.id/website/filebox/990/210704022217Permen%20LHK%20No%2012%20Tahun%202021%20Tentang%20BME%20Daur%20Ulang%20Baterai%20Lithium.pdf) (values not extracted).
- Permen LHK 15/2019 covers thermal power plants only and is not applicable — [BPK](https://peraturan.bpk.go.id/Details/286526/permen-lhk-no-15-tahun-2019).

**B3 waste:**
- Under PP 22/2021, B3 wastes are listed in **Lampiran IX** (name, code, source). Lampiran XIV delisted some wastes: steel and nickel slag, mill scale, EAF dust, PS ball, FABA from PLTU, spent bleaching earth. Lead or tin smelting slags and drosses were **not** among the delisted items reported — [Bisnis.com 2021](https://ekonomi.bisnis.com/read/20210322/257/1370672/sembilan-limbah-dikecualikan-dari-b3-klhk-manfaatkan-dengan-baik); [DLHK Banten](https://dlhk.bantenprov.go.id/storage/dlhk/upload/article/2021/Perubahan_Mekanisme_Pengelolaan_Limbah_B3.pdf); [IEA policy entry PP 22/2021](https://www.iea.org/policies/25661-government-regulation-no-22-of-2021-on-environmental-protection-organisation-and-management).
- Fly ash and bottom ash from stoker boilers and industrial furnaces remain B3 (codes B409, B410) — [detik.com](https://news.detik.com/berita/d-5491006/klhk-jelaskan-pp-22-2021-tegaskan-masih-ada-abu-batu-bara-yang-termasuk-b3).
- PP 22/2021 gives four routes for B3 waste utilisation (pemanfaatan), each with licensing requirements. This is relevant if Pb dross is sold to a licensed secondary lead smelter — [CRPG](https://crpg.info/b3-waste-utilization-in-indonesia-four-recovery-pathways-and-licensing-requirements-under-pp-22-2021/).

**Tin trading/export:**
- Since 2013, Indonesia has required refined tin exports to be traded on JFX or ICDX (BKDI) — [SMM analysis, ICOMEX & DSI](https://news.metal.com/newscontent/104137637-smm-analysis-indonesias-strategic-commodity-governance-framework-explained-icomex-and-dsi).
- **POJK 15/2026 and 16/2026** (issued 18 Sep 2026, effective **1 Jan 2027**) create **ICOMEX** (PT ICOMEX, paid-up capital ≥Rp1 trillion). Tin and ferronickel are the first contracts. The two exchanges are expected to merge into one ICOMEX venue — same source.
- **DSI (Danantara Sumber Daya Indonesia)** was created by **PP 24/2026** as the single exporter for thermal coal, CPO and ferroalloys from 1 Jan 2027. Tin is to be brought under DSI "gradually"; timing is not set — same source.
- April 2026: exporters of industrial tin now need only an Export Approval and a Surveyor Report; the Registered Exporter requirement was removed — [Petromindo](https://www.petromindo.com/news/article/indonesia-relaxes-export-licensing-for-mining-oil-and-gas).
- Indonesian tin exports Jan–Sep 2025: **37,551 t**, 68% of the 55,327 t quota — [Jakarta Post, 13 Nov 2025](https://www.thejakartapost.com/business/2025/11/13/third-quarter-tin-exports-jump-25-8-percent-on-stronger-output-higher-prices).

### Inferences
- **Practical implications for the model:**
  - Domestic sale of crude tin or solder alloy (for example to PT Timah, a domestic solder maker, or a licensed smelter) likely avoids the exchange requirement. Exporting refined tin ingot does not. This adds compliance cost (exchange membership, surveyor, quota/RKAB linkage) to a "≥99.9% for export" scenario and favours **domestic sale of an intermediate**.
  - The Pb product (soft lead or bullion) and Pb-bearing drosses, slags, baghouse dust, anode slime and spent electrolyte should be assumed to be **B3 waste** unless delisted. This means B3 storage (TPS LB3), manifests and licensed transporters or processors are needed. Each purity stage adds B3 streams: the electrorefining stage adds slime and spent H2SiF6, which raises OPEX and permitting burden.
  - The blood-lead IPB of 30 µg/100 mL requires periodic biological monitoring, so a lab or clinic cost line should be in fixed OPEX. LEV and baghouse capture at kettles, furnace tapping and casting are needed to stay below 0.05 mg/m³.

### Gaps
- Exact Lampiran IX B3 codes for tin/lead dross, slag, baghouse dust and anode slime, and the Permen LHK 6/2021 storage requirements, were not extracted. Check the PP 22/2021 text on [peraturan.bpk.go.id](https://peraturan.bpk.go.id).
- Numeric Pb and particulate limits (mg/Nm³) in Permen LH 4/2014 Lampiran III, Kep-13/1995 and Permen LHK 12/2021 were not extracted (scanned tables).
- The regulation number(s) of the Permendag mandating exchange trading, and whether its HS scope includes Sn-Pb solder or alloys (HS 8003/8007) or only unwrought tin (HS 8001), were not confirmed.
- No PT Timah annual-report data on buying secondary feed was retrieved.

---

## Q6. Worker safety: molten metal, vacuum furnace, acid electrolyte

### Takeaway
Within the budget, the only retrieved numeric OHS values relevant to this question are those in Permenaker 5/2018 (Pb, Sn, fluoride; see Q5). Hazard controls for molten metal, vacuum furnaces and acid electrolytes are standard practice, but no specific source was retrieved for them.

### Cited Findings
- Pb NAB 0.05 mg/m³; Sn 2 mg/m³; blood Pb IPB 30 µg/100 mL; urinary fluoride 2–3 mg/L — [Permenaker 5/2018](https://peraturan.go.id/files/bn567-2018.pdf).
- Pb-Sn vacuum refining operates at **≤10 Pa** — [US 9540709](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9540709).
- The fluosilicic acid electrolyte (H2SiF6) used for crude-solder electrorefining is a fluoride source — [MDPI Materials 2025](https://www.mdpi.com/1996-1944/18/17/4122).

### Inferences
- Main hazards to list in the HSE section, from general engineering knowledge rather than a specific source: steam explosions when wet scrap or tools contact molten metal (charge only dry, preheated feed); splash and radiant-heat burns (aluminised PPE); Pb fume and dust ingestion (LEV, no eating in work areas, change rooms and showers); vacuum-system implosion and cooling-water leaks in a hot vessel; electrical and DC rectifier hazards; HF/fluoride exposure from H2SiF6 (calcium gluconate first aid, acid-resistant PPE, scrubbers). Each purity stage adds a hazard class: electrorefining adds acid and fluoride, so it carries a larger HSE burden for small purity gain.

### Gaps
- No Indonesian-specific SOP or K3 standard for molten-metal or vacuum-furnace operations was retrieved.
