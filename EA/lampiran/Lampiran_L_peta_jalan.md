# Lampiran L. Peta Jalan Implementasi dan Gerbang Keputusan

Lampiran ini adalah satu-satunya sumber gerbang. Gambar 6.3 dan Gambar 7.1 merujuk ke sini. Pada skala brief ({=skala} t solder/bulan, p0 {=p0}), kasus dasar memberi NPV US${=npv_l1} juta untuk L1 dan US${=npv_l2} juta untuk L2. Rata-rata Monte Carlo keduanya negatif (L2 US${=mc_rata_l2} juta) dan peluang L0 terbaik {=mc_l0}. Pada laju historis REMIND ({=skala_real} t/bulan, bila semua limbah elektroniknya *board* TV), peluang L0 terbaik {=mc_real_l0}. Penentunya adalah p0, *payable*, CAPEX, dan harga dross, dan semuanya belum diukur (L.2). Karena itu data diambil dulu, lalu investasi dibuat bertahap atau sebagai paket: setiap tahap baru dimulai bila gerbangnya lolos dengan data primer.

## L.1 Tahapan dan gerbang

Setiap gerbang adalah **satu uji gabungan**: semua data yang tersedia dimasukkan ke model sekaligus, lalu NPV dibandingkan. Ambang yang dihitung satu per satu (Gambar 6.3 dan Lampiran G.1) hanya untuk membaca cepat dan tidak boleh digabung dengan "dan". Contoh angkanya ada di Bab 6.6. Sampai ada data operasi L1, tabel G.1 dibaca satu baris pemulihan di bawah hasil uji lab, karena uji 50–100 kg belum tentu mewakili mesin skala penuh.

| Fase | Bulan ke- | Kegiatan | CAPEX kumulatif | Gerbang sebelum fase berikutnya |
|---|---|---|---|---|
| 0-data | 0–6 (jalur kritis 0a → 0b → 0c, 4–7 bulan) | Langkah 0a–0e (L.2); penapisan jenis dokumen lingkungan | biaya data (L.2) | **G0a** (bulan 6, pra-gerbang): uji gabungan dengan data 0a–0e dan penawaran biaya AMDAL sebagai CAPEX tahun 0. Konsultan AMDAL dikontrak hanya bila NPV L1, atau jalur paket, ≥ 0 |
| 0-izin | 6–18 (AMDAL; jalur cepat kawasan industri 6–9) | Perubahan Persetujuan Lingkungan melalui AMDAL untuk satu amplop L1–L2 (dan L3 bila G2 diperkirakan lolos), serta Persetujuan Teknis emisi dan pengelolaan limbah B3; kuotasi 0c diperbarui | dokumen lingkungan (penawaran 0e) | **G0** (bulan 18): NPV L1 ≥ 0 dengan skala, p0 dari faktur, kuotasi paduan terbaru, pemulihan uji lab, harga dross dari pemanfaat B3, dan penawaran CAPEX dimasukkan sekaligus; persetujuan terbit. **Jalur paket**: bila NPV L1 < 0 tetapi NPV L2 ≥ 0 dengan kuotasi crude tin hasil uji 0b, L1 dan L2 diajukan sebagai satu paket dan tungku dipesan di G0 |
| 1. L1: *kettle* S0–S1 dan pemisah dross | 18–21 konstruksi; SLO ~2 bulan (asumsi tim); operasi mulai ~bulan 23 | Ukur yield solder, dross dan lelehan terbawa, kinerja pemisah dross skala penuh, serta debit gas *baghouse* | US${=capex_l1} ribu | **G1** (bulan 26, 3 bulan data L1): NPV L2 ≥ NPV L1 dengan kuotasi crude tin hasil uji distilasi, kuotasi paduan, serta tekanan dan suhu maksimum yang dijamin vendor dimasukkan bersama. Pada G0s, yang dinilai sebelum G0a, status produk dan minat tertulis pembeli berizin sudah tersedia. Baca cepat: selisih neto (setelah potongan Pb) crude tin − paduan ≥{=impas_pay} poin pada {=skala} t (tidak tercapai pada {=skala_real} t), pada paduan {=pay_l1} dan pemulihan {=pulih_a}. Lampiran G.1 memberi koreksi untuk tekanan lain |
| 2. L2: tungku vakum S2 | 26–36 pemesanan, pengiriman, pemasangan, *commissioning*, SLO | Distilasi vakum per kampanye; produk crude tin dan kondensat Pb; pilot sel S3 bulan 36–42 | US${=capex_l2} ribu | **G2** (bulan 42, 6 bulan data L2): Ag umpan di atas ambang skala operasi ({=ag_ambang_real} pada {=skala_real} t, {=ag_ambang} pada {=skala} t), Sb, Bi, As memenuhi spesifikasi tertulis pembeli katode (Lampiran H.1), dan Persetujuan Teknis air limbah S3 terbit |
| 3. L3: elektrorefining S3 | 42–48, bersyarat | Sel sulfat; katode ≥99,9% Sn untuk produsen solder domestik | US${=capex_l3} ribu | katode memenuhi spesifikasi tertulis pembeli pada 3 lot berturut-turut |

