# 4. NERACA MASSA, ENERGI, DAN KEMURNIAN (RM3)

## 4.1 Neraca massa

Basis neraca ialah 7,5 t solder kasar per bulan berkomposisi Y2 dengan fluks, dihitung sebagai logam. Reagen dan {=pb_tambah} kg Pb penyesuai kadar L1 tidak masuk neraca, tetapi biayanya masuk OPEX. Tabel 4.1 memuat aliran tiap unsur.

**Tabel 4.1.** Neraca massa (kg/bulan).

{{tabel:neraca}}

Neraca rute penuh menutup: 7.500 kg masuk dan {=tutup} kg keluar. Cabang L1 dan produk L3v adalah rute alternatif. Pada L3v, uap VD2 membawa {=overhead_sn} kg Sn per bulan yang didaur ke S2; aliran internal ini menambah energi, tetapi tidak mengubah neraca keluar.

## 4.2 Perolehan dan kemurnian

**Tabel 4.2.** Perolehan Sn kumulatif dan kadar produk.

{{tabel:perolehan}}

Perolehan keempat level hampir sama, 77–79% (Tabel 4.2). Kadar *crude tin* {=kadar_l2}% sudah memperhitungkan Sb; tanpa Sb, neraca logam Tabel 4.1 memberi 98,6%. Pembeda antarlevel terletak pada harga per kg Sn yang dibayar pembeli, sehingga pemilihan level bergantung pada pasar dan spesifikasi.

Kehilangan terbesar ialah *dross* S1: {=dross_sn} kg Sn per bulan, atau {=dross_pct} Sn umpan. Sn di sana terikat sebagai Cu₆Sn₅, terikat intermetalik Fe dan Ni, teroksidasi, atau terbawa sebagai lelehan. Tanpa pemulihan apa pun, jumlahnya {=dross_sn_mentah} kg ({=dross_pct_mentah}). *Dross* diserahkan ke pemanfaat limbah B3 berizin [@pp22] dengan kredit setara 11% nilai Sn, dikalibrasi ke harga lapak *dross* solder [@rockaway_dross]. Kredit ini diacak 0–40% di Monte Carlo karena *dross* lapak berupa oksida, sedangkan *dross* S1 kaya Cu₆Sn₅.

## 4.3 Spesifikasi produk

**Tabel 4.3.** Kadar pengotor terhadap spesifikasi (% massa). Kolom L3v memuat dua kasus Sb umpan: 0,03 / 0,125%.

{{tabel:spesifikasi}}

Tiga hal terbaca dari Tabel 4.3. Pertama, L1 memenuhi ISO 9453 untuk semua unsur yang dihitung; Al terlarut belum termasuk (Bab 2.6). Kedua, *crude tin* tidak memiliki standar produk; ia bahan antara untuk *smelter*. Ketiga, L3v yang lolos kimia Sn99,85 pun tidak memenuhi kriteria ekspor 99,9% Sn. Fe, Ni, dan S tidak dimodelkan, sehingga spesifikasi penuh baru dapat dinyatakan setelah assay produk uji.

Kondensat S2 memuat 98,2% Pb, 0,72% Sn, dan sekitar 1% Zn. Kondensat ini Pb kasar yang masih perlu dimurnikan *smelter* Pb, dan diasumsikan dibayar 70% LME.

## 4.4 Neraca energi

**Tabel 4.4.** Energi per tahap dan pembandingnya.

{{tabel:energi}}

Kebutuhan dasar S2 pada Tabel 4.4 ialah panas sensibel paduan ditambah panas penguapan Pb. Efisiensi tungku dikalibrasi ke konsumsi industri sekitar 600 kWh/t [@jia2013], jadi angka {=e_s2} tidak dapat dipakai sebagai uji model. Dengan pemanasan tiap kampanye, konsumsinya naik ke {=e_s2k} kWh/t, di atas paten dua tahap dan spesifikasi penjual. Selisih itu adalah harga dari menjalankan tungku besar secara terputus. Untuk S3, kebutuhan dasar adalah energi sel pada 0,35 V dan efisiensinya gabungan efisiensi arus dan *rectifier*.

**Operasi kampanye.** Paduan S1 hanya {=paduan_hari} kg per hari, sedangkan tungku dirancang untuk 6 t per hari [@alibaba]. Jadwalnya {=n_kampanye} kampanye per bulan, masing-masing 6 jam pemanasan otomatis pada dini hari dan {=jam_listing} jam distilasi. Distilasi dengan demikian selesai dalam satu *shift* dan dikawal dua operator, dengan satu operator pengganti untuk cuti dan sakit. Jumlah kampanye yang lebih sedikit menghemat listrik, tetapi menuntut *shift* malam. Energi pemanasan {=kwh_mulai} kWh per tahun. Menahan tungku tetap panas pada sekitar 30 kW (asumsi) memerlukan 21.600 kWh per bulan.

