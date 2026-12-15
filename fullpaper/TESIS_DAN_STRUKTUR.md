# F1–F3: Tesis, Skala Acuan, dan Struktur Full Paper Case 02

*Gelombang 3 audit substansi, 16 Desember 2026. Keputusan tim pada tanggal yang sama: tesis memimpin dengan rute dan kemurnian, gerbang sebagai pengaman (S-05); draf ditulis sebagai Markdown per bab di `fullpaper/naskah/`, dikonversi ke DOCX/PDF setelah aturan Full Paper diumumkan di TM2 (1 Januari 2027). Angka dari `model/output_case02.md` gelombang 2 (7,5 t solder/bulan, p0 55%, CAPEX rinci termasuk K3).*

---

## F1. Satu kalimat jawaban

**Tesis (untuk abstrak dan kesimpulan):**

> Pada skala brief 7,5 t solder/bulan, Sn dari solder kasar *board* TV layak dimurnikan sampai *crude tin* 98,6% Sn melalui *liquation*, *drossing* Cu₆Sn₅ dekat 250 °C dengan pemisah *dross*, dan distilasi vakum pada 982 °C dan 1,2 Pa (L2: NPV setelah pajak US$0,59 juta, IRR 33%). Bila assay umpan memberi Ag, Sb, dan As rendah, lintasan vakum kedua di tungku yang sama menaikkan produk ke kelas LME 99,88% Sn tanpa elektrolit (L3v: US$0,66 juta).

**Kalimat pengaman (wajib menyertai tesis):**

> Keputusan membangun dijaga tiga gerbang: *payable* solder kasar saat ini (p0) di bawah ~64%, harga Sn di atas ~US$22 rb/t, dan kuotasi *crude tin* yang membayar ≥5,6 poin di atas paduan. Elektrorefining hanya unggul bila Ag umpan ≥0,088% atau skala ≥46 t solder/bulan.

**Kenapa L2 inti dan L3v bersyarat, bukan sebaliknya.** Secara deterministik L3v tertinggi (0,66 vs 0,59). Di bawah ketidakpastian sekarang, Monte Carlo memilih L2 menurut rata-rata (US$0,25 juta; peluang NPV > 0 81%), sedangkan L3v terbaik hanya di 10% iterasi karena syarat assay. Jadi naskah tidak boleh menulis "rekomendasi L3v". Rumusan yang dipakai: "bangun S0–S2; tambahkan VD2 bila assay lolos".

**Kalimat yang dilarang di naskah** (sudah dipatahkan model):
- "Elektrorefining diperlukan untuk kelas LME." L3v mencapai LME bila assay lolos; L3 kalah dari L2 di bawah 46 t.
- "Fluks memisahkan Sn dari Pb." Sn/Pb tetap 1,10 ke 1,08.
- "Proyek layak" tanpa syarat harga. Pada sebaran harga 2016–2025 (median US$23 rb/t), L0 terbaik menurut rata-rata.
- "Mengurangi emisi Sn primer." L0 juga didaur ulang pembeli; tidak ada klaim penggantian Sn primer (§4 model).

**Calon judul** (kapital tiap awal kata kecuali kata tugas, sesuai kaidah EA):
1. *Distilasi Vakum Bertahap untuk Pemurnian Timah dari Solder Kasar Board TV: Crude Tin 98,6% pada 7,5 t/Bulan dan Kelas LME Bersyarat Assay* (rekomendasi: memuat rute, kemurnian, skala, syarat)
2. *Sampai Kemurnian Berapa Timah dari Solder Board TV Layak Dimurnikan: Rute Distilasi Vakum, Peta Skala, dan Gerbang Keputusan*
3. *Pemurnian Solder Sn-Pb Board TV dengan Dua Lintasan Distilasi Vakum: Analisis Termodinamika, Tekno-Ekonomi, dan Ketidakpastian*

Judul EA ("Aturan Keputusan Bergerbang ...") tidak dipakai lagi karena memimpin dengan aturan, bukan jawaban (S-05).

---

## F2. Skala acuan

| Skala (t solder/bulan) | Asal | Peran di naskah |
|---|---|---|
| **7,5** | Brief: 300 t *board*/bulan × *yield* 2,5% | **Acuan.** Semua angka di teks utama pada skala ini kecuali disebut lain |
| 4,4 | Laju historis REMIND (~175 t limbah elektronik/bulan semua jenis) bila semuanya *board* TV | Sensitivitas, satu subbab (5.6) dan satu kolom di peta keputusan |
| 8,9 | Target REMIND 6.000 t/tahun | Disebut sekali sebagai arah pertumbuhan |
| 30 | Pertumbuhan atau *toll refining* | Kurva kemurnian dan titik silang saja |

Aturan tulis: setiap tabel yang memuat lebih dari satu skala menempatkan 7,5 t di kolom pertama. Kalimat yang memakai 4,4 t harus menyebut "pada laju historis".

---

## F3. Struktur bab

Struktur memetakan rumusan masalah brief ke bab: RM1 (pengaruh fluks dan karakter umpan), RM2 (rute pemisahan), RM3 (neraca massa-energi dan kemurnian), RM4 (kelayakan dan sampai kemurnian berapa). Setiap bab dibuka dengan satu kalimat yang menyebut pertanyaan Q1–Q5 yang dijawabnya (`KERANGKA_5_PERTANYAAN.md`).

