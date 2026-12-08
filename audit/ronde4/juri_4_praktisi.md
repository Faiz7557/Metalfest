# Audit Ronde 4, Juri 4: Praktisi Industri (pihak REMIND)

Naskah: `paper/output/Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb Board TV Kapan Membangun dan sampai Kemurnian Berapa_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf` (34 hlm; commit 7e15cd2). Sumber: `paper/script/content.py`, `EA/lampiran/Lampiran_K_K3_lingkungan.md`, `EA/lampiran/Lampiran_L_peta_jalan.md`, `model/case02_model.py`, `model/angka_naskah.json`. Cakupan sempit: status temuan lama dan cacat baru dari perbaikan H0–H4.

Uji model dijalankan pada salinan `model` di folder sementara. File proyek tidak saya ubah, kecuali laporan ini.

Label bukti: TERVERIFIKASI (model / naskah / sumber) atau DUGAAN.

---

## 1. Ringkasan

Tim memperbaiki inti yang saya serang di ronde 3:
- G0 dan G1 kini satu uji gabungan NPV ≥ 0.
- Tabel A Gambar 3 benar. Saya memasukkan ke-29 titiknya ke model. Semua memberi NPV L1 antara −1,5 dan +1,5 ribu US$ pada 4,4 t.
- Monte Carlo kini bersyarat pada p0 dari faktur. Abstrak memimpin dengan median −0,05 juta, bukan modus 0,24 juta.
- Fase 0 kini berisi langkah 0a–0e dengan biaya dan durasi berlabel asumsi.
- Jalur AMDAL kini sama di K.1, K.6, L.1, Gambar L.1, dan L.3.

Cacat yang tersisa ada di urutan dan alat Fase 0, bukan di logika gerbang:
- AMDAL dimulai di bulan 0, sebelum G0. Biayanya tidak dihitung dan hilang bila G0 gagal (P4-01).
- Uji pemisah dross di langkah 0a tidak punya alat. Rujukan [5] adalah paten, bukan mesin yang bisa disewa (P4-02).

| Tingkat | Temuan baru ronde 4 | Sisa temuan lama |
|---|---|---|
| FATAL | 0 | 0 |
| BESAR | 0 | 0 |
| SEDANG | 2 (P4-01, P4-02) | 0 |
| KECIL | 3 (P4-03, P4-04, P4-05) | 4 (P2-07, P2-11, P2-12, P3-11; P3-03 dan P3-05 pindah ke P4-01 sampai P4-03) |

Status: ronde 3 (12 temuan): **SELESAI 9, SEBAGIAN 3, MASIH ADA 0.** Sisa ronde 2 (9 temuan): **SELESAI 6, SEBAGIAN 2, MASIH ADA 1.**

---

## 2. Status temuan ronde 3 dan sisa ronde 2

