# Audit Juri 5 Ronde 2: Format, Sistematika, Bahasa, Keterbacaan

Peran: juri teknis penulisan dan pemeriksa administrasi. Tanggal: 7 Des 2026.

Objek yang diperiksa:
- `paper/output/Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross Batas Kemurnian dan Skala yang Layak_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf` (27 halaman, dibuat 7 Des 2026 14.55). Semua halaman dirender ke PNG 100 dpi. Halaman 1-8, 10-13, 15, 16, 18, 19, 21, 22, 26, 27 dilihat sebagai gambar; sisanya lewat teks. Gambar 2 dan Gambar L.1 diperbesar 200-300 dpi.
- Berkas `.docx` dengan nama yang sama (untuk hitung kata dan metadata).
- `paper/script/content.py`, `paper/script/build.py`, `paper/README.md`, `model/gambar.py` (ukuran huruf gambar).
- Aturan: Preliminary Guidebook ECC.pdf hlm. 10-14 dan 22-23 (dirender 300 dpi dan dibaca sebagai gambar), Notula TM #1 (teks penuh). PPT TM tidak dibuka ulang; isinya dikutip dari laporan ronde 1.
- `build.py --cepat` tidak dijalankan. Tidak ada file selain laporan ini yang diubah.

Susunan PDF: isi hlm. 1-4 (hlm. 4 terisi setengah), Daftar Pustaka hlm. 5-7 (38 entri), Lampiran hlm. 8-27 (A sampai L).

---

## Ringkasan

Naskah jauh lebih rapi daripada di ronde 1. Lima temuan selesai: judul, nama file, kata "Bertahap", urutan gambar, dan sumber Lampiran yang kini masuk Daftar Pustaka. Empat belas temuan selesai sebagian. Empat temuan belum disentuh: template resmi, ukuran huruf selain 12 pt, metadata PDF, dan rujukan ke Tabel 1 dan Lampiran.

| Tingkat | Sisa temuan ronde 1 | Temuan baru | Jumlah |
|---|---|---|---|
| FATAL | 0 | 0 | 0 |
| BESAR | 1 (F-04) | 0 | 1 |
| SEDANG | 5 (F-03, F-05, F-19, F-20, F-22) | 3 (F2-01, F2-02, F2-03) | 8 |
| KECIL | 12 | 7 (F2-04 sampai F2-10) | 19 |

Status 23 temuan ronde 1: 5 SELESAI, 14 SEBAGIAN, 4 MASIH ADA, 0 TIDAK RELEVAN LAGI.

Hitungan kata isi (hlm. 1-4) dengan empat cara: 1.310 (DOCX, sampai sebelum DAFTAR PUSTAKA), 1.392 (teks PDF dipisah spasi), 1.387 (token yang memuat huruf atau angka), 1.437 (cara paling ketat: tanda hubung, garis miring, dan tanda pisah memisahkan kata). Semua di bawah 1.500. Bila Daftar Pustaka ikut dihitung: 1.392 + 767 = 2.159. Seluruh PDF: sekitar 10.200 kata (Lampiran sekitar 7.800).

---

## Status temuan ronde 1

