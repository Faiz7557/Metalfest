# Rencana langkah 4: tulis ulang naskah EA

Disusun 6 Des 2026, setelah commit `0146692` di branch `perbaikan-audit`. Menunggu persetujuan sebelum dieksekusi.

## Dasar keputusan

- **Tesis:** aturan keputusan berangka, disajikan sebagai pohon keputusan. Abstrak memuat dua syarat: ambang p0 dan status dross.
- **Kebaruan:** pemulihan logam dari dross S1. Skenario a (pemisahan solder-dross 80%) menjadi rekomendasi; skenario b (natrium sulfida) menjadi opsi lanjutan.
- **Dross S1:** diserahkan ke pemanfaat limbah B3 berizin dengan kompensasi (base), dengan skenario tanpa kompensasi ditampilkan berdampingan.
- **Skala:** base 7,5 t solder/bulan (brief); skala realistis 4,4 t disorot di pohon keputusan.
- **Review:** simulasi 5 juri ulang sesudah naskah selesai.

## D0. Model: rancangan usulan menjadi base

1. Default `s1_pulih_skenario` 0 → 1. Semua tabel §5–§10 (tekno-ekonomi, ambang, peta keputusan, Monte Carlo, tornado) lalu menggambarkan rute usulan. "Tanpa pemulihan" tetap tampil sebagai pembanding di tabel skenario.
2. Tambah baris di waterfall. Langkah 0 tetap mereproduksi model lama.
3. **Ekspor angka naskah.** Model menulis `model/angka_naskah.json`, berisi semua angka yang dikutip naskah (NPV, IRR, *payback*, recovery, ambang, titik silang, biaya per kg Sn, OPEX tetap/variabel, energi, emisi). Naskah membaca angka dari file ini, bukan diketik tangan (temuan C14).
4. Uji di `cek()`: setiap angka di JSON sama dengan hasil fungsi model.

## D1. Gambar

Font minimal 7 pt pada ukuran cetak (temuan C10).

| No | Gambar | Status |
|---|---|---|
| 1 | Diagram alir S0–S3 + unit pemulihan dross + neraca massa | perbarui |
| 2 | **Pohon keputusan** (p0 → status dross → skala → selisih payable → level), dengan angka ambang dari JSON | baru, gambar utama |
| 3 | Pengaruh pemulihan dross: recovery Sn dan NPV untuk tanpa pemulihan / a / b, dross dijual / B3 | baru, menggantikan "kinerja level" |
| 4 | Peta keputusan skala × p0, ditandai titik 4,4 t dan 7,5 t | perbarui. Bila halaman tidak cukup, dipindah ke lampiran dan diwakili pohon keputusan |
| – | Ketidakpastian (Monte Carlo) dan peta jalan | dipindah ke lampiran (G/I/L) |

## D2. Naskah (`paper/script/content.py`)

**Judul**, ditulis dengan kapital sesuai kaidah (kata tugas huruf kecil), menyelesaikan temuan B13 dan F-07. Usulan:

> *Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross: Batas Kemurnian dan Skala yang Layak*

Nama file disamakan dengan judul ini.

**Struktur dan anggaran kata.** Total ≤1.400 kata, dengan hitungan ketat: tanda hubung dan garis miring dihitung memisah kata (F-04).

