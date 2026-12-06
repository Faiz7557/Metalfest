# Audit Juri 1: Metalurgi Ekstraksi (Case 02)

Status file: VERSI AKHIR (6 Des 2026). Peran: juri akademisi pirometalurgi, distilasi vakum, elektrometalurgi.
Sumber yang diserang: `paper/script/content.py` (naskah), `model/output_case02.md` (isi lampiran), `model/case02_model.py`, `model/mivm_pbsn.py`, `model/calphad/`.
Pembanding: case brief asli (hal. 3-4 PDF panitia, termasuk Gambar 1b), paten dan makalah yang disitasi naskah (dibuka langsung), data buku pegangan.

Arti label: **SALAH** = bertentangan dengan sumber atau dengan fisika; **TIDAK DIDUKUNG** = mungkin benar tetapi tanpa bukti; **TIDAK JELAS** = pembaca tidak bisa memeriksa.

Ringkasan: tidak ada temuan FATAL. Ada 8 temuan BESAR, 8 SEDANG, 6 KECIL. Dua yang paling berbahaya: sitasi S3 yang isinya berlawanan dengan kalimatnya (M-09), dan koreksi suhu distilasi yang dibantah oleh paten lain yang disitasi tim sendiri (M-01).

---

## Temuan

### M-01 | BESAR | Koreksi 255 K dibantah oleh sumber industri tim sendiri; suhu 1.244 °C tidak berdasar
- **Klaim:** "ditambah koreksi empiris 255 K (185-323 K) dari data pabrik dua tahap [cn827]" (`content.py:67-68`); "setelah koreksi data pabrik, suhu operasi realistis ~1.244 °C" (`content.py:87`); "menurunkan Pb dari 51% ke ~1% dalam satu langkah" (`content.py:59`); "Kadar Sn kondensat 0,73% diambil dari data industri [cn827]" (`content.py:87-88`).
- **Pertanyaan juri:** "Paten Metallo yang Anda sitasi mencapai Pb 1,0% pada 982 °C. Paten Tiongkok yang Anda pakai untuk koreksi umpannya apa, dan berapa Pb sisa tahap pertamanya? Mengapa Anda menambah 255 K?"
- **Mengapa cacat (SALAH pemakaian sumber):**
  1. CN101570827B mengolah paduan Sn-Pb-**Sb**, bukan solder: contoh 1 Pb 66,9% / Sn 26,42% / Sb 6,34%; contoh 2 Pb 64,93% / Sn 21,64% / Sb 13,25%. Tekanan 0,5 Pa (tahap 1) dan 0,1 Pa (tahap 2), bukan 2 Pa. Tahap 1 (1.100-1.150 °C) menyisakan Pb 2,94-3,3% dan Sb 3,83-4,89%. Pb 0,028-0,035% baru tercapai di tahap 2 (1.200-1.250 °C), dengan kondensat tahap 2 berisi **Sn 35,5-38,7%** dan direct yield Sn tahap 2 hanya 93,3-94,6%.
  2. Naskah mengambil suhu dari rata-rata ΔT dua tahap (hasilnya 1.244 °C, rentang tahap 2), tetapi mengambil kehilangan Sn dari tahap 1 (0,61-0,85% pada 1.100-1.150 °C). Dua angka itu tidak berasal dari kondisi yang sama. Rentang Monte Carlo Sn kondensat (0,05-1,1%) tidak mencakup 35%.
  3. US 11.839.938 (juga disitasi tim) adalah kasus yang jauh lebih mirip: solder Sn 25,87% / Pb 73,12% / Sb 0,80%, satu tahap kontinu pada **982 °C dan 1,2 Pa**, produk bawah **Pb 1,0055%** (Sn 96,21%), produk atas Pb 99,54% dengan **Sn 0,10%** (Tabel 4-5 paten). MIVM tim tanpa koreksi memberi 0,65% pada kondisi itu (`output_case02.md:376`). Jadi model tanpa koreksi sudah cocok dengan data industri yang relevan, dan koreksi 255 K justru menjauhkan model dari data itu. Lampiran hanya mengutip rentang klaim "0,6-10%", bukan angka Tabel 5.
- **Akibat:** suhu operasi, energi S2, Sn kondensat, dan semua turunan (M-02, M-11) berdiri di atas koreksi yang salah. Klaim "satu langkah ke ~1%" sebenarnya didukung, tetapi oleh paten Metallo pada ~980 °C, bukan oleh paten yang dipakai naskah untuk mengoreksi.
- **Sumber:** https://patents.google.com/patent/CN101570827B/en ; https://patents.google.com/patent/US11839938B2/en
- **Status bukti:** TERVERIFIKASI dari sumber (kedua paten dibaca 6 Des 2026).
- **Jawaban/perbaikan yang memuaskan:** (a) Jadikan contoh Metallo (982 °C; 1,2 Pa; Pb bawah 1,0%; Sn atas 0,10%) titik desain dan validasi utama MIVM. (b) Sebut data CN sebagai batas atas untuk tungku baki ber-waktu-tinggal 15-20 menit dan umpan ber-Sb, bukan sebagai koreksi. (c) Nyatakan jenis tungku yang dibeli dan mana dari dua data itu yang mewakilinya. (d) Jalankan ulang energi dan recovery.
- **Usaha:** sedang (parameter, jalankan ulang, ubah 4-5 kalimat dan satu baris tabel validasi).

