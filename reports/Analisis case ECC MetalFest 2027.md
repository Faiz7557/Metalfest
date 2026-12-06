# Membedah Tiga Case ECC MetalFest 2027

Ketiga case brief ECC MetalFest ITB 2027 punya pola yang sama: angka narasinya tidak cocok dengan tabel datanya, dan tim yang merekonsiliasi angka itu lalu menjawab rumusan masalah dengan perhitungan akan unggul. **Case 01 (REMIND, Cu dari limbah PCB)** pada dasarnya soal fisika separasi. Tabel brief hanya menunjukkan **~6 t Cu/bulan** yang hilang, bukan ±10 t, dan **98% di antaranya ada di *fine resin*** (93 t, 6,3% Cu, butir ≤130 µm). Ukuran butir itu di bawah jendela efektif semua separator kering, sehingga solusi yang tepat adalah sirkuit gravitasi basah halus (*centrifugal concentrator* + *shaking table* + magnetik), bukan separator korona. Sirkuit ini bernilai ~US$0,5–0,6 juta/tahun dengan payback ~2–4 tahun bila CAPEX ≤ US$1 juta. **Case 02 (REMIND, Sn dari solder TV)** soal termodinamika. Flux hanya memecah kulit oksida sehingga Sn dan Pb sama-sama naik, sedangkan larutan cair Sn–Pb tetap satu fasa. Pemisahan baru terjadi lewat volatilitas (distilasi vakum) atau elektrokimia (elektrorefining sulfat), sesudah Al dan Cu dibuang. Yang menentukan ekonominya adalah potongan harga yang kini diterima REMIND dan skala, bukan biaya energi. Model ilustratif tim riset menunjukkan bahwa pada 7,5 t solder/bulan, titik optimum adalah crude tin ~99% hasil distilasi vakum, dan Sn ≥99,9% baru unggul di atas ~19 t solder/bulan. **Case 03 (Krakatau Steel, grinding ball)** soal *hardenability* dan efek massa. Inti Tipe A yang hanya 48–50 HRC adalah konsekuensi kimia yang lean, sehingga strategi *dual-grade* (Cr-Mo(-B) untuk Ø70–90, C-Cr untuk Ø25–50) dengan *timed/interrupted quench* paling masuk akal. Bola baru harus mencapai ≤ ~43 g/t agar menyamai HCCI dari sisi biaya media, tetapi tuas biaya dan karbon yang dominan adalah kWh mill (≈ 2,04 US$/t klinker, sekitar 26× biaya media). Klaim brief "30 t baja per mill" dan "150 t/jam" juga tidak konsisten dengan fisika mill. Secara keseluruhan, Case 02 memberi jawaban numerik paling tegas dan ruang ilmiah paling dalam, Case 01 paling aman dan paling kuat datanya, sedangkan Case 03 paling luas cakupannya dan paling sulit dimuat dalam 4 halaman *Extended Abstract*.

> **Konvensi.** Fakta dari sumber luar diberi sitasi inline. "(brief)" merujuk ke `Case_ECC_MetalFest_ITB_2027_Case01-03.pdf`, yang teksnya sudah diperiksa ulang untuk laporan ini. **[hitungan tim riset]** atau "inferensi" menandai perhitungan dan penalaran sendiri. **[sekunder]** berarti angka berasal dari abstrak, cuplikan mesin pencari, atau kutipan pihak ketiga yang teks penuhnya tidak terbaca. **[vendor]** berarti klaim pemasok. **[belum terverifikasi]** berarti sumbernya lemah atau tidak dapat diakses. Semua riset dilakukan per 30 November 2026. Kerangka penilaian yang dipakai adalah matriks PPT TM: Ketepatan Teknis 20%, Identifikasi Masalah 15%, Inovasi 15%, Kelayakan 15%, Data & Asumsi 10%, Keberlanjutan 10%, Koherensi 5%, Penulisan 10%. Babak penyisihan berupa *Extended Abstract* (EA) maksimal 4 halaman dan 500–1.500 kata, tenggat 13 Desember 2026, dan case yang dipilih dibawa sampai final.

---

## Case 01 — Cu yang hilang ~6 t/bulan, hampir seluruhnya di *fine resin*

### Ringkasan situasi dan data kunci

REMIND (PT Daur Material Indonesia) mengolah PCB bekas lewat jalur *crushing & separating* kering menjadi *copper powder* ±85% Cu. Jalur ini juga menghasilkan tiga aliran yang dinyatakan limbah. SEM-EDX menemukan Cu di ketiganya dalam bentuk foil hingga ±235 µm (*coarse resin*), butiran hingga ±130 µm (*fine resin*), dan partikel 1–5 µm (*dust*). Sebagian besar Cu itu sudah terliberasi tetapi lolos pemisahan, dan Sn serta Pb dari solder ikut terdeteksi (brief). Tantangan utamanya adalah memulihkan Cu dari ketiga aliran "secara teknis layak, ekonomis, dan aman bagi lingkungan" (brief).

| Aliran | Massa (t/bulan) | Kadar Cu | Cu (t/bulan) | Status data (brief) |
|---|---|---|---|---|
| Feed PCB | 200 | ±20% | 40,0 | asumsi case |
| *Copper powder* | 40 | 85% | 34,0 | asumsi |
| *Coarse resin* | 67 | ±0,17% | 0,11 | estimasi; foil Cu ≤235 µm |
| *Fine resin* | 93 | 6,3% | 5,86 | assay kimia (acuan utama); Cu ≤130 µm, ada Sn |
| *Dust* | **tidak diberikan** | **tidak diberikan** | — | 1–5 µm, ber-Pb, respirabel |

Acuan ekonomi dari brief: Cu LME US$12.165/t (23 Nov 2026), kurs Rp18.250/US$, *payable copper powder* 85%. SEM-EDX berasal dari satu bidang per sampel dan bersifat semi-kuantitatif (% area). Laju massa serta kadar Cu *coarse resin* dan *dust* adalah asumsi case dan "boleh disesuaikan dengan justifikasi" (brief).

### Rekonsiliasi data: tiga angka kehilangan Cu yang tidak saling cocok

Masalah data terbesar adalah besaran Cu yang hilang. Tabel brief menutup neraca Cu hampir sempurna: 34,0 + 0,11 + 5,86 = **39,97 t** dari 40 t umpan. Dengan begitu, Cu hilang yang terukur hanya **~5,97 t/bulan (~15% Cu umpan)**, dan 98% di antaranya ada di *fine resin* **[hitungan tim riset]**. Narasi brief menulis "±10 t Cu/bulan (±20% Cu *Feed*) terbuang, setara ±US$100 ribu". Kalimat ini sendiri tidak konsisten, karena 20% dari 40 t adalah 8 t, bukan 10 t. Angka 10 t hanya mungkin bila (a) kadar umpan ~22–25%, (b) *dust* membawa ~4 t Cu yang hilang dari tabel, atau (c) narasi menghitung Cu dengan basis lain, misalnya Cu kotor sebelum resirkulasi internal. Opsi (b) juga bermasalah secara massa. Massa solid 40 + 67 + 93 sudah tepat 200 t, sehingga tabel secara implisit menetapkan massa *dust* ≈ 0, dan ~4 t Cu di dalam *dust* berkadar wajar hanya mungkin bila *dust* bermassa puluhan ton, yang akan membuat neraca melebihi 200 t **[inferensi]**. Sikap yang dapat dipertanggungjawabkan adalah memakai **base case 6 t Cu/bulan** dari tabel, menampilkan **10 t sebagai skenario atas**, dan menyatakan asumsi massa *dust* secara eksplisit, misalnya 1–3% umpan. Persentase itu asumsi, bukan angka bersumber. Dengan nilai satuan US$10.340/t Cu (12.165 × 0,85), kerugian bruto adalah ~US$61,7 ribu/bulan pada 6 t, ~US$82,7 ribu pada 8 t, dan ~US$103,4 ribu pada 10 t **[hitungan tim riset]**. Hanya angka 10 t yang cocok dengan "US$100 ribu" di narasi.

Ada tiga catatan data lain yang layak diangkat. Pertama, bukti liberasi berasal dari **satu bidang SEM per sampel**. Bukti ini konsisten dengan literatur, yang mencatat derajat liberasi 99,45% pada *fines* PCB −75 µm ([Ogunniyi & Vermaak 2009](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)), tetapi belum representatif secara statistik. Kedua, *payable* 85% berlaku untuk *copper powder* ~85% Cu. Konsentrat dengan kadar lebih rendah hampir pasti dibayar lebih rendah (lihat ekonomi). Ketiga, brief menyebut XRD/XRF sebagai data pendukung, tetapi tidak menyertakan angkanya. Kadar Sn, Pb, dan Br di *fine resin* tidak tersedia, padahal ketiganya menentukan kadar konsentrat dan klasifikasi limbah.

### Peta kebutuhan: apa yang benar-benar diminta juri

| Rumusan masalah / ruang lingkup (brief) | Yang harus dijawab | Bentuk bukti di EA |
|---|---|---|
| RM1: karakteristik Cu per limbah (ukuran, bentuk, liberasi, asosiasi) dan alasan tidak terpisah | Jendela ukuran tiap separator vs ukuran Cu; efek bentuk foil/serpih; aglomerasi; asosiasi dengan solder dan resin | Tabel "ukuran Cu vs jendela separator"; argumen kecepatan terminal |
| RM2: modifikasi/unit tambahan paling tepat + kenaikan recovery dan kadar | Pilihan teknologi per aliran (fine, coarse, dust) dengan alasan banding alternatif; target recovery dan kadar konsentrat | Matriks seleksi; BFD; target angka berbasis literatur |
| RM3: kelayakan ekonomi + pengelolaan residu (resin, serat kaca, dust ber-Pb) | Tambahan pendapatan, CAPEX/OPEX, payback, sensitivitas harga dan kadar; rute residu | Rumus + tabel ekonomi; tornado; rute residu dan regulasi |
| Wajib teknis | Pemilihan teknologi, diagram alir, neraca massa total dan Cu **sebelum–sesudah** | Tabel neraca dua kolom |
| Wajib ekonomi | CAPEX, OPEX, tambahan pendapatan, payback, sensitivitas harga dan kadar Cu | Tabel + rumus; skenario 6 t vs 10 t |
| Wajib lingkungan & K3 | Dust ber-Pb, limbah B3, pemanfaatan resin dan serat kaca | Hierarki kontrol; NAB Pb; kode B3; rute NMF |
| Keluaran tahap lanjut | Laporan, diagram alir, lampiran perhitungan, referensi | Lampiran tabel asumsi |

### Masalah utama dan akar masalah: separator kering buta terhadap Cu halus dan pipih

