# Audit Juri 5 Ronde 5: Format, Sistematika, Bahasa, Keterbacaan

Peran: juri teknis penulisan dan pemeriksa administrasi. Tanggal: 8 Des 2026. Commit: 8b1d7a0 (branch perbaikan-audit).

Objek yang diperiksa:
- PDF `Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb Board TV Kapan Membangun dan sampai Kemurnian Berapa_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf` (35 halaman, dibuat 8 Des 2026 14.45) dan DOCX bernama sama.
- Hlm. 1–4 dirender ulang 130 dpi dan dilihat sebagai gambar. Gambar 3 dan Gambar 6 diperbesar 200–250 dpi. Lampiran hlm. 15, 16, 23, 24, 28, 30, 31, 32, 34 dilihat sebagai gambar; sisanya lewat teks.
- Aturan: Preliminary Guidebook ECC hlm. 10–14 dan 22–23 (dirender 330 dpi, dibaca sebagai gambar), Notula TM #1 (teks penuh).
- `build.py` tidak dijalankan. Tidak ada file proyek yang diubah selain laporan ini.

Susunan PDF: isi hlm. 1–4 (penuh), Daftar Pustaka hlm. 5–7 (41 entri), Lampiran hlm. 8–35 (A sampai L, 28 halaman).

---

## 1. Ringkasan

Naskah lebih rapi daripada ronde 2. Halaman isi kini penuh 4 halaman, margin tepat, dan font hanya Times New Roman. Daftar Pustaka jauh lebih bersih. Berkas lama sudah keluar dari folder keluaran. Kelemahan utama bergeser ke penyajian logika gerbang. Nama gerbang G0a, G0, dan G2 hanya ada di gambar, tidak pernah di teks. Abstrak memakai istilah yang belum dijelaskan. Gambar 3 menyimpan dua tabel angka berhuruf 6,9 pt.

| Tingkat | Sisa temuan lama | Temuan baru | Jumlah |
|---|---|---|---|
| FATAL | 0 | 0 | 0 |
| BESAR | 1 (F-04) | 0 | 1 |
| SEDANG | 5 (F-03, F-05, F-13, F-19, F-22) | 3 (F5-01, F5-02, F5-03) | 8 |
| KECIL | 19 | 4 (F5-04 sampai F5-07) | 23 |

Status 33 temuan lama (23 ronde 1 dan 10 ronde 2): 7 SELESAI, 19 SEBAGIAN, 6 MASIH ADA, 1 TIDAK RELEVAN LAGI.

Batas kata: aman. Hitungan kata cara Word pada DOCX memberi 1.427–1.434 kata (margin 66–73). Hitungan paling ketat dari PDF memberi 1.482 (build tim: 1.487), margin 13–18. Risiko hanya muncul bila panitia ikut menghitung Daftar Pustaka (2.513 kata). Rincian di bagian 3.

---

## 2. Status temuan ronde 2