| ID | Temuan ronde 1 | Status | Bukti di naskah baru | Tingkat sisa |
|---|---|---|---|---|
| F-01 | Kata tugas di judul dikapitalkan | SELESAI | Hlm. 1: "... dengan Pemulihan Logam dari Dross: Batas Kemurnian dan Skala yang Layak". Kata tugas sudah huruf kecil. Sisa kecil di F2-04. | - |
| F-02 | Judul di nama file berbeda dari judul naskah | SELESAI | Nama file = judul hlm. 1 tanpa titik dua (karakter terlarang di Windows). `build.py` kini memeriksanya (`cek_angka_judul`). | - |
| F-03 | Batas 1.500 kata, selisih aman tipis | SEBAGIAN | Selisih aman naik: 1.310-1.437 kata (sebelumnya 1.453-1.617). Masih ambigu apakah Daftar Pustaka dihitung (Guidebook hlm. 11 menulis pengecualian hanya pada baris jumlah halaman); bila dihitung, 2.159 kata. Tidak ada bukti tim sudah bertanya ke narahubung. | SEDANG |
| F-04 | Template resmi belum dibandingkan | MASIH ADA | `paper/README.md` masih menulis "Template resmi ... tidak ditemukan". Hlm. 1 masih dua baris afiliasi untuk tiga penulis (template: satu baris per penulis). Sitasi ganda masih "[2], [11]" (hlm. 2), sedangkan contoh template "[1, 2]". Tata letak visual template belum dicocokkan. | BESAR |
| F-05 | Banyak teks bukan 12 pt | MASIH ADA | Terukur: afiliasi 11 pt (hlm. 1), caption 10 pt, isi dan catatan tabel 9 pt (hlm. 2-3). Lampiran 8,5 pt, dan kini ada tabel 7 pt (hlm. 10, 11, 15, 16), lebih kecil dari ronde 1. | SEDANG |
| F-06 | Butir sistematika Guidebook tidak tampak | SEBAGIAN | Hlm. 1 kini memakai penanda tebal **Tujuan**, **Lingkup**, **Batasan**, **Asumsi**. Belum ada penanda "rumusan masalah" dan "target teknis" (Guidebook hlm. 12 butir 3 mewajibkan "target teknis yang relevan"; ≥99,9% Sn ada tetapi tidak diberi label). Subjudul 2.1 "Pemilihan rute" belum memakai istilah "usulan solusi rekayasa". | KECIL |
| F-07 | "Distilasi Vakum Bertahap" bertentangan dengan isi | SELESAI | Judul baru "Pemurnian Bertahap ..." sesuai rute S0-S3. Catatan: "distilasi vakum" kini tidak ada di judul, tetapi ada di kata kunci. | - |
| F-08 | Kata tidak baku, istilah asing tidak konsisten | SEBAGIAN | Di hlm. 1-4: katode, anode, dan kap isap sudah baku; *dross*, *crude tin*, *payable*, *drossing*, *liquation*, *baghouse* konsisten miring. Tersisa tegak: "elektrorefining" (abstrak, Tabel 1, Gambar 1), "brief" (abstrak), "skim" (hlm. 2), "slime" (Tabel 1), "liquidus" (hlm. 1, 2), "smelter" (hlm. 3), "assay" (hlm. 4), "terdeposit" (hlm. 2). Di Lampiran hampir semua istilah asing tegak: dross 76 kali, crude tin 24, payable 18, brief 19, yield 7, flux 4 (hlm. 8), recovery, base case, throughput, entrainment, bleed. | KECIL |
| F-09 | Singkatan tidak dijelaskan | SEBAGIAN | Sudah dipanjangkan: REMIND, NPV, LME, MIVM, CAPEX, OPEX; p0 kini bersubskrip; L0-L3 didefinisikan di hlm. 1. Belum: B3 (abstrak, hlm. 2-4), CALPHAD (hlm. 2), IRR (Tabel 3, Kesimpulan), K3 (judul 3.4), NIST. Kode sampel "V1" dan "Y2" (hlm. 1) muncul tanpa penjelasan. *Payable* hanya dijelaskan tersirat di catatan Tabel 3. Tabel 3 masih "rb", "jt", "th". | KECIL |
| F-10 | Gambar dirujuk tidak berurutan | SELESAI | Gambar 1 (hlm. 2), 2 (hlm. 3), 3 dan 4 (hlm. 3) dirujuk berurutan; tabel 1-3 juga berurutan. | - |
| F-11 | Teks gambar 5-7 pt, abu-abu, bertumpuk | SEBAGIAN | `gambar.py` kini 7-7,5 pt; dengan skala tempel 0,98 tercetak sekitar 6,9-7,3 pt (Gambar 4: label level 9 pt). Tumpukan di Gambar 5 lama hilang karena gambar itu dipindah ke Lampiran (Gambar L.1). Masih ada: label tik dan subjudul kotak abu-abu #666666; huruf sans-serif; garis G1 melintasi "US$132 rb" di Gambar L.1 (hlm. 27); label "−0,01" menempel sumbu nol di Gambar 2c (hlm. 3); caption Gambar 2 tidak menjelaskan panel (a)-(c). | KECIL |
| F-12 | Celah kata lebar, satuan terpisah, subjudul yatim | SEBAGIAN | Subjudul yatim sudah tidak ada. Celah lebar masih ada (hlm. 1 "REMIND membongkar board TV", "Bi, As belum diukur. Asumsi dan"; hlm. 2 "Neraca massa disusun per unsur."; hlm. 3 "Gambar 3 merangkum keputusan."; hlm. 4 "saat pengumpanan dan pembersihan"). Angka terpisah dari satuan: "umur 10 / tahun" (hlm. 1), "~3.500 / t limbah" (hlm. 3), "2,07 t / CO2" (hlm. 4), "(Lampiran / K)" (hlm. 4). Subjudul "3.2 Kelayakan ekonomi" menempel tepat di bawah caption Gambar 2 (hlm. 3). | KECIL |
| F-13 | Kesimpulan tanpa dampak keberlanjutan | SEBAGIAN | Hlm. 4 kini memuat "Rute ini menjual 86% logam umpan sebagai produk" dan rekomendasi data pertama. Emisi, pengelolaan Pb, dan K3 tetap tidak disebut; butir (2)-(4) masih mengulang angka abstrak. Guidebook hlm. 13 butir 7 meminta "potensi dampaknya terhadap ... keberlanjutan industri". | KECIL |
| F-14 | Entri Daftar Pustaka tidak lengkap dan tidak seragam | SEBAGIAN | LME [15] kini bertanggal akses; paten CN [12] bernama penemu; sumber elektrolit sulfat kini [8] Kim 2014 (bukan fluosilikat); sumber baku mutu tambang [18] diakui terbuka di teks ("mengacu baku mutu sektor tambang"). Belum: pola peraturan dua macam ([18], [19] memakai "Berita Negara RI ... Nomor"; [13], [20], [26], [27], [30], [37], [38] memakai "Jakarta/Serang, tahun"); tanda petik lurus di semua entri; [10] NIST tanpa tanggal akses. Masalah baru di F2-03. | KECIL |
| F-15 | Metadata PDF | MASIH ADA | Author "python-docx", Title kosong (pymupdf). Creator kini "Microsoft Word 2021". | KECIL |
| F-16 | Font selain Times New Roman, garis masuk margin | SEBAGIAN | MS-PGothic hilang, tetapi kini "CambriaMath" dipakai untuk "≫" (hlm. 12) dan angka berlingkar ①-⑧ (hlm. 21-24). Teks rata kiri-kanan masih menjorok sampai 18,6 cm (batas 18,5 cm) di hampir semua halaman; garis tabel sampai 18,59 cm (hlm. 13-14). | KECIL |
| F-17 | Catatan kerja internal, "cuplikan pencarian" | SEBAGIAN | "cuplikan", "laporan lama", "asumsi lama", "mesin TEA", "catatan riset tim": nol kemunculan. Pernyataan "belum terverifikasi" kini dipakai sebagai pengungkapan asumsi (wajar). Sisa bahasa kerja: "belum dicek ke daftar wajib AMDAL" (hlm. 22), "(bukan lagi bagian OPEX variabel tetap)" dan "Semua cek neraca pycalphad lolos" (hlm. 14), "kadar 100% di tabel hanya artefak" (hlm. 11 dan Gambar B.1). | KECIL |
| F-18 | Sumber Lampiran tidak ada di Daftar Pustaka | SELESAI | Entri [20]-[38] hanya dirujuk dari Lampiran dan semuanya dirujuk (dicek: setiap nomor muncul ≥1 kali). Gaya penulis-tahun di Lampiran hilang. Sisa satu: "Asarco" tanpa nomor (hlm. 8). | - |
| F-19 | Lampiran berupa keluaran program | SEBAGIAN | Diperbaiki: "°C" (konversi otomatis), "≥/≤/→/×", rujukan "Lampiran G dan Lampiran G" hilang, kepala tabel diulang di halaman baru, Gambar G.1 duplikat dan L.5 dibuang, tabel diberi subjudul (A.1, B.1, ...). Masih ada: sekitar 70 nama variabel snake_case sebagai "Parameter" (Lampiran A hlm. 8-10, I.3 hlm. 19, "(pen_pb)" hlm. 14); "@7,5 t" 26 kali; "4,54e+04" (hlm. 12); "γ_Pb", "β_Pb", "p*_Pb", "η_vdf", "V_sel"; "skala^0,25" (hlm. 10); Cu6Sn5 tanpa subskrip di Lampiran; rujukan rusak "sampel Lampiran I–9.2" (hlm. 19); tabel tidak bernomor sebagai "Tabel A.1"; Lampiran kini 20 halaman (ronde 1: 19). | SEDANG |
| F-20 | Tabel 1 dan sebagian besar Lampiran tidak dirujuk | MASIH ADA | "Tabel 1" hanya muncul di caption (hlm. 2). Isi hanya merujuk Lampiran A, I, dan K. Lampiran B, C, D, E, F, G, H, J, L (9 dari 12) tidak pernah dirujuk dari isi, padahal angka neraca massa, MIVM, CALPHAD, arus kas, dan ambang berasal dari sana. Ronde 1 empat lampiran dirujuk; sekarang tiga. | SEDANG |
| F-21 | Penulis [8] terpotong, nomor terbitan [11] hilang | SEBAGIAN | Yang dkk. 2025 (kini [33]) memuat delapan penulis. Tao 2000 (kini [11]) masih tanpa "no. 1–2". | KECIL |
| F-22 | Kepadatan angka, jejak proses otomatis | SEBAGIAN | Pendahuluan kini dibuka dengan konteks REMIND; EOQ, EVPI/EVPPI, Sobol tidak lagi ada di isi. Kepadatan tetap tinggi: 255 bilangan dalam 1.184 kata isi (satu tiap 4,6 kata), abstrak 26 bilangan dalam 154 kata, 46 pasang kurung dan 16 titik koma di isi. Pola "klaim: penjelasan" masih dominan ("Rute usulan: ...", "Hasilnya aturan keputusan: ...", "Batasan: ...", "Data pertama yang perlu diambil: ..."). Metadata "python-docx" (F-15) masih jejak otomatis. | SEDANG |
| F-23 | Ketidakkonsistenan kecil notasi dan satuan | SEBAGIAN | Operator batas abstrak, Kesimpulan, dan Gambar 3 kini selaras ("di bawah", "<", "≥"). Masih: "~" 9 kali di isi; Tabel 3 "rb/jt/th" sedangkan teks "juta"; "µg/100 ml" (Lampiran K hlm. 21); Daftar Pustaka dan Lampiran satu kolom (aturan "Portrait (2 Kolom)" tanpa pengecualian). | KECIL |

