# Waterfall perubahan model Case 02 (7,5 t solder/bulan)

> Dihasilkan `model/waterfall.py`. Perubahan diterapkan kumulatif, satu per langkah. Langkah 0 mereproduksi model lama (commit c14cef4), langkah 14 sama dengan `output_case02.md` sekarang (keduanya dijaga assert). Langkah 1-7 mengubah base case; langkah 8-14 hanya sebaran Monte Carlo dan kopel S2 (base case tetap). NPV setelah pajak, US$ juta; MC = Monte Carlo 10.000 iterasi, seed 42.

| Langkah | Rec. Sn L2 | NPV L1 | NPV L2 | NPV L3 | Terbaik | Ambang p0 L2 | Silang L1-L2 (t) | Silang L2-L3 (t) | MC: L1 terbaik | MC: L2 terbaik | MC: L3 terbaik | MC: L0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0. Model lama (commit c14cef4) | 87,1% | 1,38 | 1,53 | 1,25 | L2 | 76,5% | 5,0 | 17,6 | 2% | 81% | 16% | 1% |
| 1. Titik desain S2 Metallo + kalibrasi η (B1) | 87,1% | 1,38 | 1,53 | 1,25 | L2 | 76,5% | 5,0 | 17,6 | 2% | 81% | 16% | 1% |
| 2. Cu ke Cu6Sn5 96,6% (B3) | 84,8% | 1,31 | 1,45 | 1,16 | L2 | 75,3% | 5,1 | 17,9 | 4% | 79% | 16% | 2% |
| 3. Sn terikat Fe/Ni 1 kg/kg (B3) | 82,4% | 1,23 | 1,36 | 1,06 | L2 | 74,1% | 5,3 | 18,3 | 6% | 76% | 15% | 3% |
| 4. Lelehan terbawa dross 1,5 kg/kg, median paten (B3) | 69,5% | 0,80 | 0,85 | 0,53 | L2 | 67,0% | 6,3 | 22,0 | 26% | 51% | 7% | 15% |
| 5. Masa naik produksi tahun 1 (B11) | 69,5% | 0,73 | 0,73 | 0,39 | L2 | 66,5% | 7,3 | 28,1 | 52% | 28% | 3% | 17% |
| 6. CAPEX dan operator ikut skala (A4) | 69,5% | 0,73 | 0,73 | 0,39 | L2 | 66,5% | 7,3 | 110,5 | 52% | 28% | 3% | 17% |
| 7. Potongan Pb crude tin (A3) | 69,5% | 0,73 | 0,73 | 0,39 | L2 | 66,5% | 7,3 | 110,5 | 52% | 28% | 3% | 17% |
| 7b. Kredit dross dikalibrasi ke harga lapak US$2,4/kg (riset) | 69,5% | 0,18 | 0,20 | -0,13 | L2 | 58,2% | 7,0 | 93,9 | 34% | 24% | 3% | 39% |
| 8. MC: payable acak bebas per level (A3) | 69,5% | 0,18 | 0,20 | -0,13 | L2 | 58,2% | 7,0 | 93,9 | 33% | 27% | 3% | 37% |
| 9. MC: p0 40-90% (A5) | 69,5% | 0,18 | 0,20 | -0,13 | L2 | 58,2% | 7,0 | 93,9 | 24% | 20% | 2% | 53% |
| 10. MC: CAPEX 0,5-2x, rentang baru lain (B10, B3); tanpa unit pemulihan dross | 69,5% | 0,18 | 0,20 | -0,13 | L2 | 58,2% | 7,0 | 93,9 | 26% | 13% | 3% | 58% |
| 11a. Dari 10: pemulihan dross skenario a (pemisahan solder-dross 80%) = rute usulan | 78,5% | 0,61 | 0,67 | 0,35 | L2 | 65,4% | 6,3 | 76,8 | 33% | 23% | 7% | 37% |
| 11b. Alternatif dari 10: pemulihan dross skenario b (natrium sulfida) | 81,1% | 0,70 | 0,77 | 0,45 | L2 | 67,0% | 6,1 | 72,5 | 33% | 26% | 8% | 33% |
| 12. Dari 11a: MC pemulihan dross 40-90%, CAPEX pemisah, payable L1 55-90% (juri ronde 2) | 78,5% | 0,61 | 0,67 | 0,35 | L2 | 65,4% | 6,3 | 76,8 | 12% | 37% | 7% | 44% |
| 13. Kopel S2: suhu dari tekanan, batas tungku 1.200 °C, Sn kondensat naik dengan suhu; MC tekanan 1-30 Pa | 78,5% | 0,61 | 0,67 | 0,35 | L2 | 65,4% | 6,3 | 76,8 | 15% | 31% | 8% | 46% |
| 14. MC bersyarat p0: p0 dipatok 55% (dari faktur REMIND) = model sekarang | 78,5% | 0,61 | 0,67 | 0,35 | L2 | 65,4% | 6,3 | 76,8 | 26% | 54% | 13% | 7% |