### M-02 | BESAR | Pembanding recovery S2 dipilih pada suhu yang salah
- **Klaim:** "*direct yield* Sn 99,4-99,99% pada 900 °C [pu2018] konsisten dengan recovery S2" (`content.py:88-89`), padahal suhu operasi yang diklaim 1.244 °C (`content.py:87`).
- **Pertanyaan juri:** "Anda beroperasi di 1.244 °C. Mengapa pembandingnya data 900 °C? Berapa direct yield di makalah yang sama pada 1.200 dan 1.300 °C?"
- **Mengapa cacat (TIDAK DIDUKUNG; pemilihan data sepihak):** Pu dkk. 2018 melaporkan direct yield Sn 99,41% dan 99,99% pada 1.173 K, tetapi **97,6-98,3% pada 1.473 K** dan **93,8-95,0% pada 1.573 K**. Suhu naskah (1.517 K) jatuh di antara dua titik terakhir, kira-kira 96-97%. Model memakai 99,25% dan lampiran melabelinya "konservatif" (`output_case02.md:379`), padahal model lebih optimistis 2-3 poin. Pada 1.517 K tekanan uap Sn murni ~1,4 Pa, hampir sama dengan tekanan ruang 2 Pa; lampiran sendiri menulis Sn murni mendidih pada 1.542 K di 2 Pa (`output_case02.md:125`).
- **Sumber:** https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en
- **Status bukti:** TERVERIFIKASI dari sumber (teks penuh J-STAGE).
- **Jawaban/perbaikan:** bandingkan pada suhu yang sama. Bila M-01 diperbaiki (operasi ~980-1.000 °C), kutipan 900 °C menjadi sah dan masalah ini hilang.
- **Usaha:** kecil setelah M-01.

### M-03 | BESAR | Syarat "Cu <=0,1% sebelum distilasi" salah kutip dan dilanggar neraca massa sendiri
- **Klaim:** "Cu, Ni, Fe, Zn, dan Al harus <=0,1% sebelum distilasi karena intermetaliknya menyumbat tungku vakum [us938]" (`content.py:56-57`); Tabel 1 baris S1 "Cu sisa 0,16%" (`content.py:80`); crude tin "Cu 0,35%" (`content.py:89`).
- **Pertanyaan juri:** "Anda bilang Cu harus <=0,1%, lalu umpan distilasi Anda 0,16% Cu. Yang mana yang benar?"
- **Mengapa cacat (SALAH kutip + kontradiksi internal):** Klaim 1 paten membatasi Ni, Fe, Zn, Al masing-masing <=0,1%, tetapi Cu "at least 1 ppm and at most 5000 ppm" (0,5%), preferensi <=75 ppm. Batas Cu 0,1% bukan dari paten. Di contoh paten, pendinginan ke 334 °C hanya menurunkan Cu 1,62% -> 0,6%; sulfur (130% stoikiometri) yang membawanya ke 38 ppm. Naskah menyebut sulfur, tetapi model tidak memberi kredit sulfur pada Cu sisa (`output_case02.md:35,151`). Rantai "syarat -> tahap -> hasil" putus tepat di syarat masuk distilasi.
- **Sumber:** https://patents.google.com/patent/US11839938B2/en
- **Status bukti:** TERVERIFIKASI dari sumber.
- **Jawaban/perbaikan:** tulis batas yang benar (Cu <=0,5%; lainnya <=0,1%) atau modelkan sulfur (Cu sisa puluhan ppm) sehingga Cu crude tin turun dari 0,35% ke ~0,03% seperti Tabel 5 paten.
- **Usaha:** kecil (teks) sampai sedang (model).

### M-04 | BESAR | Dross Cu6Sn5 dimodelkan tanpa lelehan terbawa; kehilangan Sn dan Pb di S1 terlalu kecil
- **Klaim:** dross S1 786 kg: Sn 370, Pb 18, Cu 281 (`output_case02.md:82`); "Kehilangan Sn terbesar terjadi di S1 (370 kg/bulan, 11,4% Sn umpan)" (`content.py:84`); "97,5% dari 3.003 kg Pb/bulan keluar sebagai kondensat" (`content.py:95`).
- **Pertanyaan juri:** "Bagaimana kristal Cu6Sn5 dipisahkan dari lelehan? Berapa persen logam cair yang ikut terangkat bersama dross?"
- **Mengapa cacat (TIDAK DIDUKUNG):** CALPHAD tim memberi fraksi fasa Cu6Sn5 0,177 pada 250 °C (`model/calphad/s1_drossing_hasil.csv`), setara ~740 kg kristal dalam ~6,5 t lelehan (~11% massa padatan). Itu bubur kristal. Rapat massa Cu6Sn5 8,28 g/cm3 hampir sama dengan lelehan 52Sn-48Pb (~8,4 g/cm3 dari aditivitas volume Sn cair 6,99 dan Pb cair 10,66), jadi kristal tidak mengapung atau mengendap dengan tegas, dan kata "mengendap" di naskah tidak menjelaskan cara pisahnya. Dross seperti ini selalu membawa lelehan induk. Model menaruh 18 kg Pb di dross (2% massa), artinya nyaris nol lelehan terbawa. Bila dross membawa lelehan seberat kristalnya, tambahan kehilangannya ~350 kg Sn dan ~370 kg Pb per bulan, kira-kira dua kali kehilangan Sn S1 sekarang; recovery L1 turun dari 87,7% ke sekitar 77%. Parameter `s1_oksida` 1% dan `s1_dross_pulih` 40% hanya menyangkut dross oksida.
- **Sumber rapat massa Cu6Sn5:** https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5788868/
- **Status bukti:** PENALARAN SAYA; fraksi padat dari file tim, rapat massa Cu6Sn5 TERVERIFIKASI, rapat massa lelehan dari hitungan saya.
- **Jawaban/perbaikan:** tambah parameter "lelehan terbawa per kg intermetalik" (0,5-1,5 kg/kg) dengan pemulihan lewat pressing atau sentrifugasi panas; atau jadikan sulfur mekanisme utama (Cu2S 5,6 g/cm3 mengapung dan tidak mengunci Sn).
- **Usaha:** sedang.