| ID | Temuan | Status | Bukti di naskah baru | Tingkat sisa |
|---|---|---|---|---|
| F-01 | Kata tugas di judul dikapitalkan | SELESAI | "untuk", "dan", "sampai" huruf kecil. | - |
| F-02 | Nama file berbeda dari judul | SELESAI | Nama file = judul hlm. 1 tanpa titik dua. | - |
| F-03 | Batas 1.500 kata, margin tipis | SEBAGIAN | Margin cara Word 66–73 kata; cara ketat 13–18 kata. Pertanyaan ke narahubung soal Daftar Pustaka belum terlihat. `paper/README.md` baris 33 masih menulis batas internal 1.470, sedangkan `build.py` memakai 1.490. | SEDANG |
| F-04 | Template resmi belum dibandingkan | MASIH ADA | `paper/README.md` baris 41: template "tidak ditemukan ... Bandingkan dengan template resmi sebelum submit." | BESAR |
| F-05 | Banyak teks bukan 12 pt | MASIH ADA | Afiliasi 11,1 pt; caption 9,9 pt; isi tabel dan catatan 9,0 pt (hlm. 1–3). Lampiran 8,5 pt. Tabel 7,0 pt di hlm. 10, 11, 15, 16, 23. Teks gambar sekitar 6,9 pt. | SEDANG |
| F-06 | Butir sistematika tidak tampak | SEBAGIAN | Label **Tujuan**, **Lingkup**, **Batasan**, **Asumsi**, **Kontribusi** ada. Label "rumusan masalah" dan "target teknis" belum ada. | KECIL |
| F-07 | "Distilasi Vakum Bertahap" bertentangan dengan isi | TIDAK RELEVAN LAGI | Judul sudah diganti dua kali. | - |
| F-08 | Istilah asing tegak | SEBAGIAN | Hlm. 1–4 masih tegak: elektrorefining (abstrak, Tabel 1), skim, slime, bullion, liquidus, smelter (2 kali), listing, assay. Di gambar: "Recovery", "brief", "Liquation". Lampiran: "brief" 18 kali, "base" 18 kali. | KECIL |
| F-09 | Singkatan tanpa kepanjangan | SEBAGIAN | Kode V1/Y2 sudah keluar dari isi. Belum dipanjangkan: B3, CALPHAD, IRR, K3, AMDAL. Baru di gambar: UKL-UPL (Gambar 6), EVPPI (Gambar 5). Tabel 3 masih "rb", "jt", "th". | KECIL |
| F-10 | Gambar dirujuk tidak berurutan | SELESAI | Gambar 1–6 dirujuk berurutan; Tabel 2–3 juga. | - |
| F-11 | Teks gambar kecil dan bertumpuk | SEBAGIAN | Teks gambar 7 pt (tercetak sekitar 6,9 pt). p0 tanpa subskrip di Gambar 3 dan 4. Garis G2 memotong label "US$332 rb" di Gambar 6 (lihat F5-04). | KECIL |
| F-12 | Celah kata lebar, satuan terpisah | SEBAGIAN | Celah lebar: hlm. 1 "Tujuan: menentukan sampai"; hlm. 4 "Gambar 6), dan Surat Kelayakan". Angka terpisah dari satuan: "4,4 / t" dan "2,07 t / CO2" (hlm. 4), "6,3 / t/bulan" (hlm. 3). | KECIL |
| F-13 | Kesimpulan tanpa dampak keberlanjutan | MASIH ADA (mundur) | Kesimpulan (1)–(3) tidak menyebut emisi, Pb, atau K3. Kalimat "86% Sn+Pb umpan menjadi produk jual" kini pindah ke 3.4. Guidebook hlm. 13 butir 7 mewajibkan "potensi dampaknya terhadap ... keberlanjutan industri". | SEDANG |
| F-14 | Entri Daftar Pustaka tidak seragam | SEBAGIAN | [10] kini bertanggal akses. Sisa: pola peraturan dua macam ([18], [19], [31] "Berita/Lembaran Negara"; [12], [20], [29], [30], [40], [41] "Jakarta, tahun"); petik lurus di semua entri; [16] "1200c" bukan "1.200 °C". | KECIL |
| F-15 | Metadata PDF | MASIH ADA | Author "python-docx", Title kosong, Creator "WPS Writer". | KECIL |
| F-16 | Font lain, teks masuk margin | SEBAGIAN | CambriaMath hilang; seluruh PDF hanya Times New Roman. Margin kanan hlm. 1–4 tepat 2,50 cm. Sisa 6 baris lewat batas di hlm. 5, 6, 23, 29, 30. | KECIL |
| F-17 | Bahasa catatan kerja | SEBAGIAN | "belum dicek" hilang. Sisa: "kadar 100% di tabel hanya artefak" (hlm. 11). | KECIL |
| F-18 | Sumber Lampiran tidak di Daftar Pustaka | SELESAI | Semua nomor [1]–[41] dirujuk. Sisa kecil: "Asarco" tanpa nomor (hlm. 8). | - |
| F-19 | Lampiran berupa keluaran program | SEBAGIAN | Nama variabel snake_case 128 kali (hlm. 8–11, 23), termasuk di kalimat I.6 ("d_pay_L1, d_pay_L2, ..."). Notasi "@7,5 t" 39 kali. Cu6Sn5 tanpa subskrip di 7 halaman Lampiran. "950 .. 480" (hlm. 24); "dummy", "noise", "binning" (hlm. 23). Lampiran kini 28 halaman (ronde 2: 20). | SEDANG |
| F-20 | Tabel 1 dan Lampiran tidak dirujuk | SEBAGIAN | Lampiran yang dirujuk naik dari 3 menjadi 7 (A, B, F, G, I, K, L). Tabel 1 masih hanya muncul di caption. Lampiran C, D, E, H, J tidak dirujuk dari isi. | KECIL |
| F-21 | Penulis terpotong, nomor terbitan hilang | SELESAI | [11] kini "no. 1–2"; [35] memuat delapan penulis. | - |
| F-22 | Kepadatan angka, jejak otomatis | SEBAGIAN | 315 bilangan dalam 1.435 kata (satu tiap 4,6 kata, sama dengan ronde 2). Abstrak 24 bilangan dalam 135 kata. Kurung naik 46 → 64; titik koma 16 → 27. | SEDANG |
| F-23 | Notasi dan satuan tidak konsisten | SEBAGIAN | "~" 10 kali di isi; "rb/jt" di Tabel 3 dan Gambar 6, "ribu" di teks dan Gambar 5. Petik lengkung di abstrak, petik lurus di Daftar Pustaka dan Lampiran. Daftar Pustaka dan Lampiran satu kolom. | KECIL |
| F2-01 | Berkas berjudul lama di folder keluaran | SELESAI | `paper/output/` kini hanya memuat satu pasang PDF/DOCX dan folder pratinjau. | - |
| F2-02 | Tabel F.1 7 pt, angka terpotong | SELESAI | F.1 dipecah menjadi tiga tabel bersatuan US$ ribu (hlm. 15). Tidak ada angka terbelah. Sisa ukuran 7 pt dicatat di F-05. | - |
| F2-03 | Daftar Pustaka: judul tidak cocok klaim | SEBAGIAN | Klaim PbSO4 dan katode kini memakai paten yang cocok ([7] Govaerts 2023, [8] Figueroa 2019). Sisa: [14] berjudul "Special contract rules for tin" tetapi URL-nya "Chemical-composition-Tin.pdf". [27] GB 50919 tetap tanpa penerbit, dan "pasal 3.6" ada di entri. [13], [14], [16], [25], [26] tanpa tahun. | KECIL |
| F2-04 | Istilah asing di judul tegak | MASIH ADA | "Board" di judul baru tetap tegak; di abstrak dan isi *board* miring. | KECIL |
| F2-05 | Ruang kosong dan blok janggal | SEBAGIAN | Hlm. 1–4 kini penuh. Sisa: hlm. 35 hanya berisi Gambar L.1; hlm. 24 setengah kosong. | KECIL |
| F2-06 | Kalimat tidak gramatikal | SEBAGIAN | Selesai: catatan Tabel 1, "liquidus cairan", "Di sana", rentang Kesimpulan (4). Masih: "Intensitas rute L2 2.375 kWh dan 2,07 t CO2 per ton Sn, ..." tanpa predikat (hlm. 4); "Pembelinya smelter timah sekunder, ..." tanpa predikat (hlm. 3). | KECIL |
| F2-07 | Istilah teks, gambar, tabel berbeda | SEBAGIAN | Konflik slime dan lumpur anode hilang. Masih: "Recovery Sn L2" (Gambar 2a) dan "perolehan" (teks); "skala brief" (Gambar 2b, 4); p0 tanpa subskrip di gambar dan Lampiran; "kettle" ada di abstrak dan gambar tetapi tidak di teks isi. | KECIL |
| F2-08 | Rujukan isi berumur >10 tahun | SEBAGIAN | Kini 7 dari 19 rujukan isi terbit sebelum Des 2016 ([3], [4], [5], [6], [11], [17], [18]); ronde 2: 9. | KECIL |
| F2-09 | "S1" untuk tahap dan indeks Sobol | MASIH ADA | Hlm. 23: kolom "S1 NPV L1 @4,4 t" dan "S1 = indeks Sobol orde-1". | KECIL |
| F2-10 | Pemisah ribuan dan satuan terpenggal | SEBAGIAN | "°C" tidak lagi jatuh di awal baris. Suhu Kelvin tanpa titik ribuan masih 23 kali di hlm. 12 ("1126 K"), bercampur dengan "1.273 K". | KECIL |

