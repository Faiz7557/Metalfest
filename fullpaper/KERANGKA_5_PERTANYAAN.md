# Kerangka 5 Pertanyaan: Tulang Punggung Full Paper Case 02

> **Arsip gelombang 1–2.** Angka di dokumen ini memakai basis lama (NPV L2 US$0,59 juta). Angka yang berlaku ada di `model/angka_fp.json`; tesis yang berlaku ada di `TESIS_DAN_STRUKTUR.md`.

*Status 16 Desember 2026. Angka dari model gelombang 2 (`model/output_case02.md`, skala brief 7,5 t solder/bulan, p0 = 55%, CAPEX rinci termasuk K3), kecuali disebut lain. Gelombang 1 memasukkan S-01 sampai S-04 (`audit/AUDIT_SUBSTANSI_DAN_PETA_BREAKDOWN.md` §9); gelombang 2 memasukkan D1–D6, C2, B4 (§10). Tanda **[TM2]** = masih menunggu data REMIND atau kuotasi.*

**Aturan pakai.** Setiap bab, tabel, gambar, dan paket kerja harus menjawab minimal satu dari lima pertanyaan di bawah. Pekerjaan yang tidak menjawab satu pun ditunda atau dibuang. Setiap bab Full Paper dibuka dengan satu kalimat yang menyatakan pertanyaan mana yang dijawabnya.

---

## Q1. Apa masalah yang kita selesaikan?

**Satu kalimat.** REMIND menjual solder kasar dengan potongan besar karena Sn masih bercampur Pb dan pengotor, padahal Sn menyumbang 96% nilai logamnya. Data untuk memutuskan sampai kemurnian berapa investasi pemurnian layak juga belum ada.

**Tiga lapis masalah:**

| Lapis | Gejala (data brief) | Akar masalah | Bukti |
|---|---|---|---|
| Fisik-kimia | Flux menaikkan logam terkutip, tetapi rasio Sn/Pb tetap (1,10 ke 1,08) | Sn dan Pb larut sempurna dalam satu fasa cair. Pemisahan butuh fasa kedua (uap, kristal, garam, oksida) | Diagram fase Sn-Pb; MIVM [@gao2018] |
| Kehilangan nilai | Sn/Pb 0,79 sampai 1,10, jauh di bawah solder Sn63Pb37 (1,70); Cu 4,6% dan Al 9,9% di solder | Sn teroksidasi lebih dahulu daripada Pb di tungku pembongkar (SnO₂ 135 kJ/mol O₂ lebih stabil daripada 2PbO pada 350 °C; K tukar Sn + 2PbO ≈ 2×10¹¹). Cu dari PCB larut ke solder dan mengunci Sn sebagai Cu₆Sn₅ | `model/output_rm1.md` §1, §4; dross solder "terutama oksida timah" (AIM) |
| Keputusan | Brief meminta kemurnian dan skala layak; p0, *payable*, Ag/Sb/Bi, dan tonase belum terukur | Ketidakpastian pasar lebih besar daripada ketidakpastian fisik. EVPPI *payable* L1 US$13 rb vs parameter S2 nol pada 4,4 t; pada 7,5 t, payable paduan US$23 rb, ΔT S2 dan kadar Ag masing-masing US$21 rb (keputusan L3v vs L2) | §9.5 model |

**Ukuran masalah (yang dipertaruhkan).**
- Sn terkandung per tahun: 39,0 t, setara US$1,59 juta pada LME US$40.825/t.
- Pada L0, REMIND menerima ~55% nilai itu (asumsi p0). Nilai yang tertinggal ~US$0,72 juta/tahun.
- Kehilangan Sn terbesar di rute: dross S1, ~19% Sn umpan (608 kg/bulan).
- Risiko yang menentukan ukuran itu: harga Sn. Pada 7,5 t, L2 impas pada US$22,2 rb/t dan L2 baru mengalahkan L1 di atas US$28,8 rb/t. Rata-rata 2016–2025 (median US$23 rb) membuat semua level kalah dari L0; rezim sejak 2021 (US$26–55 rb) tidak (§5d, §9.8).
- **Hipotesis hulu (belum terbukti):** bila rasio Sn/Pb rendah berasal dari oksidasi Sn di tungku pembongkar, Sn yang hilang di hulu 28–36% (1.250–1.860 kg/bulan, US$0,61–0,91 juta/tahun nilai terkandung). Antar-kondisi V1 dan Y2 saja, efeknya ~930 kg Sn/bulan. Pembuktiannya: assay dross tungku pembongkar dan keterangan kondisi V1/Y2 dari REMIND.

