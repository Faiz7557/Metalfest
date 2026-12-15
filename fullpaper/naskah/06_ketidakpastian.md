# 6. KETIDAKPASTIAN DAN ATURAN KEPUTUSAN (RM4)

## 6.1 Metode

Sebanyak 30 masukan diberi sebaran dan ditarik 10.000 kali per skala. Semuanya segitiga, kecuali tekanan S2 yang log-seragam pada 1–30 Pa. p0 dipatok pada 55% karena REMIND dapat membacanya dari faktur. Sebaran CAPEX (−50%/+100%) dikenakan pada estimasi tanpa kontingensi agar risiko yang sama tidak dihitung dua kali.

Nilai informasi dihitung dengan dua ukuran. EVPI ialah kenaikan harapan NPV bila semua masukan diketahui sebelum memilih level; EVPPI ialah kenaikan bila satu masukan saja diketahui. Masukan dengan indeks Sobol besar tetapi EVPPI kecil menentukan besar NPV tanpa mengubah pilihan level.

## 6.2 Hasil

Pada 7,5 t, L2 dipilih menurut rata-rata, dengan peluang NPV positif {=mcp_l2} (Tabel 6.1). Peluang tidak ada level yang layak {=mc_l0}. Rata-rata semua level berada di bawah kasus dasarnya, terutama L1, yang *payable*-nya dapat turun sampai 55%.

{{gambar:ketidakpastian.png|Gambar 6.1. (a) Peluang tiap level menjadi yang terbaik menurut skala; (b) sebaran NPV pada 7,5 t solder/bulan.}}

**Tabel 6.1.** Hasil Monte Carlo (p0 55%; NPV dalam US$ juta). Level tebal: rata-rata tertinggi dan positif.

{{tabel:mc}}

Pada 4,4 t, tidak ada level dengan rata-rata positif dan peluang L0 terbaik {=mc_l0_real}. REMIND sebaiknya tidak membangun pada laju itu sebelum data Fase 0 mengubah gambarannya.

Gambar 6.1 menunjukkan perpindahan pilihan menurut skala. Pada 30 t, L3 menggantikan L2, meskipun kasus dasarnya lebih rendah. Penyebabnya sebaran Ag: rata-rata tarikannya jauh di atas nilai dasar 0,02%, dan hanya L3 yang menjual Ag. Temuan ini menguatkan assay Ag sebagai data wajib sebelum skala diperbesar.

Kepekaan terhadap p0 besar. Bila faktur menunjukkan p0 50%, pilihan pada 7,5 t ialah {=p50_pilih}; pada p0 60%, pilihannya {=p60_pilih} dengan peluang {=p60_l0}.

## 6.3 Rezim harga Sn

Pada sebaran harga 2016–2025, menjual solder kasar lebih baik di kedua skala (Tabel 6.2). Proyeksi lembaga internasional pun meleset jauh: proyeksi 2026 US$41 ribu/t, sedangkan rata-rata Januari–Oktober sekitar US$51 ribu/t [@imffred]. Harga Sn karena itu diperlakukan sebagai gerbang, sejajar dengan p0.

**Tabel 6.2.** Pilihan level menurut sebaran harga Sn (4.000 iterasi).

{{tabel:rezim}}

*Payable* antarlevel kemungkinan bergerak bersama. Dengan korelasi 0,9, pilihan tetap {=rho_pilih} dan EVPI turun dari US${=evpi} ribu ke US${=rho_evpi} ribu.

## 6.4 Data yang mengubah keputusan

Pada 7,5 t, data yang paling berharga ialah kuotasi paduan L1, penawaran CAPEX, kinerja tungku (ΔT dan tekanan), serta assay Ag (Tabel 6.3, Gambar 6.2). Harga Sn dan variasi umpan menggerakkan NPV, tetapi tidak mengubah pilihan level. EVPPI tidak dapat dijumlahkan; EVPI seluruhnya US${=evpi} ribu pada 7,5 t dan US${=evpi_real} ribu pada 4,4 t.

**Tabel 6.3.** Nilai informasi per masukan (EVPPI, ribu US$).

