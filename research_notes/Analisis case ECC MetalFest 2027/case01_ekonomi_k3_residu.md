# Case 01 (REMIND / PT Daur Material Indonesia): Economics, K3/HSE, Environmental Regulation and Residue Valorization of Cu Recovery from PCB Crushing Waste

Research date: 30 Nov 2026. Search coverage was limited to about 30 tool calls. Some publisher pages (PMC, Springer PDF) blocked automated fetch, so several literature figures come from abstracts and search excerpts rather than full text. These are flagged where relevant.

---

## Q0. Quick baseline: value of recovering Cu now lost in fine resin (case data)

### Takeaway
At the case's price deck, each tonne of contained Cu recovered is worth **US$10,340 ≈ Rp188.7 million** (payable 85%). Recovering 70% of the 5.86 t Cu/month lost in fine resin is worth about **US$42.4k/month (US$509k/yr) ≈ Rp774 million/month (Rp9.3 billion/yr)**. Full recovery is worth about US$60.6k/month (Rp1.106 billion/month).

### Cited Findings
- Case inputs: LME Cu US$12,165/t (23 Nov 2026), Rp18,250/US$, payable 85% for copper powder; feed 200 t/month PCB at about 20% Cu; product 40 t/month at 85% Cu; coarse resin 67 t at 0.17% Cu; fine resin 93 t at 6.3% Cu. Source: case brief (ECC MetalFest ITB 2027, Case 01), as given in the assignment.

### Inferences (calculations; formulas shown)
- **Mass balance check.** Cu in feed = 200 × 0.20 = 40.0 t. Cu in powder = 40 × 0.85 = 34.0 t (85% recovery to product). Cu in coarse resin = 67 × 0.0017 = 0.114 t. Cu in fine resin = 93 × 0.063 = **5.859 t**. Total accounted Cu = 39.97 t, so about 0.03 t Cu is unaccounted (dust or losses).
  - The solids masses (40 + 67 + 93 = 200 t) close exactly. The case's mass balance therefore implicitly sets dust mass to about 0. The team should state a dust assumption (for example 0.5–2% of feed) explicitly, and say it is an assumption.
  - Fine resin holds about 14.6% of all feed Cu (5.86 / 40). This is the single biggest lever.
- **Value formula.**
  - Monthly value (USD) = m_Cu,lost × R × LME × p
  - Monthly value (IDR) = m_Cu,lost × R × LME × p × FX
  - Here m_Cu,lost = 5.86 t/month, R = recovery fraction of the new circuit, p = payable factor (0.85), FX = 18,250.
  - Unit value: 12,165 × 0.85 = **US$10,340.25 per t contained Cu**; × 18,250 = **Rp188,709,563 per t Cu**.

| Recovery R | Cu recovered (t/mo) | US$/month | US$/year | Rp million/month | Rp billion/year |
|---|---|---|---|---|---|
| 30% | 1.758 | 18,178 | 218,138 | 331.8 | 3.98 |
| 50% | 2.930 | 30,297 | 363,563 | 552.9 | 6.64 |
| 60% | 3.516 | 36,356 | 436,276 | 663.5 | 7.96 |
| 70% | 4.102 | 42,416 | 508,988 | 774.1 | 9.29 |
| 80% | 4.688 | 48,475 | 581,701 | 884.7 | 10.62 |
| 90% | 5.274 | 54,534 | 654,414 | 995.3 | 11.94 |
| 100% | 5.860 | 60,594 | 727,126 | 1,105.8 | 13.27 |

- Context: the existing powder revenue is 34 t Cu × US$10,340 = **US$351,569/month (Rp6.42 billion/month)**. Recovering 70% of the fine-resin Cu therefore raises gross Cu revenue by about 12%.
- **Sensitivity at R = 70%** (all inputs enter linearly, so each ±X% moves revenue ±X%):

| Variable change | US$/month |
|---|---|
| Base case | 42,416 |
| Cu price −20% (US$9,732/t) | 33,933 |
| Cu price +20% (US$14,598/t) | 50,899 |
| Payable 75% | 37,426 |
| Payable 95% | 47,406 |

- Exchange rate does not change USD value. It changes IDR value one-for-one, and it also changes IDR-denominated OPEX, so it matters for the IDR margin.

---

## Q1. How are e-scrap Cu concentrates/powders priced (payable, TC/RC, penalties), what does "payable 85%" mean, and who are the buyers?

### Takeaway
E-scrap and secondary-Cu contracts are confidential. No smelter publishes its e-scrap payables or penalty schedules. Public market data show Cu scrap and granules sold as a percentage ("coefficient"/"payable") of LME, with lower grades getting deeper discounts. "Payable 85%" in the case is best read as **the buyer pays 85% of LME for each tonne of contained Cu**.