---

## Q2. Kenapa kita menyelesaikan dengan cara itu?

Setiap pilihan harus punya alasan ilmiah dan pembanding. Rantai alasannya:

| Pilihan | Alasan | Pembanding yang ditolak, dan kenapa |
|---|---|---|
| Pisahkan padatan dahulu (S0, S1) | Al dan Fe padat pada 250–350 °C; Cu₆Sn₅ mengendap. CALPHAD: Cu sisa 0,16% pada 250 °C vs 0,86% pada 350 °C | Langsung distilasi: Cu dan intermetalik menyumbat; batas Cu umpan ≤0,5% [@us938] |
| Spesifikasi L1 (Zn dan Cu) | ISO 9453 membatasi Cu 0,08% dan Zn 0,001%. Zn larut (eutektik Sn-Zn 8,8%), jadi dibuang lewat drossing klorida; Cu sisa lewat sulfur (~0,33 kg S/kg Cu) | Menjual paduan S1 apa adanya: Cu 2× batas, Zn ~0,6% → harga skrap ~53–55% |
| Distilasi vakum untuk Sn/Pb (S2) | β_Pb ~10⁴ pada 950–1.100 °C: Pb ke uap, Sn ke residu. Tanpa reagen; Pb menjadi produk jual (93,7% Pb umpan) | Kristalisasi langsung: umpan 47,5% Sn di sisi kaya-Pb eutektik. Klorinasi/Harris: reagen besar, residu Pb. Elektrorefining langsung: slime PbSO₄ ~50% |
| Tahap akhir ke LME (S3) | Distilasi satu tahap tidak mencapai Pb 0,05% tanpa Sn ikut menguap | *Crystallizer* ditolak: Metallo hanya mencapai Pb 0,24% dari umpan ~1% Pb, dan tipe Yunnan dirancang untuk umpan Pb >15% dan 5–30 t/hari. Lintasan kedua distilasi vakum (L3v, Metallo VD2 1.049 °C, 0,5 Pa, Pb 0,0011%) dimodelkan; layak hanya bila umpan Sb ≤0,10%, As ≤0,017%, dan Ag rendah (Bi ikut Pb ke kondensat, bukan kendala) |
| Ukuran tungku S2 | Laju penguapan Pb (Hertz-Knudsen-Langmuir, α 0,13 dari data terukur) turun ~49× dari 52% ke 1% Pb; pada ~9 m² tray, S2 selesai 3,7 jam dan VD2 0,9 jam per kampanye | Satu kolam teraduk kontinu ke 1% Pb butuh luas berkali lipat: tungku tray bertingkat |
| Pemisah dross S1 | Lelehan terbawa dross ~1,5 kg/kg padatan; pemisah mengembalikan ~80% | Tanpa pemisah: NPV L2 turun dari 0,59 ke 0,16 juta |
| Level produk + gerbang | Nilai tambah tiap level bergantung skala, *payable*, assay, dan harga Sn. Satu NPV tunggal menyesatkan | Rekomendasi tunggal "bangun elektrorefining": NPV L3 < L2 di bawah 46 t. L3v (dua lintasan vakum) unggul dari 4,5 t bila assay lolos |
| Uji Fase 0 sebelum membangun | Nilai data Fase 0 US$80 rb (7,5 t) dan US$38 rb (4,4 t); data yang paling mengubah keputusan: kuotasi *payable*, lalu assay Ag, Sb, As (menentukan teknologi tahap akhir) | Langsung membangun L1 pada 4,4 t: peluang NPV L1 negatif 77% |

---

## Q3. Dampak apa, dan berapa ukuran keberhasilannya?

Ukuran keberhasilan dipakai di Full Paper sebagai KPI. Setiap KPI punya baseline, target per level, dan cara mengukurnya. Pada 7,5 t, L3v optimum bila lolos LME; bila tidak, L2.

