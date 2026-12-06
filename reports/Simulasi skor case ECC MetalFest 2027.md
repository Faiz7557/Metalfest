# Simulasi Skor Tiga Case ECC MetalFest 2027 terhadap Tema, Subtema, dan Matriks Penilaian

> Disusun 30 November 2026. Sumber: laporan riset [Analisis case ECC MetalFest 2027.md](Analisis%20case%20ECC%20MetalFest%202027.md), subtema di Guidebook hlm. 4, matriks penilaian di PPT TM slide 17–18 dan Guidebook hlm. 19–21. Simulasi dapat diulang dengan [simulasi_skor.py](simulasi_skor.py).
>
> **Batasan.** Ini **bukan prediksi juri**. Skor 1–5 per komponen adalah penilaian subjektif atas potensi tiap case **bila EA ditulis memakai hasil riset ini**. Tiga nilai dipakai per komponen: pesimis (eksekusi lemah), realistis, dan optimis (eksekusi rapi dengan semua pembeda). Ketidakpastiannya disimulasikan dengan Monte Carlo (20.000 iterasi, distribusi segitiga, komponen dianggap independen). Peluang penalti −5 poin karena lewat batas kata/halaman juga asumsi: 5% (Case 01), 8% (Case 02), dan 25% (Case 03).

---

## 1. Ringkasan hasil

| | Case 01 — Cu dari limbah PCB | Case 02 — Sn dari solder TV | Case 03 — Grinding ball |
|---|---|---|---|
| Skor realistis (bobot PPT, dari 100) | **79,0** | **83,0** | **73,6** |
| Rentang Monte Carlo P10–P50–P90 | 74,1 – 78,0 – 81,7 | 75,8 – 80,2 – 84,2 | 65,8 – 71,1 – 75,5 |
| Skor realistis (bobot tabel guidebook, dinormalisasi) | 78,3 | 82,2 | 74,7 |
| Kesesuaian tema (subtema tersentuh langsung) | ST2 kuat, ST1 lemah | ST2 kuat, ST1 sedang | **ST1 dan ST2 kuat** |
| Poin hilang terbesar | Inovasi (−6), Teknis (−4), Keberlanjutan (−3) | Kelayakan, Keberlanjutan, Inovasi (masing-masing −3) | Kelayakan (−6), Teknis (−4), Data (−4) |
| Profil risiko | Varians terendah (paling aman) | Puncak tertinggi | Ekor bawah panjang (penalti halaman, data lemah) |

Ada tiga hasil utama.

1. **Case 02 unggul di median**: P50 80,2 vs 78,0 (Case 01) dan 71,1 (Case 03). Peluang Case 01 mengalahkan Case 02 hanya ~31%, sedangkan Case 01 dan Case 02 mengalahkan Case 03 dengan peluang 87–97%.
2. **Urutan peringkat tidak berubah** walau bobot diganti ke versi tabel guidebook (Keberlanjutan 15%, Koherensi 3%). Versi itu hanya mempersempit selisih Case 03 (+1,1 poin), karena Case 03 adalah satu-satunya case yang kuat di keberlanjutan.
3. **Kelemahan Case 01 dan Case 02 sama**: komponen Keberlanjutan & Kesesuaian Tema hanya bernilai 3,5/5 bila EA tidak mengkuantifikasi emisi yang terhindar dan tidak menyentuh Subtema 1. Komponen ini paling murah untuk dinaikkan (lihat §4).

---

## 2. Peta tema dan subtema per case

**Tema besar:** *Driving Sustainable Metallurgy through Low-Carbon Processes and Recycling Innovation*. **Tema ECC:** *Engineering Low-Carbon and Circular Solutions for Sustainable Metallurgical Processing*. Penetapan resmi panitia (PPT TM slide 11–12): Case 01 dan Case 02 berada di Subtema 2, Case 03 di Subtema 1 & 2. Notula TM menyatakan cukup menyentuh satu cakupan subtema, tetapi menyentuh lebih dari satu sangat diperbolehkan.

Legenda: ●● = inti solusi, ● = tersentuh dan bisa dikuantifikasi, ○ = tersentuh bila ditulis eksplisit, – = tidak relevan.

