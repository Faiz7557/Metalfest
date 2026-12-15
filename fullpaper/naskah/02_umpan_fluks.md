<!-- Draf G3. RM1. Menjawab Q1 dan Q2. Sumber: model/output_rm1.md, model/output_case02.md §2b. -->

## 2. KARAKTER UMPAN DAN MEKANISME FLUKS (RM1)

*Bab ini menjawab RM1: apa yang dilakukan fluks pada solder kasar, apa yang tidak dapat dilakukannya, dan apa arti data brief bagi desain rute (Q1, Q2).*

### 2.1 Data brief

Brief memberi komposisi solder kasar dari dua kondisi tungku pembongkar (V1 atau PR-04, dan Y2) serta sampel Y2 tanpa dan dengan fluks [@brief]. Komposisi dilaporkan ternormalisasi ke 100% logam terukur. Brief juga melaporkan perubahan kadar terukur akibat fluks: Sn +26,1%, Pb +28,3%, Al −24,7%, dan Zn −52,8%.

Tiga pengamatan menjadi dasar bab ini:

1. Rasio Sn/Pb hampir tidak berubah oleh fluks (Y2: 1,10 tanpa fluks, 1,08 dengan fluks).
2. Rasio Sn/Pb berubah besar antarkondisi tungku (V1: 0,79; Y2: 1,10).
3. Kenaikan terukur Sn, Pb, dan Al akibat fluks jauh lebih besar daripada kenaikan ternormalisasinya.

### 2.2 Mengapa fluks tidak memisahkan Sn dari Pb

Sn dan Pb larut sempurna dalam fasa cair di atas suhu eutektik 183 °C. Koefisien aktivitas dari MIVM [@tao2000; @gao2018] menunjukkan penyimpangan positif yang kecil (γ_Pb 1,58–1,65 dan γ_Sn 1,09 pada 900–1.100 °C), jauh dari celah kelarutan cair. Tidak ada gaya dorong termodinamika bagi lelehan Sn-Pb untuk terpisah menjadi dua cairan, sehingga fluks klorida atau resin tidak dapat menggeser rasio Sn/Pb.

Yang dilakukan fluks adalah melarutkan kulit oksida pada tetesan solder. Tetesan yang bersih bergabung menjadi lelehan kontinu, sehingga lebih banyak logam terambil dan terukur. Pemisahan Sn dari Pb memerlukan fasa kedua dengan afinitas berbeda: uap (distilasi), kristal (kristalisasi), garam tak larut (PbSO₄ pada elektrorefining), atau oksida selektif. Pilihan di antara keempatnya dibahas di Bab 3.

### 2.3 Basis massa: sampel memuat bahan non-logam

**Tabel 2.1.** Perubahan kadar akibat fluks, terukur dan ternormalisasi.

| Unsur | Perubahan terukur (brief) | Perubahan ternormalisasi | Rasio total logam terukur |
|---|---|---|---|
| Sn | +26,1% | +9,6% | 1,150 |
| Pb | +28,3% | +11,5% | 1,150 |
| Al | −24,7% | −34,6% | 1,151 |

Tiga unsur dengan sifat berbeda memberi rasio yang sama, 1,15 (Tabel 2.1). Artinya, per massa sampel, logam terukur naik 15% dengan fluks. Kenaikan ini hanya mungkin bila sampel tanpa fluks memuat bahan bukan logam, misalnya oksida, residu fluks, dan organik dari *board*, yang besarnya tidak dilaporkan. Komposisi ternormalisasi menyembunyikan fraksi itu.

Akibatnya, neraca massa yang memperlakukan 7,5 t solder kasar sebagai 100% logam melebihkan Sn umpan. Model memuat parameter fraksi non-logam (`x_nonlogam`, base 0) yang keluar bersama *skim* S0. Tabel 2.2 menunjukkan kepekaannya.

**Tabel 2.2.** Pengaruh fraksi non-logam pada keputusan (p0 55%).

| Non-logam | Sn umpan (kg/bulan, 7,5 t) | NPV L2 pada 7,5 t (US$ juta) | NPV L1 pada 4,4 t (US$ juta) | Skala min. L1 (t/bulan) | Silang L1–L2 (t/bulan) |
|---|---|---|---|---|---|
| 0% | 3.253 | 0,59 | 0,13 | 3,2 | 5,3 |
| 10% | 2.928 | 0,44 | 0,07 | 3,7 | 5,9 |
| 20% | 2.603 | 0,30 | 0,01 | 4,3 | 6,7 |

Fraksi non-logam 20% memangkas NPV L2 hampir separuh, tetapi level terbaik pada 7,5 t tidak berubah (L3v bila assay lolos, L2 bila tidak). Data yang memutus ketidakpastian ini murah: total analisis sebelum normalisasi, atau kadar oksigen dan *loss on ignition* (LOI) solder kasar **[TM2]**.

### 2.4 Oksidasi selektif: mengapa *dross* kaya Sn

Garis Ellingham (Tabel 2.3, Gambar 2.1) menyusun kestabilan oksida per mol O₂ [@janaf].

**Tabel 2.3.** Energi bebas pembentukan oksida (kJ/mol O₂).

| Oksida | 25 °C | 250 °C | 350 °C | 450 °C |
|---|---|---|---|---|
| 2/3 Al₂O₃ | −1.055 | −1.008 | −987 | −966 |
| 2ZnO | −641 | −596 | −576 | −556 |
| SnO₂ | −516 | −469 | −448 | −428 |
| 2SnO | −504 | −460 | −441 | −422 |
| 2PbO | −379 | −333 | −313 | −293 |
| 2Cu₂O | −296 | −262 | −247 | −232 |