| Dimensi | KPI | Baseline L0 | Target L1 / L2 / L3 / L3v | Cara ukur di lapangan |
|---|---|---|---|---|
| Nilai | Porsi nilai Sn terkandung yang diterima REMIND (Sn + Pb + dross) | ~55% | 72% / 79% / 82% / 82% | Faktur penjualan vs assay umpan |
| Nilai | ΔEBITDA per tahun | 0 | US$174 / 255 / 246 / 294 rb | Laporan keuangan unit |
| Nilai | NPV setelah pajak; IRR; *payback* | 0 | 0,47 / 0,59 / 0,33 / 0,66 juta; 40 / 33 / 21 / 32%; 2,5 / 3,0 / 4,3 / 3,1 th (CAPEX 212 / 408 / 630 / 477 rb, termasuk K3) | Model terkalibrasi data Fase 0 |
| Nilai | Harga Sn impas (NPV = 0) | n/a | 19,0 / 22,2 / 31,0 / 22,5 rb US$/t | Harga LME saat keputusan |
| Teknis | Kadar Sn produk | 43,4% | 47,8% (lolos ISO 9453) / 98,6% / ≥99,9% / 99,88% | Assay ICP-OES per lot |
| Teknis | Perolehan Sn ke produk jual | n/a | 78,9% / 79,8% / 77,8% / 79,1% | Neraca massa bulanan per lot |
| Lingkungan | Pb umpan yang keluar sebagai produk, bukan limbah | n/a | - / 94% / 94% / 94% | Neraca Pb |
| Lingkungan | Sn+Pb umpan menjadi produk jual (sirkularitas) | n/a | 85,7% / 86,6% / 85,6% / 86,6% | Neraca massa |
| Lingkungan | Listrik dan emisi tambahan per t Sn | 0 | 399 / 2.344 / 2.600 / 2.735 kWh; 0,35 / 2,04 / 2,26 / 2,38 t CO₂ | Meter listrik × faktor emisi Jamali |
| K3 | Pb udara kerja; Pb darah pekerja; Pb cerobong | n/a | ≤0,05 mg/m³; <30 µg/100 ml; ≤5 mg/Nm³ | Pemantauan berkala (Lampiran K) |
| Keputusan | Peluang rugi bila membangun | 77% (bangun L1 sekarang, 4,4 t) | 14% (4,4 t) dan 6% (7,5 t) setelah gerbang Fase 0 | Monte Carlo §9.6 |

**Kalimat dampak untuk abstrak (draf).** Pada skala brief, rute S0–S2 menaikkan porsi nilai Sn yang diterima REMIND dari ~55% ke ~79% (tambahan EBITDA ~US$0,26 juta/tahun); bila assay Ag, Sb, dan As rendah, lintasan kedua di tungku yang sama mencapai kelas LME dengan ~82% (US$0,29 juta/tahun). Sebanyak 94% Pb terjual sebagai produk. Rute layak selama harga Sn di atas ~US$22 rb/t. Aturan gerbang menurunkan peluang rugi investasi dari 77% ke 14% pada skala historis REMIND. **[TM2: angka p0 dan payable menunggu kuotasi]**

---

## Q4. Apa yang membedakan solusi kita dari tim lain dengan case yang sama?

Semua tim menerima data dan pertanyaan yang sama. Jawaban umum yang diperkirakan muncul, dan pembeda kita:

