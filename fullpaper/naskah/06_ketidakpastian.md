<!-- Draf G3. RM4 bagian ketidakpastian. Menjawab Q4 dan Q5. Sumber: model/output_case02.md §9.1–§9.8, §10. -->

## 6. KETIDAKPASTIAN DAN ATURAN KEPUTUSAN (RM4)

*Bab ini menjawab bagian kedua RM4: level mana yang dipilih bila banyak parameter belum terukur, data mana yang dibeli dahulu, dan kapan tidak membangun (Q4, Q5).*

### 6.1 Metode

Sebanyak 29 parameter tak pasti diberi sebaran segitiga, kecuali tekanan S2 (log-seragam 1–30 Pa), lalu ditarik 10.000 kali per skala (Lampiran I). p0 dipatok pada 55% karena REMIND dapat membacanya dari faktur; kepekaannya dihitung terpisah. Tiga keluaran dipakai:
- **Keputusan menurut rata-rata**: level dengan rata-rata NPV tertinggi.
- **Indeks Sobol orde-1**: porsi varians NPV yang dijelaskan satu parameter.
- **EVPI dan EVPPI**: kenaikan harapan NPV bila semua parameter, atau satu parameter, diketahui pasti sebelum memilih level. Estimasi memakai *binning* 20 *bin*; parameter acak (*dummy*) memberi EVPPI 0, jadi nilai positif bukan derau.

Bila indeks Sobol besar tetapi EVPPI kecil, parameter itu menentukan besar NPV tetapi tidak mengubah pilihan level. Perbedaan ini memisahkan data yang perlu diukur sebelum membangun dari data yang cukup dipantau setelah beroperasi.

### 6.2 Hasil Monte Carlo

**Tabel 6.1.** Monte Carlo per skala (p0 55%, 10.000 iterasi; NPV dalam US$ juta).

| Skala | Level | Rata-rata NPV | P10 / P90 | Peluang NPV > 0 | Peluang jadi terbaik |
|---|---|---|---|---|---|
| 7,5 t | L1 | −0,07 | −0,66 / 0,45 | 47% | 13% |
| | **L2** | **0,25** | −0,15 / 0,64 | **81%** | **45%** |
| | L3v | 0,14 | −0,25 / 0,52 | 69% | 10% |
| | L3 | 0,16 | −0,30 / 0,61 | 67% | 20% |
| 4,4 t | L1 | −0,20 | −0,54 / 0,11 | 23% | 18% |
| | L2 | −0,14 | −0,41 / 0,12 | 26% | 16% |
| 30 t | L2 | 3,36 | 1,95 / 4,75 | 98% | 21% |
| | **L3** | **3,93** | 2,44 / 5,43 | 100% | **65%** |

*Gambar 6.1. Sebaran NPV per level pada 7,5 t (`EA/lampiran/gambar/ketidakpastian.png`).*

Pada 7,5 t, L2 dipilih menurut rata-rata dengan peluang NPV positif 81%; peluang tidak ada level layak 12% (Tabel 6.1). L3v, yang tertinggi secara deterministik, hanya terbaik di 10% iterasi karena sebagian besar tarikan Ag dan Sb membuat produknya di luar spesifikasi. Inilah alasan tesis naskah ini menempatkan L2 sebagai inti dan L3v sebagai tambahan bersyarat. Pada 4,4 t, tidak ada level dengan rata-rata positif; peluang L0 terbaik 61%. Pada 30 t, L3 unggul karena kredit Ag di *slime* tumbuh dengan skala.

**Kepekaan terhadap p0.** Pada 7,5 t, L2 tetap pilihan rata-rata untuk p0 40–55%. Pada p0 60%, L0 menjadi pilihan rata-rata dengan peluang 43%. Pada 4,4 t, L2 rata-rata positif hanya bila p0 ≤50%. Jadi p0 dari faktur adalah data pertama yang harus dibaca.

### 6.3 Harga Sn dan *payable* berkorelasi

**Tabel 6.2.** Keputusan menurut rezim harga Sn (4.000 iterasi per baris).

