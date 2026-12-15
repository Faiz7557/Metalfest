<!-- Draf G3. Menjawab Q1 dan Q5. -->

## 1. PENDAHULUAN

*Bab ini menjawab pertanyaan pertama: masalah apa yang diselesaikan dan berapa besarnya. Bagian akhir menyatakan kontribusi kajian.*

### 1.1 Latar belakang

REMIND mengolah limbah elektronik di Kabupaten Tangerang, Banten. *Board* TV dibongkar dengan *dismantling machine furnace*; panas tungku melelehkan sambungan solder sehingga komponen terlepas, dan solder yang terkumpul dijual sebagai solder kasar tanpa diolah [@brief]. Pada skala brief, 300 t *board*/bulan dengan *yield* solder 2,5% menghasilkan 7,5 t solder kasar/bulan. Sampel Y2 dengan fluks berkomposisi 43,39% Sn, 40,05% Pb, 9,86% Al, 4,57% Cu, dan 2,14% Zn+Ca+Ni+Fe [@brief].

Pada harga London Metal Exchange (LME) di brief (Sn US$40.825/t, Pb US$1.786/t), Sn bernilai 96% dari Sn+Pb. Solder kasar 7,5 t/bulan memuat 3.253 kg Sn/bulan, atau 39,0 t/tahun senilai US$1,59 juta. Karena itu, nilai solder kasar hampir seluruhnya ditentukan oleh seberapa banyak Sn yang dapat dijual pada kemurnian yang dibayar pembeli.

REMIND memperoleh pendanaan US$1,3 juta pada Mei 2025 dan merencanakan fasilitas pemurnian hidro- dan pirometalurgi dalam 1–3 tahun [@remind2025]. Keputusan yang dihadapi REMIND bukan apakah Sn dapat dimurnikan, karena semua unit proses yang dibahas di sini sudah dipraktikkan industri. Keputusannya adalah sampai kemurnian berapa investasi itu layak pada skala REMIND, dan data apa yang perlu dimiliki sebelum membangun.

### 1.2 Masalah dalam tiga lapis

Tabel 1.1 memisahkan gejala dari akar masalah. Setiap lapis menentukan satu bagian solusi.

**Tabel 1.1.** Tiga lapis masalah solder kasar REMIND.

| Lapis | Gejala dari data brief | Akar masalah | Bab |
|---|---|---|---|
| Fisik-kimia | Fluks menaikkan logam terukur, tetapi rasio Sn/Pb tetap (1,10 menjadi 1,08) | Sn dan Pb larut sempurna dalam satu fasa cair; pemisahan butuh fasa kedua (uap, kristal, garam, atau oksida) | 2, 3 |
| Kehilangan nilai | Sn/Pb 0,79–1,10, jauh di bawah solder Sn63Pb37 (1,70); Cu 4,6% dan Al 9,9% di solder | Sn teroksidasi lebih dahulu daripada Pb di tungku pembongkar (hipotesis); Cu dari PCB larut ke solder dan mengikat Sn sebagai Cu₆Sn₅ | 2, 4 |
| Keputusan | Brief meminta kemurnian dan skala yang layak, tetapi *payable*, kadar Ag/Sb/As, dan tonase belum terukur | Ketidakpastian pasar lebih besar daripada ketidakpastian fisik; satu NPV tunggal menyesatkan | 5, 6 |

### 1.3 Ukuran masalah

Bila REMIND menerima ~55% nilai Sn terkandung (p0, asumsi tanpa faktur **[TM2]**), nilai yang tertinggal sekitar US$0,72 juta/tahun. Pembanding pasar yang tersedia, lapak skrap Amerika Serikat, membayar solder Sn-Pb bersih ~53–55% nilai Sn terkandung [@rockaway]; umpan REMIND lebih kotor, jadi 55% cenderung batas atas.

Dua angka lain menentukan ukuran masalah. Pertama, kehilangan Sn terbesar di rute pemurnian terjadi di *dross* S1: 608 kg Sn/bulan atau 18,7% Sn umpan, walaupun pemisah *dross* sudah dipasang (Bab 4). Kedua, rasio Sn/Pb yang rendah mengisyaratkan kehilangan Sn di hulu sebesar 28–36% bila solder asal *board* berkomposisi standar (Bab 2.4). Hipotesis ini belum terbukti, tetapi bila benar, nilainya (US$0,61–0,91 juta/tahun Sn terkandung) sebanding dengan seluruh nilai tambah pemurnian hilir.