---

## 3. Kepatuhan aturan lomba

### 3.1 Tabel aturan

| Aturan | Sumber dan kutipan singkat | Kondisi naskah | Status |
|---|---|---|---|
| Ukuran kertas | GB hlm. 10: "A4" | 595,3 x 841,9 pt di 35 halaman | PATUH |
| Orientasi dan kolom | GB hlm. 10: "Portrait (2 Kolom)" | Isi dua kolom; judul dan abstrak satu kolom; Daftar Pustaka dan Lampiran satu kolom | PATUH untuk isi; DP dan Lampiran ambigu |
| Jenis huruf | GB hlm. 10: "Times New Roman" | Hanya keluarga Times New Roman, tertanam | PATUH |
| Ukuran huruf | GB hlm. 10: "12 pt" | Isi 12 pt; caption 9,9; tabel 9,0; Lampiran 8,5 dan 7,0; gambar sekitar 6,9 pt | SEBAGIAN (F-05) |
| Perataan | GB hlm. 11: "Justify" | Teks isi rata kiri-kanan | PATUH |
| Spasi | GB hlm. 11: "1,15 (before-after 0 pt)" | Jarak baris 15,84 pt pada 12 pt | PATUH |
| Margin | GB hlm. 11: kiri 2,5; atas 2; bawah 2; kanan 2,5 cm | Hlm. 1–4: kiri 2,50; kanan 2,50; kotak teks atas 1,94–1,95; bawah ≥2,03 cm | PATUH |
| Halaman maksimum | GB hlm. 11: "4 halaman (exc. Daftar Pustaka & Lampiran)" | Isi tepat 4 halaman; Daftar Pustaka mulai hlm. 5 | PATUH |
| Jumlah kata | GB hlm. 11: "500-1500 kata" | 1.427–1.482 kata, tergantung cara hitung (3.2) | PATUH, margin tipis pada cara ketat |
| Bahasa | GB hlm. 11: "Bahasa Indonesia" | Bahasa Indonesia; istilah asing sebagian tegak | PATUH |
| Format file | GB hlm. 11: "PDF" | PDF 1.7 | PATUH |
| Judul | GB hlm. 11 butir 1: kapital tiap awal kata "sesuai kaidah kebahasaan", tebal, tengah | 14 pt tebal, tengah; kata tugas kecil; "Board" tegak | PATUH (sisa F2-04) |
| Nama file | GB hlm. 11 butir 2: "Judul_Nama Tim_Extended Abstract_Engineering Case Competition" | Sesuai; titik dua judul dibuang karena terlarang di nama berkas Windows | PATUH |
| Logo | GB hlm. 11 butir 3: logo "tidak diperbolehkan" | Tidak ada logo | PATUH |
| Isi judul | GB hlm. 12 butir 1: "merepresentasikan permasalahan dan konsep solusi engineering"; Notula hlm. 2 senada | Judul memuat masalah (pemurnian solder Sn-Pb) dan metode keputusan; rute rekayasa tidak tampak | SEBAGIAN (F5-05) |
| Sistematika butir 2–6 | GB hlm. 12 | Pendahuluan, label Tujuan/Lingkup/Batasan/Asumsi, 2.1 dengan BFD (Gambar 1), 2.2 metodologi, Bab 3 kelayakan | PATUH |
| Kesimpulan | GB hlm. 13 butir 7: sintesis, kontribusi, "dampaknya terhadap ... keberlanjutan industri" | Tanpa dampak keberlanjutan | SEBAGIAN (F-13) |
| Kata kunci | GB hlm. 13 butir 8: "lima (5) ... alfabetik" | Lima, urut alfabet | PATUH |
| Daftar Pustaka | GB hlm. 13 butir 9–10: semua sumber, "IEEE" | 41 entri, bernomor urut kemunculan, semua dirujuk | PATUH (sisa F-14, F2-03) |
| Lembar Orisinalitas | GB hlm. 13 Pengumpulan butir 2: wajib, terpisah | Tidak ada di folder proyek; README baris 47 mencatatnya | TIDAK BISA DICEK |
| Template resmi | GB hlm. 13 Pengumpulan butir 3: "mengikuti template" | Belum dibandingkan | BELUM (F-04) |
| Lampiran | GB hlm. 11 hanya mengecualikan Lampiran dari batas halaman; tidak ada batas jumlah halaman Lampiran | 28 halaman Lampiran + 3 halaman Daftar Pustaka = 31 halaman | DIPERBOLEHKAN secara tertulis |
| Referensi terbaru | Notula hlm. 2: "Tidak ada ketentuan, tetepi disarankan 5-10 tahun" | 7 dari 19 rujukan isi >10 tahun | Saran, bukan aturan |