---

## Temuan baru

### F2-01 Berkas PDF dan DOCX berjudul lama masih ada di folder keluaran
- Tingkat: SEDANG (risiko penalti bila salah unggah)
- Lokasi: `paper/output/` memuat dua pasang berkas: "Distilasi Vakum Bertahap Pemisahan Timah Dari Timbal Solder Board TV_..." (6 Des, naskah lama 24 halaman) dan "Pemurnian Bertahap ..." (7 Des, naskah baru). Nama keduanya sama-sama berakhiran "_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf".
- Masalah: ketua tim yang mengunggah dari folder ini bisa memilih berkas lama. Berkas lama memuat semua cacat ronde 1, termasuk "cuplikan pencarian" (F-17) dan judul yang berbeda dari nama file (F-02).
- Aturan: Guidebook hlm. 14 butir 5: peserta bertanggung jawab atas "kesalahan berkas". Penalti hlm. 22: ketidaksesuaian format penamaan berkas, -3 poin.
- Perbaikan: pindahkan berkas lama ke folder arsip di luar `paper/output/`, atau ubah namanya dengan awalan "LAMA_".
- Usaha: kecil

### F2-02 Tabel Lampiran 7 pt: kata dan angka terpotong di dalam sel
- Tingkat: SEDANG
- Lokasi: Lampiran F.1 (hlm. 15): kepala kolom terpotong "Recover / y Sn", "ΔPendap / atan", "ΔEBITD / A", "OPEX/k / g Sn", "Biaya terlevelis / asi/kg"; angka NPV L2 sebelum pajak terpotong "1.127.08 / 6". Tabel skenario pemulihan (hlm. 15), tabel level (hlm. 10), dan tabel B.1 (hlm. 11) juga 7 pt. Tabel yang berkolom 9 atau lebih memakai 7 pt (`build.py`, cabang `n >= 9`).
- Masalah: angka yang terbelah baris dapat dibaca sebagai dua bilangan. Ini tabel tekno-ekonomi utama yang mendukung Tabel 3; juri ekonomi akan membukanya. 7 pt kira-kira separuh ukuran isi.
- Aturan: Guidebook hlm. 10 "Ukuran Huruf: 12 pt"; kriteria "Keterbacaan dan Kejelasan Penyajian Dokumen".
- Perbaikan: pecah F.1 menjadi dua tabel (biaya dan hasil), atau putar ke halaman lanskap, atau pakai satuan US$ ribu agar angka lebih pendek ("1.127" bukan "1.127.086"). Minimal 8,5 pt dan kepala kolom tanpa pemenggalan.
- Usaha: kecil sampai sedang