Risiko yang paling menentukan ukuran manfaat adalah harga Sn. Harga brief berada di rezim harga tinggi sejak 2021; median 2016–2025 hanya ~US$23 ribu/t [@imffred]. Pada harga itu, tidak satu pun level pemurnian layak (Bab 5.4).

### 1.4 Rumusan masalah

Brief meminta empat hal, yang dalam naskah ini dirumuskan sebagai berikut:

1. **RM1.** Apa pengaruh fluks dan kondisi tungku pembongkar terhadap komposisi solder kasar, dan apa yang tidak dapat dilakukan fluks? (Bab 2)
2. **RM2.** Rute dan kondisi operasi apa yang memisahkan Sn dari Pb dan pengotor, dan mengapa rute itu dipilih atas alternatifnya? (Bab 3)
3. **RM3.** Berapa perolehan, kadar, dan kebutuhan energi tiap tahap? (Bab 4)
4. **RM4.** Sampai kemurnian berapa pemurnian layak secara ekonomi, pada skala berapa jawabannya berubah, dan bagaimana keputusan diambil di bawah ketidakpastian? (Bab 5 dan 6)

### 1.5 Tujuan, lingkup, dan batasan

**Tujuan.** Menentukan level produk yang memaksimalkan NPV inkremental REMIND terhadap L0, dengan syarat yang dapat diuji sebelum membangun. Empat level dibandingkan: L1 paduan Sn-Pb lolos ISO 9453 (S0–S1), L2 *crude tin* ~99% Sn (S0–S2), L3 katode ≥99,9% Sn lewat elektrorefining (S0–S3), dan L3v Sn ≥99,85% lewat dua lintasan distilasi vakum (S0–S2 + VD2).

**Lingkup.** Unit pemurnian di lokasi REMIND, batas sistem *gate-to-gate* (solder kasar masuk, produk dan residu keluar), umur proyek 10 tahun, WACC 12% [@brief]. Skala acuan 7,5 t solder/bulan; 4,4 t/bulan (laju historis) dan 30 t/bulan diuji sebagai sensitivitas.

**Batasan.**
- Komposisi brief ternormalisasi; fraksi non-logam diuji 0–20% (Bab 2.6).
- Ag, Sb, Bi, dan As tidak diukur brief; kadarnya diinferensi dan diuji sebagai ambang keputusan.
- *Payable* tiap produk adalah asumsi tanpa kuotasi tertulis **[TM2]**.
- CAPEX berasal dari *listing* dan katalog, setara estimasi AACE Kelas 5 (−50%/+100%) [@aacere].

### 1.6 Kontribusi

Unit proses di sini tidak baru: distilasi vakum, *drossing*, dan elektrorefining sudah dipraktikkan industri [@us938; @us507; @ep409]. Kontribusi kajian ada pada integrasi dan cara memutuskan:

1. **Jawaban kemurnian yang bersyarat dan berangka.** Kurva NPV terhadap kadar Sn per skala, dengan titik silang antarlevel dan harga Sn impas per level (Bab 5).
2. **Kelas LME tanpa elektrolit untuk skala kecil.** Lintasan vakum kedua di tungku S2 yang sama, dipilih dari assay Ag, Sb, dan As dengan anggaran pengotor LME (Bab 3.6).
3. **Kehilangan Sn yang dihitung penuh.** Sn dalam Cu₆Sn₅ dari CALPHAD dan lelehan terbawa dari data industri, beserta pohon opsi pemulihannya (Bab 3.3 dan 5.5).
4. **Aturan keputusan berbasis nilai informasi.** Data mana yang dibeli dahulu, berapa nilainya, dan kapan tidak membangun (Bab 6).
5. **Penjelasan data REMIND sendiri.** Data V1/Y2 dijelaskan lewat oksidasi selektif dan fraksi non-logam, sehingga tuas hulu tanpa CAPEX dapat diuji (Bab 2).

### 1.7 Sistematika

Bab 2 membahas umpan dan fluks (RM1). Bab 3 memilih rute dan kondisi operasi (RM2). Bab 4 menyajikan neraca massa, energi, dan kemurnian (RM3). Bab 5 menjawab sampai kemurnian berapa dan pada skala berapa (RM4). Bab 6 merumuskan aturan keputusan di bawah ketidakpastian. Bab 7 membahas K3, lingkungan, dan perizinan. Bab 8 menyimpulkan. Seluruh asumsi dan tabel rinci ada di Lampiran A–O.