| ID | Inti temuan | Status | Bukti |
|---|---|---|---|
| P3-01 | Ambang G0/G1 digabung dengan "dan" meloloskan L1 rugi | SELESAI | Hlm. 3 dan L.1: "satu uji gabungan"; contoh −0,22 juta ditulis sebagai larangan. Tabel A Gambar 3: 29 titik memberi NPV L1 −1,5 sampai +1,5 ribu (TERVERIFIKASI model, `tea` dengan p0, `s1_pulih_a`, `d_pay_L1` dari tabel). Tabel B: 10,75/6,95/4,21/2,80 poin cocok dengan 10,8/7,0/4,2/2,8. |
| P3-02 | Pesan "rata-rata NPV negatif" berasal dari p0 | SELESAI | Hlm. 4: "Monte Carlo memakai p0 = 55% dari faktur"; L0 7%, rata-rata L2 0,34 juta (7,5 t); NPV L1 43% positif, median −0,05 juta (4,4 t). Cocok dengan hitungan saya di ronde 3 (`angka_naskah.json`: `mc_l0` 7%, `mc_real_med_l1` −0,05). |
| P3-03 | Fase 0 tidak bisa dijalankan | SEBAGIAN | L.2 kini memuat 0a–0e: peleburan uji 50–100 kg, uji distilasi contoh, kuotasi dengan status B3, faktur, penawaran vendor. Biaya Rp58–131 juta dan durasi diberi label asumsi tim. Sisa: lab tanpa nama, alat uji pemisah tidak ada (P4-02), durasi saling bertentangan (P4-03), AMDAL di luar hitungan biaya (P4-01). |
| P3-04 | "Selisih hampir tidak bergantung p0" salah | SELESAI | G.1: "tiap kenaikan p0 1 poin menuntut payable paduan naik 1,28 poin pada pemulihan 80% dan 1,45 poin pada 40%". Tabel A memakai p0 sebagai baris. G.1 memberi ekuivalen US$0,194/kg per poin. |
| P3-05 | Jalur izin tidak konsisten; izin S2; biaya AMDAL | SEBAGIAN | Konsisten: AMDAL satu amplop L1–L2 (dan L3), G0 bulan 12, UKL-UPL jalur cepat bulan 3, di K.1, K.6, L.1, Gambar L.1, dan L.3. Izin S2 masuk amplop Fase 0. Sisa: biaya AMDAL tetap di luar model dan dikeluarkan sebelum G0 (P4-01). |
| P3-06 | Batas 1.200 °C dari tungku lab vendor lain | SELESAI | Hlm. 3: "berasal dari listing tungku lab lain [16] (asumsi konservatif)". G1 memakai tekanan dan suhu jaminan vendor (L.1, langkah 0e). |
| P3-07 | Harga dross tidak ada di Fase 0 dan G0 | SELESAI | 0c meminta penawaran pemanfaat B3 (bayar atau tagih). G0 memuat harga dross. EVPPI urutan 3 (US$12 ribu @4,4 t). G.1 memberi tabel A versi dross B3 (79,9% pada p0 55%, pemulihan 80%). |
| P3-08 | 4,4 t disebut batas atas | SELESAI | Hlm. 3: "laju historis ... bila semuanya board TV"; target 6.000 t setara ~8,9 t "ke atas". Label "skala realistis" sudah hilang. |
| P3-09 | Judul menjual dross, tanpa kalimat kontribusi | SELESAI | Judul baru menonjolkan aturan keputusan. Hlm. 1: "pemulihan dross sudah dipraktikkan industri [3], [4], [5]; kajian ini menyumbang aturan bergerbang per skala". Kata "(kebaruan)" sudah hilang dari Lampiran F. |
| P3-10 | 27,5 Pa untuk semua skala; jalur ≥77 t; dua skala dalam satu kalimat | SELESAI | Tabel B memberi G1 dan Ag per skala. Jalur "≥77 t atau" diganti ambang Ag per skala. Abstrak memakai 4,4 t untuk L1 dan L2. |
| P3-11 | Dua perintah bertentangan untuk p0 64,4–65,4% @7,5 t | SEBAGIAN | L.1 kini punya "jalur paket" L1+L2. Gambar 3 belum memuatnya: G0 "tidak" langsung ke L0 (P4-05). |
| P3-12 | Status B3 produk tidak dikaitkan dengan pembeli | SELESAI | Hlm. 3, K.1, dan langkah 0c: "bila produk tetap berstatus limbah B3, hanya pemegang izin yang boleh membeli". |
| P2-01 | Payable L1 85% vs lapak 53–55% | SELESAI | Abstrak memimpin dengan median; G0 memakai kuotasi nyata lewat tabel A. |
| P2-02 | 4,4 t mengandaikan semua e-waste board TV | SELESAI | Lihat P3-08. |
| P2-03 | Pohon keputusan satu ambang | SELESAI | Gambar 3 punya jalan keluar L0, tabel A dan tabel B per skala, serta cabang Ag. |
| P2-04 | Kebaruan dross sudah dipatenkan | SELESAI | Lihat P3-09. |
| P2-07 | "Lapak" AS; pembeli tanpa nama | SEBAGIAN | Hlm. 3 kini menulis "lapak skrap AS". Hlm. 2 tetap menulis kompensasi dross "setara harga lapak dross solder [13]" tanpa "AS". Pembeli tetap tanpa nama, tetapi kini dicari lewat registri izin B3 (0c). |
| P2-09 | Pendanaan dan jendela 1–3 tahun | SELESAI | J.2 dan L.3: dana Mei 2025 untuk pemisahan fisik; L1 masuk jendela, L2–L3 kemungkinan di luar. |
| P2-11 | Kapasitas 6 t/hari dari listing yang bertentangan | MASIH ADA (KECIL) | L.4 tetap menulis "6 t/hari ... terpakai 3,0%" untuk opsi *toll refining*. Laju 100–130 kg/jam tetap tidak dicatat. Dampaknya hanya pada opsi di luar NPV. |
| P2-12 | Kriteria L3 LME; pilot dan modal kerja S3 | SEBAGIAN | Kriteria akhir kini "spesifikasi tertulis pembeli". Pilot dan modal kerja S3 diakui "belum dianggarkan" (L.3), tetapi tetap belum dihitung. |
| P2-13 | Sebaran p0 menentukan L0 37% | SELESAI | Lihat P3-02. |