### F2-03 Daftar Pustaka: entri yang judulnya tidak cocok dengan klaim, dan unsur IEEE yang hilang
- Tingkat: SEDANG
- Lokasi: hlm. 2 (sitasi), hlm. 5-6 (entri).
  - [7] *Code for Design of Energy Conservation of Non-ferrous Metals Smelter*, GB 50919-2013: tanpa badan penerbit, dan "pasal 3.6" diletakkan di entri pustaka (IEEE menaruh lokasi di sitasi, misalnya "[7, pasal 3.6]"). Sitasinya di hlm. 2 menopang klaim elektrokimia ("Pb tertahan sebagai PbSO4 di lumpur anode [7]"), dan di Lampiran A dipakai untuk efisiensi arus. Judul standar konservasi energi tidak terlihat cocok dengan klaim itu.
  - [8] Kim dkk. 2014: makalah dari CIM tanpa nama prosiding atau pertemuan, tanpa tanggal akses (sumber daring OneMine). Judulnya tentang solder *bebas timbal*, sedangkan klaim di hlm. 2 adalah Sn >99,9% dari anode crude tin ber-Pb.
  - [15] judul "Special contract rules for tin", tetapi URL-nya menuju berkas "Chemical-composition-Tin.pdf". Periksa judul dokumen yang benar.
  - [10] NIST: sumber daring tanpa tanggal akses (sisa F-14). [11] tanpa "no. 1–2" (sisa F-21).
  - [14], [15], [25] tanpa tahun; IEEE memakai "t.t." atau tanggal akses saja secara konsisten. [32] memakai terjemahan dalam kurung siku tetapi tidak menulis "(dalam bahasa Mandarin)" seperti [7].
  - Pemenggalan DOI di ujung baris: "10.1016/S0040- / 6031(00)00603-1" ([11]) bisa terbaca sebagai tanda hubung tambahan.
- Aturan: Guidebook hlm. 13 butir 9-10 ("Seluruh sumber wajib dicantumkan sesuai dengan gaya sitasi yang ditetapkan"; "Gaya sitasi: IEEE"). Penalti hlm. 23: "Pemalsuan data, referensi, atau hasil analisis", diskualifikasi. Judul yang tidak cocok dengan klaim bukan pemalsuan, tetapi itulah yang dicari pemeriksa referensi.
- Status bukti: isi entri TERVERIFIKASI dari PDF. Apakah pasal 3.6 GB 50919 dan makalah Kim memang memuat klaim itu: TIDAK BISA DICEK (sumber tidak dibuka; wilayah juri data dan referensi).
- Perbaikan: buka pasal 3.6 GB 50919; bila memang memuat elektrorefining Sn, tulis badan penerbit dan pindahkan "pasal 3.6" ke sitasi. Bila tidak, ganti sitasi PbSO4 dengan sumber elektrokimia (mis. Kim [8] saja, bila memuatnya). Tambah nama prosiding dan tanggal akses [8], tanggal akses [10], "no. 1–2" [11]; cocokkan judul [15] dengan dokumennya.
- Usaha: kecil