### M-05 | BESAR | Sn yang terkunci di FeSn2 dan Ni3Sn4 tidak dihitung
- **Klaim:** "Al, Fe, dan sebagian Cu tetap padat dan diangkat sebagai skim" (`content.py:55`); kelompok "lain" 160 kg/bulan keluar 50% di S0 dan 50% di S1 tanpa membawa Sn (`case02_model.py:158-170`).
- **Pertanyaan juri:** "Fe dan Ni di lelehan timah berbentuk apa? Berapa kg Sn yang ikut tiap kg Fe?"
- **Mengapa cacat (SALAH konsep + TIDAK DIDUKUNG angka):** Fe dalam timah cair hadir sebagai FeSn2 (2x118,71/55,85 = 4,25 kg Sn per kg Fe), Ni sebagai Ni3Sn4 (2,70 kg Sn per kg Ni) atau (Cu,Ni)6Sn5. Naskah menghitung penguncian Sn hanya untuk Cu. Bila setengah dari 160 kg "lain" adalah Fe+Ni, Sn terkunci tambahan ~250-300 kg/bulan, setara kehilangan Cu6Sn5. Gambar 1b brief menunjukkan Fe naik +41,2% dengan flux, jadi Fe tidak bisa dianggap kecil. Zn sebaliknya larut penuh di Sn cair dan tidak akan terangkat di S0, padahal model membuang 50% "lain" di S0 tanpa membedakan unsur.
- **Status bukti:** stoikiometri TERVERIFIKASI (hitungan); porsi Fe dan Ni dalam "lain" TIDAK BISA DICEK (brief hanya memberi jumlah Zn+Ca+Ni+Fe).
- **Jawaban/perbaikan:** nyatakan asumsi pembagian Zn/Ca/Ni/Fe, hitung Sn terkunci, masukkan ke Monte Carlo, minta assay per unsur ke REMIND.
- **Usaha:** sedang.

### M-06 | BESAR | Jawaban rumusan masalah 1 tidak memakai seluruh data brief
- **Klaim:** "Flux menaikkan Sn (+26,1%) dan Pb (+28,3%) hampir setara karena flux hanya melarutkan kulit oksida ... Zn (-52,8%) dan Al (-24,7%) turun karena oksida dan kloridanya masuk ke slag" (`content.py:41-44`).
- **Pertanyaan juri:** "Gambar 1b brief juga menunjukkan Fe +41,2%, Ca +10,9%, Cu -6,4%, Ni -16,8%. Mekanisme Anda menjelaskan Fe yang naik 41%? Dan mengapa Sn/Pb V1 0,79 sedangkan Y2 1,10 kalau keduanya satu fasa cair?"
- **Mengapa cacat (TIDAK LENGKAP, sebagian TIDAK DIDUKUNG):**
  1. Empat dari delapan unsur di Gambar 1b tidak dibahas. Fe naik lebih besar dari Sn dan Pb; "flux hanya melarutkan kulit oksida" tidak menjelaskannya (kemungkinan: pembasahan bagian baja membaik sehingga FeSn2 terbentuk lebih banyak).
  2. Angka +26,1% adalah "perubahan konsentrasi terukur" (keterangan Gambar 1 brief), bukan massa logam. Di tabel ternormalisasi Sn hanya naik 9,6% (39,58 -> 43,39). Rasio 1,261/1,096 = 1,15, dan sama untuk Pb, Al, Cu: jumlah logam terukur per massa sampel naik 15% dengan flux. Sampel tanpa flux memuat ~13% lebih banyak bahan non-logam (oksigen dalam oksida, residu). Ini bukti kuantitatif mekanisme oksida, dan naskah tidak memakainya.
  3. Sn/Pb berubah 0,79 -> 1,10 antara V1 dan Y2 (39%), jauh lebih besar dari efek flux, dan tidak disinggung. Padahal ini menyentuh inti klaim "satu fasa cair": di antara solidus 183 °C dan liquidus, cairan yang menetes lebih kaya Sn dari padatan sisa, sehingga suhu tungku atau jenis umpan memang dapat menggeser Sn/Pb. Klaim "tidak bisa dipisah" hanya benar di atas liquidus.
  4. Jenis flux tidak disebut di brief. "Klorida masuk ke slag" mengandaikan flux klorida tanpa dasar.
  5. Brief meminta "simpulkan apa yang bisa dan tidak bisa dilakukan flux"; naskah memberi satu kalimat di kesimpulan.
  6. Perubahan 1,10 -> 1,08 dari satu sampel tanpa replikasi tidak dinyatakan berada dalam galat ukur.
- **Status bukti:** TERVERIFIKASI dari brief (hal. 3-4, Tabel 2.1 dan Gambar 1b; hitungan faktor 1,15 dari angka brief).
- **Jawaban/perbaikan:** satu paragraf yang memakai faktor 1,15, menjelaskan Fe/Ca/Cu/Ni atau mengaku tidak bisa dengan satu sampel, membahas V1 vs Y2, dan menyatakan jenis flux sebagai asumsi.
- **Usaha:** kecil-sedang (teks; ruang halaman ketat).

### M-07 | SEDANG | "Mendekati ideal" bertentangan dengan model sendiri
- **Klaim:** "larutan cair satu fasa yang mendekati ideal [kong2012; gao2018]" (`content.py:43`).
- **Pertanyaan juri:** "Berapa koefisien aktivitas Pb dan Sn yang Anda pakai? Itu ideal?"
- **Mengapa cacat (SALAH):** model tim memakai gamma tak hingga Pb 2,195 dan Sn 6,816 pada 1.050 K (`mivm_pbsn.py:16`) dan gamma Pb 1,59-1,66 pada suhu operasi (`output_case02.md:110-114`). Itu deviasi positif yang jelas dari hukum Raoult. Yang relevan untuk argumen flux adalah "larut sempurna dalam fasa cair di atas liquidus", bukan "ideal". Catatan riset tim bahkan menulis "small negative or near-zero deviation" (`case02_rute_pemurnian.md:22`), berlawanan tanda dengan parameter yang dipakai.
- **Status bukti:** TERVERIFIKASI dari file tim (parameter Tabel 5 Gao 2018 menurut komentar kode; makalah Gao tidak saya buka).
- **Jawaban/perbaikan:** "larut sempurna dalam satu fasa cair (deviasi positif sedang, tanpa celah kelarutan)".
- **Usaha:** kecil.

