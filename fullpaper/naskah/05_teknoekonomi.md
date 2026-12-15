<!-- Draf G3. RM4 bagian deterministik. Menjawab Q3 dan Q4. Sumber: model/output_case02.md §5, §5c–§5g, §6, §7, §8. -->

## 5. TEKNO-EKONOMI: SAMPAI KEMURNIAN BERAPA (RM4)

*Bab ini menjawab bagian deterministik RM4: berapa nilai tiap level, sampai kemurnian berapa pemurnian layak, dan pada skala dan harga berapa jawabannya berubah (Q3, Q4).*

### 5.1 Basis perhitungan

Seluruh ekonomi bersifat inkremental terhadap L0, yaitu solder kasar dijual pada p0 = 55% nilai Sn. Pendapatan tiap level mencakup Sn, Pb (kondensat atau paduan), kredit *dross* S1, dan Ag pada *slime* L3. *Payable* Sn diasumsikan 85% (L1), 93% (L2), dan 98% (L3, L3v), dari biaya pengolahan konsentrat Sn ~3–4% nilai logam; semuanya tanpa kuotasi tertulis **[TM2]**. Pb dibayar 60% LME pada paduan dan 70% pada kondensat.

Parameter keuangan:
- PPh badan 22% [@uu7].
- Susut garis lurus 16 tahun, Kelompok 3 [@pmk72]; Kelompok 2 (8 tahun) diuji di tornado.
- Modal kerja satu bulan pendapatan L0.
- Masa naik produksi tahun pertama: L1 50%, L2 35%, L3 dan L3v 25%.
- Harga dan biaya datar dengan WACC 12% dibaca nominal, sehingga base konservatif (Bab 5.7).
- Upah operator Rp5,4 juta/bulan [@brief] di atas UMK Kabupaten Tangerang 2026 [@kepgub703], 13 bulan gaji, BPJS 11% [@bpjs].

**CAPEX per alat.** CAPEX disusun per blok dari *listing* dan katalog vendor, dengan pengali *landed* 1,10–1,12 dan instalasi 2,5–3,0 tanpa bangunan (Lampiran M). Bangunan disewa 400–800 m² pada Rp42.500/m²/bulan, sehingga masuk OPEX. Estimasi ini setara AACE Kelas 5 (−50%/+100%) [@aacere], sama dengan rentang pengali CAPEX di Monte Carlo. Kelas 4 baru sah setelah kuotasi vendor dan *layout*.

**Tabel 5.1.** CAPEX terpasang per level (US$ ribu).

| Level | CAPEX angka bulat (versi EA) | CAPEX rinci | di antaranya K3 | Sewa bangunan (US$ ribu/tahun) |
|---|---|---|---|---|
| L1 | 142 | 212 | 120 | 11,2 |
| L2 | 332 | 408 | 160 | 16,7 |
| L3v | 382 | 477 | 160 | 16,7 |
| L3 | 632 | 630 | 185 | 22,3 |

Selisih terbesar antara estimasi EA dan estimasi rinci adalah K3 dan lingkungan: LEV dan *baghouse* untuk *kettle* dan tungku S2, ruang ganti dan cuci untuk higiene Pb, XRF genggam, dan *scrubber* kabut asam untuk S3. Pos ini senilai US$120–185 ribu per level dan merupakan syarat izin, tetapi tidak ada di estimasi awal (Tabel 5.1). Komponen alat proses justru turun karena estimasi lama memakai faktor 4× FOB yang sudah memuat bangunan.

### 5.2 Hasil kasus dasar

**Tabel 5.2.** Hasil tekno-ekonomi setelah pajak (7,5 t solder/bulan, p0 55%).

