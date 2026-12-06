# Case 03 — Alloy design, manufacturing route, heat treatment and QA for forged/rolled alloy-steel grinding balls (cement ball mill), aiming at HCCI-level wear without HCCI brittleness

> Research scope note: 18 tool calls. Several primary documents (YB/T 091-2019 full text, ASTM A255 factor tables, MDPI Materials/Minerals papers, Molycop mid-size brochure PDF, PMC article) returned 403/404, CAPTCHA, or unreadable compressed PDF. So several facts below come from **search-result abstracts/snippets** rather than full-text reads, and are flagged that way. Formula-based calculations are in **Inferences** and are marked "to verify against the official table".

---

## 1. Published compositions and properties of high-performance forged/rolled grinding balls (B2/B3/60Mn, Cr-Mo, bainitic, Molycop etc.)

### Takeaway
Leading forged-ball makers (Molycop) set chemistry **per diameter** so that the ideal critical diameter DI ≥ ball diameter, and they achieve **59–65 HRC surface AND volumetric** hardness for 25–105 mm balls. That is roughly 7–15 HRC more core hardness than the case's Type A (48–50 HRC core). Chinese B2/B3 grades are lean Cr(-Si) steels at 0.53–1.03 %C. Catalog data for them conflict, and the authoritative YB/T 091-2019 tables were not retrievable.

