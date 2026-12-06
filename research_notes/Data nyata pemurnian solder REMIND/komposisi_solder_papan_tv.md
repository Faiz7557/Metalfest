# Komposisi solder & logam minor pada PCB TV bekas (CRT/LCD) dan solder hasil desoldering — implikasi untuk pemurnian timah REMIND

Konteks model: umpan REMIND = solder mentah hasil desoldering 300 t/bulan papan TV → 7,5 t solder (yield 2,5%, asumsi brief). Terukur (ICP-MS/AAS, termasuk flux): Sn 43,4%, Pb 40,1%, Al 9,9%, Cu 4,6%, Zn+Ca+Ni+Fe 2,1%. Ag, Sb, Bi, As tidak diukur. Batas toleransi model untuk katoda kelas LME: Sb ≤0,29%, Bi ≤0,17%, As ≤0,17% umpan.

Catatan pencarian: ±21 panggilan alat. Beberapa artikel kunci (Springer 2026, ScienceDirect, ResearchGate) hanya bisa dibaca abstrak/cuplikannya; angka dari cuplikan ditandai.

---

## 1. Kandungan Ag, Sb, Bi, In, As terukur pada solder yang dipulihkan / didesolder dari PCB bekas

### Takeaway
Data terukur langsung untuk Ag/Sb/Bi/As pada solder hasil desoldering papan TV **sangat langka**; satu-satunya analisis multi-unsur yang ditemukan adalah skrap solder wave-soldering Sn60Pb40 (USBM 1976, n=2 lot): Ag 179 ppm, Sb 1.250 ppm, Bi <20–<200 ppm, Cu 1.350–1.900 ppm. Ini konsisten dengan Ag pada era Sn-Pb di kisaran ~0,02% — jauh di bawah ujung atas skenario model (0,3%).

