# Case 01 (REMIND): Technology options for recovering liberated Cu from the coarse resin, fine resin and dust streams of a dry PCB crushing and separating plant

> Scope: why Cu escapes dry separators at each size and shape, which added units suit each stream, literature grade and recovery numbers, hydromet options for the dust, blending into the 85% Cu powder, and indicative capacities. Research done 30 Nov 2026. Several primary papers were paywalled (403). Where a number comes only from a search-engine snippet or a secondary citation, it is marked **[secondary]**.

---

## 0. Case-data consistency check (do this before any design)

### Takeaway
The case's own table accounts for about 40 t Cu/month: 34 t in the product, 5.86 t in fine resin and 0.11 t in coarse resin. That is equal to the feed (200 t × 20% = 40 t), which leaves no room for Cu in the dust. The measured loss is therefore about 6 t Cu/month, not the "~10 t / ~US$100k" in the narrative. The dust mass is not given, so the dust Cu cannot be quantified.

### Cited Findings
- No external source applies. These figures are arithmetic on the case table supplied by the coordinator.

### Inferences
- Cu balance: product 40 t × 85% = 34.0 t; fine resin 93 t × 6.3% = 5.86 t; coarse resin 67 t × 0.17% = 0.11 t; total = 39.97 t, against 40 t in the feed. The stream masses sum to 200 t without the dust, so either the dust is a sub-stream of one of the three (most likely the fine resin, or the baghouse catch counted inside it) or the 200 t / 20% figures are rounded.
- The "10 t Cu/month" claim can only hold if one of these is true: (a) the feed grade is about 22% rather than 20%; (b) the dust carries about 4 t Cu/month that is missing from the table; or (c) the narrative counts Cu in a different way (for example, gross Cu in non-product streams before some internal recycle). The team should state its assumption explicitly and build two scenarios: a base case of 6 t Cu/month at risk and an upside of 10 t. The narrative's figures imply about US$10,000/t Cu (US$100k / 10 t). At the same unit value, 6 t ≈ US$60k/month gross, before recovery losses and processing costs.
- Recoverable value is the Cu at risk × achievable recovery × payable fraction. The fine resin dominates, at about 98% of the measured Cu loss. The coarse resin (0.11 t/month, about US$1.1k/month at the implied price) is economically negligible.

### Gaps
- Dust mass, Cu assay of the dust, and whether the dust is inside or outside the 200 t balance. The team should either ask the organizers or assume it (for example, 1–3% of feed, typical for a baghouse catch; this percentage is an assumption, not sourced).

---

## 1. Dry separators in PCB lines and their effective particle-size windows

### Takeaway
Dry density and conductivity separators all lose efficiency sharply below about 0.5 mm. Corona-electrostatic separation works best at **0.6–1.2 mm** and becomes difficult below 0.6 mm because of particle aggregation. Air tables work in roughly the **2.8–0.25 mm** range. A dry line with no fines circuit will therefore push most of the liberated Cu below about 150 µm into the resin or fines streams, which is exactly the REMIND symptom.