### 3.2 Batas kata: cara hitung dan margin

Guidebook dan Notula tidak menulis cara panitia menghitung kata. Notula hlm. 3 membahas abstrak bahasa Inggris, tetapi tidak menjawab cara hitungnya. Aturan halaman mengecualikan Daftar Pustaka dan Lampiran secara eksplisit. Aturan kata tidak menulis pengecualian apa pun. Tafsir paling wajar: panitia menghitung halaman isi, mungkin dengan fitur hitung kata Word.

| Cara hitung | Cakupan | Hasil | Margin ke 1.500 |
|---|---|---|---|
| Word pada DOCX (token dipisah spasi), tanpa tanda baca tunggal | judul sampai kata kunci, termasuk tabel dan caption | 1.427 | 73 |
| Sama, tanda baca tunggal (–, =, ≥) ikut dihitung | sama | 1.434 | 66 |
| PDF hlm. 1–4, dipisah spasi | semua teks hlm. 1–4 | 1.435 | 65 |
| PDF hlm. 1–4, tanda hubung, garis miring, tanda pisah memisah kata | sama, setara cara `build.py` | 1.482 (build: 1.487) | 13–18 |
| + Daftar Pustaka hlm. 5–7 | bila panitia tidak mengecualikannya | 2.513 | −1.013 |
| Seluruh PDF | | sekitar 13.600 | jauh melewati |