| Berkas | Bab | RM | Q | Sumber model | Gambar dan tabel utama | Kata (target) |
|---|---|---|---|---|---|---|
| `00_judul_abstrak.md` | Judul, abstrak, kata kunci | semua | Q1–Q3 | – | – | 250–300 |
| `01_pendahuluan.md` | 1. Pendahuluan | – | Q1, Q5 | §2, §12; `output_rm1.md` §4 | Tabel masalah tiga lapis | 900 |
| `02_umpan_fluks.md` | 2. Karakter umpan dan mekanisme fluks | RM1 | Q1, Q2 | `output_rm1.md` §1–§4; §2b | Ellingham; tabel V1/Y2 | 1.200 |
| `03_rute.md` | 3. Pemilihan rute dan kondisi operasi | RM2 | Q2, Q4 | §3b, §3c, §3d, §3e, §4c, §7b | Diagram alir; matriks rute; tabel tahap akhir | 1.800 |
| `04_neraca.md` | 4. Neraca massa, energi, dan kemurnian | RM3 | Q2, Q3 | §2, §3, §4, §4b, §11 | Neraca massa; spesifikasi produk; energi | 1.300 |
| `05_teknoekonomi.md` | 5. Tekno-ekonomi: sampai kemurnian berapa | RM4 | Q3, Q4 | §5, §5c–§5g, §6, §7, §8 | Kurva kemurnian; peta keputusan; CAPEX | 1.800 |
| `06_ketidakpastian.md` | 6. Ketidakpastian dan aturan keputusan | RM4 | Q4, Q5 | §9, §10 | Ketidakpastian; nilai data; pohon keputusan | 1.300 |
| `07_k3_lingkungan.md` | 7. K3, lingkungan, dan perizinan | – | Q3 | §4; Lampiran K, L | Peta jalan | 900 |
| `08_kesimpulan.md` | 8. Kesimpulan dan rekomendasi | semua | Q1–Q5 | – | – | 450 |

Total teks utama ~9.900 kata. Angka ini menunggu batas resmi TM2; bila batasnya lebih ketat, yang dipotong pertama adalah bab 7 (pindah ke lampiran) dan subbab 3.5–3.6.

**Lampiran yang dibawa dari EA** (dibangun dari `model/output_case02.md`): A asumsi; B neraca massa; C termodinamika S2; D CALPHAD; E energi; F tekno-ekonomi rinci; G ambang p0; H titik silang dan peta; I Monte Carlo dan nilai informasi; J validasi; K K3-lingkungan; L peta jalan. Lampiran baru: M CAPEX per alat (§5g), N kinetika S2 (§4c), O opsi *dross* (§5f).

**Gambar yang sudah ada** (`EA/lampiran/gambar/`): `diagram_alir_kolom`, `diagram_alir_aliran`, `pemulihan_dross`, `kurva_kemurnian`, `peta_keputusan`, `ketidakpastian`, `nilai_data`, `pohon_keputusan`, `peta_jalan`. **Gambar yang belum ada:** Ellingham (bab 2), harga impas per level terhadap sebaran harga historis (bab 5 atau 6), dan diagram alir yang memuat L3v (VD2) serta cabang spesifikasi L1. Diagram alir sekarang masih S0–S3.

---

## Pustaka yang dipakai naskah tetapi belum ada di `PUSTAKA` EA

Kunci ini ditulis sebagai `[@kunci]` di naskah dan harus ditambahkan, dengan metadata dicek ke sumber, sebelum build:

| Kunci | Sumber (dari catatan riset; metadata belum dicek) | Dipakai di |
|---|---|---|
| `zhao2017` | Zhao dkk., *Vacuum* 141 (2017) 10–14, koefisien perpindahan massa Pb (hanya abstrak yang dibaca) | Bab 3.5 |
| `aacere` | AACE International Recommended Practice 18R-97, klasifikasi estimasi biaya | Bab 5.1 |
| `imffred` | IMF Primary Commodity Prices via FRED, harga Sn tahunan 2016–2026 | Bab 5.4, 6.3 |
| `metals2022` | *Metals* 12 (2022) 1533, pemisahan super-gravity Pb-Sn dari partikel Cu | Bab 3.3 (opsi *dross*) |
| `janaf` | NIST-JANAF Thermochemical Tables | Bab 2.2 |

---

## Butir yang menunggu TM2 atau data REMIND

Ditandai **[TM2]** di naskah. Tidak boleh ditulis sebagai fakta.
1. p0 dari faktur penjualan solder kasar (sekarang asumsi 55%).
2. Total analisis sebelum normalisasi, oksigen atau LOI (fraksi non-logam).
3. Zn terpisah dari Zn+Ca+Ni+Fe.
4. Assay *dross* tungku pembongkar (uji hipotesis oksidasi Sn di hulu).
5. Tonase *board* TV per bulan.
6. Kondisi V1 vs Y2 (suhu, waktu, jenis fluks).
7. Kuotasi: *payable* paduan, *crude tin*, *dross* ke *smelter* Sn; tungku (luas *tray*, tekanan, jam per siklus).