### Cited Findings
- **Corona-electrostatic (roll type):** in industrial practice, particle sizes of 0.6–1.2 mm are the most feasible for separating crushed PCB. Aggregation works against separation of fine powders. Li et al., 2007, *J. Hazard. Mater.* "Optimization of key factors of the electrostatic separation for crushed PCB wastes using roll-type separator" — [ScienceDirect S0304389407014148](https://www.sciencedirect.com/science/article/abs/pii/S0304389407014148) **[secondary: the 0.6–1.2 mm and aggregation statements come from the abstract and search summary]**
- Duan et al. (2014) restate the same point: "effective corona electrostatic separation is difficult to achieve at a particle size of less than 0.6 mm", because fine particles are repelled, attracted or bunched together — [Duan et al., 2014, *Sci. World J.* 2014:843579, doi:10.1155/2014/843579](https://pmc.ncbi.nlm.nih.gov/articles/PMC4213985/)
- **Two-roll corona separator** (designed to reduce size sensitivity): compared with the single-roll separator, metal products rose 22% and middlings fell 59% at higher voltage — [Wu, Li & Xu, 2008, *J. Hazard. Mater.*, "Electrostatic separation for multi-size granule of crushed PCB waste using two-roll separator"](https://www.sciencedirect.com/science/article/abs/pii/S0304389408002355) **[secondary: abstract-level]**
- **Corona separation on finer fractions can still give a high Cu grade:** one study reports a conductive product of 80% Cu for the <0.3 mm class against 56% for >1.18 mm. Search attributed this to either [Minerals 2021, 11, 1213 (thermal pretreatment + physical separation)](https://doi.org/10.3390/min11111213) or [Materials 2022, 15, 1874 (gravity + electrostatic)](https://doi.org/10.3390/ma15051874). **[secondary: snippet; the exact paper was not confirmed]** These high grades come with low throughput and lower recovery for fines.
- **Air table:** it can effectively separate electronic scrap of 2.8–0.25 mm. For 1.2–0.5 mm material after cryogenic modification, the product reached 84.87% metal content at 94.64% recovery — [*J. Hazard. Mater.* 2016, "Liberation characteristics after cryogenic modification and air table separation of discarded PCBs"](https://pubmed.ncbi.nlm.nih.gov/26985873/); see also ["Separating discarded printed circuit boards by air table"](https://www.researchgate.net/publication/293721348_Separating_discarded_printed_circuit_boards_by_air_table) **[secondary: snippet-level numbers]**
- Zhang & Forssberg (1997) reported an air-table optimum of 72% Cu grade at 76% Cu recovery for the 1–0.6 mm mill fraction — [Zhang & Forssberg 1997, *Resour. Conserv. Recycl.*](https://www.sciencedirect.com/science/article/abs/pii/S0921344997000396) **[secondary: cited second-hand; primary not read]**
- **Wet water table (for contrast):** usually applied to 0.5–2 mm. For −0.25 mm particles, more than 70% of metals are lost to tailings because the settling velocities do not match — Duan et al. 2014, citing earlier work ([PMC4213985](https://pmc.ncbi.nlm.nih.gov/articles/PMC4213985/)). Burat & Özer (2018) did get high-grade heavy products from a −0.3 mm wet table (see §3), so the ">70% loss" is equipment- and operation-specific.
- **Upstream dry practice:** coarse liberated metal (−13.2 + 1.18 mm) is routinely sent to eddy-current, gravity air classifier and magnetic separation, while bare board fragments are re-ground at 8, 5 and 2 mm to liberate Cu traces — [Ogunniyi & Vermaak 2009, *Miner. Eng.* 22(4):378–385, doi:10.1016/j.mineng.2008.10.007](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)

### Inferences
- Approximate size windows to use in the presentation (synthesised from the sources above):
  - Eddy current: coarse, mm to cm scale.
  - Zigzag or air classifier: about 0.5 mm and up.
  - Air table: about 0.25–2.8 mm.
  - Corona electrostatic: about 0.1–2 mm, optimum 0.6–1.2 mm, poor below 0.3–0.6 mm.
  - Magnetic: removes Fe at all sizes, but fine Fe flocculates.
  - The 1–5 µm dust is far below every dry window.
- REMIND's fine resin (Cu grains ≤130 µm) sits below the efficient window of every dry separator in the line. That is the main reason liberated Cu "escapes".

### Gaps
- No primary source found that gives a hard lower limit for zigzag classifiers or triboelectric separators on PCB powder. The commonly quoted ~0.1 mm lower bound for corona separation was not confirmed in a primary paper; the confirmed figure is "difficult below 0.6 mm".

---

## 2. Why fine and flaky Cu is lost (loss mechanisms) and liberation size

### Takeaway
PCB Cu is essentially fully liberated below about 0.6 mm (some studies say below 2 mm). Losses in the fine and coarse resin are therefore mainly separation-physics losses, not liberation losses, which matches REMIND's SEM-EDX observation. The mechanisms are: low particle mass, so drag and air entrainment dominate over density; flake or foil shape, which raises drag and makes the particle follow the light fraction; aggregation and electrostatic adhesion of fines; and some residual locked Cu in resin–glass-fibre composites.

### Cited Findings
- **Liberation size:**
  - Metals are near-completely liberated below 2 mm, but Cu liberates less readily than Al or ferrous metals in coarse particles — [review, *J. Mater. Cycles Waste Manag.* 2024, "Exploring the comminution process of WPCB in recycling", doi:10.1007/s10163-024-01945-3](https://link.springer.com/article/10.1007/s10163-024-01945-3) **[secondary: snippet]**
  - Complete liberation of metals was reached below 0.59 mm — [Cui Quan, Li & Gao 2012, *Waste Manag. Res.*, doi:10.1177/0734242x12457119](https://doi.org/10.1177/0734242x12457119) **[secondary: snippet]**
  - Metal and non-metal are almost completely dissociated when crushed below 0.6 mm, and over-crushing leaves many fines attached to other material — [RSC Advances 2023, d3ra03164k](https://pubs.rsc.org/en/content/articlehtml/2023/ra/d3ra03164k) **[secondary: snippet]**
- **Fines are liberated but still hard to recover:** in a −75 µm PCB comminution fines sample (65% passing 38 µm, loose bulk density 0.54 g/cm³), the degree of liberation by SEM point counting was **99.45%**. The authors identify poor recovery of metal values reporting to the −75 µm fraction as "a major challenge" of physical processing — [Ogunniyi & Vermaak 2009, *Miner. Eng.* 22:378–385](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)
- **Shape effect:** the same paper states that comminution of ductile metal gives random shapes, including flattened pieces that tend to float or stay suspended in this size range. Cu from PCB traces stays in elongated forms that are easily entrained, and short strands of trace copper were found in the float product. Blockier Cu from nuts and edges behaves differently. Gold flakes float for the same shape reason — [Ogunniyi & Vermaak 2009](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)
- **Entrainment:** the same paper names entrainment mechanisms for fines: carry-over with water, drag enhanced by particle morphology, and upward mass transfer under turbulence — [Ogunniyi & Vermaak 2009](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)
- **Aggregation in electrostatic separation of fines:** fine particles repel, attract or bunch together, which spoils corona separation below 0.6 mm — [Duan et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4213985/); [Li et al. 2007](https://www.sciencedirect.com/science/article/abs/pii/S0304389407014148)
- **Composite or misplaced particles:** resins and glass fibres adhere to conductive Cu foil, so +1 mm fractions need re-grinding. Re-grinding raised the concentrate grade (to >52% Cu) but very fine particles then lost recovery of Au, Ag and Fe to the table tailings — [Burat & Özer 2018, *Physicochem. Probl. Miner. Process.* 54(2):554–566, doi:10.5277/ppmp1858](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)
- **Brittle fractions report to the fines:** glass fibre and epoxy go preferentially to the finer fraction after impact milling (Koyanaka et al. 1999, as cited by Burat & Özer 2018) — [Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)

### Inferences
- In a dry density separator, separation depends on terminal velocity, roughly ∝ (ρp − ρair)·d² for small spheres (Stokes regime). A 100 µm Cu sphere (ρ 8.9) and a ~300 µm epoxy/glass grain (ρ ~1.9) can settle at similar velocities, so a size-mixed feed is inherently mis-sorted. Flakes and foils add a shape factor that further lowers their settling velocity, so they report with the light fraction. This explains:
  - why the coarse resin carries Cu foil up to 235 µm (thin foil with a large area-to-mass ratio is blown with the resin);
  - why the fine resin carries equant Cu grains up to 130 µm (too light to beat the air drag).
- Close size classification before any density separation, at narrow size ratios (for example, 2:1), is the single cheapest modification for the dry line. It is a standard mineral-processing principle; no PCB-specific primary source was read for it.
- The SEM-EDX evidence of liberation is semi-quantitative, from one field per sample. It is consistent with the 99.45% liberation reported for −75 µm PCB fines, but the team should flag that one field is not statistically representative.

### Gaps
- No quantitative study found on the electrostatic adhesion of fine Cu to resin in dry PCB powders beyond the qualitative "aggregation" statements.
- No PCB study found that quantifies the shape factor or drag of Cu foil in air classifiers.

---

## 3. Wet and fine-particle options for the fine resin (≤130 µm Cu, 6.3% Cu, 93 t/month)

### Takeaway
Gravity concentration with centrifugal or enhanced-gravity units (Falcon, multi-gravity separator (MGS)) and fine-deck shaking tables are the best-supported options for −130 µm PCB fines. They typically give **80–96% Cu recovery**, but the **concentrate grade depends strongly on feed grade and the number of cleaning stages**, from single-digit % up to about 40–75% Cu. Reagent-free ("natural hydrophobic") reverse flotation of PCB fines is proven in principle but gives poor Cu upgrading (enrichment ratio about 1.4–2.2, recovery 31–66%). A shaking table followed by dry magnetic separation achieves about 74% Cu at about 92% recovery from a 12% Cu feed.

### Cited Findings
**Shaking table plus magnetic plus electrostatic (best-documented flowsheet)**
- From a ground PCB feed assaying 12% Cu, 130 ppm Au and 200 ppm Ag, a wet shaking table gave a heavy fraction of **40.8% Cu at 95.4% Cu recovery**, with 77.7% Au and 65.1% Ag recovery. Dry magnetic separation then raised Cu from **52.4% to 73.9% at >92% recovery**. Electrostatic separation of the table middlings gave a conductor product of 33% Cu at 98% recovery — [Burat & Özer 2018, PPMP 54(2):554–566, doi:10.5277/ppmp1858](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)
- In the same paper, the tables ran three size classes (+1, −1+0.3 and −0.3 mm). The total metal content of the heavy product rose to **>95% in the finest (−0.3 mm) fraction**. The −1+0.3 mm fraction had the highest Cu grade (49.08%; 73.21% after re-grinding the +1 mm). The table tailings (71.7% of the feed mass) held only 0.77% Cu, and Cu loss in the primary stage was only about 4.6%. Fine Ag was washed to the tailings. The final non-magnetic Cu concentrate was 73.85% Cu at 92.5% recovery — [Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)

**Multi-gravity separator and shaking table on automotive WPCB (2025)**
- In this circuit, the shaking table handles the coarse fraction (95.01% Cu recovery) and the MGS handles the fines. The MGS reached **94% Cu recovery at 100–300 µm** and **81.5% Cu recovery below 100 µm** — [*Minerals* 2025, 15(12):1259, "Recycling Copper (Cu) from Waste Automotive PCBs after characterization and liberation study by mineral processing techniques", doi:10.3390/min15121259](https://doi.org/10.3390/min15121259) **[secondary: snippet; full text was 403]**

**Falcon centrifugal concentrator**
- Cu recovery reached **98.25% at 10.34% Cu** for the coarse fraction and **95.97% at 4.47% Cu** for the fine fraction after a cleaner stage. The authors recommend a shaking table for −1000+300 µm — [*J. Serb. Chem. Soc.* 88(10):1039–1053 (2023)](https://doiserbia.nb.rs/img/doi/0352-5139/2023/0352-51392300056G.pdf) **[secondary: snippet; the low grades indicate a low-grade feed]**
- The Falcon recovered 90.67% of Cu mass from the feed and was judged the most suitable option for particles <100 µm. In the same work, Falcon Cu recovery was higher than MGS recovery for both size ranges tested — search attribution to [Materials 2021, "Recovery of metals from heat-treated PCBs via an enhanced gravity concentrator and high-gradient magnetic separator" (PMC8399359)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8399359/) and/or [*Minerals* 2026, 16(5):513 review](https://www.mdpi.com/2075-163X/16/5/513) **[secondary: snippet; full texts blocked]**
- Older Falcon result for −1 mm PCB in water: **92.36% total metal grade at 97.05% recovery**. This is total metal, not Cu alone. It is usually cited as Duan et al. 2009, *J. Hazard. Mater.* "Recovery of metals from waste PCBs by a mechanical method using a water medium" — [ResearchGate listing](https://www.researchgate.net/publication/23719573_Recovery_of_metals_from_waste_printed_circuit_boards_by_a_mechanical_method_using_a_water_medium) **[secondary]**

**Dry fluidized or tapered bed (dry option for fines)**
- An inflatable tapered-diameter separation bed (TDSB) gave the following total metal results, not Cu-specific:

  | Size fraction | Metal recovery | Concentrate metal grade |
  |---|---|---|
  | 0.5–0.25 mm | 87.56–94.17% | 9.05–12.33% |
  | 0.25–0.125 mm | 84.76–91.97% | 8.32–12.05% |
  | −0.125 mm | 73.11–83.04% | 6.21–9.72% (feed 3.01%) |

  Earlier TDSB work on <0.074 mm gave 48.23–93.42% metal recovery — [Duan et al. 2014, *Sci. World J.*, doi:10.1155/2014/843579](https://pmc.ncbi.nlm.nih.gov/articles/PMC4213985/)

**Froth flotation (reverse, natural hydrophobic response)**
- Ogunniyi & Vermaak 2009 ran a −75 µm PCB fines feed (3.68% Cu, 2.60% Pb, 3.69% Sn, 0.02% Au) with **no collector and no frother**:
  - Natural pH was about 8.0, in a 3.5 L Leeds cell at 16–32% solids, 500–1000 mL/min air and 300–500 rpm.
  - Stable froth formed from fine-particle stabilisation, and mass pulls were above 50%.
  - Cu results in the sink (concentrate), by condition:

    | Condition | Cu recovery | Enrichment ratio (ER) |
    |---|---|---|
    | E21A | 66% | 1.44 |
    | E21B | 47% | 1.70 |
    | E21C | 38% | 2.04 |
    | E22A | 61% | 1.53 |
    | E22B | 41% | 1.93 |
    | E22C | 31% | 2.21 |

  - Best total-metal results were 42% and 38% assay at 39% and 41% recovery.
  - Au went to the sink better (about 64–79% recovery, ER up to 3.65).

  Source: [Ogunniyi & Vermaak 2009, *Miner. Eng.* 22(4):378–385, doi:10.1016/j.mineng.2008.10.007](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)
- In the same work, Cu splits between float and sink because of shape: elongated trace Cu gets entrained into the froth — [same](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)
- A grinding-assisted Cu flotation route for "high-grade copper" from WPCB exists — [ResearchGate 345448210](https://www.researchgate.net/publication/345448210_Recovery_of_high-grade_copper_from_waste_printed_circuit_boards_by_mechanical-grinding_assisted_flotation). Its numbers were not retrieved.

### Inferences
- **Recommended for the fine resin, as a wet gravity circuit:**
  1. Repulp, then deslime or classify at about 38–45 µm with a small hydrocyclone. The −38 µm slimes either go to the hydromet/dust route or are rejected after assay.
  2. Rougher: a Falcon-type centrifugal concentrator, or an MGS, on the about 38–150 µm fraction.
  3. Cleaner: a fine-deck (slime) shaking table on the rougher concentrate.
  4. Optional dry magnetic step on the dried concentrate to drop Fe (and part of the Sn/Pb-Fe alloys), following Burat & Özer.
- **Expected performance, extrapolated from the literature (not measured on REMIND feed):** about 80–90% Cu recovery, at a cleaned concentrate of about 40–70% Cu from a 6.3% Cu feed. The single-stage Falcon numbers above (4–10% Cu concentrate) show that one rougher stage alone will not reach saleable grade, so at least rougher plus cleaner is required.
- A rough recovered-Cu estimate is 5.86 t × 0.8–0.9 ≈ **4.7–5.3 t Cu/month**.
- Wet processing adds drying, water treatment (Pb and Sn fines in the process water) and sludge handling. The tailings become a wet, Pb-bearing slurry that must be filtered.
- **Dry alternative:** a fluidized or tapered air bed (TDSB-type) avoids water, but the literature grades are low (about 6–12% metal). It is better used as a pre-concentrator feeding hydromet.
- Flotation is not recommended as the primary Cu step. Natural reverse flotation gives an enrichment ratio of only about 2, and collector-based Cu flotation of metallic Cu fines is less proven than gravity.

### Gaps
- No Knelson (FLSmidth) test on PCB fines was found in this session.
- No spiral or column-flotation data on PCB fines was found.
- No full-text numbers were obtained for the Sn deportment in gravity concentrates. This matters because Sn/Pb solder particles (ρ about 7.3–11) report with Cu in density separation and will dilute the Cu grade. That is an inference from densities; a lab test is needed.

---

## 4. Coarse resin (67 t/month, 0.17% Cu, Cu foil ≤235 µm): is re-processing worth it?

### Takeaway
Probably not as a dedicated circuit. It contains only about 0.11 t Cu/month (about US$1.1k/month at the case's implied price). Low-cost fixes inside the existing line (a tighter classifier cut, re-feeding over a better-tuned air table or corona separator) are the only justified actions.

### Cited Findings
- Thin foil is a flake-shaped, low-settling-velocity particle that reports with the light fraction, as shown for elongated trace Cu in flotation — [Ogunniyi & Vermaak 2009](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)
- Air tables operate on about 2.8–0.25 mm material (1.2–0.5 mm: 84.87% metal, 94.64% recovery) — [*J. Hazard. Mater.* 2016 / PubMed 26985873](https://pubmed.ncbi.nlm.nih.gov/26985873/) **[secondary]**
- The corona-electrostatic optimum is 0.6–1.2 mm, so foil of ≤235 µm is below the optimum — [Li et al. 2007](https://www.sciencedirect.com/science/article/abs/pii/S0304389407014148)

### Inferences
- Economics: 0.11 t Cu × an optimistic 70% recovery ≈ 0.08 t ≈ US$0.8k/month gross, which does not pay for a new unit.
- Better options:
  - Sell or landfill the coarse resin as a non-metallic fraction (resin/glass-fibre filler uses).
  - Check that it is not carrying hidden precious metals (Au and Pd also report to the light fraction when flaky).
  - A cheap fix is to screen the coarse resin and recycle only the fine portion (where the foil concentrates) into the new fine-resin circuit.

### Gaps
- No REMIND precious-metal assay of the coarse resin is available.
- No data was found on resale value of the PCB non-metallic fraction in Indonesia.

---

## 5. Dust (1–5 µm Cu, with Fe, Pb and Sn; respirable and Pb-bearing): hydromet vs. smelter

### Takeaway
Physical separation is infeasible at 1–5 µm. The realistic choices are:
- **(a)** Collect the dust in a baghouse and sell or toll it to a Cu or precious-metal smelter (simplest; the right choice when the dust mass is small).
- **(b)** Leach it, alone or together with the fine-resin slimes. One route is H₂SO₄/H₂O₂, which can exceed 99% Cu dissolution and leaves Pb as insoluble PbSO₄. The other is ammoniacal leaching, which is Cu-selective and leaves Sn and Pb salts in the residue.

After either leach, Cu is recovered by electrowinning (which can produce powder) or by cementation. Occupational Pb control is required in all cases.

### Cited Findings
- **Health and safety:** in a Chinese WPCB recycling workshop, heavy-metal risks were significantly higher in the crushing zone than elsewhere, metals in the dust were strongly enriched, and carcinogenic and non-carcinogenic risks were highest there. The study recommends enclosure, ventilation, filtration, masks and automation — [RSC Advances 2023, d3ra03164k](https://pubs.rsc.org/en/content/articlehtml/2023/ra/d3ra03164k)
- NIOSH measured Pb at about 15× the OSHA PEL (8-h TWA) for a worker changing filters at an electronics recovery operation, and advises against cleaning with compressed air — [NIOSH HHE 2016-0242-3315](https://www.cdc.gov/niosh/hhe/reports/pdf/2016-0242-3315.pdf) **[secondary: snippet]**
- **H₂SO₄/H₂O₂ leaching of WPCB Cu:** 99.47% Cu leaching at 30.98 °C, 2.6 mol/L H₂SO₄, 1.87 mol/L H₂O₂, 0.05 g/mL solid:liquid, 135 mesh (about 105 µm), 378 rpm. Higher temperatures reduce efficiency through H₂O₂ decomposition — [ACS Omega 2022, 7(4):3689, doi:10.1021/acsomega.1c06173](https://pubs.acs.org/doi/10.1021/acsomega.1c06173)
- Other reported H₂SO₄/H₂O₂ results:
  - 99.94% Cu at 1.0 M H₂SO₄, 50 °C, 234 min.
  - 99.2% Cu at 1.0 M H₂SO₄, 3.0 M H₂O₂, 4 h, 65 °C.

  Source: search results for WPCB H₂SO₄–H₂O₂ studies, including [ResearchGate 357846577](https://www.researchgate.net/publication/357846577_Optimizing_the_Leaching_Parameters_and_Studying_the_Kinetics_of_Copper_Recovery_from_Waste_Printed_Circuit_Boards) **[secondary: the exact source of each value was not confirmed]**
- **Ammoniacal leaching (Cu-selective):** for alloyed low-grade e-waste, metallic Sn and Ag, and Pb salts, remained in the slimes, while Cu and Zn went to the electrolyte — [*J. Mater. Cycles Waste Manag.* 2014, doi:10.1007/s10163-014-0335-x](https://link.springer.com/article/10.1007/s10163-014-0335-x)
- Other ammoniacal-leaching findings (from the same search):
  - Cu in PCB is oxidised by Cu(II) to form Cu(I)-ammine complexes.
  - Some Ni, As, Sb and Pb can dissolve and need purification.
  - Electrodeposition from Cu(I)-ammine solution favoured **plates rather than powder**.

  Source: search snippets for ammoniacal WPCB leaching, e.g. [Ammoniacal leaching and recovery of copper from alloyed low-grade e-waste (ResearchGate)](https://www.researchgate.net/publication/273440731_Ammoniacal_leaching_and_recovery_of_copper_from_alloyed_low-grade_e-waste) and ["Influence of electrolyte on an energy-saving copper recycling process using ammoniacal alkaline solutions"](https://www.researchgate.net/publication/250155092_Influence_of_Electrolyte_on_an_Energy-Saving_Copper_Recycling_Process_Using_Ammoniacal_Alkaline_Solutions) **[secondary; which paper each statement comes from was not confirmed]**
- High-purity Cu cathode has been recovered from PCB using ammoniacal sulfate or chloride solutions — [Oishi et al. 2007, *Hydrometallurgy* 89:82–88, cited in Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)

### Inferences
- **Decision rule:** if the dust is ≲1–2 t/month, collect it in sealed bags and sell or toll it to a smelter; no in-house hydromet is justified. If the dust plus the fine-resin slimes plus a low-grade gravity middling together carry ≳1–2 t Cu/month, a small acid or ammonia leach plus electrowinning unit becomes interesting. It also turns the low-grade fractions into a ~99% Cu powder that *raises* the blend grade.
- Choice of lixiviant:
  - **H₂SO₄/H₂O₂ is cheap and fast.** Pb precipitates as PbSO₄ in the residue. Sn partly dissolves and can hydrolyse, and Fe dissolves and must be bled.
  - **Ammonia/ammonium sulfate or carbonate is more selective.** Fe, Sn and Pb mostly stay in the residue, but it brings NH₃ handling and odour.
- Either route leaves a **Pb- and Sn-rich residue that must be handled as hazardous waste** (B3 under Indonesian regulation) or sold to a Pb/Sn smelter. That regulatory point is an inference and should be checked against PP 22/2021.

### Gaps
- Dust mass and assay (not in the case).
- No leach data specific to 1–5 µm crushing dust was found.
- No Indonesian smelter or toll terms were found (PT Smelting Gresik would be the obvious Cu smelter; its acceptance of e-scrap dust is unverified).

---

## 6. Blending a recovered concentrate into the 85% Cu powder: grade–recovery trade-off

### Takeaway
A gravity concentrate can be blended into the copper-powder product only if its grade is about 85% Cu or higher. Any lower-grade concentrate dilutes the product. Literature 1–2-stage PCB gravity circuits reach about 40–75% Cu, so the concentrate should be **sold as a separate product**, or **upgraded through leach plus electrowinning to about 99% Cu powder**, which can be blended without loss of grade.

### Cited Findings
- Literature grade ceilings: shaking table about 40.8% Cu (95.4% recovery) → after dry magnetic separation 73.85–73.9% Cu (92.5% recovery) → a final flowsheet estimate of about 60% Cu at 89% recovery for the combined concentrate — [Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)
- Single-stage centrifugal concentrates on fine feed only reach 4.47–10.34% Cu — [*J. Serb. Chem. Soc.* 2023](https://doiserbia.nb.rs/img/doi/0352-5139/2023/0352-51392300056G.pdf) **[secondary]**
- Shaking-table products of about 90% have been reported on a powder feed with a Falcon, and a 56.4% Cu heavy fraction at 89.6% yield in pre-concentration — [Minerals 2026 review / shaking-table manuscript, ResearchGate 373743865](https://www.researchgate.net/publication/373743865_Recovery_of_copper_from_printed_circuit_boards_PCBs_using_shaking_table) **[secondary: snippet; whether "90%" is Cu grade or total metal was not confirmed]**

### Inferences
- Blend arithmetic. Base product: 40 t at 85% = 34 t Cu. Adding a concentrate containing 4.5 t Cu:

  | Concentrate grade | Concentrate mass | Blend grade |
  |---|---|---|
  | 40% Cu | 11.25 t | (34 + 4.5)/(40 + 11.25) = **75.1%** |
  | 60% Cu | 7.5 t | 38.5/47.5 = **81.1%** |
  | 75% Cu | 6.0 t | 38.5/46 = **83.7%** |
  | 85% Cu | — | 85% (no change) |
  | 99% EW Cu | 4.55 t | 38.5/44.55 = **86.4%** (upgrade) |

- A "rougher–cleaner–magnetic" circuit with a recovery-oriented rougher and a grade-oriented cleaner is the usual way to handle the trade-off. Report two operating points: high recovery (about 90% recovery at about 40% Cu) and high grade (about 75% Cu at lower recovery). Cleaner tailings recycle to the rougher.
- Sn/Pb solder co-reporting is the main grade risk for the fine resin, because solder alloys are dense. Watch the Sn spec of the Cu-powder buyer.

### Gaps
- The REMIND buyer's spec beyond "~85% Cu" is unknown (penalties for Sn, Pb or Fe, and the payable formula).

---

## 7. Can electrowinning make copper powder directly?

### Takeaway
Yes. Copper powder is produced by electrolysis at high current density and low Cu²⁺ concentration. Higher current density gives finer, lower-density powder. PCB leachates, however, show low current efficiency because of impurities (Fe³⁺/Fe²⁺ cycling). From ammoniacal Cu(I) solutions, the deposit tends to form plates, not powder.

### Cited Findings
- A study on electrowinning copper powder examined Cu²⁺ at 5–35 g/L and current density at 500–2000 A/m² against powder properties — ["Effect of electrolyte characteristics on electrowinning of copper powder"](https://www.researchgate.net/publication/225143329_Effect_of_electrolyte_characteristics_on_electrowinning_of_copper_powder) **[secondary: scope only, findings not read]**
- Higher current density decreases bulk density and particle size of the Cu powder and increases surface area, while very low current density yields compact cathode Cu instead of powder — [US Patent 7,494,580, "System and method for producing copper powder by electrowinning using the ferrous/ferric anode reaction"](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7494580) **[secondary: snippet]**
- In a PCB supercritical leachate, 250 A/m² gave the highest current efficiency of the tested 250–540 A/m², and a Cu concentration of about 2.69 g/L became limiting — [*Metals* 2023, 13(2):395, doi:10.3390/met13020395](https://doi.org/10.3390/met13020395) **[secondary: snippet]**
- Current efficiency in a real e-waste leachate was only 12%, much lower than in synthetic CuSO₄ solution — ["The influence of impurity ions on the electrowinning of copper from waste PCB leaching solutions"](https://www.researchgate.net/publication/274638727_The_Influence_of_Impurity_Ions_on_The_Electrowinning_of_Copper_from_Waste_PCBs_Leaching_Solutions) **[secondary: snippet; attribution of the 12% figure to this paper is probable, not certain]**
- Micro- and nano-Cu powders have been prepared from WPCB leachates — [*J. Environ. Chem. Eng.* 2024, "Sustainable strategies for recovering metallic copper from WPCB: clean leaching and micro-nano copper powder preparation"](https://www.sciencedirect.com/science/article/abs/pii/S2213343724013502); [*Sci. Rep.* 2025, "Selective recovery of nanoscale copper particles from mobile phone WPCB through acid leaching and low temperature electrowinning"](https://www.nature.com/articles/s41598-025-05862-9). Numbers were not retrieved.

### Inferences
- Route to an 85%+ Cu powder that blends directly into the product:
  1. Leach with H₂SO₄/H₂O₂.
  2. Purify: Fe removal by pH adjustment or solvent extraction (SX). SX with an oxime extractant (LIX-type) is the standard way to isolate Cu from Fe and Sn.
  3. Powder electrowinning from a low-Cu, high-acid electrolyte at high current density.
  4. Wash, stabilise against oxidation, and dry.
- **Cementation** on scrap Fe is a cheaper alternative, but it gives Fe-contaminated Cu that needs washing. Its purity was not verified in this session.

### Gaps
- No source read in full that gives a complete operating window for Cu-powder electrowinning from a PCB-derived electrolyte (Cu g/L, H₂SO₄ g/L, A/m², temperature, additives, current efficiency).

---

## 8. Equipment capacities and indicative costs (small scale, about 100 t/month)

### Takeaway
The fine resin is only about 93 t/month, or **0.13 t/h at 24/7 (720 h/month) and about 0.26 t/h at 16 h × 22 d**. That fits one small centrifugal concentrator and one or two fine-deck shaking tables. No published CAPEX/OPEX for PCB-scale gravity or flotation circuits was found.

### Cited Findings
- **Wilfley-type shaking table:** capacity drops to about 0.3 t/h for 100–37 µm feed — [911Metallurgist, Wilfley shaker table](https://www.911metallurgist.com/equipment/wilfley-shaker-table/). A vendor deck spec gives 0.3–0.8 t/h for a fine-sand deck (down to 0.074 mm) and 0.05–0.2 t/h for a slime deck (about 0.074 mm) — [made-in-China vendor listing](https://jiangxivictor.en.made-in-china.com/product/rjAnMqdlXkha/China-High-Efficient-Gravity-Separation-Vibrating-Shaker-Table-for-Mining-Recovery.html) **[vendor, approximate]**
- Royal IHC shaking tables range from 25 kg/h to 4,500 kg/h — [Royal IHC Wilfley table datasheet](https://www.royalihc.com/sites/default/files/documents/%E2%80%A2RIHC%20Mining%20Datasheet%20Wilfley%20table.pdf)
- **Falcon SB40:** batch concentrator, 0–0.3 US short tons/h of solids, max feed about 1.5 mm — [Geneq / Sepor listing](https://geneq.com/materials-testing/en/product/sepor/centrifugal-concentrators-12110)
- **Falcon SB400:** 1–15 t/h, recommended max feed 2 mm — [used-equipment listing](https://www.equipt.com/listings/1170624-used-sepro-mineral-systems-falcon-sb400-centrifugal-separators-in-british-columbia)
- Sepro states a maximum tolerable feed of 6 mm but recommends ≤2 mm top size; Falcon SB units range up to about 400 t/h — [Sepro Falcon SB / FAQ](https://www.seprosystems.com/falcon-gravity-concentrator-faqs/)

### Inferences
- Sizing at 0.15–0.3 t/h fine-resin feed:
  - One lab or pilot-scale continuous Falcon (an SB40 is at the upper edge, about 0.27 t/h; Falcon semi-batch units can reject the Cu-poor bulk continuously);
  - or two to three fine-deck tables in parallel as roughers;
  - plus one table as cleaner;
  - plus a small hydrocyclone, thickener and filter press, a dryer, and a closed water circuit.
- Running the fines circuit on 24/7 surge storage keeps the equipment small.
- For CAPEX, the team should obtain vendor quotes (Chinese suppliers) or use the factored-estimate method: equipment cost × Lang factor about 3–4 for a solids plant. The Lang factor is a textbook value, not sourced here.

### Gaps
- No published CAPEX/OPEX for small PCB gravity, flotation or hydromet circuits was found.
- No Falcon SB250 data was found (reportedly retired, per a snippet).
- No Knelson capacity data was retrieved.