| Indikator | L1 | L2 | L3v | L3 |
|---|---|---|---|---|
| CAPEX (US$ ribu) | 212 | 408 | 477 | 630 |
| ΔPendapatan (US$ ribu/tahun) | 263 | 381 | 435 | 433 |
| OPEX (US$ ribu/tahun) | 89 | 126 | 141 | 187 |
| ΔEBITDA (US$ ribu/tahun) | 174 | 255 | 294 | 246 |
| NPV₁₀ setelah pajak (US$ juta) | 0,47 | 0,59 | 0,66 | 0,33 |
| IRR setelah pajak | 40% | 33% | 32% | 21% |
| *Payback* (tahun) | 2,5 | 3,0 | 3,1 | 4,3 |
| Biaya penuh per kg Sn (US$) | 32,59 | 34,50 | 35,71 | 38,68 |
| Penerimaan per kg Sn (US$) | 37,02 | 40,38 | 42,50 | 43,11 |
| Porsi nilai Sn terkandung yang diterima | 72% | 79% | 82% | 82% |
| Ambang p0 (NPV = 0) | 62,1% | 64,2% | 65,5% | 60,3% |

Biaya penuh memuat biaya peluang umpan, yaitu nilai solder kasar yang tidak lagi dijual pada p0. Semua level layak pada asumsi dasar (Tabel 5.2). L3v tertinggi bila assay lolos; L2 tertinggi di antara level yang tidak bersyarat assay. L3 memiliki ΔPendapatan setara L3v, tetapi OPEX dan CAPEX-nya lebih besar, sehingga NPV-nya terendah. Arus kas tahunan ada di Lampiran F.

Porsi nilai Sn yang diterima naik dari ~55% (L0) ke 79% (L2) dan 82% (L3v). Inilah ukuran dampak utama bagi REMIND: ΔEBITDA US$255–294 ribu/tahun.

### 5.3 Sampai kemurnian berapa

**Tabel 5.3.** NPV setelah pajak terhadap kadar Sn produk dan skala (US$ juta).

| Produk | Kadar Sn | 7,5 t | 4,4 t | 15 t | 30 t |
|---|---|---|---|---|---|
| L0 solder kasar | 43,38% | 0 | 0 | 0 | 0 |
| L1 paduan ISO 9453 | 47,81% | 0,47 | **0,13** | 1,33 | 3,12 |
| L2 *crude*, Pb 3% | 96,63% | 0,48 | 0,02 | 1,65 | 4,07 |
| L2 *crude*, Pb 1% (base) | 98,62% | 0,59 | 0,08 | 1,86 | 4,48 |
| L2 *crude*, Pb 0,6% | 99,01% | 0,59 | 0,08 | 1,86 | 4,49 |
| L3v di luar spesifikasi (Sb umpan 0,15%) | 99,81% | 0,41 | −0,07 | 1,62 | 4,11 |
| L3v lolos LME | 99,87% | **0,66** | 0,08 | **2,11** | **5,08** |
| L3 elektrorefining | 99,95% | 0,33 | −0,16 | 1,62 | 4,34 |

*Gambar 5.1. NPV terhadap kadar Sn produk per skala (`EA/lampiran/gambar/kurva_kemurnian.png`).*

Empat pelajaran dari Tabel 5.3 dan Gambar 5.1:
1. **Lompatan nilai ada di pemisahan Pb, bukan di persen terakhir.** Dari L1 ke *crude tin* 1% Pb, kadar naik 51 poin dan NPV naik US$0,12 juta pada 7,5 t. Menurunkan Pb *crude* dari 1% ke 0,6% tidak menambah nilai, karena belum ada kuotasi yang membayar Pb di bawah 1%.
2. **Kemurnian tanpa spesifikasi tidak dibayar.** L3v di luar spesifikasi (99,81% Sn) bernilai lebih rendah daripada *crude tin* 98,62%, karena produk itu dijual setara *crude tin* sementara biayanya lebih besar.
3. **Elektrorefining selalu di bawah L3v** pada keempat skala, karena untuk spesifikasi yang sama ia menambah CAPEX, operator, dan *slime*.
4. **Pada laju historis 4,4 t, optimum turun ke L1.** CAPEX tungku S2 tidak ikut mengecil dengan skala, sehingga L2 dan L3v hanya US$0,08 juta.

### 5.4 Harga Sn sebagai gerbang

**Tabel 5.4.** Harga Sn impas (US$/t; parameter lain base).