Listrik L2 seluruhnya {=kwh_l2} kWh per tahun atau US${=listrik_usd}, setara {=listrik_pct} pendapatan Sn. Energi bukan penentu kelayakan.

## 4.5 Ketersediaan tungku

Satu tungku berarti satu titik kegagalan. Siklus panas-dingin lima kali per bulan membebani krusibel, elemen grafit, dan seal, dan bukti umur komponen yang ada hanya berasal dari operasi kontinu.

Tungku hanya terpakai {=utilisasi} waktu, termasuk pemanasan, sehingga tersedia cadangan. Bila tungku berhenti enam minggu, {=paduan_6mg} t paduan yang tertimbun dapat dikejar dalam {=kejar_6mg} *shift* tambahan. Bila paduan terpaksa dijual sebagai L1 selama berhenti, NPV L2 turun ke US${=npv_l2_henti6mg} juta; pada ketersediaan 80% sepanjang umur proyek, US${=npv_l2_henti80} juta. Risiko terbesarnya ialah waktu tunggu suku cadang dari luar negeri. Untuk itu, CAPEX memuat satu set krusibel, elemen, dan seal, serta uji terima di pabrik vendor.

Kapasitas menganggur itu juga dapat dijual. Memurnikan 10 t paduan Sn-Pb milik pendaur ulang lain per bulan dengan ongkos jasa US${=fee_toll}/t sudah menambah NPV US$0,1 juta. Jasa ini memerlukan izin pemanfaatan limbah B3 milik pihak lain dan belum dihitung di NPV. Tungku yang lebih kecil mungkin lebih cocok untuk skala REMIND, tetapi harga dan spesifikasinya belum diperoleh, sehingga masuk daftar penawaran Fase 0.

## 4.6 Emisi dan sirkularitas

**Tabel 4.5.** Listrik, emisi CO₂ tambahan terhadap L0, dan sirkularitas.

{{tabel:emisi}}

Emisi dihitung dari listrik di lokasi dengan faktor 0,87 t CO₂/MWh untuk jaringan Jawa-Madura-Bali [@bi2026]. Angka L1 di Tabel 4.5 rendah karena pemisahan Pb berpindah ke pembeli, di luar batas sistem. Reagen dan angkutan belum dihitung.

Emisi lain diperkirakan sebagai batas atas. Cerobong 5.000 cfm yang tepat berada di baku mutu desain 5 mg Pb/Nm³ melepas sekitar {=pb_cerobong} kg Pb per tahun; *baghouse* yang terawat seharusnya jauh di bawahnya. Cabang L1 memakai {=nh4cl_th} kg NH₄Cl per tahun, yang terurai menjadi paling banyak {=nh3_th} kg NH₃ dan {=hcl_th} kg HCl berlebih, ditambah {=so2_l1} kg SO₂. Ketiga gas itu ditangkap *scrubber*, dan cairan bekasnya menjadi air limbah yang harus diolah (Bab 7.5).

Kajian ini tidak mengklaim emisi Sn primer terhindar, sebab pada L0 pun solder kasar didaur ulang pembelinya. Yang dapat diklaim ialah {=sirkular_l2} Sn+Pb umpan keluar sebagai produk jual pada L2, dengan syarat produk itu diakui sebagai produk (Bab 7.2).

## 4.7 Perbandingan dengan data luar

Tabel 4.6 memisahkan data yang menguji model dari data yang menjadi masukannya.

**Tabel 4.6.** Besaran model terhadap literatur.

| Besaran | Model | Literatur | Peran dan hasil |
|---|---|---|---|
| Pb setimbang pada 982 °C, 1,2 Pa | 0,65% | 0,6–10% operasi [@us938] | Uji: model di ujung terbaik, karena mengandaikan kesetimbangan |
| Sn tertahan di residu S2 | 99,2% | 98,9% hasil interpolasi lab [@pu2018] | Uji: model 0,3 poin lebih tinggi. Sn kondensat sendiri masukan dari [@cn827] |
| Energi S2 dengan kampanye | {=e_s2k} kWh/t | 792–850 [@cn827]; ≤950 [@chmm] | Di atas rentang; efisiensi dikalibrasi ke [@jia2013], selisih dari pemanasan ulang |
| Energi S3 | 196 kWh/t | 180–220 [@mysteel] | Uji: dalam rentang |
| Cu cair biner Cu-Sn, 227 °C | 0,89% | Eutektik Sn-0,9Cu | Uji: sesuai |

## 4.8 Jawaban RM3

Pada 7,5 t solder per bulan, rute S0–S2 menghasilkan {=m_crude_s2} kg *crude tin* {=kadar_l2}% Sn dengan perolehan {=rec_l2} dan {=m_kondensat_s2} kg kondensat yang membawa {=pb_kondensat_pct} Pb umpan. Kehilangan terbesar ialah *dross* S1 ({=dross_pct} Sn umpan). Listrik {=kwht_l2} kWh per t Sn jual.
