# 2. KARAKTER UMPAN DAN MEKANISME FLUKS (RM1)

## 2.1 Data brief

Brief memberi komposisi solder kasar dari dua kondisi tungku pembongkar (V1 dan Y2), serta sampel Y2 tanpa dan dengan fluks. Komposisi dinormalisasi ke 100% logam terukur. Brief juga melaporkan perubahan kadar terukur akibat fluks: Sn +26,1%, Pb +28,3%, Al −24,7%, dan Zn −52,8% [@brief].

Tiga pengamatan perlu dijelaskan. Rasio Sn/Pb hampir tidak berubah oleh fluks (1,10 menjadi 1,08). Rasio yang sama berubah besar antarkondisi tungku (V1 0,79; Y2 1,10). Kenaikan kadar terukur jauh lebih besar daripada kenaikan ternormalisasinya. Setiap kondisi diwakili satu sampel tanpa ulangan, jadi ragam antarlot belum diketahui dan selisih kecil seperti 1,10 dan 1,08 tidak dapat dibedakan dari galat.

## 2.2 Fluks tidak memisahkan Sn dari Pb

Sn dan Pb larut sempurna dalam fasa cair di atas suhu eutektik 183 °C. Koefisien aktivitas dari *molecular interaction volume model* (MIVM) [@tao2000; @gao2018] menunjukkan penyimpangan positif yang kecil (γ_Pb 1,58–1,65 dan γ_Sn 1,09 pada 900–1.100 °C), jauh dari celah kelarutan cair. Lelehan Sn-Pb tidak memiliki dorongan termodinamika untuk terpisah menjadi dua cairan, dan fluks tidak dapat menggeser rasionya.

Fluks bekerja di permukaan tetesan. Kulit oksida terlarut, tetesan yang bersih bergabung, dan lebih banyak logam terambil. Fluks juga menurunkan Zn dan Al, dua unsur yang paling mudah teroksidasi. Pemisahan Sn dari Pb sendiri memerlukan fasa kedua: uap, kristal, garam tak larut, atau oksida selektif (Bab 3).

## 2.3 Sampel memuat bahan non-logam

**Tabel 2.1.** Perubahan kadar akibat fluks.

| Unsur | Perubahan terukur [@brief] | Perubahan ternormalisasi | Rasio logam total |
|---|---|---|---|
| Sn | +26,1% | +9,6% | 1,150 |
| Pb | +28,3% | +11,5% | 1,150 |
| Al | −24,7% | −34,6% | 1,151 |

Tiga unsur yang sifatnya berbeda memberi rasio yang sama, 1,15 (Tabel 2.1). Per massa sampel, logam terukur naik 15% dengan fluks. Kenaikan itu hanya mungkin bila sampel tanpa fluks memuat bahan bukan logam, seperti oksida, residu fluks, dan organik. Komposisi ternormalisasi menyembunyikannya, dan brief tidak melaporkan besarnya.

Neraca yang menganggap 7,5 t solder kasar sebagai 100% logam melebihkan Sn umpan. Tabel 2.2 menguji akibatnya.

**Tabel 2.2.** Pengaruh fraksi non-logam pada keputusan (p0 55%).

{{tabel:nonlogam}}

Fraksi non-logam 20% menggeser NPV L2 dari US${=npv_l2} juta ke US${=npv_l2_nl20} juta dan menaikkan skala minimum semua level. Data pemutusnya murah: total analisis sebelum normalisasi, atau *loss on ignition* solder kasar.

## 2.4 Urutan oksidasi

Urutan kemudahan oksidasi ialah Al, Zn, Sn, Pb, lalu Cu (Gambar 2.1). Reaksi tukar Sn + 2PbO → SnO₂ + 2Pb memiliki ΔG° = −135 kJ pada 350 °C (K ≈ 2×10¹¹). Selama masih ada Sn di lelehan, PbO yang terbentuk di permukaan direduksi kembali, sehingga oksida yang menumpuk pada kesetimbangan ialah oksida Sn.

{{gambar:ellingham.png|Gambar 2.1. Energi bebas pembentukan oksida per mol O₂ (data [@janaf], tanpa koreksi kapasitas panas). Selisih SnO₂ dan 2PbO pada 350 °C menunjukkan Sn mereduksi PbO.}}

Dua akibatnya bagi desain. Kontak lelehan dengan udara memindahkan Sn ke *dross*, jadi pelelehan ulang harus singkat dan tertutup. Sebaliknya, Zn dan Al terbuang lebih dahulu daripada Sn, dan sifat ini dipakai untuk memenuhi spesifikasi L1 (Bab 3.4).

