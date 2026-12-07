# Audit Ronde 2, Juri 4: Praktisi Industri (pihak REMIND, pendaur ulang e-waste dan pedagang logam sekunder)

Naskah yang diaudit: `paper/output/Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross Batas Kemurnian dan Skala yang Layak_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf` (27 halaman; isi hlm. 1-4, pustaka hlm. 5-7, lampiran hlm. 8-27), sumbernya `paper/script/content.py`, `EA/lampiran/Lampiran_L_peta_jalan.md`, `model/case02_model.py`, dan gambar di `EA/lampiran/gambar/`.
Pembanding: brief Case 02 (hlm. 3-4 PDF case), laporan ronde 1 saya (`audit/juri_4_praktisi.md`), sumber web yang disitasi naskah (dibuka 7 Des 2026), dan perhitungan ulang dengan model tim (parameter base dari `ASUMSI`).

Arti status bukti:
- TERVERIFIKASI (sumber): saya buka sumbernya; URL dicantumkan.
- TERVERIFIKASI (model): saya jalankan `case02_model.py` dengan parameter base tim dan hanya mengubah parameter yang disebut.
- DUGAAN: penilaian atau hitungan saya tanpa sumber luar.

Jenis cacat: SALAH (bertentangan dengan bukti), TIDAK DIDUKUNG (tidak ada dasar), TIDAK JELAS (pembaca tidak bisa tahu maksudnya).

---

## 1. Ringkasan

Naskah ronde 2 jauh lebih baik. Sebagian besar keberatan saya di ronde 1 ditanggapi dengan serius: urutan gerbang sekarang menahan uang tungku S2 sampai G1, CAPEX ikut skala, Monte Carlo mengacak payable tiap level, arti "layak" seragam, LME tidak lagi disebut sebagai pasar, dan ada pernyataan kebaruan. Masalahnya, perbaikan itu memindahkan beban rekomendasi ke tiga angka baru yang lemah: payable L1 85%, skala "realistis" 4,4 t, dan perolehan pemisah dross 80%. Ketiganya menentukan rekomendasi pada skala realistis (L1), dan tidak satu pun diuji di gerbang G0.

| Tingkat | Temuan baru | Temuan ronde 1 yang belum selesai (MASIH ADA atau SEBAGIAN) |
|---|---|---|
| FATAL | 1 (P2-01) | 0 |
| BESAR | 4 (P2-02 sampai P2-05) | 7 (P-01, P-04, P-06, P-08, P-09, P-11, P-18) |
| SEDANG | 3 (P2-06 sampai P2-08) | 6 (P-03, P-10, P-12, P-13, P-15, P-16) |
| KECIL | 5 (P2-09 sampai P2-13) | 2 (P-05 turun menjadi KECIL-SEDANG, P-20) |

Status 20 temuan ronde 1: SELESAI 5, SEBAGIAN 13, MASIH ADA 2, TIDAK RELEVAN LAGI 0.

---

## 2. Status temuan ronde 1