| Skala | NPV L1 = 0 | NPV L2 = 0 | NPV L3v = 0 | NPV L3 = 0 | L2 = L1 | L3v = L2 |
|---|---|---|---|---|---|---|
| 7,5 t | 19.034 | 22.177 | 22.544 | 30.980 | 28.844 | 25.094 |
| 4,4 t | 30.709 | 36.590 | 37.180 | 48.976 | 49.087 | 41.283 |

Karena L0 juga dibayar per nilai Sn, harga Sn menskalakan pendapatan semua level bersama. Level yang lebih murni hanya unggul di atas harga silangnya. Pada 7,5 t, L2 impas pada US$22,2 ribu/t dan baru mengalahkan L1 di atas US$28,8 ribu/t (Tabel 5.4).

Harga brief (US$40.825/t, 24 November 2026) berada di rezim harga tinggi. Rata-rata tahunan Sn 2016–2025 memiliki P10/P50/P90 US$17,9/23,0/32,6 ribu/t; rezim 2021–2025 berkisar US$25,9–34,1 ribu/t; rata-rata Januari–Oktober 2026 ~US$51 ribu/t [@imffred]. Harga median sepuluh tahun hanya sedikit di atas harga impas L2. Hasil Monte Carlo pada tiap rezim harga dibahas di Bab 6.3.

*Gambar 5.2. Harga Sn impas per level terhadap sebaran harga historis 2016–2026.* **[GAMBAR BARU: belum dibuat; data Tabel 5.4 dan §9.8 model]**

### 5.5 Opsi untuk *dross* S1

*Dross* S1 adalah tempat kehilangan Sn terbesar (608 kg/bulan). Tabel 5.5 menghitung nilai tiap opsi sebagai ΔNPV L2 terhadap base; angka itu adalah batas atas CAPEX tambahan yang masih dibenarkan.

**Tabel 5.5.** Pohon opsi *dross* Cu₆Sn₅ S1 (7,5 t solder/bulan).

| Opsi | Sn di *dross* (kg/bulan) | NPV L2 (US$ juta) | ΔNPV L2 (US$ ribu) | Dasar |
|---|---|---|---|---|
| Tanpa pemisah (pengepresan 40%) | 880 | 0,16 | −430 | asumsi |
| a. Pemisah solder-*dross* 80% (base) | 608 | 0,59 | 0 | [@us370] |
| a + pemisahan kristal lebih baik (terbawa 0,5 kg/kg) | 521 | 0,73 | +141 | asumsi uji; analog *super-gravity* skala 10 g [@metals2022] |
| b. Natrium sulfida (94% lelehan terbawa) | 530 | 0,67 | +88 | [@us761] |
| *Dross* ke *smelter* Sn, *payable* 25% | 608 | 0,75 | +165 | asumsi uji; *payable* tidak publik |
| *Dross* ke *smelter* Sn, *payable* 40% | 608 | 0,93 | +341 | asumsi uji |
| *Dross* ke pengelola B3 (kredit 0 + biaya) | 608 | 0,44 | −144 | [@kemenlh2026] |
| Hulu: Cu umpan −25% | 470 | 0,81 | +222 | arah pasti, besar belum terukur |
| Hulu: Cu umpan −50% | 332 | 1,03 | +444 | idem |

Dua tuas terbesar setelah pemisah *dross* tidak memerlukan CAPEX: menurunkan Cu umpan lewat kondisi tungku pembongkar (Bab 2.5), dan menjual *dross* ke *smelter* Sn alih-alih ke pemanfaat limbah (Tabel 5.5). Keduanya hanya dapat dipastikan dengan data: assay Cu solder pada dua suhu tungku pembongkar dan kuotasi tertulis *smelter* Sn **[TM2]**.

### 5.6 Skala

**Tabel 5.6.** Titik silang skala (p0 55%).

| Kondisi | Skala (t solder/bulan) | Setara *board* (t/bulan) |
|---|---|---|
| L1 layak (NPV = 0) | 3,2 | 128 |
| L3v melampaui L2 (bila lolos LME) | 4,5 | 178 |
| L2 melampaui L1 | 5,3 | 212 |
| L3 melampaui L1 | 9,9 | 397 |
| L3 melampaui L2 | 46,3 (36,5–67,3) | 1.852 |