**Jadwal dan NPV.** Gambar 7.1 memakai jalur AMDAL sebagai dasar: G0a di bulan 6, G0 di bulan 18, G1 di bulan 26, dan G2 di bulan 42. Pada jalur cepat (RKL-RPL rinci kawasan industri), G0 jatuh di bulan 9 dan seluruh jadwal sesudahnya maju 9 bulan. G0 tidak bisa lebih awal dari bulan 6, karena kuotasi 0c menunggu contoh dari 0a dan 0b. NPV di Lampiran F dihitung pada saat konstruksi L1 dimulai (bulan 18). Dilihat dari bulan 0, data dan perizinan menunda semua arus kas 18 bulan (faktor diskonto 1/1,12^{1,5} = 0,84; jalur cepat 9 bulan, 0,92). Penundaan perizinan wajib pada jalur mana pun, karena unit tidak boleh dibangun sebelum persetujuan terbit. Dilihat dari bulan 0 dan termasuk dokumen AMDAL (asumsi tim Rp0,3–1 miliar), NPV L1 pada {=skala_real} t berada di antara US${=npv0_real_l1_lo} juta dan US${=npv0_real_l1_hi} juta. Karena itu G0a memakai ambang lebih tinggi daripada G0: *payable* paduan ≥{=pay_g0a_real_80} pada pemulihan 80% (Lampiran G.1).

**Mengapa AMDAL menunggu G0a.** Pada {=skala_real} t, peluang L0 {=mc_real_l0}. AMDAL yang disusun sejajar dengan pengambilan data akan dibayar sebelum REMIND tahu apakah proyek layak, dan biayanya hangus bila G0 gagal. Pra-gerbang G0a memindahkan risiko itu ke biaya data yang kecil. Harganya enam bulan penundaan (faktor 1/1,12^{0,5} = 0,94). Biaya data Fase 0 dibandingkan dengan nilainya di L.2.

**Masa naik produksi.** Model memberi tahun pertama {=ramp_l1} ΔEBITDA penuh untuk L1, dan {=ramp_l2} serta {=ramp_l3} untuk jalur L2 dan L3. Pada jadwal ini, tahun pertama jalur L2 (bulan 18–30) berisi operasi L1 selama ~7 bulan (bulan 23–30). Bila L1 langsung mencapai kapasitas, nilainya setara ~40% ΔEBITDA L2 (Lampiran F.1: 7/12 × 154 / 225). Jadi angka model {=ramp_l2} konservatif.

### Kapan L1 dibangun lebih dulu

