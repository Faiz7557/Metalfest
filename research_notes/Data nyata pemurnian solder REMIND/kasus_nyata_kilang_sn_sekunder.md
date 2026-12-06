# Kasus Nyata Kilang Sn Sekunder (solder scrap / dross / crude tin): data operasi industri & pilot untuk model REMIND

Catatan metode: 17 panggilan tool (pencarian + fetch). Beberapa sumber utama (ScienceDirect, ACS, ysxbcn.com, tnmsc.csu.edu.cn) gagal diambil (403/timeout/404), jadi sebagian angka hanya dari cuplikan hasil pencarian. Status tiap angka ditandai sebagai **[INDUSTRI]**, **[PILOT/UJI INDUSTRI]**, **[LAB]**, **[VENDOR]** (klaim penjual, belum diverifikasi) atau **[CUPLIKAN]** (teks penuh tidak terbaca). Sumber yang sudah dipegang tim (Kong 2012, Pu 2018, Gao 2018, US 11,839,938, US 9,540,709, 480 kWh/t vendor, 151 kWh/t OneMine) tidak dikumpulkan ulang. Yang dicatat hanya angka yang membandingkan atau bertentangan dengannya.

---

## 1. Perusahaan/kilang yang benar-benar memurnikan solder scrap / solder dross / Sn e-waste: kapasitas, rute, grade, recovery

### Takeaway
Pemain besar dengan angka publik hanya Aurubis Beerse (eks-Metallo), sekitar 8.100–9.600 t/thn Sn rafinasi dari >350 kt/thn bahan sekunder, dan beberapa recycler dross skala menengah (GK Enterprises India 3.600 t/thn dross, klaim sendiri; MTM Jerman sekitar 300 t/thn solder waste). Tidak satu pun yang mempublikasikan recovery Sn keseluruhan per rute. Skala REMIND (sekitar 90 t/thn umpan) jauh di bawah semua pemain ini. Pembanding skala terdekat adalah unit vakum Cina 5–15 t/hari.