Rincian hlm. 1–4: judul dan identitas 41 kata, abstrak 135, kata kunci 10, tabel 119. Teks di dalam Gambar 1–6 berupa gambar raster dan tidak terhitung oleh cara mana pun. Gambar 3 saja memuat sekitar 150 token teks.

Kesimpulan: aman. Dengan cara Word, margin 66–73 kata. Dengan cara paling ketat pun naskah masih di bawah 1.500. Batas internal 1.490 di `build.py` masuk akal. Perbarui angka 1.470 di `paper/README.md` agar selaras. Risiko tersisa hanya tafsir Daftar Pustaka ikut dihitung. Tanyakan tertulis ke narahubung sebelum unggah.

### 3.3 Potensi penalti (GB hlm. 22–23)

| Pelanggaran | Sanksi | Risiko |
|---|---|---|
| Melebihi batas kata atau halaman | −5 | Rendah (3.2). Halaman isi tepat 4. |
| Format penamaan berkas | −3 | Rendah. Pastikan ejaan "IRIS x GMBB" sama dengan nama terdaftar. |
| Logo | −5 | Tidak ada. |
| Plagiarisme; pemalsuan referensi | diskualifikasi | Tidak diperiksa dengan alat. Titik rawan referensi turun: [7] dan [8] kini cocok dengan klaim. Sisa [14] dan [27] (F2-03). |
| Karya sudah dipublikasikan | diskualifikasi | Tidak ada indikasi. |

---

## 4. Temuan baru

### F5-01 Nama gerbang tidak konsisten dan tidak didefinisikan di teks isi
- Tingkat: SEDANG
- Lokasi: hlm. 3–4; Gambar 3, Gambar 6.
- Bukti:
  - Teks hlm. 1–4 menyebut "G1" dua kali. "G0", "G2", dan "G0a" tidak pernah muncul di teks.
  - Gambar 3 memuat tiga gerbang: G0, G1, G2. Gambar 6 memuat empat: G0a, G0, G1, G2.
  - Kotak G0 di Gambar 3 menggabungkan dua gerbang di Lampiran L: G0a (bulan 6, data) dan G0 (bulan 18, izin).
  - Sumbu Gambar 6 memakai "UKL-UPL", dan baris "Fase 0: AMDAL". Keduanya tidak dijelaskan di isi.
- Masalah: gerbang adalah inti judul ("Bergerbang"). Pembaca isi tidak bisa mencocokkan Gambar 3 dengan Gambar 6.
- Aturan: kriteria terminologi (3%) dan koherensi; GB hlm. 12 butir 4 ("hubungan yang logis").
- Perbaikan: tambahkan satu kalimat di 3.3 setelah "Setiap gerbang (Gambar 3) adalah satu uji gabungan": "G0 sebelum membangun L1, G1 sebelum L2, G2 sebelum L3; pra-gerbang G0a menyaring data sebelum AMDAL dimulai (Gambar 6)." (sekitar 20 kata). Pangkas jumlah yang sama dari kalimat laju historis di 3.3 (38 kata). Contoh: hapus "porsi board TV menarik skala ke bawah, target 6.000 t pada akhir 2025 [15] (~8,9 t solder/bulan) ke atas." Detail itu sudah ada di Lampiran L.1. Di Gambar 6, ganti label sumbu menjadi "Bulan sejak mulai Fase 0".
- Usaha: kecil

