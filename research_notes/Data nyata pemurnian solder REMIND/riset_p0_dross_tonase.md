# Riset p0, status dross S1, dan tonase board TV REMIND

Disusun 6 Des 2026 (rencana langkah 3, bagian A). Sumber dibuka lewat pencarian web dan pembacaan halaman. Kolom "Dibaca" menyatakan apa yang benar-benar terbaca: **teks** = halaman dibuka langsung; **cuplikan** = hanya ringkasan hasil pencarian.

## 1. p0: payable solder kasar

Tidak ditemukan harga beli solder bekas atau dross dari pengepul maupun smelter di Indonesia. Halaman marketplace Indonesia (Tokopedia, Indotrading) hanya memuat harga jual solder baru. Pembanding terdekat adalah harga lapak skrap di AS.

**Harga lapak Rockaway Recycling (New Jersey, AS).** Halaman bertanggal "Last Updated: 12/06/2026"; tanggal per kelas tidak ada.

| Kelas | Harga (US$/lb) | Payable tersirat, basis Sn+Pb | Payable tersirat, basis Sn saja | Dibaca |
|---|---|---|---|---|
| 20–39% Sn | 3,08 | 50,3% | 55,4% | teks |
| 40–49% Sn | 4,46 | 50,8% | 53,5% | teks |
| 50–59% Sn | 5,38 | 51,0% | 52,8% | teks |
| 60–69% Sn | 6,30 | 51,5% | 52,7% | teks |
| Solder ber-Cu (Sn-Cu, kadar tidak disebut) | 5,00 | – | – | teks |
| Dross solder ("mostly tin oxides and solder") | 1,10 | – | – | teks |
| Timbal | 0,55 | – | – | teks |

Hitungan payable tersirat (dilakukan sendiri):
- Memakai harga LME brief (Sn US$40.825/t, Pb US$1.786/t) dan titik tengah kelas.
- Bila harga LME saat ini lebih rendah (satu agregator menulis US$34.615/t per 30 Nov 2026, belum diverifikasi), payable tersirat kelas 40–49% naik ke ~63%.

**Implikasi ke model.**
- Lapak AS membayar sekitar 53–55% nilai Sn terkandung untuk solder Sn-Pb bersih, konsisten di semua kelas.
- Bila solder REMIND (43,4% Sn) dihargai seperti kelas 40–49%, p0 = **55,5%**, sama dengan base model (55%).
- Solder REMIND lebih kotor (Al 9,9%, Cu 4,6%), jadi pembeli kemungkinan memberi potongan. Artinya p0 = 55% cenderung batas atas, bukan batas bawah.
- Keterbatasan: ini lapak eceran AS dengan lot kecil, bukan pasar Indonesia, dan tanggal per kelas tidak diketahui.

URL:
- https://rockawayrecycling.com/metal/40-49-sn-solder/
- https://rockawayrecycling.com/metal/20-39-sn-solder/
- https://rockawayrecycling.com/metal/50-59-sn-solder/
- https://rockawayrecycling.com/metal/60-69-sn-solder/
- https://rockawayrecycling.com/metal/copper-bearing-solder/
- https://rockawayrecycling.com/metal/solder-dross-drippings/
- https://rockawayrecycling.com/metal/lead/

## 2. Status dross S1

| Pertanyaan | Temuan | Sumber | Dibaca |
|---|---|---|---|
| Apakah dross tergolong limbah B3? | **Belum terjawab langsung.** Lampiran IX PP 22/2021 (daftar limbah B3) tidak terbaca: PDF resmi lebih dari 10 MB dan gagal diunduh lewat alat baca web. Satu berita Pangkalpinang menulis *tin slag* tergolong limbah B3 kategori 2 menurut lampiran PP 22/2021. | berita (cuplikan); https://peraturan.go.id/id/pp-no-22-tahun-2021 | cuplikan |
| Bolehkah limbah B3 diserahkan ke pemanfaat? | **Boleh.** Pasal 297 ayat (1)–(2): penghasil boleh menyerahkan limbah B3 kepada pihak lain, yaitu pengumpul, pemanfaat, pengolah, atau penimbun. Ayat (3): pihak penerima wajib memiliki Perizinan Berusaha untuk pengelolaan limbah B3. Pasal 297 yang terbaca mengatur kasus melewati batas waktu penyimpanan; pasal umum penyerahan belum dibaca. | https://pasal.id/peraturan/pp/pp-no-22-tahun-2021/pasal-297 | teks (OCR) |
| Bolehkah dimanfaatkan sebagai bahan baku? | **Boleh.** Pasal 1 angka 89: pemanfaatan menghasilkan produk sebagai substitusi bahan baku, bahan penolong, dan/atau bahan bakar. Pasal 321: Persetujuan Teknis pemanfaatan, termasuk substitusi bahan baku, uji produk minimal sekali per 6 bulan, dan tenaga bersertifikat. | https://pasal.id/peraturan/pp/pp-no-22-tahun-2021/pasal-321 | teks (OCR) |
| Berapa harga dross? | Lapak AS: dross solder US$1,10/lb = **US$2,43/kg**. Model saat ini memberi kredit setara **US$8,80/kg dross** (40% nilai Sn untuk dross yang kaya Cu₆Sn₅). | Rockaway (di atas) | teks |

