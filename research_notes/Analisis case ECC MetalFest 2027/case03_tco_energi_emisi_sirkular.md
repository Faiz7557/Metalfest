# Case 03: TCO, Grinding Energy, Carbon Footprint and Closed-Loop Recycling of Grinding Balls (Alloy Steel vs HCCI) for Cement Ball Mills

Scope: inputs and formulas for a transparent spreadsheet calculator. Case data (given): two-compartment closed-circuit tube mill 4.2 × 13.5 m, 150 t/h clinker, Wi 14.5 kWh/t, Blaine 3,400–3,600 cm²/g; charge C1 65 t (Ø90/80/70), C2 135 t (Ø50–25). Type A forged steel 68 g/t, breakage <0.8%; HCCI 32 g/t, breakage 3.5–5.0% in C1. Prices: new alloy ball US$1,150/t, HCCI US$1,550/t, electricity US$0.085/kWh, spent-ball scrap US$380/t; EAF EF 0.68 t CO2e/t.

Status note: web research was capped at about 17 tool calls. Several items had to be marked as gaps or assumptions, and some sources returned only secondary summaries. Every number taken from the case is labeled "(case)". Numbers I calculated are labeled "(calc)".

---

## Q1. Mill operating hours, specific energy at Blaine 3,400–3,600, the Bond equation, and mill power for a 4.2 × 13.5 m mill

### Takeaway
A closed-circuit ball mill making OPC at about 3,500 Blaine typically uses 28–40 kWh/t of cement for the whole grinding section. A Bond calculation using the case's Wi of 14.5 gives about 25 kWh/t (raw) and about 39 kWh/t after the fine-grinding and dry-grinding correction factors. A charge-based (Rowland) power estimate for this mill comes out at only about 2.8–3.6 MW, or 19–24 kWh/t at 150 t/h. The 150 t/h throughput is therefore at the optimistic end for one 4.2 × 13.5 m mill.