## Kontribusi tiap langkah terhadap NPV L2

| Langkah | ΔNPV L2 (US$ juta) | Δ MC L2 terbaik (poin) | Δ MC L0 (poin) |
|---|---|---|---|
| 1. Titik desain S2 Metallo + kalibrasi η (B1) | 0,00 | 0 | 0 |
| 2. Cu ke Cu6Sn5 96,6% (B3) | -0,08 | -2 | 1 |
| 3. Sn terikat Fe/Ni 1 kg/kg (B3) | -0,09 | -3 | 1 |
| 4. Lelehan terbawa dross 1,5 kg/kg, median paten (B3) | -0,50 | -24 | 12 |
| 5. Masa naik produksi tahun 1 (B11) | -0,12 | -23 | 1 |
| 6. CAPEX dan operator ikut skala (A4) | 0,00 | 0 | 0 |
| 7. Potongan Pb crude tin (A3) | 0,00 | 0 | 0 |
| 7b. Kredit dross dikalibrasi ke harga lapak US$2,4/kg (riset) | -0,53 | -4 | 23 |
| 8. MC: payable acak bebas per level (A3) | 0,00 | 3 | -2 |
| 9. MC: p0 40-90% (A5) | 0,00 | -7 | 16 |
| 10. MC: CAPEX 0,5-2x, rentang baru lain (B10, B3); tanpa unit pemulihan dross | 0,00 | -7 | 5 |
| 11a. Dari 10: pemulihan dross skenario a (pemisahan solder-dross 80%) = rute usulan | 0,47 | 10 | -21 |
| 11b. Alternatif dari 10: pemulihan dross skenario b (natrium sulfida) | 0,56 | 13 | -25 |
| 12. Dari 11a: MC pemulihan dross 40-90%, CAPEX pemisah, payable L1 55-90% (juri ronde 2) | 0,00 | 14 | 7 |
| 13. Kopel S2: suhu dari tekanan, batas tungku 1.200 °C, Sn kondensat naik dengan suhu; MC tekanan 1-30 Pa | 0,00 | -6 | 2 |
| 14. MC bersyarat p0: p0 dipatok 55% (dari faktur REMIND) = model sekarang | 0,00 | 24 | -40 |

## Cek silang terhadap hitungan juri (model lama)

| Uji | Juri | Model |
|---|---|---|
| Payable acak bebas per level: peluang L2 terbaik @7,5 t (E-02) | 62% | 62% (L1 19%, L3 18%, L0 1%) |
| CAPEX S3 ikut skala (eksponen 0,6): silang L2-L3 (E-01) | 36-38 t | 36,2 t (bila S0-S1 juga ikut skala: 36,2 t) |

## Interaksi masa naik produksi dan skala (model sekarang)

| Varian | Silang L1-L2 (t) | Silang L2-L3 (t) | NPV L1 | NPV L2 |
|---|---|---|---|---|
| Model sekarang | 6,3 | 76,8 | 0,61 | 0,67 |
| Operator tetap (eksp_operator 0) | 6,3 | 72,6 | 0,61 | 0,67 |
| Tanpa masa naik produksi | 5,5 | 46,2 | 0,68 | 0,78 |
| Tanpa masa naik produksi, operator tetap | 5,6 | 43,7 | 0,68 | 0,78 |

## Temuan