*Gambar 2.1. Diagram Ellingham Al, Zn, Sn, Pb, Cu pada 25–450 °C.* **[GAMBAR BARU: belum dibuat; data dari `model/output_rm1.md` §1]**

Urutan oksidasi dari yang paling mudah adalah Al > Zn > Sn > Pb > Cu. Reaksi tukar

Sn + 2PbO → SnO₂ + 2Pb

memiliki ΔG° = −135 kJ pada 350 °C, sehingga K ≈ 2×10¹¹. Selama masih ada Sn di lelehan, PbO yang terbentuk di permukaan direduksi kembali oleh Sn. Oksida yang menumpuk di permukaan lelehan Sn-Pb pada kesetimbangan adalah oksida Sn. Pengamatan industri sejalan: *dross* solder terutama berupa oksida timah.

Dua akibat bagi desain:
- Setiap kontak lelehan dengan udara memindahkan Sn, bukan Pb, ke *dross*. Pelelehan ulang di S0–S1 harus singkat dan tertutup.
- Zn dan Al teroksidasi sebelum Sn, sehingga keduanya dapat dibuang lewat *drossing* oksidatif tanpa kehilangan Sn besar. Sifat ini dipakai di cabang spesifikasi L1 (Bab 3.4).

### 2.5 Rasio Sn/Pb dan hipotesis kehilangan Sn di hulu

**Tabel 2.4.** Rasio Sn/Pb sampel brief dan solder standar.

| Sampel | Sn/Pb |
|---|---|
| V1 (PR-04) | 0,79 |
| Y2 tanpa fluks | 1,10 |
| Y2 dengan fluks | 1,08 |
| Solder Sn63Pb37 / Sn60Pb40 | 1,70 / 1,50 |

Fluks menggeser rasio 0,02, sedangkan kondisi tungku menggesernya 0,31 (Tabel 2.4). Penjelasan yang konsisten dengan Bab 2.4 adalah oksidasi selektif Sn di tungku pembongkar: makin tinggi suhu atau makin lama kontak dengan udara, makin banyak Sn yang masuk *dross* tungku, sementara Pb tetap di lelehan.

**Tabel 2.5.** Besar kehilangan Sn di hulu bila hipotesis oksidasi selektif benar (7,5 t solder/bulan).

| Pembanding | Sn hilang | Sn (kg/bulan) | Nilai Sn terkandung (US$ juta/tahun) |
|---|---|---|---|
| Kondisi V1 terhadap Y2 | 28% | 926 | 0,45 |
| Y2 dengan fluks terhadap solder asal Sn60Pb40 | 28% | 1.251 | 0,61 |
| Y2 dengan fluks terhadap solder asal Sn63Pb37 | 36% | 1.860 | 0,91 |

Hipotesis ini belum terbukti. Rasio rendah juga dapat berasal dari solder kaya Pb pada komponen tertentu atau dari campuran jenis *board* yang berbeda. Dua data membedakan keduanya: assay Sn dan Pb pada *dross* tungku pembongkar, dan keterangan beda kondisi V1 dan Y2 (suhu, waktu tahan, jenis *board*, jenis dan dosis fluks) **[TM2]**.

Bila hipotesis benar, tuas termurah ada di hulu: menurunkan suhu tungku pembongkar, memperpendek kontak udara, atau menutup lelehan dengan fluks. Tuas ini tidak memerlukan CAPEX pemurnian. Suhu lebih rendah juga mengurangi pelarutan Cu dari PCB; penurunan Cu umpan 25% saja menaikkan NPV L2 sebesar US$222 ribu karena Sn yang terikat Cu₆Sn₅ berkurang (Bab 5.5).

### 2.6 Zn dan unsur yang tidak terukur

Brief hanya memberi Zn+Ca+Ni+Fe gabungan (2,14%) dan perubahan Zn terukur −52,8% akibat fluks. Bila unsur lain dalam kelompok itu hanya terencerkan, porsi Zn dalam kelompok itu 28–50%, yaitu ~0,6–1,1% solder. Zn larut dalam Sn (eutektik Sn-Zn ~9% Zn), sehingga tidak ikut *dross* padat S1. Akibatnya, paduan S1 mengandung ~0,56% Zn, jauh di atas batas ISO 9453 sebesar 0,001% [@iso9453]. Pada S2, Zn menguap bersama Pb ke kondensat.

Ag, Sb, Bi, dan As tidak diukur. Rasio Sn/Pb 1,08 menunjukkan umpan hampir seluruhnya solder Sn-Pb, bukan solder bebas Pb ber-Ag; base Ag 0,02% diambil dari satu lot solder 60/40 bekas (179 ppm Ag) [@ferrell1976]. Bab 3.6 menunjukkan bahwa kadar keempat unsur ini menentukan teknologi tahap akhir, bukan sekadar kredit tambahan.

### 2.7 Jawaban RM1

1. Fluks membersihkan kulit oksida sehingga tetesan solder bergabung; logam terukur naik ~15%. Fluks tidak memisahkan Sn dari Pb, karena keduanya satu fasa cair.
2. Data fluks yang sama membuktikan bahwa solder kasar memuat bahan non-logam yang belum diukur; neraca massa harus memuat parameter itu.
3. Rasio Sn/Pb lebih ditentukan kondisi tungku pembongkar daripada fluks. Oksidasi selektif Sn adalah hipotesis terkuat, dan nilainya sebesar nilai tambah pemurnian hilir. Hipotesis ini diuji di Fase 0, bukan diasumsikan.
4. Zn larut dan tidak terbuang di S1, sehingga L1 memerlukan langkah spesifikasi tersendiri.