### 2.1 Subtema 1 — *Low-Carbon Extractive Metallurgy and Process Decarbonization*

| Cakupan (Guidebook hlm. 4) | Case 01 | Case 02 | Case 03 |
|---|---|---|---|
| 1. Reduktor alternatif (H₂, biomassa) | – | – | ○ DRI berbasis gas di rute EAF; di luar lingkup karena CAPEX hanya untuk Q/T |
| 2. Elektrifikasi proses metalurgi | ○ elektrowinning serbuk Cu (opsi fase 2) | ● tungku vakum listrik + elektrorefining; energi 98–480 kWh/t | ● rute EAF 100% listrik; pemanasan induksi untuk menekan *scale loss* |
| 3. Integrasi energi terbarukan | – | ○ (PLTS atap untuk *cell house* bisa disebut) | – |
| 4. Efisiensi energi & pemanfaatan panas buang | – | ○ panas leleh dipakai berurutan di S0→S1 | ●● *direct quench* dari panas pembentukan (tanpa *reheat*); kWh mill turun bila bola tetap bulat |
| 5. Pengurangan emisi karbon | ● emisi Cu primer yang terhindar (perlu angka, lihat §2.3) | ● Sn sekunder 2,56 vs rata-rata global 6,63 t CO₂e/t | ●● neraca *cradle-to-gate* + Scope 2 mill (~235 t CO₂/tahun per 1% hemat energi) |
| 6. Optimalisasi & intensifikasi proses | ●● recovery Cu naik 85% → ~97% tanpa memperbesar umpan | ●● rute 4 tahap + titik kemurnian optimum | ●● desain paduan dan HT presisi menekan g/t |
| 7. CCUS | – | – | – |

### 2.2 Subtema 2 — *Secondary Resource Recovery and Metals Recycling*

| Objek (Guidebook hlm. 4) | Case 01 | Case 02 | Case 03 |
|---|---|---|---|
| 1. Terak metalurgi (*slag*) | – | ● dross Cu–Sn (mengunci ~16% Sn) wajib didaur ulang | ○ slag EAF (dikecualikan dari B3 menurut PP 22/2021) |
| 2. Tailing & residu pengolahan | ●● *fine resin*, *coarse resin*, dan *dust* adalah residu pengolahan | ● skim, slime anoda, kondensat Pb | ○ *mill scale*, *crop end* |
| 3. Skrap logam | ● konsentrat Cu sebagai produk sekunder | ● paduan Sn–Pb dan Pb sebagai produk samping | ●● bola bekas kembali ke EAF; rumus *scrap blending ratio* |
| 4. Limbah elektronik (*e-waste*) | ●● PCB | ●● board TV | – |
| 5. Produk akhir masa pakai | ● PCB bekas | ● TV bekas | ●● *spent grinding ball* (*take-back*) |
| 6. Material sekunder lain | ● NMF (resin + serat kaca) untuk filler beton/PP atau *co-processing* | ● Al *heat sink* dari skim S0 dijual sebagai Al sekunder | – |

### 2.3 Angka keberlanjutan yang bisa dipakai di EA