---

## 3. Temuan baru

### P4-01. AMDAL dimulai di bulan 0, sebelum G0; biayanya tidak dihitung dan hilang bila G0 gagal
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Lokasi:** L.1 tabel Fase 0 ("0–12 (AMDAL ...)"); L.1 paragraf Jadwal ("Langkah data 0a–0e (~4 bulan) berjalan sejajar dengan penyusunan AMDAL"); L.2 ("Biaya itu tetap dikeluarkan bila REMIND membangun pada jalur mana pun, sehingga tidak dihitung sebagai biaya data"); K.6 butir 2.
- **Bukti:**
  - Pada 4,4 t, NPV L1 hanya 43% berpeluang positif, dan peluang L0 38% (hlm. 4; `mc_real_l0`). TERVERIFIKASI (naskah, JSON).
  - AMDAL disusun sejajar dengan pengambilan data. Jadi REMIND membayar konsultan AMDAL sebelum tahu apakah akan membangun.
  - Alasan "tetap dikeluarkan bila membangun" hanya benar bila REMIND jadi membangun. Bila G0 gagal, biaya itu hangus.
  - Perbandingan "biaya Fase 0 US$3–7 ribu jauh di bawah nilai data US$89 ribu" mengabaikan uang terbesar Fase 0. Biaya dokumen AMDAL industri kecil biasanya ratusan juta rupiah (DUGAAN, tanpa sumber yang bisa dikutip).
  - Lingkup AMDAL (kapasitas, level L1–L3) juga bergantung pada skala dan level. Data itu baru datang dari 0d dan G0.
- **Akibat bagi REMIND:** uang dibelanjakan sebelum gerbang yang justru dibuat untuk melindunginya. Pada skala historis, peluangnya kira-kira dua banding lima uang itu hangus.
- **Saran konkret:**
  - Pecah Fase 0 menjadi 0-data (0a–0e, bulan 0–5) dan 0-izin.
  - Pasang pra-gerbang G0a: uji gabungan dengan data 0a–0e. Konsultan AMDAL dikontrak hanya bila G0a lolos.
  - Jadwal dasar bergeser ~5 bulan. Tulis pergeseran ini, atau tulis terang bahwa tim menerima risiko biaya AMDAL hangus sebesar X.
  - Bila penawaran 0e memberi biaya AMDAL, masukkan ke CAPEX tahun 0 dan tunjukkan pergeserannya pada tabel A.
  - Periksa juga apakah L1 sendiri (tanpa kondensat Pb) bisa lewat UKL-UPL. Dengan begitu L1 tidak menunggu AMDAL untuk S2 (DUGAAN, perlu penapisan).