| Sebaran harga Sn (min/modus/maks, US$/t) | Keputusan rata-rata pada 7,5 t | Peluang L0 pada 7,5 t | Keputusan rata-rata pada 4,4 t |
|---|---|---|---|
| Jangka pendek, base (36.000/40.825/49.000) | L2, US$0,25 juta | 11% | L0 |
| Rezim 2021–2026 (25.912/31.383/55.360) | L2, US$0,14 juta | 23% | L0 |
| Historis 2016–2025 (17.853/23.029/32.554) | **L0** | **67%** | L0 |

Pada sebaran harga sepuluh tahun, tidak satu pun level layak menurut rata-rata, bahkan pada 7,5 t (Tabel 6.2). Proyeksi harga lembaga internasional pernah meleset jauh (proyeksi 2026 US$41 ribu/t, realisasi ~51 ribu/t), sehingga tidak dipakai sebagai pusat sebaran [@imffred]. Implikasinya, harga Sn harus menjadi gerbang keputusan sendiri, setara p0: keputusan membangun diambil hanya bila harga pada saat keputusan, dan harga kontrak yang dapat dikunci, berada di atas harga impas level itu dengan margin.

*Payable* antarlevel kemungkinan bergerak bersama, karena pasar yang melebarkan diskon cenderung melakukannya untuk semua produk. Dengan kopula Gauss satu faktor, korelasi ρ = 0,9 hampir tidak mengubah keputusan: L2 tetap pilihan pada 7,5 t, dan EVPI turun dari US$113 ribu ke US$96 ribu.

### 6.4 Data mana yang mengubah keputusan

**Tabel 6.3.** Parameter dengan EVPPI terbesar (US$).

| Parameter | EVPPI 4,4 t | EVPPI 7,5 t | EVPPI 30 t | Sobol NPV L3v pada 7,5 t |
|---|---|---|---|---|
| *Payable* paduan L1 | 13.456 | 22.799 | 0 | 0,00 |
| ΔT S2 di atas kesetimbangan | 0 | 21.517 | 0 | 0,00 |
| Kadar Ag umpan | 0 | 21.485 | 68.422 | 0,04 |
| Tekanan tungku S2 | 0 | 11.201 | 0 | 0,00 |
| Pengali CAPEX | 3.840 | 5.610 | 0 | 0,31 |
| *Payable* *crude tin* | 0 | 5.554 | 0 | 0,00 |
| Pemulihan pemisah *dross* | 0 | 1.289 | 0 | 0,16 |
| Kredit *dross* | 0 | 0 | 0 | 0,16 |

EVPI semua parameter: US$46 ribu (4,4 t), US$112 ribu (7,5 t), dan US$177 ribu (30 t). EVPPI tidak aditif.

Tabel 6.3 memisahkan dua jenis ketidakpastian. CAPEX, pemulihan pemisah, dan kredit *dross* menjelaskan sebagian besar varians NPV, tetapi hampir tidak mengubah level yang dipilih. Sebaliknya, *payable* paduan, ΔT tungku, kadar Ag, dan tekanan tungku hampir tidak menggerakkan NPV L3v, tetapi menentukan level. Pada skala kecil, satu data menguasai keputusan: kuotasi *payable* paduan. Pada 7,5 t, tiga data setara: kuotasi paduan, jaminan kinerja tungku (ΔT dan tekanan), dan assay Ag. Pada 30 t, assay Ag menentukan L3 atau L2.

**Tornado.** Rentang NPV L3v terbesar pada 7,5 t berasal dari p0 (US$1,89 juta antara p0 40% dan 70%), pengali CAPEX (0,78), pemulihan pemisah *dross* (0,57), kredit *dross* (0,48), harga Sn 36–49 ribu (0,47), dan variasi umpan V1–Y2 (0,39). Energi, susut pajak, dan jam pemanasan tungku masing-masing di bawah US$0,03 juta (Lampiran I).

### 6.5 Nilai data Fase 0

