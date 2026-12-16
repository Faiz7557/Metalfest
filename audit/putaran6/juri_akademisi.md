# Juri akademisi (tekno-ekonomi dan analisis keputusan)

Asumsi terbuka dan neraca menutup, tetapi jawaban RM4 memakai kriteria yang berbeda dari analisis risikonya sendiri.

## 1. Skor

| Kriteria | Bobot | Skor |
|---|---|---|
| Format dan sistematika | 4 | 3,4 |
| Bahasa dan terminologi | 3 | 2,5 |
| Keterbacaan | 3 | 2,3 |
| Identifikasi masalah | 15 | 13,5 |
| Ketepatan teknis | 20 | 16,0 |
| Inovasi | 15 | 11,5 |
| Data, referensi, asumsi | 10 | 7,3 |
| Kelayakan dan implementasi | 15 | 12,0 |
| Keberlanjutan | 10 | 7,5 |
| Koherensi | 5 | 3,6 |
| **Total** | **100** | **79,6** |

## 2. Temuan

| ID | Lokasi | Tingkat | Temuan dan bukti | Perbaikan |
|---|---|---|---|---|
| AK-01 | Abstrak; Tabel 1; §5.9; §8.1 no. 4 | Kritis | "L1 layak pada 3,8–6,6 t" hanya benar pada kasus dasar. §5.2 meminta keputusan memakai Monte Carlo, dan di sana rata-rata L1 negatif pada 4,4 t (−0,24) sampai 7,5 t (−0,13). Uji U1: pada 5,5 t tidak ada level positif; L2 baru positif antara 6,0 dan 6,6 t. §6.7 pun menyarankan tidak membangun pada 4,4 t. | Sandingkan jawaban kasus dasar dan rata-rata MC (L0 di bawah ~6,2 t, L2 di atasnya); L1 bersyarat kuotasi. |
| AK-02 | §6.1; Lampiran M | Mayor | Rentang −50/+100% dibagi 1,2 agar dikenakan pada estimasi tanpa kontingensi. Setahu saya, 18R-97 [4] menyatakan rentang akurasi berlaku setelah kontingensi; teks aslinya tidak terbuka saat penilaian, jadi cocokkan. Dampaknya besar (U2): rata-rata L2 0,16 menjadi 0,04 juta, peluang positif 72% menjadi 58%. | Kenakan rentang pada estimasi berkontingensi, atau laporkan kedua hasil. |
| AK-03 | Tabel 1.2; §5.5; §6.1; §7.2 | Mayor | Sebaran payable timpang: L1 −30/+5 poin, L2 hanya −5/+3 (88–96%). Padahal L2 disebut berstatus "paling lemah", dan §5.5 menyebut penurunan 8 poin "realistis". Batas impas L2 (85%) berada di luar sebaran. Dengan L2 −15/+3, rata-rata L2 nol dan peluang positif 53% (U3). | Perlebar sebaran L2 menurut dua status produk; ulangi Tabel 6.1, 6.3, 6.5. |
| AK-04 | §6.1; Tabel 6.3; abstrak | Mayor | p0 dipatok 55% "karena dapat dibaca dari faktur", padahal faktur belum ada (§1.3). Dengan p0 40–55–70%, EVPPI p0 ~US$87 ribu, tertinggi (U4). Abstrak tidak menyebut 72% bersyarat p0. | Masukkan p0 ke Tabel 6.3; tulis "bila p0 55%" di abstrak, Tabel 1, dan §8.1. |
| AK-05 | Tabel 4.6; Lampiran J.1 | Mayor | Judul "data yang tidak dipakai untuk menyusunnya" salah. Sn tertahan 99,2% diturunkan dari Sn kondensat 0,73% milik [30], lalu diuji ke [30] lagi. Energi 919 di luar 792–850, tetapi dinilai "dalam rentang". | Ganti judul menjadi "pembanding"; tandai kalibrasi dan uji independen ([35]). |
| AK-06 | Abstrak; Tabel 6.2 | Mayor | Harga US$36–49 ribu/t dari proyeksi jangka pendek dipakai tetap selama 10 tahun. Pada sebaran 2016–2025 pilihannya L0 (76%); pada rezim 2021–2026 rata-rata L2 tinggal 0,05. Abstrak diam tentang ini. | Sebutkan di abstrak dan Tabel 1. |
| AK-07 | §5.4 | Mayor | "6.000 t limbah elektronik per tahun [2]" salah. Sumber: target kumulatif akhir 2025 (Lampiran J.2 dan research_notes). Bila per tahun, hasilnya 12,5 t/bulan, bukan 8,9. | Tulis "kumulatif 6.000 t pada akhir 2025 (~357 t/bulan)". |
| AK-08 | Lampiran A (tabel level); H.1 | Mayor | Tabel asumsi memuat CAPEX 120/320/620/370 ribu, sedangkan model memakai 261/532/811/615. H.1 menulis tambahan L3v US$50 ribu; §3.6 menulis 83 ribu. | Hapus angka lama, rujuk Lampiran M, samakan H.1. |
| AK-09 | §8.2 no. 3; Gambar 6.3 | Mayor | Rekomendasi "bangun L1, lalu tungku" tidak menyebut jalur paket. Menurut Lampiran I.6, 42% dari seluruh kasus (separuh dari 81% kasus membangun) memiliki NPV L1 negatif, jadi harus langsung L1+L2. | Tambahkan cabang paket dan kas US$733 ribu pada gambar dan rekomendasi. |
| AK-10 | Abstrak; §6.7 | Minor | "28% menjadi 6%" mengandaikan pengukuran tanpa galat; peluang rugi bila membangun 8%. | Tambahkan "paling baik" dan angka 8%. |
| AK-11 | §1.3 | Minor | Payable 53–55% membagi harga lapak dengan LME brief, bukan LME pada tanggal yang sama. Catatan riset menyebut ~63% bila LME US$34.615 (belum terverifikasi); itu di atas ambang 61,2%. | Nyatakan basis tanggal dan rentangnya. |
| AK-12 | Gambar 5.1 | Minor | Garis menghubungkan produk alternatif; lingkaran optimum jatuh di L3v, bukan rekomendasi L2. | Hapus garis; tandai L3v lolos hipotetis. |
| AK-13 | Lampiran A, I, K | Minor | Rujukan usang "Gambar 3" dan "Gambar L.1"; batas Zn tercetak 0; x_sb 0,0013; "flux" dan "fluks" bercampur. | Sunting ulang. |

