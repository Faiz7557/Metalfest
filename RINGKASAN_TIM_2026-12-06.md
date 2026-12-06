# Update EA Case 02: hasil audit, angka model baru, dan keputusan tesis

*Status per 6 Desember 2026. Tenggat EA: Minggu, 13 Desember 2026, 23.59 WIB.*

Singkatnya: draf EA kita sudah diaudit dan sebagian sudah diperbaiki. Setelah modelnya dibetulkan, klaim utama naskah ("L2 terbaik, NPV US$1,53 juta") **tidak bertahan lagi**. Kita perlu memutuskan tesis baru sebelum naskah ditulis ulang. Ada tiga hal yang perlu kalian baca: §4 (angka baru), §5 (pilihan tesis), dan §6 (yang bisa dibantu).

---

## 1. Istilah yang dipakai

| Istilah | Arti |
|---|---|
| **L0** | Kondisi sekarang: REMIND menjual solder kasar Sn-Pb apa adanya. |
| **L1** | Paduan Sn-Pb bersih. Al dibuang di S0 dan Cu dibuang lewat *drossing* di S1. |
| **L2** | *Crude tin* ~99% Sn, sesudah distilasi vakum S2 menguapkan Pb. |
| **L3** | Katoda Sn ≥99,9%, sesudah elektrorefining S3. |
| **p0** | Persentase harga LME yang dibayar pembeli untuk solder kasar REMIND sekarang. Ini *baseline* yang harus dikalahkan. |
| **Payable** | Persentase harga LME yang dibayar pembeli untuk produk kita (L1/L2/L3). |
| **Dross S1** | Kerak padat (kristal Cu₆Sn₅ dan pengotor lain) yang dikutip di tahap S1. Kerak ini ikut membawa sebagian lelehan Sn-Pb. |

## 2. Yang sudah dikerjakan

1. **Audit draf EA.**
   - Ada lima simulasi juri (metalurgi, tekno-ekonomi, K3, praktisi, format), ditambah cek angka dan cek sitasi.
   - Semuanya menghasilkan 36 butir perbaikan, dengan skor simulasi sekitar 59/100.
   - Rinciannya di `audit/DAFTAR_TEMUAN.md`.
2. **Sitasi yang salah sudah diperbaiki di naskah.** Ini paling mendesak karena bisa dibaca sebagai pemalsuan referensi, dan itu berujung diskualifikasi.
   - Kalimat elektrorefining menyitir paper berelektrolit fluosilikat, padahal kita menulis sulfat. Sumbernya sudah diganti dengan sumber yang benar-benar membahas sulfat.
   - Frasa "larutan mendekati ideal" dihapus. Sumber kita sendiri menulis sebaliknya.
   - Batas Cu sebelum distilasi dibetulkan dari 0,1% ke 0,45%, sesuai paten.
   - Sumber kadar Ag diganti dengan sumber aslinya, dan metadata daftar pustaka dirapikan.
3. **Model dibetulkan sesuai temuan juri.**
   - Payable tiap level sekarang diuji terpisah, bukan digeser bersama.
   - Rentang p0 diperlebar.
   - CAPEX ikut skala.
   - Suhu desain distilasi pindah ke titik industri (982 °C, 1,2 Pa), bukan lagi ~1.244 °C.
   - Kehilangan Sn di dross S1 dihitung lebih lengkap.
   - Klaim "emisi terhindar" dihapus, karena di kondisi sekarang pun solder kasar sudah didaur ulang pembelinya.
   - Tahun pertama diberi masa naik produksi.
4. **Analisis *waterfall*.** Perubahan diterapkan satu per satu untuk melihat mana yang menurunkan NPV. Model kita juga mereproduksi dua hitungan juri dengan tepat, jadi implementasinya bisa dipercaya. Hasilnya di `audit/waterfall.md`.
5. **Satu asumsi kunci diganti dengan angka dari literatur.** Ini lelehan Sn-Pb yang ikut terbawa dross.
   - Sumbernya paten dross Cu industri: Mount Isa/CSIRO (US 4.678.507) dan Asarco (US 4.033.761).
   - Nilainya 0,8–2,8 kg lelehan per kg padatan dross. Kita pakai median, 1,5.

