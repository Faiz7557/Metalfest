<!-- Draf G3. RM3. Menjawab Q2 dan Q3. Sumber: model/output_case02.md §2, §3, §3d, §4, §4b, §11. -->

## 4. NERACA MASSA, ENERGI, DAN KEMURNIAN (RM3)

*Bab ini menjawab RM3: berapa perolehan, kadar, dan energi tiap tahap, dan ke mana Sn yang tidak terjual pergi (Q2, Q3).*

### 4.1 Basis

Basis neraca adalah 7,5 t solder kasar/bulan berkomposisi Y2 dengan fluks, dihitung sebagai logam (fraksi non-logam 0; pengaruhnya di Bab 2.3). Reagen (sulfur, NH₄Cl) tidak dimasukkan ke neraca massa, tetapi biayanya masuk OPEX. Parameter tiap tahap ada di Lampiran A dengan nama variabel model, sehingga setiap angka dapat ditelusuri ke `model/case02_model.py`.

### 4.2 Neraca massa

**Tabel 4.1.** Neraca massa per bulan, rute penuh dan cabang (kg/bulan).

| Aliran | Total | Sn | Pb | Al | Cu | Ca+Ni+Fe | Zn | Kadar Sn |
|---|---|---|---|---|---|---|---|---|
| Umpan | 7.500 | 3.253 | 3.003 | 739 | 343 | 96 | 64 | 43,38% |
| *Skim* S0 | 890 | 29 | 27 | 702 | 51 | 48 | 32 | 3,29% |
| *Dross* S1 | 1.102 | 608 | 126 | 37 | 282 | 48 | 1 | 55,11% |
| Paduan S1 | 5.507 | 2.616 | 2.850 | 0 | 9 | 0 | 31 | 47,51% |
| *Dross* L1 (cabang) | 141 | 51 | 55 | 0 | 4 | 0 | 31 | 35,90% |
| Paduan L1 (cabang) | 5.366 | 2.566 | 2.795 | 0 | 4 | 0 | 0 | 47,81% |
| Kondensat S2 | 2.875 | 21 | 2.824 | 0 | 0 | 0 | 31 | 0,72% |
| *Crude tin* S2 | 2.632 | 2.596 | 26 | 0 | 9 | 0 | 0 | 98,62% |
| *Dross* sulfur L3v | 32 | 24 | 0 | 0 | 8 | 0 | 0 | 74,25% |
| Kondensat VD2 | 25 | 0 | 25 | 0 | 0 | 0 | 0 | 0,73% |
| Produk L3v | 2.575 | 2.572 | 1 | 0 | 1 | 0 | 0 | 99,88% |
| Katode S3 (alternatif) | 2.531 | 2.531 | 0 | 0 | 0 | 0 | 0 | ≥99,9% (target) |
| *Slime* S3 (alternatif) | 101 | 65 | 26 | 0 | 9 | 0 | 0 | 64,06% |

Neraca rute penuh menutup: masuk 7.500 kg, keluar 7.500 kg. Cabang L1 adalah rute alternatif dari paduan S1, bukan aliran rute penuh. VD2 menerima *crude tin* S2; *overhead* VD2 yang membawa 6,3% Sn *crude* didaur kembali ke S2, sehingga hanya menambah energi. Ag (1,5 kg/bulan pada base 0,02%) tidak ditampilkan; ia tinggal di *crude tin* dan produk L3v, atau ke *slime* pada L3.

### 4.3 Perolehan dan kemurnian per tahap

**Tabel 4.2.** Perolehan Sn kumulatif dan kadar produk per level (7,5 t solder/bulan).

| Level | Tahap terakhir | Produk | Kadar Sn | Perolehan Sn ke produk jual |
|---|---|---|---|---|
| L1 | S1 + spesifikasi | Paduan Sn-Pb lolos ISO 9453 | 47,81% | 78,9% |
| L2 | S2 | *Crude tin* | 98,62% | 79,8% |
| L3v | S2 + VD2 | Sn kelas LME (bersyarat assay) | 99,88% | 79,1% |
| L3 | S3 | Katode Sn | ≥99,9% (target) | 77,8% |

Perolehan keempat level hampir sama, 78–80% (Tabel 4.2). Yang membedakan level bukan banyaknya Sn yang terjual, melainkan harga per kg Sn yang dibayar pembeli. Akibatnya, keputusan level adalah keputusan pasar dan spesifikasi, bukan keputusan perolehan. Bab 5 membahasnya.

