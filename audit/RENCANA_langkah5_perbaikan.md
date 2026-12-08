# Rencana langkah 5: perbaikan hasil juri ronde 2

Disusun 7 Des 2026, setelah commit `86ad163` (sudah di-push) di branch `perbaikan-audit`. Dasar: `audit/ronde2/RINGKASAN_RONDE2.md`. Menunggu persetujuan sebelum dieksekusi.

## Masalah inti

Ronde 2 tidak menemukan salah salin angka. Yang diserang adalah tiga asumsi yang belum diuji, padahal masing-masing bisa membalik pilihan level:

| Asumsi | Nilai sekarang | Bila meleset | Sudah dicek ke model |
|---|---|---|---|
| Payable paduan L1 | 85% nilai Sn | Sumber naskah sendiri [14] menilai solder bersih ~53–55%. Pada 70%: NPV L1 −0,15 juta (7,5 t) | ya |
| Pemulihan pemisah *dross* | 80% | Pada 50%: L2 pada 4,4 t rugi; pada 40%: L1 pada 4,4 t rugi | ya |
| Tekanan S2 | 1,2 Pa, Pb di *crude tin* dipatok 1% | Tungku yang dihargai bekerja 10–30 Pa; dengan Pb 5,5%, NPV L2 0,44 < L1 0,61 | ya |

Ketiganya bisa diperlakukan dengan cara yang sama: **jadikan gerbang berangka**, bukan asumsi tetap. Ini selaras dengan tesis naskah (aturan keputusan), jadi struktur naskah tetap. Yang berubah: aturan keputusan mendapat tiga syarat baru, dan rekomendasi kemungkinan bergeser ke "L1 dulu, L2 bersyarat". Hasil Monte Carlo sudah mengarah ke sana.

## Dasar keputusan (usulan saya, perlu persetujuan)

1. **Payable L1.** Aturan keputusan dinyatakan sebagai **selisih payable paduan L1 terhadap p0** (poin), bukan p0 saja. Angka 85% tetap dipakai sebagai base dengan label "asumsi pembeli smelter timah sekunder", dan naskah mengakui bahwa satu-satunya harga pasar yang dikutip (lapak) jauh lebih rendah. Kuotasi tertulis untuk paduan L1 menjadi syarat G0.
   - Alternatif: menurunkan base ke ~70%. Tidak saya usulkan, karena angka 70% sama tak bersumbernya dengan 85%, dan hasilnya hanya membuat L1 tidak pernah layak.
2. **Pemulihan dross.** Base tetap 80%, tetapi diacak di Monte Carlo (segitiga 0,4–0,8–0,9) dan masuk tornado bersama CAPEX pemisah. Model menghitung **pemulihan minimum** agar L1 layak per skala; hasil uji lab pemisah menjadi syarat G0. Abstrak menyebut bahwa angka 80% berasal dari *dross* oksida dan belum diuji untuk *dross* intermetalik.
3. **Tekanan S2.** Pb di *crude tin* dikopel ke tekanan dan suhu lewat MIVM + ΔT industri (menutup M2-05). Base tetap 1,2 Pa sebagai spesifikasi desain. Model menghitung **tekanan maksimum** agar L2 masih unggul atas L1, dan angka itu menjadi syarat G1: "pesan tungku S2 hanya bila vendor menjamin ≤X Pa". `s2_p` masuk Monte Carlo (log-seragam 1–30 Pa).
   - Alternatif: base 10 Pa (tungku vendor apa adanya). Akibatnya L2 tidak pernah optimum pada skala brief. Tidak saya usulkan sebagai base, tetapi hasilnya tampil sebagai skenario.

## F0. Model (`case02_model.py`)

1. Fungsi baru `ambang_selisih_l1(p, s)`: selisih payable L1 − p0 minimum agar NPV L1 ≥ 0, per skala.
2. Fungsi baru `pulih_min(p, lv, s)` dan `tekanan_maks(p, s)` (titik L2 = L1), keduanya dengan bisection seperti `ambang_p0`.
3. Monte Carlo dan tornado: tambah `s1_pulih_a`, `capex_pulih_a`, `s2_p`, dan rentang payable L1 yang mencakup harga lapak (55–90%). Hapus `s1_dross_pulih` dari keduanya karena tidak berpengaruh di rute usulan. Laporkan level dengan **rata-rata NPV tertinggi** di samping level base (E2-03).
4. Pb di *crude tin* = f(T, P) lewat MIVM + ΔT industri. Uji di `cek()`: pada 1,2 Pa hasilnya tetap ~1% (titik Metallo).
5. Batas payable 99,5% tidak lagi menghasilkan angka impas palsu: impas L3 vs L2 ditulis "tidak tercapai" bila butuh payable >99,5% (E2-05).
6. Klaim "titik silang L2–L3 tidak bergantung p0" dihapus dari teks Lampiran H (E2-04).
7. Ekspor kunci baru ke `angka_naskah.json`. Waterfall diperbarui.

## F1. Gambar