| Case | Indikator kuantitatif | Nilai indikatif | Status sumber |
|---|---|---|---|
| 01 | Cu yang kembali ke pasar | ~4,7 t Cu/bulan (~56 t/tahun) pada recovery 80% | hitungan tim riset |
| 01 | Emisi Cu primer yang terhindar | 56 t × EF katoda Cu primer | EF harus diambil dari profil ICA ([ICA Global LCI 2023](https://internationalcopper.org/wp-content/uploads/2023/05/ICA-LCI-GlobalSummary-202305-F.pdf); [ICA Carbon Footprint 2nd ed. 2026](https://internationalcopper.org/wp-content/uploads/2026/05/2026-02-ICA-Carbon-Footprint-of-Copper-Production-2nd-edition-A4.pdf)). Angka belum diekstrak, jadi **jangan menulis angka tanpa membuka dokumennya** |
| 01 | Pengurangan limbah B3 ber-Cu dan debu Pb | proses basah menekan debu respirabel di sumber | kualitatif + NAB Pb 0,05 mg/m³ |
| 02 | Sn sekunder vs rata-rata global | 2.559 vs 6.632 kg CO₂e/t Sn | Aurubis (sekunder) vs rata-rata global ITA 2020 ([Aurubis LCA Tin](https://www.aurubis.com/dam/jcr:9b7e309e-b876-4ff4-b6a2-8d382132b629/Aurubis_EFD_Tin_2025.pdf)). Basis keduanya tidak identik |
| 02 | Emisi terhindar | ~33 t Sn/tahun × ~4,1 t CO₂e/t ≈ **~135 t CO₂e/tahun** | hitungan indikatif; wajib diberi label asumsi |
| 03 | Hemat energi mill 1% | ~270 MWh ≈ **~235 t CO₂/tahun per mill** (EF JAMALI 0,87) | hitungan tim riset; bukti kebulatan → kWh lemah (sensitivitas 0–3%) |
| 03 | Baja bola yang dihemat (68 → 45 g/t) | ~26 t baja ≈ ~21 t CO₂/tahun per mill | hitungan tim riset |

**Bacaan untuk juri.** Case 03 memenuhi tema "low-carbon" dan "circular" sekaligus secara alami. Case 01 dan Case 02 kuat di sisi *circular* tetapi lemah di "low-carbon" bila dibiarkan. Satu paragraf emisi terhindar ditambah satu cakupan Subtema 1 (elektrifikasi atau intensifikasi proses) cukup untuk menutup celah itu.

---

## 3. Simulasi per komponen penilaian

Format kolom skor: **pesimis / realistis / optimis** (skala 1–5). Poin = bobot × skor realistis / 5.

### 3.1 Teknis Penulisan (10%)

| Komponen (bobot) | Indikator juri | Case 01 | Case 02 | Case 03 | Catatan |
|---|---|---|---|---|---|
| Format & sistematika (4%) | template resmi, 9 butir sistematika, 4 halaman | 3/**4**/5 → 3,2 | 3/**4**/5 → 3,2 | 2/**3**/4 → 2,4 | Case 03 harus memuat 4 paket kerja dan 5 aspek QA dalam 1.500 kata, sehingga butir sistematika berisiko tidak lengkap |
| Bahasa Indonesia & terminologi (3%) | KBBI VI, istilah asing dimiringkan | 3/**4**/5 → 2,4 | 3/**4**/5 → 2,4 | 3/**4**/5 → 2,4 | tidak bergantung pada case |
| Keterbacaan & penyajian (3%) | BFD, tabel, alur jelas | 3/**4**/5 → 2,4 | 3/**4**/5 → 2,4 | 2/**3**/4 → 1,8 | Case 01/02 cukup dengan satu BFD + satu tabel neraca; Case 03 butuh tabel komposisi, siklus HT, QA, dan TCO sekaligus |

### 3.2 Engineering Content (90%)

**Identifikasi Masalah & Relevansi (15%)**: akar masalah, relevansi case, dan kebutuhan industri.

| Case | Skor | Bukti dari riset yang menaikkan skor | Celah yang menurunkan skor | Aksi untuk +1 |
|---|---|---|---|---|
| 01 | 3/**4**/5 → 12,0 | Rekonsiliasi 6 t vs 10 t Cu; 98% kehilangan ada di *fine resin*; jendela ukuran separator kering vs Cu ≤130 µm | Akar masalah fisika separasi mudah ditemukan tim lain juga | Tabel "ukuran Cu vs jendela separator" + argumen kecepatan terminal (Stokes, efek bentuk foil) |
| 02 | 3/**4,5**/5 → 13,5 | Mekanisme flux (satu fasa cair Sn–Pb); 43,4% Sn = 52% pada basis logam; Cu₆Sn₅ mengunci ~16% Sn; Sn = 96,1% nilai | Persentase efek flux di narasi tidak bisa direproduksi dari tabel; basisnya harus dijelaskan | Satu kalimat tegas: "flux adalah alat pengutipan, bukan pemisah" + perhitungan Cu₆Sn₅ |
| 03 | 3/**4**/5 → 12,0 | Inti 48–50 HRC karena DI Tipe A ≈ 88 mm ≈ Ø90; spalling HCCI akibat fatigue; klaim "30 t per mill" mustahil | Akar masalah tersebar di 4 paket kerja; tidak ada satu "masalah utama" | Satu kalimat masalah: "bola besar kehabisan *hardenability*, bola HCCI kehabisan ketangguhan" |

**Ketepatan Teknis & Logika Engineering (20%)**: prinsip ilmiah, metode, dan alur masalah → analisis → solusi.

| Case | Skor | Bukti | Risiko | Aksi |
|---|---|---|---|---|
| 01 | 3/**4**/5 → 16,0 | Sirkuit rougher sentrifugal + cleaner meja + magnetik, dengan angka literatur (Burat & Özer 2018: 73,9% Cu, recovery >92%) | Recovery dan kadar diekstrapolasi dari umpan 12% Cu, padahal umpan REMIND 6,3%; solder ikut ke konsentrat | Tampilkan dua titik operasi (recovery tinggi vs kadar tinggi) + aritmetika blend 85% |
| 02 | 3/**4,5**/5 → 18,0 | Rute S0–S3 dengan peta pengotor 11 unsur; data distilasi vakum (Kong 2012) dan elektrorefining (Yang 2025); neraca massa tertutup 7.500 kg | Neraca 4 tahap rawan salah hitung; kondisi elektrolit sulfat belum terverifikasi | Lampirkan neraca per tahap; sebut sumber kondisi operasi |
| 03 | 2,5/**4**/5 → 16,0 | Dual-grade dengan DI/Ms/CE terhitung; *timed quench* untuk tegangan tekan permukaan (Camurri 2008, Kobasko) | Faktor DI masih aproksimasi (ASTM A255 Tabel 6 belum dicek); target 38–45 g/t tanpa data semen | Verifikasi DI ke tabel resmi sebelum menulis angka |

**Inovasi & Orisinalitas (15%)**: kebaruan dan nilai tambah dibanding metode yang ada.

| Case | Skor | Pembeda yang tersedia | Mengapa tidak lebih tinggi |
|---|---|---|---|
| 01 | 2/**3**/4 → 9,0 | Desain dua titik operasi yang terkait aritmetika blend; K3 *by design* (proses basah menghapus debu Pb); *twin* neraca + TEA Monte Carlo | Teknologi gravitasi halus sudah mapan, dan banyak tim akan sampai ke "Falcon + meja goyang". Notula memang menghargai metode lama yang efektif, tetapi skor 5 butuh pembeda nyata |
| 02 | 3/**4**/5 → 12,0 | Frontier kemurnian–skala (L0–L3) dengan ambang p₀; desain hemat Sn di tahap Cu; konsep hub/toll-refining | Rute distilasi + elektrorefining sendiri sudah dipakai industri |
| 03 | 3/**4**/4,5 → 12,0 | "DI berlebih untuk quench lunak"; quench terinterupsi yang dikalibrasi bola-termokopel; closed-loop *grade-to-grade* | Dual-grade dan quench terkendali adalah praktik produsen besar (Molycop) |

**Data, Referensi & Asumsi (10%)**: validitas data, dasar ilmiah, dan transparansi asumsi.

| Case | Skor | Alasan |
|---|---|---|
| 01 | 3,5/**4,5**/5 → 9,0 | Assay *fine resin* adalah acuan kuat; neraca tabel menutup; rekonsiliasi sangat menonjol. Kelemahan: CAPEX dan *payable* konsentrat tidak ada di literatur |
| 02 | 3/**4**/5 → 8,0 | Data komposisi jelas, tetapi p₀, CAPEX skala kecil, dan energi distilasi vakum adalah asumsi. Semua bisa ditabelkan terpisah, dan brief memang meminta "tabel asumsi terpisah" |
| 03 | 2/**3**/4 → 6,0 | Banyak angka tanpa sumber primer: g/t baja vs HCCI di semen, kWh vs kebulatan, EF tempa + HT, standar YB/T 091 |

**Kelayakan & Implementasi (15%)**: teknis, sumber daya, safety, operasional, dan ekonomi.

| Case | Skor | Alasan |
|---|---|---|
| 01 | 3,5/**4,5**/5 → 13,5 | Skala kecil (0,13–0,26 t/jam); payback ~2–4 tahun pada CAPEX US$0,5–1 juta; hierarki kontrol Pb dan regulasi B3 lengkap |
| 02 | 3/**4**/5 → 12,0 | Jawaban tegas RM4: L2 optimum pada 7,5 t/bulan, L3 baru unggul di atas ~19 t/bulan. Tetapi seluruh kesimpulan bergantung pada p₀: bila REMIND sudah menerima ≥~77%, tidak ada level yang layak |
| 03 | 2/**3**/4 → 9,0 | Penjualan ~1.250–2.500 t/tahun diperlukan untuk mengembalikan CAPEX US$2,5 juta, sedangkan pasar media semen domestik hanya ~2.600–5.400 t/tahun dan sudah ada Molycop serta Elecmetal. Juri praktisi KS akan langsung melihat celah ini |

**Keberlanjutan & Kesesuaian Tema (10%)**: emisi, efisiensi, recovery, dan sirkularitas.

| Case | Skor | Alasan | Aksi untuk +1 |
|---|---|---|---|
| 01 | 2,5/**3,5**/4,5 → 7,0 | Recovery dan *e-waste* kuat; NMF dan K3 Pb ada | Tambah emisi Cu primer terhindar (EF ICA) + sebut cakupan ST1 "optimalisasi proses" |
| 02 | 2,5/**3,5**/4,5 → 7,0 | Recovery Sn dan sirkularitas kuat; energi kecil | Pakai 2.559 vs 6.632 kg CO₂e/t Sn; ST1 "elektrifikasi"; tunjukkan bahwa tiap level menambah aliran B3 |
| 03 | 3,5/**4,5**/5 → 9,0 | Menyentuh ST1 dan ST2 secara langsung; kalkulator CO₂ diminta brief | Sajikan pita sensitivitas EF (0,68 / 1,43 / 2,0) agar klaim tidak dianggap berlebihan |

**Koherensi Argumentasi (5%)**: konsistensi masalah, metode, solusi, dan kesimpulan.

| Case | Skor | Alasan |
|---|---|---|
| 01 | 4/**4,5**/5 → 4,5 | Satu aliran, satu tuas, satu sirkuit, sehingga alurnya lurus |
| 02 | 3,5/**4,5**/5 → 4,5 | Rute bertahap membentuk alur alami: masalah → mekanisme → rute → neraca → NPV |
| 03 | 2/**3**/4 → 3,0 | Empat paket kerja berisiko terbaca sebagai empat mini-laporan |

### 3.3 Rekap poin realistis (bobot PPT)

| Komponen | Bobot | Case 01 | Case 02 | Case 03 |
|---|---|---|---|---|
| Format & sistematika | 4 | 3,2 | 3,2 | 2,4 |
| Bahasa & terminologi | 3 | 2,4 | 2,4 | 2,4 |
| Keterbacaan | 3 | 2,4 | 2,4 | 1,8 |
| Identifikasi masalah | 15 | 12,0 | 13,5 | 12,0 |
| Ketepatan teknis | 20 | 16,0 | 18,0 | 16,0 |
| Inovasi | 15 | 9,0 | 12,0 | 12,0 |
| Data & asumsi | 10 | 9,0 | 8,0 | 6,0 |
| Kelayakan | 15 | 13,5 | 12,0 | 9,0 |
| Keberlanjutan | 10 | 7,0 | 7,0 | 9,0 |
| Koherensi | 5 | 4,5 | 4,5 | 3,0 |
| **Total** | **100** | **79,0** | **83,0** | **73,6** |

---

## 4. Simulasi perbaikan: komponen mana yang paling murah dinaikkan

Δ poin dihitung bila skor realistis komponen itu naik +1 (atau ke 5 bila sudah 4,5).

| Case | Aksi | Komponen | Δ poin | Usaha |
|---|---|---|---|---|
| 01 | Emisi Cu primer terhindar (EF ICA) + cakupan ST1 | Keberlanjutan | +2,0 | rendah (1 paragraf + 1 sitasi) |
| 01 | Titik operasi "serbuk EW 99% menaikkan blend ke 86,4%" sebagai pembeda | Inovasi | +3,0 | sedang |
| 01 | Dua titik operasi grade–recovery dengan rentang literatur | Teknis | +4,0 | sedang |
| 02 | Emisi Sn terhindar (2.559 vs 6.632) + ST1 elektrifikasi | Keberlanjutan | +2,0 | rendah |
| 02 | Tabel ambang p₀ + hub/toll-refining yang memindahkan kesimpulan skala | Kelayakan | +3,0 | sedang |
| 02 | Tabel asumsi terpisah di lampiran (diminta brief) | Data | +2,0 | rendah |
| 03 | Pangkas cakupan: PK1–PK2 di badan, PK3–PK4 dalam tabel ringkas | Format, Keterbacaan, Koherensi | +0,8 + 0,6 + 1,0 | sedang |
| 03 | Strategi pasar realistis (ekspor/tambang, atau bar premium untuk pembuat bola lain) | Kelayakan | +3,0 | sedang |
| 03 | Verifikasi DI ke ASTM A255 + sitasi primer untuk g/t | Data, Teknis | +2,0 + 2,0 | tinggi (akses standar) |

Skor realistis ditambah Δ aksi di atas menjadi kira-kira **~88 (Case 01: 79 + 9)**, **~90 (Case 02: 83 + 7)**, dan **~83 (Case 03: 73,6 + 9,4)**. Ini hitungan deterministik, bukan iterasi Monte Carlo baru. Urutannya tetap sama, tetapi selisih Case 01 vs Case 02 menyempit menjadi ~2 poin.

---

## 5. Kesimpulan simulasi

1. **Urutan potensi skor: Case 02 > Case 01 > Case 03.** Urutan ini stabil di kedua versi bobot. Selisih Case 02 vs Case 01 hanya ~2 poin di median, dan peluang Case 01 lebih tinggi ~31%, jadi keduanya sama-sama pilihan kuat. Case 03 tertinggal ~7–9 poin, terutama di Kelayakan, Data, dan Format.
2. **Pilihan bergantung pada profil tim**, bukan hanya skor. Case 02 cocok untuk tim dengan bekal termodinamika dan metalurgi ekstraksi. Case 01 cocok untuk tim pengolahan mineral, teknik kimia, atau lingkungan, dengan risiko terendah (rentang P10–P90 paling sempit, 7,6 poin). Case 03 hanya layak bila ada anggota kuat di metalurgi fisik dan tim siap memangkas cakupan.
3. **Keberlanjutan & Kesesuaian Tema adalah titik buta Case 01 dan 02**, dan sekaligus perbaikan termurah (+2 poin dengan satu paragraf emisi terhindar dan satu cakupan Subtema 1).
4. **Konteks kelulusan.** Babak penyisihan meloloskan 40 tim (PPT) atau 20 tim (guidebook) dari ±266 tim terdaftar, yaitu kira-kira 8–15% teratas. Skor absolut di sini tidak bisa dibandingkan dengan ambang juri. Yang bermakna hanya posisi relatif antar-case dan komponen mana yang menyumbang poin hilang.

## 6. Keterbatasan

- Skor komponen adalah penilaian subjektif tim riset dan belum dikalibrasi dengan EA pemenang tahun sebelumnya.
- Komponen dianggap independen. Pada kenyataannya kualitas tim berkorelasi di semua komponen, sehingga rentang nyata lebih lebar daripada P10–P90 di atas.
- Peluang penalti (5/8/25%) adalah asumsi.
- Faktor emisi Cu primer belum diekstrak dari dokumen ICA. Angka emisi terhindar Sn memakai basis yang tidak identik (Aurubis 2024 vs rata-rata ITA 2020).
- Untuk mengubah skor, edit kamus `SKOR` di [simulasi_skor.py](simulasi_skor.py) lalu jalankan ulang.