### Cited Findings
- **Aurubis Beerse (eks-Metallo Chimique, Belgia) [INDUSTRI].** Diakuisisi Aurubis pada 2020 dan disebut smelter Sn sekunder utama Eropa. Output Sn rafinasi sekitar 8.100 t pada 2020 (angka Aurubis). Laporan dagang menyebut sekitar 800 t ingot Sn/bulan (sekitar 9.600 t/thn), dan database policyrisk menyebut 9.300 t pada 2023 (sumber kurang otoritatif). Input bahan sekunder >350.000 t/thn (factsheet), atau hingga 450.000 t/thn menurut artikel lama. Produk: anoda Cu, briket Ni, ingot Sn. Rute: smelting kompleks scrap Cu-Sn-Pb (bukan liquation/vakum skala kecil), jadi tidak sebanding langsung dengan REMIND — [Aurubis Beerse profile](https://aurubis.com/beerse/about-us/company-profile); [Factsheet Metallo 2020](https://www.presseportal.de/download/document/5ed5eb3e3e0000855b1abfdd-2020-05-factsheet-metallo-en.pdf); [Recycling Today](https://www.recyclingtoday.com/news/metallo-group-belgium-spain-copper-tin-recycling); [policyrisk](https://policyrisk.com/supplymap/company/aurubis-beerse); [Aurubis tin ingot](https://aurubis.com/nl/beerse/producten/tin-ingot)
- **GK Enterprises / GK Smelter (India) [INDUSTRI, klaim sendiri].** Mengaku recycler dross solder berizin dengan kapasitas daur ulang 3.600 t/thn. Kapasitas tidak dipecah menjadi output Sn, dan recovery tidak disebut — [GK Smelter](https://gksmelter.com/); [Solder Dross Reclamation Service](https://gksmelter.com/solder-reclamation-service.html)
- **MTM NE-Metalle (Jerman) [INDUSTRI, wawancara].** Menangani sekitar 300 t/thn limbah solder (total, bukan Sn terpulihkan) — [New Electronics](https://www.newelectronics.co.uk/content/design-plus/third-party-solder-recycling)
- **Thaisarco (Thailand) [INDUSTRI].** Kapasitas 35.000–40.000 t logam. Output terkait solder sekitar 2.500 t/thn (solder bar Sn-Pb dan bebas-Pb). Porsi dari scrap tidak disebut — [Thaisarco Solder Overview](https://thaisarco.com/Products/SolderOverview); [Company Profile](https://thaisarco.com/Home/CompanyProfile)
- **Malaysia Smelting Corp (MSC) [INDUSTRI].** Produksi 14.224 t Sn pada 2025. Prosesnya mengolah bijih primer, sekunder dan kompleks. "Sekunder" di sini berarti residu/bijih, tanpa angka tonase solder scrap — [MSC AR2025](https://links.sgx.com/1.0.0/corporate-announcements/Q499GBFOVK6VZSFB/886978_MSC%20AR2025_Bursa_Part%201.pdf)
- **PT Timah (Indonesia) [INDUSTRI].** Mendirikan pabrik solder berkapasitas 2.000 t/thn di Kundur (sumber era 2024, cuplikan). Smelter Ausmelt TSL dirancang untuk umpan primer dan sekunder (slag, residu, debu, limbah). Tidak ada angka umpan solder scrap — [Metso case study PT Timah](https://www.metso.com/insights/case-studies/mining-and-metals/successful-transition-to-ausmelt-tsl-technology-at-pt-timah/); [timah.com](https://timah.com/blog/sustainability/responsible-production-activities)
- **Gejiu Fuxiang Industry & Trade Co. (Gejiu, Yunnan) [skala tidak dinyatakan].** Pemegang paten CN102424983A untuk elektrolisis kombinasi paduan Pb-Sn berimpuritas tinggi (umpan 37–45% Sn, 35–38% Pb; detail di bagian 3). Paten kedaluwarsa pada 2020-12-28 karena biaya tahunan tidak dibayar — [CN102424983A](https://patents.google.com/patent/CN102424983A/zh)
- **Kunming Dingbang Technology (kini Kunming Diboo Technology), kelompok Yang Bin / Liu Dachun / Ma Wenhui di KUST.** Pemegang paten CN101570827B untuk distilasi vakum dua tahap crude tin alloy dengan contoh 20 t per run (detail di bagian 2) — [CN101570827B](https://patents.google.com/patent/CN101570827B/en)
- **Desain proyek "Lead-tin recovery" (vendor ZD Metallurgy, Cina) [VENDOR/CUPLIKAN].** Tungku distilasi vakum Pb-Sn 15 t/hari → crystallizer kontinu → pot pembersih impuritas, dengan target sekitar 125 t/bulan Sn rafinasi. Halaman gagal dibuka (sertifikat SSL), jadi angka ini hanya dari cuplikan pencarian — [zdmetallurgytech.com](http://zdmetallurgytech.com/Lead-tin-recovery-project.html)
- **Proyek EU PCBRec (CORDIS 761495) [PILOT, klaim proyek].** Mengklaim >95% recovery Cu, baja dan solder dari PCB bekas, dibandingkan 70–80% pada teknologi saat ini, dan menyatakan kelayakan teknis-ekonomi skala komersial "tercapai". Angka plant tidak diberikan — [CORDIS 761495](https://www.cordis.europa.eu/project/id/761495/reporting)

### Inferences
- Tidak ada kilang publik yang mengolah "solder TV board ber-Al 10%" dengan rute S0–S3 persis seperti REMIND. Model REMIND adalah gabungan praktik Cina (vakum + elektrolisis, Yunnan/Gejiu) dengan front-end liquation khas recycler PCB.
- Untuk pembanding CAPEX/kapasitas, unit vakum Cina 5–15 t/hari adalah yang paling dekat. Kebutuhan REMIND (sekitar 7,5 t/bulan ≈ 0,3 t/hari) sangat kecil, sehingga satu tungku kecil cukup dioperasikan secara campaign (batch beberapa hari per bulan).

### Gaps
- Recovery Sn keseluruhan (umpan → produk) dari plant solder scrap mana pun tidak ditemukan.
- Data Boliden Rönnskär, Umicore Hoboken, Mitsubishi Materials (Naoshima) untuk Sn dari solder tidak ditemukan dalam anggaran pencarian ini.
- Data smelter swasta Bangka untuk solder scrap tidak ditemukan.

---

## 2. Distilasi vakum industri paduan Pb-Sn: Sn recovery, Pb di crude tin, Sn di kondensat Pb, kWh/t, t/hari, campaign, kru

### Takeaway
Data industri/semi-industri terbaik dengan angka lengkap adalah paten KUST/Dingbang CN101570827B (20 t umpan Pb-Sn-Sb, 2 tungku seri). Hasilnya: tahap-1 pada 0,5 Pa dan 1.100–1.150 °C memberi crude Sn 2,9–3,3% Pb dan kondensat Pb 0,61–0,85% Sn, dengan direct yield Sn 98,8–99,6%. Energi total 792–850 kWh/t, lebih tinggi dari angka vendor 480 kWh/t yang dipegang tim. Laporan industri Pb-Sn lain menyebut sekitar 600 kWh/t dengan Pb <0,01% di Sn rafinasi. Vendor mengklaim ≤950 kWh/t dan 5–15 t/hari per tungku.

### Cited Findings
- **CN101570827B, Contoh 1 [skala semi-industri, 20 t umpan].** Umpan: Pb 66,9%, Sn 26,42%, Sb 6,34%.
  - Tungku 1# (separasi): 0,5 Pa, 1.100–1.150 °C, 20 menit, kapasitas 6–6,5 t/hari. Hasil: bullion Pb mengandung Sn 0,85% dan Sb 7,81%. Crude tin mengandung Pb 2,94% dan Sb 3,83%. Direct yield Pb 97%, Sn 98,8%, Sb 88,7%.
  - Tungku 2# (rafinasi): 0,1 Pa, 1.200–1.250 °C, 15 menit, kapasitas 3–3,5 t/hari. Sn rafinasi mengandung Pb 0,028% dan Sb 0,84%. Direct yield Sn tahap ini 93,3%. Kondensat tahap-2 mengandung Sn 38,65%, Sb 9,51%, sisanya Pb, dan didaur ulang.
  - Total yield: Pb ≥99%, Sn ≥93%, Sb ≥96%. **Konsumsi daya 792 kWh/t** — [CN101570827B](https://patents.google.com/patent/CN101570827B/en)
- **CN101570827B, Contoh 2.** Umpan: Pb 64,93%, Sn 21,64%, Sb 13,25%, 20 t. Kondisi tungku sama dengan Contoh 1.
  - Tahap-1: kondensat Pb mengandung Sn 0,61%. Crude Sn mengandung Pb 3,3% dan Sb 4,89%. Direct yield Sn 99,59%.
  - Tahap-2: Sn rafinasi mengandung Pb 0,035% dan Sb 0,68%. Direct yield Sn 94,64%.
  - Total yield Sn ≥94%. **Konsumsi daya 850 kWh/t** — [CN101570827B](https://patents.google.com/patent/CN101570827B/en)
- **Pb-Sn alloy, aplikasi industri (Chinese J. Nonferrous Met. 2013, "Deeply removing lead from Pb−Sn alloy with vacuum distillation") [INDUSTRI, CUPLIKAN].** Konsumsi listrik rata-rata sekitar 600 kWh/t, Sn rafinasi Pb <0,01%. PDF gagal diambil (timeout), jadi angka ini dari cuplikan dan satuannya belum terkonfirmasi penuh — [ysxbcn.com 2013](http://www.ysxbcn.com/down/2013/06_en/41-p1821.pdf)
- **Review TNMSC 2015 (25:1315−1324) [INDUSTRI, CUPLIKAN].** Uji industri paduan Sn-Pb-Sb pada unit kontinu besar dengan energi komprehensif 280–500 kWh/t. Konteks dan satuan dari cuplikan tidak jelas, dan halaman PDF 404 saat di-fetch — [TNMSC 2015](http://tnmsc.csu.edu.cn/down/2015/04_cn/37-p1315.pdf?_d_id=d58a629b9bd21ce93609200844f3db)
- **Rafinasi crude tin, uji industri tungku vakum kontinu multi-tahap (Vacuum, 2025, S0042207X25010413) [UJI INDUSTRI, CUPLIKAN abstrak].** Direct yield Sn 92,72%, naik 6,15% dibanding proses sebelumnya. Produk Sn 3N, paduan Sn-Pb-Sb, dan paduan As kasar. Kondisi optimum lab: ≤10 Pa, 1.550 K, 180 menit, dengan residu Sb dan Pb memenuhi Sn99,95. Teks penuh 403 — [Vacuum 2025](https://www.sciencedirect.com/science/article/abs/pii/S0042207X25010413)
- **Spesifikasi vendor Cina (CHMM, Aupex) [VENDOR].** Vakum 10–30 Pa, recovery Sn dan Pb 99%, energi ≤950 kWh/t, kapasitas 5–10 t/hari atau 10 t/hari per tungku. Satu vendor mengklaim 38,1 kWh/t crude tin dengan direct recovery Pb 99% dan Sn 98%. Angka ini tidak masuk akal dibanding data paten dan sebaiknya diabaikan — [CHMM lead vacuum distiller](http://m.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/lead-vacuum-distiller.html); [CHMM Pb-Sn furnace](https://www.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/plumbum-vacuum-distillation-furnace.html); [Aupex](https://www.aupextech.com/product-lead-tin-antimony-vacuum-distillation-furnace.html)
- **Pembanding paduan lain [LAB/pilot].** Distilasi vakum paduan Sn-Sb menghasilkan 414,53 kWh/t (cuplikan). Penghilangan impuritas crude lead total 1.086 kWh/t tanpa reagen (cuplikan) — [JMR&T 2025 Sn-Sb](https://www.sciencedirect.com/science/article/pii/S2238785425027656); [ResearchGate crude lead](https://www.researchgate.net/publication/260313280_Removal_of_impurities_from_crude_lead_with_high_impurities_by_vacuum_distillation_and_its_analysis)

### Perbandingan dengan sumber yang sudah dipegang tim
- **Kong 2012 (Sn 0,052–0,085% di kondensat Pb).** Data paten industri tahap-1 menunjukkan Sn 0,61–0,85% di bullion Pb, sekitar 10× lebih tinggi. Perbedaannya karena tahap-1 dioperasikan untuk throughput (20 menit, 6 t/hari), bukan kemurnian Pb. Ini **bertentangan** jika model memakai 0,05–0,09% untuk operasi satu tahap cepat.
- **Pu 2018 (direct yield 99,41–99,99%).** Selaras dengan tahap-1 paten (98,8–99,59%). Namun yield Sn total sampai grade rafinasi dua tahap hanya ≥93–94%, karena kondensat tahap-2 kaya Sn (35–39%) dan harus disirkulasi.
- **Vendor 480 kWh/t.** Data paten 792–850 kWh/t (dua tungku) dan laporan Pb-Sn industri sekitar 600 kWh/t lebih tinggi. Vendor lain ≤950 kWh/t. Hanya cuplikan review TNMSC (280–500 kWh/t, unit kontinu besar) yang sekelas dengan 480.

### Inferences
- Untuk REMIND, satu tahap vakum (S2) pada 950–1.100 °C diperkirakan menghasilkan crude Sn dengan sekitar 3% Pb dan kondensat Pb dengan sekitar 0,6–0,9% Sn. Sisa Pb sekitar 3% di umpan elektrolisis S3 harus diterima atau dihilangkan dengan tahap vakum kedua (1.200 °C, 0,1 Pa).
- Rentang energi yang dapat dipertahankan untuk model: 600–850 kWh/t umpan (basis) dan 480 kWh/t (optimis). Untuk tungku kecil yang dijalankan beberapa hari per bulan, rugi panas start-up per campaign membuat angka per ton cenderung ke batas atas.
- Dengan kapasitas tungku 3–6,5 t/hari, 7,5 t/bulan umpan REMIND hanya membutuhkan sekitar 2–3 hari operasi per bulan pada tungku standar. Tungku yang lebih kecil (≤1 t/hari) lebih cocok untuk utilisasi.

### Gaps
- Ukuran kru per tungku dan panjang campaign / umur lining tidak ditemukan di sumber yang bisa diverifikasi.
- Data distilasi vakum industri dengan umpan solder e-waste ber-Cu/Al tinggi tidak ditemukan. Semua data adalah Pb-Sn-Sb dari smelter primer/sekunder.
- Teks penuh Vacuum 2025, ysxb 2013 dan TNMSC 2015 tidak dapat diakses. Angka dari sumber-sumber itu perlu dicek ulang manual.

---

## 3. Elektrorefining Sn (sulfat / fluosilikat / MSA): tegangan sel, rapat arus, CE, kWh/t, yield, anode scrap, slime, partisi impuritas

### Takeaway
Praktik industri Cina (pabrik Sn, elektrolit asam): tegangan sel 0,2–0,4 V (umumnya 0,35 V), rapat arus sekitar 100–110 A/m², CE 80–85%, energi DC 180–220 kWh/t Sn. Angka OneMine 151 kWh/t milik tim berada di bawah rentang praktik Cina ini, tetapi di atas sistem MSA modern (83 kWh/t, paten). Untuk anoda Pb-Sn kaya Pb, paten Gejiu Fuxiang (H₂SiF₆) memberi slime Sn 30–45%, Sb 8–30% dan Pb 5–20%.

### Cited Findings
- **Norma/praktik pabrik Sn Cina [INDUSTRI, CUPLIKAN dari GB50919-2013 dan ringkasan pencarian].** CE elektrolisis Sn di pabrik Cina umumnya 80–85%. Tegangan sel disarankan 0,2–0,4 V, umumnya 0,35 V, dan rapat arus sekitar 100–110 A/m². Elektrolisis bimetal silikofluorida untuk crude solder dinilai boros energi dan sudah jarang dipakai — [GB50919-2013 Kode desain hemat energi smelter non-ferro](http://m.jianbiaoku.com/webarbs/book/72725/1635997.shtml)
- **Desain bengkel elektrorefining Sn (baike Mysteel) [referensi desain industri].** Elektrolit asam (Sn²⁺): recovery Sn elektrolitik 95–99,5%, CE sekitar 96%, DC 180–220 kWh/t Sn. Elektrolit alkali (Sn⁴⁺): recovery 75–94%, CE sekitar 90%, DC 180–190 kWh/t. Ekuivalen elektrokimia Sn²⁺ = 2,214 g/(A·h). Anoda untuk elektrolit asam harus Fe <0,1%, dan untuk elektrolit alkali As dan Sb <0,5%. Elektrolit asam rentan pasivasi anoda dan kristal jarum di katoda. Elektrolisis Sn dipakai untuk memulihkan logam mulia dan membuang Bi. **Catatan:** tabel sumber berantakan, dan pemetaan kolom disimpulkan. Ringkasan pencarian lain mengaitkan "CE 75–94%" dengan elektrolit asam, sehingga ada konflik pembacaan — [Mysteel 锡电解精炼车间设计](https://baike.mysteel.com/doc/view/49568.html)
- **Paten CN1114985A, elektrolisis langsung tin dross menjadi Sn rafinasi [CUPLIKAN].** CE >80%, energi spesifik 160 kWh/t — [CN1114985A](https://patents.google.com/patent/CN1114985A/zh)
- **Paten CN118531447A, sistem MSA [LAB/paten, CUPLIKAN].** CE katoda 99,04%, tegangan sel 0,183 V, DC 83,40 kWh/t Sn. Diklaim dapat menggantikan sistem silikofluorida — [CN118531447A](https://patents.google.com/patent/CN118531447A/zh)
- **ACS Omega 2025, elektrorefining crude solder dalam MSA [LAB].** Rapat arus 207 A/m², tegangan rata-rata 0,30 V, CE 99,31%, Sn 120–160 g/L, suhu 305–315 K, jarak elektroda 4 cm. Produk berupa "fine solder" (Pb-Sn ikut terdeposisi), bukan Sn murni. Teks penuh 403, jadi angka ini dari cuplikan — [ACS Omega 4c08470](https://pubs.acs.org/doi/full/10.1021/acsomega.4c08470)
- **Spent solder → Sn 3N [LAB].** Tegangan 0,3 V, rapat arus 100–120 A/m², CE 94%. Penambahan H₂SO₄ 20–25 g/L menjaga Pb di elektrolit <100 mg/L (mengendapkan PbSO₄), sehingga Pb di produk tetap rendah — [ResearchGate: High purity tin from spent solder](https://www.researchgate.net/publication/279166011_Produce_of_High_Purity_Tin_from_Spent_Solder_by_Electro_Refining)
- **Sn e-waste dalam HCl [LAB].** CE hanya 65,6% pada 5 A/dm² (500 A/m²). Penurunannya karena Sn⁴⁺ terbentuk di elektrolit — [ResearchGate: Electro-refining of tin from e-waste](https://www.researchgate.net/publication/282924046_Study_On_The_Electro-Refining_Of_Tin_In_Acid_Solution_From_Electronic_Waste)
- **CN102424983A, Gejiu Fuxiang: elektrolisis kombinasi Pb-Sn berimpuritas tinggi, H₂SiF₆ [skala tidak dinyatakan; "试验证明"].**
  - Umpan: Sn 37–45%, Pb 35–38%, As 1,4–2%, Sb 3,8–5%, Cu 1–1,6%, Bi 0,5–0,7%, Fe 0,8–1,2%.
  - Anoda cor: Sn 48–51%, Pb 40–43%, Cu 0,3–0,7%.
  - Elektrolisis "frame": 30–80 A/m², 0,25–3,5 V (naik akibat slime).
  - Elektrolisis "plate": 60–120 A/m², 0,2–0,3 V. Katoda plate berisi Sn 47,6–51,6% dan Pb 48–49%, dengan direct yield 82–86% per tahap. Klaim total direct yield 98%. Impuritas di produk plate (Contoh 1): As 0,003%, Sb 0,007%, Cu 0,0016%, Bi 0,001%, Fe 0,002%.
  - Slime: Sn 30–45%, Pb 5–20%, As 2–8%, Sb 8–30%, Cu 2–8%, Bi 1–8%, Fe 2–10%. Slime dilindi HCl dengan recovery Sn/As/Sb/Cu/Bi >94–95%.
  - CE dan kWh/t tidak dilaporkan — [CN102424983A](https://patents.google.com/patent/CN102424983A/zh)

### Perbandingan dengan sumber yang sudah dipegang tim
- **OneMine 151 kWh/t.** Lebih rendah dari rentang desain Cina (180–220 kWh/t DC untuk elektrolit asam) dan setara dengan paten tin dross (160 kWh/t). Perhitungan teoretis: 1 t Sn = 451.700 A·h (pada 2,214 g/A·h). Pada 0,35 V dan CE 85% hasilnya ≈186 kWh/t DC. Pada 0,30 V dan CE 96% ≈141 kWh/t. Jadi 151 kWh/t konsisten hanya untuk CE tinggi dan tegangan rendah. Untuk basis konservatif, pakai sekitar 180–220 kWh/t, lalu tambahkan rugi rectifier (sekitar 5–10%, asumsi umum yang belum bersumber).

### Inferences
- Untuk S3 (sulfat, katoda ≥99,9%), parameter basis yang dapat dipertahankan: 100–110 A/m², 0,30–0,35 V, CE 85–96%, 150–220 kWh/t DC.
- Dalam elektrolit sulfat, Pb di anoda membentuk PbSO₄ di slime/lapisan anoda. Ini konsisten dengan temuan bahwa H₂SO₄ menekan Pb terlarut. Kandungan sekitar 3% Pb di crude Sn dari S2 meningkatkan laju slime dan risiko pasivasi anoda, sehingga panjang siklus anoda menjadi variabel desain penting.
- Bi, Sb, Ag dan Cu umumnya tertahan di slime (paten Gejiu: Sb 8–30%, Cu 2–8%, Bi 1–8% di slime). Slime juga membawa Sn 30–45%, sehingga Sn dalam slime merupakan kehilangan yang harus didaur ulang (lindi HCl atau dikembalikan ke S0/S2).

### Gaps
- Anode scrap ratio (残极率) dan laju slime (阳极泥率, % berat anoda) dari pabrik nyata tidak ditemukan. Tabel 1 di baike Mysteel tidak terambil.
- Partisi kuantitatif Ag ke slime tidak ditemukan.
- Data pilot elektrorefining sulfat murni (bukan MSA/H₂SiF₆) untuk anoda crude Sn hasil vakum tidak ditemukan.

---

## 4. Front-end (liquation, drossing, sweating solder ber-Al dan ber-Cu): dross % umpan, Sn/Pb hilang ke dross, recovery dross, konsumsi reagen

### Takeaway
Data front-end yang terverifikasi sangat tipis. Angka yang ada hanya rasio stoikiometri/lab (S:Cu sekitar 0,7–1 kg/kg Cu), analog industri timbal (sekitar 100 kg serbuk gergaji + 50 kg NaOH per batch), dan klaim mesin vendor (separasi dross 93,6%). Tidak ditemukan data industri untuk dross % umpan solder ber-Al 10%.

### Cited Findings
- **Decoppering Sn dengan sulfur [LAB, review].** Pada 523 K dengan rasio massa Cu:S = 1:0,7, Cu turun menjadi 0,0024% sehingga memenuhi standar Sn rafinasi, yaitu sekitar 0,7 kg S per kg Cu yang dibuang — [ResearchGate review: Extraction and separation of Sn from secondary resources](https://www.researchgate.net/publication/319231008_Extraction_and_Separation_of_Tin_from_Tin-Bearing_Secondary_Resources_A_Review)
- **Aturan praktis decoppering Pb [INDUSTRI analog]:** 1 kg S per 1 kg Cu (ringkasan pencarian) — [JOM 2025: Influence of lead refining method on dross content](https://link.springer.com/article/10.1007/s11837-025-07558-x)
- **Praktik drossing Pb [INDUSTRI analog].** Sekitar 100 kg serbuk gergaji + 50 kg NaOH untuk mereduksi dross, dengan waktu drossing sekitar 6 jam. Setelah itu Cu masih tinggi sehingga diperlukan sulfur granular. Ukuran batch tidak jelas dari cuplikan — [JOM 2025](https://link.springer.com/article/10.1007/s11837-025-07558-x); [d-nb.info PDF](https://d-nb.info/1379855292/34)
- **Paten Aurubis/Metallo (rafinasi Sn) [INDUSTRI].** Rata-rata sekitar 4,3 kg Al per t produk dasar untuk membuang Sb/As, lalu sulfur elementer ditambahkan untuk menurunkan Cu lebih jauh dan menghilangkan sisa NaOH. Laju sulfur per ton tidak diberikan — [US 11,913,091](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11913091)
- **Dross drossing Pb [INDUSTRI analog].** Terbentuk sekitar 1 t dross dengan sekitar 70% Pb — [US4460166A](https://patents.google.com/patent/US4460166A/en)
- **Mesin pemulihan dross solder [VENDOR].** Kapasitas 10–15 kg/menit dengan "separation rate" 93,6% — [Alibaba listing](https://www.alibaba.com/product-detail/Solder-Dross-Recovery-Machine_1600342790322.html)
- **Liquation + drossing tinplate (UNIDO, dokumen lama di luar 2010–2026) [INDUSTRI historis].** Recovery Sn sekitar 85–96% (OCR rusak, sehingga angka pasti tidak dapat dibaca) — [UNIDO](https://www.unido.org/publications/ot/9653078/pdf)
- **Dross solder Pb dari manufaktur PCB [LAB].** Recovery Sn 92,88% — [ResearchGate: Recycling of lead solder dross](https://www.researchgate.net/publication/251398470_Recycling_of_Lead_Solder_Dross_Generated_from_PCB_Manufacturing)

### Inferences
- Untuk S1, dosis S dapat dimodelkan sebagai 0,7–1,0 kg S per kg Cu yang dibuang, tetapi hanya untuk tahap polishing (Cu rendah). Pada 4,6% Cu, sebagian besar Cu harus dikeluarkan lebih dulu sebagai Cu₆Sn₅ (liquation/pendinginan). Jika semua Cu dibuang dengan S, kebutuhannya sekitar 32–46 kg S/t umpan dan dross Cu₂S/SnS menjadi besar. Ini estimasi, bukan data plant.
- Cu₆Sn₅ mengikat Sn sekitar 1,52 kg Sn per kg Cu (stoikiometri 6Cu:5Sn). Pada 4,6% Cu, sekitar 70 kg Sn/t umpan berpotensi terkunci di dross intermetalik, sehingga recovery dross ini krusial untuk recovery Sn keseluruhan.
- Al 10% akan terkumpul di dross/skim sebagai oksida/logam. Analog industri dross Pb (70% logam tersangkut) mengisyaratkan entrainment logam di dross bisa sangat tinggi tanpa flux/reduksi.

### Gaps
- Dross % umpan, Sn dan Pb di dross, dan konsumsi serbuk gergaji/arang per ton untuk solder scrap ber-Al/Cu dari recycler nyata tidak ditemukan.
- Kinerja liquation 280–350 °C untuk solder e-waste skala plant (recovery Sn ke cairan, % Al tertinggal) tidak ditemukan.

---

## 5. TEA / studi kelayakan kilang Sn sekunder kecil (1–20 t/bulan umpan): CAPEX, OPEX, staf, payback

### Takeaway
Tidak ditemukan TEA terpublikasi untuk kilang Sn sekunder skala 1–20 t/bulan. Pembanding skala terdekat adalah desain proyek vendor Cina (tungku vakum 15 t/hari untuk sekitar 125 t/bulan Sn rafinasi) tanpa angka biaya, dan klaim kelayakan ekonomi proyek EU PCBRec tanpa angka.

### Cited Findings
- **Desain proyek "Lead-tin recovery" [VENDOR/CUPLIKAN].** Tungku vakum 15 t/hari, crystallizer kontinu, pot pembersih impuritas, dan target sekitar 125 t/bulan Sn rafinasi. CAPEX dan staf tidak terambil — [zdmetallurgytech.com](http://zdmetallurgytech.com/Lead-tin-recovery-project.html)
- **PCBRec (EU) [PILOT].** Kelayakan teknis, lingkungan dan ekonomi skala komersial dinyatakan "tercapai" tanpa angka di ringkasan — [CORDIS 761495](https://www.cordis.europa.eu/project/id/761495/reporting)
- **Kendala ekonomi.** Paten lama mencatat bahwa metode ekonomis untuk memulihkan solder bebas-Pb dari PCB bekas belum dikembangkan. Paten lain mencatat produktivitas alat desoldering konvensional rendah karena kapasitas wadah kurang terpakai dan siklusnya banyak manual — [US 6,705,509](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6705509); [US 10,512,981](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10512981)

### Inferences
- CAPEX, OPEX dan staf untuk REMIND harus dibangun bottom-up (harga tungku vakum dari vendor, sel elektrolisis, rectifier) karena tidak ada TEA publik yang sebanding.

### Gaps
- CAPEX, OPEX, jumlah staf dan payback untuk kilang Sn sekunder 1–20 t/bulan tidak ditemukan.
- Laporan akhir PCBRec dengan angka ekonomi tidak diakses.
- Laporan ITA tentang recycling Sn (internationaltin.org) tidak dibuka dalam anggaran ini dan berpotensi memuat data kapasitas recycler.