### F5-02 Abstrak tidak berdiri sendiri
- Tingkat: SEDANG
- Lokasi: hlm. 1, abstrak (135 kata, 24 bilangan).
- Bukti:
  - "*kettle* L1, atau paket L1+L2": "kettle" tidak pernah dijelaskan di teks isi; "paket" baru dijelaskan di Lampiran I.6 dan L.1.
  - "data Fase 0" muncul dua kali tanpa penjelasan apa itu Fase 0.
  - "tungku *crude tin* 98,6% Sn (L2) bila kuotasinya ≥10,8 poin di atas paduan": "-nya" bisa merujuk ke tungku. Maksudnya *payable* crude tin yang ditawarkan pembeli.
  - "nilai kini bersih (NPV) paduan bersih (L1)": kata "bersih" berulang dengan dua makna.
- Masalah: juri membaca abstrak lebih dulu. Tiga istilah kunci tidak bisa dipahami tanpa membuka gambar atau Lampiran.
- Aturan: GB hlm. 10 butir 5 ("sistematis, ringkas, ... bahasa teknis yang tepat"); kriteria bahasa 3%.
- Perbaikan (netral kata): hapus kalimat "Fluks tidak memisahkan Sn dari Pb yang larut dalam satu fasa cair." (12 kata). Temuan itu sudah ada di Pendahuluan dan Kesimpulan. Pakai 12 kata itu untuk: "bangun L1 (atau L1 dan L2 sekaligus)" sebagai ganti "*kettle* L1, atau paket L1+L2"; "data uji awal (Fase 0)"; "bila pembeli menawar *crude tin* ≥10,8 poin *payable* di atas paduan". Ganti "paduan bersih (L1)" dengan "paduan Sn-Pb (L1)".
- Usaha: kecil

### F5-03 Gambar 3 menyimpan dua tabel angka 6,9 pt yang disebut "tabel A/B"
- Tingkat: SEDANG
- Lokasi: hlm. 3 Gambar 3; teks hlm. 4 ("ambang tabel B"); Lampiran L hlm. 31 ("Tabel B Gambar 3" dan "tabel B Gambar 3").
- Bukti: di bawah pohon keputusan ada tabel A (5 baris p0 x 6 kolom pemulihan) dan tabel B (4 skala x 3 baris). Hurufnya tercetak sekitar 6,9 pt, kira-kira separuh ukuran isi. Ambang inti aturan keputusan (76,8%, 10,8 poin, 0,149%) hanya ada di sini dan di abstrak.
- Masalah:
  - "tabel A/B" bertabrakan dengan penomoran Tabel 1–3. Kapitalisasinya juga tidak konsisten.
  - Sekitar 150 token teks berada di dalam gambar raster. Juri format yang teliti bisa menilai ini sebagai cara menghindari batas kata dan ukuran huruf.
- Aturan: GB hlm. 10 "Ukuran Huruf: 12 pt"; kriteria keterbacaan (3%).
- Perbaikan (netral kata): ganti "tabel A/B" menjadi "panel A/B" di `gambar.py`, teks hlm. 4, dan Lampiran L. Ringkas panel A menjadi tiga baris p0 (50, 55, 60%) dan empat kolom pemulihan (40, 60, 80, 90%). Ruang yang lepas dipakai untuk menaikkan huruf panel ke 8 pt. Tabel penuh tetap di Lampiran G.1.
- Usaha: kecil

### F5-04 Gambar 5 dan 6: label bertumpuk dan keterangan kurang
- Tingkat: KECIL
- Lokasi: hlm. 4.
- Bukti:
  - Gambar 6: garis putus G2 memotong label "US$3|32 rb" (diperbesar 250 dpi).
  - Gambar 6 tidak menjelaskan arti warna gelap, warna terang, dan arsir. Gambar L.1 menjelaskannya di caption ("arsir: bersyarat").
  - Gambar 5: sumbu "EVPPI" tanpa kepanjangan di isi. "abu" adalah ragam cakapan untuk "abu-abu". "biaya data 0a–0d" berbeda dengan "data 0a–0e" di Lampiran L.
  - "US$ rb" (Gambar 6) dan "US$ ribu" (Gambar 5) bercampur di halaman yang sama.
- Perbaikan: geser label CAPEX ke kiri garis gerbang di `gambar.py` baris 465. Tambah legenda kecil di dalam Gambar 6 (tidak menambah kata isi). Ganti sumbu Gambar 5 menjadi "Nilai informasi (US$ ribu; abu-abu: biaya data 0a–0e)". Seragamkan "ribu".
- Usaha: kecil