### F2-04 Istilah asing di judul tidak dimiringkan
- Tingkat: KECIL
- Lokasi: hlm. 1 judul: "... Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross: ...". "Board" dan "Dross" tegak, sedangkan di abstrak dan isi *board* dan *dross* dimiringkan.
- Aturan: Guidebook hlm. 11 butir 1 ("sesuai kaidah kebahasaan"); kaidah ejaan: unsur asing ditulis miring, juga dalam judul yang dicetak tebal.
- Perbaikan: tebal-miring pada "*Board*" dan "*Dross*" di judul halaman 1 (nama file tidak terpengaruh). Atau ganti "Board TV" dengan "Papan Sirkuit TV" agar judul berbahasa Indonesia penuh.
- Usaha: kecil

### F2-05 Ruang kosong dan posisi blok yang janggal
- Tingkat: KECIL
- Lokasi:
  - hlm. 1 kolom kanan: sekitar 4,5 cm kosong di bawah "sumbernya: Lampiran A." karena "2. METODOLOGI", "2.1", caption, dan Tabel 1 diikat bersama (`keep_with_next`) lalu didorong ke hlm. 2.
  - hlm. 4: "4. KESIMPULAN" dimulai satu baris kosong di bawah puncak kolom kanan, sehingga tidak sejajar dengan kolom kiri.
  - hlm. 27: halaman hampir kosong yang hanya berisi Gambar L.1. Teks yang merujuknya (L.3) ada di hlm. 26, dipisahkan oleh L.4.
- Aturan: kriteria "Keterbacaan dan Kejelasan Penyajian Dokumen".
- Perbaikan: biarkan Tabel 1 boleh terpisah dari judul bab (lepaskan `keep_with_next` pada baris tabel terakhir) atau pindahkan Tabel 1 setelah paragraf pertama 2.1; jangan sisipkan baris kosong sebelum h1 bila h1 jatuh di puncak kolom; letakkan Gambar L.1 langsung setelah L.3.
- Usaha: kecil

### F2-06 Kalimat tidak gramatikal atau ambigu di isi
- Tingkat: KECIL
- Lokasi dan contoh:
  - hlm. 2 catatan Tabel 1: "Distilasi dipilih karena tanpa reagen dan Pb keluar sebagai produk." ("karena" diikuti frasa keterangan, bukan klausa). Usul: "karena tidak memerlukan reagen dan Pb keluar sebagai produk".
  - hlm. 1: "Tujuan kajian ini adalah menentukan sampai kemurnian berapa pemurnian layak ..." Usul: "menentukan tingkat kemurnian tertinggi yang masih layak dicapai ...".
  - hlm. 1: "... menunjukkan bahwa di bawah liquidus cairan yang menetes lebih kaya Sn." Tanpa koma, "liquidus cairan" terbaca sebagai satu frasa. Usul: "di bawah suhu *liquidus*, cairan yang menetes ...".
  - hlm. 4: "Intensitas rute L2 2.375 kWh dan 2,07 t CO2 per ton Sn" tanpa predikat, dua bilangan berdempetan ("L2 2.375"), dan "t" serta "ton" dalam satu kalimat.
  - hlm. 3: "Di sana L1 optimum" (rujukan tempat untuk skala). Usul: "Pada skala itu ...". "Pembelinya smelter timah ..." tanpa predikat.
  - hlm. 4 Kesimpulan (4): "Semua level hanya layak bila p0 di bawah 61,4%–65,4%". Rentang ini menggabungkan ambang L1 pada 4,4 t dan L2 pada 7,5 t, sedangkan Tabel 3 memberi L3 pada 7,5 t ambang 60,6%, di luar rentang itu. Pembaca bisa mengira Kesimpulan bertentangan dengan Tabel 3.
- Aturan: Guidebook hlm. 7 butir 1 (bahasa Indonesia baik dan benar); kriteria bahasa 3%.
- Perbaikan: sunting enam kalimat di atas. Untuk Kesimpulan (4), tulis ambang per skala: "Investasi layak bila p0 di bawah 65,4% (7,5 t/bulan) atau 61,4% (4,4 t/bulan)".
- Usaha: kecil

### F2-07 Istilah dan notasi berbeda antara teks, gambar, dan tabel
- Tingkat: KECIL
- Lokasi:
  - "perolehan" di teks, Tabel 2, dan caption Gambar 2, tetapi "Recovery Sn L2" di judul panel Gambar 2a (hlm. 3), "Recovery" di Lampiran B.2 (hlm. 11), dan "Rec. Sn" di Lampiran F (hlm. 15).
  - "p0" tanpa subskrip di Gambar 3, Gambar 4 (sumbu tegak), Gambar L.1, judul Lampiran G, dan tabel Lampiran, sedangkan teks memakai p₀.
  - "kettle" di Gambar 3 (hlm. 3) tidak pernah muncul di teks isi; teks hanya menyebut "pemisah *dross*".
  - "solder–dross" (tanda pisah) di Gambar 2 dan "solder-*dross*" (tanda hubung) di teks hlm. 2.
  - "elektrorefining" dan "Elektrorefining" bercampur dengan "lumpur anode" (teks) dan "slime" (Tabel 1, Gambar 1, Lampiran) untuk benda yang sama.
