# 6. KETIDAKPASTIAN DAN ATURAN KEPUTUSAN (RM4)

## 6.1 Metode

Sebanyak 31 masukan diberi sebaran dan ditarik 10.000 kali per skala. Semuanya segitiga, kecuali tekanan S2 yang log-seragam pada 0,5–10 Pa. Sebaran *payable* dibuat condong ke bawah, karena produk yang tetap berstatus limbah B3 dibayar lebih rendah: 55–90% untuk L1 dan 78–96% untuk L2. Rentang CAPEX −50%/+100% berlaku terhadap estimasi yang sudah memuat kontingensi, dengan median tepat pada estimasi itu, sesuai pengertian Kelas 5 [@aacere].

p0 dipatok pada 55%. Nilai itu dapat dibaca REMIND dari faktur, jadi ketidakpastiannya hilang begitu data tersedia. Pengaruhnya dilaporkan terpisah, dan semua peluang di bab ini bersyarat pada p0 tersebut.

Nilai informasi dihitung dengan dua ukuran. EVPI ialah kenaikan harapan NPV bila semua masukan diketahui sebelum memilih level; EVPPI ialah kenaikan bila satu masukan saja diketahui. Masukan dengan indeks Sobol besar tetapi EVPPI kecil menentukan besar NPV tanpa mengubah pilihan.

## 6.2 Hasil

Pada 7,5 t, tidak ada level dengan rata-rata NPV positif (Tabel 6.1). *Crude tin* tetap yang terbaik di antara semuanya, dengan rata-rata US${=mc_l2} juta dan peluang positif {=mcp_l2}. Peluang bahwa tidak membangun adalah pilihan terbaik {=mc_l0}.

{{gambar:ketidakpastian.png|Gambar 6.1. (a) Peluang tiap level menjadi yang terbaik menurut skala; (b) sebaran NPV pada 7,5 t solder/bulan.}}

**Tabel 6.1.** Hasil Monte Carlo (p0 55%; NPV dalam US$ juta). Level tebal: rata-rata tertinggi dan positif.

{{tabel:mc}}

Gambar 6.1 menunjukkan perpindahan pilihan menurut skala. Rata-rata NPV *crude tin* menjadi positif mulai sekitar {=x_mc_l2} t per bulan, dan pada 15 t mencapai US${=mc_l2_15} juta. Pada p0 55%, L1 tidak pernah menjadi pilihan menurut rata-rata: *payable*-nya yang dapat turun sampai 55% membuat harapannya negatif pada skala tempat ia unggul di kasus dasar. Pada 4,4 t, menjual solder kasar adalah pilihan terbaik dengan peluang {=mc_l0_real}.

Mulai sekitar 15 t, L3 menggantikan L2 menurut rata-rata, meskipun kasus dasarnya lebih rendah. Penyebabnya sebaran Ag: rata-rata tarikannya di atas nilai dasar 0,02%, dan hanya L3 yang menjual Ag. Assay Ag menjadi wajib sebelum skala diperbesar.

**p0 membalik jawaban.** Bila faktur menunjukkan p0 50%, pilihan pada 7,5 t berubah menjadi {=p50_pilih} dan peluang L0 turun ke {=p50_l0}; pada 45%, {=p45_pilih}. Pada 60%, L0 terbaik dengan peluang {=p60_l0}.

## 6.3 Rezim harga Sn

Sebaran harga di Tabel 6.1 berasal dari harga akhir 2026 dan proyeksi awal 2027, lalu dianggap berlaku sepuluh tahun. Anggapan itu berpihak pada proyek. Pada sebaran harga 2016–2025, menjual solder kasar terbaik di {=rz1_l0} kasus pada 7,5 t (Tabel 6.2).

**Tabel 6.2.** Pilihan level menurut sebaran harga Sn (4.000 iterasi).

{{tabel:rezim}}

Proyeksi lembaga internasional pun meleset jauh: proyeksi 2026 US$41 ribu/t, sedangkan rata-rata Januari–Oktober sekitar US$51 ribu/t [@imffred]. Harga Sn diperlakukan sebagai gerbang, sejajar dengan p0.

## 6.4 Data yang mengubah keputusan

Data paling berharga adalah p0. Bila p0 diacak 40–70%, membaca satu faktur bernilai US${=evppi_p0} ribu pada 7,5 t, lebih dari dua kali data berikutnya. Setelah itu, urutannya kuotasi paduan L1, penawaran CAPEX, dan kuotasi *crude tin* (Tabel 6.3, Gambar 6.2). Harga Sn dan variasi umpan menggerakkan NPV, tetapi tidak mengubah pilihan level. EVPPI tidak dapat dijumlahkan; EVPI seluruhnya US${=evpi} ribu pada 7,5 t dan US${=evpi_real} ribu pada 4,4 t.

**Tabel 6.3.** Nilai informasi per masukan (EVPPI, ribu US$; p0 55%).

{{tabel:evppi}}

{{gambar:nilai_data.png|Gambar 6.2. Nilai informasi per data dan perbandingan biaya dengan nilai Fase 0.}}