- **Hanya bila L1 sendiri layak.** Rata-rata Monte Carlo L1 negatif pada 4,4–10 t, sehingga L1 tidak dibangun sebagai langkah wajib; jalur paket G0 menangani kasus L1 rugi tetapi L1 dan L2 bersama untung. Di bawah {=x12} t/bulan, menambah S2 menurunkan NPV kasus dasar.
- **Tidak ada aset terbuang.** *Kettle* S0–S1 dan pemisah dross adalah bagian dari L2 dan L3.
- **Data penentu datang sebelum uang S2 keluar.** Skala aktual, kinerja pemisah dross skala penuh, dan kuotasi *payable* crude tin terukur selama operasi L1.
- **Pertumbuhan dapat meloloskan G1.** Target REMIND 6.000 t limbah elektronik pada akhir 2025 [@remind2025] setara ~8,9 t solder/bulan bila semuanya *board* TV, di atas titik silang {=x12} t. Laju aktual 2026 diperiksa di langkah 0d.
- **Bila p0 di antara {=ambang_l1} dan {=ambang_l2} pada {=skala} t,** L1 saja rugi tetapi L2 masih layak. Kasus ini ditangani oleh jalur paket G0, bukan dengan membangun L1 sebagai tahap transisi.

### Bila gerbang gagal

| Gerbang | Kondisi gagal | Tindakan |
|---|---|---|
| G0a | NPV L1 < 0 dan jalur paket juga < 0 dengan data 0a–0e | AMDAL tidak dikontrak. REMIND tetap menjual solder kasar (L0); yang hilang hanya biaya data (L.2) |
| G0 | NPV L1 < 0 dan jalur paket juga < 0 dengan kuotasi terbaru, atau persetujuan belum terbit | Tidak membangun apa pun. REMIND tetap menjual solder kasar (L0) dan mengulang kuotasi tiap tahun atau bila skala naik |
| G1 | NPV L2 < NPV L1 dengan kuotasi dan jaminan vendor yang ada | Bertahan di L1 |
| G2 | Ag di bawah ambang skala operasi, atau Sb/Bi/As di luar spesifikasi pembeli | Bertahan di L2. Tinjau ulang tiap tahun dengan data skala dan assay terbaru. Umpan yang bergeser ke solder bebas timbal (Pb turun, Ag naik) dapat memindahkan keputusan ke L3 |

## L.2 Fase 0: langkah, biaya, dan urutan data

Kuotasi pembeli membutuhkan contoh produk, dan uji pemisah membutuhkan dross. Karena itu Fase 0 dimulai dengan membuat keduanya dalam skala lab. Biaya dan durasi di tabel ini adalah **asumsi tim**, bukan kutipan sumber, dan dikonversi pada kurs brief Rp18.275/US$.