*Gambar 5.3. Level dengan NPV tertinggi per skala dan p0 (`EA/lampiran/gambar/peta_keputusan.png`).* **[Perlu dibangun ulang: peta lama belum memuat L3v]**

Pada p0 55%, peta keputusan memberi L0 pada 2,5 t, L1 sampai ~5 t, dan L3v dari 7,5 t ke atas bila assay lolos (Gambar 5.3). Titik silang L3–L2 sangat peka terhadap perolehan Sn ke katode: 26,6 t bila 98,5%, 194,5 t bila 96,0%.

**Bila skala lebih kecil.** REMIND mengolah ~3.500 t limbah elektronik dalam 20 bulan, ~175 t/bulan semua jenis [@remind2025]. Bila semuanya *board* TV, solder kasar ~4,4 t/bulan. Pada laju ini L1 optimum (NPV US$0,13 juta), L2 dan L3v hanya US$0,08 juta, dan Monte Carlo memberi peluang tidak ada level layak 61% (Bab 6). Target REMIND 6.000 t/tahun setara ~8,9 t solder/bulan, di atas titik silang L1–L2. Jadi tonase *board* TV yang sebenarnya adalah data skala yang menentukan **[TM2]**.

### 5.7 Basis finansial dan jadwal izin

**Tabel 5.7.** NPV menurut basis finansial (7,5 t, US$ juta).

| Basis | L1 | L2 | L3v |
|---|---|---|---|
| Base: harga datar, WACC 12% | 0,47 | 0,59 | 0,66 |
| Riil konsisten: WACC riil 9,3% (inflasi 2,5%) | 0,57 | 0,74 | 0,83 |
| Nominal konsisten: eskalasi 2,5%/tahun, WACC 12% | 0,55 | 0,72 | 0,81 |
| Dari bulan 0, jalur AMDAL (18 bulan, Rp0,65 miliar) | 0,36 | 0,46 | 0,52 |
| Dari bulan 0, jalur UKL-UPL (9 bulan, Rp0,15 miliar) | 0,42 | 0,53 | 0,60 |

Brief memberi WACC 12% tanpa menyebut riil atau nominal; suku bunga pasar Indonesia nominal, jadi 12% dibaca nominal. Base yang memakai harga datar dengan WACC nominal karena itu konservatif. Penundaan izin dan biaya dokumen menurunkan semua level dengan besar yang hampir sama, sehingga urutan level tidak berubah di kelima basis (Tabel 5.7). Biaya dokumen lingkungan adalah asumsi tim **[TM2]**.

### 5.8 *Payable* yang dibutuhkan

Ambang p0 di Tabel 5.2 menyatakan kapan suatu level tidak layak: bila REMIND sekarang sudah menerima lebih dari ~64% nilai Sn, L2 tidak layak pada 7,5 t. Keunggulan antarlevel juga bergantung pada selisih *payable*. Selisih asumsi L2 atas L1 adalah 8 poin; L2 tetap unggul selama selisih itu ≥5,6 poin pada 7,5 t (8,5 poin pada 5 t, 2,7 poin pada 15 t). Selisih L3v atas L2 cukup 3,6 poin. Aturan yang diturunkan: tungku S2 dibangun hanya bila kuotasi tertulis untuk *crude tin* dan paduan berselisih minimal sebesar angka impas pada skala operasi (gerbang G1, Bab 6).

### 5.9 Jawaban deterministik RM4

Pada 7,5 t solder/bulan dan asumsi dasar, pemurnian layak sampai *crude tin* 98,6% Sn (L2, NPV US$0,59 juta), dan sampai kelas LME 99,88% Sn lewat VD2 bila assay lolos (L3v, US$0,66 juta). Elektrorefining tidak layak dibandingkan keduanya di bawah 46 t/bulan, kecuali Ag umpan ≥0,088%. Jawaban berubah oleh tiga besaran: skala (di bawah ~5 t, L1), harga Sn (di bawah ~US$22 ribu/t, tidak satu pun level layak), dan p0 (di atas ~64%, L2 tidak layak). Ketiganya menjadi gerbang di Bab 6.