### F5-05 Judul baru: anak judul bergaya tanya dan rute rekayasa tidak tampak
- Tingkat: KECIL
- Lokasi: hlm. 1 dan nama file.
- Bukti: "Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb Board TV: Kapan Membangun dan sampai Kemurnian Berapa".
  - Anak judul berbentuk pertanyaan tidak langsung dan bernada lisan ("sampai kemurnian berapa").
  - "Bergerbang" adalah istilah bentukan. Pembaca baru memahaminya setelah Gambar 3.
  - Rute rekayasa (pemisah *dross*, distilasi vakum) tidak tampak. GB hlm. 12 butir 1 meminta "konsep solusi engineering".
- Perbaikan (pilihan, jumlah kata tetap): "Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb *Board* TV: Skala Bangun dan Batas Kemurnian yang Layak". Bila judul diubah, nama file dan `cek_angka_judul` ikut diubah. Bila judul dipertahankan, minimal miringkan "*Board*" (F2-04).
- Usaha: kecil

### F5-06 Tabel lebar Lampiran L.1 dan K.2: lebar kolom sama rata
- Tingkat: KECIL
- Lokasi: hlm. 30–31 (L.1, lima kolom), hlm. 28 (K.2, empat kolom).
- Bukti:
  - Semua kolom selebar sama. Kolom terakhir L.1 ("Gerbang sebelum fase berikutnya") memuat 60–90 kata per sel. Kolom "Bulan ke-" dan "CAPEX kumulatif" hampir kosong.
  - Baris "0-data" terbelah ke hlm. 31 dan menyisakan potongan "paket, ≥ 0" di puncak halaman.
  - Pola yang sama di K.2: kolom "Pengendalian" sampai 25 baris per sel.
- Masalah: tabel tinggi dan sempit sulit dipindai. Juri praktisi akan membuka L.1 karena Gambar 3 merujuk ke sana.
- Perbaikan: atur lebar kolom di `build.py`. L.1: 10/13/22/12/43%. K.2: 18/22/18/42%. Pasang `w:cantSplit` pada baris agar tidak terbelah. Alternatif: pindahkan teks gerbang ke daftar bernomor di bawah tabel; tabel cukup memuat nama gerbang.
- Usaha: kecil

### F5-07 Kalimat baru yang tidak baku atau sulit diurai di hlm. 3–4
- Tingkat: KECIL
- Lokasi dan usul:
  - hlm. 3: "Maka G1 memakai tekanan dan suhu jaminan vendor." Kata "maka" tidak dipakai di awal kalimat. Usul: "Karena itu, G1 memakai ...".
  - hlm. 3: "porsi board TV menarik skala ke bawah, target 6.000 t ... ke atas". Elipsis ini sulit diurai. Usul: hapus (lihat F5-01).
  - hlm. 4 Kesimpulan (3): "NPV L1 lebih dari separuh berpeluang negatif". Usul: "peluang NPV L1 negatif lebih dari 50%".
  - Abstrak dan Kesimpulan: "dulu" adalah ragam cakapan. Bentuk baku: "dahulu".
  - Gambar 3: "selisih net". Bentuk baku: "selisih neto".
- Aturan: kriteria bahasa (3%).
- Perbaikan: sunting lima tempat di atas. Jumlah kata tetap atau berkurang.
- Usaha: kecil

---

## 5. Sudah diperiksa, kokoh

- A4, Times New Roman tertanam di seluruh PDF; tidak ada lagi CambriaMath atau MS-PGothic.
- Isi 12 pt; spasi 15,84 pt (1,15); margin kiri dan kanan hlm. 1–4 tepat 2,50 cm.
- Isi tepat empat halaman penuh; Daftar Pustaka mulai di hlm. 5; Lampiran mulai di hlm. 8.
- Judul 14 pt tebal rata tengah; kata tugas huruf kecil; nama file cocok dengan judul.
- Tanpa logo; tanpa nama dosen pembimbing.
- Judul bab sesuai template: ABSTRAK, 1. PENDAHULUAN, 2. METODOLOGI, 3. HASIL DAN PEMBAHASAN, 4. KESIMPULAN, Kata Kunci, DAFTAR PUSTAKA, LAMPIRAN.
- Kata kunci lima, urut alfabet, istilah asing miring.
- Sitasi IEEE bernomor menurut kemunculan pertama: [1]–[19] di isi, [20]–[41] di Lampiran. Tiap entri dirujuk; abstrak tanpa sitasi.
- [7] dan [8] kini sumber yang cocok dengan klaim; [10] bertanggal akses; [11] lengkap dengan nomor terbitan.
- Gambar 1–6 dan Tabel 2–3 dirujuk berurutan; caption tabel di atas, caption gambar di bawah.
- Koma desimal dan titik ribuan konsisten di hlm. 1–4; tanda minus U+2212; rentang memakai tanda pisah en; tidak ada em dash.
- Subskrip kimia di teks isi (Cu₆Sn₅, PbSO₄, CO₂) dan p₀ di teks.
- Istilah *dross*, *crude tin*, *payable*, *board*, *drossing*, *liquation*, *baghouse* konsisten miring di teks isi.
- Tabel F.1 Lampiran kini terbaca: dipecah tiga, bersatuan US$ ribu, tanpa angka terbelah.
- Satu pasang berkas keluaran saja; tidak ada risiko salah unggah berkas lama.
- Gambar 1 (diagram alir dengan neraca massa) dan Gambar 4 (peta keputusan) terbaca pada ukuran cetak.