| Langkah | Kegiatan | Keluaran untuk uji gabungan | Biaya (asumsi tim) | Durasi (asumsi tim) |
|---|---|---|---|---|
| 0a | Peleburan uji 50–100 kg solder kasar di laboratorium metalurgi, lalu *drossing* ~250 °C dengan sulfur. Lelehan dipisahkan dari dross dengan pres panas atau sentrifugal skala lab pada 250–300 °C | Contoh paduan L1 untuk kuotasi; bubur dross Cu₆Sn₅; data lelehan terbawa dan pemulihan pemisah skala lab | Rp20–40 juta | 1–2 bulan |
| 0b | Contoh crude tin lewat uji distilasi paduan 0a di vendor tungku atau tungku vakum lab sewaan, pada tekanan dan suhu yang dijamin vendor (0e), bukan tekanan terbaik tungku lab; uji di dalam negeri diutamakan karena contoh berstatus limbah B3 sulit dikirim ke luar negeri | Contoh crude tin untuk kuotasi G1; Pb crude tin pada tekanan jaminan | Rp30–75 juta | 2–3 bulan, setelah 0a |
| 0c | Kuotasi tertulis dari 2–3 pembeli paduan dan crude tin (pemegang izin; daftar dari registri perizinan pengelolaan limbah B3) dan dari 1–2 **pemanfaat B3 untuk dross S1**, yang membayar atau menagih per kg. Status produk (limbah B3 atau bukan) ditanyakan bersamaan, dan kuotasi diminta untuk kedua status, karena produk yang tetap berstatus limbah B3 hanya boleh dibeli pemegang izin | *Payable* paduan dan crude tin dengan basis Pb tertulis (Lampiran G.1); harga dross | Rp5–10 juta (pengiriman contoh) | 1–2 bulan setelah 0a dan 0b |
| 0f | Uji tungku pembongkar 2×2 (suhu, waktu), assay *dross* tungku, dan TCLP residu | Cu dan Sn/Pb per kondisi; Sn yang hilang di hulu; klasifikasi residu | Rp15–30 juta | 1–2 bulan, sejajar |
| 0d | Salinan faktur penjualan solder kasar (p0); neraca massa satu bulan di lini pembongkaran (porsi *board* TV dan yield solder); assay ICP-OES Ag, Sb, Bi, As pada 3 sampel dari lot berbeda; laju limbah elektronik aktual 2026 | p0, skala, kadar unsur minor (G2) | Rp3–6 juta | 1 bulan |
| 0e | Penawaran vendor: tungku (suhu maksimum dan tekanan yang dijamin, satu baris), *kettle*, pemisah dross (dengan uji dross 0a di mesin vendor bila tersedia), dan konsultan AMDAL | CAPEX untuk G0a/G0/G1; pasangan tekanan–suhu untuk G1; biaya dokumen lingkungan | – | 1–2 bulan |

Jalur kritis 0a → 0b → 0c memakan 4–7 bulan; 0d dan 0e berjalan sejajar. Jadwal L.1 memakai 6 bulan. Biaya langkah data 0a–0d dan 0f Rp73–161 juta, setara US$4–9 ribu. Angka ini jauh di bawah nilai data Fase 0 menurut model, yaitu US${=nilai_f0_real} ribu pada {=skala_real} t dan US${=nilai_f0} ribu pada {=skala} t (Lampiran I.6). Nilai itu batas atas, karena model menganggap Fase 0 mengukur tanpa galat. Biaya dokumen AMDAL masuk model sebagai asumsi tim Rp0,3–1 miliar (Lampiran A). Biaya itu baru dikeluarkan setelah G0a, dan penawarannya (0e) menggantikan asumsi itu pada uji gabungan G0a.

Contoh dan residu uji yang berstatus limbah B3 dikirim dengan manifes elektronik, lewat pengangkut berizin, ke penerima yang boleh menerimanya; residu uji 0a kembali ke REMIND. *Drossing* dengan sulfur di laboratorium memakai kap isap untuk SO₂ dan fume Pb. Bila tidak ada tungku vakum domestik, 0b memakai jasa uji di penyedia dalam negeri lain.

**Urutan data menurut nilai informasi.** EVPPI pada {=skala_real} t (Lampiran I.5) mengurutkan besaran Monte Carlo sebagai berikut. Besaran yang tidak disampel diurutkan dengan penilaian tim, dan ditandai demikian. Pada skala ini hampir semua EVPPI nol, karena tidak membangun sudah menjadi pilihan; urutan pada {=skala} t ada di Tabel 6.3.