### M-08 | BESAR | "Pemisahan baru mungkin lewat tekanan uap atau potensial elektrokimia" salah dua kali
- **Klaim:** "Pemisahan Sn-Pb baru mungkin lewat perbedaan tekanan uap atau potensial elektrokimia" (`content.py:44-45`).
- **Pertanyaan juri:** "Berapa E0 Sn2+/Sn dan Pb2+/Pb? Kalau selisihnya 10 mV, apa yang sebenarnya memisahkan Pb di sel Anda?"
- **Mengapa cacat (SALAH):** (1) E0 Sn2+/Sn = -0,137 V dan Pb2+/Pb = -0,126 V; selisih ~10 mV tidak memisahkan apa pun. Sumber [8] tim sendiri membuktikannya: di fluosilikat 81,2% Sn dan 75,2% Pb terdeposit bersama (lihat M-09). Pemisahan di elektrolit sulfat terjadi karena PbSO4 tidak larut, bukan karena potensial. (2) "Baru mungkin" menutup rute lain yang nyata dan tercatat di riset tim sendiri (`case02_rute_pemurnian.md:22,147-166`): kristalisasi, oksidasi selektif Sn (Harris), klorinasi.
- **Status bukti:** E0 = nilai standar buku teks (PENALARAN SAYA); ko-deposisi TERVERIFIKASI dari sumber [8]; rute lain TERVERIFIKASI dari catatan tim.
- **Jawaban/perbaikan:** "Pemisahan memerlukan fasa kedua dengan partisi berbeda: uap (tekanan uap), padatan (kristalisasi), garam tak larut (PbSO4 di elektrolit sulfat), atau oksida/klorida selektif."
- **Usaha:** kecil.

### M-09 | BESAR (risiko diskualifikasi bila dibaca sebagai pemalsuan referensi) | Sitasi S3 menyatakan kebalikan dari kalimat yang disitasi
- **Klaim:** "elektrorefining sulfat (S3)" (`content.py:21`); "Pb mengendap sebagai PbSO4, Ag dan Cu masuk slime, dan Sn terdeposit di katoda [yang2025]" (`content.py:60-61`).
- **Pertanyaan juri:** "Sumber [8] Anda memakai asam fluosilikat dan melaporkan 75% Pb terdeposit di katoda. Mana sumber untuk PbSO4 dan elektrolit sulfat Anda?"
- **Mengapa cacat (SALAH sitasi):** Yang dkk. 2025 memurnikan *crude solder* (Sn 74,4% / Pb 21,2%) di H2SiF6. Abstraknya: "Efficient deposition of 81.2% Sn and 75.2% Pb on the cathode". Reaksi katodanya Pb2+ + 2e -> Pb; makalah tidak menyebut PbSO4 dan tidak memakai sulfat. Produk katodanya paduan Sn-Pb, bukan timah. Angka ">93,3% Sb, Bi, Ag, Cu, As ke slime" yang dipakai lampiran H juga berasal dari sistem ini. Lampiran mengakui "partisi sulfat belum terverifikasi" (`output_case02.md:288`), tetapi naskah utama menulisnya sebagai fakta bersumber. Matriks sanksi lomba memuat "pemalsuan data/referensi/analisis = diskualifikasi" (`KNOWLEDGE_BASE_ECC.md:162`).
- **Sumber:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12429588
- **Status bukti:** TERVERIFIKASI dari sumber.
- **Jawaban/perbaikan:** sitasi sumber elektrorefining timah di elektrolit sulfat (H2SO4-SnSO4 dengan asam kresol/fenol sulfonat) untuk nasib Pb; pertahankan Yang 2025 hanya untuk partisi unsur mulia ke slime dan tulis jelas bahwa itu sistem fluosilikat.
- **Usaha:** kecil-sedang (cari satu sumber, ubah dua kalimat). Prioritas tertinggi.

### M-10 | SEDANG | "Al hampir pasti sirip heat sink" terlalu yakin dan tidak konsisten
- **Klaim:** "Al 9,9% di brief hampir pasti logam padat yang terbawa (sirip *heat sink*), karena kelarutannya dalam Sn-Pb cair sangat rendah" (`content.py:37-38`); tetapi juga "Al (-24,7%) turun karena oksida dan kloridanya masuk ke slag" (`content.py:43-44`).
- **Pertanyaan juri:** "Kalau Al itu potongan logam padat, bagaimana flux menurunkannya 25%? Dan mengapa Cu 4,6% tidak Anda perlakukan sama, sebagai kaki komponen yang terbawa?"
- **Mengapa cacat (TIDAK DIDUKUNG):** (1) Dua kalimat itu memakai dua wujud Al yang berbeda. (2) Al 9,9% massa = ~26% volume; seperempat volume padatan bukan lagi "solder yang dikutip". (3) Sumber Al lain sama mungkinnya (kaleng dan foil kapasitor elektrolit); "heat sink" hanya dugaan. (4) Perlakuan Cu asimetris: Cu juga jauh di atas kelarutan (0,16% pada 250 °C menurut CALPHAD tim), tetapi diasumsikan 85% lolos S0. (5) Kelarutan Al di Sn cair tidak nol: eutektik Al-Sn 228 °C berada di ~0,5-0,6% massa Al dan liquidus naik dengan suhu. Itu ratusan kali batas LME 0,0010% dan di atas batas 0,1% paten; model menaruh Al = 0 setelah S1 tanpa mekanisme.
- **Sumber eutektik Al-Sn:** asesmen McAlister & Kahan via https://link.springer.com/doi/10.1007/BF02868095 (cuplikan pencarian: 97,6 at.% Sn pada 228 °C).
- **Status bukti:** PENALARAN SAYA; titik eutektik TERVERIFIKASI dari cuplikan, kelarutan pada 300-350 °C TIDAK BISA DICEK angkanya.
- **Jawaban/perbaikan:** ganti "hampir pasti" dengan "diduga"; usulkan uji saring lelehan atau penampang SEM-EDX; tulis Al terlarut sisa dan tahap yang membuangnya (NaOH atau oksidasi).
- **Usaha:** kecil.