### P4-02. Uji pemisah dross di langkah 0a tidak punya alat; [5] adalah paten, bukan mesin yang bisa diuji
- **Tingkat:** SEDANG. **Jenis:** TIDAK JELAS.
- **Lokasi:** L.2 langkah 0a (keluaran "data lelehan terbawa dan pemulihan pemisah"); Lampiran A `capex_pulih_a` ("harga mesin belum terverifikasi ke penawaran"); pustaka [5] (U.S. Patent 6 666 370 B2).
- **Bukti:**
  - Pemulihan adalah sumbu tabel A. Pada p0 55%, payable minimum turun dari 85,7% (pemulihan 40%) ke 76,8% (80%), yaitu 9 poin. TERVERIFIKASI (naskah dan model).
  - Langkah 0a menghasilkan bubur dross, tetapi tidak menyebut alat yang memisahkan lelehan darinya. Tidak ada alat pres panas, sentrifugal, atau mesin vendor yang disebut.
  - [5] adalah paten tahun 2003, bukan katalog vendor. Penawaran mesin baru diminta di 0e, setelah 0a.
  - Biaya 0a (Rp20–40 juta) tidak mencakup sewa atau kirim dross ke pemilik mesin. Bila mesinnya di luar negeri, masalah ekspor contoh B3 yang tim tulis untuk 0b juga berlaku di sini (DUGAAN).
  - Pemulihan dari 30-an kg dross lab belum tentu sama dengan mesin skala penuh. EVPPI urutan 4 sendiri menulis "0a, lalu operasi L1".
- **Akibat bagi REMIND:** angka paling sensitif kedua di tabel A bisa diisi dengan perkiraan, bukan ukuran. Manajer akan membaca baris 80% tanpa dasar.
- **Saran konkret:** sebut alat uji 0a, misalnya pres panas atau sentrifugal skala lab pada 250–300 °C. Atau jadikan "uji dross di vendor mesin pemisah" langkah tersendiri di 0e, dengan biaya dan lokasi. Di tabel A, sarankan manajer memakai baris pemulihan satu tingkat di bawah hasil lab sampai ada data operasi L1.

### P4-03. Durasi Fase 0 saling bertentangan, dan jalur cepat UKL-UPL (G0 bulan 3) mendahului datanya sendiri
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Lokasi:** L.2 tabel (0b "2–3 bulan, sejajar dengan 0c"; 0c "1–2 bulan setelah 0a/0b"); L.1 ("~4 bulan"; "jalur cepat UKL-UPL 0–3"); K.6 ("G0 maju ke bulan 3").
- **Bukti:** 0b memakai contoh paduan dari 0a. Jadi rantai 0a → 0b → 0c memakan 1–2 + 2–3 + 1–2 = 4–7 bulan, bukan ~4 bulan. 0b tidak bisa sejajar dengan 0c bila 0c menunggu 0b. Pada jalur UKL-UPL, G0 di bulan 3 jatuh sebelum kuotasi paduan dan crude tin ada. L1 juga hanya punya 3 bulan data (bulan 15–18) sebelum G1, dengan anggapan SLO terbit seketika. TERVERIFIKASI (naskah).
- **Akibat bagi REMIND:** jalur cepat tidak bisa dipakai seperti tertulis. Jadwal G1 bisa mundur bila SLO butuh uji emisi setelah *commissioning*.
- **Saran konkret:** tulis jalur kritis 0a → 0b → 0c = 4–7 bulan. Untuk UKL-UPL, G0 paling cepat bulan 5–7. Tambahkan 1–2 bulan untuk SLO sebelum jam data L1 mulai dihitung (DUGAAN durasi).

