# Case 02: Separating Sn from Pb in crude solder from TV boards, and refining the tin toward LME grade

Scope note: the web search could not reach PMC, Springer or ScienceDirect full texts (bot checks or paywalls). Many numbers below therefore come from abstracts, search snippets, Europe PMC full text (one paper), patents and the LME PDF. Lines tagged **[textbook, no URL]** are standard metallurgical knowledge that should be checked against Wright *Extractive Metallurgy of Tin*, ASM Handbook or Ullmann's before being quoted as data. They sit under Inferences, not Cited Findings.

---

## 1. Flux mechanism: why flux raises metal collection but cannot change Sn/Pb

### Takeaway
Flux removes and dissolves the oxide skins (SnO/SnO2/PbO) that trap metal droplets in dross. More of both Sn and Pb therefore coalesces and drains into the collected pool. Flux does nothing to the Sn-Pb liquid itself, which is one fully miscible, near-ideal phase, so no partition of Sn against Pb can happen. That is why the case data show Sn +26.1% and Pb +28.3% (almost equal) while Sn/Pb stays at about 1.10 → 1.08.

### Cited Findings
- Dross on molten solder is described as "pockets of good solder" surrounded by a crust-like envelope of tin and lead oxides. Dross also holds flux residues and contaminants, and part of it forms from unoxidised solder — [US 5,755,889 Solder recovery method](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5755889)
- Simply heating dross to recover solder is called "relatively inefficient… barely economic". Heating plus compression to rupture the oxide shell is projected to recover ≥60%, probably >75%, of the solder held in dross (patent claim, not plant data) — [US 5,755,889](https://patents.google.com/patent/US5755889A/enFirst)
- Proposed flux chemistry (presented by the patent as a presumed mechanism): ZnCl2 reacts with tin oxide to form tin chloride plus zinc oxide, which "corrodes and breaks the oxide film on the Pb–Sn solder". In rosin fluxes with NH4Cl, tin oxide is converted to tin abietate, which dissolves in the molten rosin — [US 6,630,036 Flux for Pb-free Sn-based solders](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6630036)
- Molten salts from flux and dross mixtures can be melted to "draw off free metal". The salts are then dissolved, and ZnCl2 and lead salts are recovered — [US 4,756,889](https://patents.google.com/patent/US4756889)
- A thermal recovery patent heats boards to at least the solder melting point so the molten solder flows off and is collected; vibration or brushing aids separation — [US 6,641,712 Recovery of tin/tin alloys/lead alloys from PCBs](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6641712)
- MIVM modelling of Pb-Sn shows α(Pb-Sn) ≪ 1 in the sense that Pb enriches in the vapour and Sn stays in the liquid. The activity coefficients are modelled as a continuous single-liquid solution — [You, Kong et al., Mater. Res. Express 2021 (DOAJ)](https://doaj.org/article/583dd2e36aca4f508de9ebc857d15c27); [Kong et al., MMTB 2012, DOI 10.1007/s11663-012-9726-3](https://link.springer.com/article/10.1007/s11663-012-9726-3)

### Inferences
- **Mechanism chain:** board heating in air produces SnO/SnO2 and PbO skins → droplets cannot coalesce and are trapped in dross → flux (chloride or rosin plus activator) dissolves or converts the oxide (oxide → chloride or abietate) and wets the droplets → lower metal/oxide interfacial tension and higher droplet coalescence → more metal reports to the collected pool. The metal released is solder of the same Sn/Pb ratio, so Sn and Pb rise by about the same factor (+26.1% vs +28.3%) and Sn/Pb barely moves (1.10 → 1.08).
- **Why flux cannot separate Sn from Pb [textbook, no URL]:** liquid Sn-Pb is completely miscible with small negative or near-zero deviation from Raoult's law. With only one liquid phase, flux cannot partition Sn against Pb. Separation needs a property difference used outside the flux step: vapour pressure (vacuum distillation), electrochemistry (electrorefining), solid-liquid partition (crystallisation), or oxygen or chlorine affinity (Harris or chlorination).
- **Ellingham ordering [textbook, no URL]:** oxide stability rises Al2O3 ≫ ZnO > SnO2 ≈ SnO > PbO at 300–1000 °C. Al and Zn oxidise first, Sn next and Pb last. Under mildly oxidising conditions Sn oxidises preferentially to Pb, so Sn is lost to dross a little more than Pb. This explains a small run-to-run drift in Sn/Pb and a Pb-enriched metal (measured Sn/Pb ≈ 1.08–1.10 vs about 1.5 for 60/40 and 1.70 for 63/37).
- **Why the Pb enrichment relative to Sn63/Pb37 (eutectic 61.9 wt% Sn at 183 °C) [textbook, no URL]:** (a) selective Sn oxidation to SnO2 dross as above; (b) Sn consumed into Cu6Sn5/Cu3Sn intermetallics at pads and component leads, which stay on the board or are filtered out as solids; (c) TV boards may also carry Pb-rich solders (e.g. Sn5Pb95 high-melt solder for some components, or wave-solder dross-enriched alloy), which have not been confirmed for this feed. Note also that the "normalised" analysis includes 10–15% Al, so the absolute Sn and Pb numbers are diluted. Only the ratio is meaningful.
- **Flux effects on the impurities fit oxide chemistry:** Zn −52.8% and Al −24.7% with flux means chloride fluxes chlorinate or flux Zn and Al (both strong chloride and oxide formers) into slag, which is the same principle as NH4Cl/ZnCl2 drossing. Fe +41.2% probably reflects more steel-part contact or wetting, or more FeSn2 particles carried with the extra metal. Single samples, so not statistically robust.

### Gaps
- No peer-reviewed paper was found quantifying flux effect on Sn/Pb collection from TV boards specifically. Interfacial-tension values for solder/oxide/flux were not retrieved.
- Quantitative ΔG° values for the Ellingham comparison were not retrieved from a citable URL (use HSC, FactSage or Wright).

---

## 2. Why Al (~10–15%) and Cu (~5%) appear in the "solder"

### Takeaway
Al is almost certainly physically entrained (heat-sink fins, electrolytic-capacitor cans, shields) rather than dissolved. Cu comes from dissolved pad and lead copper plus Cu-Sn intermetallic particles. Both are mostly solids at about 250–350 °C, so they can be removed by liquation or filtration before any Sn/Pb separation.

### Cited Findings
- Waste Al heat sinks from PCBs are a recognised co-stream. One study used them as a reductant to cement Sn and Pb from HCl leach, recovering 97% Sn and 94.9% Pb, and the regenerated alloy melted at 184.76 °C — [J. Hazard. Mater. 2020 record via UTB catalogue](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c369t-9b4e47aa112b0b0e389b8295cc8d308ea29562813f2ce884ac18ec27de81cc423/Details)
- Selective dissolution of solder is preferred in one study because Cu dissolves too if the leachant is not selective. This shows Cu co-reporting is a general problem in solder recovery — [Electrochem. Soc. abstract](https://www.electrochem.org/dl/ma/203/pdfs/2374.pdf) (attribution from search summary that called it "a Cambridge study"; URL match not verified)
- Metallo/Aurubis patent: Cu, Ni, Fe, Zn and Al "can form intermetallic compounds" that foul vacuum-distillation equipment. Hence the limits before distillation: Ni, Fe, Zn and Al each ≤0.1 wt% (preferred Fe ≤0.003%, Ni ≤0.0010%, Zn ≤0.0001%, Al ≤0.0001%), and Cu 1–5000 ppm — [US 11,839,938 B2 (Metallo Belgium → Aurubis Beerse)](https://patents.google.com/patent/US11839938)

### Inferences
- **[textbook, no URL]** Al solubility in liquid Sn and Pb at 250–400 °C is low. In Pb it is essentially immiscible; in Sn the Sn-Al eutectic is at about 228 °C with about 0.5 wt% Al. So 10–15% Al cannot be dissolved and must be entrained metal pieces or particles. Al melts at 660 °C, above the dismantling furnace temperature.
- **[textbook, no URL]** Cu solubility in liquid Sn rises steeply with temperature (Sn-Cu eutectic about 0.7–0.9 wt% Cu at 227 °C, several % at 400 °C). On cooling, Cu precipitates as Cu6Sn5 needles or rods, which can be liquated or filtered. Fe forms FeSn2, and Ni forms Ni3Sn4, by the same mechanism.
- The measured Cu at about 5% is far above the eutectic solubility. Most Cu is therefore intermetallic particles or entrained Cu wire or leads. This removes Sn along with Cu (Cu6Sn5 is about 61 wt% Sn), so aggressive Cu removal by liquation carries a Sn penalty that dross recycling must recover.

### Gaps
- No TV-board-specific characterisation (SEM-EDS) of the collected solder was found, so the entrainment vs intermetallic split is inferred.

---

## 3. Pre-treatment: liquation, drossing (Cu, Zn, Al, Fe) and achievable residuals

### Takeaway
Industrial practice (Metallo/Aurubis) runs staged cooling drossing (500 °C → 334 °C), then NaOH for Zn and Al, then elemental S for Cu, with Cu brought from 1.6% to 38 ppm and Zn to 16 ppm before vacuum distillation. This gives a well-documented template for the pre-treatment of the case's Sn-Pb-Al-Cu feed.

### Cited Findings
- Metallo cleaning sequence for crude solder before vacuum distillation, with the example result:
  1. Feed at ≥500 °C.
  2. Cool to about 500 °C and skim the first dross, then cool to 334 °C and skim the second dross. This removes most Cu as intermetallic dross.
  3. Add solid NaOH to bind Zn (likely as Na2ZnO2) and skim.
  4. Add elemental S at about 130% of stoichiometry relative to Cu (preferred 110–125%) to form Cu sulfide dross.
  5. Add more NaOH to bind residual S, scatter granulated S to ignite the evolved H2, and add sand (≤5 wt% of the NaOH) to stiffen the dross, then skim.

  **Result: Cu 1.6176% → 38 ppm; Zn → 16 ppm.** Starting Fe was 44 ppm and Ni 11 ppm — [US 11,839,938 B2](https://patents.google.com/patent/US11839938)
- In a tin refining sequence, Al is removed with NaOH (dross), then elemental S lowers Cu and removes remaining NaOH — [US 11,913,091 Tin production…Sn, Pb, Ag, Sb](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11913091)
- Classic aluminium drossing of tin: adding metallic Al plus an oxidising medium removes Cu, As and Sb as surface crusts, reducing combined Sb+As+Cu from 0.28% to 0.01% — [US 1,609,967 Process of refining tin](https://patents.google.com/patent/US1609967A/en)
- Tin-bearing skims are re-treated by liquation to recover entrained tin — [US 1,609,967](https://patents.google.com/patent/US1609967A/en)
- Zn treatment of Pb-Sn alloys largely removes As and Cu. Chlorine converts Sn, Sb and As into volatile chlorides (older patent art) — [US 1,957,837 Purifying lead, tin and Pb-Sn alloys](https://patents.google.com/patent/US1957837A/en); [US 2,061,994](https://patents.google.com/patent/US2061994)
- Lab study on Sn-Pb alloy (53–60% Sn): **decopperising before vacuum distillation is required** to reach grade O1 tin at ≥90% direct extraction. Without it, the route only gave O3 grade (99.5% Sn, 0.009% Pb) at about 68% yield — ["Processing a Sn–Pb Alloy to Produce Tin" (ProQuest 2644407865), via search abstract](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2644407865)

### Inferences
- **Proposed stage 0, mechanical (case-specific):** hold the collected metal at about 250–300 °C (above the Sn-Pb liquidus, well below Al melting). Liquate and skim or sieve the solid Al pieces and coarse intermetallics, or filter through steel mesh or ceramic foam, or centrifuge. The 10–15% Al should drop to the solubility level (<0.5%) here. Return the Al scrap as an Al product (secondary-Al smelter) and re-melt any wet skims.
- **Proposed stage 1, drossing:** follow the Metallo sequence. (a) Staged cooling to about 330 °C for Cu6Sn5/FeSn2/Ni3Sn4 dross; (b) NaOH (± NaNO3) for Zn and residual Al; (c) S (110–130% stoichiometric to Cu) for Cu to tens of ppm; (d) NaOH or sand finish. Alternatively, NH4Cl/ZnCl2 chloride drossing for Zn and Al, the same chemistry as the flux effect seen in the case data.
- The tin penalty of liquation and drossing (Sn locked in Cu6Sn5 and SnO2 skims) should be estimated at a few percent of input Sn and recycled to a reduction or smelting step. The figure should be quoted as an assumption, because no TV-solder-specific number was found.

### Gaps
- No cited residual levels for Al after NaOH drossing (only the Metallo spec ≤0.1%, preferred ≤1 ppm).
- No cited Sn loss per drossing step.

---

## 4. Vacuum distillation of Pb-Sn alloys

### Takeaway
Pb is far more volatile than Sn, so vacuum distillation at about 950–1150 °C and ≤20 Pa sends Pb (with As, Sb, Bi partly) overhead and leaves Sn in the residue. Kunming (KUST) work shows only 0.05–0.09 wt% Sn in the Pb condensate. Industrially, Metallo/Aurubis runs continuous solder distillation at 982 °C and 1.2 Pa. Distillation alone usually does not reach Pb ≤0.05% in the tin. Multi-stage distillation (Chinese patent target ≤0.005% Pb) or a finishing step (electrorefining, crystallisation) is needed.

### Cited Findings
- **Kong Lingxin, Yang Bin, Xu Baoqiang, Li Yifu et al. (2012):** "Application of MIVM for Pb-Sn System in Vacuum Distillation", *Metall. Mater. Trans. B*, DOI 10.1007/s11663-012-9726-3. Activity coefficients from MIVM were used to predict VLE. Experiments at 1173 K and 1273 K gave **Sn in the vapour (Pb condensate) of 0.085 wt% and 0.052 wt%** respectively, and Sn in the vapour rose with temperature and time — [Springer](https://link.springer.com/article/10.1007/s11663-012-9726-3) (abstract via search snippet)
- **You, Kong et al. (2021, Mater. Res. Express):** modified MIVM gives α(Pb-Sn) ≪ 1 in their definition, so Pb enriches in the vapour and Sn in the liquid — [DOAJ](https://doaj.org/article/583dd2e36aca4f508de9ebc857d15c27)
- **Metallo/Aurubis industrial practice:** continuous vacuum distillation of cleaned crude solder at an average of **982 °C and 0.012 mbar (1.2 Pa)**, run about 3 years continuously without intermetallic clogging. Claimed range: pressure ≤15 Pa (preferably ≤10, 5, 1, 0.7 Pa) and T ≥800 °C (preferably ≥850, 900, 930 °C). Overhead is mainly Pb and the bottom is mainly Sn. The claimed bottom (crude tin) carries **≥0.6 wt% Pb, typically up to 6%, upper limit 10% Pb**, so further Sn refining is required — [US 11,839,938 B2](https://patents.google.com/patent/US11839938)
- Patent literature generally gives solder vacuum distillation at ≤50 Pa absolute and ≥900 °C. Continuous operation risks insoluble solids (intermetallics) adhering to the equipment, hence the pre-treatment — [EP 3519599 A1](https://patents.google.com/patent/EP3519599A1/enExample); [US 12,202,076 Process for the production of crude solder](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12202076)
- **Co-production patent family (Chinese origin):** three vacuum-distillation steps in series separate Pb from Sn, targeting **refined tin ≤0.005% Pb**. A related variant adds Sb and gives crude tin >99% Sn — [USPTO 12,060,626 Co-production of lead and tin products](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12060626) (summary via search; full claims not read)
- **Sn-Pb alloy (53–60% Sn):** vacuum distillation (removing As, Sb, Pb) then sulfur treatment of the residue gave **O3 tin: 99.5% Sn, 0.009% Pb, about 68% metal yield**. O1 at ≥90% direct extraction requires prior decopperising — [ProQuest 2644407865 abstract](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2644407865)
- Lab vacuum-induction removal of Pb from Sn at **1100 °C, 20 Pa, 7.5 h** — [US 9,708,689 Isotope displacement refining / low-alpha tin](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9708689)
- Crude tin vacuum distillation: **residue grade 98.67% Sn (not retention); Sn direct yield 97.60–97.80% at 1473 K, 99.41–99.99% at 1173 K; 84% As removal** (corrected 2026-12-03) — [Mater. Trans. 59(2), J-STAGE](https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en). A separate crude-tin study found that extending distillation to 150 min raised residue Sn from about 91.6% to 96.2% — [x-mol record](https://www.x-mol.com/paper/1511956693923192832)
- Kunming group (news summary, secondary): solder on PV ribbon was liquated off copper at **450 °C**, then Pb was removed by vacuum distillation at **1150 °C**, leaving Sn (and Cu). The claimed value is about 80,000 CNY recovered per tonne of ribbon. This is unverified and the primary paper was not found — [The Cool Down](https://www.thecooldown.com/?p=570243)
- Dai Yongnian (1988, TMS) reviews vacuum distillation of crude tin and Pb-Sn alloys. He lists advantages of high metal recovery, impurities recovered in metallic state, simple flowsheet, low environmental impact and low operating cost, and covers T, vacuum, furnace type and time. The full text, with energy figures, was not accessible — [OneMine](https://onemine.org/documents/separation-of-various-elements-in-crude-metal-or-alloy-during-vacuum-distillation)
- Overview of the vacuum distillation principle for metals — [Total Materia](https://www.totalmateria.com/articles/metal-vacuum-distillation-process-1)

### Inferences
- **[textbook, no URL]** Pure-element vapour pressures at about 1000 °C: Pb is about 10^1–10^2 Pa, Sn is about 10^-3–10^-2 Pa, a ratio of roughly 10^4. The separation coefficient β = (γPb·p*Pb)/(γSn·p*Sn) ≫ 1 (about 10^3–10^5 across compositions). This explains Sn in the condensate of only about 0.05–0.09%, so Pb product quality is easy and Sn recovery to the residue is high (>98%). The hard part is the last fraction of Pb in the residue, because Pb activity drops as its concentration falls.
- **Expected numbers for the case (stage 2):** feed of decontaminated solder at Sn/Pb ≈ 1.1. Use 950–1100 °C, 1–20 Pa, single or two-stage. Residue (crude Sn) at about 94–99.5% Sn (≤0.6–6% Pb, per Metallo), Sn recovery to the residue ≥98% (J-STAGE direct yield 97.6–99.99%, 1473–1173 K), and condensate Pb about 99.9% with Sn ≤0.09%. Three stages in series can reach ≤0.005% Pb (patent claim).
- The Pb condensate is a saleable product (Pb refined toward 99.97–99.99% by standard caustic or Harris softening), which helps the economics.

### Gaps
- **Energy (kWh/t) and industrial furnace capacities for KUST vacuum furnaces were not retrieved.** The Dai 1988 full text and Chinese-language papers are needed. The figure often quoted in the Chinese literature for continuous vacuum furnaces (several hundred to about 1000 kWh/t; capacity 5–20 t/d per furnace) is unverified, so do not quote it without a source.
- The numeric value of β for Pb-Sn at specific T and composition was not extracted (it sits in the MMTB 2012 full text).

---

## 5. Electrorefining of tin

### Takeaway
Electrorefining is the finishing step that reaches LME grade. Noble impurities (Sb, Bi, Ag, Cu, As) go to slime at more than 93%, and base metals (Al, In, Zn, Fe) stay in the electrolyte. Pb behaviour depends on the electrolyte. In sulfate (H2SO4 + cresol/phenol-sulfonic acid) electrolytes Pb forms insoluble PbSO4 in the slime, which is why sulfate is used to strip Pb from tin. In fluosilicate Pb co-deposits, which is used for producing solder rather than pure tin. MSA gave 99.914% Sn vs 99.322% in H2SO4 at 3 A/dm² in one study.

### Cited Findings
- **Crude solder electrorefining in H2SiF6 (Yang Y. et al., 2025, *Materials* 18(17):4122, DOI 10.3390/ma18174122):** electrolyte H2SiF6 200 g/L, Sn²⁺ 50 g/L, Pb²⁺ 20 g/L, with gelatin and sodium lignosulfonate replacing bone glue and β-naphthol. Run at 100 A/m², 35 °C, 120 h. Results:
  - current efficiency 97.8%
  - average cell voltage 0.24 V
  - **energy about 98 kWh/t**
  - cathode **Sn+Pb 99.98%** (Bi 0.0012%, Sb 0.003%, As 0.0019%, Ag 0.00069%)
  - Sn to cathode 81.2%, Pb to cathode 75.2%
  - **>93.3% of Sb, Bi, Ag, Cu and As to anode slime; >90.6% of In and Al to electrolyte**
  - electrolyte Sn rose 50 → 54.7 g/L and Pb 20 → 22.38 g/L

  In fluosilicate, Pb **co-deposits** (product is refined solder, not tin) — [Europe PMC full text](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12429588/fullTextXML)
- In crude Sn-Pb solder, elements with potentials more positive than Sn (Sb, Bi, Ag, etc.) "remain unreacted and are retained in the anode slime" — [search summary of PMC12429588](https://pmc.ncbi.nlm.nih.gov/articles/PMC12429588)
- **Electrolyte comparison (2015):** tin purity after electrorefining at 3 A/dm² was **99.322 wt% in H2SO4** and **99.914 wt% in methanesulfonic acid (MSA)**. HCl was also studied. Sludge and slime on the anode surface gradually reduced current efficiency — [Son et al., Archives of Metallurgy and Materials / AMM 2015 (BazTech PDF)](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-80cc5b0e-f5a3-4a9c-be4f-9ffe9e2f4710/c/Son_Study__AMM-2_2015.pdf)
- Sulfate tin baths use phenol- or cresol-sulfonic acid plus organic additives (e.g. 60 g/L phenol sulfonic acid + 2 g/L ethoxylated naphthol sulfonic acid) to suppress dendrites. Cresol-sulfonic agent is made from cresol plus an equimolar amount of H2SO4 — [finishing.com forum (practitioner)](https://finishing.com/409/62.shtml); [US 2,156,427 Electrodepositing tin](https://patents.google.com/patent/US2156427); [US 1,987,749](https://patents.google.com/patent/US1987749)
- Early patent on electrolytic tin refining — [US 874,707](https://patents.google.com/patent/US874707A/en)
- Pb-based anodes in H2SO4 form PbO2, which converts to PbSO4 when idle and spalls. The particles can be carried to the cathode as impurity, a relevant mechanism for PbSO4 slime contamination of cathodes in sulfate tin refining — [US 4,512,866 Ti-Pb anode](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4512866)

### Inferences
- **[textbook, no URL]** E°(Sn²⁺/Sn) = −0.137 V and E°(Pb²⁺/Pb) = −0.126 V differ by only about 11 mV. In any electrolyte where both are soluble (fluosilicate, fluoborate, MSA, HCl), Pb and Sn co-dissolve and co-deposit, so electrorefining **cannot** remove Pb from tin there (confirmed by the H2SiF6 data, where Pb went to the cathode). Pb rejection needs a sulfate electrolyte, where Pb²⁺ precipitates as PbSO4 (Ksp about 10^-8) in the anode slime. Typical sulfate tin refining conditions in the literature are H2SO4 about 50–100 g/L, Sn²⁺ about 20–40 g/L, cresol/phenol-sulfonic acid plus gelatin/β-naphthol, 80–150 A/m², 25–40 °C, and cell voltage about 0.2–0.4 V. **These are unverified and should be checked against Wright or Ullmann's.**
- **Anode Pb tolerance:** high Pb anodes (e.g. vacuum-distillation residue with 1–6% Pb) form thick PbSO4 slime layers that passivate the anode and raise cell voltage. This is a practical argument for vacuum distillation (or crystallisation) **before** electrorefining, to bring Pb to ≤1–2% (inferred; no source found for an exact tolerance).
- Energy of about 100 kWh/t (H2SiF6, 0.24 V) is a reasonable order of magnitude for tin electrorefining. Sulfate cells running at higher voltage would be proportionally higher (inferred).
- Sn direct recovery to cathode per pass is about 81% (H2SiF6 study). The remainder sits in residual anodes (recycled) and in the electrolyte inventory, so overall stage recovery after anode-scrap recycle should be well above 95% (inferred).

### Gaps
- No primary source found with quantitative sulfate/cresol-sulfonic tin electrorefining data (Pb in cathode, energy) for Sn-Pb anodes.
- No source on maximum anode Pb content tolerated in sulfate tin refining.

---

## 6. Alternatives: crystallizer, Harris, chlorination, hydrometallurgy, fire refining

### Takeaway
The Yunnan-type continuous crystallizer (used in Chinese tin smelters) takes Sn with about 10% Pb down to about 0.05% Pb, making it the main non-electrolytic Sn-Pb separator. The Harris and oxidation/chlorination routes remove **Sn from Pb**, which is the opposite direction and useful only for cleaning the Pb product. Hydrometallurgy (HCl leach + Al cementation) recovers a regenerated Sn-Pb alloy, not pure tin.

### Cited Findings
- **Crystalliser:** tin alloy with about 10% Pb can be refined to about 0.05% Pb with the Yunnan crystalliser. The same source cautions that moving mechanical parts and high-pressure pumping of liquid metal are less suited to industrial metal purification. A Metallo patent instead uses a turning screw moving crystals countercurrent to the liquid, producing Sn-enriched crystals and a Pb-richer drain at each stage — [US 2022/0074022 A1 (crystalliser patent PDF)](https://patentimages.storage.googleapis.com/07/80/d7/a0dafdb193a9b4/US20220074022A1.pdf) (attribution from search summary; verify page)
- **Continuous reflux crystallisation refining of metals** — [US 4,043,802](https://patents.google.com/patent/US4043802A/enFirst)
- **Sn removal from Pb by oxidation and chlorination:** continuous process at **510–570 °C**, stirred, with O2 and Cl2 forming a Sn-rich dross that is settled off. The batch alternative is described as inflexible, inefficient, toxic and labour-intensive — [US 4,496,394 Continuous method of removing tin from lead](https://patents.google.com/patent/US4496394A/enExample)
- The WO 2020 family (CA 3126515) distils solder to a crude tin bottom stream and applies caustic softening to the lead — [CIPO 3126515](https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/3126515/summary.html)
- **Hydrometallurgy:** HCl leach of solder, then cementation with waste Al heat sinks, recovered 97% Sn and 94.9% Pb as an alloy that melts at 184.76 °C (i.e. near-eutectic solder, not tin) — [J. Hazard. Mater. 2020 record](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c369t-9b4e47aa112b0b0e389b8295cc8d308ea29562813f2ce884ac18ec27de81cc423/Details)
- Leaching studies for Cu and solder alloy recovery from shredded WPCB particles — [OSTI 22857934](https://www.osti.gov/biblio/22857934)

### Inferences
- **Option ranking for Sn-rich product from Sn/Pb ≈ 1.1 feed:**
  - Vacuum distillation: high recovery, about 99% Sn possible, clean Pb by-product.
  - Crystalliser: low energy, but needs feed on the Sn-rich side of the eutectic; the feed at about 52% Sn of metal is hypoeutectic (Sn < 61.9%), so first crystals would be Pb-rich. Distil first.
  - Electrorefining in sulfate: final polish to ≥99.9% Sn.
  - Harris (NaOH/NaNO3, about 400–500 °C [textbook]) or Cl2: only for removing Sn from the Pb product. As the main route it would destroy Sn as stannate or SnCl4.
- **Selective chlorination (SnCl4 volatilisation, bp 114 °C) [textbook]:** separates Sn from Pb (PbCl2 is involatile). It is chemically feasible but has a chlorine handling burden. Not recommended for an Indonesian SME recycler.
- **Simplest commercial option:** sell decontaminated Sn-Pb as a solder ingot (e.g. after adjusting to 60/40 with purchased Sn) or as "crude solder" to a smelter such as PT Timah, Thaisarco or Aurubis Beerse. This is the low-capex baseline against which full refining must compete.

### Gaps
- No quantitative data found for the Harris process (Sn recovery as Na2SnO3), chlorination energy or recoveries, or crystalliser throughput and energy.
- No published flowsheets found for PT Timah or Thaisarco treatment of secondary solder. Only Metallo/Aurubis is documented (via patents).

---

## 7. Industrial practice and LME specification

### Takeaway
LME tin (BS EN 610:1996 grade 99.85) is Sn ≥99.85% with Pb, Cu and Sb ≤0.050%, As and Bi ≤0.030%, Fe ≤0.010%, Al, Zn and Cd ≤0.0010%, total ≤0.150%. Metallo/Aurubis Beerse is the best-documented secondary-solder refiner: drossing, then continuous vacuum distillation, then separate refining of the Sn bottoms and Pb overhead to "prime products meeting international standards".

### Cited Findings
- LME Special Contract Rules for Tin, BS EN 610:1996 Grade 99.85 (% max unless stated):

  | Element | Limit (%) |
  |---|---|
  | Sn | 99.85 min |
  | Al | 0.0010 |
  | As | 0.030 |
  | Bi | 0.030 |
  | Cd | 0.0010 |
  | Cu | 0.050 |
  | Fe | 0.010 |
  | Pb | 0.050 |
  | Sb | 0.050 |
  | Zn | 0.0010 |
  | Total impurities | 0.150 |

  — [LME Chemical composition, Tin (PDF)](https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf)
- LME tin must be from an LME-approved brand in an approved warehouse, 5 t lot — [LME contract specifications](https://www.lme.com/metals/non-ferrous/lme-tin/contract-specifications); brand listing guidance — [LME Tin guidance notes](https://www.lme.com/-/media/Files/Physical-services/Brands/Listing-process/Tin-guidance-notes.pdf)
- Metallo (now Aurubis Beerse) flowsheet (patents): crude solder from its secondary smelter, then cooling/NaOH/S drossing, then continuous vacuum distillation (982 °C, 1.2 Pa). Bottoms are crude Sn (0.6–10% Pb) and overhead is crude Pb; both are refined to prime products, with no numeric purities given in the text read — [US 11,839,938 B2](https://patents.google.com/patent/US11839938); [US 12,202,076](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12202076)

### Inferences
- Note that LME brand listing also requires production history and approval. A small Indonesian recycler would more realistically target "≥99.9% Sn ingot meeting BS EN 610 / JIS / GB/T 728 Sn99.90" sold off-exchange, or sell crude tin or solder to PT Timah. This is a strategic point for the case.

### Gaps
- Thaisarco and PT Timah secondary-feed practice: no source found.
- Sodium stannate market data: not researched.

---

## 8. Impurity-removal map and proposed staged route (synthesis)

### Takeaway
A four-stage route is supported by the cited data:
1. Liquation/filtration at 250–350 °C (Al pieces, coarse Cu-Sn/Fe-Sn intermetallics).
2. Chemical drossing: cooling to about 330 °C, NaOH for Zn and Al, S for Cu to about 40 ppm.
3. Vacuum distillation at 950–1100 °C and 1–20 Pa (Pb + As/Sb/Bi partly overhead; Sn ≥98% to residue, about 94–99.5% Sn).
4. Sulfate electrorefining (Pb → PbSO4 slime; Cu, Ag, Bi, Sb, As → slime; Al, Zn, Fe → electrolyte) to ≥99.9% Sn.

A crystalliser can replace or supplement stage 4 for Pb.

### Cited Findings
- **Stage 2 residuals:** Cu 1.62% → 38 ppm, Zn → 16 ppm — [US 11,839,938](https://patents.google.com/patent/US11839938)
- **Stage 3:** Sn direct yield 97.6–99.99% at 1473–1173 K; 98.67% is residue grade ([J-STAGE](https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en)); Sn in Pb condensate 0.052–0.085% ([Kong 2012](https://link.springer.com/article/10.1007/s11663-012-9726-3)); residue Pb 0.6–10% in single-stage industrial practice ([US 11,839,938](https://patents.google.com/patent/US11839938)); ≤0.005% Pb with three stages ([USPTO 12,060,626](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12060626))
- **Stage 3 + S treatment without decopperising:** 99.5% Sn, 0.009% Pb, 68% yield ([ProQuest abstract](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2644407865))
- **Stage 4:** ≥93.3% Sb/Bi/Ag/Cu/As to slime, ≥90.6% Al/In to electrolyte, about 98 kWh/t, 97.8% current efficiency ([Yang 2025](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12429588/fullTextXML)); 99.914% Sn (MSA), 99.322% (H2SO4) ([Son 2015](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-80cc5b0e-f5a3-4a9c-be4f-9ffe9e2f4710/c/Son_Study__AMM-2_2015.pdf))
- **Crystalliser:** about 10% Pb → about 0.05% Pb ([US 2022/0074022 A1](https://patentimages.storage.googleapis.com/07/80/d7/a0dafdb193a9b4/US20220074022A1.pdf))

### Inferences
**Impurity-removal map** (main stage, then backup). Partly inferred from the cited behaviour above and from textbook thermodynamics:

| Impurity | Main removal stage | Mechanism | Backup |
|---|---|---|---|
| Al (10–15%) | S0 liquation/filtration | solid entrained metal, low solubility | S1 NaOH/NH4Cl dross; S4 → electrolyte |
| Cu (~5%) | S0/S1 cooling dross (Cu6Sn5), S1 sulfur (Cu2S) | intermetallic precipitation; sulfidation | S4 → slime |
| Fe | S0/S1 liquation (FeSn2) | intermetallic | S4 → electrolyte |
| Ni | S1 cooling dross (Ni3Sn4) | intermetallic | S4 → electrolyte/slime |
| Zn | S1 NaOH (Na2ZnO2) or chloride flux | oxidation/chlorination (high oxide/chloride stability) | S3 volatilises (high vapour pressure) |
| Ca | S0/S1 (oxide/slag, flux) | very stable oxide | — |
| Pb | S3 vacuum distillation (overhead) | volatility (β ≫ 1) | S4 sulfate → PbSO4 slime; crystalliser |
| Ag | S4 slime | noble | (stays with Sn in S3) |
| Bi | S3 partly (volatile); S4 slime | volatility, nobility | — |
| Sb | S3 partly; S4 slime | volatility, nobility | Al drossing (crusts) |
| As | S3 (84% removal in crude tin) | volatility | Al drossing; S4 slime |

- **Indicative mass balance per 1000 kg of collected crude "solder" (Y2 with flux: 434 kg Sn, 400 kg Pb):**
  - S0+S1: Al, Cu and Fe reject; Sn loss to intermetallics and dross is an assumption of about 5–10%, to be recycled.
  - S3: ≥98% Sn to residue.
  - S4: about 81% per pass, more than 95% with anode scrap recycle.
  - Overall direct Sn recovery about 80–88%. With recycling of dross and anode scrap it would be about 90–95%.

  All of this is an estimate assembled from stage figures from different feeds. Flag it as an assumption.
- Remaining risk for LME: Al and Zn limits of 0.0010% are very tight. Sulfate electrorefining (Al and Zn stay in electrolyte) plus the drossing steps is the only route in this set that can plausibly meet them, which is an inference from impurity behaviour. Ag, Bi, Sb and As were **not analysed** in the case feed, and Bi and Sb limits (0.030/0.050%) could be binding. Recommend the competitors flag this.

### Gaps
- No integrated, published flowsheet from TV-board solder to LME-grade tin with an overall recovery was found. The overall numbers above are a synthesis.
- Energy for stages S0–S3 (kWh/t) is not sourced. Only electrorefining (about 98 kWh/t, H2SiF6) is.