### Cited Findings
- USBM Report of Investigations 8169 (Ferrell, 1976, AS): solder elektronik bekas nominal 60-40 Sn-Pb yang terkontaminasi selama wave soldering PCB; analisis 2 lot (ppm): **Lot 1 — Ag tidak ditentukan, Al <25, Au 1.785, Bi <200, Cu 1.900, Sb 1.250, Si 200, Zn 19; Lot 2 — Ag 179, Al <25, Au 2.361, Bi <20, Cu 1.350, Fe 244, Ni 68, Sb 1.250, Si <30, Zn 19**. Metode: Au dan Ag dengan fire assay; logam lain dengan XRF, AAS dan spektrografi. Penulis menyebut solder ini "fairly representative" dan mengandung "appreciable quantities of copper and silver and lesser amounts of Fe, Ni, Bi, Si, and Sb". — [USBM RI 8169 (PDF)](https://www.911metallurgist.com/wp-content/uploads/2015/02/Recovering-Gold-From-Scrap-Electronic-Solders.pdf)
  - Catatan: ini skrap bak solder pabrik (bukan desoldering papan bekas) dan dari elektronik AS 1970-an yang kaya Au (50–60 oz Au/ton); Sb 0,125% kemungkinan berasal dari spesifikasi Sn60Pb40 lama yang mengizinkan Sb.
- Studi elektrokimia 2026 (Springer, Mining, Metallurgy & Exploration): skrap solder dari PCB yang didismantle (dipisahkan dengan meja goyang/cyclofluid) berisi **62,1% Sn, 28,6% Pb, dan 9,3% logam lain sebagai pengotor**; juga dinyatakan "sekitar 60% Sn dan 25–30% Pb dengan sedikit logam lain". Rincian Ag/Sb/Bi tidak terlihat di cuplikan (artikel berbayar). — [Springer 2026](https://link.springer.com/article/10.1007/s42461-026-01602-3)
- Pirolisis vakum + sentrifugasi vakum PCB bekas: tetesan logam Pb-Sn dengan **kemurnian Sn+Pb ≈ 85,2%** dan perolehan Sn ≈ 75% pada 550 °C, 10 menit; residu dianalisis dengan EDS, ICP-AES dan ICP-MS. — [Zhou & Qiu, ResearchGate](https://www.researchgate.net/publication/45286127_Recovery_of_materials_from_waste_printed_circuit_boards_by_vacuum_pyrolysis_and_vacuum_centrifugal_separation)
- Pemisahan supergravitasi logam dari PCB bekas: hampir semua Au dan Ag terperangkap di fasa kaya-Cu/dendrit Cu, sedangkan Bi, Cd, In dan Sn masuk ke fasa kaya-Pb (Sb tidak disebut di cuplikan). — [Supergravity separation, ResearchGate](https://www.researchgate.net/publication/316780312_Supergravity_Separation_for_Recovering_Metals_from_Waste_Printed_Circuit_Boards)
- Disassembly PCB dengan udara panas + gaya sentrifugal: solder yang dipulihkan mengandung **<3 %wt kontaminasi** (dicek EDX) dan komposisinya mirip dross solder dari manufaktur PCB. — [ResearchGate 337843468](https://www.researchgate.net/publication/337843468_Disassembly_of_waste_printed_circuit_boards_using_air_heating_and_centrifugal_force)
- Dross solder timbal dari manufaktur PCB: fasa logam (±74% dross) = 59,36% Sn dan 40,44% Pb. — [Recycling of Lead Solder Dross, ResearchGate](https://www.researchgate.net/publication/251398470_Recycling_of_Lead_Solder_Dross_Generated_from_PCB_Manufacturing)
- Solder mentah (dari peleburan timah dan bijih Pb-Sn, **bukan** dari PCB; Tiongkok) yang direfining (Materials 2025, Tabel 1, %berat): Sn 74,358; Pb 21,178; Bi 2,028; Sb 1,814; In 0,259; Cu 0,178; Ni 0,0598; Ag 0,0527; As 0,0383; Zn 0,0029; Co 0,0027; Fe 0,002; Cd 0,001; Al 0,0007. — [Materials 18(17):4122](https://www.mdpi.com/1996-1944/18/17/4122)
- Paten US6641712B1: solder PCB standar ≈ 63% Sn / 37% Pb, atau 62% Sn / 36% Pb / 2% Ag. — [Google Patents US6641712B1](https://patents.google.com/patent/US6641712B1/en)

### Inferences
- Untuk solder era Sn-Pb, Ag ~0,01–0,02% (USBM Lot 2: 0,0179%) adalah titik acuan terukur terbaik; nilai 0,3% hanya masuk akal bila ada porsi signifikan solder SAC305 (3% Ag) atau Sn62Pb36Ag2 (2% Ag), atau bila Ag dari terminasi komponen (MLCC, resistor) ikut larut ke solder saat desoldering.
- Kemurnian Sn+Pb 83,5% pada umpan REMIND sebanding dengan 85,2% hasil pirolisis vakum/sentrifugasi (Zhou & Qiu) — artinya ±15% pengotor/non-logam wajar untuk solder hasil desoldering termal, bukan anomali.
- Sb 0,125% (USBM) adalah satu-satunya angka Sb terukur pada solder elektronik bekas; jauh di bawah toleransi model Sb ≤0,29%. Bi terukur <0,002–0,02%, jauh di bawah toleransi 0,17%.

### Gaps
- Tidak ditemukan analisis ICP Ag/Sb/Bi/As/In pada solder yang didesolder khusus dari papan TV (CRT/LCD), termasuk dari Indonesia, India, Thailand, Malaysia. Pencarian bahasa Tiongkok (废旧电路板 焊锡 成分 银 锑 铋) juga tidak menemukan data terukur — hanya paten dan forum.
- As tidak pernah dilaporkan dalam solder elektronik bekas yang ditemukan.
- Rincian "9,3% logam lain" pada studi Springer 2026 tidak dapat diakses.

---

## 2. Analisis papan utuh PCB TV (Sn, Pb, Ag, Sb, Bi, Cu, Al)

### Takeaway
PCB TV CRT (1980–2005, n=10 sampel komposit) rata-rata Sn 4,21%, Pb 3,15%, Ag 0,0215% (215 g/t), Cu 10,6%; Sn/Pb tidak berubah berarti sepanjang tahun → solder Sn-Pb konsisten. PCB/residu LCD TV: Pb 14,24 kg/t, Sn 10,87 kg/t, Ag 225,34 g/t.

### Cited Findings
- Adie dkk. (Environmental Technology 2017;38:1696–1701; Tsinghua + Nigeria): logam pada PCB TV CRT produksi 1980–2005, **10 sampel komposit**; rata-rata **Cu 10,6 ± 4,1%, Sn 4,21 ± 0,90%, Pb 3,15 ± 0,54%, Ag 0,0215 ± 0,0068%, Au 0,0068 ± 0,0049%**; "tidak ada perbedaan berarti komposisi Pb dan Sn sepanjang tahun" → solder Sn/Pb tidak berubah. — [PubMed 27673726](https://pubmed.ncbi.nlm.nih.gov/27673726/)
- Cu rata-rata berfluktuasi dari 5,10% (1980) ke 12,8% (pertengahan 1990-an), lalu menurun (kemungkinan lapisan Cu lebih tipis pada model baru). — [Mohsin dkk., arXiv 2406.16593](https://arxiv.org/pdf/2406.16593) (mengutip Adie dkk.)
- Studi lain PCB TV CRT 1975–2009 (Cu, Pb, Ni, Cr, Cd): tidak ada pola reguler 1975–1999; penurunan kadar teramati 2000–2009 (dikaitkan RoHS 2002/95/EC). — [ResearchGate 354143871](https://www.researchgate.net/publication/354143871_Metals_concentration_levels_in_printed_circuit_boards_of_discarded_cathode_ray_tube_television_trends_over_the_years)
- LCD TV (JSDEWES): kandungan logam non-ferro residu shredder LCD — **Pb 14,24 kg/t; Sn 10,87 kg/t; Ag 225,34 g/t**; data LCD TV = rata-rata aritmetik LCD CSP dan LCD SR. — [JSDEWES pid7.0312](https://www.sdewes.org/jsdewes/pid7.0312)
- PCB TV (studi liberasi logam, EPA HERO): Pb maksimum 2,26 ± 0,08 %berat pada PCB TV. — [EPA HERO 4896833](https://hero.epa.gov/reference/4896833/)
- PCB TV (studi Nigeria, "Characterization of Elements in the PCBs of Television"): Cu logam utama (28%) diikuti Sn, Zn, Pb dan Al (3–5%). — [ResearchGate 342438499](https://www.researchgate.net/publication/342438499_Characterization_of_Elements_in_the_Printed_Circuit_Boards_of_Television_to_Enhance_Managing_E-Waste_through_Resource_Recovery_Characterization_of_Elements_in_the_Printed_Circuit_Boards_of_Television_)
- PCB dari berbagai EEE: Au hingga 316 g/t, Ag hingga 636 g/t. — [Waste Management 2018, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0956053X18300801)
- Ag meningkat dari 0,016% pada PCB menjadi 3,118% pada komponen resistor → Ag pada papan terkonsentrasi di komponen, bukan solder. — cuplikan pencarian dari [ResearchGate: Recovery of Sn, Ag and Cu from Waste Pb-Free Solder](https://www.researchgate.net/publication/273271621_Recovery_of_Sn_Ag_and_Cu_from_Waste_Pb-Free_Solder_Using_Nitric_Acid_Leaching) (atribusi ke artikel ini belum terverifikasi; cuplikan muncul dalam hasil yang sama)

### Inferences
- **Batas atas Ag di solder (neraca massa):** bila seluruh Ag papan (0,0215%) masuk ke solder, Ag solder = 0,0215/2,5 = **0,86%** (yield 2,5%) atau 0,0215/7,4 ≈ **0,29%** (bila seluruh Sn+Pb papan = solder). Karena sebagian besar Ag ada di kontak/terminasi komponen (bukan di solder Sn-Pb) dan supergravitasi menunjukkan Ag ikut fasa Cu, nilai realistis jauh di bawah batas ini.
- Rasio Pb/Sn di LCD TV (14,24/10,87 = 1,31) lebih tinggi daripada CRT TV (3,15/4,21 = 0,75); bila benar, papan LCD dalam sampel itu masih didominasi Sn-Pb dan Pb dari sumber lain (mis. kaca/komponen).
- Sb dan Bi tidak dilaporkan pada analisis papan TV utuh yang ditemukan → tidak bisa dihitung batas atasnya dari neraca massa.

### Gaps
- Tidak ditemukan data Sb, Bi, As pada PCB TV utuh. Metode analitik Adie dkk. (digesti/ICP) tidak terlihat di abstrak.
- Data UNU/ITU Global E-waste Monitor per komposisi material TV tidak sempat diakses.

---

## 3. Fraksi massa solder pada papan TV & hasil desoldering — apakah 2,5% realistis?

### Takeaway
Literatur menyebut solder Pb/Sn = 4–6% berat papan; neraca Sn+Pb papan TV CRT (7,36%) memberi batas atas ~7%. Desoldering hanya memulihkan 32–94% solder (bergantung jenis papan). Yield 2,5% berarti perolehan ~35–60% dari total solder → **realistis-konservatif** untuk papan TV yang berat (transformator, heatsink, substrat kertas-fenolik).

### Cited Findings
- Kandungan solder Pb/Sn tipikal pada skrap PCB = **4–6% berat papan asal**. — [Luda, InTech "Recycling of Printed Circuit Boards"](https://www.intechopen.com/chapters/18491)
- Disassembly udara panas + sentrifugal: perolehan solder **hingga 94 %wt untuk PS-PCB (power supply) dan 32 %wt untuk ME-PCB (memory)**; kontaminasi <3 %wt. — [ResearchGate 337843468](https://www.researchgate.net/publication/337843468_Disassembly_of_waste_printed_circuit_boards_using_air_heating_and_centrifugal_force)
- Pirolisis vakum + sentrifugasi: perolehan Sn ≈ 75%. — [Zhou & Qiu, ResearchGate](https://www.researchgate.net/publication/45286127_Recovery_of_materials_from_waste_printed_circuit_boards_by_vacuum_pyrolysis_and_vacuum_centrifugal_separation)
- Literatur lain melaporkan laju lepas komponen >95% dan perolehan solder >90%, tanpa memperhitungkan solder yang tertinggal di komponen. — cuplikan [ResearchGate 326526069 (WPCB Disassembly and Desoldering Approach)](https://www.researchgate.net/publication/326526069_Waste_Printed_Circuit_Board_WPCB_Recovery_Technology_Disassembly_and_Desoldering_Approach)
- Desoldering selektif kimia (HBF4 2,5 mol/L + H2O2 0,4 mol/L, 35 menit): pelarutan Sn 99,91% dan Pb 90,66%; sambungan solder Pb-Sn 40/60. — [ResearchGate 280712513](https://www.researchgate.net/publication/280712513_Selective_Desoldering_Separation_of_Tin-Lead_Alloy_for_Dismantling_of_Electronic_Components_from_Printed_Circuit_Boards)
- Disassembly udara panas (Chen dkk., ES&T 2013, Tiongkok): kondisi optimal preheat 120 °C, sumber panas 260 °C, inkubasi 2 menit. — [eScholarship, ES&T 47(21)](https://escholarship.org/uc/item/57p1d985)
- PCB TV CRT: Sn 4,21% + Pb 3,15% = 7,36% berat papan. — [PubMed 27673726](https://pubmed.ncbi.nlm.nih.gov/27673726/)

### Inferences
- Sn63Pb37 pada papan dengan Sn 4,21% → solder-ekuivalen ≈ 6,7%; dari Pb 3,15% → ≈ 8,5% (Pb juga dari sumber non-solder). Jadi total solder pada papan TV CRT ≈ 5–7%; yield 2,5% ≈ 35–50% perolehan, sejalan dengan rentang 32–94% (hot-air/sentrifugal).
- Bila REMIND menghitung yield per massa "papan + komponen" (bukan papan telanjang), 2,5% makin wajar karena massa komponen besar (trafo flyback, heatsink Al) masuk penyebut.
- Rentang sensitivitas yang dapat dibela: 1,5–4% (yield desoldering 25–60% dari 5–7% solder).

### Gaps
- Tidak ditemukan pengukuran yield desoldering khusus papan TV (CRT maupun LCD), baik dengan bath cair, infrared, maupun sentrifugal.

---

## 4. Paduan solder TV 1990–2015 dan pangsa solder mengandung Ag

### Takeaway
Era CRT memakai Sn63Pb37/Sn60Pb40 (tanpa Ag, kecuali Sn62Pb36Ag2 khusus). Pasca-RoHS (2006), wave soldering produk konsumen yang sensitif biaya beralih ke SnCu/SN100C/low-Ag (≈0–0,3% Ag), sedangkan SAC305 (3% Ag) dominan di reflow SMT. Tidak ditemukan data pangsa per alat TV yang andal.

### Cited Findings
- Solder PWB umumnya kombinasi 70Sn/30Pb, 60Sn/40Pb atau 63Sn/37Pb; solder Ag-Sn dipakai pada aplikasi tertentu. — cuplikan paten [US 9215813](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9215813)
- Sn62Pb36Ag2 disebut sebagai solder PCB standar di samping Sn63Pb37. — [Google Patents US6641712B1](https://patents.google.com/patent/US6641712B1/en)
- Pasar wave solder terfragmentasi: pot SAC305 diganti SN100C, SACX, K100LD, dan SnCu pada aplikasi paling sensitif biaya. — [AIM, "Solder alloy fragmentation" (PDF)](https://mx.gotopac.com/media/pdf/articles/aim-solder-alloy-fragmentation.pdf)
- Wave soldering volume tinggi sering memakai SnCu atau paduan low-Ag untuk menekan biaya perak. — [NextPCB lead-free solder guide](https://www.nextpcb.com/blog/lead-free-solder-material-guide)
- Riset pasar (tidak terverifikasi, angka saling bertentangan): SAC 62% vs Sn/Cu 24%; SAC305 55–60% volume; SAC305 >65% pasar pasta 2023. — [Gitnux](https://gitnux.org/soldering-industry-statistics/); [Mordor Intelligence](https://www.mordorintelligence.com/industry-reports/solder-materials-market)
- Kester: kasus validasi SAC305 dan solder berbasis SnCu untuk SMT, wave dan hand soldering. — [Kester case study (PDF)](https://www.kester.com/Portals/0/Documents/Knowledge%20Base/Case-Study-on-the-Validation-of-SAC305-and-SnCu-based-Solders-in-SMT-Wave-and-Hand-Soldering-at-the-Contract-Assembler-Level.pdf)
- ASTM B32 (spesifikasi solder) aktif versi B32-20. Cuplikan baris Sn63: "62.5–63.5 Rem 0.50 0.015 0.08 0.001 0.005 0.25 0.03 0.02 0.005" dan Sn60: "59.5–61.5 Rem 0.50 0.015 …" — **header kolom tidak terlihat**, jadi pemetaan ke Sb/Ag/Bi/As belum terverifikasi. — [ASTM B32-20 store](https://store.astm.org/b0032-20.html); [Scribd copy ASTM B32](https://www.scribd.com/document/611395678/astm-b32)

### Inferences
- **Uji silang dengan komposisi REMIND:** rasio Sn/Pb terukur = 43,4/40,1 = 1,08, lebih rendah dari Sn63Pb37 (1,70) dan Sn60Pb40 (1,50). Penambahan solder bebas-Pb (≈96–99% Sn) akan *menaikkan* rasio ini. Jadi umpan REMIND tampak **didominasi Sn-Pb**, dengan porsi bebas-Pb kecil — kecuali Sn hilang ke dross/oksida yang tidak terhitung atau ada Pb ekstra (kaki komponen berlapis Sn-Pb). Ini mengarah ke Ag di ujung bawah skenario.
- Skenario Ag (perkiraan, bukan data): bila fraksi f solder berasal dari SAC305 (3% Ag), Ag umpan ≈ 0,835 × 3% × f. f = 5% → 0,13%; f = 10% → 0,25%; f = 12% → 0,30%. Untuk Sn-Pb murni → ~0,02% (USBM). Untuk bebas-Pb berbasis SnCu/SAC0307 → 0–0,25%.
- Rekomendasi rentang model: **Ag basis 0,02%, rendah 0,01%, tinggi 0,15%**; 0,3% sebagai kasus ekstrem (≥10% massa solder berupa SAC305 — bertentangan dengan rasio Sn/Pb terukur).

### Gaps
- Tidak ditemukan data pangsa paduan solder per produsen TV (mis. Samsung, LG, Sharp, Polytron) atau per tahun produksi; tidak ada data campuran CRT vs LCD/LED di aliran limbah Indonesia.
- Batas impuritas ASTM B32 / ISO 9453 / JIS Z3282 per kolom (Sb, Bi, As, Ag) belum terverifikasi dari teks standar.

---

## 5. Asal Al (~10%) pada solder hasil desoldering TV

### Takeaway
Tidak ditemukan data yang melaporkan ~10% Al pada solder hasil desoldering. Solder murni (skrap wave) mengandung Al <25 ppm, jadi Al 9,9% hampir pasti berupa kontaminan fisik (heatsink, kawat/klip, foil kapasitor elektrolit, partikel), bukan terlarut dalam paduan.

### Cited Findings
- Skrap solder elektronik: Al <25 ppm (kedua lot). — [USBM RI 8169](https://www.911metallurgist.com/wp-content/uploads/2015/02/Recovering-Gold-From-Scrap-Electronic-Solders.pdf)
- Solder mentah dari bijih: Al 0,0007%. — [Materials 18(17):4122](https://www.mdpi.com/1996-1944/18/17/4122)
- PCB TV (Nigeria): Al termasuk logam 3–5% bersama Sn, Zn, Pb. — [ResearchGate 342438499](https://www.researchgate.net/publication/342438499_Characterization_of_Elements_in_the_Printed_Circuit_Boards_of_Television_to_Enhance_Managing_E-Waste_through_Resource_Recovery_Characterization_of_Elements_in_the_Printed_Circuit_Boards_of_Television_)
- Kapasitor aluminium tersusun dari foil Al + lapisan Al-oksida + elektrolit. — [arXiv 2406.16593](https://arxiv.org/pdf/2406.16593)
- **Al sebagai agen drossing:** penambahan Al ke solder cair pada 550 °C mengikat Au (sebagai Al2Au) dan juga "removed significant amounts of Sb, Cu, Fe, and Ni" ke dross; "Aluminum was not effective for silver removal". Zn (350 °C) mengikat Au, Ag, Cu, Fe, Ni tetapi tidak Sb. Solder kemudian dimurnikan dengan NaOH untuk membuang Al terlarut. — [USBM RI 8169](https://www.911metallurgist.com/wp-content/uploads/2015/02/Recovering-Gold-From-Scrap-Electronic-Solders.pdf)

### Inferences
- Bila Al metalik ikut dilebur sebelum anoda dicetak, Al dapat bertindak seperti drossing USBM: menurunkan Sb dan Cu di logam anoda (bagus untuk katoda) tetapi Ag tetap di solder. Ini butuh suhu ~550 °C; pada suhu tuang solder biasa (250–350 °C) Al padat (titik leleh 660 °C) lebih mungkin terpisah sebagai partikel/dross.
- Al yang lolos ke anoda akan larut ke elektrolit (Materials 2025: >90,6% Al ke elektrolit) → beban pemurnian elektrolit, bukan kontaminasi katoda.

### Gaps
- Tidak ditemukan studi yang mengukur Al pada solder desoldering TV atau menjelaskan sumbernya. Perlu verifikasi apakah 9,9% Al terukur sebagai logam atau oksida (Al2O3 dari flux/debu).

---

## 6. Partisi impuritas pada elektrorefining timah (sulfat) dan batas kelas katoda

### Takeaway
Ag, Cu, Bi, Sb, As (lebih mulia dari Sn) >93% ke slime anoda; Pb dalam sulfat mengendap sebagai PbSO4 (slime). Pada umpan solder dengan Bi 2,0% dan Sb 1,8%, katoda masih hanya Bi 0,0012% dan Sb 0,003% — jauh di bawah batas LME (Bi 0,030%, Sb 0,050%). Ag 0,05% di anoda → 0,00069% di katoda.

### Cited Findings
- Refining solder mentah (elektrolit H2SiF6 200 g/L, Sn²⁺ 50 g/L, Pb²⁺ 20 g/L, aditif gelatin + Na-lignosulfonat, 100 A/m², 35 °C): **>93,3% Sb, Bi, Ag, Cu, As ke slime anoda; >90,6% In dan Al ke elektrolit**; katoda Sn+Pb 99,98% dengan **Bi 0,0012%, Sb 0,003%, As 0,0019%, Ag 0,00069%**, In/Cu/Ni/Zn/Fe masing-masing <0,0005% (umpan: Bi 2,028%, Sb 1,814%, Ag 0,0527%, As 0,0383%). — [Materials 18(17):4122](https://www.mdpi.com/1996-1944/18/17/4122)
  - Catatan: sistem fluosilikat → Pb ikut terdeposit (bukan sulfat).
- Elektrorefining timah dari e-waste dalam larutan asam (sulfat; Arch. Metall. Mater. 60, 2015): anoda timah kasar 93,9 %berat Sn dengan pengotor Ag, Bi, Pb, Cu; potensial reduksi Bi +0,286 V, Cu +0,339 V, Ag +0,799 V sehingga tidak tereduksi di katoda; kemurnian timah naik hingga **99,985 %berat**. — [Arch. Metall. Mater. 2015 (PDF)](https://pdfs.semanticscholar.org/0a5b/f26bb7dffb978b0679fda6d65b9a1d24441f.pdf); [CyberLeninka](https://cyberleninka.org/article/n/1491639)
- XRD slime: Cu dan Ag sebagai Cu6Sn5 dan Ag3Sn; Pb sebagai PbSO4 (studi dross solder bebas-Pb, elektrorefining; katoda 99,94%). — cuplikan [ResearchGate 386984015](https://www.researchgate.net/publication/386984015_Tin_silver_and_copper_sulfate_compound_extraction_from_lead-free_solder_dross_by_reduction_with_petroleum_coke_electrorefining_cementation_and_crystallization_process) (atribusi XRD ke artikel ini dari ringkasan pencarian, belum diverifikasi teks penuh)
- Elektrolit HCl–SnCl2: timah ~99,99% dari skrap solder. — [Hydrometallurgy 2012, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0304386X12001284)
- Pengotor sulfat vs MSA: konsentrasi semua pengotor (kecuali Pb) lebih rendah di MSA (teks cuplikan rusak, perlu verifikasi). — [ProQuest 2576459285](https://www.proquest.com/docview/2576459285)
- **LME tin (kontrak 99,85% min, sesuai BS EN 610:1996)**, maksimum (%): **As 0,030; Bi 0,030; Cu 0,050; Pb 0,050; Sb 0,050; total pengotor 0,150**. Ag tidak dibatasi. — [LME Tin contract specifications](https://www.lme.com/en/Metals/Non-ferrous/LME-Tin/Contract-specifications); [LME Chemical composition Tin (PDF)](https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf)
- Premi tin 99,9% Rotterdam (Fastmarkets, spesifikasi komersial, bukan LME): As 0,03; Bi 0,03; Cu 0,05; Pb 0,05; Sb 0,05 (% maks), total 0,10%. — [Fastmarkets pricing notice](https://fastmarkets.com/?p=15552)

### Inferences
- Faktor transfer anoda→katoda dari Materials 2025: Bi 0,0012/2,028 ≈ 0,06%; Sb 0,003/1,814 ≈ 0,17%; As 0,0019/0,0383 ≈ 5%; Ag 0,00069/0,0527 ≈ 1,3%. Dengan faktor ini, untuk Sb katoda ≤0,050% diperlukan Sb anoda ≲ 30% (tidak membatasi); untuk As ≤0,030% → As anoda ≲ 0,6%; Bi ≤0,030% → Bi anoda ≲ 50%. Artinya **toleransi model (Sb ≤0,29%, Bi ≤0,17%, As ≤0,17%) konservatif** bila slime anoda tetap utuh (anoda dibungkus/kantong, densitas arus ~100 A/m²). As adalah unsur paling kritis (transfer ~5%).
- Ag tidak dibatasi di spesifikasi LME tin; dampak Ag terhadap keputusan katoda vs crude tin adalah dari **nilai slime Ag** (kredit), bukan kegagalan grade katoda. Ag 0,02% × 7,5 t/bulan = 1,5 kg Ag/bulan; Ag 0,3% → 22,5 kg/bulan.
- Pb pada umpan REMIND (40,1%) → dalam elektrolit sulfat menjadi PbSO4 di slime/pasif anoda; ini masalah operasional (pasivasi anoda, volume slime besar), bukan kontaminasi katoda langsung. Batas Pb katoda LME 0,050%.

### Gaps
- Teks standar ASTM B339 dan BS EN 610 (batas per grade, termasuk Sn99,90) tidak berhasil diakses — tautan sampel iteh B32-20 404.
- Tidak ditemukan studi sulfat dengan umpan Sn-Pb ~50:50 (Pb tinggi) yang melaporkan Sb/Bi/As di katoda; data partisi terbaik berasal dari sistem fluosilikat (Pb ikut terdeposit).
