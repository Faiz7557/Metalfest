# Output analisis RM1: flux, oksidasi selektif, dan data V1 ke Y2

> Dihasilkan `model/analisis_rm1.py`. Data termokimia 298 K (NIST-JANAF dan CODATA; ΔfG° PbO, Al₂O₃, Cu₂O cocok dengan JANAF dalam 0,5 kJ/mol), garis Ellingham dH − T·dS.

## 1. Garis Ellingham (kJ per mol O₂)

| Oksida | 25 °C | 250 °C | 350 °C | 450 °C |
|---|---|---|---|---|
| 2/3Al2O3 | -1055 | -1008 | -987 | -966 |
| 2ZnO | -641 | -596 | -576 | -556 |
| SnO2 | -516 | -469 | -448 | -428 |
| 2SnO | -504 | -460 | -441 | -422 |
| 2PbO | -379 | -333 | -313 | -293 |
| 2Cu2O | -296 | -262 | -247 | -232 |

Urutan oksidasi (paling mudah dahulu): Al > Zn > Sn > Pb > Cu. Reaksi tukar Sn + 2PbO → SnO₂ + 2Pb pada 350 °C: ΔG = -135 kJ, K = 2,2e+11. Dengan a_Pb ≈ 0,5 dan oksida murni, PbO baru stabil bila a_Sn < 1e-12: selama masih ada Sn di lelehan, PbO yang terbentuk direduksi kembali oleh Sn. Oksida yang terbentuk di permukaan lelehan Sn-Pb pada kesetimbangan adalah oksida Sn. Zn dan Al teroksidasi lebih dahulu daripada Sn, sehingga keduanya dapat dibuang lewat drossing oksidatif.

## 2. Basis massa: total logam terukur naik 15% dengan flux

| Unsur | Perubahan terukur (brief) | Perubahan ternormalisasi | Rasio total logam terukur |
|---|---|---|---|
| Sn | +26,1% | +9,6% | 1,150 |
| Pb | +28,3% | +11,5% | 1,150 |
| Al | -24,7% | -34,6% | 1,151 |

Tiga unsur memberi rasio yang sama (1,15): per massa sampel, logam terukur naik 15% dengan flux. Sampel memuat bahan non-logam (oksida, residu flux, organik) yang besarnya tidak diberikan brief; komposisi ternormalisasi menyembunyikannya. Neraca massa perlu parameter fraksi non-logam (S-02).

## 3. Inferensi kadar Zn di umpan

Brief hanya memberi Zn+Ca+Ni+Fe gabungan (2,14% dengan flux) dan perubahan Zn terukur −52,8%. Bila unsur lain di kelompok itu berubah dengan rasio ternormalisasi r:

| r unsur lain | Porsi Zn tanpa flux | Porsi Zn dengan flux | Zn di solder (dengan flux) |
|---|---|---|---|
| 0,65 | 38% | 28% | 0,60% |
| 0,75 | 56% | 41% | 0,88% |
| 0,87 | 68% | 50% | 1,06% |

r = 0,87 berarti unsur lain tidak berubah terhadap massa sampel (hanya pengenceran). Zn di umpan sekitar 0,6–1,1%: larut dalam Sn (eutektik Sn-Zn ~9% Zn), jadi tidak ikut dross padat S1.

## 4. Rasio Sn/Pb: tungku pembongkar mengubah rasio jauh lebih besar daripada flux

| Sampel | Sn/Pb |
|---|---|
| V1 (PR-04, kondisi dasar) | 0,79 |
| Y2 tanpa flux | 1,10 |
| Y2 dengan flux | 1,08 |
| PCB TV CRT 1980–2005 | 1,34 |
| Residu shredder TV LCD | 0,76 |
| Solder Sn63Pb37 / Sn60Pb40 | 1,70 / 1,50 |

Hipotesis oksidasi selektif: bila Pb pulih penuh dan perubahan rasio berasal dari Sn yang masuk dross tungku pembongkar. Baris pertama adalah besar efek kondisi tungku (Sn yang lebih sedikit terkutip bila REMIND beroperasi pada kondisi V1 dibanding Y2). Tiga baris berikutnya adalah Sn yang hilang di hulu pada operasi sekarang menurut tiga anggapan rasio asal.

| Skenario | Sn hilang | Sn (kg/bulan, 7,5 t) | Nilai Sn terkandung (US$ juta/th) |
|---|---|---|---|
| Kondisi V1 terhadap Y2 (efek kondisi tungku) | 28% | 926 | 0,45 |
| Y2 flux terhadap solder asal Sn60Pb40 | 28% | 1.251 | 0,61 |
| Y2 flux terhadap solder asal Sn63Pb37 | 36% | 1.860 | 0,91 |
| Y2 flux terhadap PCB TV CRT utuh | 19% | 760 | 0,37 |

Hipotesis ini belum terbukti dan bukan satu-satunya penjelasan. Tiga bukti tandingan: (1) PCB TV utuh sendiri memiliki Sn/Pb 1,34 (CRT) dan 0,76 (LCD), sehingga V1 dan Y2 berada di dalam rentang variasi jenis board; (2) Zn lebih mudah teroksidasi daripada Sn tetapi masih tersisa ~0,6–1,1% di solder; (3) kehilangan 28–36% berarti 1,6–2,4 t SnO₂/bulan, aliran yang seharusnya terlihat di lantai pabrik. Angka terhadap Sn63Pb37 karena itu batas atas. Yang membedakan adalah assay Sn dan Pb di dross tungku pembongkar dan keterangan beda kondisi V1/Y2 dari REMIND.