| Jawaban umum yang diperkirakan | Kelemahannya | Pembeda kita | Status |
|---|---|---|---|
| Satu rute "standar" (distilasi vakum + elektrorefining) dengan satu NPV | Tidak menjawab "pada skala berapa kesimpulan berubah" | Peta keputusan skala × p0 dengan titik silang berangka (L1 layak dari 3,2 t; L2 > L1 dari 5,3 t; L3v > L2 dari 4,5 t bila lolos LME; elektrorefining > L2 hanya dari 46 t) dan kurva NPV terhadap kadar Sn per skala | Ada |
| Harga Sn satu titik (harga hari ini) | Proyek 10 tahun dinilai pada puncak siklus | Harga impas per level dan Monte Carlo pada rezim harga historis; harga Sn menjadi gerbang seperti p0 | Ada (gelombang 2) |
| CAPEX alat proses saja | K3 untuk Pb (LEV, baghouse, higiene) terlewat, padahal syarat izin | CAPEX per alat dengan baris K3 US$120–185 rb per level, AACE Kelas 5 | Ada (gelombang 2) |
| Pendapatan dihitung bruto (Sn × LME) | Melupakan bahwa REMIND sudah menjual solder kasar (L0) | Seluruh ekonomi inkremental terhadap L0, dengan ambang p0 | Ada |
| *Payable* 100% LME, satu skenario | Optimistis; juri praktisi akan menolak | *Payable* per level + Monte Carlo + nilai informasi per parameter | Ada |
| Kehilangan Sn di dross diabaikan atau "beberapa persen" | Kehilangan terbesar tidak terlihat | Sn di Cu₆Sn₅ dari CALPHAD + lelehan terbawa dari data industri; opsi pemulihan dross | Ada; opsi lanjut **[G1, S-11]** |
| Termodinamika dari buku teks | Tidak menjelaskan mengapa pabrik menyisakan Pb lebih banyak | MIVM diuji terhadap data pabrik; koreksi ΔT empiris | Ada |
| Tahap akhir dipilih dari kebiasaan (elektrorefining) | Tidak membandingkan alternatif | Tiga opsi tahap akhir dibandingkan dengan data Metallo; teknologi dipilih dari assay Ag, Sb, dan As, dengan anggaran pengotor LME | Ada (gelombang 1) |
| Target "LME grade" sebagai satu-satunya produk | Mengabaikan pembeli dan spesifikasi produk antara | Spesifikasi per level (ISO 9453 untuk L1, LME untuk L3/L3v), termasuk langkah Zn dan sulfur yang dibutuhkan L1; peta pembeli masih **[TM2]** | Sebagian |
| Flux dibahas lepas dari data REMIND | RM1 dijawab generik | Penjelasan data V1 ke Y2: oksidasi selektif Sn (Ellingham, K tukar 2×10¹¹) dan inferensi Zn dan non-logam dari data brief sendiri; tuas hulu tanpa CAPEX | Ada (hipotesis hulu menunggu assay dross) |
| Unsur yang tidak diukur hanya disebut sebagai keterbatasan | Tidak memberi arah | Ambang Ag per skala yang membalik keputusan L2/L3; batas Sb/Bi/As untuk katode | Ada |

---

## Q5. Apa kebaruan dan inovasi yang kita tawarkan?

Matriks juri menghargai metode lama yang lebih efektif. Jadi kebaruan tidak diklaim pada unit proses (semuanya praktik industri), melainkan pada integrasi dan cara mengambil keputusan. Setiap klaim harus lolos uji "apa pembandingnya" dan didukung angka.

| Kode | Klaim kebaruan | Nilai tambah terukur | Bukti yang dibutuhkan | Kekuatan |
|---|---|---|---|---|
| N1 | Aturan keputusan bergerbang berbasis nilai informasi (EVPI/EVPPI) untuk kilang Sn sekunder skala kecil: data mana dibeli dahulu, berapa nilainya, kapan tidak membangun | Peluang rugi 77% ke 14% (4,4 t); nilai data Fase 0 US$38–80 rb | Cek literatur: belum ada penerapan VOI pada keputusan pemurnian solder e-waste | Kuat bila cek literatur lolos |
| N2 | Integrasi hulu-hilir dengan tungku pembongkar: kendali suhu, atmosfer, dan flux untuk menekan oksidasi Sn dan pelarutan Cu; lelehan panas langsung ke S0 | Potensi Sn hulu 28–36% (US$0,61–0,91 juta/tahun nilai terkandung) bila hipotesis oksidasi benar; Cu₆Sn₅ lebih sedikit tanpa CAPEX | Assay dross tungku pembongkar, keterangan V1/Y2 dari REMIND | Sedang; naik bila REMIND mengonfirmasi |
| N3 | Konfigurasi adaptif skala: satu tungku vakum besar dijalankan kampanye (EOQ) dengan kapasitas menganggur dijual sebagai *toll refining* | Energi efektif 919 kWh/t; tungku jenuh pada ~248 t/bulan; S2 3,7 jam per kampanye pada ~9 m² tray | Permintaan *toll refining* dari recycler lain | Sedang |
| N4 | Kelas LME tanpa elektrolit untuk skala kecil: sulfur + lintasan kedua distilasi vakum di tungku S2 yang sama (utilisasi ~3%), dipilih dari assay Ag dan Sb | CAPEX tambahan ~US$69 rb vs US$223 rb elektrorefining (rinci, termasuk scrubber); NPV 0,66 vs 0,33 juta pada 7,5 t; tanpa slime PbSO₄ dan air asam | Jaminan vendor 0,5 Pa dan luas tray; uji distilasi kedua; assay Ag, Sb, As (Bi ikut Pb di S2). *Crystallizer* sudah ditolak dengan data | Kuat bila uji dan assay lolos |
| N5 | Pemulihan dross S1 yang diperhitungkan penuh, dengan opsi per jenis dross | NPV L2 0,16 ke 0,59 juta dengan pemisah; opsi lanjut (pemisahan kristal, smelter Sn, hulu) +71 sampai +444 rb (§5f) | Uji pemisah pada dross kristal di Fase 0; kuotasi smelter Sn; assay Cu solder pada dua suhu tungku pembongkar | Sedang |