| ID | Inti temuan ronde 1 | Status | Bukti di naskah baru |
|---|---|---|---|
| P-01 | Tangga payable 85/93/98% tanpa pembeli; Monte Carlo tidak mengacak selisih antarlevel | SEBAGIAN | Monte Carlo kini mengacak `d_pay_L1/L2/L3` bebas (Lampiran A hlm. 9; `case02_model.py:504-506`). Tabel selisih impas ada (Lampiran G.1 hlm. 16), dan G1 menuntut selisih tertulis ≥7,0 poin (hlm. 25). Tangga payable tetap "asumsi tim ... belum terverifikasi" (hlm. 10). Rentang acak hanya −5 sampai +3 poin, sehingga payable absolut L1 tidak pernah diuji jauh dari 85% (lihat P2-01). |
| P-02 | Arti "layak" berganti; L3 sebenarnya ber-NPV positif | SELESAI | "Ketiga level layak pada 7,5 t/bulan ... tambahan investasi L2 ke L3 merugi" (hlm. 3), dan baris ΔNPV antarlevel di Tabel 3 (−0,32 untuk L3). |
| P-03 | CAPEX dan tenaga kerja tidak ikut skala | SEBAGIAN | `eksp_capex` 0,6 untuk S0-S1 dan S3, `eksp_operator` 0,25 (hlm. 9-10). Titik silang L3 naik dari 17,6 ke 76,8 t. Modal kerja L3 masih sama dengan L2, US$85.223 (Lampiran F.1 hlm. 15); timah yang tertahan di sel S3 tidak dihitung. |
| P-04 | "Skala sekarang 7,5 t" tidak berdasar | SEBAGIAN | Skala "realistis" 4,4 t kini dipakai (hlm. 1, 3, 4, 24). Arahnya benar, tetapi cara menurunkannya cacat (P2-02). |
| P-05 | Umpan dianggap tetap 10 tahun, padahal solder bertimbal menyusut | SEBAGIAN | Satu kalimat "Umpan yang bergeser ke solder bebas timbal menuntut keputusan ditinjau tiap tahun" (hlm. 4) dan catatan di tabel gagal-gerbang G2 (hlm. 26). Tidak ada skenario. Saya turunkan ke KECIL-SEDANG karena kini diakui. |
| P-06 | Tidak ada pembeli yang teridentifikasi | SEBAGIAN | Kategori pembeli disebut (hlm. 3); Lampiran J menulis jujur "belum ada kuotasi tertulis" (hlm. 21); kuotasi masuk Fase 0 (hlm. 25). Tidak ada satu nama, dan kalimat di naskah utama ditulis sebagai fakta (lihat P2-07). |
| P-07 | Pasar LME digambarkan keliru | SELESAI | L3 kini dijual ke "produsen solder domestik, karena merek LME menuntut kapasitas jauh lebih besar" (hlm. 3). Sisa kecil: kewajiban bursa untuk penjualan timah batangan di dalam negeri tetap tidak dibahas; Lampiran J hanya membahas ekspor. |
| P-08 | Tungku yang dihargai tidak cocok dengan kondisi rancang | SEBAGIAN | Rancangan pindah ke titik industri Metallo 982 °C dan 1,2 Pa. Naskah mengakui "Tungku penjual 10–30 Pa [25] tidak mencapai ini, karena itu rentang CAPEX dilebarkan" (hlm. 9), dan penawaran vendor masuk Fase 0. Tungku yang sanggup mencapai 1,2 Pa tetap belum punya harga. Siklus termal dari dingin, sekitar 36 kali setahun, tidak dibahas. Unit kecil 5-100 kg/batch [29] disebut tetapi tidak dibandingkan. |
| P-09 | Perizinan: istilah usang, izin utama tidak disebut, 3 bulan tidak berdasar | SEBAGIAN | "Izin TPS LB3" sudah diganti: penyimpanan memakai standar teknis dalam Persetujuan Lingkungan (hlm. 22). Perubahan Persetujuan Lingkungan, Persetujuan Teknis emisi, dan SLO kini ada (hlm. 4, 22, 25). Persetujuan untuk *memanfaatkan* limbah B3 (solder e-waste yang dimurnikan sendiri) tidak disebut. Durasi 3 bulan dan biaya "biaya analisis" tetap tanpa sumber (hlm. 25). |
| P-10 | Gerbang tidak mengunci uang; langkah pertama salah urut | SEBAGIAN | Diperbaiki: S2 baru dipesan bulan 9 setelah G1, L1 dibangun setelah G0, dan prioritas validasi kini dimulai dari p0 (hlm. 25-26). Masih ada: G0 tidak menguji angka yang menentukan L1 (P2-06), dan kesimpulan masih menaruh assay Ag sebagai data pertama (hlm. 4). |
| P-11 | Alternatif yang lebih sederhana tidak dibandingkan | SEBAGIAN | Tabel 1 membandingkan empat rute pemisahan Pb (hlm. 2). Perbaikan di hulu (Cu dan Al di tungku pembongkar), kenaikan yield solder dari board, toll refining ke pihak lain, dan tungku batch kecil tetap tidak dibandingkan. |
| P-12 | Kadar katode adalah target; recovery hanya kumulatif | SEBAGIAN | Tetap "*Target" (Tabel 2 hlm. 2). Lampiran H kini memberi batas Sb, Bi, As untuk katode (hlm. 17). Fe, Al, Zn yang disebut brief tidak dibahas. Tabel tetap "kumulatif per tahap" (hlm. 2, 11); recovery per tahap tidak disajikan. |
| P-13 | Butir wajib hanya di lampiran | SEBAGIAN | Tabel 3 kini memuat OPEX tetap dan variabel, biaya per kg Sn, dan ambang p0 (hlm. 3). Harga Sn impas tetap tidak ada; tornado harga Sn hanya 36-49 ribu US$/t (hlm. 20). |
| P-14 | Syarat Cu dilanggar sendiri, rujukan elektrolit salah, judul "bertahap" | SELESAI | Syarat Cu kini ≤0,5% dan crude tin Cu 0,34% (hlm. 2). S3 sulfat merujuk Kim 2014 (asam sulfat) dan GB 50919. Yang 2025 hanya dipakai untuk partisi dengan catatan "belum terverifikasi" (hlm. 18). Judul diperbaiki. Sisa kecil: rute menyebut sulfur mengikat Cu sisa (hlm. 2), padahal model tidak memberi kreditnya. Hal ini diakui di Lampiran A dan D. |
| P-15 | p0 tidak bisa dipakai pemilik angka (rupiah) | MASIH ADA | Semua ambang tetap dalam persen LME; definisi p0 (pendapatan dibagi nilai Sn terkandung saja) tidak ada di naskah utama. Konversi saya: p0 55% ≈ Rp178 ribu/kg solder; 61,4% ≈ Rp199 ribu/kg; 65,4% ≈ Rp212 ribu/kg (Sn 43,39% × US$40.825/t × Rp18.275). |
| P-16 | Orang, alat ukur, lahan, daya, dan dana tidak dibahas | SEBAGIAN | Masa naik produksi kini dimodelkan (Lampiran F.2 hlm. 16). Tetap tanpa metalurgis atau teknisi vakum, tanpa rincian CAPEX, dan Lampiran J masih membandingkan CAPEX dengan putaran US$1,3 juta (P2-09). |
| P-17 | Toll refining dijual sebagai nilai tambah tanpa dasar | SELESAI | Dipindah ke Lampiran L.4 sebagai opsi yang belum dihitung, dengan syarat izin mengolah limbah B3 pihak lain (hlm. 26). |
| P-18 | Tidak ada pernyataan kebaruan | SEBAGIAN | Kini ada: "Kebaruannya, pemulihan lelehan yang terbawa *dross* ..." (abstrak hlm. 1). Kebaruan yang dipilih justru yang paling lemah (P2-04). Pembeda yang kuat, yaitu aturan keputusan dan ambang "jangan bangun", hanya disebut sebagai "hasil". |
| P-19 | Jenis flux diasumsikan; satu sampel | SELESAI | Kata "klorida" hilang; "kenaikan Fe dan Ca tidak dapat dijelaskan dari satu sampel" (hlm. 1). |
| P-20 | 96% versus brief 95% tanpa keterangan | MASIH ADA | "Sn bernilai 96% dari Sn+Pb" (hlm. 1); brief menulis "sekitar 95%". Tetap tanpa catatan. |

---

## 3. Temuan baru