### P4-04. Kuotasi crude tin dari tungku lab sewaan bisa lebih tinggi daripada mutu tungku industri; catatan "naik ≤0,5 poin pada 30 Pa" tidak memuat potongan Pb
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Lokasi:** Gambar 3 tabel B ("G1 pada tungku 1,2 Pa; naik ≤0,5 poin pada 30 Pa"); L.2 langkah 0b ("tungku vakum lab sewaan").
- **Bukti (model):** pada 30 Pa dengan batas 1.200 °C, crude tin membawa Pb 1,67% (vs 1,0%). Payable crude tin turun 0,67 poin (93% → 92,3%). Selisih net minimum naik 0,52–0,54 poin, sedikit di atas "≤0,5". Jadi selisih kotor yang dibutuhkan naik ~1,2 poin pada 7,5 t. Akibatnya L1 unggul pada 30 Pa (Lampiran J: 0,61 vs 0,614 juta). TERVERIFIKASI (model, `s2_kondisi`, `selisih_l2_min`).
- **Akibat bagi REMIND:** tungku lab [16] bekerja pada 5–10 Pa. Contoh dari sana lebih bersih daripada produk unit industri 10–30 Pa [25]. Kuotasinya bisa meloloskan G1 untuk L2 yang kalah tipis dari L1. Kerugiannya kecil (~US$7 ribu pada 7,5 t), karena L1 dan L2 memang hampir seri.
- **Saran konkret:** di 0b, tulis bahwa distilasi uji dijalankan pada tekanan dan suhu yang dijamin vendor di 0e. Di tabel B, tulis bahwa angkanya adalah selisih net kuotasi setelah potongan Pb.

### P4-05. Detail konsistensi: Gambar 3 tanpa jalur paket, abstrak tanpa "dross dijual", AMDAL pasti vs kemungkinan
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Bukti (naskah):**
  - Gambar 3: G0 "tidak" langsung ke L0. L.1 punya jalur paket L1+L2 untuk p0 64,4–65,4% pada 7,5 t. Manajer yang hanya membaca naskah utama akan berhenti di L0.
  - Abstrak: "paduan dibayar ≥76,8% nilai Sn" berlaku untuk dross dijual. Bila dross ditagih pemanfaat B3, angkanya 79,9% (G.1).
  - Hlm. 4: "memerlukan perubahan Persetujuan Lingkungan melalui AMDAL" ditulis pasti. K.6 menulis "kemungkinan besar tergolong peleburan timah hitam".
  - Target REMIND "6.000 t pada akhir 2025" kini sudah lewat setahun. Naskah tidak menyebut apakah target itu tercapai.
- **Saran:** tambahkan panah "tidak, tetapi NPV L2 ≥ 0 → paket L1+L2" di Gambar 3. Tambahkan "dross dijual" di kurung abstrak. Samakan kata "kemungkinan besar" di hlm. 4. Jadikan laju aktual 2026 satu butir di 0d.

---

## 4. Sudah diperiksa, kokoh

- **Tabel A Gambar 3 (4,4 t, dross dijual).** Ke-29 titik memberi NPV L1 −1,5 sampai +1,5 ribu US$. Uji yang dianjurkan koordinator lolos.
- **Tabel B Gambar 3.** G1 per skala 10,75/6,95/4,21/2,80 poin cocok dengan model. Ambang Ag 0,105% pada 7,5 t cocok dengan G.1. Bila pemulihan L1 hanya 43%, G1 di 4,4 t naik ke ~11,7 poin. Kenaikannya kecil, dan G1 memang dinilai dengan data operasi L1.
- **Contoh "di ambang masing-masing" −0,22 juta** (hlm. 3, L.1, G.1) cocok dengan model (−218 ribu).
- **Monte Carlo bersyarat p0** cocok dengan angka yang saya hitung di ronde 3 (L0 7%, rata-rata L2 +0,34/0,35 juta, median L1 4,4 t −0,05 juta).
- **Jalur AMDAL** konsisten di K.1, K.6, L.1, Gambar L.1 (G0 bulan 12, G1 18, G2 30), dan L.3 (L1 ~April 2028 masuk jendela pendanaan; L2–L3 di luar).
- **Status produk B3 dan pembeli** dikaitkan di hlm. 3, K.1, dan 0c. Arah ini benar menurut praktik dagang.
- **Skala.** "Laju historis" dan proyeksi ke atas (~8,9 t) ditulis berdampingan. Kalimat "pertumbuhan dapat meloloskan G1" tepat.
- **Judul dan kalimat kontribusi.** Keduanya jujur dan sesuai isi. Pemulihan dross diakui sebagai praktik industri.
- **Biaya langkah data 0a–0d** Rp58–131 juta = US$3–7 ribu pada kurs Rp18.275. Aritmetikanya benar.
- **NPV pada saat konstruksi** dan faktor tunda 0,89 dilaporkan terpisah. NPV L1 4,4 t dilihat dari bulan 0 ≈ US$0,22 juta.