- Aturan: kriteria "Kualitas Penulisan Bahasa Indonesia dan Penggunaan Terminologi" (3%).
- Perbaikan: satu istilah per konsep di seluruh dokumen (perolehan, lumpur anode, p₀ bersubskrip lewat mathtext di matplotlib `$p_0$`).
- Usaha: kecil (ubah label di `gambar.py` dan `case02_model.py`)

### F2-08 Hampir separuh rujukan isi berumur lebih dari 10 tahun
- Tingkat: KECIL
- Lokasi: hlm. 5. Dari 19 rujukan yang disitasi di isi, 9 terbit sebelum Desember 2016: [4] 1987, [5] 1977, [6] 2003, [7] 2013, [8] 2014, [11] 2000, [12] 2010, [17] 1976, [18] 2014 (peraturan yang masih berlaku). Tanpa peraturan: 8 dari 19.
- Aturan: Notula TM #1: tidak ada ketentuan batas tahun, "tetepi disarankan 5-10 tahun kebelakang". Ini saran, bukan aturan; tidak ada penalti.
- Masalah: paten lama wajar sebagai sumber proses, tetapi juri yang mencentang saran itu akan melihat daftar yang tua. [17] 1976 menjadi satu-satunya acuan kadar Ag (hlm. 4), parameter yang menurut naskah menggeser pilihan ke L3.
- Perbaikan: bila ada, tambahkan satu sumber 2017-2026 di samping [17] (kadar Ag pada solder Sn-Pb bekas) dan di samping [11] (MIVM sudah didukung [23], [24] di Lampiran; salah satunya bisa dikutip di isi).
- Usaha: kecil sampai sedang

### F2-09 Simbol "S1" bertabrakan: tahap proses dan indeks Sobol
- Tingkat: KECIL
- Lokasi: Lampiran I.3 (hlm. 19): kolom "S1 NPV L2 @7,5 t", "S1 ΔNPV L3−L2 @30 t", lalu "S1 = indeks Sobol orde-1". Di seluruh naskah S1 adalah tahap *drossing*; tabel yang sama memuat baris parameter "s1_terbawa", "s1_cu_sisa".
- Aturan: kriteria terminologi dan keterbacaan.
- Perbaikan: tulis indeks Sobol sebagai "Sᵢ" atau "indeks Sobol (orde 1)" di kepala kolom.
- Usaha: kecil

### F2-10 Pemisah ribuan dan pemenggalan satuan di Lampiran
- Tingkat: KECIL
- Lokasi: Lampiran C (hlm. 12) menulis suhu tanpa titik ribuan ("1126 K", "1226 K", "1437 K"), sedangkan isi memakai "1.000 °C" dan hlm. 20 bercampur dalam satu sel ("@1255 K" dan "@1.173 K"). Di Lampiran D dan E (hlm. 14) "°C" terlempar ke awal baris berikutnya ("227 / °C", "~250 / °C", "982 / °C").
- Aturan: kaidah ejaan (titik sebagai pemisah ribuan, dipakai konsisten); kriteria keterbacaan.
- Perbaikan: format semua bilangan ≥1.000 dengan titik di keluaran model; ganti spasi antara angka dan satuan dengan spasi tak-putus (U+00A0) di `ganti_rujukan_seksi` dan `content.py`. Ini juga menyelesaikan sisa F-12.
- Usaha: kecil

---

## Hitung kata dan halaman (dasar F-03)

| Cara hitung | Cakupan | Hasil |
|---|---|---|
| DOCX, dipisah spasi | judul sampai kata kunci, termasuk tabel dan caption | 1.310 |
| PDF hlm. 1-4, dipisah spasi | sama, gaya Word | 1.392 (judul+identitas 43, abstrak 154, isi 1.184, kata kunci 11) |
| PDF hlm. 1-4, token berhuruf atau berangka | sama | 1.387 |
| PDF hlm. 1-4, paling ketat (tanda hubung, garis miring, tanda pisah memisah kata) | sama, cara `build.py` | 1.437 |
| + Daftar Pustaka hlm. 5-7 | bila panitia tidak mengecualikannya | 2.159 |
| Seluruh PDF | | sekitar 10.200 |

Teks di dalam Gambar 1-4 tidak terhitung oleh cara mana pun. Halaman isi: 4 (hlm. 4 terisi sekitar 45%), Daftar Pustaka 3 halaman, Lampiran 20 halaman. Batas halaman (4, di luar Daftar Pustaka dan Lampiran) dipenuhi.

---

## Potensi penalti dan diskualifikasi (Guidebook hlm. 22-23)

