# Rencana langkah 3: riset data REMIND, skenario pemulihan dross, lalu naskah

Disusun 6 Des 2026 dari keputusan tim (`RINGKASAN_TIM_2026-12-06.md` §8). Menunggu persetujuan sebelum dieksekusi.

## Keputusan yang menjadi dasar

- **Tesis:** aturan keputusan berangka, disajikan sebagai pohon keputusan.
- **Kebaruan:** pemulihan logam dari dross S1, dihitung dalam dua skenario.
- **Status dross:** base dijual ke smelter, skenario limbah B3 ditampilkan berdampingan.
- **Data REMIND:** riset dari sumber publik dulu, lalu diputuskan ulang.
- **Review:** simulasi 5 juri ulang.

## A. Riset data dari sumber publik

Tujuannya mencari angka untuk tiga parameter yang paling menentukan, atau setidaknya mempersempit rentangnya.

1. **p0 (payable solder kasar atau dross Sn-Pb di Indonesia).** Yang dicari:
   - harga beli solder bekas atau dross timah dari pengepul dan smelter domestik;
   - skema harga PT Timah Industri atau pembeli solder lain;
   - kuotasi publik di marketplace B2B (Indotrading, Alibaba Indonesia).

   Saat ini p0 bersandar pada satu blog dealer Shenzhen.
2. **Status dross S1.** Yang dicari:
   - apakah dross Cu-Sn-Pb dari pemurnian solder tergolong limbah B3 (kode di Lampiran IX PP 22/2021);
   - apakah limbah B3 boleh dijual sebagai bahan baku ke smelter berizin (mekanisme "pemanfaatan limbah B3");
   - smelter atau pemanfaat berizin yang menerima dross timah/timbal di Indonesia.
3. **Tonase board TV REMIND.** Yang dicari:
   - laporan dan berita terbaru REMIND;
   - data timbulan e-waste TV di Jabodetabek;
   - yield solder per ton board dari literatur.

   Tujuannya memperkirakan skala realistis dibandingkan asumsi brief (7,5 t solder/bulan).

**Keluaran:** `research_notes/Data nyata pemurnian solder REMIND/riset_p0_dross_tonase.md`. Isinya satu tabel per parameter: nilai, sumber (URL dan tanggal akses), dan bagian sumber yang benar-benar dibuka. Sumber yang tidak bisa dibuka ditandai.

**Gerbang:** hasil riset saya laporkan dulu, lalu pertanyaan 4 diajukan ulang dalam bentuk pilihan ganda (memakai temuan sebagai base, sebagai skenario, atau tetap asumsi). Model tidak diubah sebelum ada jawaban.

## B. Model: dua skenario pemulihan dross S1

Lelehan Sn-Pb yang terbawa padatan dross sekarang hilang 60% (`s1_dross_pulih` = 40%). Sn yang terikat Cu₆Sn₅ dan FeSn₂/Ni₃Sn₄ tidak ikut dipulihkan oleh kedua skenario: itu senyawa, bukan lelehan.

1. **Skenario a: pengepresan/*sweating* lebih baik.** `s1_dross_pulih` 40% → 70%.
   - Rentang 40–70% di model sekarang masih asumsi tanpa sumber. Saya cari sumbernya: paten pengepresan dross solder US 6.666.370 menyebut recovery 80–90%, dan WO 95/25823.
   - Bila sumber ditemukan, angkanya dipakai. CAPEX alat press dicari dari sumber; bila tidak ada, ditandai asumsi dengan rentang lebar.
2. **Skenario b: perlakuan natrium sulfida (Asarco, US 4.033.761).** Lelehan terbawa dibebaskan hampir seluruhnya.
   - Kebutuhan reagen diambil dari contoh paten (rasio natrium sulfida terhadap dross), dengan harga reagen bersumber.
   - Produk sampingnya matte Cu.
   - CAPEX kettle tambahan: dari sumber, atau asumsi yang ditandai.
   - Saya juga memeriksa apakah paten itu berlaku untuk dross solder Cu-Sn. Paten itu punya contoh dross solder (Contoh 3); bagiannya akan dibaca utuh.
3. **Implementasi.** Satu sakelar `s1_pulih_skenario` (0 = base, 1 = a, 2 = b), ditulis lebih dulu sebagai uji di `cek()`:
   - skenario a hanya mengubah fraksi pulih;
   - skenario b membebaskan seluruh lelehan terbawa dan menambah biaya reagen.
4. **Laporan.** Tabel baru di `output_case02.md`: recovery Sn L1/L2, NPV L1–L3, ambang p0, dan titik silang L1–L2 untuk base, a, dan b. Setiap skenario juga dicek dalam kondisi dross dijual dan dross limbah B3.
5. **Waterfall.** Kedua skenario ditambahkan sebagai baris di `audit/waterfall.md`.

## C. Keputusan ulang data REMIND (gerbang A)

Lihat A. Hasilnya bisa mengubah base p0, status dross, atau skala di model. Satu perubahan per langkah, dan NPV dicatat tiap kali.

## D. Tulis ulang naskah

Rencana rincinya ditulis terpisah setelah A–C, karena angkanya baru pasti di sana. Garis besarnya:

- **Isi utama:** tesis aturan keputusan, dengan pohon keputusan sebagai gambar utama (dibuat di `model/gambar.py`).
- **Kebaruan:** pemulihan dross.
- **Semua angka diambil dari model,** ditambah cek otomatis di `build.py` yang mencocokkan angka naskah dengan model (temuan C14).
- **Sisa temuan audit yang menyentuh naskah, lampiran, dan format:** B4, B5, B6, B8, B9, B11 (Lampiran L), B12, B13, B14, B15, B16, serta tingkat C.

## E. Simulasi 5 juri ulang

Dijalankan pada naskah baru, dengan peran yang sama seperti audit pertama. Hasilnya dibandingkan dengan skor awal (~59).

## Asumsi baru

- **A:** tidak ada.
- **B:** CAPEX alat press dan kettle natrium sulfida, bila tidak ada sumber. Akan ditandai "asumsi tim" dan dilaporkan sebelum dipakai di naskah.

## Verifikasi

- `cek()` lolos setelah setiap perubahan.
- Uji untuk sakelar skenario ditulis sebelum kodenya.
- Waterfall langkah 0 tetap mereproduksi model lama.
- Satu commit per bagian.

## Urutan dan perkiraan waktu

| Bagian | Isi | Perkiraan |
|---|---|---|
| A | Riset | setengah hari |
| B | Model | setengah hari |
| C | Keputusan | sebentar, menunggu jawabanmu |
| D | Naskah | 1–1,5 hari |
| E | Simulasi juri | setengah hari |

A dan B saling bebas. Saya kerjakan A dulu karena hasilnya bisa mengubah base case yang dipakai B.