**Ke mana Sn yang tidak terjual pergi.** Dari 3.253 kg Sn umpan, 608 kg (18,7%) tertahan di *dross* S1, 29 kg di *skim* S0, dan 21 kg di kondensat Pb. *Dross* S1 memuat Sn dalam empat bentuk: terikat Cu₆Sn₅ (96,6% Cu mengendap sebagai fasa ini menurut CALPHAD), terikat intermetalik Fe dan Ni, oksida, dan lelehan terbawa yang lolos pemisah. Tanpa pemisah *dross*, Sn di *dross* mencapai 1.153 kg (35,4%) sebelum pengepresan. *Dross* S1 tidak dibuang: ia diserahkan ke pemanfaat limbah B3 berizin [@pp22] dengan kredit setara US$2,4/kg, dikalibrasi ke harga lapak *dross* solder [@rockaway_dross]. Pembanding itu tidak setara, karena *dross* lapak berupa oksida sedangkan *dross* S1 kaya Cu₆Sn₅, sehingga kreditnya diacak 0–40% LME di Monte Carlo.

### 4.4 Spesifikasi produk

**Tabel 4.3.** Kadar unsur kunci produk terhadap spesifikasi.

| Unsur | ISO 9453 Sn50/60/63 maks. [@iso9453] | Paduan S1 | Produk L1 | LME maks. [@lme] | *Crude tin* S2 | Produk L3v |
|---|---|---|---|---|---|---|
| Cu | 0,08% | 0,159% | 0,080% | 0,050% | 0,333% | 0,030% |
| Zn | 0,001% | 0,559% | 0,001% | – | 0,000% | 0,000% |
| Pb | sisa | 51,75% | 52,08% | 0,050% | 0,996% | 0,030% |
| Sn | – | 47,51% | 47,81% | ≥99,85% | 98,62% | 99,885% |

Kondensat S2 (98,2% Pb; 0,72% Sn; Zn ~1%) dijual ke *smelter* Pb berizin sebagai Pb lunak, dengan *payable* 70% LME. Angka itu di atas harga lapak *soft lead* 52–65% LME [@metalcharts] karena kondensat lebih bersih; tetap asumsi **[TM2]**. Kondensat membawa 94% Pb umpan keluar sebagai produk.

### 4.5 Neraca energi

**Tabel 4.4.** Energi per tahap dan pembandingnya.

| Tahap | Basis | Teoretis (kWh/t) | Efisiensi | Model (kWh/t) | Pembanding (kWh/t) |
|---|---|---|---|---|---|
| S0–S1 pelelehan | t umpan | 34,1 | 25% | 137 | – |
| S2 distilasi vakum | t paduan S1 | 162,8 | 28% | 592 | ~600 industri >10 t/hari [@jia2013]; ≤950 penjual [@chmm] |
| S2 dengan *start-up* kampanye | t paduan S1 | – | – | 919 | 792–850 dua tahap [@cn827]; ≤950 [@chmm] |
| VD2 lintasan kedua | t produk L3v | 101,2 | 28% | 368 | tidak dilaporkan [@us022] |
| S3 elektrorefining | t katode | 158,0 | 81% | 196 | 180–220 DC [@mysteel]; 151 [@kim2014] |

Energi teoretis S2 adalah panas sensibel paduan dari 350 ke 982 °C ditambah panas penguapan Pb (ΔH_uap 183,6 kJ/mol). Efisiensi termal tungku dikalibrasi ke konsumsi industri ~600 kWh/t [@jia2013], jadi angka 592 bukan uji independen. Uji independen yang sesungguhnya adalah energi efektif dengan kampanye: 919 kWh/t, dalam rentang paten dan spesifikasi penjual.

**Operasi kampanye.** Paduan S1 hanya 181 kg/hari, sedangkan tungku dirancang 6 t/hari [@alibaba]. Utilisasi tungku 3,0%, jadi tungku dijalankan per kampanye. Jumlah kampanye optimum dihitung seperti *economic order quantity*: 3 kampanye/bulan, masing-masing 6 jam pemanasan dari dingin dan 7,3 jam distilasi. Energi *start-up* 21.600 kWh/tahun (55% energi distilasi). Menahan tungku tetap panas jauh lebih boros, ~21.600 kWh per bulan. Biaya terhadap jumlah kampanye datar: 2–4 kampanye/bulan berbeda ≤US$291/tahun, jadi jadwal dapat mengikuti *shift*. Tungku baru jenuh pada ~248 t solder/bulan; kapasitas menganggur adalah peluang jasa *toll refining* yang belum dihitung sebagai pendapatan.