1. **Lelehan terbawa dross (langkah 4) adalah penurun terbesar.** NPV L2 turun US$0,51 juta, recovery Sn L2 turun 12,9 poin, dan peluang L2 terbaik turun 25 poin. Nilainya 1,5 kg lelehan per kg padatan, median dari paten dross Cu industri (rentang 0,8-2,8). Sumber itu analogi (dross sulfida pada bullion Pb), bukan pengukuran dross Cu6Sn5 di Sn-Pb. Paten Asarco membebaskan lelehan terbawa itu lewat perlakuan natrium sulfida, jadi pemulihan dross (s1_dross_pulih, 40%) adalah tuas perbaikan yang belum dimodelkan.
2. **Masa naik produksi (langkah 5) paling menggeser pilihan L1 lawan L2.** Peluang L2 terbaik turun 23 poin walaupun NPV L2 hanya turun US$0,12 juta. Penyebabnya, L2 diberi porsi tahun 1 yang lebih kecil (35%) daripada L1 (50%). Kedua porsi itu diturunkan dari jadwal peta jalan Lampiran L, bukan dari data, dan jadwal itu sendiri masih dikritik di butir B11.
3. **Titik desain Metallo (langkah 1) tidak mengubah NPV.** Efisiensi tungku dikalibrasi ulang ke 600 kWh/t, dan biaya listrik memang kurang dari 1% nilai Sn. Koreksi suhu penting untuk kebenaran termodinamika, tidak untuk keputusan level.
3b. **Kalibrasi kredit dross ke harga lapak (langkah 7b) adalah penurun terbesar kedua.** Dari 40% ke 11% nilai Sn dross (US$8,8 menjadi US$2,4 per kg dross), NPV L2 turun US$0,53 juta ke US$0,20 juta, dan ambang p0 L2 turun dari 66,5% ke 58,2%. Base p0 55% kini hanya 3 poin di bawah ambang, jadi kelayakan sangat peka terhadap p0 dan harga dross. Pembanding lapak adalah dross oksida di AS, bukan dross Cu6Sn5 di Indonesia.
4. **Skala dan potongan Pb (langkah 6-7) tidak mengubah apa pun pada 7,5 t,** karena keduanya bernilai netral di basis. Skala hanya menggeser titik silang L2-L3 menjauh. Pada varian apa pun titik silang itu ≥28 t solder/bulan, jauh di atas skala brief, sehingga L3 tidak relevan untuk REMIND sekarang.
5. **Perubahan sebaran Monte Carlo (langkah 9-10) menaikkan peluang L0 dari 37% ke 59%.** Kenaikan ini datang dari batas atas p0 90% dan CAPEX 2× yang dipilih tim. Angka 59% mencerminkan pilihan sebaran, bukan temuan tentang proses.
6. **Pemulihan logam dari dross (11a, 11b) memulihkan sebagian besar kelayakan.** Pemisahan solder-dross 80% (US 6.666.370) menaikkan NPV L2 ke US$0,67 juta. Perlakuan natrium sulfida (US 4.033.761) menaikkan ke US$0,77 juta. Pada skala realistis 4,4 t, L1 kembali layak dengan ambang p0 61-63%, bahkan bila dross akhirnya diperlakukan sebagai limbah B3 (59-61%). CAPEX skenario b masih asumsi tim.
8. **Mengacak asumsi kebaruan (langkah 12) menggeser peluang dari L1 ke L2 dan L0.** Payable paduan L1 kini 55-90% (batas bawah = harga lapak solder bersih), pemulihan pemisah dross 40-90%, dan CAPEX pemisah 0,5-2x. Peluang L1 terbaik turun dari 33% ke 12%, L2 naik dari 23% ke 37%, L0 naik dari 37% ke 44%. Base case tidak berubah; yang berubah adalah seberapa yakin rekomendasinya.
9. **Kopel S2 (langkah 13) hampir tidak mengubah keputusan.** Tungku 10 Pa mencapai Pb 1% bila suhu dinaikkan ke ~1.146 °C (masih di bawah batas tungku 1.200 °C); biayanya energi dan sedikit Sn tambahan di kondensat. NPV L2 baru turun di bawah L1 di atas ~27 Pa. Bila tungku 10 Pa dijalankan pada 982 °C tanpa menaikkan suhu, Pb crude 5,5% dan L2 kalah dari L1: suhu operasi, bukan tekanan semata, yang menentukan.
10. **Memakai p0 dari faktur (langkah 14) membalik pesan Monte Carlo pada 7,5 t.** Dengan p0 dipatok 55%, peluang L0 turun dari 46% ke 7% dan L2 terbaik naik dari 31% ke 54%; rata-rata NPV L2 menjadi positif (Lampiran I). Peluang L0 46% sebelumnya terutama berasal dari sebaran p0 40-90% yang dipilih tim, padahal REMIND mengetahui p0-nya sendiri. Pada skala realistis 4,4 t gambarnya lain: walau p0 55%, median NPV L1 sedikit negatif, karena payable paduan dan pemulihan dross condong ke bawah. Di sana alasan "data dulu" adalah payable paduan dan pemisah dross, bukan p0.
7. **Implementasi cocok dengan hitungan juri.** Payable acak bebas memberi 62% (juri 62%). Eksponen CAPEX 0,6 memberi silang L2-L3 36,2 t (juri 36-38 t).