---

## 5. Tidak diperiksa

- Sumber web tidak dibuka ulang di ronde ini. Klaim [15] dan [16] sudah saya verifikasi di ronde 3, dan teks terkait kini mengikuti temuan itu.
- Biaya dan durasi resmi AMDAL, UKL-UPL, Persetujuan Teknis, dan SLO.
- Ketersediaan lab domestik yang mampu melebur 50–100 kg solder B3, serta syarat manifes untuk mengirim contoh B3 ke lab dalam negeri.
- Monte Carlo tidak dijalankan ulang penuh. Angka MC dicocokkan dengan `angka_naskah.json` dan hitungan ronde 3.
- Butir ronde 1 (Fe, Al, Zn; ambang dalam rupiah; orang dan rincian CAPEX) di luar cakupan. G.1 kini memberi ekuivalen US$/kg, jadi P-15 sebagian tertutup.

---

## 6. Skor

| Kriteria | Bobot | Ronde 1 | Ronde 2 | Ronde 3 | Ronde 4 | Alasan singkat |
|---|---|---|---|---|---|---|
| Identifikasi masalah dan relevansi | 15% | 72 | 77 | 79 | **81** | p0 dibaca dari faktur. Skala ditulis dua arah. Status B3 produk dikaitkan dengan pembeli. Pembeli tetap tanpa nama. |
| Inovasi dan orisinalitas | 15% | 62 | 64 | 66 | **70** | Aturan bergerbang kini benar secara logis, diklaim, dan menjadi judul. Gerbang bertahap sendiri adalah praktik umum, jadi nilainya tidak lebih tinggi. |
| Kelayakan dan implementasi | 15% | 58 | 63 | 64 | **71** | Gerbang bisa dipakai manajer, dan tabel A terbukti. Fase 0 kini punya langkah, biaya, dan durasi. Tertahan oleh AMDAL sebelum G0 (P4-01), alat uji pemisah (P4-02), dan durasi (P4-03). |
| Koherensi argumentasi | 5% | 68 | 74 | 72 | **77** | AMDAL konsisten di lima tempat. Angka utama dapat direproduksi. Sisa: Gambar 3 tanpa jalur paket, durasi 0b/0c. |

Skor tertimbang (dari 50): (81 × 15 + 70 × 15 + 71 × 15 + 77 × 5) / 50 = **74,3** (ronde 3: 69,9; ronde 2: 69,6; ronde 1: ~64,3).

---

## 7. Tiga pertanyaan paling mematikan

1. **"Anda mengontrak AMDAL di bulan 0, sebelum tahu L1 layak. Pada laju historis kami, peluang tidak membangun 38%. Berapa biaya AMDAL, dan mengapa tidak dihitung sebagai biaya Fase 0?"** (P4-01)
2. **"Pemulihan pemisah menggeser payable minimum 9 poin di tabel A. Di langkah 0a, alat apa yang mengukurnya? Rujukan Anda paten, bukan mesin yang bisa kami sewa."** (P4-02)
3. **"Jalur cepat Anda menaruh G0 di bulan 3, padahal rantai 0a → 0b → 0c butuh 4–7 bulan. Dan contoh crude tin dari tungku lab 5 Pa, apakah kuotasinya berlaku untuk tungku industri 30 Pa?"** (P4-03, P4-04)