**Implikasi ke model.**
- Secara hukum, dross yang tergolong B3 tetap bisa "dijual" dengan cara diserahkan ke pemanfaat berizin, misalnya smelter Pb/Sn sekunder dengan Persetujuan Teknis, disertai manifest. Kata yang tepat di naskah adalah "diserahkan ke pemanfaat limbah B3 berizin dengan kompensasi", bukan "dijual bebas".
- Kredit dross di model kemungkinan **terlalu tinggi**. Pembanding lapak AS hanya ~28% dari kredit model per kg. Pembandingnya pun tidak setara: dross lapak berupa oksida dengan kadar Sn yang tidak diketahui, sedangkan dross S1 kita kaya intermetalik Cu₆Sn₅ yang dipotong karena Cu tinggi.

## 3. Tonase board TV REMIND

| Data | Nilai | Sumber | Dibaca |
|---|---|---|---|
| Tonase REMIND 2026 | Tidak dipublikasikan. Kampanye #ByeByeBox bersama XLSMART menargetkan 600 kg di ITB (14 Sep 2026); ini skala pilot. | teknologi.bisnis.com, 14 Sep 2026 | cuplikan |
| Laju historis REMIND | ~3.500 t e-waste (Sep 2023–Mei 2025) ≈ 175 t/bulan untuk semua jenis e-waste; target 6.000 t akhir 2025 | catatan riset tim sebelumnya (`remind_dan_biaya_indonesia.md`) | – |
| Sn dan Pb di board TV CRT utuh | Sn 4,21%, Pb 3,15% (rata-rata board 1980–2005) | Adie dkk. 2017, Environ. Technol. 38(13–14) | cuplikan (abstrak) |
| Timbulan e-waste nasional | ~2 juta t/tahun (estimasi 2026); KLH 2024 menulis 6.345 t, angka yang bertentangan dengan estimasi lain | katadata.co.id 2026 | cuplikan |

**Implikasi ke model.**
- Brief mengasumsikan 300 t board TV/bulan dengan yield solder 2,5%, sehingga 7,5 t solder/bulan.
- Seluruh e-waste REMIND sekitar 175 t/bulan, dan board TV hanya sebagian dari itu. Pada yield 2,5%, solder realistis ≤4,4 t/bulan, kemungkinan jauh lebih rendah.
- Itu di bawah titik silang L1–L2 (7,3 t), sehingga model memilih L1 atau L0.
- Yield 2,5% sendiri masih di bawah potensi: board CRT memuat hingga ~7% Sn+Pb, tidak semuanya dalam bentuk solder.

## 4. Ringkasan untuk keputusan

| Parameter | Base model sekarang | Temuan riset | Arah |
|---|---|---|---|
| p0 | 55% | ~53–55% untuk solder bersih di lapak AS; solder REMIND lebih kotor | base masuk akal, cenderung batas atas |
| Status dross | dijual, kredit 40% nilai Sn (US$8,80/kg) | secara hukum bisa diserahkan ke pemanfaat berizin; harga lapak dross solder US$2,43/kg | kredit kemungkinan terlalu tinggi |
| Skala | 7,5 t solder/bulan (brief) | REMIND ~175 t e-waste/bulan semua jenis, sehingga solder ≤4,4 t/bulan | skala nyata kemungkinan di bawah titik silang L1–L2 |

## 5. Keputusan tim (6 Des 2026) dan dampaknya ke model

| Keputusan | Diterapkan |
|---|---|
| Kredit dross dikalibrasi ke harga lapak (~US$2,4/kg) | `pay_dross_sn` 0,40 → 0,11 (kredit US$2,42/kg dross pada base); rentang MC 0–0,40 |
| Skala base tetap 7,5 t (brief); skala realistis disorot di pohon keputusan | tanpa perubahan model |
| Lampiran IX diunduh untuk mencari kode B3 dross | gagal: PDF resmi (483 hlm) hanya batang tubuh dan penjelasan; lampiran adalah file terpisah, dan server JDIH Setkab tidak bisa diakses dari lingkungan kerja. Dross diperlakukan sebagai limbah B3 (asumsi konservatif) |

Hasil model sesudah kalibrasi kredit dross (dross diserahkan ke pemanfaat berizin, p0 55%):

| Skala (t solder/bulan) | NPV L1 | NPV L2 | NPV L3 | Level terbaik | Ambang p0 L1 | Ambang p0 L2 |
|---|---|---|---|---|---|---|
| 2,5 | −0,12 | −0,28 | −0,53 | L0 | 49,7% | 41,8% |
| 4,4 (realistis) | −0,01 | −0,11 | −0,40 | L0 | 54,8% | 52,2% |
| 7,5 (brief) | 0,18 | 0,20 | −0,13 | L2 | 57,8% | 58,2% |

Pada skala realistis REMIND, tidak ada level yang layak kecuali p0 < ~55%. Pada skala brief, L1 dan L2 hampir seri dengan ambang p0 ~58%.

## 6. Belum terjawab

- Kode dan kategori dross peleburan timah/timbal di Lampiran IX PP 22/2021. Perlu mengunduh PDF resmi (>10 MB).
- Harga pemanfaat atau smelter domestik untuk dross Cu-Sn-Pb.
- Porsi board TV dalam e-waste REMIND.