### Cited Findings
- A grindability chart for OPC shows about 27–32 kWh/t at 3,000 cm²/g and 39–47 kWh/t at 4,000 cm²/g. A closed-circuit OPC ball mill at 3,200 cm²/g used about 34 kWh/t (plant total). The cement mill is usually the largest single electricity consumer at about 25–40 kWh/t, depending on fineness. — [FICEM / Christian Pfeiffer 2017 slide deck (Scribd)](https://es.scribd.com/document/406582909/FICEM-Christian-Pfeiffer-2017)
- A worked example gives about 39.2 kWh/t for closed-circuit milling at 370 m²/kg (3,700 cm²/g) versus about 44.9 kWh/t in open circuit, roughly 14% in favour of closed circuit. This is a theoretical calculation. — [Cement Technology Notes, Ch. 6 (Scribd)](https://www.scribd.com/doc/238531585/Cement-Chapter-6)
- A vendor benchmark gives 28–34 kWh/t for OPC at 3,300–3,800 Blaine in a closed-circuit ball mill, with older circuits at 38–42 kWh/t. This is a commercial source. — [Oxmaint, cement grinding SPC optimization](https://oxmaint.com/industries/cement-plant/cement-grinding-specific-power-consumption-optimization)
- Closed-circuit grinding becomes preferable above about 3,000 cm²/g Blaine. — [Cement Mill Notebook (Scribd)](https://www.scribd.com/doc/294650249/Cement-Mill-Notebook)

### Inferences
Formulas for the spreadsheet:
- **Bond:** `W = 10·Wi·(1/√P80 − 1/√F80)` in kWh/t, with P80 and F80 in µm. Assume clinker F80 ≈ 15,000 µm. Blaine 3,500 cm²/g corresponds to roughly P80 ≈ 30 µm; this mapping is an assumption, since a Blaine-to-PSD relationship depends on the particle size distribution, so make it an input. Then W = 145 × (0.1826 − 0.0082) = **25.3 kWh/t** (calc).
  - Rowland correction factors: fine grinding `EF5 = (P80 + 10.3)/(1.145·P80)` = 1.17, and dry grinding EF1 = 1.3. Result: **≈ 38.6 kWh/t** (calc). This sits at the top of the 28–40 band, so use the result as a cross-check, not as the base value.
- **Mill power (Bond/Rowland, per tonne of balls):** `kWb = 4.879·D^0.3·(3.2 − 3·Vp)·Cs·(1 − 0.1/2^(9 − 10·Cs)) + Ss`, with D = inside-liner diameter in m. Inputs: D ≈ 4.08 m; effective L ≈ 13.0 m, giving V ≈ 170 m³; charge 200 t / 4.6 t/m³ gives Vp ≈ 0.256; Cs = 0.75. Result: kWb ≈ 13.1 kW/t. Applying ×1.08 for dry grinding and multiplying by 200 t gives **≈ 2.8 MW at the pinion** (calc). Plants of this size typically install motors of about 3.5–3.8 MW (gap: no source fetched). For the default, use 3.4–3.6 MW absorbed.
- **Specific energy at the mill motor:** `SEC_mill = P_mill / throughput` ≈ 3,600/150 = **24 kWh/t** (calc). The separator, fans and auxiliaries add about 4–8 kWh/t, which gives roughly 28–32 kWh/t for the section. Both figures are consistent with the cited bands.
- **Hours:** use 7,500 h/yr as the default, with a 7,000–8,000 sensitivity range. Annual clinker ground = 150 × 7,500 = **1.125 Mt/yr** (calc).
- **Inconsistency in the case:** the case says a "3 Mt/yr plant saves 30 t/yr per mill per −10 g/t". The arithmetic works: 10 g/t × 3 Mt = 30 t. But one 150 t/h mill can grind at most 150 × 8,760 = 1.31 Mt/yr. A 3 Mt/yr plant therefore needs about 2–3 such mills, so the 30 t is **per plant, not per mill**. Also check whether the claim is per tonne of cement or per tonne of clinker.

### Gaps
- I found no peer-reviewed source for typical cement mill operating hours. 7,000–8,000 h is industry convention (unsourced here), and Indonesia's 56.5% capacity utilisation (Q7) suggests real running hours could be lower.
- I found no fetched source for the installed motor power of a 4.2 × 13.5 m cement mill. Hogg–Fuerstenau was not computed.
- I could not source a verified Blaine-to-P80 conversion.

---

## Q2. How ball shape, sphericity loss and breakage affect efficiency and kWh/t, and how to monetise breakage

### Takeaway
Hard quantitative evidence that a "shape loss → X% kWh/t" relationship exists in cement mills is weak. Academic work finds at most about 9% difference in breakage rate between media shapes, and worn balls make up 15–40% of an industrial charge. Vendor claims of 4–8% gains are unverified. For the model, use a **1–3% energy-saving band**, labelled as an assumption, and run sensitivity on it. Broken HCCI fragments are a documented cause of intermediate-diaphragm blockage. They are best monetised as downtime plus extra consumption.

### Cited Findings
- Worn balls make up roughly 15–40% of an industrial charge. The largest difference in breakage rate between media shapes was about 9% for a charge of purely one shape. The author doubted that removing worn balls is worthwhile. — [Dissertation on media shape vs. breakage (core.ac.uk)](https://core.ac.uk/download/39664166.pdf)
- A review paper reports one grinding-media optimisation that achieved a 30% gain in grinding efficiency with lower energy use. The gain is not attributed to ball shape. — [Preprints.org 202304.0811](https://www.preprints.org/manuscript/202304.0811)
- A vendor (VIRINA "Nano Steel") claims its balls keep their roundness as they wear, an 8.5% output gain, and 42.37 vs 44.23 kWh/t, about 4.2% lower. This is a marketing claim; the page I fetched no longer showed the data, so this figure comes from the search snippet only. — [World Cement 2016](https://www.worldcement.com/special-reports/05082016/VIRINA-Steels-Nano-Steel-52/)
- A cement mill inspection procedure says to check for broken balls to avoid blocking the intermediate diaphragm. It notes that build-up of uncrushed particles blocks the outlet diaphragm and reduces efficiency and throughput. — [Ball Mill Inspection (Scribd)](https://www.scribd.com/document/236030478/Ball-Mill-Inspection)
- High-chromium white cast iron has major problems with breaking and spalling, and its impact resistance depends strongly on heat treatment. — [US Bureau of Mines summary (CDC stacks)](https://stacks.cdc.gov/view/cdc/10564/cdc_10564_DS1.pdf)
- Inspection criteria are round, undeformed balls of suitable size and a clean charge. Compartment 1 slot widths are typically 6–8 mm. — [Mill training slides (Scribd)](https://www.scribd.com/presentation/689379616/03mill-Slides)
- One forum expert estimates "no major difference in grinding efficiency at equal ball sizes" between chrome and steel balls. — [911Metallurgist forum](https://redesign.911metallurgist.com/grinding/chrome-balls-vs-steel-balls)

### Inferences
- **Energy lever:** `ΔE (MWh/yr) = SEC × s × T/1000`, where s = saving fraction (default 0.01–0.03) and T = t/yr. `ΔCost = ΔE × 1000 × 0.085`.
- **Breakage as extra consumption:** `g/t_break = (b × M_C1)/T`, where b = annual breakage fraction of C1 charge mass (assume the case's 3.5–5.0% is per year by mass; this interpretation is an assumption) and M_C1 = 65 t. At b = 5%: 3.25 t/yr ÷ 1.125 Mt = **+2.9 g/t** (calc). Effective HCCI consumption is then about 35 g/t.
- **Downtime from diaphragm blockage:** `C_down = N_stops × h_stop × (C_fixed/h + C_labour/h + LostMargin/h × f_lost)`. Indonesian cement plants run at about 56% utilisation (Q7), so f_lost (the share of lost grinding hours that become lost sales) is low. Downtime costs mostly labour and fixed costs, unless the mill is the plant bottleneck.
- **Efficiency penalty from fragments in C1:** fragments act as undersized, non-spherical media. Model this as an extra 0.5–1% of SEC (assumption) on top of the breakage mass.

### Gaps
- I found no peer-reviewed cement-mill study with measured kWh/t before and after reclassifying the charge or removing worn or broken balls.
- I found no quantified downtime frequency or hours attributable to HCCI fragments.

---

## Q3. TCO framework and published comparisons of forged steel vs HCCI vs Cr-alloyed forged balls

### Takeaway
No public source gave a cost-per-tonne comparison between media types for cement mills. Sources conflict even on the ranking: one vendor ranks high-Cr as "high cost/t", another says cast media "can be higher" because it is consumed faster, and a plant reports that the HCCI price premium cancelled out its wear advantage. A first-principles TCO formula fed by the case data is the defensible approach.

### Cited Findings
- A vendor table rates super high-Cr cast balls as "High" cost per tonne, low-Cr cast as "Medium" and forged steel as "Low–Medium". High-Cr is positioned for abrasive duty, cement and SAG. The same vendor stresses TCO over purchase price. — [cementl.com, ball mill grinding media](https://www.cementl.com/ball-mill-grinding-media)
- A plant (forum) reports that high-Cr balls wore better than forged steel, but the price gap erased the benefit, so the plant stayed with forged steel. — [911Metallurgist forum](https://redesign.911metallurgist.com/grinding/chrome-balls-vs-steel-balls)
- In cement practice, chrome-containing balls cost more but last much longer, and most plants use hard media for clinker. — [CemNet forum](https://www.cemnet.com/Forum/thread/107737?page=6)
- A grinding forum argues that the right target is grinding cost per tonne, not media price alone. — [Bulk-online](https://www.bulk-online.com/en/node/72404)
- A forged-ball supplier says cost per tonne of material ground is often lower for forged balls over their service life. This contradicts the cementl.com ranking in part. — [cdchengda.com (vendor)](https://www.cdchengda.com/news/durable-milling-ballssteel-grinding-balls-manufacturer.html)

### Inferences
**TCO per tonne of clinker (US$/t):**
```
TCO = C_media + C_energy + C_down + C_handling − C_scrap
C_media    = g_eff/1e6 × Price            (g_eff = g/t wear + g/t breakage)
C_energy   = SEC_i × 0.085                (SEC_i = SEC_base × (1 − s_i))
C_down     = (N_stops × h × cost_per_h)/T
C_handling = (sorting / recharging labour + charge make-up)/T
C_scrap    = r_rec × g_eff/1e6 × 380      (r_rec = recoverable fraction, see Q6)
```
Results at T = 1.125 Mt (calc):

| Item | Type A (68 g/t) | HCCI (32 g/t) | New alloy (target) |
|---|---|---|---|
| Media cost, US$/t clinker | 68 × 1.15/1000 = **0.0782** (case does not give Type A's price; used 1,150) | 32 × 1.55/1000 = **0.0496** (≈ 0.054 with +2.9 g/t breakage) | g × 0.00115 |
| Balls per year | 76.5 t, US$88.0k | 36.0 t, US$55.8k (≈ 39 t, US$60.3k with breakage) | – |

- **Break-even for the new alloy ball on media cost against HCCI:** 32 × 1.55/1.15 = **43.1 g/t** (calc). With HCCI breakage included (35 g/t): ≈ 47 g/t.
- To beat HCCI on media cost alone, the new ball needs about a 37% reduction from Type A (68 → 43). The energy credit (Q8) can make up the gap: 1% of 24 kWh/t = 0.24 kWh/t, worth **US$0.020/t**, equivalent to about 18 g/t of ball at US$1,150/t.

### Gaps
- I found no published Magotteaux, Molycop or ME Elecmetal case study for cement mills with g/t and US$/t figures within the call budget.
- The case does not give a separate purchase price for the existing Type A ball.

---

## Q4. Cradle-to-gate emission factors for EAF steel, forging and heat treatment, and HCCI; the Krakatau Steel discrepancy

### Takeaway
The case's 0.68 t CO2e/t matches worldsteel's global **scrap-EAF** average (0.70 t CO2/t in 2023). It does not match the DRI-EAF route (1.43 global). Krakatau Steel's own internal study puts DR-EAF at 0.51 t CO2/t slab, a value that looks low and probably excludes some scope. HCCI carries a much heavier footprint because of ferrochrome. A bottom-up estimate gives about 2–4 t CO2e/t ball, but this is an estimate, not a sourced value.

### Cited Findings
- worldsteel 2023 CO2 intensity: BF-BOF 2.32, scrap-EAF 0.70, DRI-EAF 1.43 t CO2/t crude steel. DRI-EAF is estimated because DRI production data are not collected globally. The 2025 report switches to a GHG basis: BF-BOF 2.33, scrap-EAF 0.69. — [worldsteel Sustainability Indicators 2024](https://worldsteel.org/steel-topics/sustainability/sustainability-indicators-2024-report); [worldsteel 2025](https://worldsteel.org/wp-content/uploads/Sustainability-Indicators-2025.pdf)
- A Krakatau Steel internal study (2021), presented at SEAISI, gives about 2.29 t CO2/t slab for BF-BOF and about 0.51 t CO2/t slab for DR-EAF. — [SEAISI agenda document](https://seaisi.org/storage/event_agendas/KpFWoU5Geg5UYFGJw4QbcdZoznAvrhPtydGy8RMf.pdf)
- Krakatau Steel 2023 Scope 1 emissions were 182,500 t CO2e per a third-party tracker, which notes limited disclosure. No per-tonne intensity was found. — [Tracenable](https://tracenable.com/company/krakatau-steel-persero/ghg-emissions)
- Indonesia's steel-sector intensity is about 1.6 t CO2/t (Climate Catalyst, via Eco-Business). — [Eco-Business](https://www.eco-business.com/news/indonesias-steel-boom-risks-emissions-spike)
- Krakatau Steel's roadmap to 2050 includes reactivating its DRI-EAF facilities. — [BCA Sekuritas](https://bcasekuritas.co.id/en/latest-news/news/coo-krakatau-steel-energi-bersih-terjangkau-kunci-transisi-baja-hijau)
- High-carbon ferrochrome, cradle-to-gate: **1.8–5.5 t CO2e/t FeCr**, depending on the furnace route. Closed furnaces with preheating cut this by 23%, and 60% prereduction cuts it by 18%. — [JOM 2023, s11837-023-05707-8](https://link.springer.com/article/10.1007/s11837-023-05707-8)
- A mining LCA used the ecoinvent low-alloy steel factor of **2.123 kg CO2e/kg** as a proxy for CrMo balls and liners. The ecoinvent boundary ends at cast steel, so forming the balls must be added. — [Monteleone et al., SCP (Sant'Anna)](https://iris.santannapisa.it/retrieve/03f012b2-74cf-464a-8540-a4a816fcb762/Articolo%20Monteleone%20et%20alii%20SCP.pdf)
- Molycop (Shelley) says there is "no single typical" footprint for cast media. It names ferrochrome, the electricity source and melting technology as the drivers, and says the mill's use-phase electricity often dominates total emissions. No numbers are given. — [Molycop](https://www.molycop.com/information-hub/news/understanding-the-carbon-footprint-of-grinding-media); [Hodges & Shelley 2025, OneMine (paywalled)](https://onemine.org/documents/the-carbon-footprint-of-grinding-media)

### Inferences
- **Cradle-to-gate EF for the forged alloy ball:**
  `EF_ball = EF_EAF/Y_rolling + EF_forge + EF_HT + EF_alloy`
  - EF_EAF = 0.68 (case).
  - Y = yield from billet to ball, about 0.95–0.98, including scale loss (Q6).
  - EF_forge + EF_HT: assume 0.08–0.20 t CO2e/t. This assumes gas reheating at about 1.2–1.5 GJ/t plus induction or quench-temper electricity at about 100–200 kWh/t × 0.87. **Unsourced assumption; flag it in the spreadsheet.**
  - EF_alloy: Cr/Mo additions at about 1% are small, roughly +0.02–0.05.
  - Default: **≈ 0.83 t CO2e/t ball**, range 0.75–0.95.
- **HCCI:** `EF ≈ x_FeCr × EF_FeCr + (1 − x_FeCr) × EF_scrap-melt + EF_casting/HT ÷ casting yield`. At 12–28% Cr and about 60–65% Cr in HC-FeCr, x_FeCr ≈ 0.2–0.4. This gives **≈ 2–4 t CO2e/t** (back-of-envelope; casting yield 0.6–0.8 inflates it). Treat it as a range, not a point value.
- **Discrepancy to flag in the report:** the case's 0.68 = scrap-EAF. If Produsen Baja X makes balls from a DRI-heavy charge, the realistic EF is 1.4–2.0 (worldsteel DRI-EAF 1.43; Indonesian coal-heavy grid). The figure of "~2 t CO2/t for Krakatau Steel DRI-EAF" suggested in the brief **was not confirmed** by a source. Krakatau Steel's own figure is 0.51, probably Scope 1 only. Present a sensitivity of 0.68 / 1.43 / 2.0.

### Gaps
- I found no sourced kWh/t or GJ/t for ball forging plus quench-tempering, and no worldsteel LCI value for the hot-rolled bar step within budget.
- I found no published LCA giving t CO2e/t specifically for HCCI grinding balls (Hodges & Shelley 2025 is paywalled).

---

## Q5. Indonesian grid emission factor (Jawa-Madura-Bali)

### Takeaway
The most recent official factor found is **0.87 t CO2/MWh** for the JAMALI combined margin (2019 data). It was set by Kepmen ESDM 163.K/HK.02/MEM.S/2021, with OM ≈ 0.80, BM ≈ 0.94 and 50:50 weighting. I found no published 2023–2024 update.

### Cited Findings
- JAMALI is 0.87 t CO2/MWh (2019 data, posted September 2021), per the Directorate General of Electricity under Kepmen 163.K/HK.02/MEM.S/2021, with OM 0.80, BM 0.94 and a 50:50 combined margin. This is a secondary source. — [Textile School grid EF table](https://www.textileschool.com/42393/grid-emission-factor-by-country/)
- An academic paper uses 0.87 t CO2/MWh for JAMALI, attributed to the Ministry of Energy and Mineral Resources (ESDM). — [JETS ITB, railway emissions in Java](https://jets.itb.ac.id/jets/article/download/564/248/8753)
- The JCM (Japan–Indonesia) methodology lists JAMALI at 0.84 t CO2/MWh (2014 vintage). — [JCM ID PM020 add. info](https://www.jcm.go.jp/jc/wp-content/uploads/sites/3/JCM_ID_PM020_ADD1.pdf)
- ESDM's IGRK guidance defines EFgrid in t CO2/MWh and requires each interconnected system to use its own combined margin. — [Pedoman Penghitungan IGRK Ketenagalistrikan 2019](https://apple-gatrik.esdm.go.id/public/pdf/Pedoman_Penghitungan_dan_Inventarisasi_GRK_Sub_Bidang_Ketenagalistrikan%20_Revisi_Jan_2019.pdf)

### Inferences
- `ΔCO2 (Scope 2 of the cement plant) = ΔE (MWh) × 0.87`. A combined margin suits avoided-emission claims. For a location-based Scope 2 inventory, the GHG Protocol strictly calls for the average grid EF; note the difference and use 0.87 for both for simplicity.
- Sensitivity: 0.80 (OM) to 0.94 (BM).

### Gaps
- I could not retrieve an official 2022–2024 JAMALI factor from gatrik.esdm.go.id.

---

## Q6. Closed-loop take-back into the EAF: tramp elements, blending limits and scale loss

### Takeaway
For forged alloy balls (Cr ≤ ~1%, Mo ≤ ~0.3%, low Cu), returning them to the EAF is chemically easy. At the scale of one cement plant (tens of tonnes per year against an EAF output of millions of tonnes), the blend ratio is negligible. HCCI (12–28% Cr) is the real problem: it can only be blended at below about 1% unless it is diverted to stainless or alloy grades. A key modelling point: most of the "g/t consumption" is worn into the cement and **cannot be recovered**. Only rejects, undersized balls and broken pieces come back as scrap.

### Cited Findings
- Reported maximum residuals in EAF rebar: **Cu 0.48, Ni 0.08, Cr 0.24, Mo 0.06, Sn 0.08 wt%**. These are typical levels from a review table, not a specification. — [Total Materia, Residual Elements in Steel](https://www.totalmateria.com/articles/residual-elements-in-steel)
- Daehn, Cabrera Serrenho and Allwood (2017): rebar has a nominal tolerance of **0.4 wt% Cu**. Flat products needing excellent formability and surface quality have the strictest limits (exact figure not retrieved). Copper causes surface hot shortness. — [Daehn et al. 2017, ES&T (PubMed 28445647)](https://pubmed.ncbi.nlm.nih.gov/28445647/); [Cambridge news](https://www.eng.cam.ac.uk/news/future-global-steel-recycling)
- Tramp elements (Cu, Sn, Ni, Cr, Mo) stay in the melt and cannot be removed. An ASTM work item proposes raising the Cu limit on carbon scrap grades from 0.20% to 0.25%. — [ASTM WK9715](https://www.astm.org/workitem-wk9715)
- Rebar is "not so critical" for tramp elements, while automotive panels need strict control. Dilution with DRI or pig iron is the usual control. — [SteelOnTheNet, metallics residual levels](https://steelonthenet.com/kb/metallics-residual-levels.html); [Midrex, diluent effect of DRI](https://www.midrex.com/tech-article/diluent-effect-of-dri-steelmaking-superpower/)
- Accumulation modelling projects tramp levels (Cu, Ni, Mo, Sn) rising by 0.3–0.4% across recycling scenarios. — [Springer JSM 2025, s40831-025-01397-5](https://link.springer.com/article/10.1007/s40831-025-01397-5)
- Scale loss in fuel-fired reheating is about **0.5–1% of charged weight** (patent), or a 0.7–1% loss on ignition, worth US$7–10M/yr for a 2.5 Mt/yr furnace. Induction reheating vendors claim scale reductions of up to 1.5% of billet weight (marketing). One forum anecdote reports 6% at 1,230 °C. — [US patent 10527406](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10527406); [Inductotherm](https://inductothermgroup.com/upgrade-your-rolling-mill/); [Eng-Tips](https://www.eng-tips.com/viewthread.cfm?qid=518406)
- Most scale grows in the heating zone. Scale also cut heat flux by 7.6%. — [Purdue thesis, induction vs combustion reheat](https://hammer.purdue.edu/articles/thesis/NUMERICAL_SIMULATION_OF_INDUCTION_AND_COMBUSTION_BASED_REHEAT_FURNACES/26524072)

### Inferences
- **Blending mass balance** for each element i:
  `c_mix = (1 − x)·c_base + x·η_i·c_ball ≤ L_i` → `x_max,i = (L_i − c_base)/(η_i·c_ball − c_base)`; binding x = min over i.
  - η_i is the recovery to steel: about 1.0 for Cu, Ni, Mo and Sn (they do not oxidise). For Cr it is lower because of slag oxidation; assume 0.6–0.8 (unsourced).
  - Example for rebar Cr: L = 0.24, c_base = 0.10.
    - Forged alloy ball (Cr 1.0%, η 0.8): x_max = 0.14/0.70 = **20%** (calc).
    - HCCI (Cr 25%, η 0.8): x_max = 0.14/19.9 = **0.7%** (calc).
  - Deep-drawing or low-C sheet: treat it as closed to HCCI and set the ball-scrap share to about 0.
- **Recoverable scrap:** `S_rec = r_rec × M_purchased` (plus end-of-life charge). Wear loss leaves as Fe in the cement. The recoverable fraction r_rec is only rejects and undersized balls, about 5–15% of purchases (assumption). Example: Type A 76.5 t/yr × 10% ≈ 7.7 t × US$380 = **US$2.9k/yr**, which is negligible in the TCO.
- **Scale loss in the TCO and carbon calculations:** `Yield_ball = (1 − scale)·(1 − crop/reject)`. Each 1% of scale on 76.5 t means about 0.77 t more steel and roughly 0.5 t CO2e. Mitigations: induction heating, a reduced-O2 atmosphere, shorter residence time, and charging the billet hot.
- **Logistics:** take-back via backhaul on the steel delivery trucks, with magnetic separation at mill reclassification. Separate HCCI from forged balls, because their Cr levels differ by 25× (spark test or handheld XRF).

### Gaps
- I did not retrieve the exact Cu, Sn or Cu+10Sn limits for deep-drawing or SBQ grades (the Daehn SI was blocked, 403).
- I found no source for η_Cr in the EAF, or for the typical recoverable fraction of spent balls from cement mills.

---

## Q7. Indonesian market context

### Takeaway
Indonesia has about 120 Mt/yr of cement capacity against about 65 Mt of domestic sales (2024 utilisation 56.5%). A derived national demand of roughly **2,500–5,000 t/yr of grinding balls** for cement follows from this. Grinding balls are a small, niche product next to an EAF's output.

### Cited Findings
- 2024: installed capacity 119.9 Mt/yr; domestic sales 64.887 Mt (−0.9% YoY from 65.501 Mt in 2023); ASI utilisation 56.5% (55.8% in 2023), against about 65% before the pandemic. — [CemNet 2025](https://cemnet.com/News/story/178507/indonesia-cement-demand-fell-production-slowed-in-2024.html); [Jakarta Post 2025](https://www.thejakartapost.com/business/2025/02/03/cement-industry-demands-tighter-moratorium-on-new-factories)
- Another ASI-sourced figure: 77 Mt total sales in 2024 including exports, at 65% utilisation. Capacity is also cited as 119.1 Mt or 122 Mt in other statements. — [PwC Indonesia infrastructure news, Feb 2025](https://www.pwc.com/id/en/media-centre/infrastructure-news/february-2025/cement-industry-targets-growth-through-exports-and-domestic-projects.html); [Global Cement](https://www.globalcement.com/news/itemlist/tag/Indonesia)

### Inferences
- National demand = cement output (65–77 Mt) × 40–70 g/t ≈ **2,600–5,400 t/yr**. This treats g/t of clinker as roughly g/t of cement, since some cement is ground in VRMs that use no balls. It is a derived estimate.
- Overcapacity means downtime has a low opportunity cost and plants are highly price-sensitive. Lead the value proposition with US$/t and energy, not with throughput.

### Gaps
- Not covered within budget: HS 7325.91 / 7326.11 import volumes, domestic producers (whether Molycop or ME Elecmetal operate in Indonesia), and how TKDN rules apply to grinding media. These need a BPS export/import or Trademap query.

---

## Q8. Sanity calculation: which lever dominates?

### Takeaway
On **cost**, cutting ball consumption (Type A 68 → ~45 g/t, saving about US$30k/yr) and a 1% energy saving (about US$23k/yr) are **of the same order**. On **carbon**, energy dominates by about 10×: 1% energy ≈ 235 t CO2/yr, against about 21 t CO2/yr from making fewer balls.

### Cited Findings
- Inputs: grid EF 0.87 t CO2/MWh — [Textile School / Kepmen 163.K/2021](https://www.textileschool.com/42393/grid-emission-factor-by-country/); SEC band — [FICEM/Christian Pfeiffer](https://es.scribd.com/document/406582909/FICEM-Christian-Pfeiffer-2017); EAF EF 0.68 (case) ≈ worldsteel scrap-EAF 0.70 — [worldsteel 2024](https://worldsteel.org/steel-topics/sustainability/sustainability-indicators-2024-report); Molycop notes that use-phase electricity often dominates media footprints — [Molycop](https://www.molycop.com/information-hub/news/understanding-the-carbon-footprint-of-grinding-media)

### Inferences
All figures below are calculated; T = 1.125 Mt/yr (7,500 h).

| Lever | Physical | US$/yr | t CO2e/yr |
|---|---|---|---|
| Type A balls (68 g/t) | 76.5 t | 88.0k | 63.5 (at 0.83 t/t) |
| HCCI balls (32 g/t) | 36.0 t | 55.8k | 72–144 (at 2–4 t/t) |
| New alloy at 45 g/t | 50.6 t | 58.2k | 42.0 |
| Δ new vs Type A | −25.9 t | **−29.8k** | **−21.5** |
| Energy saving 1% (SEC 24 kWh/t) | 270 MWh | **−23.0k** | **−235** |
| Energy saving 3% (SEC 24) | 810 MWh | −68.9k | −705 |
| Energy saving 1% / 3% (SEC 32) | 360 / 1,080 MWh | −30.6k / −91.8k | −313 / −940 |
| Scrap credit (10% recovered) | 7.7 t | +2.9k | small |

- Reading the table:
  - The carbon case rests on maintained sphericity and energy, not on the steel tonnage saved.
  - Against HCCI, the new alloy ball loses on media cost unless it reaches ≤ 43 g/t. It wins on carbon: about 42 vs 72–144 t, because of the ferrochrome burden. Any energy parity or advantage adds to that.
  - Breakage (+2.9 g/t) and downtime push the HCCI TCO up.
- Pitch: at a 3 Mt/yr plant (≈ 2.7 mills), multiply every row by about 2.7.

### Gaps
- All energy-saving percentages are assumptions; I found no verified source for the energy gain from maintaining ball shape in a cement mill. The forging/heat-treatment EF and the HCCI EF are estimates.
