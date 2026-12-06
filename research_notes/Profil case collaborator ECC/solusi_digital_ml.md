# Konsep Produk Digital (Data/ML/AI) untuk Case 01–03 MetalFest ITB 2027

Catatan riset per 30 November 2026. Semua klaim faktual diberi sumber. Bagian "Inferences" berisi penalaran/usulan tim riset (bukan fakta dari sumber). Penting: banyak hasil berasal dari cuplikan pencarian/abstrak, bukan teks lengkap. Angka yang dipakai di Extended Abstract sebaiknya dicek ke paper aslinya dulu.

---

## Q1. Case 01 (REMIND, resin/debu PCB): konsep digital apa yang realistis dan apa buktinya?

### Takeaway
Jalur dengan bukti paling kuat ada tiga. Pertama, "digital mineralogy", yaitu analisis citra SEM-EDX/optik berbasis ML untuk menilai liberasi Cu. Kedua, optimasi proses separasi elektrostatik korona (CES) berbasis model fisika + ML/RSM. Ketiga, kalkulator neraca massa + tekno-ekonomi probabilistik (Monte Carlo). Sorting sensor komersial (TOMRA) terbukti untuk fraksi kasar pasca-shredder, tapi tidak untuk resin halus ≤235 µm. Jadi alat digital harus dipasangkan dengan pilihan proses fisik, misalnya CES atau meja gravitasi.