| Urutan | Data | Nilai di model | EVPPI pada {=skala_real} t (US$ rb) | Diperoleh di |
|---|---|---|---|---|
| 1 | *Payable* paduan L1 | {=pay_l1} (asumsi) | {=evppi_real_d_pay_l1} | 0a + 0c |
| 2 | CAPEX *kettle*, pemisah dross, dan tungku | estimasi kelas rendah (0,5–2×) | {=evppi_real_m_capex} | 0e |
| 3 | Harga dross dari pemanfaat B3 | kredit US${=kredit_dross_kg}/kg (lapak AS); skenario B3 berbiaya Rp{=biaya_b3}/kg | {=evppi_real_pay_dross_sn} | 0c |
| 4 | Pemulihan pemisah dross | {=pulih_a} (analogi; Monte Carlo 40–90%) | {=evppi_real_s1_pulih_a} | 0a, lalu operasi L1 |
| 5 | Selisih *payable* crude tin − paduan | {=pay_l2} vs {=pay_l1} (asumsi) | {=evppi_real_d_pay_l2} | 0b + 0c |
| 6 | Lelehan terbawa dross | 1,5 kg/kg padatan (paten) | {=evppi_real_s1_terbawa} | 0a |
| – | Skala (porsi *board* TV, yield) | ≤{=skala_real} t/bulan historis; 2,5% (brief) | tidak disampel; penilaian tim: masukan setiap uji gabungan | 0d |
| – | p0 | {=p0} | tidak disampel; dibaca dari faktur | 0d |
| – | Ag, Sb, Bi, As | Ag 0,02% (inferensi) | ~0 pada {=skala_real} t; terbesar pada 30 t (Lampiran I.5); penilaian tim: murah dan menentukan G2 serta risiko arsin/stibin (Lampiran K) | 0d |

EVPPI tidak aditif. Nilai data Fase 0 di atas dihitung untuk semua besaran Fase 0 bersama-sama.

## L.3 Jadwal ringkas

Jadwal L.1 digambarkan pada Gambar 7.1. Bulan ke-0 adalah tanggal keputusan memulai Fase 0. Penyusunan SMK3 berjalan bersamaan dengan perizinan di Fase 0, dan pilot sel S3 dijalankan selama operasi L2 (bulan 36–42). Biaya pilot sel S3 dan modal kerja Sn di sel S3 belum dianggarkan di model. Pendanaan REMIND Mei 2025 dialokasikan untuk pemisahan fisik [@remind2025], jadi CAPEX L2 dan L3 memerlukan pendanaan tambahan yang memang direncanakan REMIND dalam 1–3 tahun sejak Mei 2025. Jendela itu berakhir sekitar Mei 2028. Bila Fase 0 dimulai awal 2027, L1 beroperasi sekitar bulan 23 (~akhir 2028) pada jalur AMDAL, di luar jendela itu. Hanya jalur cepat kawasan industri (~bulan 14, ~Maret 2028) yang masuk. Karena itu penapisan di Fase 0 juga menanyakan cakupan AMDAL kawasan dan apakah L1 saja, yang tidak menghasilkan kondensat Pb, digolongkan peleburan timah hitam. Bila tidak, L1 dapat memakai UKL-UPL, tetapi L2 memerlukan AMDAL sendiri, sehingga G1 mundur ~12 bulan. Penapisan juga mencatat dokumen lingkungan REMIND saat ini; bila sudah AMDAL, jalurnya mungkin adendum ANDAL dan RKL-RPL. L2 dan L3 kemungkinan memerlukan pendanaan di luar jendela itu.

## L.4 Opsi jasa *toll refining*

Tungku pada listing penjual (6 t/hari) hanya terpakai {=utilisasi} pada {=skala} t solder/bulan (Lampiran E). Tabel model di listing yang sama mencantumkan 100–130 kg/jam (2,4–3,1 t/hari); pada kapasitas itu utilisasi ~7%, jadi kapasitas menganggur tetap besar. Kapasitas menganggur dapat dijual sebagai jasa pemurnian solder atau dross Sn-Pb untuk pendaur ulang lain tanpa CAPEX tambahan. Pendapatan ini belum dihitung di NPV. Jasa ini baru dijalankan setelah operasi L2 stabil dan REMIND memegang perizinan berusaha pemanfaatan limbah B3 milik pihak lain, yang berbeda dari pengelolaan limbah sendiri.