| Bagian | Kata | Isi |
|---|---|---|
| Abstrak | 170 | masalah, rute, kebaruan pemulihan dross, aturan keputusan berangka, dua syarat (p0, dross), satu angka keberlanjutan |
| 1. Pendahuluan | 300 | data brief; mekanisme flux dengan semua unsur (Fe, Ca, Cu, Ni, pergeseran V1→Y2), B4; kalimat prinsip pemisahan dibetulkan; Al sebagai dugaan yang diuji assay; tujuan, lingkup, batasan, asumsi, target teknis (sembilan butir sistematika tampak, C12) |
| 2. Metodologi | 380 | rute + unit pemulihan dross; tabel kecil pembanding rute (B14); titik desain S2 = titik industri Metallo, tanpa klaim "satu langkah ke 1%" (B1); batas Cu yang benar; model (MIVM, CALPHAD, neraca, TEA, Monte Carlo); kata "divalidasi" dikoreksi (C7, C8) |
| 3. Hasil dan Pembahasan | 420 | Tabel 1 recovery per tahap; Tabel 2 tekno-ekonomi dengan biaya per kg Sn, OPEX tetap/variabel, NPV inkremental antarlevel, titik impas (B5, B6); pohon keputusan; skala realistis; K3 dan lingkungan; regulasi yang benar (Persetujuan Lingkungan, PP 22/2021 Pasal 297 untuk penyerahan ke pemanfaat, baku mutu sebagai target dengan catatan cakupan Permen LH 4/2014; B8); arsin/stibin dan paparan saat pengumpanan (B9); emisi sebagai intensitas, bukan "terhindar" (B7); pasar L3 domestik, bukan merek LME (B15); umpan warisan, satu kalimat (B16) |
| 4. Kesimpulan | 120 | jawaban rumusan masalah 1–4 dengan angka, satu butir keberlanjutan, data pertama yang harus diambil |

**Gaya.** Kepadatan angka diturunkan (C13), semua singkatan dipanjangkan saat pertama muncul (C9), istilah baku KBBI dan istilah asing dimiringkan secara konsisten (C11). Semua tabel dan gambar dirujuk di teks (C12).

## D3. Lampiran

1. **Lampiran A–J dari model.** Catatan kerja dibuang ("cuplikan pencarian", "belum dicek", "mesin TEA", "laporan lama") dan diganti bahasa pembaca, misalnya "asumsi, belum terverifikasi ke sumber primer" (B12). Atribusi yang salah dibetulkan (D1 Jia 2013, D3 Mysteel, B11 Kong 2012, Adie di §7b). Pemulihan dross masuk Lampiran B/F.
2. **Lampiran K (K3/lingkungan).** Istilah TPS LB3 diganti; SLO dan Persetujuan Lingkungan ditambahkan; status dross disamakan; arsin/stibin ditambahkan ke register bahaya.
3. **Lampiran L (peta jalan).** Urutan gerbang dibetulkan (tungku tidak dipesan sebelum G1; kettle sesudah G0). Ambang gerbang memakai angka baru. Masa naik produksi tetap sesuai model (B11).

## D4. Daftar pustaka

Semua sumber yang dipakai di isi dan lampiran masuk daftar pustaka (B12), dengan metadata yang sudah dicek: paten dross, Rockaway, PP 22/2021 Pasal 297, Jia 2013, USBM RI 8169, Aurubis/ITA bila masih dipakai, KemenLH, UMK, PMK 72/2023, dan lainnya. Perkiraan 30–40 entri. Format IEEE dengan tanggal akses untuk sumber daring.

## D5. Cek otomatis di `build.py`

- Setiap angka di naskah cocok dengan `angka_naskah.json`.
- Kata ≤1.470 dengan hitungan paling ketat; halaman isi ≤4; kata kunci 5 dan alfabetis; tidak ada em dash.
- Judul di halaman 1 sama dengan judul di nama file.
- Ukuran font teks tabel dan caption dilaporkan, supaya bisa dibandingkan dengan template begitu tim membukanya.

## D6. Verifikasi visual

Build PDF, lalu periksa setiap halaman pratinjau: tata letak, gambar terbaca, tabel tidak terpotong.

## Yang tetap di tangan tim

- Template resmi dan pertanyaan ke panitia (cara hitung kata, ukuran huruf tabel/caption).
- Lembar Pernyataan Orisinalitas.

## Asumsi baru

Tidak ada, kecuali yang sudah tercatat (CAPEX skenario b, hanya dipakai sebagai opsi lanjutan).

## Urutan, commit, dan perkiraan waktu

| Bagian | Isi | Perkiraan |
|---|---|---|
| D0 | Model + JSON | 1–2 jam |
| D1 | Gambar | 2–3 jam |
| D2 | Naskah | setengah hari |
| D3–D4 | Lampiran dan pustaka | setengah hari |
| D5–D6 | Cek dan verifikasi | 1–2 jam |
| E | Simulasi juri ulang | setengah hari |

Satu commit per bagian. Sesudah D2, saya kirim draf PDF untuk kamu baca sebelum lampiran dikerjakan.