### P2-01. Sumber harga yang dipakai naskah sendiri menilai produk L1 sekitar 54% nilai Sn, padahal model membayar L1 85%; aturan "investasi bila p0 di bawah ambang" bergantung diam-diam pada angka itu
- **Tingkat:** FATAL. **Jenis:** TIDAK DIDUKUNG, bertentangan dengan sumber naskah sendiri.
- **Klaim:** "Lapak skrap membayar solder Sn-Pb bersih ~53–55% nilai Sn [14]; solder REMIND lebih kotor, sehingga p0 kemungkinan di bawah ambang" (hlm. 3; `content.py:139-140`). Payable L1: "Paduan Sn-Pb bersih (S0-S1) 85%" Sn dan 60% Pb (Lampiran A hlm. 10). Aturan: "berinvestasi bila payable solder kasar saat ini (p0) di bawah 65,4% ... atau 61,4% pada skala realistis" (abstrak hlm. 1).
- **Pertanyaan juri:** Produk L1 Anda adalah paduan Sn-Pb bersih berkadar 47,5% Sn. Sumber Anda sendiri menghargai "solder 40-49% Sn" sekitar 54% nilai Sn. Mengapa pembeli membayar produk yang sama 85% ketika REMIND yang menjualnya?
- **Mengapa cacat:**
  - Rockaway mencantumkan "40-49% Sn Solder" US$4,46/lb = US$9,83/kg ≈ Rp180 ribu/kg (https://rockawayrecycling.com/metal/40-49-sn-solder/, dibuka 7 Des 2026). Paduan L1 (Sn 47,5%, Pb 52,4%; Lampiran B hlm. 11) termasuk kelas itu. Naskah memakai sumber ini untuk menetapkan p0 sekaligus untuk menilai solder "bersih", tetapi memberi L1 pendapatan setara sekitar US$17,0/kg ≈ Rp311 ribu/kg (0,4745 × 40.825 × 0,85 + 0,5236 × 1.786 × 0,60). Satu sumber dipakai untuk dua harga yang saling meniadakan.
  - Model tim: pada 4,4 t/bulan, NPV L1 = 0 bila payable Sn L1 turun ke 76,8%. Pada 7,5 t, impasnya 73,0%. Bila L1 dibayar 55% seperti sumber itu, NPV L1 = −US$0,66 juta (4,4 t) dan −US$0,92 juta (7,5 t).
  - Monte Carlo hanya menggeser payable L1 dari −5 sampai +3 poin, yaitu 80-88% (`case02_model.py:504`). Kemungkinan bahwa produk L1 dinilai pasar seperti solder skrap tidak pernah diuji.
  - Akibatnya aturan keputusan salah rumus. Yang menentukan bukan p0 sendirian, melainkan *selisih* antara harga paduan bersih dan harga solder kasar di pembeli yang sama: sekitar ≥22 poin pada 4,4 t. Bila REMIND menjual ke lapak, kedua harga rendah dan selisihnya kecil. Bila REMIND menjual ke refiner, p0 kemungkinan sudah di atas 65%. Dalam kedua kasus itu L1 gagal, kecuali ada pembeli yang membedakan kedua produk sebesar itu.
- **Status bukti:** TERVERIFIKASI (sumber: harga Rockaway); TERVERIFIKASI (model: impas 76,8% dan 73,0%, NPV −0,66 dan −0,92 juta). Penilaian dua kasus di atas adalah DUGAAN.
- **Perbaikan yang memuaskan:** (a) rumuskan ulang aturan dan Gambar 3 sebagai selisih "payable paduan L1 − p0 ≥ X poin" (X dari model per skala); (b) jadikan kuotasi tertulis untuk paduan L1 syarat G0, bukan hanya kuotasi solder kasar; (c) lebarkan sebaran payable L1 di Monte Carlo sampai mencakup harga skrap; (d) di naskah utama, akui bahwa satu-satunya harga pasar yang dikutip menilai paduan bersih jauh di bawah asumsi L1.
- **Usaha:** sedang (satu rumus, satu baris G0, satu jalan ulang Monte Carlo, dua kalimat).

### P2-02. "Skala realistis 4,4 t" mengandaikan seluruh e-waste REMIND adalah board TV, dan mengabaikan proyeksi pertumbuhan dari sumber yang sama
- **Tingkat:** BESAR. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "REMIND mengolah ~3.500 t limbah elektronik semua jenis dalam 20 bulan [16], jadi solder realistis ≤4,4 t/bulan. Di sana L1 optimum" (hlm. 3; `content.py:140-142`). Di abstrak, kesimpulan (3), dan G0, tanda "≤" hilang dan 4,4 t dipakai sebagai titik.
- **Pertanyaan juri:** Dari 175 t e-waste per bulan, berapa ton yang board TV? Anda mengalikan *semua* e-waste dengan yield solder dari *board TV*.
- **Mengapa cacat:**
  - 175 t × 2,5% = 4,4 t hanya benar bila 100% e-waste REMIND adalah board TV. Rilis REMIND tidak menyebut board TV atau solder sama sekali; yang disebut adalah pemulihan emas, tembaga, dan perak (https://remind.co.id/news/remind-secures-us1-3-million-to-revolutionize-e-waste-recycling/). Jadi 4,4 t adalah batas atas yang longgar, bukan skala realistis.
  - Model tim: L1 impas (NPV = 0, p0 55%) pada 2,26 t solder/bulan = 90 t board TV/bulan, yaitu sekitar 51% dari rata-rata seluruh e-waste REMIND. Di bawah itu jawaban model adalah L0. Naskah tidak menyebut batas bawah ini.
  - Sumber yang sama memuat proyeksi "6,000 tonnes of e-waste by the end of 2025", setara sekitar 357 t/bulan pada paruh kedua 2025, dan target "over 90,000 tonnes by 2030". Naskah hanya memakai rata-rata historis. Arah koreksi bisa ke atas (pertumbuhan) atau ke bawah (porsi board TV). Yang jelas, 4,4 t bukan angka yang didukung.
- **Status bukti:** TERVERIFIKASI (sumber, dibuka 7 Des 2026); TERVERIFIKASI (model: 2,26 t); porsi board TV DUGAAN, tidak ada data.
- **Perbaikan yang memuaskan:** ganti "skala realistis 4,4 t" dengan rentang beralasan, misalnya 1-9 t; tulis batas bawah L0 (sekitar 2,3 t solder atau 90 t board TV/bulan pada p0 55%); jadikan "porsi board TV di umpan" data Fase 0, yang cukup diperoleh dari timbangan gudang.
- **Usaha:** kecil.

### P2-03. Pohon keputusan (Gambar 3) memberi jawaban yang berbeda dari model di bagian yang paling mungkin dipakai manajer
- **Tingkat:** BESAR. **Jenis:** SALAH (untuk cabang selisih payable dan skala kecil), TIDAK JELAS (urutan pertanyaan).
- **Klaim:** Gambar 3 (hlm. 3; `EA/lampiran/gambar/pohon_keputusan.png`): p0 < ambang → skala <6,3 → L1; 6,3-77 → "Selisih payable L2−L1 ≥7,0 poin?" → L2/L1; ≥77 → L3.
- **Pertanyaan juri:** Saya manajer, solder saya 30 t/bulan, dan pembeli menawar crude tin 5 poin di atas paduan. Pohon Anda bilang L1. Model Anda bilang apa?
- **Mengapa cacat (dihitung dengan model tim, p0 55%):**
  1. Ambang 7,0 poin hanya berlaku pada 7,5 t. Tabel G.1 naskah sendiri memberi 9,6 (5 t), 4,2 (15 t), dan 2,8 poin (30 t). Pada 30 t dengan selisih 5 poin, pohon memilih L1, padahal model memberi NPV L2 US$3,86 juta dan L1 US$3,43 juta. Pada 6,5 t dengan selisih 7,5 poin, pohon memilih L2, padahal NPV L1 US$0,494 juta melebihi L2 US$0,482 juta.
  2. Tidak ada jalan keluar ke L0 pada skala kecil. Pada 1 t/bulan dengan p0 55% (di bawah ambang 61,4%), pohon menyuruh membangun L1, padahal NPV L1 −US$0,13 juta. Ambang p0 hanya diberikan untuk 7,5 dan 4,4 t, sedangkan ambang itu sendiri bergantung skala. Pertanyaan skala seharusnya datang lebih dulu.
  3. Tidak ada cabang Ag dan Sb/Bi/As. Teks 3.3 ("Ag di atas 0,105% menggeser pilihan ke L3") dan G2 di Lampiran L memakai Ag. Pohon hanya memakai skala ≥77 t. Manajer yang hanya membaca Gambar 3 akan melewatkan syarat L3 yang paling mungkin terpenuhi.
  4. Titik silang 6,3 t dan ambang 7,0 poin sama-sama dihitung dengan selisih asumsi 8 poin, sehingga dua uji berturut-turut itu tidak saling bebas. Satu uji, yaitu "selisih tertulis ≥ impas pada skala Anda", sudah mencakup keduanya.
- **Status bukti:** TERVERIFIKASI (model).
- **Perbaikan yang memuaskan:** ganti pohon dengan dua pertanyaan berurutan: (1) skala, (2) selisih payable terhadap tabel impas per skala (ditambah batas L0 pada skala kecil), lalu cabang Ag/Sb/Bi/As untuk L3. Atau jadikan Gambar 4 alat utama dan tambahkan satu tabel kecil "ambang p0 dan impas selisih payable per skala" (2,5 / 5 / 7,5 / 15 / 30 t).
- **Usaha:** kecil sampai sedang (gambar ulang, angka sudah ada di model).

### P2-04. Kebaruan yang diklaim sudah menjadi praktik di paten yang dikutip naskah sendiri
- **Tingkat:** BESAR (untuk kriteria inovasi). **Jenis:** TIDAK DIDUKUNG (klaim kebaruan berlebihan).
- **Klaim:** "Kebaruannya, pemulihan lelehan yang terbawa *dross* menaikkan perolehan Sn ke crude tin dari 69,5% menjadi 78,5% dan ... NPV dari US$0,20 menjadi US$0,67 juta" (abstrak hlm. 1; `content.py:40-42`); judul "... dengan Pemulihan Logam dari Dross".
- **Pertanyaan juri:** Metallo, Asarco, dan pembuat mesin dross sudah memulihkan logam dari dross puluhan tahun. Apa yang baru selain angka 80% yang Anda pinjam?
- **Mengapa cacat:**
  - Paten Metallo [3] yang menjadi dasar S1-S2 sudah mendaur ulang dross. Teksnya menyatakan sedikitnya satu dross yang diangkat "is recycled to the smelting step", dan contohnya memproses ulang dross bersulfur di hulu (https://patents.google.com/patent/US11839938B2/en).
  - DiMartini dkk. 1977 [5] (Asarco, Na2S) dan Hollis 1987 [4] adalah paten pemulihan logam yang terbawa dross. McDonald 2003 [6] adalah mesin pemisah solder-dross yang sudah kedaluwarsa (Google Patents: "Expired - Fee Related", 24 Jan 2022). Bagian latarnya mencatat teknik kompresi rol yang sudah ada sebelumnya.
  - Pembanding "tanpa unit pemulihan" adalah pengepresan 40%, "asumsi tim" (Lampiran A hlm. 8). Jadi "kebaruan" = mengganti satu asumsi pengepresan (40%) dengan klaim paten lain (80%). Prosesnya sama-sama memeras dross.
  - Pembeda yang memang kuat dan jarang ada di tim lain (ambang p0 "jangan bangun", peta keputusan skala × p0, selisih payable impas, urutan data menurut EVPPI) tidak disebut sebagai kebaruan.
- **Status bukti:** TERVERIFIKASI (sumber: dua halaman Google Patents, dibuka 7 Des 2026).
- **Perbaikan yang memuaskan:** ubah klaim menjadi "kontribusi": (i) aturan keputusan yang menyatakan kapan *tidak* membangun, dinyatakan dalam rupiah per kg; (ii) penerapan praktik pemulihan dross industri pada skala kecil, beserta besar pengaruhnya pada NPV. Akui bahwa pemulihan dross itu sendiri adalah praktik baku.
- **Usaha:** kecil (dua kalimat dan judul).

### P2-05. Parameter penentu kebaruan (perolehan pemisah dross 80%) berada di luar analisis ketidakpastian, padahal rekomendasi pada skala realistis bergantung padanya
- **Tingkat:** BESAR. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "Pemisah dross (skenario a) mengembalikan 80% lelehan itu ke S1, sesuai perolehan 80–90% mesin pemisah solder-dross [6]" (hlm. 2); "L1 tetap layak pada skala realistis walau dross berbiaya (Gambar 2)" (hlm. 3); CAPEX pemisah US$12.500 = "~US$5.000 mesin ... belum terverifikasi ke penawaran" (hlm. 9).
- **Pertanyaan juri:** Bagaimana kalau pemisah Anda hanya mendapat 50% dari dross Cu6Sn5 kami? Apakah L1 masih layak?
- **Mengapa cacat:**
  - Sumber angka 80-90% adalah paten untuk dross *oksida* wave soldering, yaitu tetesan solder bercangkang oksida, dan "does not provide test data or conditions" untuk angka itu (https://patents.google.com/patent/US6666370B2/en). Dross S1 adalah kristal Cu6Sn5 bercampur lelehan. Naskah sendiri mengakui untuk harga dross bahwa "Pembanding tidak setara" (hlm. 9), tetapi tidak menerapkan kehati-hatian yang sama untuk perolehan.
  - `s1_pulih_a` dan `capex_pulih_a` tidak ada di `SEBARAN` (`case02_model.py:499-525`); keduanya tidak diacak di Monte Carlo, tidak masuk tornado, dan tidak punya EVPPI. Yang diacak justru `s1_dross_pulih`, parameter yang tidak bekerja pada skenario a (tornado "Logam dross oksida dipulihkan": rentang 0,00; hlm. 20).
  - Model tim pada 4,4 t: perolehan pemisah 50% → NPV L1 US$0,05 juta; 40% → −US$0,02 juta; ambang p0 L1 turun dari 61,4% ke 54,5%, di bawah p0 asumsi 55%. Gambar 2(c) naskah sendiri menunjukkan L1 tanpa pemulihan ber-NPV −0,01 juta. Rekomendasi pada skala realistis berdiri di atas angka yang tidak divalidasi.
  - Uji lab pemisah dross ada di Fase 0, tetapi hasilnya tidak menjadi syarat G0 (hlm. 25).
- **Status bukti:** TERVERIFIKASI (model dan sumber paten).
- **Perbaikan yang memuaskan:** masukkan `s1_pulih_a` (misalnya segitiga 0,4-0,8-0,9) dan `capex_pulih_a` ke Monte Carlo dan tornado; laporkan perolehan minimum agar L1 layak pada skala aktual; jadikan hasil uji lab pemisah dross syarat G0.
- **Usaha:** kecil (dua baris di `SEBARAN`, jalan ulang, satu baris gerbang).

### P2-06. G0 hanya menguji p0 dan izin; skala, harga paduan L1, dan uji pemisah dross yang menentukan L1 tidak diuji sebelum US$132 ribu keluar
- **Tingkat:** SEDANG. **Jenis:** TIDAK JELAS.
- **Klaim:** "G0 (bulan 3): p0 di bawah ambang L1 pada skala aktual ..., dan persetujuan terbit" (hlm. 25; `Lampiran_L_peta_jalan.md:9`); Fase 1: "Ukur yield solder" (baris 10); "Data pertama yang perlu diambil: penawaran harga solder kasar dan assay Ag, Sb, Bi, As" (kesimpulan hlm. 4).
- **Pertanyaan juri:** G0 menyebut "skala aktual", padahal yield solder baru diukur di Fase 1 setelah kettle berdiri. Skala apa yang saya pakai di bulan 3?
- **Mengapa cacat:** kegiatan Fase 0 di tabel L.1 tidak memuat neraca massa satu bulan di lini pembongkaran, meskipun L.2 prioritas 2 menyebutnya. Kuotasi paduan L1 ada di kegiatan Fase 0 tetapi tidak di kriteria G0 (lihat P2-01). Hasil uji pemisah dross juga tidak di kriteria G0 (lihat P2-05). Di kesimpulan, assay Ag disebut data pertama, padahal EVPPI Ag pada 7,5 t hanya US$1.524, jauh di bawah payable L1 (US$25.738) dan L2 (US$23.396) menurut Lampiran I.3 (hlm. 19). Assay Sb dan As memang mendesak, tetapi karena K3 (arsin dan stibin), bukan karena keputusan level.
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan yang memuaskan:** G0 = (p0 dan kuotasi paduan L1 memberi selisih ≥ impas pada skala terukur) dan (perolehan uji pemisah ≥ ambang) dan (izin). Pindahkan pengukuran yield dan porsi board TV ke Fase 0. Di kesimpulan, sebut tiga data pertama: harga solder kasar dan paduan dari pembeli yang sama, tonase board TV, dan uji pemisah dross. Assay Sb dan As disebut karena alasan K3.
- **Usaha:** kecil.

### P2-07. Semua jangkar harga berasal dari lapak skrap Amerika Serikat, tetapi ditulis seolah harga "lapak"; pembeli domestik ditulis sebagai fakta
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "Lapak skrap membayar solder Sn-Pb bersih ~53–55% nilai Sn [14]" (hlm. 3); "kompensasi US$2,5/kg, setara harga lapak dross solder [14]" (hlm. 2); payable Pb kondensat 70% "di atas harga lapak soft lead 52–65% LME [31]" (hlm. 10); "Pembelinya smelter timah sekunder domestik (paduan, crude tin), smelter Pb sekunder berizin (kondensat), dan produsen solder domestik (L3)" (hlm. 3).
- **Pertanyaan juri:** Kata "lapak" di Indonesia berarti pengepul di sini. Rockaway ada di New Jersey. Berapa harga solder skrap di Jabodetabek, dan siapa smelter timah sekunder domestik yang Anda maksud?
- **Mengapa cacat:**
  - [14] adalah Rockaway Recycling, Rockaway, NJ, AS: solder 40-49% Sn US$4,46/lb dan solder dross US$1,10/lb. Dross itu dideskripsikan sebagai lapisan oksida dari perakitan PCB, bukan dross Cu6Sn5. Di laman yang sama, "copper-bearing solder" dihargai US$5,00/lb, sehingga pilihan pembanding untuk dross kaya Cu terasa sewenang-wenang (https://rockawayrecycling.com/metal/solder-dross/, https://rockawayrecycling.com/metal/copper-bearing-solder/). [31] juga harga skrap AS.
  - Di Indonesia, solder dan dross dari e-waste berstatus limbah B3, sehingga pembelinya harus pemegang izin. Harga lapak AS tidak membawa beban itu, dan bahkan dapat lebih tinggi daripada harga pasar B3 domestik.
  - Kalimat pembeli di naskah utama tidak bersumber dan tidak menyebut satu perusahaan pun. Lampiran J menulis lebih jujur: "belum ada kuotasi tertulis".
  - Pencarian saya untuk harga solder bekas di lapak Indonesia tidak menemukan angka yang bisa dikutip. Hal ini wajar, tetapi naskah harus mengakuinya.
- **Status bukti:** TERVERIFIKASI (sumber); harga domestik tidak bisa diverifikasi.
- **Perbaikan yang memuaskan:** ganti "lapak skrap" dengan "lapak skrap AS (pembanding, bukan pasar REMIND)"; tulis kalimat pembeli sebagai "calon pembeli yang perlu dikonfirmasi"; bila bisa, satu kuotasi lisan dari pengepul atau pabrik solder lokal.
- **Usaha:** kecil.

### P2-08. Tabel selisih impas L3 terhadap L2 ("6,5 poin di semua skala") adalah artefak batas payable 99,5% di kode
- **Tingkat:** SEDANG. **Jenis:** SALAH.
- **Klaim:** Lampiran G.1: "L3 vs L2: selisih asumsi 5,0 poin; impas @5 t 6,5 poin; @7,5 t 6,5; @15 t 6,5; @30 t 6,5" (hlm. 16).
- **Pertanyaan juri:** Kalau pembeli katode membayar 99,5%, apakah L3 menang pada 7,5 t?
- **Mengapa cacat:** `pay_sn_level` memotong payable di 0,995 (`case02_model.py:368`), sehingga `selisih_pay_impas` (baris 451-457) selalu melaporkan 99,5 − 93 = 6,5. Tanpa batas itu, selisih yang dibutuhkan adalah 14,2 (5 t), 11,7 (7,5 t), 8,7 (15 t), dan 6,7 poin (30 t). Artinya payable katode harus 107%, 104,7%, 101,7%, dan 99,7%, yang mustahil sampai 30 t. Tabel itu memberi kesan L3 bisa dimenangkan dengan negosiasi harga, padahal pada skala ini tidak bisa, berapa pun harganya.
- **Status bukti:** TERVERIFIKASI (model).
- **Perbaikan yang memuaskan:** ganti sel itu dengan "tidak tercapai (butuh payable >100%)" dan perbaiki fungsi agar melaporkan nilai tanpa batas atau menandai bila batas tercapai.
- **Usaha:** kecil.

### P2-09. Pendanaan dan jadwal REMIND: faktanya benar, tetapi implikasinya dilebih-lebihkan
- **Tingkat:** KECIL. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** Lampiran J: "Pendanaan REMIND (Mei 2025) US$1,3 juta → CAPEX L2 = 25%, L3 = 48% dari putaran itu" (hlm. 21); "Rencana 27 bulan ini sejalan dengan rencana REMIND membangun fasilitas pemurnian dalam 1–3 tahun" (hlm. 26).
- **Pertanyaan juri:** Uang itu sudah kami alokasikan untuk separasi fisik. Lagi pula, jendela 1-3 tahun dihitung sejak Mei 2025, bukan sejak tim Anda memulai Fase 0.
- **Mengapa cacat:** sumber menyatakan dana itu untuk "physical separation processing capabilities", dan REMIND "plans to secure additional funding to realize this vision within the next 1-3 years". Jendela itu berakhir sekitar Mei 2028. Bila Fase 0 dimulai paling cepat awal 2027, L2 beroperasi sekitar bulan ke-15 (sekitar April 2028) dan L3 sekitar 2029, di luar jendela. Fakta yang dikutip (3.500 t sejak September 2023, US$1,3 juta, rencana hidro- dan pirometalurgi 1-3 tahun) cocok dengan sumber.
- **Status bukti:** TERVERIFIKASI (sumber, https://remind.co.id/news/remind-secures-us1-3-million-to-revolutionize-e-waste-recycling/).
- **Perbaikan:** ganti kolom implikasi menjadi "CAPEX L2 perlu pendanaan tambahan yang memang direncanakan REMIND"; ganti "sejalan" dengan "L1-L2 masuk jendela 1-3 tahun; L3 di luar".
- **Usaha:** kecil.

### P2-10. Kesimpulan (4) dan abstrak mencampur ambang antarlevel dan antarskala
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "Semua level hanya layak bila p0 di bawah 61,4%–65,4%" (hlm. 4); abstrak: "berinvestasi bila ... di bawah 65,4% pada skala brief".
- **Mengapa cacat:** 61,4% adalah ambang L1 pada 4,4 t, dan 65,4% ambang L2 pada 7,5 t. Ambang L3 pada 7,5 t adalah 60,6% (Tabel 3), di luar rentang yang ditulis. Pada p0 64,4-65,4% di 7,5 t, L1 yang dibangun lebih dulu rugi sendiri. Lampiran L mengakuinya (hlm. 25), tetapi abstrak tidak.
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan:** "Pada 4,4 t, bangun L1 hanya bila p0 < 61,4%; pada 7,5 t, bangun jalur L1→L2 hanya bila p0 < 65,4%."
- **Usaha:** kecil.

### P2-11. Kapasitas tungku "6 t/hari" dari listing yang isinya bertentangan
- **Tingkat:** KECIL. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** `s2_kapasitas` 6 t paduan/hari, "listing penjual [28]"; pustaka [28] "(CHMM, kapasitas 6 t/d)"; durasi distilasi 7,2 jam per kampanye (hlm. 10, 14).
- **Mengapa cacat:** laman Alibaba [28] mencantumkan US$50.000/set dan "6t/d" di judul, tetapi tabel modelnya 100/115/130 kg/jam (sekitar 2,4-3,1 t/hari). Laman itu juga tidak menyebut nama pemasok, tingkat vakum, suhu, atau waktu pengadaan (https://www.alibaba.com/product-introduction/Tin-Lead-vacuum-distillation-furnace_1600114642312.html, dibuka 7 Des 2026). Pada 100 kg/jam, satu kampanye 1,8 t butuh sekitar 18 jam, bukan 7,2 jam, sehingga perlu dua shift. Pengaruhnya ke NPV kecil (biaya kampanye sekitar US$3 ribu/tahun), tetapi jadwal kerja operator berubah.
- **Status bukti:** TERVERIFIKASI (sumber); dampak ke jadwal operator DUGAAN.
- **Perbaikan:** catat ketidakcocokan itu dan beri rentang 2,4-6 t/hari.
- **Usaha:** kecil.

### P2-12. Gerbang terakhir L3 dan modal S3 tidak cocok dengan pasar yang dipilih
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** Kriteria akhir L3: "katode memenuhi spesifikasi LME pada 3 lot berturut-turut" (hlm. 25), padahal pembelinya "produsen solder domestik" (hlm. 3). Pilot sel S3 di bulan 15-21 (hlm. 26).
- **Mengapa cacat:** produsen solder menetapkan spesifikasinya sendiri; spesifikasi LME tidak relevan bagi mereka. Biaya pilot sel S3 tidak dianggarkan, dan modal kerja Sn di sel S3 tetap tidak dihitung (sisa P-03).
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan:** "katode memenuhi spesifikasi tertulis pembeli"; anggarkan pilot; tambah modal kerja S3.
- **Usaha:** kecil.

### P2-13. Angka "37% L0" adalah cermin sebaran p0 yang dipilih tim, bukan peluang yang bermakna bagi manajemen
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "Monte Carlo pada 7,5 t/bulan memilih L0, L1, L2, dan L3 pada 37%, 33%, 24%, dan 6% iterasi, terutama karena p0" (hlm. 3-4).
- **Mengapa cacat:** p0 diacak segitiga 0,40-0,55-0,90 (rerata 61,7%; `case02_model.py:502`), dengan batas atas 90% yang diakui dipilih "agar mencakup kemungkinan ..." (hlm. 9). Bagi REMIND, p0 bukan ketidakpastian, karena angkanya sudah ada di faktur. Peluang 37% akan berubah sesuka pilihan batas atas itu.
- **Status bukti:** TERVERIFIKASI (kode).
- **Perbaikan:** laporkan Monte Carlo bersyarat pada p0 tetap (misalnya 55% dan 60%), dan biarkan p0 hanya di peta keputusan.
- **Usaha:** kecil.

---

## 4. Sudah diperiksa, kokoh

- **Fakta REMIND di naskah sesuai sumber:** sekitar 3.500 t e-waste sejak September 2023, putaran US$1,3 juta (Mei 2025, dipimpin Bali Investment Club), dan rencana fasilitas pemurnian "hydrometallurgical ... and pyrometallurgical" dalam "1-3 years". Saya baca langsung di laman REMIND. Yang tidak kokoh hanya implikasinya (P2-02, P2-09).
- **Biaya B3 Rp4.000/kg:** cocok dengan pernyataan Menteri LH 15 Agustus 2026 ("minimal Rp4.000 per kilogram") di laman kemenlh.go.id. Naskah juga jujur menandai ongkos angkut Rp900/kg sebagai asumsi.
- **Harga Rockaway:** angka US$4,46/lb dan US$1,10/lb benar sesuai laman. Yang bermasalah adalah pemakaiannya (P2-01, P2-07), bukan pengutipannya.
- **Permendag 5 dan 6/2026:** artikel Hukumonline memang menyebut pelonggaran ekspor komoditas strategis termasuk timah (cukup Persetujuan Ekspor). Lampiran J memakainya dengan wajar sebagai risiko regulasi.
- **Spesifikasi CHMM 10-30 Pa, 100 kW, ≤950 kWh/t:** benar, dan naskah kini mengakui bahwa tungku itu tidak mencapai 1,2 Pa.
- **Paten Metallo:** titik 982 °C dan 1,2 Pa serta batas Al, Ni, Fe, Zn ≤0,1% cocok dengan teks paten. Batas Cu ≤0,5% sesuai batas atas 5.000 ppm di ringkasan paten; contohnya sendiri turun ke 38 ppm.
- **Logika bertahap L1→L2→L3:** tungku S2 kini menunggu G1 dan data operasi L1, dan tidak ada aset L1 yang terbuang bila jalur berhenti. Ini perbaikan nyata atas P-10.
- **Analisis inkremental, pajak, susut, masa naik produksi, dan skenario dross B3:** lengkap dan konsisten antara Tabel 3, F.1, dan F.2. Saya tidak menemukan selisih angka antarbagian.
- **Kejujuran batas data:** Lampiran J menulis "belum ada kuotasi tertulis"; Lampiran A menandai setiap asumsi tim; Lampiran B mengakui kadar katode 100% sebagai artefak. Untuk praktisi, ini lebih berguna daripada angka yang tampak pasti.
- **Gambar 4 (peta keputusan):** konsisten dengan model dan lebih bisa dipercaya daripada Gambar 3. Titik 4,4 t dan 7,5 t pada p0 55% jatuh di L1 dan L2, sesuai teks.
- **Peringkat sensitivitas:** p0 mendominasi (Sobol 0,89, EVPPI US$218 ribu); energi dan parameter elektrolisis tidak mengubah keputusan. Ini sesuai intuisi dagang: di bisnis ini, uang ada di payable, bukan di kWh.

---

## 5. Tidak sempat atau tidak bisa diperiksa

- Harga solder skrap dan dross di pengepul Indonesia: pencarian web tidak memberi angka yang bisa dikutip; saya tidak menghubungi pengepul.
- Keberadaan "smelter timah sekunder domestik" yang membeli paduan Sn-Pb atau crude tin asal e-waste, serta syaratnya.
- Porsi board TV dalam e-waste REMIND; tidak ada data publik.
- Status kewajiban bursa untuk timah batangan di pasar domestik pada 2026, dan apakah berlaku untuk timah sekunder.
- Jangka waktu dan biaya resmi perubahan Persetujuan Lingkungan, Persetujuan Teknis emisi, SLO, dan persetujuan pemanfaatan limbah B3.
- Harga dan kinerja mesin pemisah solder-dross "~US$5.000" untuk dross intermetalik; laman Henan Dming [29] (unit 5-100 kg/batch) tidak saya buka.
- Kadar Pb sekitar 1% di crude tin pada contoh paten Metallo: tabel komposisi produknya tidak terbaca di bagian laman yang saya buka (wilayah Juri 1).
- Kebenaran termodinamika (MIVM, CALPHAD), sitasi akademik, dan rincian K3 adalah wilayah juri lain; saya hanya menyentuhnya bila memengaruhi keputusan investasi.

---

## 6. Skor

| Kriteria | Bobot | Skor ronde 1 | Skor ronde 2 | Alasan singkat |
|---|---|---|---|---|
| Identifikasi masalah dan relevansi | 15% | 72 | 77 | Keempat rumusan brief dijawab dengan angka. Mekanisme flux tepat. Naskah kini mengakui bahwa skala brief belum tentu skala perusahaan. Nilai tertahan karena skala "realistis" diturunkan dengan cara yang salah dan semua jangkar harga berasal dari AS. |
| Inovasi dan orisinalitas | 15% | 62 | 64 | Kebaruan kini dinyatakan, tetapi yang dipilih (pemulihan dross) adalah praktik baku di paten yang dikutip sendiri, dan angka kuncinya pinjaman. Pembeda yang sungguh kuat (ambang "jangan bangun", peta skala × p0, urutan data menurut EVPPI) tidak diangkat sebagai kebaruan. |
| Kelayakan dan implementasi | 15% | 58 | 63 | Peta jalan bertahap kini benar-benar menahan uang S2. Perizinan, masa naik produksi, dan skala CAPEX membaik. Rekomendasi pada skala realistis (L1) berdiri di atas payable L1 85% yang dibantah sumber naskah sendiri dan perolehan pemisah 80% yang tidak divalidasi, dan G0 tidak menguji keduanya. Pohon keputusan salah arah di luar 7,5 t. |
| Koherensi argumentasi | 5% | 68 | 74 | Angka antarbagian konsisten, dan arti "layak" kini seragam. Masih ada pohon keputusan yang tidak memuat syarat Ag dari teks dan G2, tabel impas L3 yang berupa artefak, dan rentang ambang yang mencampur level dan skala. |

Skor tertimbang di wilayah saya (50% dari total): (77 × 15 + 64 × 15 + 63 × 15 + 74 × 5) / 50 = **69,6**.

---

## 7. Tiga pertanyaan paling mematikan

1. **"Sumber harga Anda sendiri membayar solder Sn-Pb bersih 40-49% Sn sekitar US$4,46/lb, atau sekitar 54% nilai Sn. Itu persis produk L1 Anda. Model Anda membayar L1 85%, padahal pada 4,4 t L1 sudah rugi di bawah 76,8%. Mana kuotasi untuk paduan bersih, dan mengapa G0 tidak memintanya?"** (P2-01, P2-06)
2. **"Angka 4,4 t mengandaikan seluruh 175 t e-waste kami adalah board TV. Model Anda butuh sekitar 90 t board TV per bulan agar L1 impas. Kalau solder kami hanya 1 t/bulan, pohon keputusan Anda tetap menyuruh saya membangun L1, padahal model Anda sendiri memberi NPV negatif. Mana yang harus saya percaya?"** (P2-02, P2-03)
3. **"Kebaruan Anda, pemisah dross 80%, berasal dari klaim paten 2003 untuk dross oksida wave solder, tanpa data uji. Angka itu tidak masuk Monte Carlo, dan pada 40% (angka pembanding Anda sendiri) L1 rugi. Paten Metallo yang Anda kutip pun sudah mendaur ulang dross. Apa yang sebenarnya baru, dan berapa perolehan minimum yang Anda butuhkan dari uji lab sebelum saya membangun?"** (P2-04, P2-05)