Klaim yang **tidak** dipakai: "teknologi baru" untuk distilasi vakum, elektrorefining, atau drossing. Semuanya sudah dipraktikkan industri, dan klaim itu mudah dipatahkan juri metalurgi.

---

## Pemetaan paket kerja ke 5 pertanyaan

Kode paket dari `audit/AUDIT_SUBSTANSI_DAN_PETA_BREAKDOWN.md` §5.

| Paket | Q1 Masalah | Q2 Alasan | Q3 Dampak | Q4 Beda | Q5 Baru |
|---|---|---|---|---|---|
| A1 Basis dan variabilitas umpan | x | | x | | |
| A2 Mekanisme flux dan tungku pembongkar | x | x | | x | x (N2) |
| A3 Baseline L0 dan pasar | x | | x | x | |
| A4 Skala REMIND | x | | x | | |
| B1 Spesifikasi produk | | x | x | x | |
| B2 Matriks pengotor | | x | | x | |
| B3 Alternatif L3 | | x | x | x | x (N4) |
| B4 Rantai nilai dross | x | x | x | x | x (N5) |
| B5 Integrasi hulu | x | | x | x | x (N2) |
| C1–C6 Akurasi keteknikan | | x | x | x | |
| D1–D5 Tekno-ekonomi | | | x | x | |
| D6 Kurva NPV vs kemurnian | | x | x | x | |
| E1–E4 Implementasi | | | x | | x (N3) |
| F1–F3 Narasi | x | x | x | x | x |

---

## Kerangka bab Full Paper (draf)

| Bab | Menjawab | Isi pokok |
|---|---|---|
| 1. Pendahuluan | Q1 | Tiga lapis masalah; ukuran masalah US$0,72 juta/tahun; tujuan dan kontribusi (N1 sampai N5) |
| 2. Karakterisasi umpan dan mekanisme flux (RM1) | Q1, Q2 | Basis massa; V1/Y2; Ellingham; apa yang bisa dan tidak bisa dilakukan flux |
| 3. Desain rute dan alasan pemilihan (RM2) | Q2, Q4 | Pembanding rute; kondisi operasi per tahap; matriks pengotor; spesifikasi produk; L3a vs L3b |
| 4. Neraca massa dan energi (RM3) | Q2, Q3 | Neraca tertutup termasuk reagen dan non-logam; recovery per tahap; kadar vs LME |
| 5. Tekno-ekonomi dan jawaban kemurnian (RM4) | Q3, Q4 | CAPEX per alat dan K3 (§5g); basis finansial (§5c); NPV/IRR/*payback*; kurva NPV vs kemurnian (§5e, Gambar kurva_kemurnian); titik silang skala; harga Sn impas (§5d) |
| 6. Ketidakpastian dan aturan keputusan | Q4, Q5 | Monte Carlo; harga Sn jangka panjang (§9.8); payable berkorelasi (§9.7); nilai informasi; gerbang; Fase 0 |
| 7. K3, lingkungan, perizinan | Q3 | Matriks bahaya; emisi; residu B3; jadwal izin |
| 8. Kesimpulan dan rekomendasi | Q1 sampai Q5 | Satu jawaban per pertanyaan, dengan angka |