| Pelanggaran | Sanksi | Risiko di naskah ini |
|---|---|---|
| Melebihi batas jumlah kata atau halaman | -5 | Rendah. Isi 1.310-1.437 kata dengan semua cara yang mengecualikan Daftar Pustaka; 2.159 bila Daftar Pustaka dihitung. Aturan kata tidak menulis pengecualian (hanya baris halaman yang menulisnya). Halaman isi 4: patuh. |
| Ketidaksesuaian format penamaan berkas | -3 | Rendah. Nama mengikuti "Judul_Nama Tim_Extended Abstract_Engineering Case Competition"; judul sama dengan hlm. 1 kecuali titik dua yang memang tidak boleh ada di nama berkas Windows. Dua hal perlu dipastikan: berkas lama di folder yang sama (F2-01), dan ejaan "IRIS x GMBB" sama dengan nama yang terdaftar di platform. |
| Pencantuman logo | -5 | Tidak ada. Hlm. 1 tanpa gambar; gambar lain hanya diagram dan grafik. |
| Keterlambatan | -5 / diskualifikasi | Di luar pemeriksaan ini. |
| Plagiarisme | diskualifikasi | Tidak bisa diperiksa (tidak ada alat; naskah tidak dikirim ke layanan luar). |
| Pemalsuan data, referensi, atau hasil analisis | diskualifikasi | Turun dari ronde 1: label "cuplikan pencarian" sudah hilang dan asumsi yang belum terverifikasi diungkap terbuka. Titik yang akan diperiksa pemeriksa referensi: [7] dan [8] yang judulnya tidak cocok dengan klaim (F2-03), serta listing dagang [28], [29] sebagai dasar CAPEX. |
| Karya sudah dipublikasikan atau menang di lomba lain | diskualifikasi | Tidak ada indikasi. |
| Lembar Pernyataan Orisinalitas (Guidebook hlm. 13 butir 2, wajib, dikumpulkan terpisah) | tidak tertulis di tabel penalti | Tidak ditemukan di folder proyek. Pastikan sudah ditandatangani sesuai template. |

---

## Sudah diperiksa, kokoh

- Kertas A4 (595,32 x 841,92 pt) di 27 halaman.
- Hlm. 1-7 hanya keluarga Times New Roman (tertanam). Isi 12 pt; judul 14 pt tebal rata tengah.
- Spasi 1,15: jarak baris terukur 15,84 pt untuk huruf 12 pt; before/after 0 pt.
- Margin kiri 2,5 cm, atas sekitar 2 cm, bawah ≥2,0 cm (teks terbawah 27,7 cm). Margin kanan menjorok ≤1 mm (F-16).
- Isi dua kolom; judul, identitas, dan abstrak satu kolom; isi tepat 4 halaman; Daftar Pustaka mulai di halaman baru (hlm. 5); Lampiran mulai di halaman baru (hlm. 8).
- Judul memakai huruf kapital sesuai kaidah; kata tugas huruf kecil. Nama file cocok dengan judul.
- Tanpa logo; nama dosen pembimbing tidak dicantumkan.
- Judul bab sama dengan template: ABSTRAK, 1. PENDAHULUAN, 2. METODOLOGI, 3. HASIL DAN PEMBAHASAN, 4. KESIMPULAN, Kata Kunci, DAFTAR PUSTAKA, LAMPIRAN.
- Kata kunci: lima, urut alfabet ("aturan keputusan; *crude tin*; distilasi vakum; *dross*; solder Sn-Pb"), istilah asingnya dimiringkan, diletakkan setelah Kesimpulan.
- Sitasi IEEE bernomor menurut urutan kemunculan pertama: [1]-[19] di isi, [20]-[38] di Lampiran. Setiap entri disitasi minimal sekali dan setiap sitasi punya entri. Abstrak tanpa sitasi.
- Entri ber-DOI lengkap dengan volume, nomor, halaman ([2], [9], [23], [24], [33], [34]); sumber web baru ([14]-[16], [21], [22], [25], [28], [29], [31], [32], [35], [36]) bertanggal akses.
- Penomoran Tabel 1-3 dan Gambar 1-4 berurutan; caption tabel di atas, caption gambar di bawah; Gambar 1-4 dirujuk sesuai urutan.
- Koma desimal dan titik ribuan konsisten di hlm. 1-4 dan di Gambar 1-4 (Rp4.900, 10.000, 2.375, 7.500 kg); tanda minus U+2212 di teks, tabel, dan gambar; rentang memakai tanda pisah en.
- Subskrip kimia di isi (Cu₆Sn₅, PbSO₄, CO₂) dan p₀ di teks.
- Tidak ada em dash di seluruh PDF.
- Istilah asing utama di isi konsisten dimiringkan (*dross* 15 kali, *crude tin* 10 kali, *payable* 3 kali, semuanya miring); bentuk baku katode, anode, isap.
- Gambar 1 (diagram alir) terbaca pada ukuran cetak. Kondisi operasi tiap tahap di dalam kotak masih abu-abu sekitar 7 pt, tetapi kini juga tertulis di teks hlm. 2, sehingga tidak lagi hanya ada di gambar.
- Kepala tabel Lampiran diulang bila tabel pindah halaman.
- Tidak ada lagi label "cuplikan", "laporan lama", "asumsi lama", "mesin TEA", "catatan riset tim".
- Dasar baku mutu emisi dari sektor tambang kini diakui di teks ("mengacu baku mutu sektor tambang [18]") dan di Lampiran K ("Catatan cakupan").