### M-11 | SEDANG | "Ag tidak menguap di S2" hanya aman pada ~980 °C, bukan 1.244 °C
- **Klaim:** "Ag ikut *crude tin* L2 tanpa dibayar dan baru terpisah ke slime S3" (`content.py:123`); ambang Ag 0,085% (`content.py:124`).
- **Pertanyaan juri:** "Tekanan uap Ag murni pada 1.244 °C sekitar 45 Pa, Sn 1,4 Pa. Mengapa Ag yang lebih volatil dari Sn Anda anggap seluruhnya tinggal?"
- **Mengapa cacat (TIDAK DIDUKUNG pada suhu itu):** data buku pegangan: Ag 1 Pa pada 1.283 K, 10 Pa pada 1.413 K, 100 Pa pada 1.575 K; Sn 1 Pa pada 1.497 K. Ag 30-50 kali lebih volatil dari Sn (basis murni). Ag ikut menguap sebanding volatilitas relatif x fraksi Sn yang menguap: bila Sn hilang 0,8% Ag hilang ~10-15%; bila 3-4% (M-02) Ag hilang 40-60% ke kondensat Pb. Pada 982 °C klaim tim benar: di Tabel 4-5 paten Metallo Ag naik 0,0537% -> 0,2153% (faktor 4,0; Sn faktor 3,7), artinya Ag tinggal seluruhnya. Jadi temuan ini lenyap bila M-01 diperbaiki.
- **Status bukti:** volatilitas pada 1.244 °C PENALARAN SAYA dari data tekanan uap; retensi Ag pada 982 °C TERVERIFIKASI (https://patents.google.com/patent/US11839938B2/en).
- **Jawaban/perbaikan:** turunkan suhu desain (M-01) dan kutip Tabel 5 paten sebagai bukti retensi Ag.
- **Usaha:** kecil setelah M-01.

### M-12 | SEDANG | Cara MIVM dipakai dan divalidasi lemah
- **Klaim:** "Suhu S2 dihitung dengan MIVM Pb-Sn [tao2000; gao2018]" (`content.py:67-68`); "MIVM memprediksi Pb 1% di crude tin tercapai pada 989 °C (2 Pa)" (`content.py:86-87`); "Validasi model terhadap data industri ada di Lampiran J" (`content.py:72-73`).
- **Pertanyaan juri:** "Tekanan 2 Pa itu tekanan uap logam atau tekanan gas sisa? Kalau gas sisa, mengapa penguapan Pb berhenti di garis gelembung?"
- **Mengapa cacat:**
  1. (TIDAK JELAS secara konsep) "Pb residu = garis gelembung pada T dan P" (`output_case02.md:116`) mengandaikan fasa uap hanya uap logam pada tekanan total 2 Pa. Di tungku vakum dengan kondensor dingin, Pb terus menguap selama tekanan parsialnya di atas tekanan parsial Pb di ruang, berapa pun tekanan total. Titik akhir ditentukan kinetika (laju Langmuir, luas, waktu). Koreksi "ΔT" menambal masalah kinetika dengan besaran suhu.
  2. (SALAH label) kecocokan gamma dengan Tabel 6 Gao adalah reproduksi sumber parameter, bukan validasi; lampiran mengakuinya (`output_case02.md:374`), naskah utama tidak.
  3. Model meleset 40-175 K dari data eksperimen Gao sendiri (`output_case02.md:127`).
  4. Parameter B diganti dari nilai tercetak (0,5198/1,2204 menjadi 0,4974/1,1679) dan Vm, Z dianggap tetap terhadap suhu (`mivm_pbsn.py:10-22`); naskah tidak menyebut modifikasi ini.
  5. Satu-satunya uji independen yang kuat (Metallo, Pb 1,0055% terukur vs 0,65% model) tidak dipakai; yang dicantumkan hanya "dalam rentang 0,6-10%".
- **Status bukti:** butir 2-4 TERVERIFIKASI dari file tim; butir 1 PENALARAN SAYA; butir 5 TERVERIFIKASI dari paten.
- **Jawaban/perbaikan:** sajikan MIVM sebagai batas termodinamika, validasi dengan Tabel 5 Metallo, sebut modifikasi parameter di lampiran C, tambah estimasi laju Langmuir untuk waktu tinggal.
- **Usaha:** sedang.

### M-13 | SEDANG | "Neraca tertutup" tertutup karena definisi; komposisi produk akhir tidak dihitung
- **Klaim:** "Neraca massa per unsur ditutup untuk seluruh rute" (`content.py:65`); Tabel 1 baris S3 ">=99,9*" dengan catatan "*target" (`content.py:82-83`).
- **Pertanyaan juri:** "Berapa Fe, Al, Zn, Sb, Bi, As di katoda Anda? Rumusan 3 meminta kadar produk akhir dibandingkan spesifikasi LME."
- **Mengapa cacat (TIDAK DIDUKUNG / TIDAK LENGKAP):** (1) Tiap aliran sisa dihitung sebagai selisih (`case02_model.py:161,171,179,183`), jadi masuk = keluar selalu benar dan tidak menguji apa pun. (2) Reagen, oksigen dalam dross, dan sulfat tidak dihitung (`output_case02.md:89`); slime 111 kg memuat "Pb 29 kg" padahal sebagai PbSO4 42 kg. (3) Pengotor katoda tidak dimodelkan; "100%" disebut artefak. Brief memberi batas Fe 0,010%, Al 0,0010%, Zn 0,0010%; naskah hanya membandingkan Pb dan Cu. (4) Crude tin "98,6% Sn" mengandaikan Al, Fe, Ni, Zn, Sb, Bi, As, Ag nol setelah S1. Di contoh Metallo, Sb 0,80% di umpan menjadi 2,37% di produk bawah (Sb sebagian besar ikut timah). (5) Naskah utama tidak menunjukkan di tahap mana Zn, Ni, Ca keluar. (6) Tabel 1 memberi recovery kumulatif; brief meminta per tahap (S0 99,1%; S1 88,5%; S2 99,3%; S3 97,5%).
- **Status bukti:** TERVERIFIKASI dari file tim, brief, dan paten.
- **Jawaban/perbaikan:** satu tabel partisi unsur x tahap (Zn, Ni, Fe, Ca, Sb, Bi, As, Ag) dengan koefisien bersumber dan kolom katoda vs batas LME; tampilkan recovery per tahap dan kumulatif.
- **Usaha:** sedang.

### M-14 | SEDANG | Kimia Cu di S0-S1 tidak konsisten antar bagian
- **Klaim:** "dapat mengunci hingga 12% Sn umpan" (`content.py:39`); `s1_cu_ke_cu6sn5` 0,8 "sisanya ke Cu2S" (`output_case02.md:34`) vs "Tanpa kredit langkah sulfur" (`output_case02.md:35`); S0 membuang 15% Cu (`output_case02.md:30`).
- **Pertanyaan juri:** "Stoikiometri Cu6Sn5 untuk 343 kg Cu memberi 534 kg Sn, 16,4% umpan. Dari mana 12%?"
- **Mengapa cacat (SALAH batas atas; TIDAK KONSISTEN):** (1) 0,0457 x 1,557 / 0,4339 = 16,4%; angka 12% sudah memuat asumsi 15% keluar di S0 dan 20% ke Cu2S, jadi bukan "hingga". (2) Model mengambil kredit 20% Cu ke Cu2S untuk penguncian Sn, tetapi menyatakan tanpa kredit sulfur untuk Cu sisa. (3) CALPHAD tim: pada 350 °C fasa setimbang Cu3Sn dan 82% Cu sudah padat (291 -> 54 kg larut). S0 pada 250-350 °C seharusnya sudah berhadapan dengan sebagian besar Cu sebagai padatan, bukan 15%. Cu3Sn hanya mengunci 0,62 kg Sn per kg Cu (vs 1,56): mengangkat dross pada >=350 °C lalu menghabisi sisa Cu dengan sulfur dapat memangkas kehilangan Sn S1 lebih dari separuh. Peluang ini tidak dilihat.
- **Status bukti:** TERVERIFIKASI dari file tim dan hitungan stoikiometri.
- **Jawaban/perbaikan:** tulis 16% sebagai batas atas; samakan perlakuan sulfur; bahas pilihan suhu skim.
- **Usaha:** kecil-sedang.

### M-15 | SEDANG | Alternatif rute tidak dibandingkan
- **Klaim:** "Distilasi vakum dipilih karena menurunkan Pb dari 51% ke ~1% dalam satu langkah tanpa reagen, berlangsung tertutup, dan sudah dipakai industri" (`content.py:58-60`).
- **Pertanyaan juri:** "Rute apa saja yang Anda tolak, dan dengan angka apa?"
- **Mengapa cacat (TIDAK DIDUKUNG):** tidak ada pembanding di naskah maupun lampiran. Yang seharusnya disebut:
  1. Kristalisasi/liquation eutektik: umpan 52Sn-48Pb berada di sisi kaya-Pb eutektik (61,9% Sn), jadi crystallizer tidak bisa menghasilkan timah dari umpan ini; aturan tuas memberi ~77% massa sebagai cairan eutektik (komposisi solder Sn62) dan ~23% padatan kaya Pb. Ini jawaban langsung "mengapa bukan crystallizer" dan sekaligus opsi produk solder.
  2. Elektrolisis solder langsung (fluosilikat, persis sumber [8]) menjadi solder murni, atau menaikkan L1 ke Sn60Pb40 dengan menambah Sn.
  3. Distilasi vakum tahap kedua: paten CN mencapai Pb 0,028-0,035% (< batas LME 0,050%). Kalimat lampiran "spesifikasi LME butuh S3, bukan distilasi" (`output_case02.md:125`) tidak benar untuk Pb; S3 dibutuhkan untuk Cu, Ag, Sb.
  4. Penghilangan Pb sisa 1% dengan SnCl2/klorinasi atau crystallizer (sisi kaya-Sn, tempat alat itu bekerja) sebagai pengganti S3.
  5. Oksidasi selektif/Harris cukup ditolak satu kalimat (arah terbalik, merusak Sn).
- **Status bukti:** butir 3 TERVERIFIKASI (paten CN101570827B); sisanya PENALARAN SAYA dari diagram fasa Sn-Pb (eutektik 61,9% Sn pada 183 °C; kelarutan Sn di Pb padat ~19%).
- **Jawaban/perbaikan:** tabel 5 baris (rute, prinsip, batas umpan, alasan tolak/terima) di lampiran dan satu kalimat di 2.1. Kriteria matriks menghargai "metode lama yang lebih efektif", jadi pembanding ini bernilai poin.
- **Usaha:** kecil-sedang.

### M-16 | SEDANG | Bahaya hidrogen dan arsin/stibin tidak ada di K3
- **Klaim:** S1 memakai NaOH dan sulfur (`content.py:56`); Lampiran K baris S1 hanya menyebut SO2/H2S dan NaOH kaustik (`EA/lampiran/Lampiran_K_K3_lingkungan.md:35`).
- **Pertanyaan juri:** "Paten yang Anda sitasi menyebut NaOH pada solder ber-Zn melepas hidrogen dan itu bahaya ledakan. Di mana itu di analisis K3 Anda? Dan skim Anda berisi 700 kg Al per bulan dengan As dan Sb yang belum diuji."
- **Mengapa cacat (TIDAK LENGKAP):** US 11.839.938 menyatakan penambahan NaOH ke solder ber-Zn menghasilkan gas hidrogen (bahaya ledakan; sulfur dinyalakan di atas bak untuk membakarnya) dan menyebut arsin serta stibin sebagai "very toxic gasses". Umpan REMIND juga membawa Al logam, yang dengan NaOH melepas H2, dan Al mengikat As/Sb sebagai AlAs/AlSb yang melepas arsin/stibin bila dross basah. Tidak satu pun ada di lampiran K.
- **Status bukti:** H2 dari NaOH dan penyebutan arsin/stibin TERVERIFIKASI dari paten; jalur AlAs/AlSb PENALARAN SAYA (praktik kilang timah, tidak dicek ke URL).
- **Jawaban/perbaikan:** tambah baris bahaya H2 dan arsin/stibin: dross dan skim disimpan kering dan tertutup, larangan air, ventilasi, detektor AsH3, assay As/Sb sebelum S1.
- **Usaha:** kecil.

### M-17 | KECIL | Produk L3 berhenti di katoda; "pasar LME" butuh lebih dari kadar
- **Klaim:** "L3 katoda >=99,9% Sn sesuai BS EN 610" (`content.py:48`); "hanya L3 yang menyasar pasar itu" (`content.py:90`).
- **Mengapa cacat (TIDAK LENGKAP):** deposit katoda timah harus dilebur dan dicetak menjadi ingot (ada susut dan dross); tahap itu tidak ada di rute atau neraca. Penyerahan ke LME mensyaratkan merek terdaftar, jadi yang dicapai hanya kesetaraan kimia.
- **Status bukti:** PENALARAN SAYA. **Perbaikan:** tulis "setara kimia BS EN 610" dan tambah langkah lebur-cetak. **Usaha:** kecil.

### M-18 | KECIL | Nilai Cu diabaikan padahal brief memberi harga Cu
- **Klaim:** "Sn menyumbang 96% nilai logamnya" (`content.py:18-19`).
- **Mengapa cacat (TIDAK LENGKAP):** 343 kg Cu/bulan x US$12.035/t = US$49,5 ribu/tahun, setara pendapatan Pb (US$64 ribu/tahun pada 100% LME). Dengan Cu, porsi Sn 93%. Dross Cu6Sn5 hanya dikreditkan untuk Sn.
- **Status bukti:** TERVERIFIKASI (hitungan dari angka brief). **Perbaikan:** tulis "96% nilai Sn+Pb" dan sebut kredit Cu dross. **Usaha:** kecil.

### M-19 | KECIL | Validasi CALPHAD menguji database terhadap dirinya sendiri; terner Cu-Pb-Sn hanya ekstrapolasi
- **Klaim:** "divalidasi pada eutektik Sn-0,9Cu (0,89% Cu pada 227 °C)" (`content.py:66-67`).
- **Mengapa cacat (TIDAK DIDUKUNG sebagai validasi):** titik eutektik biner adalah data penyusun database. Halaman NIST untuk Cu-Pb-Sn menulis status: "Extrapolated from binary thermodynamic descriptions", jadi kelarutan Cu di lelehan ber-Pb tidak pernah dicocokkan dengan data terner. "0,16%" punya presisi semu; satu petunjuk industri menyebut Cu di bak 63/37 jenuh di ~0,45% (suhu tidak disebut). Pembanding yang relevan justru ada di paten tim: Cu 0,6% setelah pendinginan ke 334 °C (CALPHAD tim 0,55-0,86% pada 325-350 °C, cocok).
- **Sumber:** https://www.metallurgy.nist.gov/phase/solder/cupbsn.html
- **Status bukti:** status ekstrapolasi TERVERIFIKASI; angka 0,45% hanya cuplikan (lemah).
- **Perbaikan:** ganti titik validasi dengan data paten 334 °C dan tulis bahwa terner diekstrapolasi. **Usaha:** kecil.

### M-20 | KECIL | Pembanding energi S2 tidak setara
- **Klaim:** "906 kWh/t paduan ... sebanding dengan rentang paten 792-850 kWh/t" (`content.py:92-93`).
- **Mengapa cacat:** angka paten untuk dua tungku berurutan, umpan Pb 65-67% + Sb, 0,1-0,5 Pa, kontinu; angka tim satu tahap, Pb 51%, 2 Pa, dengan 52% energinya start-up kampanye. 906 juga di luar 792-850. Kesesuaiannya kebetulan.
- **Status bukti:** TERVERIFIKASI (paten). **Perbaikan:** tulis "seorde". **Usaha:** kecil.

### M-21 | KECIL | Tungku kontinu 6 t/hari dijalankan 3,2% waktu
- **Klaim:** "Tungku terkecil berkapasitas 6 t/hari, jadi S2 dijalankan per kampanye" (`content.py:68-69`).
- **Pertanyaan juri:** "Tungku kontinu dengan waktu tinggal 15-20 menit Anda nyalakan dari dingin tiga kali sebulan selama 8 jam. Pernah ada yang mengoperasikannya begitu?"
- **Mengapa cacat (TIDAK DIDUKUNG):** "terkecil" berasal dari satu listing vendor; tungku batch ratusan kg tidak dibahas. Siklus termal grafit, waktu pemvakuman, dan mutu produk selama transien tidak dihitung. Paten Metallo menekankan operasi kontinu tiga tahun tanpa henti sebagai keunggulan, kebalikan dari pola kampanye.
- **Status bukti:** PENALARAN SAYA. **Usaha:** kecil (satu kalimat batasan).

### M-22 | KECIL | Emisi terhindar memakai garis dasar yang berbeda dari ekonomi (di tepi wilayah saya)
- **Klaim:** "karena Sn sekunder menggantikan Sn primer, emisi bersih yang terhindar ~73 t CO2e/tahun" (`content.py:94-95`).
- **Mengapa cacat (TIDAK KONSISTEN):** ekonomi dihitung inkremental terhadap L0, tetapi pada L0 solder juga dijual ke pembeli yang memulihkan Sn-nya. Sn sekunder itu sudah menggantikan Sn primer tanpa proyek ini; tambahan emisi terhindar terhadap L0 mendekati nol atau negatif (proyek menambah 66 t CO2/tahun).
- **Status bukti:** PENALARAN SAYA. **Perbaikan:** nyatakan garis dasar emisi atau hapus klaim "terhindar". **Usaha:** kecil.

---

## Sudah diperiksa, kokoh
- Stoikiometri Cu6Sn5: 5x118,71/(6x63,546) = 1,557 kg Sn/kg Cu.
- Rasio tekanan uap Pb/Sn ~2.000 pada 1.244 °C: benar dengan persamaan yang dipakai (Pb ~2,9 kPa, Sn ~1,4 Pa) dan cocok dengan tabel buku pegangan. Pada ~990 °C rasionya ~13.000; sebut suhu acuannya.
- MIVM tanpa koreksi: 0,65% Pb pada 982 °C dan 1,2 Pa, terhadap 1,0055% terukur di Tabel 5 paten Metallo. Ini kecocokan yang baik dan sebaiknya dijadikan validasi utama.
- Konversi CALPHAD: x_Cu 0,00383 = 0,16% massa pada 250 °C; biner 0,0165 = 0,89% massa pada 227 °C.
- Kelarutan Cu CALPHAD 0,55-0,86% pada 325-350 °C cocok dengan contoh paten Metallo (0,6% setelah pendinginan ke 334 °C).
- Batas Ni, Fe, Zn, Al <=0,1% dan alasan intermetalik menyumbat: sesuai klaim 1 paten Metallo (hanya Cu yang salah kutip).
- Urutan pendinginan -> NaOH (Zn) -> sulfur (Cu) sebelum distilasi: sesuai praktik di paten Metallo.
- Angka paten CN101570827B yang dikutip lampiran (0,61-0,85% Sn tahap 1; Pb 2,94-3,3% dan 0,028-0,035%; 792 dan 850 kWh/t; 20 t; 15-20 menit; direct yield tahap 1 98,8-99,6%): cocok dengan teks paten. Yang cacat cara pakainya.
- Catatan lampiran bahwa 98,67% di abstrak Pu 2018 adalah kadar, bukan recovery: benar.
- Ag tinggal di produk bawah distilasi pada ~980 °C: didukung Tabel 4-5 paten Metallo.
- Asumsi konservatif Sb tidak tersisih di S2: didukung (Sb 0,80% -> 2,37% di produk bawah Metallo).
- Angka flux brief (+26,1%, +28,3%, -52,8%, -24,7%; Sn/Pb 1,10 -> 1,08) dan batas LME yang dikutip: cocok dengan brief.
- Sn 96,1% nilai Sn+Pb pada komposisi Y2 flux: benar.
- Energi teoretis S2 ~173 kWh/t pada 1.244 °C (sensibel ~47 + penguapan Pb ~123): cocok dengan hitung ulang saya.
- Muatan Sn2+ 451,6 Ah/kg dan 158 kWh/t pada 0,35 V: benar.
- Liquidus 52Sn-48Pb ~215 °C: wajar terhadap diagram fasa Sn-Pb.
- Kondensat Pb 97,5% dari Pb umpan: benar secara aritmetika model (tetapi bergantung M-04).

## Tidak sempat atau tidak bisa diperiksa
- Makalah Gao 2018, Kong 2012, Tao 2000 tidak saya buka; parameter gamma saya ambil dari komentar kode tim.
- Dokumen LME/BS EN 610 tidak saya buka; batas dicocokkan dengan brief saja.
- Praktik elektrorefining timah sulfat (batas Pb anoda, pasivasi PbSO4, kadar Pb katoda): tidak saya cari sumbernya; ini lubang yang sama dengan M-09.
- Kelarutan Al di Sn-Pb pada 250-350 °C dan Cu di solder Sn-Pb: tidak dapat angka primer.
- Render PDF lampiran A-L tidak saya baca halaman per halaman (hanya hal. 2); saya membaca sumbernya (`output_case02.md`, Lampiran K).
- Sumber "cuplikan" tim (uji industri 2013, GB50919, listing CHMM) tidak saya telusuri.
- Model ekonomi, Monte Carlo, dan regulasi K3: di luar wilayah saya.

---

## Skor (0-100)
- **Ketepatan teknis & logika engineering (20%): 57.** Urutan rute S0-S3 masuk akal dan sejalan praktik paten Metallo, tetapi kondisi operasi inti S2 berdiri di atas koreksi yang dibantah sumber sendiri, dan mekanisme pemisahan S3 dijelaskan dengan prinsip yang salah. Neraca S1 mengabaikan lelehan terbawa dan intermetalik Fe/Ni sehingga recovery 87% kemungkinan terlalu tinggi beberapa sampai sepuluh poin.
- **Identifikasi masalah & relevansi (15%): 62.** Pembingkaian nilai Sn dan pertanyaan "sampai kemurnian berapa" tepat sasaran, tetapi jawaban rumusan 1 hanya memakai separuh data Gambar 1b dan melewatkan pergeseran Sn/Pb antara V1 dan Y2. Tafsir Al dan Cu ditulis lebih yakin daripada yang didukung satu sampel.
- **Data, referensi & asumsi, bagian teknis (10%): 55.** Tabel asumsi lengkap dan jujur tentang status tiap angka, itu kekuatan nyata. Namun satu sitasi berlawanan dengan kalimatnya (M-09), satu batas paten salah kutip (M-03), dan satu pembanding dipilih pada suhu yang menguntungkan (M-02).

## Tiga pertanyaan paling mematikan
1. "Sumber [8] Anda memakai asam fluosilikat dan melaporkan 75% Pb ikut terdeposit di katoda, dan E0 Sn serta Pb hanya berbeda 10 mV. Tunjukkan sumber dan mekanisme yang membuat katoda sel sulfat Anda <=0,050% Pb."
2. "Paten Metallo yang Anda sitasi mencapai Pb 1,0% pada 982 °C dan 1,2 Pa dengan Sn 0,10% di kondensat. Paten Tiongkok yang Anda pakai untuk koreksi mengolah paduan ber-Sb 6-13% dan masih 3% Pb pada 1.150 °C. Mengapa Anda menambah 255 K, dan tungku jenis mana yang Anda beli?"
3. "Pada 250 °C Anda punya sekitar 740 kg kristal Cu6Sn5 berapat massa 8,28 di dalam lelehan 8,4 g/cm3. Bagaimana Anda memisahkannya, mengapa dross Anda hanya membawa 18 kg Pb, dan berapa Sn yang terkunci di FeSn2 dan Ni3Sn4?"