### Cited Findings
**Sorting berbasis sensor / visi (bukti dan batasnya)**
- TOMRA memakai kombinasi sensor NIR + VIS untuk mendeteksi kawat Cu, bahkan yang terbungkus polimer. Unit spektral/elektromagnetik dipakai untuk memilah fraksi PCB pasca-shredding. PCB disebut hanya ~8% dari e-scrap, tetapi menjadi sumber pendapatan tertinggi — [TOMRA, 2022](https://www.tomra.com/en/discover/waste-metal-recycling/news/2022/how-sensorbased-sorting-technology-is-driving-advances-in-e-scrap-recycling); [TOMRA e-scrap](https://www.tomra.com/en/sorting/electronics)
- TOMRA meluncurkan FINDER COLOR (2025) sebagai "last-step" sorting untuk PCB di e-scrap, dengan sensor EM opsional — [TOMRA, 2025](https://www.tomra.com/waste-metal-recycling/media-center/news/2025/tomra-recycling-unveils-finder-color)
- Catatan kritis: materi TOMRA bersifat vendor. Tidak ada angka throughput/purity/recovery independen, dan tidak ada studi kasus fraksi halus (sub-mm) yang ditemukan — [TOMRA e-scrap](https://tomra.com/waste-metal-recycling/applications/metal-recycling/e-scrap)
- Fraunhofer IIS: deep learning pada citra X-ray dual-energy (DE-XRT) mendeteksi komponen PCB dengan akurasi per kelas 87,8% / 82,5% / 79,2% / 88,8% (IC, kapasitor tantalum, konektor, BGA/pin grid) pada 104 board. Pendekatan RGB dan X-ray memberi hasil sebanding — [Recycling International](https://recyclinginternational.com/business/smart-sorting-yields-novel-pcb-recycling-approach/49095/); [Fraunhofer IIS PCBcycle](https://www.iis.fraunhofer.de/en/ff/zfp/projects1/pcbcycle.html)
- A.R.I.S. (arXiv, Feb 2026) memakai sorter e-waste berbasis YOLOx dan melaporkan precision 90%, mAP 82,2%, purity sortasi 84%. Ini visi RGB, bukan HSI/XRF — [arXiv 2602.17642](https://arxiv.org/html/2602.17642v1)

**Analisis citra partikel / estimasi massa & kadar Cu**
- Fraunhofer (WEEE ter-shred): RGB imaging + deep learning untuk jenis material, plus regresi massa per partikel dari 70 fitur geometri/warna. Regresi k-NN mencapai mean relative error <5% — [Fraunhofer Publica](https://publica.fraunhofer.de/handle/publica/503250)
- Sistem rating granul Cu bekas berbasis machine vision: jaringan segmentasi semantik + jaringan regresi purity, karena bentuk granul Cu tidak beraturan (arXiv 2022) — [arXiv 2207.04575](https://arxiv.org/pdf/2207.04575)
- Peringatan: pada studi daur ulang baterai Li-ion, Mask R-CNN gagal mensegmentasi/mengklasifikasi partikel dengan akurat walau ada ~500 citra multi-partikel. Computer vision sederhana justru dipakai untuk rasio massa Cu/Al — [MDPI J. Imaging 9(7):135](https://www.mdpi.com/2313-433x/9/7/135)
- Dataset 2026 untuk scrap baja E40 ter-shred dengan pengotor Cu, dilengkapi mask segmentasi per piksel (dataset publik, berguna untuk transfer learning) — [arXiv 2603.27441](https://arxiv.org/html/2603.27441v1)

**Automated mineralogy (MLA/QEMSCAN) untuk PCB**
- Analisis mineralogi berbasis SEM (SEM + EDS) memetakan bentuk, ukuran, dan distribusi fasa secara 2D. Software analisis citra yang dibuat untuk bijih alami bisa kesulitan dengan asosiasi kompleks pada PCB. Ukuran partikel optimal untuk liberasi Cu belum jelas — [MDPI Minerals 10(4):309](https://mdpi.com/2075-163X/10/4/309); [MDPI Electronics 8(10):1202](https://mdpi.com/2079-9292/8/10/1202)
- Studi 2025 tentang PCB otomotif memakai MLA dan QEMSCAN untuk komposisi/liberasi. TIMA, AMICS, dan X-ray microtomography juga disebut sebagai alat liberasi — [MDPI Minerals 15(12):1259](https://www.mdpi.com/2075-163X/15/12/1259/html)
- Studi Recycling 2025 tentang PCB ter-shred menggabungkan mikroskop binokuler, SEM-EDS, dan AMICS untuk liberasi/asosiasi fasa — [Univ. South Wales](https://pure.southwales.ac.uk/en/publications/phase-characterisation-for-recycling-of-shredded-waste-printed-ci/)
- ZEISS Mineralogic dipakai untuk karakterisasi kuantitatif komponen e-waste (white paper vendor) — [ZEISS](https://asset-downloads.zeiss.com/catalogs/download/mic/92961412-06ea-45eb-b922-721dd8025533/EN_wp_Mineralogic_e_waste.pdf)
- RWTH Aachen (2025) membahas MLA + XCT untuk e-waste — [RWTH](https://metallurgie.rwth-aachen.de/wp-content/uploads/2025/09/vaeluaetionofr_id_9197.pdf)

**Optimasi separasi elektrostatik korona (CES)**
- CES disebut salah satu proses paling populer untuk memisahkan partikel logam/non-logam halus dari WEEE. Ada metodologi optimasi berbantuan komputer berbasis metamodel response surface (Appl. Stoch. Models Bus. Ind., 2016, vol 32) — [IDEAS/RePEc](https://ideas.repec.org/a/wly/apsmbi/v32y2016i1p133-148.html)
- Tesis Univ. Brescia: model lintasan partikel CES di COMSOL/MATLAB yang divalidasi eksperimen, lalu dibandingkan dengan SVM, KNN, dan Neural Network — [IRIS UniBS](https://iris.unibs.it/bitstream/11379/589285/2/Final_Thesis_Patil%20DRIMI%2035%20Correct.pdf)
- MDPI Metals 2025: parameter separasi elektrostatik untuk PCB hancur efektif memulihkan Cu dan Au dengan kehilangan material minimal — [MDPI Metals 15(8):826](https://www.mdpi.com/2075-4701/15/8/826/html)
- RSC Advances 2026 (leaching asam sitrat PCB ponsel): integrasi RSM + ML untuk optimasi proses dinilai "masih kurang dieksplorasi" — [RSC Adv. 2026](https://pubs.rsc.org/en/content/articlepdf/2026/ra/d5ra08576d)
- Perbandingan ANOVA, genetic programming, dan neural network untuk recovery Cu dari PCB via elektrolisis suspensi, dengan 3 input (H2SO4, CuSO4, rapat arus) — [ADS 2023 JEnvM 326:116797](https://ui.adsabs.harvard.edu/abs/2023JEnvM.32616797T/abstract) (tahun di cuplikan pencarian tidak konsisten; cek ulang)

**Tekno-ekonomi**
- Cucchiella et al. (2016) memakai NPV + discounted payback. Sensitivitasnya mencakup saturasi pabrik, kandungan material, harga pasar, purity akhir, biaya pembelian, dan opportunity cost (deterministik) — [White Rose eprint](https://eprints.whiterose.ac.uk/106278/1/Koh_RSER_european_recycling_paper.pdf)
- D'Adamo et al. (2019, PCB untuk UKM): DCF/NPV. Penggerak utama hasil adalah harga Au/Pd dan biaya beli board. Analisisnya mencakup sensitivitas, skenario, risiko, dan break-even — [Polimi](https://re.public.polimi.it/bitstream/11311/1091965/4/Manuscript%20-%20final%20%28English%20revised%29%20-%20R2.docx); [AGRIS](https://agris.fao.org/search/es/records/65df3fe47c7033e84bed22f7)
- Ghodrat et al.: tekno-ekonomi e-waste rute black copper smelting, gabungan pemodelan proses + cost-benefit. Biaya umpan Cu berbasis harga scrap Cu kadar rendah — [McMaster](https://experts.mcmaster.ca/scholarly-works/167935); [McMaster](https://experts.mcmaster.ca/scholarly-works/2429427)
- Pencarian tidak menemukan studi Monte Carlo/probabilistik harga Cu untuk pabrik PCB. Literatur yang ditemukan memakai sensitivitas deterministik — [hasil gabungan sumber di atas](https://eprints.whiterose.ac.uk/106278/1/Koh_RSER_european_recycling_paper.pdf)

### Inferences
**Konsep 1A – "CuLib-Map": analisis liberasi Cu berbasis ML dari peta SEM-EDX + citra optik**
- Masalah yang diselesaikan: menentukan apakah Cu pada resin halus (6,3% Cu, ≤130 µm) dan resin kasar (0,17% Cu, foil ≤235 µm) sudah terliberasi. Ini dasar pemilihan teknologi (CES vs gravitasi vs re-grinding). Mencakup: technology selection (sebagian), justifikasi data karakterisasi. TIDAK mencakup: flowsheet, neraca massa, ekonomi, penanganan Pb.
- Metode: segmentasi piksel peta EDX (Cu/Sn/Pb/Si-Ca glass/C resin) memakai clustering atau random forest per piksel. Hasilnya dipakai menghitung liberasi area-basis seperti pada MLA/QEMSCAN. Segmentasi deep learning instance-level berisiko gagal untuk partikel bersentuhan (kasus Mask R-CNN di atas), jadi mulai dari metode sederhana.
- Data: hanya satu field SEM per sampel, semi-kuantitatif. Ini tidak cukup secara statistik. Solusinya: (a) nyatakan ketidakpastian dengan bootstrap per partikel dalam satu field; (b) rekomendasikan protokol minimal multi-field atau AMICS/MLA sebagai langkah validasi; (c) kalibrasi silang dengan XRF/assay kimia (rekonsiliasi kadar).
- Kelayakan bagi startup: software open-source (Python/scikit-image), tanpa hardware baru, sewa jam SEM/MLA di laboratorium perguruan tinggi. Timeline 1–2 bulan.
- Kebaruan: MLA/QEMSCAN komersial mahal dan dirancang untuk bijih. Versi ringan berbasis peta EDX standar untuk startup e-waste Indonesia adalah diferensiasinya. Klaim "pertama" belum terverifikasi.

**Konsep 1B – "CES-Optimizer": model fisika lintasan partikel + DoE/Bayesian optimization untuk resin halus**
- Masalah: memaksimalkan recovery Cu dari 93 t/bulan resin halus (~5,9 t Cu/bulan terkandung), dengan parameter tegangan, kecepatan rotor, dan ukuran fraksi. Mencakup: technology selection, parameter desain, input neraca massa Cu per stage. TIDAK mencakup: ekonomi dan Pb (harus dari modul lain).
- Metode: model lintasan (pendekatan tesis Brescia) sebagai prior, lalu Gaussian-process Bayesian optimization untuk eksperimen sedikit. BO memang ditujukan untuk evaluasi yang mahal/lambat, dan sudah dipakai menyetel sistem sensor-based sorting ([arXiv 2507.22766](https://arxiv.org/pdf/2507.22766v1); [Taylor & Francis 2024](https://informahealthcare.com/doi/abs/10.1080/09500839.2024.2366219)).
- Risiko: tanpa data uji CES riil, di tahap penyisihan hanya bisa memakai nilai recovery literatur sebagai asumsi. Jujurlah bahwa BO adalah rencana validasi pilot, bukan hasil.

**Konsep 1C – "REMIND-Twin": neraca massa terekonsiliasi + tekno-ekonomi Monte Carlo (spreadsheet/web app)**
- Masalah: menjawab langsung output wajib (total & Cu mass balance before/after, CAPEX/OPEX/payback, sensitivitas harga & kadar Cu).
- Metode: neraca massa per stream (200 t → Cu powder 40 t + coarse 67 + fine 93 + dust), lalu rekonsiliasi kadar (least squares terhadap assay/XRF). TEA dengan distribusi input (harga Cu, kadar, recovery CES). Output berupa P10/P50/P90 NPV/payback dan tornado chart.
- Kebaruan: literatur PCB yang ditemukan hanya memakai sensitivitas deterministik, jadi Monte Carlo adalah diferensiasi yang wajar dan mudah dipertahankan.
- Kelayakan: Excel/Python, biaya hampir nol. Ini konsep dengan rasio kelayakan/skor tertinggi.

**Konsep 1D – Modul B3/Pb-dust & traceability (pelengkap, bukan inti)**
- Log manifest limbah B3, inventaris debu Pb (respirable), dan pengingat kontrol (LEV/bag filter). Nilai inovasinya rendah, tetapi menutup kriteria safety dan keberlanjutan. Tidak ada sumber spesifik yang dikumpulkan untuk modul ini.

**Rekomendasi Case 01**
- Konsep terbaik: 1C sebagai tulang punggung, diperkaya 1A (justifikasi pemilihan teknologi dari data karakterisasi) dan 1B (rencana optimasi pilot). Framing: "Flowsheet fisik (misalnya klasifikasi → CES untuk resin halus, + penanganan debu Pb tertutup) yang dirancang dan diukur oleh decision-support twin."
- Resin kasar 0,17% Cu kemungkinan tidak ekonomis untuk recovery Cu. Alat digital justru berguna untuk membuktikan cut-off grade-nya dan mengarahkan resin/glass fibre ke pemanfaatan (filler/co-processing). Ini butuh verifikasi ekonomi.

### Gaps
- Tidak ditemukan data kinerja sorting sensor/visi untuk partikel <300 µm. Literatur dan vendor fokus ke fraksi kasar.
- Tidak ditemukan angka recovery/grade CES spesifik untuk resin PCB 6% Cu dari teks lengkap (hanya abstrak MDPI Metals 2025).
- Tidak ditemukan studi Monte Carlo TEA PCB. Klaim kebaruan bersifat "tidak ditemukan dalam pencarian", bukan absen secara pasti.
- Tidak ditemukan sumber tentang ML untuk monitoring debu Pb di fasilitas daur ulang.

---

## Q2. Case 02 (REMIND, solder Sn-Pb kasar → Sn LME ≥99,85%): konsep digital apa yang realistis?

### Takeaway
Produk digital paling kredibel di sini bukan ML berbasis data besar (datanya hanya 3 sampel tanpa replikat). Yang paling kredibel adalah simulator rute refining berbasis termodinamika: model MIVM untuk VLE distilasi vakum Pb-Sn, yang sudah divalidasi kelompok riset Kunming. Simulator ini digabung dengan propagasi ketidakpastian Monte Carlo dan optimizer purity-vs-ekonomi untuk mencari purity optimal dan skala break-even.

### Cited Findings
- Kong et al. (2012, Metall. Mater. Trans. B) menghitung koefisien aktivitas Pb-Sn dengan Molecular Interaction Volume Model (MIVM) untuk memprediksi kesetimbangan uap-cair distilasi vakum. Prediksi Sn di fase uap sangat rendah (~0,008 wt% pada 900 °C, naik dengan suhu) dan divalidasi dengan eksperimen — [Springer MMTB 2012](https://link.springer.com/article/10.1007/s11663-012-9726-3)
- Rasio tekanan uap p*Pb/p*Sn ≈ 1,84·10³ – 7,91·10⁴ dan indeks separasi log βPb = 3,19–5,07. Ini dasar teoretis pemisahan selektif Pb (ke uap) dari Sn (tertinggal di cairan) via distilasi vakum — [Vestnik BMSTU](https://vestnikmach.bmstu.ru/eng/catalog/mmach/mpp/1263.html)
- Yang et al. (2015, Trans. Nonferrous Met. Soc. China) membahas recovery logam dari paduan Sn-bekas via separasi vakum. MIVM juga diterapkan ke Sn-Zn, Sn-Sb, Sn-Bi, dan Pb-Sn-Sb — [Springer JCSU 2013](https://link.springer.com/article/10.1007/s11771-013-1861-8); [Korolev, SFU](https://elib.sfu-kras.ru/bitstream/2311/110392/1/15_Korolev.pdf)
- Paten (USPTO) proses produksi crude solder dan distilasi vakum solder: sisa Pb memengaruhi separasi Sb dan pembentukan intermetalik. Artinya unsur yang tidak diukur (Sb, dll.) penting bagi desain rute — [USPTO 12558744](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12558744); [USPTO 12202076](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12202076)
- Kesetimbangan gas-cair Sn-Sb dalam distilasi vakum juga dimodelkan (Korolev et al., 2017) — [OUCI](https://ouci.dntb.gov.ua/works/45mjbjv4)
- Metode BO/GP cocok untuk kasus "evaluasi mahal dan lambat seperti eksperimen" — [Taylor & Francis 2024](https://informahealthcare.com/doi/abs/10.1080/09500839.2024.2366219); [arXiv 1506.01349](https://arxiv.org/pdf/1506.01349)

### Inferences
**Konsep 2A – "SolderRefine-Sim": simulator rute refining + neraca massa per stage dengan Monte Carlo**
- Masalah: mendesain rute crude solder → Sn ≥99,85% dengan neraca massa tertutup dan recovery Sn per stage. Usulan rute (perlu justifikasi metalurgi tim): pemisahan Al/Cu (liquation/drossing, Al ~10% dan Cu ~4,6% sebagai dross/intermetalik) → distilasi vakum (Pb ke kondensat, Sn-rich residue) → refining akhir (pyro-refining atau elektrorefining Sn) → Sn LME.
- Metode: stage distilasi memakai MIVM/Raoult termodifikasi (persamaan dari Kong 2012) untuk menghitung komposisi uap/cair vs T dan P. Stage lain memakai koefisien partisi dari literatur. Semua input komposisi diberi distribusi (mean ± sebaran antar 3 sampel), lalu Monte Carlo menghasilkan distribusi recovery Sn dan purity. Termasuk skenario "Sb/Bi/Ag/As tidak terukur": rentang tipikal solder TV yang diasumsikan dan dinyatakan eksplisit sebagai asumsi.
- Mencakup: route design, closed mass balance, recovery per stage, dan input TEA. TIDAK mencakup penjelasan mekanisme flux. Itu harus ditulis sebagai analisis termokimia (pembasahan/penurunan tegangan antarmuka, pelarutan oksida). Flux meningkatkan recovery fisik (koalesensi), tetapi tidak mengubah Sn/Pb karena tidak memisahkan secara termodinamika. Penjelasan ini perlu sumber metalurgi tersendiri.
- Kebaruan: model MIVM ada di literatur, tetapi dipakai sebagai alat desain akademik. Menggabungkannya dengan ketidakpastian komposisi dan optimizer ekonomi untuk startup adalah diferensiasinya.

**Konsep 2B – "Purity-Economics Optimizer": NPV/IRR vs target purity & skala**
- Masalah: output wajib "economically optimal purity dan break-even scale". Formulasinya: maksimalkan NPV(purity, kapasitas) dengan harga produk bertingkat (crude solder berdiskon, solder bar Sn63/Pb37, Sn 99,85% LME, Sn 99,9+). Hasilnya kurva NPV vs purity dan vs t/bulan, dengan titik NPV=0 sebagai skala break-even.
- Ini optimisasi deterministik + Monte Carlo, bukan ML. Jujurlah menyebutnya "model-based decision support". Itu sah dan akuntabel sesuai aturan panitia.

**Konsep 2C – "Value-of-Information sampling planner" (pelengkap)**
- Dengan 3 sampel tanpa replikat, tool menghitung parameter mana (misalnya Sb, Bi, Ag) yang paling memengaruhi keputusan (indeks sensitivitas Sobol/tornado). Hasilnya rekomendasi assay berikutnya, misalnya ICP-OES untuk Ag/Bi/Sb/As dan replikat. Nilai skor tinggi untuk kriteria "data/assumptions" (10%) dan "problem identification" (15%).

**Konsep yang TIDAK direkomendasikan:** soft sensor/ML untuk dismantling furnace. Tidak ada data proses (suhu, waktu, flux dose) yang tersedia, sehingga model data-driven tidak bisa dilatih dan juri ahli akan menilainya tidak kredibel.

**Rekomendasi Case 02**
- Konsep terbaik: 2A + 2B dalam satu "Refining Route Digital Twin". Bagian ML ditempatkan sebagai surrogate cepat dari model termodinamika (opsional), bukan inti. Framing: "physics-first, uncertainty-aware". Rute refining dan neraca massa tetap menjadi isi utama abstract.

### Gaps
- Persamaan MIVM lengkap dan parameter interaksi Pb-Sn tidak diambil dari teks lengkap. Perlu membuka Kong et al. 2012.
- Tidak ditemukan sumber tentang mekanisme flux dalam de-soldering furnace atau tentang perilaku Al ~10% dalam crude solder (drossing/liquation).
- Tidak ditemukan data tekno-ekonomi (CAPEX distilasi vakum, harga premium/diskon Sn) dalam pencarian ini.
- Tidak ditemukan contoh ML yang diterapkan di refining solder sekunder skala industri.

---

## Q3. Case 03 (Krakatau Steel, bola gerinda baja paduan Ø90 mm): konsep digital apa yang realistis?

### Takeaway
Case ini paling cocok untuk produk digital, karena brief secara eksplisit meminta kalkulator tekno-ekonomi & karbon yang transparan. Bukti literatur kuat untuk: (1) prediktor hardenability/Jominy berbasis ANN (error ~2 HRC) dan desain invers komposisi (NN + algoritma genetika); (2) model CCT physics-informed ML; (3) prediksi tramp element dari campuran scrap (XGBoost, ~115.000 heat), plus produk komersial SMS Metallics Optimizer. Prediksi laju aus media gerinda berbasis ML hampir tidak ada di literatur, jadi model wear sebaiknya first-principles/empiris.

### Cited Findings
**Hardenability / Jominy / CCT**
- ANN memprediksi profil Jominy dari komposisi + suhu austenitisasi, dilatih ~4.000 contoh, dengan error rata-rata ~2 HRC dan perhatian khusus pada efek boron (1996) — [Springer, Metall. Mater. Trans. 1996](https://link.springer.com/article/10.1007/BF02647270)
- JoMiner (Neural Comput. Appl., 2021): prediktor hardenability berbasis NN di inti optimasi algoritma genetika untuk menautkan kimia baja ke hardenability (desain invers) — [Springer s00521-021-06242-w](https://link.springer.com/article/10.1007/s00521-021-06242-w)
- Desain invers komposisi dari kurva Jominy target dengan NN (preprint 2024 → MDPI Metals 14(9):1076). Hubungan komposisi–Jominy dinilai tidak dapat didefinisikan cukup presisi oleh fungsi matematis biasa — [MDPI Metals 2024](https://mdpi.com/2075-4701/14/9/1076); [Preprints.org](https://www.preprints.org/manuscript/202408.0140)
- Kontribusi unsur paduan terhadap hardenability tidak murni aditif/linier (tesis Univ. Rijeka, 2025) — [Tomasic PhD](https://riteh.uniri.hr/wp-content/uploads/PhD_Tomasic_Eps.pdf)
- ANN memprediksi konstituen mikrostruktur baja paduan rendah dari komposisi, "specific Jominy distance", dan parameter perlakuan panas (2024). Prediksi kekerasan total bisa dilakukan hanya dengan 4 input termasuk specific Jominy distance (Metals 2021) — [PMC11818817](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11818817/); [MDPI Metals 11(5):714](https://www.mdpi.com/2075-4701/11/5/714)
- NN ensemble memprediksi kekerasan dan fraksi fasa baja mikro-paduan dari komposisi + profil pendinginan, dilatih data CCT 39 baja (Metals, Des 2023) — [MDPI Metals 14(1):49](https://www.mdpi.com/2075-4701/14/1/49/htm)
- Model CCT physics-informed ML (arXiv 2512.03050, akhir 2025): dataset 4.100 diagram, 14 sub-model, menghasilkan diagram CCT lengkap dengan 100 kurva pendinginan dalam <5 detik — [arXiv 2512.03050](https://arxiv.org/pdf/2512.03050)
- JOM 2020 (CCT HAZ las): random forest terbaik untuk suhu awal transformasi ferit/bainit, KNN untuk Ms, random committee untuk kekerasan — [Springer JOM 2020](https://link.springer.com/article/10.1007/s11837-020-04057-z)
- Pencarian tidak menemukan sumber yang mengopel model ML-CCT dengan simulasi quenching FE penuh sebagai surrogate — [arXiv 2512.03050](https://arxiv.org/pdf/2512.03050)

**Wear media & ball mill**
- Model keausan media ball mill first-principles (Tata Steel, IMPC 2024) memprediksi aus dari gerak cascading/cataracting simulasi + input operasi real-time, dimotivasi bijih besi yang lebih keras — [SME IMPC 2024](https://store.smenet.org/22ocik7/833)
- Model analitik kehilangan massa media sferis: proporsional dengan jumlah titik kontak dan tekanan (Mater. Trans. 2005, divalidasi dengan media keramik) — [J-STAGE Mater. Trans. 46(9):2036](https://www.jstage.jst.go.jp/article/matertrans/46/9/46_9_2036/_article)
- ML dipakai untuk prediksi aus liner SAG (XGBoost terbaik, MDPI Minerals 2024), dan DEM + ML untuk profil aus liner ball mill. Ini untuk liner, bukan media — [MDPI Minerals 14(12):1200](https://mdpi.com/2075-163X/14/12/1200); [Western Sydney Univ.](https://researchers.westernsydney.edu.au/en/publications/predicting-liner-wear-of-ball-mills-using-discrete-element-method/)
- Pada penggilingan kering, laju aus high-Cr cast iron sering ~10× lebih rendah dari baja tuang/tempa dengan rasio biaya 2–3× (sumber sekunder/blog industri, indikatif). Studi komparatif: bola Cr cast iron lebih tahan friksi, bola tempa lebih tahan abrasi — [911 Metallurgist](https://www.911metallurgist.com/blog/chrome-grinding-performance/); [911 Metallurgist factors](https://www.911metallurgist.com/blog/list-factors-affecting-grinding-ball-media-wear-rate/)
- Industri semen secara tradisional memakai bola besi tuang putih Cr-tinggi (paten USPTO 4221612) — [USPTO 4221612](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4221612)
- Konsumsi berat media per ton tergiling atau per jam operasi adalah metode umum untuk menyimpulkan ketahanan aus (basis angka g/t) — [911 Metallurgist](https://www.911metallurgist.com/list-factors-affecting-grinding-ball-media-wear-rate)
- XAI pada ball mill semen industri (Sci. Rep. 2025): daya ball mill ~10 kWh/t (drive saja, batu kapur lunak) hingga 25 kWh/t (material keras). Pabrik semen total 110–120 kWh/t produk, sebagian besar untuk grinding — [PMC12117027](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12117027/)
- Digital twin ball mill dua kompartemen + separator dinamis dengan rancangan reinforcement learning (IMPC 2024). Cuplikan tidak melaporkan penghematan kWh/t — [SME IMPC 2024](https://store.smenet.org/22ocik7/843)
- Klaim vendor penghematan energi grinding 5–20% (Oxmaint) atau 5–15% (iFactory) tidak terverifikasi dan saling tidak konsisten — [Oxmaint](https://oxmaint.com/industries/manufacturing-plant/cement-mill-energy-optimization-ai); [iFactory](https://ifactoryapp.com/blog/cement-grinding-ball-mill-vrm-fineness-energy-ai)

**Scrap blending / tramp element**
- Schäfer, Faltings & Glaser (Sci. Rep. 2025): XGBoost memprediksi kadar tramp element (Cu, Cr, Mo, P, Ni, Sn, S) di akhir BOF dari campuran scrap, dengan data ~115.000 heat. Prediksi tidak trivial karena scrap diklasifikasikan menurut ukuran/bentuk, bukan kimia. Prediksi akurat butuh data upstream berkualitas dan berjumlah besar — [PMC11743198](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11743198/)
- SMS group Metallics Optimizer: "Materials Identifier" berbasis ML mengestimasi konsentrasi unsur bahan baku, lalu optimasi charge-mix biaya terendah yang tetap memenuhi batas Cu maksimum (produk komersial, klaim vendor) — [SMS group](https://www.sms-group.com/product/metallics-optimizer); [SMS insight](https://www.sms-group.com/insights/all-insights/calculating-melt-feedstock-at-the-lowest-cost)

### Inferences
**Konsep 3A – "BallDesign Studio": desain paduan + simulator perlakuan panas Ø90 mm (physics + ML)**
- Masalah: alloy design (C, Mn, Si, Cr, Mo, Ni, V/Ti/B), CE, DI, dan heat-treatment cycle untuk mass effect Ø90 mm. Mencakup: alloy design, HT cycle, prediksi gradien kekerasan (input QA). TIDAK mencakup: QA fisik (drop ball, Charpy, NDT tetap harus diuji), dan validasi wear riil.
- Metode: (1) DI Grossmann/ASTM A255 (multiplying factors) sebagai baseline transparan; (2) prediktor Jominy ANN (pendekatan 1996/JoMiner) atau model CCT ML sebagai pembanding; (3) model konduksi panas 1D radial (finite difference) untuk laju pendinginan permukaan→inti bola Ø90 mm saat quench → peta laju pendinginan → kekerasan via kurva Jominy-equivalent/CCT → profil HRC vs radius; (4) GA/BO invers untuk komposisi biaya minimum yang memenuhi target kekerasan inti dan batas CE.
- Data: tidak ada data internal KS di brief. Pakai korelasi publik + dataset Jominy/CCT publik. Nyatakan ketidakpastian ±2 HRC (error literatur) sebagai pita.
- Kelayakan untuk SOE: Python/Excel. JMatPro/Thermo-Calc opsional bila tersedia lisensi kampus (tidak diverifikasi). Integrasi dengan uji Jominy di lab KS untuk kalibrasi.
- Kebaruan: model Jominy/CCT-ML sudah ada di riset. Kebaruannya adalah kopling eksplisit ke geometri bola Ø90 mm + optimasi biaya paduan + output QA (target gradien kekerasan). Literatur kopling ML-CCT ke simulasi quench belum ditemukan.

**Konsep 3B – "Media TCO & Carbon Calculator" (memenuhi permintaan eksplisit brief)**
- Masalah: TCO per t klinker/semen, penghematan kWh mill, CO2e cradle-to-gate, perbandingan dengan HCCI (32 g/t) dan baseline (68 g/t).
- Metode: TCO = (laju aus g/t × harga bola) + (breakage × biaya downtime/liner damage) + Δenergi × tarif listrik. CO2e = (massa bola terkonsumsi per t) × faktor emisi produksi bola (rute EAF/scrap vs BF-BOF, faktor emisi dari literatur LCA yang perlu dicari) + Δ kWh × faktor emisi grid. Baseline kWh dari Sci. Rep. 2025 (10–25 kWh/t drive). Klaim penghematan kWh harus konservatif karena klaim vendor 5–20% tidak terverifikasi.
- Model aus: first-principles/empiris (tipe Tata Steel/Mater. Trans. 2005) yang dikalibrasi dengan 2 titik data brief (68 dan 32 g/t). JANGAN klaim model ML aus tanpa data, karena literatur ML untuk aus media tidak ditemukan.
- Kelayakan: spreadsheet transparan, biaya nol. Sangat tinggi.

**Konsep 3C – "Scrap-Blend Guard": optimasi pencampuran scrap closed-loop dengan batas tramp element**
- Masalah: batas blending scrap (bola bekas, scrap internal) agar Cu, Sn, Ni, dll. tidak melampaui batas yang merusak hot-workability/forgeability.
- Metode: linear programming biaya minimum dengan kendala kimia, plus ketidakpastian kimia scrap (Monte Carlo atau chance-constrained). ML (XGBoost tipe Schäfer 2025) hanya layak bila KS punya data heat historis. Di tahap penyisihan cukup disebut sebagai roadmap.
- Kebaruan vs SMS Metallics Optimizer: produk komersial sudah ada, jadi kebaruannya lemah kecuali difokuskan pada closed-loop bola-ke-bola (scrap bola bekas berkadar Cr/Mo tinggi sebagai sumber paduan, bukan hanya kontaminan).

**Konsep 3D – Digital twin ball mill (TIDAK direkomendasikan sebagai inti)**
- Butuh data operasi pabrik semen pelanggan, dan bukti penghematan independen lemah. Cocok sebagai roadmap fase 3 saja.

**Rekomendasi Case 03**
- Konsep terbaik: 3B (wajib di brief) + 3A sebagai mesin desain. Keduanya digabung menjadi satu "Grinding Ball Design & TCO-Carbon Platform", dengan 3C sebagai modul kendala tramp element. Ini paling sesuai dengan kriteria technical correctness (DI, CE, HT tetap dihitung eksplisit), feasibility (spreadsheet + Python), dan sustainability (CO2e, kWh, circularity).

### Gaps
- Tidak ditemukan data g/t spesifik bola tempa vs HCCI di mill semen dari sumber primer. Angka 10× bersifat sekunder dan untuk penggilingan kering umum.
- Tidak ditemukan model ML untuk laju aus media gerinda (hanya liner).
- Tidak ditemukan faktor emisi CO2e produksi bola gerinda tempa atau data rute produksi Krakatau Steel dalam pencarian ini.
- Tidak dicek apakah dataset Jominy/CCT dari paper di atas tersedia publik (open data).
- Batas numerik tramp element (Cu, Sn) untuk forgeability bola tidak dicari dalam sesi ini.

---

## Q4. Lintas-case: cara menangani data kecil, kesesuaian dengan matriks penilaian, dan risiko framing "digital-only"

### Takeaway
Pada ketiga case, data yang tersedia (3 sampel ICP, 1 field SEM, 2 titik g/t) tidak cukup untuk melatih ML yang kredibel. Strategi yang dapat dipertanggungjawabkan adalah physics-first + kuantifikasi ketidakpastian (Monte Carlo/bootstrap), dengan ML yang dilatih pada dataset publik atau diposisikan sebagai roadmap. Produk digital harus "membungkus" flowsheet, neraca massa, dan ekonomi, bukan menggantikannya.

### Cited Findings
- Bayesian optimization dirancang untuk menemukan desain baik dengan eksperimen sesedikit mungkin, saat evaluasi mahal/lambat — [arXiv 1506.01349](https://arxiv.org/pdf/1506.01349); [Taylor & Francis 2024](https://informahealthcare.com/doi/abs/10.1080/09500839.2024.2366219)
- BO + GP regression sudah dipakai untuk menyetel sistem sensor-based sorting di mineral processing/recycling (arXiv 2025) — [arXiv 2507.22766](https://arxiv.org/pdf/2507.22766v1)
- Transfer learning Bayesian untuk optimasi parameter mesin secara online dengan sampel sedikit (arXiv 2025) — [arXiv 2503.15928](https://arxiv.org/html/2503.15928v2)
- Prediksi akurat berbasis ML butuh data upstream berkualitas dan berjumlah besar (115.000 heat pada studi tramp element) — [PMC11743198](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11743198/)
- Deep learning segmentasi partikel bisa gagal bahkan dengan ~500 citra — [MDPI J. Imaging 2023](https://www.mdpi.com/2313-433x/9/7/135)
- Klaim AI vendor di sektor semen/baja sering tidak konsisten dan tanpa validasi independen — [iFactory](https://ifactoryapp.com/industries/steel-plant/steel-cdr-circular-economy-recycling-ai); [Oxmaint](https://oxmaint.com/industries/manufacturing-plant/cement-mill-energy-optimization-ai)

### Inferences
**Strategi data kecil (berlaku untuk semua case)**
- Model fisika/termodinamika/empiris sebagai inti (MIVM, DI Grossmann, konduksi panas, model wear kontak). ML dipakai sebagai: (a) surrogate cepat model fisika; (b) model yang dilatih pada data publik (Jominy/CCT, dataset citra scrap); (c) BO untuk merencanakan eksperimen pilot.
- Selalu laporkan interval (P10/P50/P90), tornado/Sobol, dan daftar asumsi bernomor. Ini menargetkan kriteria data/references/assumptions (10%) dan menjawab syarat "AI yang akuntabel".
- Rekonsiliasi neraca massa (least squares terhadap assay) adalah teknik "data-driven" yang mapan, murah, dan langsung menghasilkan output wajib.

**Skor indikatif terhadap matriks penilaian (penilaian kualitatif tim riset)**
- Case 01 – 1C+1A: teknis tinggi (neraca massa eksplisit), problem identification tinggi (data SEM tunggal → kebutuhan karakterisasi), inovasi sedang–tinggi (Monte Carlo + liberation analytics), feasibility sangat tinggi.
- Case 02 – 2A+2B: teknis tinggi bila rute refining benar secara metalurgi, inovasi sedang (model termodinamika sudah ada, kebaruan ada di integrasi), data/assumptions sangat tinggi (VoI untuk unsur tak terukur).
- Case 03 – 3B+3A: kecocokan brief tertinggi (kalkulator diminta eksplisit), inovasi sedang–tinggi (kopling desain paduan ↔ gradien kekerasan Ø90 ↔ TCO/CO2e), feasibility tinggi.

**Risiko framing "digital-only" di hadapan juri metalurgi**
- Alat digital tidak memulihkan Cu/Sn secara fisik dan tidak menggantikan perlakuan panas. Juri akan mencari flowsheet, neraca massa tertutup, dan pilihan unit operasi yang benar. Bila hal ini tipis, skor technical correctness (20%) jatuh.
- "AI washing": menyebut ML tanpa data latih atau tanpa metrik validasi akan dianggap tidak akuntabel. Harus disebut sumber data, metrik error (misalnya ±2 HRC dari literatur Jominy-ANN), dan batas berlaku.
- Kebaruan lemah bila produk komersial sudah ada (TOMRA, SMS Metallics Optimizer, MLA/QEMSCAN). Posisikan sebagai solusi untuk konteks spesifik (startup Indonesia, umpan halus, bola Ø90 mm), bukan "AI pertama".
- Framing yang disarankan: "Solusi proses/material [fisik] + platform digital decision-support yang merancang, mengukur, dan memverifikasinya." Di Extended Abstract, sisihkan sekitar 70–80% isi untuk konten teknis wajib dan sekitar 20–30% untuk arsitektur produk digital, validasi, dan roadmap implementasi.

### Gaps
- Tidak ditemukan pedoman resmi panitia tentang batas proporsi "digital vs teknik"; ini interpretasi dari matriks penilaian di brief.
- Tidak ditemukan studi yang mengukur kinerja ML pada dataset sekecil kasus ini di metalurgi sekunder. Rekomendasi physics-first berbasis penalaran, bukan bukti empiris langsung.
- Batas tool-call membuat beberapa sumber hanya terbaca dari abstrak/cuplikan (Kong 2012, Schäfer 2025, Fraunhofer, MDPI Metals 2025). Verifikasi teks lengkap disarankan sebelum mengutip angka.