## 3. Kenapa angkanya turun

Penurunan NPV L2 dari US$1,53 juta ke US$0,73 juta berasal dari:

| Penyebab | Dampak ke NPV L2 |
|---|---|
| Lelehan Sn-Pb terbawa dross S1 (recovery Sn L2: 87% → 69,5%) | −0,51 juta |
| Sn terikat Cu₆Sn₅ (pakai hasil CALPHAD) dan intermetalik Fe/Ni | −0,17 juta |
| Masa naik produksi tahun pertama | −0,12 juta |
| Suhu desain distilasi, CAPEX ikut skala, potongan harga Pb | ~0 pada skala 7,5 t |

## 4. Angka model sekarang (7,5 t solder/bulan, skenario brief)

| | L1 | L2 | L3 |
|---|---|---|---|
| Recovery Sn | 70,1% | 69,5% | 67,8% |
| NPV bila dross S1 **dijual** ke smelter (US$ juta) | 0,73 | 0,73 | 0,39 |
| NPV bila dross S1 jadi **limbah B3** (US$ juta) | −0,05 | −0,02 | −0,35 |
| Ambang p0 (NPV = 0), dross dijual | 66,1% | 66,5% | 61,3% |
| Ambang p0, dross limbah B3 | 54,3% | 54,7% | 49,5% |
| Peluang jadi level terbaik (Monte Carlo, 10.000 iterasi) | 37% | 16% | 3% |

Peluang tidak ada level yang layak (tetap di L0): **43%**.

Temuan penting:

- **L1 dan L2 praktis seri.** L2 hanya unggul bila pembeli membayar *crude tin* minimal **7,9 poin** lebih tinggi daripada paduan L1. Asumsi kita 8 poin, dan belum ada penawaran pembeli.
- **Kelayakan bergantung pada dross S1.** Kalau dross S1 bisa dijual ke smelter (kredit sekitar US$185 ribu/tahun), proyek layak pada p0 55%. Kalau harus diserahkan sebagai limbah B3, tidak ada level yang layak.
- **Skala menentukan.** L2 baru unggul atas L1 di atas **7,3 t solder/bulan**. REMIND sendiri melaporkan sekitar 175 t e-waste/bulan untuk semua jenis e-waste, sedangkan brief mengasumsikan 300 t board TV/bulan. Jadi skala nyata kemungkinan di bawah 7,3 t.
- **L3 tidak relevan untuk REMIND sekarang.** L3 baru unggul di atas sekitar 28 t solder/bulan.
- Biaya listrik kurang dari 1% nilai Sn, jadi energi tidak menentukan keputusan.

Sumber Monte Carlo: p0 diacak 40–90% dan CAPEX 0,5–2×. Angka 43% di atas sangat dipengaruhi pilihan rentang ini.

## 5. Keputusan yang dibutuhkan: tesis naskah

| Opsi | Bunyi tesis | Kelebihan | Kelemahan |
|---|---|---|---|
| **1. Tetap L2** | Pemurnian sampai *crude tin* (L2) layak pada 7,5 t solder/bulan. | Narasi lama tetap dipakai. | Keunggulannya tipis (NPV 0,73 lawan 0,73). Mudah dipatahkan juri. |
| **2. L1 utama** | Mulai dari paduan bersih (L1); naik ke L2 hanya bila syarat terpenuhi. | CAPEX paling kecil (US$120 ribu), dan paling sering terbaik di Monte Carlo. | Solusinya terlihat kurang "teknis", karena distilasi vakum jadi opsional. |
| **3. Aturan keputusan berangka** (rekomendasi) | Investasi layak hanya bila p0 < 66% dan dross S1 bisa dijual. L2 dipilih bila selisih payable ≥8 poin dan skala ≥7,3 t. L3 tidak sebelum ~28 t. Langkah pertama: ambil penawaran pembeli dan assay umpan. | Langsung menjawab pertanyaan brief ("sampai kemurnian berapa layak, pada skala berapa kesimpulan berubah, jawab dengan angka"). Paling tahan pertanyaan juri. | Tidak menunjuk satu pemenang; penulisannya harus tegas supaya tidak terkesan ragu. |