| Gambar | Perubahan |
|---|---|
| 3. Pohon keputusan | Ambang per skala, bukan angka tunggal (P2-03, E2-06). Urutan simpul: skala (dengan batas bawah L0) → selisih payable L1 − p0 → pemulihan dross (uji lab) → tekanan vendor S2 dan selisih payable L2 − L1 → Ag/Sb/Bi/As untuk L3. Ambang per skala (2,5 / 5 / 7,5 / 15 / 30 t) ditampilkan sebagai tabel kecil di dalam gambar. |
| 2. Pengaruh pemulihan dross | Ditambah garis "pemulihan minimum agar layak". |
| 4. Peta keputusan | Sumbu y diganti selisih payable L1 − p0, bila hasil F0 menunjukkan sumbu itu yang menentukan; bila tidak, tetap. |
| L.1 Peta jalan | Teks gerbang G0 dan G1 diperbarui. |

## F2. Naskah (`content.py`)

Batas tetap 1.470 kata (sekarang 1.380). Perubahan kata kira-kira netral, karena sebagian kalimat lama diganti.

- **Abstrak dan kesimpulan:** aturan keputusan dengan tiga syarat berangka (selisih payable L1, pemulihan dross, tekanan S2). Rekomendasi: L1 dulu, L2 bersyarat G1 (E2-03). Angka NPV dinyatakan bersyarat.
- **Kebaruan** dirumuskan ulang sebagai kontribusi: pemulihan *dross* adalah praktik industri [us507, us761, us370]. Yang baru adalah mengukur pengaruhnya pada pilihan level di skala kecil dan memasukkannya ke aturan keputusan (P2-04).
- **Skala realistis** ditulis sebagai rentang dengan batas atas 4,4 t, dan porsi board TV di umpan menjadi data Fase 0 (P2-02).
- **Tabel 1:** baris kristalisasi dibetulkan dan ditambah baris distilasi dua tahap (M2-03).
- **S3:** sitasi [7] hanya untuk V_sel dan CE. Untuk nasib Pb dan kemurnian katode dipakai EP 3385409 B1, setelah dibuka dan dicek (M2-04).
- **Perbaikan cepat:**
  - "86% Sn+Pb umpan" (K2-04)
  - "Surat Kelayakan Operasional" (K2-02)
  - Cu₆Sn₅ "terpisah/mengapung", bukan "mengendap" (M2-10)
  - rujukan ke Tabel 1 dan ke lampiran yang belum dirujuk

## F3. Lampiran dan pustaka

- **Lampiran F, G, I** otomatis mengikuti model. Tabel F.1 (7 pt) dipecah menjadi dua tabel supaya angka tidak terpenggal (F2-02).
- **Lampiran K:**
  - Risiko AMDAL (Permen LHK 4/2021, KBLI 24202) ditulis sebagai risiko perizinan dengan jadwal alternatif. Penggolongan unit ini dicek ke teks peraturan sebelum ditulis (K2-01).
  - Izin pemanfaatan limbah B3 dan izin air limbah S3 ditambahkan (K2-03).
  - Lembur memakai PP 35/2021 (K2-06).
- **Lampiran L:** syarat G0, G1, dan G2 memakai ambang baru; Fase 0 mengukur porsi board TV dan menguji pemisah dross.
- **Pustaka:**
  - Tambah EP 3385409 B1, Permen LHK 4/2021, PP 35/2021, dan faktor emisi KESDM (K2).
  - Lengkapi [10] dengan tanggal akses dan [11] dengan nomor terbitan; samakan judul [15] dengan URL-nya (F2-03).
  - Hapus KEP.102/2004 bila tidak dipakai lagi.

## F4. Build, cek, verifikasi visual

Sama dengan D5–D6. Cek otomatis tetap berjalan (angka JSON, judul, kata, halaman). Semua halaman dilihat.

## G. Juri ronde 3 (opsional)

Hanya juri 2 dan juri 4, terbatas pada temuan prioritas 1. Kira-kira 15 menit.

## Yang perlu persetujuanmu di luar rencana ini

- Menghapus PDF/DOCX berjudul lama di `paper/output/` (F2-01, risiko salah unggah).
- Tetap di tangan tim: template resmi, pertanyaan cara hitung kata ke panitia, Lembar Pernyataan Orisinalitas.

## Asumsi baru

- Sebaran Monte Carlo baru: `s1_pulih_a` segitiga 0,4–0,8–0,9; `s2_p` log-seragam 1–30 Pa; payable L1 55–90%. Ini asumsi tim.
- Tidak ada angka pasar baru tanpa sumber.

## Urutan, commit, dan perkiraan waktu

| Bagian | Isi | Perkiraan |
|---|---|---|
| F0 | Model, Monte Carlo, kopel S2, JSON | 2–3 jam |
| F1 | Gambar | 1–2 jam |
| F2 | Naskah | 2–3 jam |
| F3 | Lampiran dan pustaka | 2 jam |
| F4 | Build dan verifikasi | 1 jam |
| G | Juri ronde 3 (opsional) | 15 menit |

Satu commit per bagian. Sesudah F0, saya laporkan dulu apakah rekomendasi level berubah, karena itu menentukan isi abstrak dan kesimpulan di F2.