---

## Tidak sempat atau tidak bisa diperiksa

- Template resmi Google Docs tidak dibuka ulang di ronde ini. Selisih tata letak visual (kolom judul-abstrak, ukuran caption, kolom Daftar Pustaka) tetap belum dicocokkan (F-04).
- Cara panitia menghitung kata dan apakah teks di bawah 12 pt dihukum: tidak tertulis di Guidebook maupun Notula.
- Status baku "liquidus", "smelter", "fasa", "terdeposit", "dross" di KBBI VI daring: tidak dicek; penilaian dari pengetahuan saya.
- Isi sumber [7] pasal 3.6 dan [8] terhadap klaim yang disitasi; metadata paten [3]-[6] dan [12]; judul dokumen [15].
- Plagiarisme dan skor detektor AI.
- Siapa ketua tim (urutan penulis), ejaan nama tim yang terdaftar, keberadaan Lembar Pernyataan Orisinalitas.
- Lampiran hlm. 9, 14 (sebagian), 17, 20, 23-25 diperiksa lewat teks saja, tidak dilihat sebagai gambar.
- PPT TM tidak dibuka ulang (bobot kriteria 4/3/3% diambil dari ronde 1).

---

## Skor (0-100, kondisi berkas 7 Des 2026)

| Kriteria | Bobot | Ronde 1 | Ronde 2 | Alasan |
|---|---|---|---|---|
| Kesesuaian format dan sistematika penulisan | 4% | 62 | 75 | Naik karena judul sesuai kaidah, nama file cocok, semua sumber masuk Daftar Pustaka IEEE, dan penanda Tujuan/Lingkup/Batasan/Asumsi kini ada. Ukuran kertas, margin, font, spasi, kolom, jumlah halaman, dan kata kunci tetap patuh. Tertahan oleh template yang belum dicocokkan, caption dan tabel 9-10 pt (Lampiran 7 pt), Tabel 1 dan sembilan lampiran yang tidak dirujuk, serta pola entri peraturan dan sumber web yang belum seragam. |
| Kualitas penulisan Bahasa Indonesia dan penggunaan terminologi | 3% | 58 | 70 | Naik karena bentuk baku (katode, anode, isap), istilah asing di isi konsisten dimiringkan, dan singkatan utama dipanjangkan. Tertahan oleh singkatan yang masih tanpa kepanjangan (B3, CALPHAD, IRR, K3), "elektrorefining" dan beberapa istilah asing tegak, enam kalimat tidak gramatikal atau ambigu (F2-06), istilah yang berbeda antara teks dan gambar (F2-07), dan Lampiran yang masih memakai nama variabel kode. |
| Keterbacaan dan kejelasan penyajian dokumen | 3% | 52 | 65 | Naik karena gambar dirujuk berurutan, huruf gambar sekitar 7 pt tanpa tumpukan, alur Pendahuluan-Metodologi-Hasil lebih jelas, dan Gambar 3 menjadi ringkasan keputusan yang mudah diikuti. Tertahan oleh kepadatan angka (satu tiap 4,6 kata), celah kata lebar di kolom sempit, ruang kosong di hlm. 1, dan Lampiran 20 halaman dengan tabel 7 pt yang memenggal angka. |

Nilai tertimbang wilayah ini: (75 x 4 + 70 x 3 + 65 x 3) / 10 = 70,5 dari 100 (ronde 1: 58,0).

---

## Tiga perbaikan paling penting

1. **Cocokkan dengan template resmi, lalu tanyakan dua hal ke narahubung (F-04, F-05, F-03).** Buka template dari tautan di PPT TM slide 13, bandingkan halaman 1 berdampingan: tiga baris afiliasi, format sitasi ganda, kolom untuk judul dan abstrak, ukuran caption. Tanyakan tertulis apakah Daftar Pustaka ikut dihitung dalam 500-1.500 kata dan apakah caption dan tabel boleh di bawah 12 pt. Ini satu-satunya temuan BESAR yang tersisa dan usahanya kecil.
2. **Bereskan risiko administrasi dan referensi sebelum unggah (F2-01, F2-03, F-15).** Pindahkan berkas berjudul lama dari `paper/output/`; isi metadata Author dan Title; periksa [7] pasal 3.6 dan [8] terhadap klaim di hlm. 2, lengkapi tanggal akses [8] dan [10], nomor terbitan [11], dan judul [15].
3. **Hubungkan isi dengan Tabel 1 dan Lampiran, lalu rapikan tabel Lampiran F (F-20, F2-02).** Tambahkan "(Tabel 1)", "(Lampiran B)", "(Lampiran C)", "(Lampiran D)", "(Lampiran F)", "(Lampiran G)", "(Lampiran H)", "(Lampiran J)", "(Lampiran L)" di tempat angkanya muncul (sekitar 20 kata; ruang ada karena hlm. 4 baru terisi setengah). Pecah tabel F.1 agar tidak ada angka yang terbelah baris.