Untuk opsi mana pun, ada satu sudut kebaruan yang bisa diangkat tapi belum dihitung: **memulihkan logam yang terbawa dross S1**. Paten Asarco menunjukkan logam itu bisa dibebaskan lagi. Karena dross adalah sumber kehilangan Sn terbesar, ini titik perbaikan paling besar.

**Keputusan: opsi 3**, lihat §8.

## 6. Yang bisa dibantu tim (tidak bisa dikerjakan dari model)

1. **Tanya narahubung panitia** (LINE `irfan100506`, Manager ECC):
   - bagaimana kata dihitung (apakah judul, tabel, dan caption ikut);
   - apakah teks tabel dan caption di bawah 12 pt kena penalti.
2. **Buka template resmi EA** di folder Documents Format, lalu bandingkan halaman 1 dengan naskah kita.
3. **Kalau ada jalur ke REMIND**, tanyakan:
   - payable solder kasar yang mereka terima sekarang (p0);
   - apakah dross bisa dijual, atau selama ini diserahkan sebagai limbah B3;
   - berapa ton board TV per bulan yang sebenarnya.

   Tiga angka ini mengubah kesimpulan lebih kuat daripada perbaikan model apa pun.
4. **Lembar Pernyataan Orisinalitas** ditandatangani semua anggota dan dikumpulkan terpisah oleh ketua.

## 7. Langkah berikutnya setelah tesis dipilih

1. Tulis ulang naskah dengan angka baru, maksimal 1.500 kata dan 4 halaman isi. Isinya termasuk butir yang masih kurang dari brief: biaya per kg Sn, OPEX tetap dan variabel, titik impas, regulasi, dan bahaya gas arsin/stibin.
2. Perbarui gambar 1–5. **PDF di `paper/output/` saat ini masih memakai angka lama. Jangan dikirim ke panitia.**
3. Rapikan lampiran (catatan kerja dihapus, semua sumber masuk daftar pustaka) dan cocokkan format dengan template resmi.
4. Target submit: Minggu, 13 Desember, sebelum pukul 12.00 WIB. Ini memberi buffer 12 jam dari tenggat.

## 8. Keputusan yang sudah diambil (6 Des 2026)

| No | Topik | Keputusan |
|---|---|---|
| 1 | Tesis | **Aturan keputusan berangka** (opsi 3). Disajikan sebagai **pohon keputusan** (p0 → status dross → skala → selisih payable → level) sebagai gambar utama. |
| 1b | Abstrak | Kalimat kesimpulan utama memuat dua syarat: layak bila p0 < 66% dan dross S1 terjual; tanpa kredit dross ambangnya turun ke ~55%. |
| 2 | Kebaruan | **Pemulihan logam dari dross S1, dihitung di model**, dalam dua skenario: (a) pengepresan/*sweating* yang lebih baik, (b) perlakuan natrium sulfida seperti paten Asarco. |
| 3 | Status dross | Base case **dijual ke smelter berizin**; skenario limbah B3 ditampilkan berdampingan. |
| 4 | Data REMIND | **Riset dulu** dari sumber publik (p0, status dross, tonase board TV). Keputusan diambil ulang setelah datanya didapat. |
| 5 | Review | Naskah baru diuji ulang dengan **simulasi 5 juri**. |
---

*File pendukung (di folder proyek, branch `perbaikan-audit`):*
- `audit/DAFTAR_TEMUAN.md`: 36 temuan audit
- `audit/waterfall.md`: rincian penurunan angka
- `model/output_case02.md`: seluruh keluaran model
