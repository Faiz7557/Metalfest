# Audit Ronde 2, Juri 2: Tekno-Ekonomi (Case 02, EA "Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross")

Peran: juri analis investasi industri proses. Kriteria yang dinilai: Kelayakan dan implementasi (15%), Data, referensi, dan asumsi (10%), Koherensi argumentasi (5%).

**Bahan yang diperiksa.** PDF final `paper/output/Pemurnian Bertahap ... .pdf` (27 halaman; isi hlm. 1–4, pustaka hlm. 5–7, lampiran hlm. 8–27) dibaca penuh lewat pymupdf, dan hlm. 3 serta Gambar 3 dan 4 dilihat sebagai gambar. `paper/script/content.py` dibaca penuh. `model/case02_model.py` dibaca penuh (1.311 baris). `model/angka_naskah.json`, `EA/lampiran/Lampiran_L_peta_jalan.md`, bagian `model/gambar.py` yang membuat pohon keputusan dan peta jalan, `research_notes/.../riset_p0_dross_tonase.md`, `capex_opex_peralatan.md`, dan bagian Case 02 dari case brief juga dibaca.

**Cara uji.** Model disalin ke `C:\Users\LENOVO\AppData\Local\Temp\claude\s\683077359792\scratchpad\j2r2\model_copy\`. Skrip uji `a1.py`–`a7.py` ada di folder `j2r2` yang sama. Self-check model (`cek()`) lolos. Tidak ada file proyek yang diubah selain laporan ini.

**Status bukti.** **TV-S** = terverifikasi dari sumber atau dokumen tim. **TV-M** = terverifikasi dengan menjalankan model atau menghitung ulang. **D** = dugaan atau penalaran juri.

---

## 1. Ringkasan

Naskah ini jauh lebih baik dari naskah ronde 1. CAPEX kini ikut skala, payable per level diacak bebas, ada masa naik produksi, ada skenario dross B3, skala realistis REMIND dihitung, p0 bersumber, ada baris ΔNPV antarlevel, dan peta jalan bergerbang. Semua angka di abstrak, Tabel 2–3, Gambar 2–4, dan Lampiran F–I cocok dengan model dan JSON (dicek satu per satu).

Masalahnya kini lebih dalam. Tiga hal utama bertumpu pada data yang dibantah sumber tim sendiri atau oleh analisis ketidakpastian tim sendiri:
1. Payable L1 85% bertentangan dengan sumber p0 [14]. Sumber yang sama menilai solder Sn-Pb bersih kelas 40–49% Sn, yaitu produk L1, sekitar 53% nilai Sn (E2-01).
2. Kebaruan, yaitu pemisah dross dengan pemulihan 80%, menyumbang sekitar 70% NPV L2, tetapi tidak diuji di Monte Carlo maupun tornado (E2-02).
3. Rekomendasi "L2 optimum pada 7,5 t" tidak bertahan di Monte Carlo tim sendiri. Di sana L1 punya rata-rata NPV lebih tinggi dan lebih sering terpilih (E2-03).

**Temuan baru:**

| Tingkat | Jumlah | ID |
|---|---|---|
| FATAL | 0 | – |
| BESAR | 3 | E2-01, E2-02, E2-03 |
| SEDANG | 6 | E2-04 … E2-09 |
| KECIL | 5 | E2-10 … E2-14 |

**Temuan ronde 1 (22):** SELESAI 10, SEBAGIAN 9, MASIH ADA 3, TIDAK RELEVAN LAGI 0.

---

## 2. Status temuan ronde 1

| ID | Inti temuan ronde 1 | Status | Bukti singkat |
|---|---|---|---|
| E-01 | CAPEX dan OPEX beku terhadap skala | **SELESAI** | `capex_level()` memakai six-tenths untuk S0–S1 dan S3, dengan tungku S2 tetap (`case02_model.py:178-186`). Operator ikut skala^0,25. Rentang eksponen 0,5–0,7 dilaporkan (Lampiran G.2, hlm. 16). |
| E-02 | Keunggulan L2 bergantung pada selisih payable; MC tidak mengujinya | **SELESAI** | `d_pay_L1/L2/L3` diacak bebas (`:504-506`). Tabel selisih impas ada (hlm. 16). G1 mensyaratkan kuotasi tertulis (Lampiran L baris 10). Catatan: margin kini tinggal 1,0 poin (impas 7,0 terhadap asumsi 8,0). |
| E-03 | p0 tanpa sitasi, sebaran dipotong di ambang | **SELESAI** | p0 disitasi ke [14] (hlm. 3). Rentang MC 0,40–0,90 (`:502`). Ambang ada di abstrak. Masalah baru di E2-01. |
| E-04 | Tidak ada fungsi harga terhadap kemurnian | **SEBAGIAN** | `pen_pb` 1 poin per 1% Pb di atas 1%, hanya untuk L2 (`:134`, `:365-368`), berstatus "asumsi tanpa kuotasi". Pb 3% hanya memotong 2 poin (tornado hlm. 20: NPV 0,56). |
| E-05 | Butir wajib brief hilang | **SEBAGIAN** | OPEX tetap/variabel, biaya per kg Sn, dan nama pembeli sudah ada (Tabel 3, hlm. 3). Masih hilang: pendapatan Sn dan Pb terpisah (tidak ada di mana pun), sensitivitas harga Sn di 4 halaman isi, serta titik impas skala dan harga. Lihat E2-07. |
| E-06 | "Layak" dicampur dengan "optimum" | **SELESAI** | "Ketiga level layak … L2 optimum" dan baris ΔNPV antarlevel (hlm. 3). |
| E-07 | Rentang harga Sn sempit dan datar | **MASIH ADA** | Sebaran tetap 36–49 rb (`:500`) tanpa riwayat harga. Titik balik L1/L2 kini sekitar **US$35,5 rb/t** (Sn 33 rb: L1 0,445 vs L2 0,433; TV-M), lebih dekat ke harga base daripada di ronde 1. Tidak ada kalimat sensitivitas harga di isi. |
| E-08 | Dasar CAPEX lemah, batas sensitivitas | **SEBAGIAN** | Rentang pengali 0,5–2 dan listing [28] disitasi. Belum ada rincian per komponen. L1, L3, dan pemisah dross tetap "asumsi tim". Masalah baru di E2-09. |
| E-09 | Kredit dross 40% tanpa dasar | **SELESAI** | `pay_dross_sn` 0,11, dikalibrasi ke US$2,43/kg [14]. Skenario B3 ditampilkan berdampingan (Tabel 3, Lampiran F). |
| E-10 | DCF tanpa masa bangun dan ramp-up | **SELESAI** | `ramp1` per level (`:433`). Saya menghitung ulang arus kas bulanan mengikuti jadwal Lampiran L: NPV L1/L2/L3 = 0,66/0,74/0,50 juta, sedangkan model memberi 0,61/0,67/0,35 juta. Klaim "model sedikit konservatif" benar (TV-M). Efek sampingnya ada di E2-04. |
| E-11 | Modal kerja kecil dan sama untuk L2 dan L3 | **MASIH ADA** | Modal kerja L2 = L3 = US$85.223 (hlm. 15), dinilai pada payable L0. Dampaknya kini lebih besar: tambahan 1 bulan stok pada nilai produk untuk L3 menggeser titik silang L2–L3 dari 77 ke **373 t** (TV-M). |
| E-12 | Titik silang sebagai presisi semu | **MASIH ADA** | Abstrak menulis satu angka "77 t" (hlm. 1). Rentang di Lampiran G hanya untuk eksponen CAPEX. Di bawah sebaran tim, titik silang L2–L3 bermedian **22 t** (P10–P90 6–262 t). Lihat E2-04. |
| E-13 | Peringkat EVPPI dan plafon EVPI adalah artefak prior | **SEBAGIAN** | Peringkat kini didominasi p0 (EVPPI US$218 rb), dan itu wajar. Kalimat plafon EVPI masih ada (Lampiran L baris 33). Prioritas 2 (skala) dan 5 (pemisah dross) tidak punya EVPPI karena tidak disampel. Lihat E2-14. |
| E-14 | "99% layak" dari input bebas; base di sisi baik | **SEBAGIAN** | P50 kini dilaporkan di Lampiran I (L2 0,17 vs base 0,67), tetapi tidak di isi. Input tetap saling bebas. Lihat E2-03 dan E2-11. |
| E-15 | Gerbang G1 memakai ambang 7,5 t pada skala kecil | **SELESAI** | G0 memakai ambang per skala (61,4% pada 4,4 t). Cabang toll refining dihapus dari G1 (Lampiran L baris 9–10, 28). Inkonsistensi baru di E2-06. |
| E-16 | Recovery: Cu ke Cu6Sn5 80%; dross tanpa logam terbawa | **SELESAI** | `s1_cu_ke_cu6sn5` 0,966 dari CALPHAD dan `s1_terbawa` 1,5 kg/kg (`:61-66`). Kini diimbangi pemisah dross (E2-02). |
| E-17 | Biaya listrik tanpa start-up | **SEBAGIAN** | Intensitas di isi sudah memuat start-up (2.375 kWh/t Sn). Lampiran E (hlm. 13) masih menulis "Biaya listrik total US$38,6/t umpan (L3)" tanpa start-up. Dengan start-up: **US$53,3/t** (TV-M; `:880` menjumlah `en` tanpa `kwh_mulai`). |
| E-18 | Rujukan Gambar 4c salah | **SELESAI** | Tidak ada lagi rujukan Sobol di isi. |
| E-19 | Toll refining dijual sebagai peluang | **SEBAGIAN** | Lampiran L.4 sudah berhati-hati: "belum dihitung", perlu izin B3 pihak lain. Lampiran E (hlm. 14) masih menyebut "adalah peluang … tanpa CAPEX tambahan". |
| E-20 | OPEX tidak lengkap | **SEBAGIAN** | Pengali OPEX 0,8–1,3 ada di MC. Pos asuransi, sewa, overhead, angkut/uji per lot, dan suku cadang tungku tetap tidak ada. Titik balik kini sangat tipis: tambahan OPEX khusus S2 **US$12 rb/th** sudah membuat L1 menang (TV-M). |
| E-21 | Skala dasar lebih besar dari operasi nyata | **SELESAI** | Skala realistis 4,4 t ditampilkan di abstrak, Gambar 2c, Gambar 3–4, dan kesimpulan. Masalah lanjutan di E2-08. |
| E-22 | Hal kecil (batas 0,995, judul validasi, susut, perisai pajak) | **SEBAGIAN** | Perisai pajak grup sudah dinyatakan (hlm. 15). Susut 8 th diuji di tornado. Batas `min(…, 0.995)` masih ada (`:368`) dan kini menimbulkan angka salah (E2-05). Judul "Validasi terhadap data independen" masih memuat baris "bukan uji independen", dan tidak ada validasi besaran ekonomi. |

---

## 3. Temuan baru

### E2-01. Sumber p0 sendiri menilai produk L1 jauh di bawah payable model
- **Tingkat:** BESAR (mendekati FATAL bila juri memegang sumber [14]). **Jenis:** TIDAK DIDUKUNG; inkonsistensi sumber.
- **Klaim:**
  - "Lapak skrap membayar solder Sn-Pb bersih ~53–55% nilai Sn [14]; solder REMIND lebih kotor, sehingga p0 kemungkinan di bawah ambang" (hlm. 3; `content.py:139-140`).
  - Payable L1 = 85% Sn + 60% Pb, L2 93%, L3 98%, bersumber "asumsi tim, dari biaya pengolahan konsentrat Sn ~3–4% nilai logam (belum terverifikasi ke sumber primer)" (hlm. 10; `case02_model.py:166-175, 187`).
  - "Pembelinya smelter timah sekunder domestik (paduan, crude tin) …" (hlm. 3), padahal Lampiran J menulis "Pembeli domestik: belum ada kuotasi tertulis" (hlm. 21).
- **Pertanyaan juri:** "Produk L1 Anda adalah solder Sn-Pb bersih 47,5% Sn. Sumber [14] yang Anda pakai untuk p0 menghargai solder bersih 40–49% Sn sekitar 53% nilai Sn. Mengapa paduan yang sama dibayar 85% di model Anda?"
- **Mengapa cacat:**
  1. L1 = 47,5% Sn, ~52% Pb, Cu 0,16% (Lampiran B). Itu persis kelas "40–49% Sn solder" di [14]. Catatan tim sendiri (`riset_p0_dross_tonase.md:11-16`) menghitung payable tersirat 53,5% (basis Sn) untuk kelas ini dan 52,8% untuk 50–59%.
  2. Nilai L1 di model **US$17,0/kg paduan**. Harga [14] untuk kelas yang sama **US$9,8/kg** (US$4,46/lb), dan untuk kelas 50–59% US$11,9/kg (TV-M).
  3. Model sendiri: pada p0 55%, L1 baru impas bila payable Sn L1 ≥ **73%**. Bila L1 dihargai seperti di [14] (53,5%, Pb tidak dibayar terpisah), NPV L1 = **−US$1,15 juta** (TV-M).
  4. Asimetrinya ada pada asal angka. p0 diambil dari lapak eceran AS, sedangkan payable produk diambil dari tarif pengolahan konsentrat. Bila REMIND menjual ke pembeli industri yang sama dengan pembeli produknya, p0 kemungkinan juga lebih tinggi dari harga lapak. Dalam dua penafsiran yang konsisten (keduanya lapak, atau keduanya pembeli industri), selisih payable yang menjadi sumber seluruh NPV menyusut.
  5. Catatan tim (`riset_p0_dross_tonase.md:23`) menyebut payable tersirat kelas 40–49% naik ke ~63% bila dipasangkan dengan harga LME yang lebih baru (US$34.615/t, belum diverifikasi). Angka 63% itu di atas ambang L1 skala realistis (61,4%). Kepekaan p0 terhadap tanggal acuan ini tidak diungkap di naskah.
- **Status bukti:** TV-S (catatan tim, Lampiran A dan J); TV-M (angka 2–3); D (butir 4).
- **Perbaikan yang memuaskan:** sebut terang bahwa payable produk tidak bersumber dan bertentangan dengan harga lapak untuk kelas yang sama. Ganti basis payable L1 dengan kuotasi atau pembanding industri (misalnya harga beli smelter Sn sekunder untuk paduan Sn-Pb). Tampilkan ambang payable L1 (73%) sebagai syarat G0, setara dengan p0. Lebih baik lagi, nyatakan aturan keputusan sebagai selisih "payable produk − p0", bukan p0 saja.
- **Usaha:** kecil (teks dan satu baris G0); sedang bila mencari kuotasi.

### E2-02. Kebaruan menyumbang ~70% NPV, bertumpu pada satu parameter yang tidak pernah diuji
- **Tingkat:** BESAR. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:**
  - "Kebaruannya, pemulihan lelehan yang terbawa dross menaikkan perolehan Sn ke crude tin dari 69,5% menjadi 78,5% dan NPV dari US$0,20 menjadi US$0,67 juta" (abstrak, hlm. 1).
  - "Pemisah dross (skenario a) mengembalikan 80% lelehan itu ke S1, sesuai perolehan 80–90% mesin pemisah solder-dross [6]" (hlm. 2).
  - `capex_pulih_a` US$12.500: "asumsi tim … harga mesin belum terverifikasi ke penawaran" (hlm. 9).
  - "Sebanyak 25 parameter tak pasti diuji dengan Monte Carlo" (hlm. 2).
- **Pertanyaan juri:** "70% NPV Anda datang dari mesin US$12.500 yang efisiensinya dipinjam dari paten pemisah dross wave soldering. Mengapa parameter ini tidak ada di Monte Carlo maupun tornado, dan berapa NPV bila efisiensinya 50%?"
- **Mengapa cacat:**
  1. `s1_pulih_a` dan `capex_pulih_a` tidak ada di `SEBARAN` (`:499-525`) maupun `TORNADO` (`:579-598`). Yang disampel adalah `s1_dross_pulih`, yang pada rute usulan (skenario 1) tidak dipakai sama sekali (`:232-233`). Hasilnya, baris tornado "Logam dross oksida dipulihkan 0,2 → 0,7" memberi 0,67/0,67 (hlm. 20) dan Sobol-nya 0,00. Satu dari "25 parameter" adalah parameter mati, sementara parameter kebaruan tidak diuji (TV-M).
  2. Kepekaan (TV-M, 7,5 t, p0 55%):

     | `s1_pulih_a` | Rec. Sn L2 | NPV L1 | NPV L2 | Ambang p0 L2 | Terbaik @4,4 t |
     |---|---|---|---|---|---|
     | 0,4 | 69,5% | 0,17 | 0,19 | 58,0% | L0 |
     | 0,5 | 71,7% | 0,28 | 0,31 | 59,8% | L1 (0,05) |
     | 0,6 | 74,0% | 0,39 | 0,43 | 61,7% | L1 (0,11) |
     | 0,8 (base) | 78,5% | 0,61 | 0,67 | 65,4% | L1 (0,24) |

  3. Dasar 80%: [6] adalah pemisah campuran solder–dross oksida dari mesin solder. Dross S1 adalah kristal Cu6Sn5 dengan 1,5 kg lelehan per kg padatan, dan angka 1,5 itu sendiri dianalogikan dari dross sulfida bullion Pb (Lampiran A, hlm. 8). Dua analogi ditumpuk tanpa data.
  4. Uji saya dengan sebaran wajar (`s1_pulih_a` segitiga 0,4/0,8/0,9; `capex_pulih_a` 12,5/12,5/60 rb; n = 4.000): L0 terbaik **44%** (base MC 37%), rata-rata NPV L1 −0,002 dan L2 −0,025 juta. EVPPI `s1_pulih_a` **US$56 rb**, terbesar kedua setelah p0.
  5. Uji akal sehat ekonomi: mesin US$12.500 yang menaikkan NPV US$0,47 juta adalah imbal hasil 37 kali. Bila ini berlaku untuk dross Cu-Sn, mengapa belum lazim di kilang Sn sekunder? (D)
- **Status bukti:** TV-M (1, 2, 4); TV-S (3); D (5).
- **Perbaikan:** masukkan `s1_pulih_a` (misalnya 0,4–0,9) dan `capex_pulih_a` ke Monte Carlo dan tornado, lalu hapus parameter mati. Tulis di abstrak bahwa angka 0,67 bersyarat pada pemulihan 80% yang belum diuji. Jadikan uji lab pemisah dross syarat G0 dengan ambang terhitung: pada p0 55% dan 4,4 t, L1 butuh pemulihan ≥ ~45%.
- **Usaha:** kecil (dua baris di `SEBARAN`/`TORNADO`, jalankan ulang).

### E2-03. Rekomendasi "L2 optimum pada 7,5 t" bertentangan dengan analisis ketidakpastian tim sendiri
- **Tingkat:** BESAR. **Jenis:** SALAH (koherensi keputusan).
- **Klaim:**
  - "(3) Pada 7,5 t/bulan, L2 optimum (NPV US$0,67 juta, IRR 39%)" (hlm. 4).
  - "crude tin 98,6% Sn (L2) di atasnya [6,3 t]" (abstrak).
  - "L3 baru unggul di atas 77 t/bulan" (abstrak, kesimpulan).
  - Lampiran I.1–I.2 (hlm. 19).
- **Pertanyaan juri:** "Monte Carlo Anda memilih L1 lebih sering daripada L2 pada 7,5 t, dan rata-rata NPV L1 lebih tinggi. Atas dasar apa Anda merekomendasikan L2?"
- **Mengapa cacat (semua TV-M, seed 42, 10.000 iterasi, sebaran tim):**
  1. Pada 7,5 t, rata-rata NPV L1 **0,135** dan L2 **0,117** juta. Keputusan Bayes (rata-rata tertinggi) adalah **L1**, dan EVPI tim sendiri pun dihitung relatif terhadap L1.
  2. Bahkan bila p0 dikunci dekat base (0,53–0,57; 1.492 iterasi), L1 terbaik **56%** dan L2 **36%**, dengan rata-rata 0,562 vs 0,531.
  3. Di bawah sebaran tim, titik silang L1–L2 bermedian **8,0 t** (P10–P90 4,5–16,8 t), di atas skala brief 7,5 t. Angka "6,3" berada di sekitar persentil ke-30.
  4. Titik balik L2 → L1 pada 7,5 t, tidak satu pun ditulis di naskah:

     | Besaran | Base | Titik balik |
     |---|---|---|
     | Selisih payable L2−L1 | 8,0 poin | 7,0 poin |
     | Pengali CAPEX | 1,0 | **1,23** (rata-rata sebaran tim 1,17) |
     | Harga Sn | US$40.825/t | ~US$35.500/t |
     | Tambahan OPEX tetap khusus S2 | 0 | US$12 rb/th |

     IRR inkremental L1 → L2 hanya **16,7%** terhadap WACC 12%, dan indeks profitabilitas L1 3,99 vs L2 2,59.
  5. Pada 30 t, MC tim (Lampiran I.2) memilih **L3 49%**, L2 34%. Uji saya memberi rata-rata NPV L3 2,61 > L2 2,43 juta. Itu bertentangan dengan "L3 baru unggul di atas 77 t", dan tabelnya ada di naskah yang sama.
  6. Sebabnya, nilai base tidak sama dengan rata-rata sebaran: pengali CAPEX rata-rata 1,17, kredit dross 0,17, Ag 0,057% (base 0,02%), w_v1 0,33. Base case dipilih di sisi yang menguntungkan L2.
- **Status bukti:** TV-M.
- **Perbaikan:** laporkan level dengan rata-rata NPV tertinggi di samping level base. Tulis kesimpulan (3) sebagai "L1 dan L2 setara dalam ketidakpastian; L2 hanya dibangun bila G1 lolos". Itu sudah sejalan dengan peta jalan bertahap tim, jadi naskah tinggal jujur bahwa L1-dulu adalah pilihan terbaik di bawah ketidakpastian, bukan sekadar transisi. Tambahkan IRR inkremental di Tabel 3.
- **Usaha:** kecil (teks dan satu baris tabel).

### E2-04. "Titik silang L2–L3 tidak bergantung p0" salah, dan angka 77 t sangat rapuh
- **Tingkat:** SEDANG. **Jenis:** SALAH.
- **Klaim:**
  - "Titik silang L2–L3 tidak bergantung p0 (p0 saling meniadakan)" (Lampiran G.2, hlm. 16; `case02_model.py:1050`).
  - "Ambang dihitung pada p0 base (titik silang L2–L3 tidak bergantung p0)" (Lampiran H, hlm. 17).
- **Pertanyaan juri:** "Tabel Lampiran J Anda sendiri menulis L3 melampaui L2 pada 70,8 t di p0 60% dan 60,7 t di p0 70%. Mana yang benar?"
- **Mengapa cacat:**
  1. Sejak `ramp1` berbeda per level (L2 0,35; L3 0,25), p0 masuk ke selisih NPV lewat ΔEBITDA tahun 1. Titik silang L2–L3: **100 t** (p0 40%), 84 (50%), 77 (55%), 71 (60%), 65 (65%), 61 t (70%) (TV-M). Tabel Lampiran J (hlm. 21) dan Gambar 4 (batas L3 bergeser dari ~110 t ke ~60 t) menunjukkannya sendiri.
  2. Koefisien ramp tidak konsisten dengan peta jalan tim. Menurut Lampiran L, tahun pertama ketiga jalur berisi kegiatan yang sama (L1 bulan 6–12), jadi ΔEBITDA tahun 1 absolutnya mestinya sama. Model memberi 96 rb (L1), 90 rb (L2), dan 63 rb (L3). Dengan ramp L3 yang konsisten (0,385), titik silang turun ke **49 t**; tanpa ramp, 46 t.
  3. Ditambah E-11 (stok L3 +1 bulan): 373 t. Di bawah sebaran tim (300 sampel): median **22 t**, P10–P90 **6–262 t**.
- **Status bukti:** TV-M.
- **Perbaikan:** hapus klaim "tidak bergantung p0". Tulis titik silang sebagai rentang ("puluhan sampai ratusan t; median 22 t di bawah sebaran kami"). Samakan ΔEBITDA tahun 1 antarjalur sesuai peta jalan.
- **Usaha:** kecil.

### E2-05. Tabel impas "L3 vs L2: 6,5 poin" adalah artefak batas 99,5%
- **Tingkat:** SEDANG. **Jenis:** SALAH.
- **Klaim:** Lampiran G.1 (hlm. 16): "L3 vs L2 | selisih asumsi 5,0 poin | impas 6,5 / 6,5 / 6,5 / 6,5 poin" (5; 7,5; 15; 30 t).
- **Pertanyaan juri:** "Mengapa selisih impas L3–L2 sama persis pada 5 t dan 30 t, padahal CAPEX S3 ikut skala?"
- **Mengapa cacat:** `pay_sn_level` memotong payable di 0,995 (`:368`). `selisih_pay_impas` (`:451-457`) mengembalikan selisih setelah dipotong, jadi hasilnya mentok di 99,5 − 93 = 6,5. Nilai sebenarnya (TV-M): **14,2 / 11,7 / 8,7 / 6,7 poin**, baru 5,4 poin pada 60 t. Artinya pada 7,5 t, L3 butuh payable ~104,7%, yang mustahil. Tabel justru memberi kesan L3 hanya kurang 1,5 poin.
- **Status bukti:** TV-M.
- **Perbaikan:** laporkan nilai tanpa batas atau tulis "tidak tercapai (butuh payable >99,5%)".
- **Usaha:** kecil.

### E2-06. Pohon keputusan (Gambar 3) tidak konsisten dengan gerbang Lampiran L dan dengan model
- **Tingkat:** SEDANG. **Jenis:** SALAH (logika).
- **Klaim:**
  - Gambar 3: skala 6,3–77 t → "Selisih payable L2−L1 ≥7,0 poin?" → L2/L1. Ambang p0 di gerbang pertama: 65,4% pada 7,5 t.
  - Lampiran L G0: "p0 di bawah ambang L1 … 64,4% pada 7,5 t" (baris 9).
  - Teks: "L2 baru unggul di atas 6,3 t/bulan … dan hanya bila payable-nya ≥7,0 poin di atas L1" (hlm. 3).
- **Pertanyaan juri:** "Pada 6,5 t dengan selisih payable 7,5 poin, pohon Anda memilih L2. Model Anda memberi NPV berapa untuk L1 dan L2 di titik itu?"
- **Mengapa cacat (TV-M kecuali disebut):**
  1. Dua ambang yang saling bergantung dipakai sebagai gerbang terpisah. 6,3 t dihitung pada selisih 8,0 poin, sedangkan 7,0 poin dihitung pada 7,5 t. Di 6,3–7,4 t dengan selisih 7 poin, pohon memilih L2 padahal L1 lebih baik (6,3 t: L1 0,470 vs L2 0,429). Di 15–30 t dengan selisih 5 poin, pohon memilih L1 padahal L2 lebih baik (15 t: 1,615 vs 1,537; 30 t: 3,865 vs 3,429), karena impas di sana hanya 4,2 dan 2,8 poin.
  2. Gerbang pertama memakai ambang maksimum antarlevel (`gambar.py:196-204`, L2 65,4%). G0 memakai ambang L1 (64,4%). Untuk p0 di antara keduanya, Lampiran L baris 21 menyebut "L1 tahap transisi", tetapi tabel gagal-gerbang baris 27 memerintahkan "tidak membangun apa pun". Aturannya bertentangan di dokumen yang sama (TV-S).
  3. Ambang p0 hanya diberi untuk 7,5 dan 4,4 t. Cabang "<6,3 t → L1" berlaku juga di 2,5 t, padahal ambang L1 di sana 56,2%.
  4. Cabang "≥77 → L3" tidak memuat jalur Ag dan syarat Sb/Bi/As yang ada di G2 (Lampiran L baris 11), dan tidak konsisten dengan Gambar 4 (batas L3 ~60 t pada p0 70%).
- **Status bukti:** TV-M (1, 3, 4); TV-S (2).
- **Perbaikan:** ganti simpul "6,3–77 t" dan "≥7,0 poin" dengan satu kurva atau tabel impas selisih payable per skala (5/7,5/15/30 t). Samakan gerbang pertama dengan G0, atau ubah G0 menjadi "di bawah ambang L2 bila skala ≥6,3 t". Tambahkan jalur Ag ke cabang L3.
- **Usaha:** kecil sampai sedang (regenerasi Gambar 3).

### E2-07. "Biaya per kg Sn" menyembunyikan biaya umpan; pendapatan Sn dan Pb tidak dipisah
- **Tingkat:** SEDANG. **Jenis:** TIDAK JELAS (butir wajib brief).
- **Klaim:** Tabel 3: "Biaya per kg Sn (US$) 3,15 / 5,36 / 9,25 … termasuk anuitas CAPEX" (hlm. 3). Brief rumusan 4: "pendapatan dari Sn dan Pb".
- **Pertanyaan juri:** "Harga Sn US$40,8/kg dan biaya Anda US$5,4/kg. Apakah margin L2 benar 87%?"
- **Mengapa cacat:**
  1. Angka itu tidak memuat biaya peluang umpan (nilai solder pada p0) sebesar **US$28,6/kg Sn terjual**. Biaya penuh L2 adalah **US$34,0/kg Sn**, terhadap penerimaan US$40,5/kg Sn (termasuk Pb dan dross). Margin sebenarnya ~16%, bukan ~87%. Angka 5,36 menyesatkan pembaca yang tidak membaca catatan (TV-M).
  2. Pendapatan Sn dan Pb terpisah tidak ada di mana pun, baik di isi maupun di lampiran (Lampiran F hanya memberi ΔPendapatan total; dicek `output_case02.md`). Untuk L2: Sn US$1.163 rb, Pb 42 rb, dross 35 rb, terhadap L0 877 rb.
  3. Titik impas skala (L1 **2,26 t**, L2 3,35 t, L3 5,2 t pada p0 55%) dan harga Sn impas (L1 12,5 rb, L2 18,4 rb, L3 30,0 rb US$/t) tidak dilaporkan. Sensitivitas harga Sn tidak ada di 4 halaman isi.
- **Status bukti:** TV-M; TV-S (brief hlm. 2).
- **Perbaikan:** tambah baris "biaya penuh per kg Sn (termasuk umpan pada p0)" dan "pendapatan Sn / Pb (US$ rb/th)" di Tabel 3, plus satu kalimat titik impas skala dan harga.
- **Usaha:** kecil.

### E2-08. Skala realistis 4,4 t adalah batas atas yang diperlakukan sebagai titik, dan G0 tidak mengujinya
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "REMIND mengolah ~3.500 t limbah elektronik semua jenis dalam 20 bulan [16], jadi solder realistis ≤4,4 t/bulan. Di sana L1 optimum (NPV US$0,24 juta)" (hlm. 3). G0: "p0 di bawah ambang L1 pada skala aktual" (Lampiran L baris 9). Fase 1: "Ukur yield solder" (baris 10).
- **Pertanyaan juri:** "Angka 4,4 t menganggap seluruh limbah REMIND adalah board TV. Bila board TV hanya separuhnya, apakah L1 masih layak?"
- **Mengapa cacat:**
  1. Pada p0 55%, L1 impas di **2,26 t**. Bila porsi board TV < ~51% dari e-waste REMIND, tidak ada level yang layak (TV-M).
  2. MC pada 4,4 t (sebaran tim): L0 terbaik **50%**, L1 46%, rata-rata NPV L1 **−0,04 juta** (TV-M).
  3. G0 mensyaratkan "skala aktual", padahal skala baru diukur di Fase 1 sesudah CAPEX L1 (US$132 rb) keluar. Data tonase board TV bisa diambil di Fase 0 tanpa CAPEX ("Neraca massa satu bulan di lini pembongkaran", Lampiran L baris 38).
- **Status bukti:** TV-M; TV-S (Lampiran L).
- **Perbaikan:** pindahkan pengukuran tonase dan yield ke Fase 0, dan tambahkan syarat "skala ≥ skala impas L1 pada p0 terukur" di G0. Tulis 4,4 t sebagai batas atas.
- **Usaha:** kecil.

### E2-09. Dasar CAPEX S2 tidak menutup dan memakai tungku yang tidak mencapai titik desain
- **Tingkat:** SEDANG. **Jenis:** TIDAK JELAS / TIDAK DIDUKUNG.
- **Klaim:** "CAPEX L2: tungku vakum Pb-Sn 6 t/hari US$50 rb FOB [28] × ~2,5 terpasang + L1" (hlm. 10), sedangkan inkremen S2 di model **US$200 rb** (`:170`). "Tungku penjual 10–30 Pa [25] tidak mencapai ini [1,2 Pa], karena itu rentang CAPEX dilebarkan" (hlm. 9).
- **Pertanyaan juri:** "US$50 rb × 2,5 = US$125 rb. Dari mana US$75 rb sisanya, dan berapa harga tungku yang benar-benar mencapai 1,2 Pa?"
- **Mengapa cacat:**
  1. Aritmetika sumber tidak menutup. Catatan tim menyebut selisih ~US$75 rb "dapat dialokasikan ke baghouse/trafo … belum bersumber" (`capex_opex_peralatan.md:25, 112`) (TV-S).
  2. Tungku yang diberi harga bekerja pada 10–30 Pa. Pada 10 Pa, Pb 1% butuh ~1.117 °C (Lampiran C), bukan 982 °C. Jadi tungku yang dihargai tidak bisa menghasilkan produk L2 yang dimodelkan (TV-S).
  3. Titik balik pengali CAPEX L2 → L1 hanya **1,23** (TV-M), padahal sebaran tim berjalan sampai 2,0. Klaim kelas estimasi "0,5–2x" berarti keputusan L1/L2 berada di dalam galat CAPEX.
- **Status bukti:** TV-S (1, 2); TV-M (3).
- **Perbaikan:** tabel rincian CAPEX S2 (tungku 1 Pa, pompa, kondensor, baghouse, trafo/PLN TM, bangunan, kontingensi). Tulis titik balik 1,23 di naskah.
- **Usaha:** sedang.

### E2-10. Rentang p0 tornado berbeda dari Monte Carlo
- **Tingkat:** KECIL. **Jenis:** SALAH (inkonsistensi).
- **Klaim:** Lampiran A: "Rentang 40–90% di Monte Carlo" (hlm. 9). Tornado: p0 0,4 → 0,77 (hlm. 20; `:580`).
- **Mengapa cacat:** batas atas 0,77 adalah sisa naskah lama. Dua analisis memakai sebaran berbeda untuk parameter terpenting. Tornado juga memuat dua baris yang tidak berpengaruh sama sekali (lihat E2-02). TV-M.
- **Perbaikan:** samakan ke 0,90 dan hapus baris mati. **Usaha:** kecil.

### E2-11. "37% L0" hanya mengulang prior p0 yang dipilih tim
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "Monte Carlo pada 7,5 t/bulan memilih L0, L1, L2, dan L3 pada 37%, 33%, 24%, dan 6% iterasi, terutama karena p0" (hlm. 3–4).
- **Mengapa cacat:** P(p0 > 65,4%) di bawah segitiga 0,40/0,55/0,90 = **34,7%** (TV-M). Angka 37% sebagian besar adalah pilihan batas atas 0,90 yang ditetapkan tim, bukan informasi tentang proyek. p0 diketahui REMIND dan menjadi gerbang G0. Peluang yang informatif adalah peluang bersyarat pada p0 (misalnya p0 ≈ 55%: L1 56%, L2 36%, L3 8%, L0 ~0%).
- **Perbaikan:** laporkan MC bersyarat pada p0 atau sebagai kurva terhadap p0. **Usaha:** kecil.

### E2-12. "86% logam umpan menjadi produk jual"
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "86% logam umpan menjadi produk jual" (hlm. 4); "Rute ini menjual 86% logam umpan" (kesimpulan).
- **Mengapa cacat:** basisnya Sn+Pb saja (Lampiran E: "Sn+Pb umpan ke produk jual 85,8%"). Terhadap seluruh logam umpan (7.500 kg, termasuk Al dan Cu), produk L2 = 2.589 + 2.835 = 5.424 kg, yaitu **72%** (TV-M).
- **Perbaikan:** tulis "86% Sn+Pb umpan". **Usaha:** kecil.

### E2-13. Kesimpulan (4) mencampur ambang antarskala
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "Semua level hanya layak bila p0 di bawah 61,4%–65,4%" (hlm. 4).
- **Mengapa cacat:** 61,4% adalah ambang L1 pada 4,4 t dan 65,4% adalah ambang L2 pada 7,5 t. Ambang L3 adalah 60,6% (7,5 t) dan 51,9% (4,4 t). Kalimat itu benar hanya sebagai syarat perlu dan bisa dibaca sebagai "L3 layak sampai 61%" (TV-M).
- **Perbaikan:** "Ada level yang layak bila p0 < 61,4% (4,4 t) atau < 65,4% (7,5 t)". **Usaha:** kecil.

### E2-14. Urutan prioritas data "mengikuti EVPPI" tidak sepenuhnya dihitung
- **Tingkat:** KECIL. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "Urutan prioritas mengikuti nilai informasi (EVPPI, Lampiran I)" dan "EVPI … US$258 ribu, jadi biaya validasi Fase 0 tidak boleh melebihi angka ini" (Lampiran L baris 33).
- **Mengapa cacat:** prioritas 2 (skala/yield) dan 5 (pemisah dross) tidak disampel, jadi EVPPI-nya tidak pernah dihitung. Menurut uji saya, EVPPI pemisah dross ~US$56 rb, lebih tinggi dari payable dan CAPEX. EVPI 258 rb hampir seluruhnya berasal dari prior p0 (EVPPI p0 218 rb). Kalimat plafon secara teori sah sebagai batas atas, tetapi angkanya ikut artefak E2-11 (TV-M).
- **Perbaikan:** tulis "prioritas 1, 3, 4, 7 menurut EVPPI; 2 dan 5 menurut penilaian tim". **Usaha:** kecil.

---

## 4. Sudah diperiksa, kokoh

- **Angka naskah = model.** Abstrak, Tabel 2, Tabel 3 (CAPEX 132/332/632; OPEX tetap 69/93/145, variabel 5/12/20; biaya/kg 3,15/5,36/9,25; NPV 0,61/0,67/0,35; B3 0,46/0,51/0,20; ΔNPV 0,61/0,05/−0,32; IRR 60/39/21%; payback 1,8/2,7/4,2; ambang 64,4/65,4/60,6%), Gambar 2 (enam pasang NPV), titik silang 6,3/77/14,4 t, impas L2–L1 9,6/7,0/4,2/2,8 poin, ambang 4,4 t (61,4%), turun B3 2,4 poin, Ag 0,105%, dan MC 37/33/24/6%. Semuanya tereproduksi persis dari salinan model, cocok dengan `angka_naskah.json`, dan tercetak benar di PDF.
- **Gambar 4 cocok dengan Lampiran G.3.** Batas L1/L2 ~6,3–6,8 t, batas L0 di p0 65,4% pada 7,5 t, dan pergeseran batas L3 sesuai hitungan saya. Gambar ini benar; teks yang menyebut "tidak bergantung p0" yang salah (E2-04).
- **Mekanika arus kas** (`tea()`, `:396-441`): inkremental terhadap L0, pajak atas (ΔEBITDA − susut), modal kerja keluar tahun 0 dan pulih tahun 10, ramp hanya di tahun 1. F.2 tercek baris demi baris: tahun 1 ΔEBITDA 90.413 = 0,35 × 258.324, pajak −15.319, dan payback 2,66 th. IRR dan payback tervalidasi (`cek()` lolos).
- **"Angka model sedikit konservatif" terhadap jadwal Lampiran L benar.** Arus kas bulanan mengikuti fase (CAPEX S2 bulan 9–15, S3 bulan 21–27) memberi NPV lebih tinggi untuk ketiga level. Payback L2 dari bulan 0 adalah 33 bulan, setara dengan 2,7 tahun di model.
- **Skenario dross B3** benar secara mekanika (kredit 0 + biaya 4.900 Rp/kg; `cek()` (k)), dan keputusan level tidak berubah.
- **Kepekaan energi** benar tidak menentukan: listrik ~0,3% nilai Sn, dan rentang η_vdf dan V_sel menggeser NPV < US$0,01 juta.
- **Kredit dross base** (US$2,46/kg) cocok dengan kalibrasi ke [14], dan perbedaan jenis dross diakui terang.
- **CAPEX six-tenths:** pada 7,5 t CAPEX sama dengan nilai tabel, dan inkremen S2 tetap US$200 rb di semua skala (`cek()` (h)).
- **Selisih impas L2–L1** (bukan L3–L2) benar dan linear; uji (i) di `cek()` lolos.
- **Keterbukaan asumsi:** tabel asumsi lengkap dengan status sumber, "belum terverifikasi" ditulis jujur, dan kelemahan besar (pembeli tanpa kuotasi, kode B3 dross) diakui di Lampiran J dan K.

## 5. Tidak sempat atau tidak bisa diperiksa

- Harga dan tanggal di sumber daring ([14] Rockaway, [28] Alibaba, [31] MetalCharts) tidak dibuka ulang. Saya memakai catatan riset tim.
- Riwayat harga Sn LME 5–10 tahun tidak diverifikasi ke data. Ingatan juri: rerata 2023 ~US$26 rb/t dan 2024 ~US$30 rb/t, keduanya di bawah titik balik L1/L2 ~US$35,5 rb. Status: D.
- Dasar teknis efisiensi pemisah dross 80% untuk dross Cu6Sn5 (paten [6]) tidak dibaca. Ini wilayah Juri 1.
- Status hukum "kompensasi" untuk limbah B3 (apakah pemanfaat membayar atau dibayar) tidak diverifikasi. Ini wilayah Juri 3.
- Sensitivitas terhadap WACC dan umur proyek tidak dijalankan (angka brief).
- Lampiran K tidak diperiksa mendalam, hanya kalimat anggaran K3 (benar: dampak < US$0,2 juta).

## 6. Skor

| Kriteria | Skor | Alasan |
|---|---|---|
| Kelayakan dan implementasi (15%) | **70** | Naik dari 63. Model kini setelah pajak dengan CAPEX berskala, masa naik produksi, skenario B3, skala realistis, ambang p0 di abstrak, dan peta jalan bergerbang dengan aturan "bila gagal". Ini jauh di atas rata-rata EA. Ditahan oleh tiga hal: payable L1 dibantah sumber sendiri (E2-01), 70% NPV dari pemisah dross yang tidak diuji (E2-02), dan rekomendasi L2 yang kalah di Monte Carlo sendiri (E2-03). |
| Data, referensi, dan asumsi (10%) | **60** | Naik dari 55. Banyak angka kini bersitasi (UMK, BPJS, PMK, Rockaway, listing tungku), tabel asumsi jujur soal status, dan ada skenario pembanding. Ditahan oleh: payable 85/93/98% tanpa sumber dan bertentangan dengan [14] untuk kelas produk yang sama, efisiensi 80% dan CAPEX US$12,5 rb untuk pemisah dross yang hanya analogi atau asumsi, CAPEX S2 tidak menutup dari sumbernya dan tungkunya tidak mencapai 1,2 Pa, serta harga Sn dari proyeksi satu kuartal. |
| Koherensi argumentasi (5%) | **65** | Alur masalah → rute → neraca → ekonomi → aturan keputusan → gerbang rapi, dan angka antarbagian konsisten. Terganggu oleh pohon keputusan yang tidak cocok dengan G0 dan model (E2-06), klaim "tidak bergantung p0" yang dibantah tabel dan gambar sendiri (E2-04), tabel impas L3 yang salah (E2-05), dan "L2 optimum" serta "L3 di atas 77 t" yang dibantah Lampiran I sendiri (E2-03). |

## 7. Tiga pertanyaan paling mematikan

1. **(E2-01)** "Produk L1 Anda adalah solder Sn-Pb bersih 47,5% Sn. Sumber [14] yang Anda pakai untuk p0 menghargai solder bersih 40–49% Sn sekitar 53% nilai Sn, atau US$9,8/kg. Model Anda membayar paduan yang sama US$17/kg (85% Sn + 60% Pb), dan model Anda sendiri bilang L1 baru impas pada payable 73%. Pembeli mana yang membayar 85%, dan mengapa REMIND tidak bisa menjual solder kasarnya ke pembeli yang sama?"
2. **(E2-02)** "Kebaruan Anda menaikkan NPV L2 dari 0,20 ke 0,67 juta lewat mesin US$12.500 yang efisiensinya 80% dipinjam dari paten pemisah dross mesin solder. Parameter itu tidak ada di Monte Carlo maupun tornado; yang ada justru parameter yang tidak berpengaruh sama sekali. Pada efisiensi 50%, NPV turun ke 0,31, dan pada 40% skala realistis menjadi L0. Data apa yang mendukung 80% untuk dross Cu6Sn5?"
3. **(E2-03)** "Monte Carlo Anda sendiri memberi rata-rata NPV L1 lebih tinggi dari L2 pada 7,5 t, dan bahkan pada p0 = 55% L1 menang 56% lawan 36%. Median titik silang L1–L2 di bawah sebaran Anda 8,0 t, di atas skala brief. L2 berbalik ke L1 bila CAPEX naik 23% atau selisih payable turun 1 poin. Pada 30 t, MC Anda memilih L3, padahal kesimpulan menyebut L3 baru di atas 77 t. Mengapa kesimpulan (3) tetap menulis L2 optimum?"
