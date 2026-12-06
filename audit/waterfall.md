# Waterfall perubahan model Case 02 (7,5 t solder/bulan)

> Dihasilkan `model/waterfall.py`. Perubahan diterapkan kumulatif, satu per langkah. Langkah 0 mereproduksi model lama (commit c14cef4), langkah 10 sama dengan `output_case02.md` sekarang (keduanya dijaga assert). Langkah 1-7 mengubah base case; langkah 8-10 hanya sebaran Monte Carlo. NPV setelah pajak, US$ juta; MC = Monte Carlo 10.000 iterasi, seed 42.

| Langkah | Rec. Sn L2 | NPV L1 | NPV L2 | NPV L3 | Terbaik | Ambang p0 L2 | Silang L1-L2 (t) | Silang L2-L3 (t) | MC: L1 terbaik | MC: L2 terbaik | MC: L3 terbaik | MC: L0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0. Model lama (commit c14cef4) | 87,1% | 1,38 | 1,53 | 1,25 | L2 | 76,5% | 5,0 | 17,6 | 2% | 81% | 16% | 1% |
| 1. Titik desain S2 Metallo + kalibrasi η (B1) | 87,1% | 1,38 | 1,53 | 1,25 | L2 | 76,5% | 5,0 | 17,6 | 2% | 81% | 16% | 1% |
| 2. Cu ke Cu6Sn5 96,6% (B3) | 84,8% | 1,31 | 1,45 | 1,16 | L2 | 75,3% | 5,1 | 17,9 | 4% | 79% | 16% | 2% |
| 3. Sn terikat Fe/Ni 1 kg/kg (B3) | 82,4% | 1,23 | 1,36 | 1,06 | L2 | 74,1% | 5,3 | 18,3 | 6% | 76% | 15% | 3% |
| 4. Lelehan terbawa dross 1 kg/kg (B3) | 73,8% | 0,95 | 1,02 | 0,71 | L2 | 69,4% | 5,9 | 20,6 | 18% | 62% | 10% | 10% |
| 5. Masa naik produksi tahun 1 (B11) | 73,8% | 0,86 | 0,88 | 0,55 | L2 | 68,8% | 6,9 | 26,5 | 45% | 39% | 5% | 11% |
| 6. CAPEX dan operator ikut skala (A4) | 73,8% | 0,86 | 0,88 | 0,55 | L2 | 68,8% | 6,9 | 96,9 | 45% | 39% | 5% | 11% |
| 7. Potongan Pb crude tin (A3) | 73,8% | 0,86 | 0,88 | 0,55 | L2 | 68,8% | 6,9 | 96,9 | 45% | 39% | 5% | 11% |
| 8. MC: payable acak bebas per level (A3) | 73,8% | 0,86 | 0,88 | 0,55 | L2 | 68,8% | 6,9 | 96,9 | 45% | 41% | 5% | 10% |
| 9. MC: p0 40-90% (A5) | 73,8% | 0,86 | 0,88 | 0,55 | L2 | 68,8% | 6,9 | 96,9 | 36% | 33% | 4% | 26% |
| 10. MC: CAPEX 0,5-2x, dross 0-0,6, rentang baru lain (B10, B3) = model sekarang | 73,8% | 0,86 | 0,88 | 0,55 | L2 | 68,8% | 6,9 | 96,9 | 39% | 21% | 5% | 35% |

## Kontribusi tiap langkah terhadap NPV L2