{{tabel:evppi}}

{{gambar:nilai_data.png|Gambar 6.2. Nilai informasi per data dan perbandingan biaya dengan nilai Fase 0.}}

## 6.5 Fase 0

**Tabel 6.4.** Kegiatan Fase 0 (biaya asumsi tim; rincian di Lampiran L).

| Kegiatan | Pelaksana | Keluaran | Biaya (juta Rp) | Bulan |
|---|---|---|---|---|
| Faktur p0, neraca lini pembongkaran satu bulan, assay ICP-OES Ag, Sb, Bi, As dan total analisis pada 3 lot | REMIND; laboratorium uji terakreditasi | p0, skala, unsur minor, fraksi non-logam | 3–6 | 1 |
| Peleburan uji 50–100 kg, *drossing*, pemisahan *dross* | Laboratorium metalurgi perguruan tinggi | Contoh paduan; pemulihan pemisah; lelehan terbawa | 20–40 | 1–2 |
| Uji distilasi paduan pada tekanan jaminan vendor | Tungku vakum laboratorium dalam negeri | Contoh *crude tin*; kurva Pb terhadap waktu | 30–75 | 2–3 |
| Kuotasi paduan, *crude tin*, kondensat, *dross*, untuk status produk dan limbah B3 | REMIND | *Payable*; minat tertulis pembeli berizin | 5–10 | 1–2 |
| Penawaran tungku, *kettle*, pemisah, dokumen lingkungan; penapisan izin | Vendor; konsultan lingkungan | CAPEX; jalur izin | – | 1–2 |

Total biayanya Rp58–131 juta, atau US${=f0_biaya_lo}–{=f0_biaya_hi} ribu. Contoh tidak dikirim ke vendor luar negeri, karena solder kasar berstatus limbah B3 dan ekspor skrap timah dilarang [@permendag6]. Bila vendor perlu menguji tungkunya sendiri, dipakai paduan Sn-Pb sintetis dari logam murni.

**Tabel 6.5.** Nilai Fase 0 (ribu US$; semua peluang dihitung dari seluruh kasus).

{{tabel:fase0}}

Fase 0 bernilai US${=f0_nilai} ribu pada 7,5 t dan US${=f0_nilai_real} ribu pada 4,4 t, beberapa kali biayanya (Tabel 6.5). Pada 7,5 t, REMIND akan membangun di {=f0_bangun} kasus, dan peluang rugi turun dari {=rugi_sekarang} ke {=f0_rugi_total}. Pada 4,4 t, data itu terutama mencegah kesalahan: hanya {=f0_bangun_real} kasus yang layak dibangun. Nilai ini batas atas, karena model menganggap Fase 0 mengukur tanpa galat.

## 6.6 Gerbang keputusan

Setiap gerbang pada Gambar 6.3 adalah satu uji gabungan: semua data terbaru dimasukkan ke model, lalu NPV dibandingkan. Ambang yang dihitung satu per satu tidak boleh digabung dengan kata "dan". Contohnya, pada 4,4 t, *payable* paduan {=gab_pay} dan pemulihan {=gab_pulih} masing-masing memberi NPV nol, tetapi keduanya bersama memberi US${=gab_npv} juta.

{{gambar:pohon_keputusan.png|Gambar 6.3. Gerbang keputusan dari Fase 0 sampai tahap akhir.}}

Gerbang status dan pasar (G0s) ditempatkan paling awal karena murah dan dapat menghentikan proyek sendirian. Gerbang G0a di antara Fase 0 dan AMDAL memakai uji yang sama dengan G0 ditambah biaya dokumen, agar biaya itu tidak keluar sebelum ada tanda layak.

## 6.7 Jawaban RM4 di bawah ketidakpastian

Pada 7,5 t, L2 adalah pilihan terbaik menurut rata-rata, dengan peluang rugi {=mcrugi_l2} bila dibangun tanpa data. Fase 0 menurunkan peluang itu ke {=f0_rugi_total} dengan biaya di bawah US$10 ribu. Pada 4,4 t, pilihan terbaik sekarang ialah tidak membangun.