## 3. Hasil uji kode dan sitasi

U1 dan U2: 10.000 iterasi; U3 dan U4: 3.000. Seed 42, NPV dalam US$ ribu.

| Uji | Hasil |
|---|---|
| Dasar 7,5 t | L2 155, 72%: cocok dengan naskah |
| U1, skala | 5,5 t: L1 −202, L2 −88. 6,6 t: L1 −165, L2 45. Pada 6,0 t (3.000 iterasi): L2 −27 |
| U2, CAPEX 0,5–1–2 | L2 42, peluang positif 58%, L0 31% |
| U3, payable L2 −15/+3 | L2 −2, peluang positif 53%; L3 menjadi tertinggi (48) |
| U4, p0 acak | EVPPI p0 87; payable L1 31 |
| Bias binning | 5–50 bin dan tiga seed: payable L1 28–34, CAPEX 17–22. Dugaan bias besar **tidak terbukti** |
| Pajak, susut, nilai buku sisa | Konsisten; tanpa rugi fiskal pada kasus dasar |

| Sitasi | Dicek ke research_notes |
|---|---|
| [5] 982 °C, 1,2 Pa, Pb 0,6–10% | Mendukung |
| [30] 792–850 kWh/t; 98,8–99,6% | Mendukung, tetapi bukan uji independen (AK-05) |
| [13] Ag 179 ppm, Sb 1.250 ppm | Mendukung |
| [35] hasil Sn 97,6–99,99% | Mendukung |
| [3] 53–55% | Mendukung dengan syarat (AK-11) |
| [2] 6.000 t per tahun | **Tidak mendukung** (AK-07) |

## 4. Pertanyaan tersulit

1. Pada 5,5 t/bulan Tabel 1 menyarankan L1, tetapi rata-rata simulasi negatif. Mana yang diikuti direksi?
2. Mengapa ketidakpastian harga crude tin, yang tanpa standar, lebih sempit daripada paduan berstandar ISO?
3. Bila harga Sn kembali ke rata-rata 2016–2025 pada tahun ketiga, berapa kerugiannya dan apa jalan keluarnya?