## 2.5 Mengapa rasio Sn/Pb rendah

Rasio umpan (1,08) jauh di bawah solder Sn63Pb37 (1,70). Dua penjelasan bersaing.

{{gambar:rasio_snpb.png|Gambar 2.2. Rasio Sn/Pb sampel brief (biru) terhadap PCB TV utuh [@adie2017; @jsdewes] dan solder standar (abu-abu).}}

*Penjelasan pertama: oksidasi selektif Sn di tungku pembongkar.* Penjelasan ini sejalan dengan Gambar 2.1 dan dengan perubahan 0,79 ke 1,10 antarkondisi tungku. Bila solder asalnya Sn60Pb40 atau Sn63Pb37, Sn yang hilang di hulu mencapai 28–36%.

*Penjelasan kedua: variasi jenis board.* PCB TV CRT produksi 1980–2005 memiliki Sn/Pb 1,34 (10 sampel komposit) [@adie2017], dan residu TV LCD 0,76 [@jsdewes]. Kedua sampel REMIND berada di antara keduanya (Gambar 2.2), sehingga campuran *board* saja sudah dapat menjelaskan datanya.

Dua bukti melemahkan penjelasan pertama. Zn lebih mudah teroksidasi daripada Sn, tetapi masih tersisa sekitar 0,6–1,1% di solder. Kehilangan 28–36% juga berarti 1,6–2,4 t SnO₂ per bulan, aliran yang mestinya terlihat di lantai pabrik. Terhadap rasio PCB CRT utuh, kehilangan yang mungkin hanya 19%. Sn hulu tidak dimasukkan ke dalam nilai proyek. Pembedanya ialah assay Sn dan Pb pada *dross* tungku pembongkar, yang masuk daftar Fase 0.

## 2.6 Unsur yang tidak terukur

**Zn.** Brief memberi Zn+Ca+Ni+Fe sebagai satu angka. Dari perubahan Zn terukur, porsi Zn diperkirakan 28–50% kelompok itu, atau 0,6–1,1% solder. Zn larut dalam Sn, sehingga tidak ikut *dross* padat S1. Separuh Zn dianggap keluar ke *skim* S0; partisi itu asumsi.

**Al.** Brief mencatat 9,9% Al. Sebagian besar berupa padatan yang terangkat di S0, tetapi Al sedikit larut dalam Sn cair (sekitar 0,5% massa pada eutektik Al-Sn 228 °C, jauh lebih kecil bila ada Pb). Batasnya sangat ketat, 0,001% di ISO 9453 dan Sn99,85. Model belum menghitung Al terlarut. Langkah NH₄Cl di L1 membuangnya bersama Zn; untuk *crude tin*, kadar Al diukur di uji lab dan langkah yang sama ditambahkan bila perlu.

**Ag.** Nilai dasar 0,02% berasal dari satu lot solder 60/40 bekas [@ferrell1976]. Rasio Sn/Pb yang rendah tidak dapat dipakai untuk menyingkirkan solder bebas timbal, karena kehilangan Sn di hulu menurunkan rasio itu juga. *Board* TV setelah 2006 lazim memakai SAC305 yang mengandung 3% Ag. Campuran 5% massa SAC305 sudah memberi Ag {=ag_sac5} dan membalik pilihan level (Bab 5.6).

**Sb, Bi, dan As.** Satu-satunya data Sb ialah 0,125% pada dua lot solder bak *wave soldering* [@ferrell1976]. Angka itu dipakai sebagai nilai dasar, dengan catatan bahwa sumbernya bukan *board* TV.

**Variasi umpan.** Bila umpan berkomposisi V1 sepanjang tahun, kadar Sn turun ke 36% dan NPV pada 7,5 t menjadi US${=npv_l1_v1} juta (L1) dan US${=npv_l2_v1} juta (L2). Komposisi rata-rata tahunan dengan demikian ikut menentukan kelayakan, dan pengambilan sampel Fase 0 mencakup lot dari beberapa jenis *board*.

## 2.7 Jawaban RM1

Fluks membersihkan kulit oksida, menyatukan tetesan, dan menurunkan Zn serta Al; logam terukur naik 15%. Fluks tidak memisahkan Sn dari Pb. Data yang sama mengungkap bahwa solder kasar memuat bahan non-logam yang belum diukur. Rasio Sn/Pb lebih ditentukan oleh jenis *board* dan kondisi tungku daripada oleh fluks, dan pembagian peran di antara keduanya baru dapat dipastikan dengan assay *dross* tungku.