**Listrik.** Pada L2, listrik total 73.016 kWh/tahun, biayanya ~US$4.400/tahun pada tarif I-3/TM Rp1.114,74/kWh [@brief]. Ini kurang dari 0,4% nilai Sn terjual, sehingga energi bukan penentu kelayakan. Ketidakpastian efisiensi tungku (480–950 kWh/t) menggeser NPV L3v kurang dari US$0,01 juta.

### 4.6 Emisi dan sirkularitas

**Tabel 4.5.** Listrik, emisi tambahan, dan sirkularitas per level (terhadap L0).

| Level | Listrik (kWh/tahun) | Emisi (t CO₂/tahun) | kWh per t Sn jual | t CO₂ per t Sn jual | Sn+Pb umpan ke produk jual |
|---|---|---|---|---|---|
| L1 | 12.285 | 10,7 | 399 | 0,35 | 85,7% |
| L2 | 73.016 | 63,5 | 2.344 | 2,04 | 86,6% |
| L3 | 78.959 | 68,7 | 2.600 | 2,26 | 85,6% |
| L3v | 84.390 | 73,4 | 2.735 | 2,38 | 86,6% |

Emisi dihitung dari listrik di lokasi dengan faktor jaringan Jawa-Madura-Bali 0,87 t CO₂/MWh [@bi2026]. L1 tampak rendah karena pemisahan Pb dipindahkan ke pembeli paduan, di luar batas sistem. Naskah ini tidak mengklaim emisi Sn primer terhindar: pada L0 solder kasar juga didaur ulang oleh pembelinya, sehingga penggantian Sn primer bukan dampak proyek. Dampak lingkungan yang dapat diklaim adalah sirkularitas di lokasi: 86,6% Sn+Pb umpan keluar sebagai produk jual pada L2 dan L3v, dan 94% Pb umpan menjadi kondensat jual, bukan residu. Pos yang belum dihitung: reagen, angkutan residu dan produk, serta SO₂ proses.

### 4.7 Validasi model

**Tabel 4.6.** Validasi terhadap data independen.

| Besaran | Model | Pembanding | Status |
|---|---|---|---|
| Pb residu pada 982 °C, 1,2 Pa | 0,65% | 0,6–10% [@us938] | Batas bawah rentang (model = kesetimbangan) |
| Sn di kondensat, industri | 0,73% | 0,61–0,85% [@cn827] | Dalam rentang |
| Sn tertahan di residu S2 | 99,21% | 98,8–99,6% industri [@cn827]; interpolasi 98,9% lab [@pu2018] | Dalam rentang |
| Energi S2 dengan kampanye | 919 kWh/t | 792–850 [@cn827]; ≤950 [@chmm] | Dalam rentang |
| Energi S3 | 196 kWh/t | 180–220 [@mysteel] | Dalam rentang |
| Cu cair, biner Cu-Sn, 227 °C | 0,89% | Eutektik Sn-0,9Cu | Sesuai |

Satu koreksi sumber perlu dicatat: angka 98,67% di abstrak Pu dkk. [@pu2018] adalah kadar Sn residu, bukan perolehan. Model sempat memakainya sebagai perolehan sebelum diperbaiki.

### 4.8 Jawaban RM3

Pada 7,5 t solder/bulan, rute S0–S2 menghasilkan 2.632 kg *crude tin* 98,62% Sn per bulan dengan perolehan 79,8%, dan 2.875 kg kondensat Pb yang membawa 94% Pb umpan. VD2 menaikkan kadar ke 99,88% Sn dengan perolehan 79,1%. Kehilangan Sn terbesar adalah *dross* S1 (18,7% Sn umpan), yang terutama ditentukan Cu umpan dan lelehan terbawa. Listrik L2 2.344 kWh per t Sn jual, kurang dari 0,4% nilai Sn, sehingga energi bukan penentu kelayakan.
