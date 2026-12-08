# Rencana langkah 2b: literatur dross, status dross, dan waterfall

Disusun 6 Des 2026, setelah commit `832a8b3` di branch `perbaikan-audit`. Menunggu persetujuan sebelum dieksekusi.

## Tujuan

Mengetahui perubahan mana yang menjatuhkan NPV L2 dari US$1,53 juta ke US$0,88 juta, mengganti asumsi lelehan terbawa dross dengan angka bersumber, lalu menyiapkan bahan untuk keputusan tesis. Naskah, gambar, dan lampiran tidak disentuh di langkah ini.

## Urutan

### A. Waterfall (dikerjakan pertama)

Waterfall dikerjakan sebelum literatur supaya kita tahu dulu seberapa besar peran parameter dross.

1. Buat skrip terpisah `model/waterfall.py`. Model tidak diubah: semua perilaku lama bisa dipanggil lewat parameter.
2. **Langkah 0 = model lama.** Parameternya: `s2_p` 2, `s2_dt_industri` 255, `eta_vdf` 0,29, `s1_cu_ke_cu6sn5` 0,80, `s1_terbawa` 0, `s1_sn_per_lain` 0, `ramp` 0, `eksp_capex` 0, `eksp_operator` 0, `pen_pb` 0, ditambah sebaran Monte Carlo lama.
   - **Uji lulus:** langkah 0 harus mereproduksi angka lama: NPV L1/L2/L3 1,38/1,53/1,25; L2 terbaik 81%; titik silang 5,0 dan 17,6 t.
   - Bila tidak tereproduksi, berhenti dan laporkan.
3. Terapkan perubahan satu per satu, kumulatif, dengan urutan tetap:

   | No | Perubahan | Butir audit |
   |---|---|---|
   | 1 | Titik desain S2 Metallo + kalibrasi ulang efisiensi tungku | B1 |
   | 2 | Fraksi Cu ke Cu₆Sn₅ 96,6% | B3 |
   | 3 | Sn terikat Fe/Ni | B3 |
   | 4 | Lelehan terbawa dross | B3 |
   | 5 | Masa naik produksi | B11 |
   | 6 | CAPEX dan operator ikut skala | A4 |
   | 7 | Potongan Pb | A3 |
   | 8 | Payable acak bebas per level (hanya Monte Carlo) | A3 |
   | 9 | p0 40–90% (hanya Monte Carlo) | A5 |
   | 10 | CAPEX 0,5–2×, dross 0–0,6, rentang baru lain (hanya Monte Carlo) | B10 |

4. **Catat tiap langkah:**
   - recovery Sn L2;
   - NPV L1, L2, L3;
   - level terbaik;
   - ambang p0 L2;
   - titik silang L1–L2 dan L2–L3;
   - di 7,5 t: peluang L2 terbaik dan peluang L0.
5. **Cek silang ke angka juri.** Pada model lama, hanya dengan payable acak bebas, juri menghitung L2 terbaik 62%. Hanya dengan eksponen CAPEX 0,6 pada S3, juri menghitung titik silang L2–L3 36–38 t. Bila hasil saya jauh berbeda, perbedaannya dijelaskan.
6. **Keluaran:** `audit/waterfall.md` berisi satu tabel dan satu paragraf temuan.

### B. Literatur lelehan terbawa dross

1. **Cari sumber yang memberi kandungan logam terbawa di dross padat.** Target utama:
   - dross Cu dari pemurnian timbal kasar (*copper drossing* bullion Pb);
   - dross Sn-Cu dari pemurnian timah;
   - dross solder (bak *wave soldering*).

   Sumber harus terbuka teks penuhnya atau setidaknya abstraknya, dan setiap angka dicatat beserta halamannya.
2. **Konversi.** Angka sumber dikonversi ke satuan model (kg lelehan per kg padatan dross). Cara konversinya ditulis di tabel asumsi.
3. **Bila ada ≥2 sumber:** base = nilai tengah, rentang Monte Carlo = rentang sumber.
4. **Bila tidak ada sumber yang bisa dibuka:** parameter tetap diberi label "asumsi tim", rentang 0,5–2 dipertahankan, dan saya laporkan ke kamu sebelum lanjut.
5. Ubah satu parameter di `ASUMSI` dan `SEBARAN`, jalankan model, lalu catat selisihnya terhadap langkah 10 waterfall.

### C. Status dross S1

1. **Base:** dross dijual ke smelter berizin dengan kredit 40% nilai Sn (seperti sekarang).
2. **Tambah skenario wajib "tanpa kredit dross"** (kredit 0). Skenario ini dilaporkan berdampingan di tiga tempat: tabel tekno-ekonomi §5, ambang p0 §6, dan peta keputusan §8.
3. **Biaya pengelolaan dross sebagai limbah B3** per kg hanya dimasukkan bila ada tarif bersumber. Bila tidak ada, skenario hanya memakai kredit 0, dan keterbatasan itu disebut.
4. Kredit 40% berlaku pada seluruh Sn di dross, termasuk lelehan yang terbawa, karena smelter membayar menurut kadar Sn dross. Ini ditulis eksplisit di tabel asumsi.

### D. Bahan keputusan tesis

Tiga opsi tesis dibandingkan dengan angka hasil A–C. Keputusan tetap di tangan kamu.

## Asumsi baru di langkah ini

- **A:** tidak ada.
- **B:** angka dari sumber, atau dilaporkan bila tidak ditemukan.
- **C:** tidak ada, kecuali tarif B3 yang bersumber.

## Verifikasi

- Self-check `cek()` lolos setelah setiap perubahan model.
- Waterfall langkah 0 mereproduksi angka lama.
- Langkah 10 waterfall sama dengan `output_case02.md` saat ini.
- Satu commit per bagian (A, B, C).

## Di luar lingkup

- Naskah, gambar 1–5, lampiran K dan L.
- Inkonsistensi model yang belum ditangani:
  - CAPEX L3 dibebankan di tahun 0 padahal L3 dibangun bulan 15–21;
  - energi S2 efektif 950 kWh/t, di batas atas pembanding.

  Keduanya akan diusulkan terpisah.
- Verifikasi contoh paten Metallo (~1% Pb pada 982 °C dan 1,2 Pa). Bisa ditambahkan ke B bila kamu mau.

## Waktu

Tenggat 13 Des 2026 pukul 23.59 WIB. Perkiraan: A setengah hari, B setengah hari (tergantung akses sumber), C satu sampai dua jam.