### Cited Findings
- Granules #2 ("Cobra", shredded wire, 93–97% Cu) traded at a cash spread of **84–85% of LME**, down from 90% the previous quarter. Granules #1 (≥99% Cu) traded at **94–96% of LME**. This is dated data (around 2019, after China's 2018 import ban). — [Argus Media](https://www.argusmedia.com/en/news/2063389-copper-granule-discounts-widen-as-global-supply-surges)
- Ex-China bare bright Cu scrap payable was **98.5–99%** of LME (SMM review, 31 Jul 2026). Overseas scrap coefficients stayed "stable at highs" into Sep–Nov 2026 because of tight supply. — [SMM](https://news.metal.com/en/newscontent/104018726-smm-analysis-copper-prices-remain-elevated-as-global-copper-scrap-payabilities-rise-before-stabilizing); [SMM weekly](https://news.metal.com/newscontent/104131825-high-copper-prices-and-raw-material-shortages-constrain-each-other-with-overseas-copper-scrap-coefficients-remaining-stable-smm-weekly-review-on-secondary-copper-raw-materials-outside-china)
- The 2026 annual benchmark TC for copper concentrates fell to **US$0/t**, from US$21.25/t in 2025. In this market, by-product credits, payable ratio and impurity penalties drive contract economics, and the usual 96.5% payable for concentrate is reportedly being adjusted in some deals. — [ScrapMonster, Nov 2026](https://www.scrapmonster.com/news/copper/copper-treatment-charges-lose-clarity-2026-11-3/100385); [Finimize](https://finimize.com/content/copper-smelters-face-a-new-reality-negative-fees)
- Halogens in e-scrap form dioxins, furans and halide species in primary Cu smelters, which limits how much e-scrap those smelters can take. — [E3S Conf. IPMC 2023](https://www.e3s-conferences.org/articles/e3sconf/pdf/2024/73/e3sconf_ipmc2023_02007.pdf)
- Metso's e-scrap smelting flowsheets add wet gas cleaning to remove particles, halides and SO2. — [Metso](https://www.metso.com/insights/blog/mining-and-metals/outotec-solutions-for-processing-e-scrap/)
- **Boliden Rönnskär** (Sweden) can process **120,000 t/yr of e-scrap**. It buys pre-processed e-scrap such as PCBs, and has an extra mercury purification stage. — [Boliden](https://www.boliden.com/sustainability/case-studies/largest-electronic-material-recycler-in-the-world)
- None of the companies reviewed publicly discloses e-scrap purchasing payables. — [search summary of Resource Recycling and industry coverage](https://resource-recycling.com/e-scrap/2023/03/22/boliden-boosts-e-scrap-smelting-to-pre-covid-levels/)

### Inferences
- **Two readings of "payable 85%":**
  - (a) price per t contained Cu = 0.85 × LME. This is the reading used in Q0, and it is consistent with the granules #2 discount of 84–85%.
  - (b) 85% of Cu content is paid at full LME. Arithmetically (a) and (b) give the same number.
  - The team should state that, in practice, smelter terms for a lower-grade concentrate (e.g. a 20–60% Cu gravity concentrate from fine resin) would usually be **worse than 85%**. Typical structure: a unit deduction plus a percentage payable, a refining charge per lb Cu, and penalties for Pb, Sb, Bi, Sn and halogens. Model the recovered product's payable as a sensitivity parameter (e.g. 60–90%), not a fixed 85%.
- The fine resin has a high resin and glass-fibre load. A Cu concentrate made from it will carry organic and Br content that smelters penalise or cap.
  - This favours upgrading back to the case's **85% Cu powder spec** by blending into the existing product. That route keeps the stated 85% payable.
- Likely regional outlets:
  - Indonesia: PT Smelting Gresik (primary Cu smelter). Its e-scrap acceptance is not publicly documented.
  - Integrated e-scrap smelters: Boliden, Umicore Hoboken, Aurubis.
  - Japanese and Korean smelters (Dowa, Mitsubishi Materials, LS-Nikko).
  - Exporting B3 material requires Basel Convention prior-informed-consent procedures.

### Gaps
- No public e-scrap payable, TC/RC or penalty schedule was found for Boliden, Umicore, Aurubis, Dowa or PT Smelting. These are confidential. The team should cite them as "typical contract structure" only, or ask REMIND for actual offtake terms.
- Whether PT Smelting Gresik accepts secondary Cu or e-scrap concentrate was not confirmed.

---

## Q2. Indicative CAPEX/OPEX for fine-particle gravity/flotation and small hydromet (leach + SX/EW) circuits; published WPCB techno-economic analyses (TEA)

### Takeaway
No source with a clean "US$ per t/h" CAPEX for small fine-particle gravity or hydromet PCB plants was retrieved. Published TEAs show that **scale and feed cost dominate viability**. Black-copper smelting needs about **30,000 t/yr** minimum. A small (~1,000 t/yr) hydromet plant has been studied, but no CAPEX figure could be extracted. Hydromet Cu recovery reaches 98% at 99.6–99.8% purity.

### Cited Findings
- **Ghodrat et al. (2016)**, *J. Cleaner Production* 126:178–190, "Techno economic analysis of electronic waste processing through black copper smelting route".
  - Higher plant capacity strongly improves the cost-benefit ratio and IRR.
  - **Minimum viable capacity is 30,000 t/yr.**
  - Raw material cost has the largest impact on economics, followed by the interest rate on borrowed capital.
  - The companion chapter assumes a feed cost of **AUD 3,500/t**.
  - Sources: [Western Sydney Univ.](https://researchers.westernsydney.edu.au/en/publications/techno-economic-analysis-of-electronic-waste-processing-through-b/); [McMaster](https://experts.mcmaster.ca/display/publication167935)
- **Cucchiella, D'Adamo, Koh & Rosa (2016)**, *Renew. Sustain. Energy Rev.* 64:749–760.
  - Uses **NPV and discounted payback time (DPBT)**, with sensitivity on plant saturation level, material content, material prices, final purity, and WPCB purchase/opportunity cost.
  - Break-even Au content is **73–93 ppm per t WPCB** (mobile vs field plant).
  - Sources: [RePEc](https://econpapers.repec.org/RePEc:eee:rensus:v:64:y:2016:i:c:p:749-760); [White Rose eprint](https://eprints.whiterose.ac.uk/106278/1/Koh_RSER_european_recycling_paper.pdf)
- Cucchiella, D'Adamo, Rosa & Terzi (2015), "Automotive printed circuit boards recycling: an economic analysis", applies the same NPV/DPBT method. — [Polimi repository](https://re.public.polimi.it/bitstream/11311/978392/7/11311-978392_Rosa.pdf)
- A hydromet route on WPCB (leach → solvent extraction → stripping → electrowinning) reached **up to 98% Cu recovery at 99.64–99.84% purity**. Global warming potential was **13.0–40.3 kg CO2-eq/kg Cu**. The authors argue hydromet has lower capital demand and suits decentralised plants, but give no cost figure. — [RSC Environ. Sci.: Advances 2026](https://pubs.rsc.org/en/content/articlehtml/2026/va/d5va00348b)
- A 2023 *Hydrometallurgy* TEA of an integrated bio- and hydromet PCB process examined a **1,000 t/yr** plant in Australia. The CAPEX value was not visible in the retrieved abstract. — [Murdoch Univ.](https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/Techno-economic-analysis-of-an-integrated-bio-/991005606168107891); DOI 10.1016/j.hydromet.2023.106193

### Inferences
- Treated fine resin is 93 t/month ≈ **1,116 t/yr**, about the scale of the Murdoch 1,000 t/yr study. That is far below the 30,000 t/yr smelting threshold. This supports a **physical upgrading circuit** (fine screening/classification + shaking table / Falcon or Knelson / electrostatic or column flotation) bolted onto the existing dry line, rather than building smelting.
- When CAPEX quotes are lacking, use a **maximum-allowable-CAPEX** framing:
  - Max CAPEX = annual net cash flow × target payback.
  - Assume OPEX = 50% of incremental revenue (an assumption, not a sourced figure). Then:
    - R = 50%: max CAPEX for 2-yr payback = US$0.36M; for 3-yr payback = US$0.55M
    - R = 70%: US$0.51M (2 yr); US$0.76M (3 yr)
    - R = 90%: US$0.65M (2 yr); US$0.98M (3 yr)
  - This shows what equipment budget the Cu value can justify.
- Hydromet (leach + EW) produces cathode-grade Cu, which would get a higher payable than 85%. It does create new B3 liquid streams and reagent OPEX. Electrowinning energy is commonly about 2 MWh/t Cu (not verified here; see Gaps).

### Gaps
- No verified CAPEX or OPEX per t/h was found for small shaking-table, centrifugal-concentrator, corona-electrostatic or flotation circuits on PCB fines. Vendor quotes are needed (e.g. via REMIND or Indonesian equipment suppliers).
- Electrowinning specific energy, acid consumption and water use for PCB leach were not retrieved with a citation in this session.
- Ghodrat (2016) IRR and payback numbers were not visible (paywalled).
- Diaz/Ruiz and Zhang TEAs were not retrieved.

---

## Q3. Payback / NPV method and sensitivity (tornado) for a small plant

### Takeaway
The WPCB-recycling literature standard is **NPV + discounted payback time (DPBT)**, with one-at-a-time sensitivity on material content, metal price, purity/payable, plant utilisation and feed cost (Cucchiella et al. 2016). For a small add-on circuit, simple payback plus NPV over 5–10 years and a tornado chart is credible and enough.

### Cited Findings
- NPV and DPBT are used as the reference investment indexes. Sensitivity variables: plant saturation, materials content, market prices, final purity, and WPCB purchase/opportunity costs. — [Cucchiella et al. 2016, RePEc](https://econpapers.repec.org/RePEc:eee:rensus:v:64:y:2016:i:c:p:749-760)
- Ghodrat et al. found raw material cost and the interest rate on borrowed capital to be the most sensitive parameters. — [Western Sydney Univ.](https://researchers.westernsydney.edu.au/en/publications/techno-economic-analysis-of-electronic-waste-processing-through-b/)

### Inferences
- Recommended formulas:
  - Net cash flow: CF_t = (m_Cu × R × LME × p × FX) − OPEX_t − tax
  - NPV = −CAPEX + Σ CF_t/(1+i)^t
  - Simple payback = CAPEX / annual CF
  - DPBT = the year in which cumulative discounted CF reaches CAPEX
- Tornado variables and suggested ranges:
  - Cu price: ±20%, e.g. US$9,700–14,600/t
  - Payable: 60–95%
  - Fine-resin Cu grade: 4–8% around the 6.3% base (this scales m_Cu linearly)
  - Recovery R: 50–90%
  - CAPEX: ±30%
  - OPEX/electricity tariff: ±20%
  - FX: Rp16,500–20,000
- Revenue is linear in each of Cu price, payable, grade and recovery. Their bars will be symmetric and of equal width for equal % changes.
- Grade is the main non-linear factor. Lower feed grade usually lowers both recovery and concentrate grade, which pushes payable down. Show a 2-D table (grade × Cu price) to capture this.

### Gaps
- No Indonesia-specific discount rate or WACC for small recycling firms was found. Typical student assumptions are 10–12% (around the BI rate plus a risk premium), but this is unsourced.

---

## Q4. Indonesian regulation: PP 22/2021, Permen LHK 6/2021, B3 waste codes, permits

### Takeaway
B3 waste is governed by **PP 22/2021 (Lampiran IX lists the B3 waste codes)** and **Permen LHK 6/2021** (procedures for B3 waste management). PCB/e-waste falls under code **B107d**: "Limbah elektronik termasuk CRT, lampu TL, printed circuit board (PCB), karet kawat", **hazard category 2**. Pb-bearing baghouse dust from this line should be managed as B3 waste unless test results justify exclusion.

### Cited Findings
- PP No. 22/2021 (Penyelenggaraan Perlindungan dan Pengelolaan Lingkungan Hidup) is the official legal basis. Its Lampiran IX contains the B3 waste lists and codes. — [peraturan.bpk.go.id](https://peraturan.bpk.go.id/Details/161852/PP-No-22-Tahun-2021)
- Code **B107d** = "Limbah elektronik termasuk cathode ray tube (CRT), lampu TL, printed circuit board (PCB), karet kawat (wire rubber)", hazard category 2. This comes from a secondary local-regulation table; verify it against Lampiran IX. — [Perwal B3 lampiran, peraturan.bpk.go.id](https://peraturan.bpk.go.id/Download/204789/79%20Lampiran%20perwal%20Limbah%20B3%20(%20jadi).pdf)
- PP 22/2021 removed some wastes from the B3 list. KLHK says nine wastes are excluded (e.g. some FABA, coal ash from specific processes). — [Bisnis.com](https://ekonomi.bisnis.com/read/20210322/257/1370672/sembilan-limbah-dikecualikan-dari-b3-klhk-manfaatkan-dengan-baik); [Detik](https://news.detik.com/berita/d-5491006/klhk-jelaskan-pp-22-2021-tegaskan-masih-ada-abu-batu-bara-yang-termasuk-b3)
- **Permen LHK No. 6/2021** (Tata Cara dan Persyaratan Pengelolaan Limbah B3) covers reduction, storage, collection, transport, utilisation (pemanfaatan), treatment and landfill. It also sets technical requirements for TPS (temporary storage). — [PERMEN LHK 6 2021 PDF](https://dinaspmptsp.pemalangkab.go.id/wp-content/uploads/PERMEN-LHK-6-2021.pdf)
- Since PP 22/2021, B3 waste storage permits have been folded into the environmental approval (Persetujuan Lingkungan). A TPS LB3 now needs a **Rincian Teknis Penyimpanan Limbah B3** rather than a separate permit. — [DLHK Banten](https://dlhk.bantenprov.go.id/storage/dlhk/upload/article/2021/Perubahan_Mekanisme_Pengelolaan_Limbah_B3.pdf); [KLHK Rintek TPS LB3](https://pelayananterpadu.menlhk.go.id/images/berita/2023/RINTEKTPSLB3.pdf)
- Obligations for businesses to manage B3 and non-B3 waste under PP 22/2021 are summarised by [Hukumonline](https://www.hukumonline.com/berita/a/kewajiban-pelaku-usaha-mengolah-limbah-b3-dan-non-b3-dalam-pp-22-2021-lt605b01edcd2e1).

### Inferences
- Classification strategy for each stream:
  - Fine and coarse resin: because they derive from PCB (B107d), treat them as B3 by default.
  - Option for exclusion: show via TCLP/LD50 testing (PP 22/2021 / Permen LHK 6/2021 uji karakteristik) that Pb and Br levels are below thresholds. Exclusion lowers disposal cost and opens up non-B3 reuse (concrete, composites).
  - Baghouse dust (Pb, fine Cu) stays B3 and must go to a licensed B3 processor or smelter.
- Utilising B3 waste as a product (e.g. resin filler in paving blocks) requires a **Persetujuan Teknis pemanfaatan Limbah B3** with product-quality and leaching tests. Sending it to a cement kiln uses an already-licensed co-processor (see Q7).
- Transport needs a licensed B3 transporter and a manifest (festronik / SIRAJA LIMBAH). Storage must stay within the TPS time limits in Permen LHK 6/2021. The exact day limits were not verified here.

### Gaps
- The official Lampiran IX text was not fetched directly, so B107d and its category should be verified on the BPK PDF.
- No specific code was confirmed for "dust from mechanical processing of e-waste". Options are B107d, or a "debu/fly ash dari sistem pengendali pencemaran udara" code from the specific-source tables.
- TPS maximum storage durations (e.g. 90/180/365 days by quantity/category) were not verified.

---

## Q5. Occupational exposure limits for Pb and Cu (Indonesia vs OSHA/ACGIH) and blood-lead monitoring

### Takeaway
**Permenaker 5/2018** sets these limits:
- **NAB Pb (inorganic, as Pb) = 0.05 mg/m³ (50 µg/m³), 8-h TWA**, notation A3 + BEI
- **IPB (biological index) Pb in blood = 30 µg/100 ml (30 µg/dL)**
- **NAB Cu fume = 0.2 mg/m³**
- **NAB Cu dust & mist = 1 mg/m³**

This equals the US OSHA PEL of 50 µg/m³ (action level 30 µg/m³).

### Cited Findings
- Permenaker No. 5/2018 (K3 Lingkungan Kerja) was enacted 27 Apr 2018 and is in force. It defines NAB and IPB. It requires a special health examination ("pemeriksaan kesehatan khusus") of exposed workers' body specimens, compared against IPB. — [JDIH Kemnaker](https://jdih.kemnaker.go.id/peraturan/detail/1546/peraturan-menteri-ketenagakerjaan-nomor-5-tahun-2018); [pasal.id](https://pasal.id/peraturan/permen/permenaker-no-5-tahun-2018)
- Kemnaker technical guideline for Permenaker 5/2018 (chemical NAB table and Bab IV IPB). Values read from the PDF text:
  - "Timbal hitam dan persenyawaan anorganik, sebagai Pb (7439-92-1): **0,05**; A3; BEI", with central and peripheral nervous system and haematological effects
  - "Koper (tembaga) (7440-50-8) uap: **0,2**; debu dan mist sebagai Cu: **1**" mg/m³
  - IPB table no. 25: "Lead 7439-92-1, Lead dalam Darah, [sampling] dapat dilakukan kapan saja, **30 µg/100 ml**"
  - Bromine NAB is 0.1 ppm (STEL 0.2)
  - Source: [Pedoman Permenaker 5/2018 (ITS mirror)](https://www.its.ac.id/burb/wp-content/uploads/sites/106/2023/07/Pedoman-Permenaker-No.5-Th.-2018-13072018-ttg-penerapan-K3-lingkungan-kerja.pdf)
- **OSHA 29 CFR 1910.1025:**
  - PEL 50 µg/m³ (TWA), set in 1978
  - Action level 30 µg/m³ TWA; above it, biological monitoring and medical surveillance apply for workers exposed more than 30 days/year
  - Blood lead tests at least every 6 months at the action level, and every 2 months when blood lead is at or above 40 µg/100 g
  - Medical removal continues until two consecutive results are ≤40 µg/100 g
  - Sources: [OSHA FR background](https://www.osha.gov/sites/default/largefiles/FED19930504.pdf); [OSHA 1910.1025 App C](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1025AppC); [eCFR via Cornell](https://www.law.cornell.edu/cfr/text/29/1910.1025)
- WHO/CDC reference: blood lead below 10 µg/dL is categorised low. CDC (1997) set 10 µg/dL as a threshold. — cited in an Indonesian review found via [search: Univ. Pahlawan journal](https://journal.universitaspahlawan.ac.id/index.php/jkt/article/download/45512/29145/160642)

### Inferences
- Cu particles of 1–5 µm are in the respirable range. Indonesia's Cu dust NAB (1 mg/m³) is 20× the Pb NAB, so **Pb drives ventilation design**.
- Proposed monitoring programme:
  - Quarterly personal air sampling (NIOSH 7300 / ICP)
  - Blood lead (PbB) every 6 months for exposed workers, more often if PbB exceeds 20 µg/dL
  - Internal action level of 20 µg/dL, aligned with the newer ACGIH BEI. The current ACGIH value was not verified here, so cite it as "newer international practice".
  - Removal/rotation if PbB exceeds 30 µg/dL (the Permenaker IPB)
- PCB dust is also a glass-fibre and resin dust. Include the general particulate NAB in the K3 assessment.

### Gaps
- The official Lampiran text of BN 567/2018 could not be fetched (file over 10 MB). Values come from the Kemnaker guideline mirror and match the expected ACGIH-derived values.
- Neither the current ACGIH TLV and BEI for Pb (2016 revision) nor NIOSH REL values were verified in this session.
- The Permenaker NAB for glass-fibre dust ("fibrous glass") was seen in the table but its value was not extracted cleanly.

---

## Q6. Dust control engineering: LEV, enclosure, baghouse/HEPA, wet suppression, ATEX/dust explosion, PPE

### Takeaway
PCB crushing dust combines **combustible resin dust (St 1–2)** and **metal fines (Cu typically St 1)** with toxic Pb. The design must address both exposure (LEV → baghouse → HEPA polishing) and explosion (Kst-based venting/suppression, grounding, spark detection). Kst must be tested on the actual dust.

### Cited Findings
- Epoxy resin dust is listed at **Kst = 121 bar·m/s (St 1)**, MIE column value 8.0. Another study guide places epoxy resin in St 2 (201–300 bar·m/s). The sources conflict, and Kst depends on particle size, moisture and formulation. — [Industrial Clean Air Products](https://industrialcleanairproducts.com/kst-values-dust-explosion-severity/); [open-exam-prep NEBOSH guide](https://open-exam-prep.com/study-guides/nebosh-hse-process-safety/fire-explosion-emergency-response/dust-explosions-kst)
- Copper dust Kst is "often cited between **50–200 bar·m/s**" (low to moderate). This is a general range from a vendor knowledge base, which itself warns that specific testing is needed. — [iSystems KB](https://kb.isystemsweb.com/knowledge/what-is-the-kst-of-copper-dust)
- St classes: St 1 = 0–200, St 2 = 200–300, St 3 = >300 bar·m/s. Kst is measured in a 1 m³ vessel per VDI 3673 / ISO 6184-1. — [GESTIS-STAUB-EX (IFA/DGUV)](https://staubex.ifa.dguv.de/HTML-Dokumente/ERLT6E.HTM); [GESTIS manual](https://www.dguv.de/medien/ifa/en/gestis/expl/manual45e.pdf)

### Inferences
- Hierarchy of controls for the proposal:
  1. **Elimination/substitution**: process fine resin wet (wet tabling / wet classification) so new respirable dust is suppressed at source.
  2. **Engineering controls**:
     - Enclosed crushers, screens and conveyors held under negative pressure
     - LEV hoods at transfer points
     - Pulse-jet baghouse with PTFE-membrane filters, followed by a HEPA after-filter on the Pb line
     - Dust collector placed outdoors, with explosion vents (NFPA 68) or chemical suppression (NFPA 69), isolation valves, spark detection/extinguishing upstream, and grounding/bonding
     - Wet sweeping or HEPA vacuums only; no compressed-air blow-down
  3. **Administrative controls**: clean/dirty zoning, change rooms and showers, no eating in the area, PbB surveillance, job rotation.
  4. **PPE**: half/full-face respirators with **P3 (EN 143) or N100/P100** filters, disposable coveralls, gloves.
- NFPA 652/660 is not mandatory in Indonesia. The team can cite it as international good practice alongside Permenaker 5/2018.

### Gaps
- No measured Kst, MIE or MEC data for PCB crushing dust (resin + glass + Cu) were found. Recommend testing (20-L sphere) as part of the plan.
- No Indonesian regulation specific to combustible dust (ATEX-equivalent) was identified.

---

## Q7. Valorization of PCB non-metallic fraction (glass fibre + brominated epoxy): concrete/mortar, polymer composites, asphalt, pyrolysis, cement-kiln co-processing (Indonesia)

### Takeaway
Best-documented low-tech outlets:
1. **Fine aggregate replacement in concrete/paving blocks at ≤10%**. Strength drops with higher replacement.
2. **Filler in PP composites at about 30 wt%**. This can *increase* flexural strength by up to about 88%.
3. **Cement-kiln co-processing** through SBI's Nathabumi/GreenZone (Narogong), which holds a B3 utilisation permit.

Pyrolysis can recover glass fibre and oil, but brings Br/HBr and PBDD/F risks.

### Cited Findings
- NMF makes up about **70% of PCB weight**, and its recycling is among the hardest steps. — [Marques et al. 2013, SpringerPlus 2:521 (via search)](https://springerplus.springeropen.com/track/pdf/10.1186/2193-1801-2-521)
- **Hadi et al. (2015)**, *J. Hazard. Mater.* 283:234–243 (DOI 10.1016/j.jhazmat.2014.09.032). Physical separation of metal and non-metal fractions is the most promising environmentally benign route. NMF has been largely neglected relative to metals. — [HBKU](https://elmi.hbku.edu.qa/en/publications/waste-printed-circuit-board-recycling-techniques-and-product-util/)
- Companion paper: Hadi et al. (2015), *Waste Management* 35:236–246, on NMF as modifier/filler and as precursor (e.g. adsorbents, activated carbon). — [HBKU](https://elmi.hbku.edu.qa/en/publications/toward-environmentally-benign-utilization-of-nonmetallic-fraction/)
- **Concrete:**
  - Pianchaiyaphum et al. (2021) used NMPCB residue *from a copper recovery process* as sand replacement at 0–20% in interlocking concrete blocks. They recommend **≤10%** as the environmentally acceptable and practical limit. — [search summary; Najah repository](https://repository.najah.edu/bitstreams/cede0eca-faf9-476c-9ac2-f068ef767d1e/download)
  - A review reports that compressive, flexural and split-tensile strength, UPV and rebound number all decrease as NMPCB replacement increases. Most studies used low-strength concrete. — [Springer Discover 2024](https://link.springer.com/article/10.1007/s44290-024-00154-z); [PMC7828242](https://pmc.ncbi.nlm.nih.gov/articles/PMC7828242)
  - Using PCB dust as a *cement* replacement in self-compacting concrete reduces workability and compressive strength. — [De Gruyter, Sci. Eng. Compos. Mater. 2022](https://www.degruyterbrill.com/document/doi/10.1515/secm-2022-0193/html?lang=de)
- **PP composites:**
  - Zheng et al. (2009): optimum NMF loading **30 wt%**. Maximum gains: tensile strength +28.4%, tensile modulus +62.9%, **flexural strength +87.8%**, flexural modulus +133%. — [QxMD/J. Hazard. Mater. abstract](https://read.qxmd.com/read/18691811/the-reuse-of-nonmetals-recycled-from-waste-printed-circuit-boards-as-reinforcing-fillers-in-the-polypropylene-composites)
  - Jiang et al. (2024, JOM): flexural strength rose from 33.0 MPa (pure PP) to 54.95 MPa at 15 wt% treated NMF. — [Springer JOM](https://link.springer.com/article/10.1007/s11837-024-06574-7)
  - Wu et al. (2021): at PP:NMF = 100:75 with KH-550 silane coating, flexural strength rose 16.6%, tensile 23.2%, impact 23.6%. — [PMC8472529](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8472529/)
- **Pyrolysis / thermal routes:**
  - TBBPA pyrolysis and combustion at 650/850 °C produced HBr and brominated hydrocarbons, which increase with temperature and O2. PBDD/F were at **ppm levels** (Ortuño et al. 2014). — [Kyoto Univ. repository / J. Hazard. Mater.](https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/269547/1/j.jhazmat.2020.124972.pdf); [GDUT paper](https://iehpc.gdut.edu.cn/papers/1/2022/2022-11/Xiang-Ge.pdf)
  - Emissions of TBBPA and its transformation products from heated board scrap peaked at **300 °C**. About **50% of BFR bromine** is emitted as HBr. Adding Cu2O trapped up to **86% of Br** in the residue at 600 °C. — [RSC Advances 2023](https://pubs.rsc.org/en/content/articlehtml/2023/ra/d2ra08223c)
  - Brominated phenols and benzenes are direct precursors of PBDD/F. Open burning (low O2, variable temperature) favours PBDD/F formation. — [RSC Advances 2023](https://pubs.rsc.org/en/content/articlehtml/2023/ra/d2ra08223c)
- **Cement kiln co-processing (Indonesia):**
  - PT Solusi Bangun Indonesia (SBI, formerly Holcim Indonesia, now under SIG) runs waste pre-processing through its **Nathabumi** unit, including the **GreenZone** facility at Narogong. It is described as Southeast Asia's largest integrated waste pre-processing facility.
  - B3 waste is used as alternative fuel and raw material in kilns at up to about 1,500 °C.
  - Narogong holds a B3 waste utilisation permit under **KepMen LH No. 478/2015**.
  - Sources: [SBI Circular Economy](https://solusibangunindonesia.com/en/sustainability/circular-economy/); [Industry.co.id](https://www.industry.co.id/read/103157/kedutaan-besar-jepang-puji-pengolahan-limbah-sbi-di-pabrik-narogong-jawa-barat); [Kompas 2023](https://lestari.kompas.com/read/2023/09/19/060000886/sbi-ikut-pulihkan-lahan-tercemar-limbah-b3-di-indonesia); [Bisnis 2022](https://ekonomi.bisnis.com/read/20220228/257/1505494/produsen-dynamix-smcb-semen-indonesia-smgr-pamer-teknologi-pengolahan-limbah-ke-pemerintah-jepang); [PROPER best practice, cement sector](https://proper.menlhk.go.id/propercms/uploads/magazine/docs/inovasi/magazineBest_Practices_Sektor_Semen_PROPER_2023-2024.pdf)
  - Co-processing guidance: the GIZ/LafargeHolcim/FHNW Guidelines (2019/2020 update of GTZ-Holcim 2006) require that emissions not exceed those without co-processing, that alternative fuels be fed to high-temperature zones, and that inputs be quality-controlled (input limits apply). — [Holcim guidelines PDF](https://www.holcim.com/sites/holcim/files/images/guidelines_pre-coprocem_2019_web.pdf); [Geocycle GIZ summary](https://www.geocycle.com/sites/geocycle/files/2023-04/lh-giz-2021-en-summary-pre-coprocessing-dp_1.pdf)

### Inferences
- Residue routes:
  - **Coarse resin** (67 t/month, 0.17% Cu): Cu is negligible, so it is the best candidate for concrete/paving-block sand replacement (≤10%) or PP-composite filler, after leaching tests support an exclusion or utilisation permit.
  - **Fine resin**: must be Cu-stripped first. The residual tailings can then go to co-processing.
- Kiln co-processing turns a disposal cost into a lower gate fee. Glass fibre (SiO2, CaO, Al2O3) contributes raw-meal oxides, and epoxy contributes calorific value.
  - Halogen (Br/Cl) input limits will cap the feed rate. This is the main technical constraint, and the reason to blend rather than co-fire neat.
- Pyrolysis is technically attractive (oil plus recoverable glass fibre), but at REMIND's scale it adds HBr scrubbing and dioxin monitoring obligations. Rank it lower than physical reuse and co-processing.
- Message for the proposal: **avoid open burning or uncontrolled thermal treatment of the resin**, because PBDD/F risk is documented.

### Gaps
- No market price was found for NMF as filler or for co-processing gate fees in Indonesia. Ask REMIND or SBI-Nathabumi for a quote.
- Kiln Cl/Br input limits (often quoted as about 0.5–1% Cl in AFR) were not verified from the GIZ/Holcim text.
- Asphalt modifier results (replacement %, Marshall stability) were not retrieved.
- Pyrolysis yields (oil/gas/solid %) for PCB NMF were not retrieved with citation. The PMC review (PMC3930799) was blocked by a CAPTCHA.
- No measured Br/TBBPA content of REMIND's resin streams is available. Analysis (XRF for Br; TCLP for Pb) is needed.