| Langkah | ΔNPV L2 (US$ juta) | Δ MC L2 terbaik (poin) | Δ MC L0 (poin) |
|---|---|---|---|
| 1. Titik desain S2 Metallo + kalibrasi η (B1) | 0,00 | 0 | 0 |
| 2. Cu ke Cu6Sn5 96,6% (B3) | -0,08 | -2 | 1 |
| 3. Sn terikat Fe/Ni 1 kg/kg (B3) | -0,09 | -3 | 1 |
| 4. Lelehan terbawa dross 1 kg/kg (B3) | -0,33 | -13 | 7 |
| 5. Masa naik produksi tahun 1 (B11) | -0,14 | -23 | 1 |
| 6. CAPEX dan operator ikut skala (A4) | 0,00 | 0 | 0 |
| 7. Potongan Pb crude tin (A3) | 0,00 | 0 | 0 |
| 8. MC: payable acak bebas per level (A3) | 0,00 | 2 | -2 |
| 9. MC: p0 40-90% (A5) | 0,00 | -7 | 17 |
| 10. MC: CAPEX 0,5-2x, dross 0-0,6, rentang baru lain (B10, B3) = model sekarang | 0,00 | -13 | 9 |

## Cek silang terhadap hitungan juri (model lama)

| Uji | Juri | Model |
|---|---|---|
| Payable acak bebas per level: peluang L2 terbaik @7,5 t (E-02) | 62% | 62% (L1 19%, L3 18%, L0 1%) |
| CAPEX S3 ikut skala (eksponen 0,6): silang L2-L3 (E-01) | 36-38 t | 36,2 t (bila S0-S1 juga ikut skala: 36,2 t) |

## Interaksi masa naik produksi dan skala (model sekarang)

| Varian | Silang L1-L2 (t) | Silang L2-L3 (t) | NPV L1 | NPV L2 |
|---|---|---|---|---|
| Model sekarang | 6,9 | 96,9 | 0,86 | 0,88 |
| Operator tetap (eksp_operator 0) | 6,9 | 91,6 | 0,86 | 0,88 |
| Tanpa masa naik produksi | 5,9 | 53,2 | 0,95 | 1,02 |
| Tanpa masa naik produksi, operator tetap | 5,9 | 50,2 | 0,95 | 1,02 |

## Temuan

1. **Lelehan terbawa dross (langkah 4) adalah penurun terbesar.** NPV L2 turun US$0,33 juta, recovery Sn L2 turun 8,6 poin, dan peluang L2 terbaik turun 13 poin. Parameternya (1 kg lelehan per kg padatan) masih asumsi tim tanpa sumber, jadi bagian B rencana (literatur) paling berpengaruh.
2. **Masa naik produksi (langkah 5) paling menggeser pilihan L1 lawan L2.** Peluang L2 terbaik turun 23 poin walaupun NPV L2 hanya turun US$0,14 juta. Penyebabnya, L2 diberi porsi tahun 1 yang lebih kecil (35%) daripada L1 (50%). Kedua porsi itu diturunkan dari jadwal peta jalan Lampiran L, bukan dari data, dan jadwal itu sendiri masih dikritik di butir B11.
3. **Titik desain Metallo (langkah 1) tidak mengubah NPV.** Efisiensi tungku dikalibrasi ulang ke 600 kWh/t, dan biaya listrik memang kurang dari 1% nilai Sn. Koreksi suhu penting untuk kebenaran termodinamika, tidak untuk keputusan level.
4. **Skala dan potongan Pb (langkah 6-7) tidak mengubah apa pun pada 7,5 t,** karena keduanya bernilai netral di basis. Skala hanya menggeser titik silang L2-L3 menjauh. Pada varian apa pun titik silang itu ≥36 t solder/bulan, jauh di atas skala brief, sehingga L3 tidak relevan untuk REMIND sekarang.
5. **Perubahan sebaran Monte Carlo (langkah 9-10) menaikkan peluang L0 dari 10% ke 35%.** Kenaikan ini datang dari batas atas p0 90% dan CAPEX 2× yang dipilih tim. Angka 35% mencerminkan pilihan sebaran, bukan temuan tentang proses.
6. **Implementasi cocok dengan hitungan juri.** Payable acak bebas memberi 62% (juri 62%). Eksponen CAPEX 0,6 memberi silang L2-L3 36,2 t (juri 36-38 t).