**Tabel 6.4.** Nilai data Fase 0 dengan aturan uji gabungan (US$ ribu).

| Skala | Bangun sekarang | Fase 0 lalu uji gabungan | Informasi sempurna | Nilai data Fase 0 | Peluang membangun | Peluang rugi bila membangun |
|---|---|---|---|---|---|---|
| 7,5 t | 251 | 331 | 362 | 80 | 89% | 6% |
| 4,4 t | 0 | 38 | 46 | 38 | 37% | 14% |

Fase 0 mengukur besaran yang dapat diukur sebelum membangun: *payable* tiap produk, pemulihan pemisah *dross* dan lelehan terbawa (uji 50–100 kg), harga *dross*, penawaran CAPEX, tekanan tungku yang dijamin, kadar Ag, dan variasi umpan. Nilai data Fase 0 adalah batas atas biaya Fase 0 yang masih menguntungkan: US$80 ribu pada 7,5 t dan US$38 ribu pada 4,4 t (Tabel 6.4). Pada laju historis, membangun L1 tanpa data memberi peluang NPV negatif 77%; dengan Fase 0 dan uji gabungan, peluang rugi bila membangun turun ke 14%. Angka ini batas bawah, karena Fase 0 dianggap mengukur tanpa galat.

### 6.6 Gerbang keputusan

*Gambar 6.2. Aturan keputusan bergerbang (`EA/lampiran/gambar/pohon_keputusan.png`).* **[Perlu diperbarui: tambah cabang VD2 (G2v) dan gerbang harga Sn]**

Setiap gerbang adalah satu uji gabungan: bangun bila NPV ≥ 0 setelah semua data Fase 0 dimasukkan sekaligus. Ambang yang dihitung satu per satu tidak boleh digabung dengan "dan". Contohnya, pada 4,4 t, *payable* paduan 80,8% dan pemulihan 59%, masing-masing tepat di ambangnya, bersama memberi NPV L1 −US$0,12 juta.

| Gerbang | Sebelum | Uji | Data |
|---|---|---|---|
| G0a | Dokumen lingkungan | Data Fase 0 cukup untuk NPV L1 ≥ 0 setelah biaya dokumen | Faktur p0, tonase, uji lab pemisah, assay |
| G0 | Konstruksi L1 | NPV L1 ≥ 0 dengan semua data Fase 0 | Kuotasi paduan, pemulihan uji, harga *dross*, penawaran CAPEX |
| G1 | Tungku S2 (L2) | NPV L2 ≥ NPV L1; selisih *payable* *crude tin*–paduan ≥ angka impas skala operasi | Kuotasi *crude tin* dari uji distilasi pada tekanan jaminan vendor |
| G2v | VD2 (L3v) | Sb ≤0,10%, As ≤0,017%, Ag ≤~0,04% di umpan; uji VD2 lolos LME | Assay ICP-OES tiga sampel; uji distilasi kedua |
| G2 | S3 (L3) | Ag ≥ ambang skala operasi, atau skala ≥46 t | Assay Ag; tonase |
| Gh | Setiap gerbang | Harga Sn saat keputusan > harga impas level itu dengan margin | Harga LME dan kontrak yang dapat dikunci |

Gerbang Gh baru ditambahkan di Full Paper. Gerbang ini tidak ada di EA karena harga Sn baru diuji pada rezim historis di gelombang 2.

### 6.7 Jawaban RM4 di bawah ketidakpastian

Di bawah ketidakpastian sekarang, REMIND sebaiknya tidak membangun sebelum Fase 0. Pada 7,5 t, setelah Fase 0, pilihan menurut rata-rata adalah L2 (peluang NPV positif 81%). VD2 ditambahkan bila assay lolos, dan elektrorefining hanya bila Ag tinggi atau skala puluhan ton. Data yang dibeli dahulu adalah faktur p0, kuotasi *payable* paduan dan *crude tin*, jaminan kinerja tungku, serta assay Ag, Sb, dan As. Harga Sn menjadi gerbang setara p0, karena pada sebaran harga 2016–2025 tidak ada level yang layak.