### Cited Findings
- Molycop forged grinding balls cover nominal sizes **25–105 mm**. Average surface and average volumetric hardness are both **59–65 HRC** for every size from 1.0" to 4.0". Molycop notes that "individual ball hardness readings may fall outside the range". — [Molycop Grinding Balls page](https://www.molycop.com/products-and-services/consumables/grinding-media/molycop/grinding-balls)
- Molycop **SAG balls** (94–140 mm) are specified at a lower **55–61 HRC** for both surface and volumetric hardness. This is a deliberate trade of hardness for toughness in high-impact duty. — [Molycop SAG spec sheet MCGBLSAGTS2-1](https://www.molycop.com/Molycop/media/General/Information%20Hub/Downloads/Brochures/Milling/MCGBLSAGTS2-1_220624.pdf?ext=.pdf); [Molycop SAG balls page](https://www.molycop.com/products-and-services/consumables/grinding-media/molycop/sag-balls)
- Molycop design rule (from search snippet; the PDF later returned 404): chemistry ranges are set for each diameter. "The hardenability parameter Di, which depends on the chemistry, is equal to or larger than the diameter of the ball." — [Molycop mid-size ball brochure MCGBLMIDTS2-1](https://www.molycop.com/Molycop/media/General/Information%20Hub/Downloads/Brochures/Milling/MCGBLMIDTS2-1_220624.pdf?ext=.pdf)
- Canadian patent CA 2927017 (forged balls for ball mills, **27–80 mm**): average volumetric hardness **59–65 HRC**. Route: heated billet → forge → quench → temper to tempered martensite. — [CIPO CA 2927017](https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/2927017/summary.html)
- US 6632303 B2 ("Stress relieved grinding ball having hard outer shell"):
  - Chemistry: **C 0.70–1.30, Mn 0.60–1.00, Si 0.10–0.40, Cr residual–1.00, Mo residual–0.50 wt%**. Balls are 2.5–14 cm and made by upset or rotary forging.
  - Heat treatment: austenitize **750–925 °C**, then quench timed so the **equalization (soak-back) temperature is 100–300 °C** (preferred ≈150 °C for 60–65 HRC chemistries). Then hold ~**60 min** at the equalization temperature and air cool.
  - Profile: ≈63 HRC at the surface, ≈65 HRC in the martensitic shell, and a pearlitic core at ≈**45 HRC**. Stress relief costs about 1–3 HRC.
  - Mechanism: break-up of large balls (>8 cm) comes from core tensile stress exceeding core strength. The shell is held in compression, balanced by core tension.
  - No numeric residual-stress or drop-test data are given.
  — [Google Patents US6632303](https://patents.google.com/patent/US6632303)
- Chinese grade catalogue values. These are **supplier data that conflict with each other**, and the official YB/T 091 limits were not verified.
  - **B2**: C ≈0.72–1.03, Mn 0.3–1.2, Cr 0.2–0.6. Another supplier gives C 0.72–0.85, Cr 0.40–0.60.
  - **B3**: C ≈0.53–0.88, Si 1.2–2.0, Cr 0.7–1.2.
  - **60Mn**: C 0.57–0.65, Mn 0.70–1.00 (or –1.10), Si 0.17–0.37.
  - P and S ≤0.035 for all three.
  - Typical claimed hardness: 60Mn 57–61, B2 60–64, B3 62–65 HRC. Larger forged balls show markedly lower core hardness.
  - Claimed impact ≥12 J/cm².
  — [made-in-china B2/B3 listing](https://m.made-in-china.com/product/Guaranteed-Quality-20mm-to-150mm-Large-B2-B3-for-Ball-Mill-Mining-Grinding-Forged-Steel-Ball-1994269772.html); [sygrindingball B2 listing](https://sygrindingball.en.made-in-china.com/product/cSGJYzRPsqrK/China-80mm-Good-Wear-Rate-B2-Material-Forged-Steel-Ball-for-Gold-Mines.html)
- YB/T 091-2019 ("forged and rolled steel grinding balls") replaces the 2005 edition. Its composition, hardness and impact clauses could not be read. — [chinesestandard.net YB/T 091-2019 preview](https://www.chinesestandard.net/PDF-EN/YBT091-2019EN-P08P-H6336H-762108.pdf)
- **Bainitic forged ball** (Chinese conference paper, Atlantis Press; full text garbled): experimental steels at **C 0.75/0.85, Mn 2, Si 2, Cr 1.5, Mo 0.3 wt%**. Optimized composition raised hardness by ~**1 HRC** and impact toughness by **>7 J/cm²**. Mo raises hardenability enough to obtain bainite on continuous cooling. — [Atlantis Press paper PDF](https://www.atlantis-press.com/article/25857081.pdf)
- In an older US Bureau of Mines impact-abrasion comparison of 11 wear alloys, a lean-Mn **C-Cr-Mo steel** was the most wear-resistant (qualitative). — [CDC/USBM report](https://stacks.cdc.gov/view/cdc/10564/cdc_10564_DS1.pdf)
- Shorter quench for 3" (76 mm) balls (Camurri group): designed from TTT curves plus a thermal model, it gives less martensite in the centre (**53–55 HRC core**) while keeping standard surface hardness. This is aimed at improving service life by balancing hardness and toughness. — [Mater. Sci. Forum 783–786:2260 (2014)](https://www.scientific.net/MSF.783-786.2260)

### Inferences
- **Benchmark gap.** Type A has a 48–50 HRC core. Best-practice forged balls of the same size class have ≥59 HRC volumetric hardness (Molycop) or deliberately ~53–55 HRC cores (Camurri 3" design). The upgrade target for a "premium" grade is therefore volumetric ≥58–60 HRC for Ø ≤70 mm. For Ø80–90 mm in the impact-dominated Compartment 1, the target is ~56–60 HRC volumetric and a core ≥52–55 HRC. This mirrors Molycop's own lower hardness band for large/SAG balls.
- **Type A vs the patent profile.** Type A (0.75C-0.85Mn-0.65Cr) sits inside the US 6632303 chemistry window, which produces a 45 HRC pearlitic core. So Type A's soft core is a hardenability-limited outcome, not a process accident.
- **Si-Mn-Cr-Mo bainitic option.** The ~2Si-2Mn-1.5Cr-0.3Mo type is a candidate where toughness is critical. Its high Si suppresses carbide precipitation, giving carbide-free bainite with film austenite. It needs an isothermal hold that the case plant does not have, unless the line is designed with a hot-hold/equalization tunnel.

### Gaps
- Official YB/T 091-2019 and GB/T 17445 composition and hardness tables were not retrieved (PDF unreadable).
- No ME Elecmetal, Magotteaux (forged/cast low-Cr) or Christian Pfeiffer forged-ball datasheets were found with chemistry. No published J (Charpy) values specific to forged balls were found beyond the supplier ≥12 J/cm² claim.

---

## 2. Wear mechanisms in cement mills; hardness/toughness/RA vs wear; why volumetric hardness matters; expected g/t vs HCCI

### Takeaway
No primary source was found giving g/t clinker for forged vs HCCI balls in cement mills. Mining marked-ball data show high-Cr cast media wear **0–30 % less** than forged steel in non-corrosive service, and up to ~50 % less in corrosive service. In impact-dominated duty the failure mode of white-iron balls is **fatigue spalling**. Retained austenite is double-edged: it can work-harden, but its strain-induced transformation drives spalling.

### Cited Findings
- **Marked-ball study (mining):** high-chrome balls wear **0–30 % less** than forged steel in high-wear duty (SAG, primary). In highly corrosive environments they show **< half** the wear. — [911Metallurgist, factors affecting media wear](https://www.911metallurgist.com/list-factors-affecting-grinding-ball-media-wear-rate)
- A Metso-authored SME paper reports **25–30 % less wear** than forged, and up to **50 %** less in corrosive applications. The search summary was ambiguous about which media "they" are. — [SME store 23c8kse/371](https://store.smenet.org/23c8kse/371)
- MMG Century mine (Cu-Zn, AusIMM MetPlant 2013): converting forged → high-chrome cut media consumption by **26 %**. — [AusIMM MetPlant 2013](https://www.ausimm.com/publications/conference-proceedings/metplant-2013/the-application-of-high-chrome-grinding-media-at-mmg-century-mine-for-improved-grinding-media-consumption-and-metallurgy-performance/)
- **Cement benchmark (secondary blog, not peer-reviewed):** typical dry cement mill wear is **80–120 g/t clinker in chamber 1** (impact, spalling dominated) and **40–70 g/t in chamber 2** (surface abrasion). Actual values vary with clinker hardness, moisture and liner condition. — [iFactory cement mill media optimisation](https://ifactoryapp.com/industries/cement-plant/cement-mill-grinding-media-charge-optimization)
- Marked-ball method: ~100 h tests with weighing every 20 h. Wear is expressed per kWh or per tonne, so converting to g/t needs throughput. — [911Metallurgist ball wear factors](https://www.911metallurgist.com/?p=1613488); [UQ SMI Energy Curve blog 7](https://smi.uq.edu.au/node/4325)
- Molycop argues media choice affects grinding efficiency beyond the wear rate alone. — [Molycop "Beyond wear rates"](https://www.molycop.com/information-hub/news/beyond-wear-rates-the-broader-role-of-grinding-media)
- **Spalling under impact-abrasion:** for white-iron balls the main failure is **fatigue spalling**. A medium Cr-Si cast iron beat martensitic high-Cr cast iron in impact fatigue and impact wear. — Li Wei et al., J. Iron Steel Res. Int. 2007 ([Scribd copy](https://www.scribd.com/document/578204654/2007-Li-Wei))
- **Retained austenite debate:**
  - A Univ. of Pretoria MSc (cast-iron balls) calls RA's role "somewhat controversial". In high-stress abrasion, RA transformed to strain-induced martensite, and the best abrasion resistance came when RA was reduced to **22.6 %**. — [UP repository 2263/71010](https://repository.up.ac.za/handle/2263/71010)
  - US 6080247 / US 5865385 claim **≥ ~40 % RA** that is work-transformable in comminution media, for toughness against spalling (patent claim, not an independent test). — [US6080247](https://patents.justia.com/patent/6080247); [US5865385](https://patents.google.com/patent/US5865385)
  - Forged-ball patents seek "the least amount of retained austenite while maintaining a tempered martensitic microstructure". Another forged-ball patent specifies **7–25 % RA** in a martensitic matrix. — [US forged SAG ball patent 12655493 (USPTO)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12655493); [CIPO CA 2927017](https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/2927017/summary.html) (attribution of the 7–25 % value between these two came from a search summary and is not pinned down)

### Inferences
- **Scaling the mining ratios to the case.** Case HCCI is 32 g/t and Type A is 68 g/t, a ratio of 0.47. That is larger than the 0–30 % advantage mining data show for HC over forged. This suggests Type A is under-performing for a forged ball, plausibly because of its 48–50 HRC core: the ball is consumed layer by layer and enters the soft zone later in life.
- **Estimated achievable target.** A well-hardened alloy forged ball (volumetric ≥58 HRC) might plausibly reach ~0.70–0.85× of a "good forged" baseline. Applying the 0–30 % gap to HCCI's 32 g/t gives roughly **32/(1–0.3) ≈ 46 g/t down to ~32 g/t**. A **~38–45 g/t** claim is therefore defensible as a target, but it is an engineering estimate, not literature data.
- **Retained austenite in dry cement grinding.** Corrosion is low, so the impact/spalling + abrasion pair dominates. The case's RA ≤8–10 % cap is consistent with forged-ball patent practice ("least RA"). A cap of ~10 % limits strain-induced transformation (volume expansion → surface tensile stress → spalling) in Compartment 1.

### Gaps
- No peer-reviewed g/t clinker data for forged alloy steel vs HCCI in cement mills. No Magotteaux or Christian Pfeiffer cement consumption data were found.
- No quantitative hardness-vs-wear-rate regression for cement clinker was found.

---

## 3. Hardenability (Grossmann DI / ASTM A255), CE, Ms and quench-crack risk

### Takeaway
ASTM A255 computes DI as a carbon base value (grain size No. 7) multiplied by alloy multiplying factors, with a separate boron factor that falls as C and alloy rise. Molycop's design rule is **DI ≥ ball diameter**. The Andrews linear Ms formula puts these 0.7–0.8 %C steels at ~190–200 °C. That low Ms is the core of the quench-crack and spalling risk.

### Cited Findings
- ASTM A255 method:
  - DI = product of element multiplying factors (Table 6), based on Grossmann's work with refined carbon factors.
  - P and S are ignored, and ASTM grain size No. 7 is assumed.
  - Inch and metric factor tables are separate.
  - A separate boron factor applies: "the higher the carbon or alloy content, or both, the lower the boron factor".
  - The standard's worked example: DI = 0.119 × 3.667 × 1.126 × 1.036 × 1.929 × 1.75 × 1.04 = **1.79 in**.
  - Current edition is A255-20a (approved 1 Nov 2020).
  — [ASTM A255-20a (iTeh catalogue)](https://standards.iteh.ai/catalog/standards/astm/6e09912a-2776-4bdc-8c21-22893cd46a6a/astm-a255-20a); [ASTM A255-10 sample](https://cdn.standards.iteh.ai/samples/73854/7a8f3d941e2f461eaa5cc8984b8019fe/ASTM-A255-10.pdf); [ASTM A255-07e1 sample](https://cdn.standards.iteh.ai/samples/67509/1a13eb8185514e60813cd2a9dcb69dc3/ASTM-A255-07e1.pdf)
- Molycop design rule: DI ≥ ball diameter. — [Molycop mid-size brochure](https://www.molycop.com/Molycop/media/General/Information%20Hub/Downloads/Brochures/Milling/MCGBLMIDTS2-1_220624.pdf?ext=.pdf)
- **Andrews (1965), J. Iron Steel Inst. 203:721–727**, based on 184 Ms datasets:
  - Linear: **Ms(°C) = 539 − 423C − 30.4Mn − 12.1Cr − 7.5Mo − 17.7Ni**
  - Product form: Ms = 512 − 453C − 16.9Ni + 15Cr − 9.5Mo + 217C² …
  — [EAH Jena overview of Ms equations](https://www.eah-jena.de/fileadmin/user_upload/eah-jena.de/fachbereich/scitec/SciTec-Personen/Kunert_Maik/Overview_of_Ms_Equations.pdf); [Cambridge MAP Ms programs](https://www.msm.cam.ac.uk/map/steel/programs/ms-empirical.html)
- Grossmann H-value tables (severity of quench by medium and agitation) are given in these sources, but the numbers were not visible in the retrieved snippets. — [Thermal Processing: Predicting hardness by Grossmann H](https://thermalprocessing.com/predicting-hardness-by-the-grossman-h-value/); [Thermal Processing: Determining H from cooling curves](https://thermalprocessing.com/?p=18333); [Gear Solutions: Applications of hardenability](https://gearsolutions.com/?p=27706)

### Inferences (calculations — verify factors against the official A255-20a Table 6 / boron tables before final use)
- **Approximate A255-style factors used.** These are commonly quoted linearizations, recalled from memory and not verified in this session:
  - f_Mn ≈ 1 + 3.33·Mn (Mn ≤ 1.2)
  - f_Si ≈ 1 + 0.7·Si
  - f_Cr ≈ 1 + 2.16·Cr
  - f_Mo ≈ 1 + 3.0·Mo
  - f_Ni ≈ 1 + 0.363·Ni
  - Carbon base (grain size 7) ≈ 0.30–0.33 in for 0.65–0.75 %C
  - A255 carbon factors are tabulated only up to ~0.75 %C; above that, DI by Grossmann tends to be over-predicted for hypereutectoid steels.
- **Type A** (0.75C-0.85Mn-0.25Si-0.65Cr):
  - DI ≈ 0.32 × 3.83 × 1.18 × 2.40 ≈ **3.5 in ≈ 88 mm** (50 % martensite criterion).
  - On paper DI ≈ Ø90 meets Molycop's rule. But that rule is at the 50 % martensite criterion. Wanting ≥90 % martensite at the centre, plus the real quench H (<1 for a vapour-blanketed sphere), explains the 48–50 HRC core.
- **Proposed "Grade L" for Ø70–90** (0.68C-0.90Mn-0.35Si-1.00Cr-0.30Mo-0.0020B, Ti-protected):
  - DI_no-B ≈ 0.31 × 4.0 × 1.25 × 3.16 × 1.9 ≈ **9 in ≈ 230 mm** before any boron factor. The boron factor at 0.68 %C is small (≈1.0–1.2).
  - This is ~2.5× Ø90. Through-hardening at ≥90 % martensite then becomes quench-limited, not chemistry-limited.
- **Proposed "Grade S" for Ø25–50** (0.80C-0.80Mn-0.25Si-0.60Cr, i.e. ≈Type A chemistry): DI ≈ 3 in ≈ 75 mm ≥ Ø50, so it satisfies the rule without Mo.
- **Ms (Andrews linear):**
  - Type A: 539 − 317.3 − 25.8 − 7.9 ≈ **188 °C**
  - Grade L: 539 − 287.6 − 27.4 − 12.1 − 2.3 ≈ **210 °C**
  - Grade S at 0.80C: ≈ **170 °C**
  - Each −0.1 %C raises Ms by ~42 °C and lowers twin-martensite / crack susceptibility.
  - This argues for **C ≈ 0.65–0.72** in the large-ball grade and Mo/Cr for hardenability, not more carbon.
- **IIW CE = C + Mn/6 + (Cr+Mo+V)/5 + (Ni+Cu)/15:**
  - Type A: 0.75 + 0.142 + 0.130 = **1.02**
  - Grade L: 0.68 + 0.150 + 0.260 = **1.09**
  - CE > ~0.8 flags high cracking susceptibility on fast quench. Here CE is used as a quench-crack index (not weldability). It mandates controlled or interrupted quench plus prompt tempering (<1–2 h, consistent with US 6632303's "within about 1–2 h of quench if breakup is a problem").
- **Boron.** Use B 0.0015–0.0030 % with Ti ≥ 3.4·N (stoichiometric TiN) so that free B is not tied up as BN. EAF scrap/DRI N is typically ~60–100 ppm, giving Ti ≈ 0.02–0.04 %. This rule is standard practice but is **not sourced in this session**.

### Gaps
- Official A255 Table 6 multiplying factors and boron-factor tables were not retrieved. Grossmann H values for agitated water, polymer and spray were not retrieved numerically. Commonly quoted ranges (unverified): oil 0.25–0.8, still water ~1.0, agitated water 1.5–4, brine ~2–5.
- No source was found for a cracking threshold vs CE or C for spherical parts.

---

## 4. Manufacturing route: skew (helical) rolling vs cross-wedge rolling vs upset/closed-die forging vs casting

### Takeaway
Skew rolling makes one ball per roll revolution at very high rate. Reported figures are ~160 balls/min at Ø30 and ~40 balls/min at Ø120, with loose tolerances (±3 mm). It is the natural fit for a bar mill already rolling Ø25–100 mm rounds. Cross-wedge rolling and upset forging extend to Ø≥100 mm but carry risks of central cracking (Mannesmann effect) and under/overfill.

### Cited Findings
- Skew rolling: **one ball per roll revolution**. About **160 balls/min at Ø≈30 mm** or **40 balls/min at Ø≈120 mm**. Ball diameter tolerance **±3 mm**. A 1950s Soviet skew mill made balls of Ø25–45 (unit truncated in snippet). — Tomczak et al., Arch. Metall. Mater. 2018 ([PDF](https://www.czasopisma.pan.pl//Content/103451/PDF/AMM-2018-1-01-Tomczak.pdf)); [Inderscience "New methods of steel ball rolling" 2014](https://www.inderscience.com/filter.php?aid=58959) (figures from search snippets; exact attribution between these Lublin-group papers not pinned down)
- CWR is "less efficient than skew rolling, however it can be realized with the use of commercial rolling mills". Several balls can be formed per cycle. Commercial wedge mills allow balls of **Ø ≥100 mm**. One variant makes Ø70 mm balls from scrap rail heads. CWR + upsetting suffers over/underfill and **central cracking**. — [Inderscience 2014](https://www.inderscience.com/filter.php?aid=58959); [MDPI Materials 11(10):1793](https://mdpi.com/1996-1944/11/10/1793); [UTB record "producing grinding media by CWR combined with upsetting"](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c306t-f642dbcfd5e98ddf277cfccc7ac2a70716247e93c20c6ab4a190a2d67a51d6aa3)
- Helical-tool lab work covers Ø33 and Ø40 balls. — [Hrcak paper](https://hrcak.srce.hr/file/129146); [Chyla 2021 (BazTech)](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-11065e3c-90af-44c6-861f-6644bdf933ee/c/13_chyla_24_2021.pdf)
- Molycop's forged range is 25–105 mm, and its SAG balls run to 140 mm, showing that forged/rolled routes industrially cover the full Ø25–90 range of the case. — [Molycop grinding balls](https://www.molycop.com/products-and-services/consumables/grinding-media/molycop/grinding-balls)
- US 6632303 lists **upset or rotary forging** as interchangeable routes for 2.5–14 cm balls. — [US6632303](https://patents.google.com/patent/US6632303)

### Inferences
- **Route by size:** skew rolling direct from Ø25–100 rolled bar for Ø25–70 balls (high productivity, continuous, direct quench possible). Ø80–90 balls fit either the upper end of skew rolling or upset forging.
- **Billet quality.** The 150×150 CCM billet reduced to Ø90–100 bar gives only ~2.5–3:1 area reduction, so centreline segregation and porosity are a real risk for Ø90 balls. Require soft reduction or EMS at the CCM, and UT of bar or balls.
- **Cast route.** Casting (HCCI competitor) carries shrinkage porosity and risers. Its brittleness at Ø≥70 is consistent with the fatigue-spalling literature in section 2.

### Gaps
- No quantitative CAPEX or yield comparison was found for skew rolling vs forging vs casting. No die-life data were found.

---

## 5. Heat-treatment cycles: direct quench, interrupted/timed quench, intensive quenching, tempering, RA and residual stress

### Takeaway
The industrial practice for large forged balls is a **timed (interrupted) water quench**: quench until the soak-back/equalization temperature is ~100–300 °C (≈150 °C preferred), then self-temper or stress relieve ~1 h. FE models show that **peak tensile residual stress sits below the surface** in 3"–5" balls. Interrupting a highly agitated quench before the subsurface reaches Ms can leave **≈ −700 MPa surface compression** (Kobasko principle; shown on 5160 steel).

### Cited Findings
- US 6632303:
  - Austenitize 750–925 °C (above ~725 °C).
  - Quench time chosen so equalization is **100–300 °C** (one embodiment 100–250 °C, preferred **≈150 °C**).
  - Hold ~**60 min** at equalization temperature, then air cool.
  - Stress relief should occur within a day or two of quench, or within **~1–2 h** if break-up is a problem. Optional degassing to reduce H.
  — [US6632303](https://patents.google.com/patent/US6632303)
- **Camurri et al., J. Mater. Process. Technol. 208 (2008) 450–456** (3" and 5" balls):
  - The thermal model (water heating, vapour layer) matched experiments within **≤0.5 %** at end of quench.
  - Martensite distribution came from CCT curves plus the Koistinen–Marburger equation.
  - **Maximum tensile residual stress at a certain depth below the surface**, confirmed by XRD.
  — [Scilit record](https://scilit.net/publications/24c64457b6e6f14ea7d96e7fd26af7d1); [ULB record](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/68948/TOC); [U. Chile repository "Residual stress during heat treatment of steel grinding balls"](https://repositorioslatinoamericanos.uchile.cl/handle/2250/8340176?show=full)
- Zapata-Hernández, Camurri, Carrasco et al., Rev. Metal. 2015: FE simulation of quenching **plus equalizing** of the same balls, with phase predictions confirmed metallographically. — [Revista de Metalurgia article](https://revistademetalurgia.revistas.csic.es/index.php/revistademetalurgia/article/download/1360/1471/2365)
- A shorter quench on 3" balls → 53–55 HRC core with unchanged surface hardness. — [MSF 783–786:2260](https://www.scientific.net/MSF.783-786.2260)
- **Interrupted intensive quench:**
  - On AISI 5160, interrupting high-velocity water quench produced surface/subsurface residual stresses of **≈ −700 MPa**.
  - Kobasko et al. showed highly agitated water generates surface compression if quench is interrupted before subsurface layers reach martensite.
  — [PMC6479973 (search snippet; full text blocked by CAPTCHA)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6479973)
- Kobasko (ASTM STP 1534, 2012): service life rises after intensive quenching because of high surface compressive residual stress and improved properties. — [ASTM STP153420120005](https://store.astm.org/stp153420120005.html)
- Moderate shell compression balanced by core tension "help hold the relatively brittle ball steel together and prevent ball breakage". — [US6632303](https://patents.google.com/patent/US6632303)
- Patented apparatus and methods exist for imparting compressive residual stress to balls. — [US10480578B2](https://patents.google.com/patent/US10480578); [EP3162494B1](https://data.epo.org/gpi/EP3162494B1)
- "A Metallurgical Approach to Grinding Ball Production" (CIM) — metallurgical design of ball production (abstract only). — [CIM store](https://store.cim.org/en/a-metallurgical-approach-to-grinding-ball-production)

### Inferences — proposed thermomechanical cycle (engineering synthesis, not a sourced recipe)
1. **Bar reheat.** Reheat bar to ~1,050–1,100 °C, then skew-roll or upset-forge. Ball exit temperature ~900–950 °C.
2. **Equalize, then direct quench.** Equalize to an austenitizing **830–870 °C** (Grade L) or **800–840 °C** (Grade S, hypereutectoid-ish). Use a short hold so that Cr/Mo carbides dissolve without coarsening grains (target ASTM E112 ≥ 7). Then direct quench from forming heat, saving a reheat furnace (fits the ≤US$2.5M CAPEX).
3. **Timed intensive quench.**
   - Medium: high-flow agitated/spray water (or 5–10 % PAG polymer for Ø25–50 to cut crack risk) in a rotating drum or screw quench. Ball-to-ball spacing should break the vapour blanket.
   - Quench time per diameter, set from a thermocouple-ball calibration: stop when the **surface ≈150–200 °C** (just below Ms ≈190–210 °C) **while the core is still ≥300–350 °C**.
   - On air equalization the core heat self-tempers the shell, and the core then transforms to martensite or lower bainite at a lower thermal gradient. This mirrors the US 6632303 equalization at 100–300 °C and the Kobasko interruption principle, aiming at **surface compression**.
4. **Tempering.** Within ≤1–2 h of quench, temper at **180–230 °C × 4–8 h** (Ø90: longer soak). This reduces RA and tempers fresh martensite, and the hardness loss is ~1–3 HRC per US 6632303.
   - If RA after tempering exceeds 10 %, options are a sub-zero step (impractical at this scale) or a slightly higher temper (~250 °C), accepting about −1 HRC.
5. **Lower bainite route for Ø80–90 (optional).** Use a timed quench to ~300 °C, then an isothermal hold at **260–320 °C × 1–3 h** in an insulated soaking tunnel or bin, then air cool. This avoids a salt bath (cost, environment). The bainitic Si-Mn-Cr-Mo chemistry (section 1) supports it.

### Gaps
- No published Kobasko-type parameters (water velocity, Biot number, interruption time) specific to Ø70–90 grinding balls. No numeric residual-stress profile for forged balls was found.
- CAPEX of a quench/temper line for this capacity was not researched.

---

## 6. Quality assurance: tests, standards and acceptance criteria

### Takeaway
Industry QC centres on:
- a **drop-ball test**, with most published practice at **10 m** height (vendor batch check: 6–12 balls, no break/spall; research rig: 10 m onto a curved line of 20 balls);
- sectioned-ball hardness traverses (surface vs volumetric HRC);
- marked-ball in-mill wear tests.

No source was found for a 3.5 m / 10,000–20,000-drop acceptance criterion.

### Cited Findings
- Vendor batch QC: 6–12 random balls per production batch dropped from **10 m**. Pass = "no breaking or spalling". — [911Metallurgist grinding ball wear & breakage tests](https://www.911metallurgist.com/grinding-ball-wear-breakage-impact-abrasion-tests)
- *Minerals* 14(3):220 (2024): the drop-ball test is "a common quality control procedure used in many grinding media manufacturing units". Rig: ball dropped **10 m** onto a line of **20 balls** in a curved section. Data are compiled as failed balls vs number of drops. — [MDPI Minerals 14/3/220](https://www.mdpi.com/2075-163X/14/3/220); [DOAJ record](https://doaj.org/article/cf3a7c2190d14ec7a604e3d36c261ed4)
- Historical USBM rig: 38 mm balls dropped **6.4 m** onto an anvil. — [CDC/USBM report](https://stacks.cdc.gov/view/cdc/10564/cdc_10564_DS1.pdf)
- Marked-ball wear test: ~100 h, with weighing every 20 h. — [911Metallurgist wear factors](https://www.911metallurgist.com/?p=1613488)
- Hardness reporting convention: **average surface and average volumetric (cross-section) HRC**, with individual readings allowed outside the band. — [Molycop grinding balls](https://www.molycop.com/products-and-services/consumables/grinding-media/molycop/grinding-balls)
- XRD is used to measure residual stress in grinding balls (Camurri). — [Scilit record](https://scilit.net/publications/24c64457b6e6f14ea7d96e7fd26af7d1)
- ASTM A255-20a is the hardenability standard (Jominy plus calculated DI). — [ASTM A255-20a](https://standards.iteh.ai/catalog/standards/astm/6e09912a-2776-4bdc-8c21-22893cd46a6a/astm-a255-20a)

### Inferences — draft acceptance criteria (synthesis; thresholds are proposals, not sourced standards)

| Item | Test / standard | Proposed acceptance (Grade L Ø70–90 / Grade S Ø25–50) |
|---|---|---|
| Chemistry | OES per heat | Within grade window; Ti/N ≥ 3.4 (B grade); P, S ≤ 0.025; N ≤ 100 ppm |
| Surface hardness | HRC, 2 flats ground ≥1 mm | 58–63 / 60–65 HRC |
| Volumetric hardness | Sectioned ball, HRC traverse at 0, ¼R, ½R, ¾R, R (as Molycop "volumetric") | Avg ≥ 56 / ≥ 59 HRC; core ≥ 52 / ≥ 56 HRC; surface–core ΔHRC ≤ 6 / ≤ 4 |
| Retained austenite | XRD per ASTM E975 at ¾R and core | ≤ 10 % (target ≤ 8 %) |
| Microstructure | Optical/SEM | Tempered martensite ± lower bainite; no grain-boundary carbide network, no pearlite at ≥ ½R; PAGS ASTM E112 ≥ 7 |
| Residual stress | XRD sin²ψ on surface (Camurri method) | Surface compressive (≤ 0 MPa; target −100 to −300 MPa) |
| Toughness | Charpy (unnotched/U) from ball core | Supplier practice ≥ 12 J/cm² (catalog claim); propose ≥ 15 J/cm² Grade L |
| Drop-ball | 10 m rig (MDPI Minerals 2024 type) per lot | 6–12 balls/lot, no breakage/spall (vendor practice); qualification run to ≥ X drops to first failure, set vs Type A baseline |
| Internal soundness | UT on bar (or sample balls) | No central bursts or pipe; reject laps |
| Surface cracks | MPI / eddy current, 100 % optional for Ø ≥ 70 | No quench cracks |
| Field | Marked-ball test, ≥ 100 h, both compartments | Wear ≤ 45 g/t; breakage ≤ 0.8 % (equal to Type A) |

### Gaps
- The 3.5 m drop height and the "≥10,000–20,000 drops" criterion were **not found** in any accessible source.
- No ASTM G65 / pin-on-disk data for grinding-ball steels were found in this session. The specific limits of GB/T 17445, YB/T 091 and AS 1981 were not retrieved.