## 6.5 Fase 0

Tabel 6.4 memuat kegiatan Fase 0. Tiga kegiatan pertama murah dan dapat menghentikan proyek sendirian, sehingga dikerjakan lebih dahulu.

**Tabel 6.4.** Kegiatan Fase 0 (biaya asumsi tim; rincian di Lampiran L).

| Kegiatan | Pelaksana | Keluaran | Biaya (juta Rp) | Bulan |
|---|---|---|---|---|
| Faktur p0; tonase *board* TV; neraca lini pembongkaran satu bulan | REMIND | p0 dan skala | – | 1 |
| Status produk ke Kementerian Lingkungan Hidup; minat tertulis pembeli berizin | REMIND; konsultan | Gerbang G0s | 5–10 | 1–3 |
| Assay ICP-OES Ag, Sb, Bi, As, Al, Zn dan total analisis pada 3 lot; uji TCLP residu | Laboratorium uji terakreditasi | Unsur minor; fraksi non-logam | 8–16 | 1–2 |
| Uji tungku pembongkar 2×2 (suhu, waktu) dan assay *dross* tungku | REMIND; laboratorium | Cu dan Sn/Pb per kondisi; Sn yang hilang di hulu | 10–20 | 1–2 |
| Peleburan uji 50–100 kg, *drossing*, pemisahan *dross* | Laboratorium metalurgi perguruan tinggi | Contoh paduan; pemulihan pemisah; logam terbawa | 20–40 | 2–3 |
| Uji distilasi paduan pada tekanan jaminan vendor | Tungku vakum laboratorium dalam negeri | Contoh *crude tin*; kurva Pb terhadap waktu | 30–75 | 3–5 |
| Kuotasi paduan, *crude tin*, kondensat, *dross* untuk dua status produk; penawaran tungku (6 t/hari dan lebih kecil), *kettle*, dokumen lingkungan | REMIND; vendor | *Payable*; CAPEX; jalur izin | – | 4–6 |

Total biayanya Rp73–161 juta, atau US${=f0_biaya_lo}–{=f0_biaya_hi} ribu. Contoh berstatus limbah B3 dikirim dengan manifes ke laboratorium yang berizin menerimanya, dan ketersediaan tungku vakum di dalam negeri harus dipastikan pada bulan pertama. Contoh tidak dikirim ke vendor luar negeri, karena ekspor skrap timah dilarang [@permendag6]; untuk uji di pabrik vendor dipakai paduan Sn-Pb sintetis dari logam murni.

**Tabel 6.5.** Nilai Fase 0 (ribu US$; semua peluang dihitung dari seluruh kasus).

{{tabel:fase0}}

Pada 7,5 t, membangun tanpa data merugi di {=rugi_sekarang} kasus. Setelah Fase 0, REMIND membangun hanya di {=f0_bangun} kasus dan merugi di {=f0_rugi_total} (Tabel 6.5). Harapan NPV naik dari nol, yaitu tidak membangun, ke US${=f0_aturan} ribu, lebih dari sepuluh kali biaya Fase 0. Pada 4,4 t, kasus yang layak hanya {=f0_bangun_real} dan nilai datanya US${=f0_nilai_real} ribu, kira-kira sebesar biayanya. Di skala itu cukup dikerjakan kegiatan yang gratis: faktur, tonase, dan minat pembeli.

Nilai ini batas atas, karena model menganggap Fase 0 mengukur tanpa galat.

## 6.6 Gerbang keputusan

Setiap gerbang pada Gambar 6.3 adalah satu uji gabungan: semua data terbaru dimasukkan ke model, lalu NPV dibandingkan. Ambang yang dihitung satu per satu tidak boleh digabung dengan kata "dan". Contohnya, pada 7,5 t, *payable* paduan {=gab_pay} dan pemulihan {=gab_pulih} masing-masing memberi NPV L1 nol, tetapi keduanya bersama memberi US${=gab_npv} juta.

{{gambar:pohon_keputusan.png|Gambar 6.3. Gerbang keputusan dari Fase 0 sampai tahap akhir.}}

Dua jalur terbuka di G0. Bila L1 sendiri layak, *kettle* dibangun dahulu dan tungku menyusul setelah G1. Bila L1 rugi tetapi L1 dan L2 bersama untung, keduanya dipesan sebagai satu paket. Jalur paket ini mencakup {=f0_paket} dari seluruh kasus pada 7,5 t, hampir separuh dari kasus yang dibangun, sehingga L1 tidak boleh diperlakukan sebagai langkah wajib. Gerbang G0a di antara Fase 0 dan AMDAL memakai uji yang sama ditambah biaya dokumen.

## 6.7 Jawaban RM4 di bawah ketidakpastian

*Crude tin* tetap target kemurnian yang tepat, tetapi bukti yang ada belum cukup untuk membangunnya pada 7,5 t. Skala sekitar {=x_mc_l2} t per bulan, atau p0 ≤50%, sudah cukup untuk membalik jawaban itu. Fase 0 dijalankan untuk mengetahui di sisi mana REMIND berada.