---

## 6. Tidak diperiksa

- Template resmi Google Docs (F-04): tidak dibuka.
- Hitungan kata dengan aplikasi Word itu sendiri. Angka "cara Word" adalah tiruan dengan python-docx (token dipisah spasi, termasuk tabel dan caption).
- Status baku "liquidus", "smelter", "dross", "kettle" di KBBI VI daring.
- Isi sumber [14], [27], [34] terhadap klaim; metadata paten.
- Plagiarisme dan skor detektor AI.
- Lembar Pernyataan Orisinalitas dan ejaan nama tim di platform.
- Lampiran hlm. 8–14, 17–22, 25–27, 29, 33 diperiksa lewat teks saja.

---

## 7. Skor (0–100)

| Kriteria | Bobot | Ronde 1 | Ronde 2 | Ronde 5 | Alasan ronde 5 |
|---|---|---|---|---|---|
| Kesesuaian format dan sistematika penulisan | 4% | 62 | 75 | 77 | Naik: isi penuh 4 halaman, margin tepat, font tunggal, Daftar Pustaka bersih, tujuh Lampiran dirujuk, berkas lama hilang. Tertahan: template belum dicocokkan, Kesimpulan kehilangan dampak keberlanjutan, Tabel 1 tidak dirujuk, tabel di dalam Gambar 3. |
| Kualitas Bahasa Indonesia dan terminologi | 3% | 58 | 70 | 71 | Naik sedikit: dua kalimat cacat dan konflik slime/lumpur anode selesai. Tertahan: gerbang tidak didefinisikan di teks, istilah abstrak tanpa penjelasan, singkatan B3/IRR/K3/AMDAL, istilah asing tegak di gambar, nama variabel di Lampiran. |
| Keterbacaan dan kejelasan penyajian | 3% | 52 | 65 | 66 | Naik sedikit: F.1 terbaca, Gambar 6 menjelaskan urutan waktu. Tertahan: kepadatan angka tetap (satu tiap 4,6 kata), kurung dan titik koma bertambah, Gambar 3 dan 5 padat pada 6,9 pt, tabel L.1 dan K.2 sempit, Lampiran 28 halaman. |

Nilai tertimbang wilayah ini: (77 x 4 + 71 x 3 + 66 x 3) / 10 = 71,9 dari 100 (ronde 1: 58,0; ronde 2: 70,5).

### Tiga perbaikan paling penting

1. **F5-01 dan F5-03: satukan bahasa gerbang.** Definisikan G0a, G0, G1, G2 dalam satu kalimat di 3.3. Ganti "tabel A/B" menjadi "panel A/B". Naikkan huruf panel Gambar 3 ke 8 pt. Kata yang ditambah dibayar dengan memangkas kalimat laju historis.
2. **F5-02 dan F-13: abstrak dan Kesimpulan.** Ganti "*kettle*", "paket", dan "Fase 0" di abstrak dengan istilah yang berdiri sendiri; bayar dengan kalimat fluks. Ganti Kesimpulan (1) dengan dampak keberlanjutan: "(1) Rute L2 menjual 86% Sn+Pb umpan sebagai produk dan mengurung Pb di sistem vakum." Hapus kalimat yang sama di 3.4 (netral kata).
3. **F-04 dan F-03: administrasi sebelum unggah.** Bandingkan halaman 1 dengan template resmi. Tanyakan tertulis ke narahubung apakah Daftar Pustaka ikut dihitung. Isi metadata Title dan Author (F-15). Miringkan "*Board*" di judul (F2-04).