Akar masalahnya adalah **fisika separasi, bukan liberasi**. Semua separator densitas dan konduktivitas kering kehilangan efisiensi di bawah ~0,5 mm. Separator korona-elektrostatik bekerja optimal pada **0,6–1,2 mm** dan menjadi sulit di bawah 0,6 mm karena partikel halus saling menolak, menarik, atau menggumpal ([Li dkk. 2007](https://www.sciencedirect.com/science/article/abs/pii/S0304389407014148) [sekunder]; [Duan dkk. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4213985/)). *Air table* bekerja pada kira-kira 2,8–0,25 mm ([J. Hazard. Mater. 2016](https://pubmed.ncbi.nlm.nih.gov/26985873/) [sekunder]). Cu di *fine resin* (≤130 µm) dan *dust* (1–5 µm) berada di bawah jendela efektif semua unit itu, sehingga Cu yang sudah bebas pun terbawa ke fraksi ringan.

Mekanisme kedua adalah **bentuk**. Komunisi logam ulet menghasilkan partikel pipih dan memanjang. Untaian Cu dari jalur PCB cenderung melayang atau terbawa aliran, sedangkan Cu yang lebih kompak (dari mur, tepi) berperilaku berbeda ([Ogunniyi & Vermaak 2009](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)). Dalam pemisah udara, pemisahan dikendalikan kecepatan terminal, yang pada rezim Stokes sebanding dengan (ρp − ρudara)·d². Akibatnya, butir Cu 100 µm (ρ 8,9) dapat mengendap secepat butir epoksi/kaca ~300 µm (ρ ~1,9), dan faktor bentuk foil menurunkan kecepatan Cu lebih jauh lagi **[inferensi]**. Itu menjelaskan mengapa foil hingga 235 µm terbawa ke *coarse resin* dan butir hingga 130 µm ke *fine resin*. Mekanisme ketiga adalah **partikel komposit**: resin dan serat kaca menempel pada foil Cu, sehingga fraksi +1 mm butuh *re-grinding* ([Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)). Brief menyatakan sebagian besar Cu sudah bebas, sehingga mekanisme ini bersifat sekunder. Mekanisme keempat adalah **ketiadaan sirkuit *fines***. *Dust* 1–5 µm jauh di bawah jendela fisik mana pun dan hanya dapat ditangkap di *baghouse*, lalu diolah secara hidrometalurgi atau dijual ke smelter.

Implikasinya sederhana dan kuantitatif. Karena *fine resin* memegang ~14,6% Cu umpan dan ~98% Cu yang hilang, tuas ekonomi hampir sepenuhnya ada di aliran ini. *Coarse resin* hanya membawa 0,11 t Cu/bulan (≈ US$1,1 ribu/bulan) **[hitungan tim riset]**, terlalu kecil untuk membiayai unit baru.

### Opsi solusi dibandingkan

| Aliran / opsi | Kinerja literatur | Kelebihan | Kelemahan | Penilaian |
|---|---|---|---|---|
| *Fine resin*: *shaking table* basah + magnetik kering | Meja: 40,8% Cu pada recovery 95,4% (umpan 12% Cu); setelah magnetik 73,9% Cu, recovery >92% ([Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)) | Teknologi mapan, murah, terdokumentasi pada PCB | Kapasitas meja turun ke ~0,3 t/jam untuk umpan 100–37 µm ([911Metallurgist](https://www.911metallurgist.com/equipment/wilfley-shaker-table/)); butuh air | **Inti (cleaner)** |
| *Fine resin*: konsentrator sentrifugal (Falcon/Knelson) | Knelson pada *fines* WPCB: recovery Cu 96,0% pada kadar 40,1% ([ITU Research](https://research.itu.edu.tr/en/publications/recovery-of-valuable-metals-from-wpcb-fines-by-centrifugal-gravit/)); Falcon satu tahap: 95,97% pada 4,47% Cu (fraksi halus) ([J. Serb. Chem. Soc. 2023](https://doiserbia.nb.rs/img/doi/0352-5139/2023/0352-51392300056G.pdf) [sekunder]) | Recovery tinggi untuk <100 µm | Kadar satu tahap rendah bila umpan miskin; butuh *cleaner* | **Inti (rougher)** |
| *Fine resin*: *multi-gravity separator* (MGS) | Recovery Cu 94% (100–300 µm) dan 81,5% (<100 µm) ([Minerals 2025](https://doi.org/10.3390/min15121259) [sekunder]) | Baik untuk ultrahalus | Kapasitas kecil, jarang di Indonesia | Alternatif rougher |
| *Fine resin*: flotasi balik tanpa reagen | Recovery Cu 31–66%, rasio pengayaan hanya 1,44–2,21 ([Ogunniyi & Vermaak 2009](https://repository.up.ac.za/server/api/core/bitstreams/e828abe9-6148-4737-910f-24f1552bbb7d/content)) | Murah | Upgrade buruk; Cu memanjang terbawa buih | Tidak direkomendasikan sebagai tahap utama |
| *Fine resin*: wet jigging + flotasi | Recovery 95,64%, kadar 71,26% ([PubMed 26143534](https://pubmed.ncbi.nlm.nih.gov/26143534/)) | Kadar tinggi | Dua unit basah, kompleksitas lebih tinggi | Alternatif yang layak dibandingkan |
| *Fine resin*: bed fluidisasi kering (TDSB) | Recovery logam 73–83% untuk −0,125 mm, tetapi kadar hanya 6–10% logam ([Duan dkk. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4213985/)) | Tanpa air | Kadar terlalu rendah | Hanya pra-konsentrator |
| *Fine resin*: korona-elektrostatik | Optimal 0,6–1,2 mm ([Li dkk. 2007](https://www.sciencedirect.com/science/article/abs/pii/S0304389407014148) [sekunder]) | Kering | Di luar jendela untuk ≤130 µm | **Tolak** untuk fine resin |
| *Coarse resin*: tuning klasifier/air table, recycle fraksi halusnya | Cu hanya 0,11 t/bulan | Murah | Nilai kecil | Perbaikan operasional saja |
| *Dust*: baghouse + jual/toll ke smelter | — | Sederhana | Smelter membatasi halogen dalam e-scrap ([E3S 2023](https://www.e3s-conferences.org/articles/e3sconf/pdf/2024/73/e3sconf_ipmc2023_02007.pdf)) | **Default** bila massa dust kecil |
| *Dust* + slime: leach H₂SO₄/H₂O₂ → EW serbuk Cu | Pelindian Cu 99,47% ([ACS Omega 2022](https://pubs.acs.org/doi/10.1021/acsomega.1c06173)); hidromet SX-EW hingga 98% recovery pada kemurnian 99,64–99,84% ([RSC ESA 2026](https://pubs.rsc.org/en/content/articlehtml/2026/va/d5va00348b)) | Menghasilkan Cu ~99% yang menaikkan kadar blend | Efisiensi arus EW pada larutan e-waste riil bisa jatuh hingga 12% ([ResearchGate](https://www.researchgate.net/publication/274638727_The_Influence_of_Impurity_Ions_on_The_Electrowinning_of_Copper_from_Waste_PCBs_Leaching_Solutions) [sekunder]); limbah cair B3 | Opsi fase 2 bila Cu di dust + slime ≳1–2 t/bulan |

### Konsep solusi rekomendasi: sirkuit gravitasi basah halus yang menempel di jalur kering

Rekomendasi tim riset adalah menambah **sirkuit gravitasi basah kecil khusus *fine resin***, lalu menangani *dust* secara tertutup dan memperbaiki *coarse resin* secara operasional saja. Alur bloknya **[sintesis tim riset dari literatur]** sebagai berikut. *Fine resin* 93 t/bulan direpulp dalam tangki, kemudian dideslime atau diklasifikasi dengan hidrosiklon kecil pada ~38–45 µm. Fraksi ~38–150 µm masuk *rougher* konsentrator sentrifugal (Falcon/Knelson semi-batch) yang diset untuk recovery tinggi. Konsentrat rougher lalu dibersihkan di *shaking table* dek halus (*cleaner*) yang diset untuk kadar, dengan tailing cleaner dikembalikan ke rougher. Konsentrat dikeringkan, lalu melewati separator magnetik kering untuk membuang Fe dan sebagian paduan Sn/Pb-Fe, mengikuti urutan Burat & Özer. Slime −38 µm digabung dengan *dust* dari *baghouse* sebagai aliran "ultrahalus" yang dijual/di-*toll* ke smelter, atau di fase 2 diolah dengan pelindian. Air proses disirkulasikan tertutup lewat *thickener* dan *filter press*, sehingga tailing keluar sebagai *cake* basah ber-Pb.

Kapasitasnya kecil. Umpan 93 t/bulan setara **0,13 t/jam pada operasi 24/7** atau ~0,26 t/jam pada 16 jam × 22 hari **[hitungan tim riset]**. Itu cukup untuk satu Falcon kelas SB40 (0–0,3 *short ton*/jam, umpan maks ~1,5 mm; [Geneq/Sepor](https://geneq.com/materials-testing/en/product/sepor/centrifugal-concentrators-12110)) atau 2–3 meja rougher, ditambah satu meja *cleaner*. Satu hal yang perlu diwaspadai: partikel solder Sn/Pb (ρ ~7,3–11) akan ikut ke konsentrat densitas dan menurunkan kadar Cu. Ini inferensi dari densitas dan harus diuji di lab.

**Target angka dan neraca massa sebelum–sesudah [hitungan tim riset; recovery dan kadar diekstrapolasi dari literatur, belum diuji pada umpan REMIND].** Basis perhitungannya adalah recovery Cu sirkuit 80% (rentang 70–90%) dan konsentrat bersih 60% Cu (rentang 40–75%).

| Aliran | Sebelum: massa (t) | Sebelum: Cu (t) | Sesudah: massa (t) | Sesudah: Cu (t) |
|---|---|---|---|---|
| *Copper powder* | 40,0 | 34,00 | 40,0 | 34,00 |
| Konsentrat Cu baru (60% Cu) | — | — | 7,8 | 4,69 |
| Tailing *fine resin* (cake basah, kering-basis) | 93,0 | 5,86 | 85,2 | 1,17 (≈1,4% Cu) |
| *Coarse resin* | 67,0 | 0,11 | 67,0 | 0,11 |
| *Dust* | ~0 (tidak diberikan) | — | asumsi 2 t (1% umpan) | asumsi; dijual/toll |
| **Recovery Cu total** | | **85,0%** | | **96,7%** |

Ada satu trade-off yang wajib ditulis eksplisit: **konsentrat di bawah 85% Cu akan menurunkan kadar *copper powder* bila dicampur**. Menambahkan 4,5 t Cu dalam konsentrat ke 40 t produk 85% menghasilkan blend 75,1% bila konsentrat berkadar 40%, 81,1% pada 60%, 83,7% pada 75%, dan justru naik ke 86,4% bila Cu datang sebagai serbuk elektrowinning 99% **[hitungan tim riset]**. Keputusan desainnya karena itu bercabang dua. Opsi pertama adalah menjual konsentrat 40–75% Cu sebagai produk terpisah dengan *payable* lebih rendah. Opsi kedua adalah mengolah sebagian konsentrat atau slime lewat pelindian + elektrowinning menjadi serbuk Cu ~99% yang dapat di-blend tanpa menurunkan kadar. Elektrowinning memang bisa menghasilkan serbuk pada rapat arus tinggi dan Cu²⁺ rendah ([US 7.494.580](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7494580) [sekunder]). Laporan sebaiknya menyajikan dua titik operasi, yaitu "recovery tinggi" (~90% recovery pada ~40% Cu) dan "kadar tinggi" (~75% Cu pada recovery lebih rendah).

### Ekonomi awal: nilai Cu cukup untuk membiayai sirkuit di bawah US$1 juta

Rumus dasarnya **[hitungan tim riset]**:

- Tambahan pendapatan (US$/bulan) = m_Cu,fine × R × LME × p, dengan m_Cu,fine = 5,86 t, LME = 12.165, dan p = *payable*.
- Dalam rupiah: dikali kurs 18.250.
- Nilai per t Cu terkandung pada p = 0,85: **US$10.340 ≈ Rp188,7 juta**.

| Recovery R | Cu pulih (t/bulan) | US$/bulan | US$/tahun | Rp juta/bulan |
|---|---|---|---|---|
| 60% | 3,52 | 36.350 | 436.200 | 663 |
| 70% | 4,10 | 42.410 | 508.900 | 774 |
| 80% | 4,69 | 48.470 | 581.600 | 885 |
| 90% | 5,27 | 54.530 | 654.300 | 995 |

Sebagai konteks, pendapatan *powder* eksisting adalah 34 t × US$10.340 ≈ US$351,6 ribu/bulan, sehingga R = 70% menaikkan pendapatan Cu sekitar 12% **[hitungan tim riset]**. Pasar memperlakukan *payable* sebagai persentase LME yang makin dalam diskonnya untuk kadar lebih rendah. Granul Cu #2 (93–97% Cu) misalnya diperdagangkan pada 84–85% LME ([Argus](https://www.argusmedia.com/en/news/2063389-copper-granule-discounts-widen-as-global-supply-surges)), sedangkan *bare bright scrap* mencapai 98,5–99% ([SMM, Jul 2026](https://news.metal.com/en/newscontent/104018726-smm-analysis-copper-prices-remain-elevated-as-global-copper-scrap-payabilities-rise-before-stabilizing)). Tidak ada smelter yang mempublikasikan skedul *payable* e-scrap. Karena itu *payable* konsentrat baru harus diperlakukan sebagai variabel sensitivitas (60–90%), bukan angka tetap 85%.

CAPEX sirkuit gravitasi halus skala PCB tidak ditemukan di literatur, jadi gunakan kerangka **CAPEX maksimum yang dapat dibenarkan** **[hitungan tim riset]**. Rumusnya: CF tahunan = pendapatan × (1 − rasio OPEX), dengan asumsi rasio OPEX 50% (bukan angka bersumber); NPV = −CAPEX + Σ CF_t/(1+i)^t dengan i = 12% dan n = 10 tahun (faktor anuitas 5,65); payback = CAPEX/CF.

| CAPEX asumsi | R = 70%: payback | R = 70%: NPV₁₀ | R = 85%: payback | R = 85%: NPV₁₀ |
|---|---|---|---|---|
| US$0,50 juta | 2,0 th | US$0,94 juta | 1,6 th | US$1,25 juta |
| US$0,75 juta | 2,9 th | US$0,69 juta | 2,4 th | US$1,00 juta |
| US$1,00 juta | 3,9 th | US$0,44 juta | 3,2 th | US$0,75 juta |

Angka CAPEX hendaknya diturunkan dari penawaran vendor (pemasok China atau lokal) dikali faktor Lang ~3–4 untuk pabrik padatan. Faktor Lang adalah nilai buku teks yang tidak bersumber di riset ini. Untuk sensitivitas, pendapatan linear terhadap harga Cu, *payable*, kadar *fine resin*, dan recovery, sehingga ±20% pada salah satunya menggeser pendapatan ±20%. Kadar adalah satu-satunya variabel non-linear: kadar umpan yang lebih rendah biasanya menurunkan recovery sekaligus kadar konsentrat, dan karenanya juga *payable*. Tabel dua dimensi kadar × harga Cu menangkap efek ini lebih jujur daripada tornado biasa. Literatur tekno-ekonomi daur ulang PCB memakai NPV dan *discounted payback* dengan sensitivitas pada utilisasi, kandungan material, harga, kemurnian, dan biaya umpan ([Cucchiella dkk. 2016](https://econpapers.repec.org/RePEc:eee:rensus:v:64:y:2016:i:c:p:749-760)). Literatur juga menunjukkan bahwa smelting *black copper* baru layak di ~30.000 t/tahun ([Ghodrat dkk. 2016](https://researchers.westernsydney.edu.au/en/publications/techno-economic-analysis-of-electronic-waste-processing-through-b/)). Jauh di bawah skala itu, *fine resin* REMIND (~1.116 t/tahun) memang cocok untuk *physical upgrading*, bukan smelting.

### K3, lingkungan, dan regulasi Indonesia

**Pb yang menentukan desain ventilasi, bukan Cu.** Permenaker 5/2018 menetapkan NAB Pb anorganik **0,05 mg/m³**, NAB debu Cu 1 mg/m³ (uap Cu 0,2 mg/m³), dan Indeks Pajanan Biologi Pb darah **30 µg/100 mL** ([Permenaker 5/2018, BN 2018/567](https://peraturan.go.id/files/bn567-2018.pdf); [pedoman Kemnaker, mirror ITS](https://www.its.ac.id/burb/wp-content/uploads/sites/106/2023/07/Pedoman-Permenaker-No.5-Th.-2018-13072018-ttg-penerapan-K3-lingkungan-kerja.pdf)). Studi bengkel daur ulang WPCB menemukan risiko logam berat tertinggi di zona *crushing* ([RSC Adv. 2023](https://pubs.rsc.org/en/content/articlehtml/2023/ra/d3ra03164k)). NIOSH mengukur Pb ~15× PEL OSHA pada pekerja yang mengganti filter di fasilitas e-scrap dan melarang pembersihan dengan udara tekan ([NIOSH HHE 2016-0242](https://www.cdc.gov/niosh/hhe/reports/pdf/2016-0242-3315.pdf) [sekunder]). Debu PCB juga mudah terbakar: Kst debu epoksi tercatat 121 bar·m/s (St 1), meski sumber lain menaruhnya di St 2 ([Industrial Clean Air Products](https://industrialcleanairproducts.com/kst-values-dust-explosion-severity/)), dan kelas St didefinisikan di [GESTIS-STAUB-EX](https://staubex.ifa.dguv.de/HTML-Dokumente/ERLT6E.HTM). Hierarki kontrol yang diusulkan **[sintesis tim riset]** adalah sebagai berikut. Eliminasi dilakukan dengan memproses *fine resin* secara basah sehingga debu respirabel baru tertekan di sumber; ini sekaligus nilai tambah K3 dari pilihan teknologi. Kontrol teknik berupa *crusher*/ayakan/konveyor tertutup bertekanan negatif, LEV di titik transfer, *pulse-jet baghouse* membran PTFE + HEPA, kolektor di luar ruangan dengan *explosion vent*/*suppression* dan *grounding*, serta pembersihan basah atau vakum HEPA. Kontrol administratif berupa zonasi bersih/kotor, ruang ganti dan shower, dan pemantauan Pb darah tiap 6 bulan dengan *action level* internal 20 µg/dL. APD minimal respirator P3/P100.

**Regulasi B3.** PP 22/2021 Lampiran IX memuat daftar limbah B3 ([BPK](https://peraturan.bpk.go.id/Details/161852/PP-No-22-Tahun-2021)). PCB tercatat sebagai **B107d** ("limbah elektronik termasuk ... PCB"), kategori bahaya 2, menurut tabel turunan peraturan daerah yang perlu dicek ulang ke Lampiran IX ([lampiran Perwal](https://peraturan.bpk.go.id/Download/204789/79%20Lampiran%20perwal%20Limbah%20B3%20(%20jadi).pdf) [sekunder]). Permen LHK 6/2021 mengatur penyimpanan, pengangkutan, pemanfaatan, dan pengolahan ([Permen LHK 6/2021](https://dinaspmptsp.pemalangkab.go.id/wp-content/uploads/PERMEN-LHK-6-2021.pdf)). TPS LB3 kini cukup memakai Rincian Teknis dalam Persetujuan Lingkungan ([KLHK Rintek TPS LB3](https://pelayananterpadu.menlhk.go.id/images/berita/2023/RINTEKTPSLB3.pdf)). Inferensinya: semua aliran resin dianggap B3 secara default, dan pengecualian hanya mungkin lewat uji karakteristik (TCLP/LD50). *Dust* dan tailing basah ber-Pb tetap B3.

**Residu non-logam (~70% massa PCB; [Marques dkk. 2013](https://springerplus.springeropen.com/track/pdf/10.1186/2193-1801-2-521)).** Ada tiga rute yang terdokumentasi. Pertama, substitusi agregat halus beton/paving ≤10% ([Pianchaiyaphum dkk. 2021, via repositori Najah](https://repository.najah.edu/bitstreams/cede0eca-faf9-476c-9ac2-f068ef767d1e/download) [sekunder]). Kedua, filler PP ~30 wt%, dengan kenaikan kekuatan lentur hingga 87,8% ([Zheng dkk. 2009](https://read.qxmd.com/read/18691811/the-reuse-of-nonmetals-recycled-from-waste-printed-circuit-boards-as-reinforcing-fillers-in-the-polypropylene-composites)). Ketiga, *co-processing* di kiln semen, misalnya fasilitas Nathabumi/GreenZone SBI di Narogong yang memegang izin pemanfaatan B3 ([SBI](https://solusibangunindonesia.com/en/sustainability/circular-economy/)), dengan batas input halogen menurut pedoman GIZ/Holcim ([Holcim guidelines](https://www.holcim.com/sites/holcim/files/images/guidelines_pre-coprocem_2019_web.pdf)). Pembakaran terbuka harus dilarang tegas, karena pemanasan papan melepas ~50% Br BFR sebagai HBr dan prekursor PBDD/F ([RSC Adv. 2023](https://pubs.rsc.org/en/content/articlehtml/2023/ra/d2ra08223c)). *Coarse resin* (0,17% Cu) adalah kandidat terbaik untuk filler/beton, sedangkan tailing *fine resin* lebih cocok ke *co-processing* setelah Cu-nya dipungut **[inferensi]**.

### Sudut inovasi

Teknologi gravitasi halus itu sendiri mapan, jadi pembedanya harus datang dari integrasi dan kuantifikasi. Ada empat sudut yang dapat dipertahankan. Pertama, **rekonsiliasi neraca massa sebagai temuan**: menunjukkan bahwa masalahnya 6 t, bukan 10 t, lalu menargetkan aliran yang memegang 98% kehilangan. Kedua, **desain dua titik operasi (grade vs recovery) yang dikaitkan dengan aritmetika blend 85%**, sehingga keputusan "jual terpisah vs upgrade ke serbuk EW" bersifat kuantitatif. Ketiga, **K3 by design**: pemrosesan basah sebagai eliminasi debu Pb, bukan sekadar APD. Keempat, **produk pendukung keputusan** berupa *twin* neraca massa terekonsiliasi dengan TEA Monte Carlo (P10/P50/P90), yang dalam riset sebelumnya dinilai sebagai produk digital paling relevan untuk Case 01. Literatur tekno-ekonomi PCB yang ditemukan hanya memakai sensitivitas deterministik ([Cucchiella dkk. 2016](https://eprints.whiterose.ac.uk/106278/1/Koh_RSER_european_recycling_paper.pdf)). Notula TM menyatakan metode lama yang lebih efektif tetap dihargai (KB tim), sehingga pilihan teknologi "biasa" yang dibenarkan secara kuantitatif tidak menjadi kelemahan.

### Risiko dan celah data yang harus ditutup

Risiko teknis terbesar adalah **kadar konsentrat** pada umpan 6,3% Cu, yang bisa jauh di bawah angka literatur karena literatur memakai umpan 12% Cu ([Burat & Özer 2018](http://www.journalssystem.com/ppmp/pdf-80635-20979?filename=Physical+separation+route.pdf)), serta **solder yang ikut ke konsentrat**. Risiko ekonomi terbesar adalah ***payable* konsentrat** yang tidak diketahui. Celah data yang harus dinyatakan sebagai asumsi adalah massa dan assay *dust*, assay Sn/Pb/Br/Au/Ag pada *fine* dan *coarse resin*, spesifikasi pembeli *powder* (penalti Sn, Pb, Fe), CAPEX/OPEX vendor, kebutuhan air dan biaya pengolahannya, serta status izin B3 REMIND, yang tidak dapat diverifikasi secara publik menurut riset profil sebelumnya. Validasi minimum yang perlu diusulkan untuk Full Paper adalah uji meja dan Falcon skala lab pada *fine resin*, SEM multi-bidang atau MLA, dan uji Kst/TCLP debu.

---

## Case 02 — Sn bernilai 96% dari logam, dan flux tidak bisa memisahkannya

### Ringkasan situasi dan data kunci

Sebuah fasilitas daur ulang membongkar board TV dengan *Dismantling Machine Furnace*. Board dipanaskan sampai solder meleleh, lalu lelehan dikutip dan dijual apa adanya dengan potongan besar (brief). Tantangannya adalah merancang rute pemurnian yang menaikkan Sn dari 43,4% menuju spesifikasi pasar, memisahkannya dari Pb, lalu menentukan **"sampai tingkat kemurnian berapa investasi masih layak ... dan pada skala berapa kesimpulan itu berubah"**, didukung neraca massa dan model kelayakan (brief).

| Unsur (%, ternormalisasi; brief) | V1 (PR-04) base | Y2 tanpa flux | Y2 dengan flux |
|---|---|---|---|
| Sn | 36,17 | 39,58 | 43,39 |
| Pb | 45,87 | 35,91 | 40,05 |
| Al | 11,03 | 15,07 | 9,86 |
| Cu | 4,62 | 5,62 | 4,57 |
| Zn+Ca+Ni+Fe | 2,31 | 3,83 | 2,14 |
| Sn/Pb | 0,79 | 1,10 | 1,08 |

Parameter ekonomi dari brief adalah sebagai berikut. LME cash 24 Nov 2026: Sn US$40.825/t, Pb US$1.786/t, Cu US$12.035/t. Kurs Rp18.275/US$. Listrik I-3/TM Rp1.114,74/kWh. Asumsi yang boleh diubah: umpan 300 t board/bulan, yield solder 2,5% (7,5 t solder/bulan), upah operator Rp5,4 juta/bulan, WACC 12%, umur 10 tahun, 300 hari/tahun. Spesifikasi LME (BS EN 610, grade 99,85) mensyaratkan Sn ≥99,85% dengan batas maksimum Pb, Cu, dan Sb 0,050%, As dan Bi 0,030%, Fe 0,010%, Al, Zn, dan Cd 0,0010%, serta total pengotor ≤0,150% ([LME](https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf)).

**Nilai yang dipertaruhkan [hitungan tim riset].** Pada komposisi Y2 dengan flux, 7,5 t/bulan mengandung **3,25 t Sn dan 3,00 t Pb** (39,1 dan 36,0 t/tahun). Nilai Sn ≈ US$132,9 ribu/bulan (Rp2,43 miliar), sedangkan Pb hanya US$5,4 ribu. Porsi Sn dalam nilai Sn+Pb adalah **96,1%**, sedikit lebih tinggi dari "≈95%" di brief. **Setiap 10 poin persen *payable* Sn bernilai ~US$159 ribu/tahun (Rp2,9 miliar).** Inilah tuas keputusan utamanya. Biaya energi tidak relevan sebagai tuas: dengan 98–480 kWh/t, biaya energi hanya US$6–29/t Sn, atau <0,1% nilai Sn.

### Rekonsiliasi dan kritik data

Ada lima masalah data yang perlu dinyatakan. **Pertama, persentase efek flux tidak bisa direproduksi dari tabel ternormalisasi.** Dari tabel, Sn naik 43,39/39,58 = +9,6% dan Al turun −34,6%, bukan +26,1% dan −24,7%. Jadi angka narasi pasti mengacu pada konsentrasi terukur sebelum normalisasi (Gambar 1b brief) **[hitungan tim riset]**. Tim perlu menyebut basis mana yang dipakai. **Kedua, satu sampel per kondisi tanpa replikasi**, dan V1 vs Y2 berbeda jauh rasio Sn/Pb-nya (0,79 vs 1,10). Ini menandakan variabilitas umpan antar-*batch* yang besar, sehingga neraca massa sebaiknya diberi rentang. **Ketiga, Ag, Bi, Sb, dan As tidak diuji**, padahal Sb, As, dan Bi dibatasi LME (brief). Batas Bi 0,030% dan Sb 0,050% bisa mengikat. **Keempat, Al 10–15% hampir pasti logam yang terbawa secara fisik** (sirip *heat sink*, kaleng kapasitor, *shield*), bukan terlarut. Inferensi ini berdasar fakta buku teks bahwa kelarutan Al dalam Sn/Pb cair pada 250–400 °C sangat rendah; *heat sink* Al dari PCB memang aliran yang dikenal ([J. Hazard. Mater. 2020, katalog UTB](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c369t-9b4e47aa112b0b0e389b8295cc8d308ea29562813f2ce884ac18ec27de81cc423/Details)). Karena Al ikut dinormalisasi, kadar "43,4% Sn" menyesatkan: pada basis logam solder, Sn/(Sn+Pb) = **52,0%**, hipoeutektik terhadap eutektik 61,9% Sn **[hitungan tim riset]**. **Kelima, skala.** 7,5 t/bulan setara hanya **0,30 t/hari**, sedangkan tungku distilasi vakum komersial berkapasitas 5–10 t/hari ([listing vendor](https://china.org.ru/product/1600513258579) [vendor]) hingga 20–30 t/hari ([US 9.540.709](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9540709)). Selain itu, status "LME grade" membutuhkan merek terdaftar LME dengan riwayat produksi ([LME Tin guidance](https://www.lme.com/-/media/Files/Physical-services/Brands/Listing-process/Tin-guidance-notes.pdf)). Bagi recycler kecil, target realistisnya adalah ingot ≥99,9% yang memenuhi komposisi BS EN 610 dan dijual di luar bursa.

### Peta kebutuhan

| Rumusan masalah / lingkup (brief) | Yang harus dijawab | Bentuk bukti |
|---|---|---|
| RM1: mengapa flux menaikkan logam terkutip tetapi tidak mengubah Sn/Pb; apa yang bisa dan tidak bisa dilakukan flux | Mekanisme oksida–koalesensi; Sn–Pb larut sempurna dalam fasa cair; flux mengeluarkan Zn/Al | Penjelasan termokimia + Ellingham; satu kalimat "flux = alat pengutipan, bukan pemisah" |
| RM2: rute kadar Sn setinggi mungkin; urutan, kondisi operasi, alasan; di tahap mana tiap pengotor keluar | Urutan liquation → drossing → distilasi vakum → elektrorefining sulfat; peta pengotor | BFD + tabel peta pengotor |
| RM3: neraca massa tertutup; recovery Sn per tahap; komposisi tiap aliran; banding LME | Neraca per tahap dengan aliran samping (skim, dross, kondensat Pb, slime) | Tabel neraca + kolom LME |
| RM4: CAPEX, OPEX tetap/variabel, pendapatan Sn & Pb, NPV, IRR, payback; kemurnian layak dan skala perubahan kesimpulan | Model bertingkat kemurnian × skala; titik impas | Tabel NPV per level; kurva atau tabel skala silang |
| Wajib teknis | Diagram alir, kondisi operasi, neraca massa **dan energi**, recovery per tahap | Tabel energi per tahap |
| Wajib ekonomi | Termasuk **biaya per kg Sn**, sensitivitas harga dan skala, titik impas | Baris biaya/kg Sn |
| Wajib lingkungan & K3 | Pb dan residu B3, fume, energi, keselamatan, regulasi | Tabel residu-outlet-regulasi |
| Keluaran | Rekomendasi tegas, BFD, lampiran neraca dan model, **tabel asumsi terpisah**, sensitivitas | Lampiran |

### Masalah utama dan akar masalah: satu fasa cair, banyak pengotor padat

**Mekanisme flux.** Dross pada solder cair adalah "kantong solder baik" yang terbungkus kerak oksida Sn dan Pb ([US 5.755.889](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5755889)). Flux klorida seperti ZnCl₂ bereaksi dengan oksida timah dan merusak film oksida pada solder Pb–Sn, sedangkan flux rosin + NH₄Cl mengubah oksida menjadi abietat yang larut ([US 6.630.036](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6630036)). Rantai mekanismenya **[inferensi]** adalah: oksida dilarutkan atau dikonversi, tegangan antarmuka logam/oksida turun, tetesan berkoalesensi, dan lebih banyak logam masuk ke kolam kutipan. Logam yang dibebaskan adalah solder dengan rasio Sn/Pb yang sama, sehingga Sn dan Pb naik hampir setara (+26,1% vs +28,3%) dan rasionya tetap (1,10 → 1,08). Flux tidak dapat memisahkan Sn dari Pb karena cairan Sn–Pb adalah satu fasa yang larut sempurna dan mendekati ideal. Pemodelan MIVM memperlakukan sistem ini sebagai larutan cair tunggal ([Kong dkk. 2012](https://link.springer.com/article/10.1007/s11663-012-9726-3); [You dkk. 2021](https://doaj.org/article/583dd2e36aca4f508de9ebc857d15c27)). Penurunan Zn (−52,8%) dan Al (−24,7%) konsisten dengan klorinasi atau *fluxing* oksida yang stabil ke slag, yaitu prinsip yang sama dengan *drossing* NH₄Cl/ZnCl₂. Pergeseran kecil Sn/Pb ke arah Pb dapat dijelaskan oleh tiga hal **[inferensi, buku teks]**: Sn sedikit lebih mudah teroksidasi daripada Pb, Sn terkonsumsi ke intermetalik Cu₆Sn₅/Cu₃Sn di pad, dan papan TV mungkin memakai solder kaya-Pb. Kesimpulan yang harus tertulis: **flux adalah alat pengutipan dan pembersih Zn/Al, bukan alat pemisah Sn–Pb.**

**Akar masalah rute.** Pemisahan Sn–Pb hanya bisa memanfaatkan perbedaan sifat di luar langkah flux: tekanan uap (distilasi vakum), elektrokimia (elektrorefining), partisi padat–cair (kristalisasi), atau afinitas oksigen/klorin (Harris/klorinasi). Sebelum itu, pengotor padat harus dibuang dulu. Paten Metallo/Aurubis menyebut Cu, Ni, Fe, Zn, dan Al membentuk intermetalik yang menyumbat peralatan distilasi vakum, sehingga umpan harus dibersihkan sampai Ni, Fe, Zn, dan Al masing-masing ≤0,1% ([US 11.839.938](https://patents.google.com/patent/US11839938)). Studi paduan Sn–Pb (53–60% Sn) menunjukkan bahwa tanpa *decopperising* rute ini hanya mencapai grade O3 (99,5% Sn, 0,009% Pb) dengan yield ~68%, dan grade O1 dengan ekstraksi langsung ≥90% memerlukan *decopperising* lebih dulu ([ProQuest 2644407865](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2644407865) [sekunder]).

Ada satu hitungan yang jarang disadari. Cu sekitar 4,6% jauh di atas kelarutan eutektik, sehingga sebagian besar Cu hadir sebagai partikel Cu₆Sn₅ atau kawat yang terbawa. Cu₆Sn₅ mengandung ~61% Sn, atau **1,56 kg Sn per kg Cu**. Bila seluruh Cu dibuang sebagai dross intermetalik, ~534 kg Sn/bulan (**~16% Sn umpan**) ikut terkunci di dross **[hitungan tim riset]**. Karena itu dross Cu–Sn wajib didaur ulang, dan masuknya Cu sebaiknya ditekan sejak di tungku pembongkar (suhu dan waktu lebih rendah, penyaringan lelehan).

### Opsi solusi dibandingkan

| Opsi pemisahan Sn–Pb | Data kunci | Kelebihan | Kelemahan | Penilaian |
|---|---|---|---|---|
| Distilasi vakum (950–1.100 °C, ≤20 Pa) | Sn di kondensat Pb hanya 0,052–0,085% ([Kong 2012](https://link.springer.com/article/10.1007/s11663-012-9726-3)); residu berkadar 98,67% Sn dengan direct yield Sn 97,6–97,8% pada 1.473 K dan 99,41–99,99% pada 1.173 K ([Pu dkk., J-STAGE 2018](https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en)); industri 982 °C, 1,2 Pa, residu crude Sn masih 0,6–10% Pb ([US 11.839.938](https://patents.google.com/patent/US11839938)); tiga tahap seri menargetkan ≤0,005% Pb ([USPTO 12.060.626](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12060626) [sekunder]) | Recovery tinggi, produk Pb bersih, tanpa reagen, mapan di China dan Aurubis | Perlu pra-perlakuan; satu tahap belum memenuhi Pb ≤0,05% | **Inti** |
| Elektrorefining sulfat (H₂SO₄ + kresol/fenol-sulfonat) | Pb mengendap sebagai PbSO₄ di slime **[inferensi buku teks]**; 99,322% Sn pada H₂SO₄ vs 99,914% pada MSA di satu studi ([Son dkk. 2015](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-80cc5b0e-f5a3-4a9c-be4f-9ffe9e2f4710/c/Son_Study__AMM-2_2015.pdf)); energi 151 kWh/t pada H₂SO₄+HCl ([OneMine](https://onemine.org/documents/recovery-of-tin-from-used-lead-free-solder-by-electro-refining-in-sulfuric-acid-solutions)) | Satu-satunya rute di set ini yang masuk akal memenuhi Al/Zn 0,0010% | Anoda kaya Pb membentuk lapisan PbSO₄ yang mempasivasi; limbah asam | **Polishing** setelah distilasi |
| Elektrorefining fluosilikat (H₂SiF₆) | Katoda Sn+Pb 99,98%; >93,3% Sb/Bi/Ag/Cu/As ke slime; ~98 kWh/t; efisiensi arus 97,8%; **Pb ikut mengendap** ([Yang dkk. 2025](https://www.mdpi.com/1996-1944/18/17/4122)) | Menghasilkan solder murni bebas pengotor mulia | Tidak memisahkan Pb (ΔE° Sn/Pb hanya ~11 mV) | Hanya untuk produk "solder murni" |
| Kristalisator kontinu (tipe Yunnan) | Sn dengan ~10% Pb → ~0,05% Pb ([US 2022/0074022](https://patentimages.storage.googleapis.com/07/80/d7/a0dafdb193a9b4/US20220074022A1.pdf) [sekunder]) | Energi rendah | Umpan harus di sisi kaya-Sn; umpan 52% Sn hipoeutektik | Alternatif polishing pasca-distilasi |
| Harris/oksidasi-klorinasi | Klorinasi kontinu 510–570 °C ([US 4.496.394](https://patents.google.com/patent/US4496394A/enExample)) | Mapan untuk Pb | Membuang **Sn dari Pb** (arah terbalik); menghancurkan Sn | Hanya untuk membersihkan produk Pb |
| Hidromet HCl + sementasi Al | 97% Sn dan 94,9% Pb kembali sebagai paduan (titik leleh 184,76 °C) ([J. Hazard. Mater. 2020](https://vufind-test.katalog.k.utb.cz/SummonRecord/FETCH-LOGICAL-c369t-9b4e47aa112b0b0e389b8295cc8d308ea29562813f2ce884ac18ec27de81cc423/Details)) | Memakai Al heat sink sebagai reduktor | Produknya solder, bukan Sn | Tidak menjawab tantangan |
| Jual paduan Sn–Pb bersih (tanpa pemisahan) | Solder bar 60A SMM ~US$26,4–26,8 ribu/t (Des 2025) ([SMM](https://www.metal.com/en/newscontent/103243279) [sekunder]); program *reclaim* mensyaratkan ≥60% Sn ([AIM](https://aimsolder.com/services/dross-reclamation)) | CAPEX rendah | Diskon tetap ada | **Baseline pembanding** |

### Konsep solusi rekomendasi: empat tahap dengan titik keluar bertingkat

Rute yang didukung data **[sintesis tim riset dari sumber di atas]** terdiri dari empat tahap.

- **S0, liquation/filtrasi pada ~280–350 °C.** Suhunya di atas liquidus Sn–Pb tetapi jauh di bawah titik leleh Al (660 °C). Potongan Al dan intermetalik kasar diambil sebagai skim padat. Skim Al dijual sebagai Al sekunder, dan skim basahnya di-*sweat* ulang.
- **S1, drossing kimia.** Lelehan didinginkan bertahap untuk mengendapkan Cu₆Sn₅/FeSn₂/Ni₃Sn₄ sebagai dross, lalu diberi NaOH untuk Zn dan sisa Al, kemudian sulfur 110–130% stoikiometri terhadap Cu untuk Cu₂S, dan diakhiri NaOH/pasir. Metallo menurunkan Cu dari **1,62% menjadi 38 ppm** dan Zn ke 16 ppm dengan urutan ini ([US 11.839.938](https://patents.google.com/patent/US11839938)). Keluaran S1 adalah paduan Sn–Pb bersih (~49–52% Sn), produk yang sudah layak jual ke pembuat solder.
- **S2, distilasi vakum 950–1.100 °C, 1–20 Pa, satu atau dua tahap.** Pb beserta sebagian As, Sb, dan Bi naik ke kondensat, sedangkan Sn tertinggal sebagai crude tin ~98–99,5%.
- **S3, elektrorefining sulfat.** Pb keluar sebagai slime PbSO₄; Cu, Ag, Bi, Sb, dan As ke slime; Al, Zn, dan Fe ke elektrolit. Keluarannya katoda ≥99,9% Sn. Kondisi tipikal yang tercatat di literatur (H₂SO₄ ~50–100 g/L, Sn²⁺ 20–40 g/L, 80–150 A/m²) **belum terverifikasi** dan perlu dicek ke Wright (*Extractive Metallurgy of Tin*) atau Ullmann.

| Pengotor | Tahap keluar utama | Mekanisme | Cadangan |
|---|---|---|---|
| Al (10–15%) | S0 | logam padat terbawa, kelarutan rendah | S1 NaOH; S3 ke elektrolit |
| Cu (~5%) | S1 (pendinginan → Cu₆Sn₅; S → Cu₂S) | presipitasi intermetalik; sulfidasi | S3 ke slime |
| Fe, Ni | S0/S1 (FeSn₂, Ni₃Sn₄) | intermetalik | S3 |
| Zn, Ca | S1 (NaOH / flux klorida) | oksida/klorida stabil | Zn juga volatil di S2 |
| Pb | S2 (kondensat) | volatilitas, β ≫ 1 | S3 sulfat → PbSO₄; kristalisator |
| Bi, Sb, As | S2 sebagian; S3 slime | volatilitas, kemuliaan | — |
| Ag | S3 slime | mulia | — |

Peta ini sebagian disimpulkan dari perilaku pengotor yang dikutip dan termodinamika buku teks **[inferensi]**.

**Neraca massa indikatif per bulan [hitungan tim riset].** Umpan 7.500 kg komposisi Y2 dengan flux, yaitu Sn 3.254, Pb 3.004, Al 740, Cu 343, dan lain-lain 161 kg. Asumsinya: S0 membuang 95% Al, 15% Cu, dan 50% "lain-lain", dengan 3% Sn/Pb terbawa skim lalu 70%-nya dipulihkan lewat *sweating*. S1 membuang 80% Cu sebagai Cu₆Sn₅ dan 20% sebagai Cu₂S, ditambah 1% Sn/Pb sebagai oksida. Di S2, 99% Sn tertahan di residu, dan residu mengandung 1% Pb. Di S3, 97,5% Sn sampai ke katoda setelah *anode scrap* didaur ulang.

| Tahap | Aliran keluar utama | Massa (kg/bulan) | Komposisi kunci | Recovery Sn kumulatif |
|---|---|---|---|---|
| S0 | Skim Al + intermetalik | ~890 | 702 kg Al, 51 kg Cu, 29 kg Sn | 99,1% |
| S1 | Dross Cu–Sn + NaOH/S | ~830 | 291 kg Cu, **395 kg Sn**, 37 kg Al | 87,0% (tanpa daur ulang dross) |
| S1 | Paduan Sn–Pb bersih | ~5.777 | 49,0% Sn, 51,0% Pb, Cu/Al <0,01% | 87,0% |
| S2 | Kondensat Pb | ~2.920 | Pb dengan ~0,07% Sn | — |
| S2 | Crude tin | ~2.830 | ~99,0% Sn, ~1,0% Pb | 86,1% |
| S3 | Katoda Sn | ~2.730 | ≥99,9% Sn (target Pb ≤0,05%) | **83,9%** |
| S3 | Slime | ~41+ | PbSO₄ + Ag/Bi/Sb/As (tidak diketahui) | — |

Neraca ini menutup pada 7.500 kg. Pesannya jelas: **kehilangan Sn terbesar ada di dross Cu–Sn, bukan di distilasi atau elektrorefining.** Bila 60% Sn di dross itu dipulihkan, misalnya dengan mengembalikan dross ke tungku pembongkar atau menjualnya dengan kredit Sn, recovery S1 naik ke ~94%, dan recovery akhir ke kisaran ~90–92%. Rentang ini konsisten dengan sintesis literatur 90–95% dengan daur ulang. Seluruh angka di atas adalah rakitan dari data tahap pada umpan yang berbeda-beda dan harus diberi label asumsi.

**Energi.** Energi elektrorefining 98–151 kWh/t ([Yang 2025](https://www.mdpi.com/1996-1944/18/17/4122); [OneMine](https://onemine.org/documents/recovery-of-tin-from-used-lead-free-solder-by-electro-refining-in-sulfuric-acid-solutions)). Untuk distilasi vakum belum ada angka kWh/t yang terverifikasi. Turunan kasar dari tungku 250 kW berkapasitas 10–15 t/hari memberi ~480 kWh/t **[hitungan tim riset dari listing vendor]**. Klaim industri 800–1.200 kWh/t untuk elektrorefining berasal dari sumber lemah ([PatSnap](https://eureka.patsnap.com/report-electrorefining-tin-reducing-energy-use-with-innovative-cathodes) [belum terverifikasi]). Panas leleh dan tahan untuk kettle kemungkinan adalah komponen energi terbesar.

### Ekonomi awal: potongan harga saat ini dan skala menentukan kemurnian optimum

Tidak ada skedul publik untuk *payable* dross, crude solder, atau crude tin. Pembeli menilai berdasarkan assay ([Indium](https://www.indium.com/reclaim-and-recycle/solders/)). Ini membuat **potongan harga yang kini diterima REMIND (p₀) menjadi variabel paling penting yang tidak diketahui**. Model berikut adalah **ilustrasi tim riset** untuk menunjukkan struktur jawaban yang diminta RM4. CAPEX, OPEX, *payable*, dan recovery per level semuanya asumsi yang harus ditabelkan terpisah. Hanya harga, kurs, upah, WACC, umur, dan volume yang berasal dari brief.

| Level | Produk | Recovery Sn | *Payable* Sn | Pb dijual | CAPEX kumulatif (asumsi) | Dasar asumsi CAPEX |
|---|---|---|---|---|---|---|
| L0 | Solder kasar apa adanya | 100% | p₀ = 60% (rentang 50–80%) | 0 | 0 | — |
| L1 | Paduan Sn–Pb bersih (S0–S1) | 92% | 85% | 95% × 60% LME | US$120 ribu | kettle, LEV + baghouse, cetak, lab |
| L2 | Crude tin ~99% + Pb (S0–S2) | 90% | 93% | 93% × 85% LME | US$320 ribu | + tungku vakum US$40–70 ribu FOB ([vendor](https://china.org.ru/product/1600513258579)) × ~2,5 faktor terpasang |
| L3 | Sn ≥99,9% (S0–S3) | 88,5% | 98% | 90% × 85% LME | US$620 ribu | + *cell house*, rectifier, scrubber (tidak ada harga vendor) |

OPEX tetapnya adalah 4/6/9 operator × Rp5,4 juta × 13 bulan, ditambah 1–2 supervisor, lab/assay, pemantauan K3 (Pb darah), izin dan TPS B3, serta perawatan 5% CAPEX. OPEX variabelnya US$60/120/200 per t umpan untuk reagen, energi, dan disposal B3. Rumus yang dipakai: ΔCF = Pendapatan_Lk − Pendapatan_L0 − OPEX_Lk; NPV = −CAPEX + ΔCF × 5,650 (anuitas 12%, 10 tahun); IRR dicari dengan NPV = 0; payback = CAPEX/ΔCF; biaya/kg Sn = OPEX/(Sn terjual).

| Skala; p₀ | L1: NPV / payback | L2: NPV / payback | L3: NPV / payback | Biaya OPEX/kg Sn (L1 / L2 / L3) |
|---|---|---|---|---|
| 7,5 t/bulan; p₀ 60% | US$1,33 jt / 0,5 th | **US$1,54 jt / 1,0 th** | US$1,19 jt / 1,9 th | 1,94 / 2,84 / 4,50 US$ |
| 7,5 t/bulan; p₀ 70% | US$0,43 jt / 1,2 th | **US$0,64 jt / 1,9 th** | US$0,29 jt / 3,9 th | sama |
| 7,5 t/bulan; p₀ 80% | −US$0,47 jt | −US$0,26 jt | −US$0,61 jt | sama |
| 30 t/bulan; p₀ 60% | US$6,78 jt | US$8,62 jt | **US$8,94 jt** | 0,60 / 0,94 / 1,52 US$ |
| 30 t/bulan; p₀ 80% | −US$0,42 jt | US$1,42 jt / 1,0 th | **US$1,73 jt / 1,5 th** | sama |

Model ilustratif ini menghasilkan tiga temuan. **Pertama, kemurnian optimum pada skala brief (7,5 t solder/bulan) adalah L2, crude tin ~99% Sn hasil distilasi vakum**, selama p₀ di bawah ambang ~77%. Ambang p₀ di mana tiap level mencapai NPV = 0 pada 7,5 t/bulan adalah 74,8% (L1), 77,1% (L2), dan 73,2% (L3). Bila REMIND saat ini sudah menerima ≥~78% nilai Sn, tidak ada level pemurnian yang layak pada skala ini. **Kedua, kesimpulannya berubah dengan skala.** L2 mengalahkan L1 di atas ~4,7 t solder/bulan, dan **L3 (≥99,9%) baru mengalahkan L2 di atas ~19 t solder/bulan** (≈760 t board/bulan). Bila penalti recovery L3 tiga poin lebih besar (87% alih-alih 88,5%), titik silang ini bergeser ke **~48 t/bulan**. Inilah jawaban kuantitatif untuk "pada skala berapa". Langkah dari crude tin ke ≥99,9% hanya menambah *payable* beberapa poin persen, sehingga keunggulannya sangat sensitif terhadap kerugian Sn ekstra di anoda dan slime. **Ketiga, lompatan nilai terbesar ada di L0 → L1/L2, yaitu membuang Al dan Cu agar produk masuk kategori yang diterima pembeli.** Program *reclaim* komersial mensyaratkan ≥60% Sn ([AIM](https://aimsolder.com/services/dross-reclamation)), sedangkan solder kasar saat ini hanya 43% Sn. Semua pendapatan linear terhadap harga Sn, jadi penurunan harga 20% menaikkan ambang skala. Harga Sn sendiri bergerak US$43–48 ribu/t pada 3–19 Nov 2026 ([SMM](https://news.metal.com/newscontent/3PPCGTV5I3HT5IA3E25FNFUZCACWZCYXFBAIFIA-shfe-tin-closed-at-332830-yuan-in-the-night-session-down-246-lme-tin-fell-below-43000-during-trading-as-the-dual-support-from-low-inventory-and-spot-premiums-collapsed-simultaneously-smm-tin-morning-meeting-summary)), sehingga sensitivitas harga wajib disajikan.

Implikasi strategisnya adalah **model hub/toll-refining**. Biaya tetap (tungku, baghouse, izin, lab, staf K3) hampir independen terhadap throughput, sehingga biaya per kg Sn turun hampir hiperbolik dengan skala. Indonesia menghasilkan ~1,89 Mt e-waste pada 2022 tanpa data pengumpulan formal ([ITU](https://www.itu.int/en/ITU-D/Environment/Pages/Priority-Areas/E-waste/Country%20Pages/Indonesia.aspx)). Satu tungku vakum standar 5–10 t/hari setara solder dari ~6.000 t board/bulan, kira-kira 4% e-waste nasional **[hitungan tim riset]**. Jadi agregasi solder dari beberapa recycler adalah cara alami untuk mencapai skala L3.

### K3, lingkungan, dan regulasi Indonesia

Permenaker 5/2018 menetapkan NAB Pb anorganik **0,05 mg/m³**, NAB Sn logam dan senyawa anorganik **2 mg/m³**, IPB Pb darah **30 µg/100 mL**, serta batas fluorida urin 2–3 mg/L, yang relevan bila memakai elektrolit H₂SiF₆ ([Permenaker 5/2018](https://peraturan.go.id/files/bn567-2018.pdf)). IPB ini lebih ketat daripada batas kembali kerja AS 40 µg/dL ([CDC/ATSDR](https://archive.cdc.gov/www_atsdr_cdc_gov/csem/leadtoxicity/safety_standards.html)). Baku mutu emisi sumber tidak bergerak untuk pengolahan bijih timah ada di Permen LH 4/2014 Lampiran III, tetapi nilai numeriknya ada di tabel hasil pindaian yang belum diekstrak ([Permen LH 4/2014](https://peraturan.go.id/files/bn1535-2014.pdf)). Permen LHK 12/2021 tentang peleburan dalam daur ulang baterai litium dapat menjadi analog ([PPKL](https://ppkl.menlhk.go.id/website/filebox/990/210704022217Permen%20LHK%20No%2012%20Tahun%202021%20Tentang%20BME%20Daur%20Ulang%20Baterai%20Lithium.pdf)). PP 22/2021 mengecualikan beberapa limbah dari daftar B3, misalnya slag baja dan nikel, *mill scale*, dan FABA. Dross dan slag Pb/Sn tidak termasuk dalam daftar pengecualian yang dilaporkan ([Bisnis.com](https://ekonomi.bisnis.com/read/20210322/257/1370672/sembilan-limbah-dikecualikan-dari-b3-klhk-manfaatkan-dengan-baik)). Karena itu dross, skim, debu baghouse, slime anoda, dan elektrolit bekas harus diasumsikan B3, dengan TPS, manifest, dan pengangkut berizin. Setiap level kemurnian menambah aliran B3 baru: L3 menambah slime dan elektrolit asam. Tren ini perlu ditunjukkan sebagai biaya kepatuhan.

Dari sisi perdagangan, ekspor timah olahan wajib lewat bursa sejak 2013. POJK 15 dan 16/2026 membentuk ICOMEX, efektif 1 Januari 2027, dengan timah sebagai kontrak pertama ([SMM](https://news.metal.com/newscontent/104137637-smm-analysis-indonesias-strategic-commodity-governance-framework-explained-icomex-and-dsi)). Inferensinya, penjualan domestik produk antara (paduan bersih atau crude tin ke pembuat solder atau smelter) menghindari beban kepatuhan bursa, dan ini argumen tambahan untuk L1/L2 pada skala kecil. Bahaya kerja utama yang perlu dicantumkan **[inferensi, praktik umum]** adalah: ledakan uap bila skrap basah menyentuh logam cair (umpan wajib kering dan dipanaskan awal), luka bakar percikan dan radiasi (APD aluminized), fume Pb (LEV di kettle, *tapping*, dan cetak; larangan makan; ruang ganti), implosi sistem vakum dan kebocoran air pendingin pada bejana panas, bahaya listrik DC rectifier, serta HF/fluorida bila memakai H₂SiF₆ (sediakan kalsium glukonat).

### Sudut inovasi

Ada tiga sudut inovasi. **Pertama, "frontier kemurnian–skala"**: alih-alih mengejar LME secara buta, tim menunjukkan peta NPV per level dan per skala serta ambang p₀, sehingga rekomendasinya tegas dan bersyarat secara kuantitatif. Ini yang diminta RM4. **Kedua, desain hemat Sn di tahap Cu**: hitungan Cu₆Sn₅ yang mengunci hingga ~16% Sn, ditambah daur ulang dross dan pengendalian suhu tungku pembongkar, adalah temuan yang tidak tampak dari data brief. **Ketiga, simulator rute berbasis termodinamika** (MIVM untuk VLE Pb–Sn, dikopel dengan ketidakpastian komposisi dan ekonomi), yang dalam riset sebelumnya diusulkan sebagai produk digital paling kuat untuk Case 02. Ditambah konsep hub/toll-refining, ketiganya memberi jawaban yang tidak berhenti pada "beli tungku vakum".

### Risiko dan celah data

Risiko terbesar adalah **p₀ yang tidak diketahui**, karena model menunjukkan p₀ menentukan layak atau tidaknya proyek. Risiko berikutnya adalah unsur yang tidak diuji. Bi dan Sb ikut sebagian ke Sn di distilasi, dan Ag tertinggal bersama Sn hingga S3. Celah lain: energi dan CAPEX distilasi vakum skala kecil belum terverifikasi, batas toleransi Pb anoda pada elektrorefining sulfat tidak ditemukan, kode B3 spesifik untuk dross/slime Sn–Pb belum diekstrak dari Lampiran IX, dan nilai baku mutu emisi Pb (mg/Nm³) belum diambil. Validasi yang perlu diusulkan adalah assay ICP-OES lengkap (Ag, Bi, Sb, As) dengan replikasi, uji liquation skala lab untuk mengukur Sn di skim, serta penawaran harga nyata dari pembeli untuk tiap level produk.

---

## Case 03 — Inti bola 48 HRC dan kWh mill, bukan sekadar g/t

### Ringkasan situasi dan data kunci

"Produsen Baja X" (Krakatau Steel menurut riset profil sebelumnya) mengoperasikan EAF → LMF → CCM → *hot rolling* yang terhubung ke lini tempa dan perlakuan panas mitra, dan ingin masuk pasar *grinding media* semen. Tantangannya adalah merancang bola baja paduan beserta rute manufaktur dan perlakuan panas yang "mendekati ketahanan aus HCCI tanpa mengorbankan ketangguhan impak", lalu membuktikan tekno-ekonomi, penurunan CO₂e, dan skema daur ulang sirkular secara kuantitatif (brief). Batasannya: tanpa *greenfield*, kompatibel dengan lini EAF–LMF–CCM–HR/Forging, dan **CAPEX tambahan ≤ US$2,5 juta khusus untuk lini *quench/temper* dan perangkat QC** (brief).

| Parameter (brief) | Nilai |
|---|---|
| Mill | *Two-compartment closed-circuit tube mill* 4,2 × 13,5 m; 150 t/jam klinker; BWi 14,5 kWh/t; Blaine 3.400–3.600 cm²/g |
| Kompartemen 1 | 4,5 m; bola Ø90/80/70; charge 65 t; tinggi jatuh ±2,8 m; 95–115 °C; didominasi impak |
| Kompartemen 2 | 9,0 m; bola Ø50/40/30/25; charge 135 t; abrasi/atrisi |
| Tipe A (baseline tempa) | 68 g/t; pecah <0,8%; 0,75C–0,85Mn–0,65Cr–0,25Si; kulit/inti 56–58/48–50 HRC |
| HCCI (kompetitor) | 32 g/t; pecah 3,5–5,0% di Komp. 1; 2,6C–12,5Cr–0,5Mo; 61–64 HRC merata, getas pada Ø ≥70 |
| Produksi & harga | billet 150×150; round bar 25–100 mm; EF rute EAF 0,68 t CO₂e/t; jual target US$1.150/t; HCCI US$1.550/t; listrik US$0,085/kWh; scrap US$380/t |

### Rekonsiliasi dan kritik data

**Pertama, klaim "30 t baja per tahun untuk satu unit mill" keliru basisnya.** Aritmetika 10 g/t × 3 Mt = 30 t memang benar, tetapi satu mill 150 t/jam paling banyak menggiling 150 × 8.760 = 1,31 Mt/tahun. Menggiling 3 Mt pada 150 t/jam butuh **20.000 jam/tahun**, lebih dari jumlah jam dalam setahun. Jadi 30 t adalah per pabrik (~2–3 mill), dan per mill pada 7.500 jam/tahun (1,125 Mt) penghematannya ~11,3 t baja per −10 g/t **[hitungan tim riset]**. Brief juga tidak menegaskan apakah basisnya per t semen atau per t klinker.

**Kedua, throughput vs daya mill.** Estimasi daya berbasis charge (rumus Bond/Rowland per ton bola, diameter efektif ~4,08 m, charge 200 t, Cs 0,75) memberi **~2,8 MW di pinion**, atau ~3,0 MW setelah koreksi kering, dan diasumsikan 3,4–3,6 MW terserap **[hitungan tim riset; lihat catatan riset]**. Kebutuhan energi pada ~3.500 Blaine adalah 25,3 kWh/t (Bond mentah, dengan P80 ≈ 30 µm diasumsikan) atau ~38,6 kWh/t setelah faktor koreksi *fine* dan *dry grinding*. Pembanding industri memberi 28–40 kWh/t untuk seluruh seksi penggilingan ([FICEM/Christian Pfeiffer 2017](https://es.scribd.com/document/406582909/FICEM-Christian-Pfeiffer-2017)), dan vendor menyebut 28–34 kWh/t untuk sirkuit tertutup modern ([Oxmaint](https://oxmaint.com/industries/cement-plant/cement-grinding-specific-power-consumption-optimization) [vendor]). Pada 24–30 kWh/t di motor mill, daya 2,8–3,6 MW hanya mendukung **~95–150 t/jam**. Jadi 150 t/jam berada di batas atas dan masuk akal hanya bila ada pra-penggilingan (misalnya *roller press*) **[inferensi]**. Derajat isi charge dari data brief hanya **~24–25%** di kedua kompartemen (densitas curah bola 4,6 t/m³ diasumsikan), agak rendah untuk mill semen **[hitungan tim riset]**. Ini konsisten dengan daya yang terbatas.

**Ketiga, faktor emisi 0,68 t CO₂e/t.** Angka ini cocok dengan rata-rata global **scrap-EAF** worldsteel 0,70 t CO₂/t, bukan DRI-EAF 1,43 ([worldsteel 2024](https://worldsteel.org/steel-topics/sustainability/sustainability-indicators-2024-report)). Studi internal Krakatau Steel menyebut ~0,51 t CO₂/t slab untuk DR-EAF, kemungkinan hanya Scope 1 ([SEAISI](https://seaisi.org/storage/event_agendas/KpFWoU5Geg5UYFGJw4QbcdZoznAvrhPtydGy8RMf.pdf)), sedangkan sumber lain mencatat intensitas DRI-EAF Krakatau ~2,2 t CO₂/t baja pada 2018 ([Mongabay](https://mongabay.co.id/2026/02/22/dekarbonisasi-industri-baja-indonesia-di-tengah-beragam-tantangan/)). Frasa brief "EAF (100% scrap/DRI)" ambigu. Sensitivitas **0,68 / 1,43 / 2,0–2,2** wajib ditampilkan.

**Keempat, "kominusi 60–70% listrik pabrik"** mencakup *raw mill*. Sumber sekunder menyebut penggilingan klinker ~40% dari ~110 kWh/t ([Metso via UNIDO](https://downloads.unido.org/ot/46/76/4676983/GHONEIM_ENE_IEE_EGY_2015_100349_004.pdf) [sekunder]). **Kelima, basis tingkat pecah HCCI 3,5–5,0%** tidak dinyatakan (per tahun? per massa? per jumlah bola?). Tim riset mengasumsikan per tahun per massa charge Komp. 1, yang menambah ~2,9 g/t **[asumsi]**. **Keenam, rasio HCCI/Tipe A = 0,47** jauh lebih besar daripada keunggulan HCCI atas baja tempa di data *marked-ball* tambang, yaitu 0–30% ([911Metallurgist](https://www.911metallurgist.com/list-factors-affecting-grinding-ball-media-wear-rate)) atau 26% pada satu konversi pabrik ([AusIMM MetPlant 2013](https://www.ausimm.com/publications/conference-proceedings/metplant-2013/the-application-of-high-chrome-grinding-media-at-mmg-century-mine-for-improved-grinding-media-consumption-and-metallurgy-performance/)). Ini indikasi bahwa Tipe A berkinerja di bawah bola tempa yang baik, dan sekaligus peluang. **Ketujuh,** harga Tipe A tidak diberikan (diasumsikan US$1.150/t), konsumsi tidak dipecah per kompartemen, dan "korosi-aus" disebut padahal mill semen kering 95–115 °C. Korosi hanya relevan bila ada injeksi air atau *grinding aid*.

### Peta kebutuhan

| Paket kerja / RM (brief) | Yang harus dijawab | Bentuk bukti |
|---|---|---|
| RM1 / PK1: desain paduan & strategi zona | Single vs dual-grade; rentang C, Mn, Si, Cr, Mo, Ni, V/Ti/B; CE dan DI; mekanisme aus vs tangguh | Tabel komposisi + DI/Ms/CE; argumen per kompartemen |
| RM2 / PK2: rute & HT, efek massa Ø90, cegah *quench cracking* & spalling | Skew rolling vs closed-die forging vs casting; reheating, reduksi, austenitisasi, media dan laju quench, tempering; fasa (martensit temper, bainit bawah, RA ≤8–10%); tegangan sisa | Siklus termomekanik bernomor; argumen DI vs Ø; strategi tegangan tekan permukaan |
| RM3 / PK3: QA & kriteria terima/tolak | Lima aspek: gradien kekerasan, drop ball + Charpy, uji aus lab (Bond abrasion/G65/pin-on-disk), metalografi kuantitatif, NDT (UT + ET/MPI) | Tabel spesifikasi produk dengan ambang |
| RM4 / PK4: g/t, TCO, kWh, CO₂e, closed-loop | Proyeksi g/t; TCO vs Tipe A dan HCCI; hemat listrik dari *sphericity*; CO₂e *cradle-to-gate*; batas *scrap blending ratio* | Rumus + tabel TCO dan CO₂; rumus blending |
| Batasan | Tanpa greenfield; CAPEX ≤ US$2,5 juta khusus Q/T + QC | Rincian CAPEX |
| Keluaran tahap lanjut | Laporan ≤20 halaman, *Product Datasheet*, **kalkulator spreadsheet yang dapat diaudit** | — |

### Masalah utama dan akar masalah: inti lunak adalah batas *hardenability*, dan HCCI patah karena getas

**Akar masalah Tipe A adalah kimia dan pendinginan, bukan kecelakaan proses.** Pembuat bola tempa terdepan menetapkan kimia **per diameter** sehingga DI ≥ diameter bola ([brosur Molycop](https://www.molycop.com/Molycop/media/General/Information%20Hub/Downloads/Brochures/Milling/MCGBLMIDTS2-1_220624.pdf?ext=.pdf) [sekunder, kini 404]), dan mencapai kekerasan permukaan **dan volumetrik 59–65 HRC** untuk bola 25–105 mm ([Molycop](https://www.molycop.com/products-and-services/consumables/grinding-media/molycop/grinding-balls)). Kimia Tipe A berada di dalam jendela paten US 6.632.303 (C 0,70–1,30, Mn 0,60–1,00, Cr ≤1,00), yang secara sengaja menghasilkan inti perlitik ~45 HRC di bawah cangkang martensit 63–65 HRC ([US 6.632.303](https://patents.google.com/patent/US6632303)). Perhitungan DI ala ASTM A255 memberi Tipe A **DI ≈ 3,5 in ≈ 88 mm** **[hitungan tim riset; faktor pengali diingat dari literatur umum, wajib dicek ke Tabel 6 ASTM A255-20a ([ASTM](https://standards.iteh.ai/catalog/standards/astm/6e09912a-2776-4bdc-8c21-22893cd46a6a/astm-a255-20a))]**. Di atas kertas DI ≈ Ø90, tetapi kriteria DI adalah 50% martensit, dan *severity* quench nyata bola (selubung uap) jauh di bawah ideal. Kombinasi ini menjelaskan inti 48–50 HRC. Bola kemudian aus lapis demi lapis dan memasuki zona lunak di paruh akhir umurnya, yang konsisten dengan 68 g/t yang buruk **[inferensi]**.

**Akar masalah HCCI adalah spalling akibat fatigue di zona impak.** Untuk bola besi putih, mode kegagalan utama di bawah impak-abrasi adalah *fatigue spalling* ([Li Wei dkk. 2007](https://www.scribd.com/document/578204654/2007-Li-Wei)), dan HCCI dikenal bermasalah pecah dan spalling ([USBM](https://stacks.cdc.gov/view/cdc/10564/cdc_10564_DS1.pdf)). Pecahan bola menyumbat diafragma antar-kompartemen dan menurunkan throughput ([Ball Mill Inspection, Scribd](https://www.scribd.com/document/236030478/Ball-Mill-Inspection)).

**Risiko quench crack dan spalling pada bola baja** berasal dari Ms yang rendah dan tegangan sisa. Rumus Andrews memberi Ms Tipe A ≈ **188 °C**. Setiap −0,1% C menaikkan Ms ~42 °C ([Cambridge MAP, persamaan Ms](https://www.msm.cam.ac.uk/map/steel/programs/ms-empirical.html); hitungan tim riset). CE IIW Tipe A ≈ 1,02, jauh di atas ~0,8 yang menandai kerentanan retak pada quench cepat **[inferensi; dipakai sebagai indeks quench-crack, bukan weldability]**. Model elemen hingga bola 3" dan 5" menunjukkan **tegangan sisa tarik maksimum berada di bawah permukaan**, dikonfirmasi XRD ([Camurri dkk. 2008](https://scilit.net/publications/24c64457b6e6f14ea7d96e7fd26af7d1)). *Retained austenite* (RA) bermata dua. Ia dapat mengeras karena kerja, tetapi transformasi terinduksi regangannya mendorong spalling. Pada bola besi cor, ketahanan abrasi terbaik muncul ketika RA diturunkan ke 22,6% ([Univ. Pretoria](https://repository.up.ac.za/handle/2263/71010)), dan paten bola tempa mencari "RA sesedikit mungkin" dalam martensit temper ([CA 2927017](https://brevets-patents.ic.gc.ca/opic-cipo/cpd/eng/patent/2927017/summary.html)). Batas RA ≤8–10% di brief konsisten dengan praktik ini.

### Opsi solusi dibandingkan

| Keputusan | Opsi | Bukti | Penilaian tim riset |
|---|---|---|---|
| Strategi grade | Satu grade universal | Sederhana | Mengorbankan Komp. 1 (impak) atau Komp. 2 (biaya paduan) |
| | **Dual-grade** (L untuk Ø70–90, S untuk Ø25–50) | Molycop sengaja menurunkan kekerasan bola besar/SAG ke 55–61 HRC demi ketangguhan ([Molycop SAG](https://www.molycop.com/Molycop/media/General/Information%20Hub/Downloads/Brochures/Milling/MCGBLSAGTS2-1_220624.pdf?ext=.pdf)) | **Direkomendasikan** |
| Kimia Komp. 1 | Cr-Mo(-B) martensitik, C 0,65–0,72 | DI ≈ 9 in ≫ Ø90; Ms ≈ 210 °C | Utama |
| | Si-Mn-Cr-Mo bainitik (~0,8C-2Si-2Mn-1,5Cr-0,3Mo) | +~1 HRC dan +>7 J/cm² setelah optimasi ([Atlantis Press](https://www.atlantis-press.com/article/25857081.pdf)) | Opsi bila ada terowongan tahan isotermal |
| Rute bentuk | Skew rolling | ~160 bola/menit pada Ø30, ~40 bola/menit pada Ø120, toleransi ±3 mm ([Tomczak dkk. 2018](https://www.czasopisma.pan.pl//Content/103451/PDF/AMM-2018-1-01-Tomczak.pdf) [sekunder]) | **Utama** untuk Ø25–70, cocok dengan round bar |
| | Upset/closed-die forging | Disebut setara dengan rotary forging untuk bola 2,5–14 cm ([US 6.632.303](https://patents.google.com/patent/US6632303)) | Untuk Ø80–90 bila skew rolling terbatas |
| | Cross-wedge rolling | Bisa Ø ≥100, tetapi risiko *central cracking* dan under/overfill ([Inderscience 2014](https://www.inderscience.com/filter.php?aid=58959)) | Cadangan |
| | Casting | Porositas susut; rute HCCI | Tidak cocok dengan aset dan getas pada Ø ≥70 |
| Pendinginan | Quench penuh air/brine | Kekerasan maksimum | Risiko retak tinggi pada CE ~1 |
| | **Timed/interrupted quench + equalisasi 100–300 °C** | Paten industri: equalisasi ≈150 °C, tahan ~60 menit ([US 6.632.303](https://patents.google.com/patent/US6632303)); quench intensif yang diinterupsi menghasilkan ≈ −700 MPa tegangan tekan permukaan pada AISI 5160 ([PMC6479973](https://pmc.ncbi.nlm.nih.gov/articles/PMC6479973) [sekunder]); quench diperpendek pada bola 3" memberi inti 53–55 HRC tanpa mengubah kekerasan permukaan ([Camurri, MSF 2014](https://www.scientific.net/MSF.783-786.2260)) | **Direkomendasikan** |
| | Austempering bainit bawah (salt bath) | Tangguh | Mahal dan bermasalah lingkungan; versi terowongan tanpa garam lebih cocok |

### Konsep solusi rekomendasi: dual-grade dengan quench terinterupsi

**PK1: desain paduan [usulan tim riset; DI, Ms, dan CE adalah hitungan yang harus diverifikasi ke tabel resmi].**

| Parameter | Grade L (Komp. 1, Ø70–90) | Grade S (Komp. 2, Ø25–50) | Tipe A (pembanding) |
|---|---|---|---|
| C | 0,65–0,72 | 0,75–0,85 | 0,75 |
| Mn | 0,80–1,00 | 0,70–0,90 | 0,85 |
| Si | 0,25–0,45 | 0,20–0,35 | 0,25 |
| Cr | 0,90–1,10 | 0,50–0,70 | 0,65 |
| Mo | 0,15–0,30 | — | — |
| Ni | residu ≤0,20 | residu | — |
| B / Ti | B 0,0015–0,0030 opsional; Ti ≥3,4·N | — | — |
| P, S | ≤0,025 | ≤0,025 | — |
| DI (in / mm) | ~7–9 / ~180–230 (Mo 0,15–0,30) | ~3–3,3 / ~75–83 | ~3,5 / ~88 |
| Ms (Andrews) | ~210 °C | ~170 °C | ~188 °C |
| CE (IIW) | ~1,09 | ~1,05 | 1,02 |
| Target HRC | permukaan 58–63; volumetrik ≥56; inti ≥52; ΔHRC ≤6 | permukaan 60–65; volumetrik ≥59; inti ≥56; ΔHRC ≤4 | 56–58 / 48–50 |

Logika desainnya sebagai berikut. Pada Grade L, karbon diturunkan untuk menaikkan Ms dan mengurangi martensit kembar yang rentan retak, sedangkan Cr+Mo dipakai untuk menaikkan DI jauh di atas Ø90. DI yang berlebih ini bukan pemborosan. Ia memungkinkan **media quench yang lebih lunak** (spray terkendali atau polimer) dengan tetap mencapai martensit di inti, dan quench yang lebih lunak berarti gradien termal dan risiko retak lebih kecil **[inferensi]**. Bila biaya Mo menjadi masalah, Mo 0,15% sudah memberi DI ~7 in, dan tanpa Mo DI ~4,9 in, masih di atas Ø90. Boron hanya efektif bila N diikat oleh Ti (Ti ≥ 3,4·N), praktik standar yang tidak bersumber di riset ini. Untuk Grade S cukup kimia setara Tipe A, karena DI ~75–83 mm ≥ Ø50 sudah memenuhi aturan DI ≥ Ø.

**PK2: siklus termomekanik [sintesis tim riset, bukan resep bersumber].**

1. Billet CCM 150×150 dipanaskan ulang ke ~1.050–1.100 °C, lalu di-*hot roll* menjadi round bar. Rasio reduksi billet ke bar Ø90–100 hanya ~2,5–3:1, sehingga segregasi dan porositas garis tengah adalah risiko nyata. *Soft reduction*/EMS di CCM dan UT bar perlu diwajibkan.
2. Bar dibentuk dengan skew rolling untuk Ø25–70, dan skew rolling batas atas atau upset forging untuk Ø80–90. Suhu keluar bola ~900–950 °C.
3. Bola diequalisasi ke suhu austenitisasi 830–870 °C (Grade L) atau 800–840 °C (Grade S) dengan tahan singkat untuk melarutkan karbida tanpa mengasarkan butir (target ASTM E112 ≥7), lalu langsung di-quench dari panas pembentukan. Cara ini menghemat tungku pemanasan ulang dan muat dalam CAPEX.
4. Quench intensif berwaktu dilakukan di drum atau screw quench dengan air teragitasi/spray. Waktu quench per diameter dikalibrasi dengan bola-termokopel: quench dihentikan saat **permukaan ≈150–200 °C (tepat di bawah Ms) sementara inti masih ≥300–350 °C**. Panas inti kemudian men-*self-temper* cangkang, dan inti bertransformasi pada gradien yang lebih rendah. Ini mengikuti prinsip equalisasi paten dan interupsi Kobasko ([Kobasko, ASTM STP 1534](https://store.astm.org/stp153420120005.html)), dengan sasaran tegangan **tekan** di permukaan.
5. Tempering 180–230 °C × 4–8 jam dimulai **≤1–2 jam setelah quench**, sesuai paten yang menyarankan *stress relief* dalam ~1–2 jam bila pecah menjadi masalah ([US 6.632.303](https://patents.google.com/patent/US6632303)). Bila RA masih >10%, temper dinaikkan ke ~250 °C dengan konsekuensi kekerasan turun ~1 HRC.
6. Opsi bainit bawah untuk Ø80–90: quench berwaktu ke ~300 °C, tahan isotermal 260–320 °C × 1–3 jam di terowongan terinsulasi tanpa garam, lalu didinginkan di udara.

**PK3: QA dan kriteria terima/tolak [ambang adalah usulan, bukan standar bersumber].**

| Aspek (brief) | Uji / standar | Ambang terima — Grade L / Grade S |
|---|---|---|
| Gradien kekerasan | Bola dibelah; HRC/HV pada 0, ¼R, ½R, ¾R, R (konvensi "volumetrik" Molycop) | Rata-rata ≥56 / ≥59 HRC; inti ≥52 / ≥56; ΔHRC permukaan–inti ≤6 / ≤4 |
| Impak | Drop ball 10 m per lot: 6–12 bola, tanpa pecah atau spall ([911Metallurgist](https://www.911metallurgist.com/grinding-ball-wear-breakage-impact-abrasion-tests)); rig kualifikasi 10 m ke deret 20 bola, dicatat sebagai bola gagal vs jumlah jatuhan ([Minerals 2024](https://www.mdpi.com/2075-163X/14/3/220)); Charpy dari inti | Lot: 0 pecah. Kualifikasi: jumlah jatuhan hingga gagal pertama ≥ baseline Tipe A × faktor yang disepakati. Charpy ≥15 J/cm² (klaim pemasok tipikal ≥12 J/cm² [vendor]) |
| Aus lab | ASTM G65 / pin-on-disk / Bond abrasion, dikorelasikan dengan *marked-ball test* ≥100 jam ([911Metallurgist](https://www.911metallurgist.com/?p=1613488)) | Laju aus relatif ≤ 0,65× Tipe A; uji lapangan ≤45 g/t |
| Metalografi kuantitatif | Optik/SEM; XRD RA (ASTM E975); ukuran butir E112 | Martensit temper ± bainit bawah; tanpa jaringan karbida batas butir; tanpa perlit pada ≥½R; RA ≤10% (target ≤8%); PAGS ≥7 |
| NDT | UT bar/sampel bola (*burst*, pipe); eddy current/MPI permukaan, 100% opsional untuk Ø ≥70 | Tanpa indikasi internal; tanpa retak quench |
| Tegangan sisa (tambahan) | XRD sin²ψ ([Camurri 2008](https://scilit.net/publications/24c64457b6e6f14ea7d96e7fd26af7d1)) | Permukaan tekan (target −100 hingga −300 MPa) |

Kriteria drop ball "3,5 m / 10.000–20.000 jatuhan" yang kerap disebut tidak ditemukan di sumber yang dapat diakses. Ambang kualifikasi karena itu sebaiknya dinyatakan relatif terhadap baseline Tipe A.

**PK4: TCO, energi, dan CO₂ [hitungan tim riset; T = 150 t/jam × 7.500 jam = 1,125 Mt/tahun per mill].** Rumusnya: TCO (US$/t klinker) = C_media + C_energi + C_downtime + C_handling − C_scrap. Di sini C_media = g_eff × harga/10⁶ (g_eff = aus + pecah), C_energi = SEC × (1 − s) × 0,085, dan C_scrap = r_rec × g_eff × 380/10⁶.

| Komponen | Tipe A (68 g/t) | HCCI (32 + 2,9 g/t pecah) | Baru (target 42 g/t) |
|---|---|---|---|
| Bola per tahun per mill | 76,5 t | 39,3 t | 47,2 t |
| Biaya media (US$/t klinker) | 0,0782 | 0,0541 | 0,0483 |
| Biaya media (US$/tahun) | 88,0 ribu | 60,9 ribu | 54,3 ribu |
| Energi pada SEC 24 kWh/t (US$/t) | 2,040 | 2,040 (asumsi setara) | 2,020 bila s = 1% |
| CO₂ tertanam bola (t/tahun) | 63,5 (pada 0,83 t/t) | ~79–157 (pada 2–4 t/t) | 39,2 |
| Kredit scrap (10% dipulihkan) | ~US$2,9 ribu/tahun | kecil | kecil |

Ambang impas biaya media terhadap HCCI adalah 32 × 1,55/1,15 = **43,1 g/t**, atau ~47 g/t bila pecah HCCI diperhitungkan. Target 38–45 g/t dapat dipertahankan sebagai estimasi rekayasa: menerapkan keunggulan HCCI 0–30% dari data tambang ke 32 g/t memberi kisaran 32–46 g/t **[inferensi]**. **Temuan kunci:** biaya energi per t klinker (~US$2,04 pada 24 kWh/t, US$2,72 pada 32 kWh/t) sekitar **26× biaya media**, sehingga penghematan energi 1% (US$0,020/t) setara ~18 g/t bola. Dari sisi karbon, listrik mill menghasilkan 27.000 MWh × 0,87 = **~23.500 t CO₂/tahun per mill**. Faktor 0,87 t CO₂/MWh adalah *combined margin* JAMALI ([Kepmen 163.K/2021 via Textile School](https://www.textileschool.com/42393/grid-emission-factor-by-country/) [sekunder]; [JETS ITB](https://jets.itb.ac.id/jets/article/download/564/248/8753)). Emisi tertanam bola Tipe A hanya ~0,27% dari angka itu. Penghematan energi 1% (~235 t CO₂) karena itu ~10× lebih besar daripada penghematan baja dari 68 → 45 g/t (~21 t CO₂). Molycop sendiri menyatakan listrik fase pakai sering mendominasi jejak media ([Molycop](https://www.molycop.com/information-hub/news/understanding-the-carbon-footprint-of-grinding-media)). Masalahnya, bukti kuantitatif hubungan "kebulatan → kWh/t" lemah. Perbedaan laju pecah antar-bentuk media paling banyak ~9%, dan bola aus membentuk 15–40% charge industri ([core.ac.uk](https://core.ac.uk/download/39664166.pdf)), sedangkan klaim vendor ~4% hemat energi berasal dari pemasaran ([World Cement 2016](https://www.worldcement.com/special-reports/05082016/VIRINA-Steels-Nano-Steel-52/) [vendor]). Pita penghematan 0–3% harus disajikan sebagai asumsi dengan sensitivitas.

Faktor emisi bola baru dihitung sebagai EF_bola = EF_EAF/Y + EF_tempa+HT + EF_paduan ≈ 0,68/0,96 + 0,08–0,20 + 0,02–0,05 ≈ **0,83 t CO₂e/t (0,75–0,95)**. Komponen tempa dan HT adalah asumsi yang tidak bersumber **[hitungan tim riset]**. HCCI jauh lebih berat karena ferrokrom, yang jejaknya 1,8–5,5 t CO₂e/t FeCr ([JOM 2023](https://link.springer.com/article/10.1007/s11837-023-05707-8)), sehingga HCCI berkisar ~2–4 t CO₂e/t **[estimasi, bukan nilai bersumber]**.

**Closed-loop dan batas blending.** Untuk tiap unsur i, batas fraksi bola bekas adalah x_max,i = (L_i − c_base)/(η_i·c_bola − c_base), dan nilai x yang mengikat adalah minimum di antara semua unsur **[rumus tim riset]**. Batas residu tipikal rebar EAF adalah Cr 0,24%, Cu 0,48%, Mo 0,06%, Ni 0,08%, Sn 0,08% ([Total Materia](https://www.totalmateria.com/articles/residual-elements-in-steel)), dengan toleransi Cu nominal rebar 0,4% ([Daehn dkk. 2017](https://pubmed.ncbi.nlm.nih.gov/28445647/)). Contoh untuk Cr pada rebar (L 0,24, c_base 0,10, η_Cr 0,8 diasumsikan): bola paduan 1% Cr dapat dicampur hingga **~20%**, sedangkan HCCI 25% Cr hanya **~0,7%** **[hitungan tim riset]**. Untuk Mo pada Grade L (0,3%), batas Mo 0,06% di rebar menjadi lebih ketat, sehingga bola bekas sebaiknya kembali ke heat baja paduan atau grinding ball (*grade-to-grade*). Dilusi dengan DRI adalah cara standar mengendalikan tramp element ([Midrex](https://www.midrex.com/tech-article/diluent-effect-of-dri-steelmaking-superpower/)), dan KRAS memiliki DRI. Ada satu catatan kuantitatif penting: sebagian besar "g/t" aus menjadi Fe di dalam semen dan **tidak dapat dipulihkan**. Yang kembali hanya bola undersize dan pecahan, ~5–15% pembelian **[asumsi]**, sehingga kredit scrap hanya ~US$3 ribu/tahun per mill. Nilai closed-loop terletak pada logistik, misalnya *backhaul* truk pengiriman dan pemisahan HCCI dengan spark test/XRF, bukan pada uangnya. *Scale loss* 0,5–1% dari berat yang dipanaskan ([US 10.527.406](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10527406)) dapat ditekan dengan pengisian billet panas dan waktu tinggal yang lebih singkat.

### Ekonomi sisi produsen: pasar kecil menentukan apakah US$2,5 juta kembali

Dari sisi pabrik semen, bola baru menghemat ~US$33,6 ribu/tahun biaya media per mill terhadap Tipe A, dan ~US$23 ribu/tahun lagi bila hemat energi 1% terbukti. Terhadap HCCI, selisih biaya media hanya ~US$6,5 ribu/tahun per mill, sehingga argumen jual ke pengguna HCCI bertumpu pada **pecah yang lebih rendah, tidak ada penyumbatan diafragma, dan karbon** **[hitungan tim riset]**. Dari sisi produsen, satu mill hanya menyerap ~47 t bola/tahun. Untuk mengembalikan CAPEX US$2,5 juta dalam 5 tahun pada margin US$200/300/400 per t di atas nilai bar (asumsi), dibutuhkan penjualan **~2.500/1.670/1.250 t/tahun**, setara ~25–55 mill seukuran ini **[hitungan tim riset]**. Padahal pasar media semen domestik diperkirakan hanya ~2.600–5.400 t/tahun, dari produksi semen 65–77 Mt × 40–70 g/t ([CemNet](https://cemnet.com/News/story/178507/indonesia-cement-demand-fell-production-slowed-in-2024.html); hitungan tim riset). Utilisasi industri semen pun hanya 56,5%. Molycop sudah memproduksi di Cilegon ([Molycop](https://www.molycop.com/information-hub/news/game-changer-molycop-expands-production-capabilities-in-indonesia)), dan Elecmetal-Longteng membangun pabrik >500.000 t di Batang ([Indonesia Business Post](https://indonesiabusinesspost.com/3485/energy-and-resources/pt-elecmetal-longteng-indonesia-breaks-ground-on-grinding-ball-plant-in-batang)). Inferensinya, proposal harus menyasar pangsa besar pasar domestik plus ekspor atau tambang, atau memperlakukan lini Q/T sebagai produk bar premium bagi pembuat bola lain. Inferensi lain: KRAS sedang beroperasi dengan utilisasi rolling ~22,5% ([SMM](https://news.metal.com/newscontent/103891522-smm-steel-enterprise-feature-truth-behind-the-turnaround-the-core-business-dilemma-of-indonesian-giant-krakatau-steel)), sehingga mengisi kapasitas menganggur tanpa investasi peleburan adalah argumen strategis yang sah.

### K3, lingkungan, dan regulasi

Isu K3 Case 03 lebih ringan daripada Case 01 dan 02, tetapi tetap nyata. Bahayanya meliputi panas radiasi dan luka bakar di reheating, pembentukan, dan quench, kebisingan skew rolling dan forging, uap atau kabut polimer quench, serta penanganan bola panas. Sumber spesifik untuk ini tidak diriset, sehingga perlu dinyatakan sebagai praktik umum. Dari sisi lingkungan, PP 22/2021 dilaporkan mengecualikan slag baja dan *mill scale* dari daftar B3 ([Bisnis.com](https://ekonomi.bisnis.com/read/20210322/257/1370672/sembilan-limbah-dikecualikan-dari-b3-klhk-manfaatkan-dengan-baik)), sehingga mempermudah daur ulang internal *mill scale* dan crop end ke EAF. Status regulasi bola bekas dari pabrik semen sebagai scrap belum diriset. Untuk akuntansi emisi, perbedaan *combined margin* (0,87) dan rata-rata jaringan (pendekatan *location-based* Scope 2 menurut GHG Protocol) perlu dicatat, dan untuk tujuan pengurangan emisi cukup memakai 0,87 dengan sensitivitas 0,80–0,94 ([ESDM, pedoman IGRK](https://apple-gatrik.esdm.go.id/public/pdf/Pedoman_Penghitungan_dan_Inventarisasi_GRK_Sub_Bidang_Ketenagalistrikan%20_Revisi_Jan_2019.pdf)).

### Sudut inovasi

Ada empat sudut inovasi. **Pertama, "DI berlebih untuk quench lunak"**: hardenability dipakai untuk menurunkan *severity* quench dan risiko retak, bukan sekadar untuk mengeraskan inti. **Kedua, quench terinterupsi yang dikalibrasi bola-termokopel** untuk menghasilkan tegangan tekan permukaan, sekaligus menjawab "efek massa Ø90" dan "tegangan sisa tarik" dalam satu desain. **Ketiga, kalkulator TCO dan karbon yang jujur**, yang menunjukkan bahwa media hanya ~4% dari biaya energi dan ~0,3% dari emisi listrik, sehingga klaim keberlanjutan harus diarahkan ke kWh dan pecah, lengkap dengan pita ketidakpastiannya. Kalkulator ini adalah satu-satunya produk digital yang diminta brief secara eksplisit. **Keempat, closed-loop *grade-to-grade*** dengan rumus batas blending per unsur dan pemisahan HCCI.

### Risiko dan celah data

Risiko teknis terbesar adalah bahwa target 38–45 g/t belum punya bukti langsung pada semen. Tidak ada data g/t terbitan sejawat untuk baja paduan tempa vs HCCI di mill semen. Celah lainnya: Tabel 6 ASTM A255 dan nilai H Grossmann belum diambil, sehingga DI masih aproksimasi. Teks YB/T 091-2019 dan GB/T 17445 tidak terbaca. Parameter Kobasko untuk Ø70–90 tidak tersedia. Data kWh vs kebulatan lemah. EF tempa dan HT belum bersumber. η_Cr di EAF dan fraksi bola yang dapat dipulihkan juga belum bersumber. Validasi yang perlu diusulkan adalah uji Jominy pada heat percobaan, bola-termokopel untuk kalibrasi waktu quench, rig drop ball 10 m, dan *marked-ball trial* ≥100 jam di satu pabrik semen.

---

## Perbandingan lintas case: kedalaman ilmiah vs kemudahan memuat ke 4 halaman

Ketiga case menguji kompetensi yang berbeda. Case 01 menguji **mineral processing dan TEA**. Datanya paling solid (assay *fine resin* adalah acuan utama), akar masalahnya paling mudah dibuktikan (jendela ukuran separator), dan angka ekonominya langsung keluar dari tabel. Kelemahannya, teknologinya mapan dan banyak tim akan sampai pada "Falcon/Knelson + meja goyang". Diferensiasi harus datang dari rekonsiliasi 6 t vs 10 t, aritmetika blend, dan K3 by design. Case 02 menguji **termodinamika dan metalurgi ekstraksi**. Pertanyaan RM4 meminta jawaban numerik tegas, dan riset ini menunjukkan jawaban itu bisa dibangun dengan jelas: kemurnian optimum L2 pada 7,5 t/bulan, L3 di atas ~19 t/bulan, dan ambang p₀ ~75–77%. Ruang inovasinya lebar (frontier kemurnian–skala, desain hemat Sn, hub). Kelemahannya, banyak parameter ekonomi (p₀, CAPEX skala kecil) harus diasumsikan, dan neraca empat tahap rawan salah bila tidak disiplin. Case 03 menguji **metalurgi fisik dan perlakuan panas** plus TCO dan karbon. Kesesuaian temanya paling tinggi (menyentuh kedua subtema), tetapi empat paket kerja dengan lima aspek QA sangat sulit dimuat dalam 1.500 kata, dan argumen keberlanjutannya bergantung pada angka kWh yang paling lemah buktinya.

| Kriteria (bobot) | Case 01 | Case 02 | Case 03 |
|---|---|---|---|
| Identifikasi masalah (15%) | 4 — akar masalah jelas, data mendukung | 5 — mekanisme flux + Cu₆Sn₅ + nilai Sn | 4 — inti lunak, spalling, inkonsistensi mill |
| Ketepatan teknis (20%) | 4 — risiko utama hanya salah memilih korona | 5 — termodinamika kuat, rute terdokumentasi | 4 — DI/Ms/HT kuat, tetapi verifikasi tabel A255 diperlukan |
| Inovasi (15%) | 3 — teknologi mapan | 4 — frontier kemurnian–skala, hub | 4 — DI-untuk-quench-lunak, tegangan tekan |
| Data & asumsi (10%) | 5 — rekonsiliasi tabel sangat menonjol | 4 — banyak asumsi ekonomi, tetapi dapat ditabelkan | 3 — banyak angka tanpa sumber primer |
| Kelayakan (15%) | 5 — payback 2–4 tahun, skala kecil | 4 — sangat bergantung pada p₀ | 3 — pasar domestik kecil vs CAPEX US$2,5 juta |
| Keberlanjutan (10%) | 4 — recovery, K3 Pb, NMF | 3 — Pb, B3, energi kecil | 5 — CO₂e, energi, sirkularitas |
| Koherensi (5%) | 5 | 5 | 3 — empat PK berisiko terfragmentasi |
| **Skor konten tertimbang (dari 90)** | **~75** | **~78** | **~68** |

Skor di atas adalah **penilaian subjektif tim riset** atas potensi realistis bila dieksekusi dengan baik, bukan prediksi juri. Penulisan (10%) tidak bergantung pada case. Kesimpulannya: **Case 02 menawarkan potensi skor tertinggi bagi tim dengan bekal termodinamika dan ekstraksi**, **Case 01 adalah pilihan paling aman dengan varians terendah**, dan **Case 03 hanya disarankan bila tim kuat di metalurgi fisik dan siap memangkas cakupan EA secara agresif**, misalnya menitikberatkan PK1–PK2 dan menaruh PK3–PK4 dalam tabel ringkas. Karena case dibawa sampai final, Case 02 dan Case 01 juga lebih mudah diperdalam menjadi Full Paper (neraca massa dan energi, TEA, sensitivitas) tanpa berganti arah. Deliverable final Case 03 (*datasheet* + kalkulator + laporan 20 halaman) adalah yang paling berat.

## Pertanyaan terbuka dan asumsi yang wajib dinyatakan tim

| Case | Pertanyaan terbuka | Asumsi default yang disarankan (nyatakan eksplisit) | Mengapa penting |
|---|---|---|---|
| 01 | Berapa Cu hilang yang benar: 6, 8, atau 10 t/bulan? | Base 6 t (tabel), skenario atas 10 t | Mengubah pendapatan ±70% |
| 01 | Massa dan kadar Cu *dust*? | 1–3% umpan; Cu dan Pb belum diketahui; jual/toll | Neraca dan K3 |
| 01 | *Payable* konsentrat 40–75% Cu? | 60–90% sebagai sensitivitas | Ekonomi dan keputusan blend vs EW |
| 01 | Kadar Sn/Pb/Br/Au di *fine resin*? | Belum diketahui; solder ikut ke konsentrat densitas | Kadar konsentrat dan klasifikasi B3 |
| 01 | CAPEX/OPEX sirkuit gravitasi basah? | CAPEX US$0,5–1,0 juta; OPEX 50% pendapatan | Payback |
| 02 | Berapa *payable* solder kasar saat ini (p₀)? | 60% (50–80%) | **Menentukan apakah pemurnian layak** |
| 02 | Basis persentase efek flux (terukur vs ternormalisasi)? | Narasi = konsentrasi terukur | Kredibilitas analisis RM1 |
| 02 | Ag, Bi, Sb, As? | Skenario rendah dan tinggi; Bi/Sb ditangani di S2–S3 | Dapat menggagalkan spesifikasi LME |
| 02 | Variabilitas umpan (V1 vs Y2)? | Rentang Sn/Pb 0,8–1,1 | Neraca dan kapasitas |
| 02 | Energi dan CAPEX distilasi vakum skala ~0,3 t/hari? | US$40–70 ribu FOB × 2,5; ~480 kWh/t | Titik silang skala |
| 02 | Pasar produk antara domestik? | Pembuat solder, PT Timah, smelter sekunder | Menghindari kepatuhan bursa ICOMEX |
| 03 | Basis "30 t per mill": per mill atau per pabrik; semen atau klinker? | Per pabrik 3 Mt (~2,7 mill); basis klinker | Skala klaim penghematan |
| 03 | Jam operasi dan SEC aktual mill? | 7.500 jam; 24 kWh/t di motor mill (28–32 per seksi) | Semua angka energi dan CO₂ |
| 03 | Mengapa 150 t/jam dengan daya ~3,5 MW? | Ada pra-penggilingan, atau angka optimistis | Konsistensi teknis |
| 03 | EF rute baja yang benar? | 0,68 base; sensitivitas 1,43 dan 2,0–2,2 | Neraca CO₂e |
| 03 | Basis tingkat pecah HCCI 3,5–5%? | Per tahun, per massa charge Komp. 1 (+2,9 g/t) | TCO HCCI |
| 03 | Pengaruh kebulatan terhadap kWh/t? | 0–3% sebagai pita sensitivitas | Tuas biaya dan karbon dominan |
| 03 | Harga Tipe A dan margin produsen? | US$1.150/t; margin US$200–400/t di atas bar | Payback CAPEX US$2,5 juta |
| Semua | Status resmi penggunaan AI/ML (jawaban Sli.do hanya di rekaman TM) | ML sebagai alat di dalam solusi fisik, bukan solusi utama | Risiko kehilangan bobot Ketepatan Teknis |

## Kesimpulan

Pelajaran terpenting dari ketiga case adalah bahwa **angka brief tidak boleh diterima apa adanya, dan justru di situlah poin dimenangkan**. Case 01 menyembunyikan fakta bahwa kehilangan Cu ~40% lebih kecil daripada narasinya dan hampir seluruhnya ada di satu aliran. Case 02 menyembunyikan bahwa "43,4% Sn" sebenarnya 52% Sn pada basis logam, bahwa persentase efek flux tidak berbasis tabel, dan bahwa Cu diam-diam mengunci hingga ~16% Sn. Case 03 menyembunyikan bahwa "30 t per mill" mustahil secara jam operasi dan bahwa 150 t/jam berada di batas daya mill. Tim yang menulis rekonsiliasi ini dalam satu paragraf padat sudah mengamankan sebagian besar bobot Identifikasi Masalah dan Data & Asumsi sebelum menulis solusi apa pun.

Pelajaran kedua adalah bahwa tuas keputusan di ketiga case **bukan variabel teknologi yang paling mencolok**. Di Case 01 tuasnya adalah *payable* konsentrat dan aritmetika blend, bukan nama separatornya. Di Case 02 tuasnya adalah potongan harga yang diterima REMIND saat ini dan skala, bukan pilihan elektrolit. Di Case 03 tuasnya adalah kWh mill dan tingkat pecah, bukan beberapa gram per ton aus. EA yang berhasil akan menunjukkan tuas ini secara eksplisit dengan rumus dan sensitivitas. Dengan begitu rekomendasinya terbaca sebagai keputusan rekayasa yang bersyarat dan dapat diaudit, bukan sebagai daftar teknologi.
