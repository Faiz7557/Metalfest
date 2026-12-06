# Audit Juri 2: Tekno-Ekonomi (Case 02, EA "Distilasi Vakum Bertahap...")

Peran: juri analis kelayakan proyek logam. Wilayah: Kelayakan & implementasi sisi ekonomi (15%), Data, referensi & asumsi sisi ekonomi (10%), Koherensi argumentasi (5%).

Cara kerja: kode `model/case02_model.py` dibaca penuh (1.016 baris), `paper/script/content.py` dibaca penuh, `model/output_case02.md` dibaca penuh, catatan riset harga dan CAPEX dibaca, halaman 3 dan 4 PDF dilihat. Semua eksperimen dijalankan pada SALINAN model di scratchpad (`...\scratchpad\juri2\x1.py` dan `x2.py`), bukan di folder asli. Tidak ada file project yang diubah selain file ini.

Singkatan status bukti: **TV** = TERVERIFIKASI (hitungan ulang atau baris kode), **PS** = PENALARAN SAYA, **TBD** = TIDAK BISA DICEK.

Tidak ada temuan tingkat FATAL (tidak ada yang berpotensi diskualifikasi, dan tidak ada kesalahan rumus arus kas). Yang ada: dua jawaban berangka utama EA (level terbaik L2 dan titik silang 17,6 t) ternyata berdiri di atas asumsi yang tidak diuji oleh analisis ketidakpastian EA sendiri.

---

## Ringkasan 12 temuan terberat

| ID | Tingkat | Inti | Bukti |
|---|---|---|---|
| E-01 | BESAR | Titik silang skala 17,6 t dihitung dengan CAPEX dan OPEX tetap yang tidak bergantung skala | TV |
| E-02 | BESAR | L2 > L1 hanya bertahan bila selisih payable 85/93 tepat; bergeser 2,4 poin sudah berbalik; Monte Carlo tidak menguji ini | TV |
| E-03 | BESAR | p0 (Sobol 0,86) tanpa sitasi di EA, bersumber cuplikan pencarian; batas atas sebaran 0,77 hampir sama dengan ambang 0,765 | TV |
| E-04 | BESAR | Tidak ada fungsi harga terhadap kemurnian; Pb crude 0,5% atau 3% memberi NPV sama | TV |
| E-05 | BESAR | Butir wajib brief hilang di 4 halaman: biaya per kg Sn, OPEX tetap/variabel, titik impas skala dan harga | TV |
| E-06 | SEDANG | "Layak sampai L2" mencampur layak dengan optimum; L3 juga layak (IRR 47%); analisis inkremental tidak ditampilkan | TV |
| E-07 | SEDANG | Rentang harga Sn 36-49 rb untuk proyek 10 tahun; di bawah US$27,1 rb/t L1 mengalahkan L2 | TV (titik balik), TBD (riwayat harga) |
| E-08 | SEDANG | CAPEX: satu listing Alibaba dari cuplikan x 2,5; L1 dan L3 murni asumsi; batas pengali 1,6 berhenti tepat sebelum titik balik 1,67 | TV |
| E-10 | SEDANG | DCF tanpa masa bangun dan ramp-up, bertentangan dengan peta jalan EA sendiri (L2 penuh baru bulan ke-9) | TV |
| E-13 | SEDANG | "EVPPI tertinggi di Ag" dan "EVPI = plafon biaya validasi" adalah artefak bentuk prior | TV |
| E-14 | SEDANG | "99% layak" berasal dari input saling bebas; gabungan kondisi buruk yang wajar membuat semua level negatif | TV |
| E-16 | SEDANG | Asumsi recovery diam-diam menguntungkan: Cu ke Cu6Sn5 80% bertentangan dengan CALPHAD sendiri; dross tanpa logam terbawa | TV + PS |

---

## Temuan lengkap

### E-01. Titik silang skala dihitung dengan CAPEX dan OPEX tetap yang beku terhadap skala
- **Tingkat:** BESAR (meruntuhkan separuh jawaban rumusan masalah 4: "pada skala berapa kesimpulan berubah").
- **Jenis:** SALAH secara metode, dan TIDAK JELAS (tidak diungkap di EA maupun Lampiran).
- **Klaim yang diserang:** "L3 melampaui L2 pada 17,6 t solder/bulan atau ~700 t board/bulan" (`paper/script/content.py:121`); abstrak `content.py:24-25`; kesimpulan `content.py:135`; Gambar 3 (sumbu skala sampai 200 t) dan Gambar 4a; "L3 pada 97% di 30 t" (`content.py:122`).
- **Pertanyaan juri:** "Pada 30 t solder/bulan rumah sel Anda memproduksi katoda empat kali lipat. Mengapa CAPEX L3 tetap US$620 ribu dan operatornya tetap 9 orang?"
- **Mengapa cacat:** `model/case02_model.py:322` `capex = L["capex"] * p["m_capex"]` tidak memuat `solder_t_bulan`. `opex_tetap()` (`:275-280`) juga tidak. Hanya `var` dan listrik yang ikut skala (`:326`). Hasil model asli: pada 30 t CAPEX L3 US$620.000 untuk 133 t katoda/tahun; pada 150 t tetap US$620.000 dan 9 operator untuk 663 t katoda/tahun, NPV US$47,8 juta. Luas katoda, rectifier, tangki, pencetak anoda, dan kettle S0-S1 sebanding dengan tonase (catatan riset tim sendiri: 0,42-0,63 m2 katoda per t Sn/tahun, `research_notes/.../capex_opex_peralatan.md:70`). Yang sah beku hanya tungku S2 (6 t/hari, jenuh di ~235 t).
  Uji ulang saya (S2 tetap, hanya inkremen S3 diskalakan dari basis 7,5 t):

  | Aturan skala inkremen S3 | Titik silang L2-L3 |
  |---|---|
  | Model EA (eksponen 0) | 17,6 t |
  | CAPEX S3 ^0,6, kru tetap | 36,2 t |
  | CAPEX S3 ^0,6, kru ^0,25 | 38,2 t |
  | CAPEX S3 ^0,8, kru ^0,25 | 106,7 t |
  | CAPEX S3 linear, kru ^0,5 | tidak pernah (sampai 500 t) |
  | ^0,6 dan Ag = 0 | 119,9 t |

  Monte Carlo 30 t dengan CAPEX kettle dan S3 ^0,6 serta payable per level bebas: L3 terbaik 68%, bukan 97%.
- **Status bukti:** TV (baris kode dan eksekusi ulang).
- **Jawaban/perbaikan yang memuaskan:** jadikan CAPEX fungsi skala per tahap (S0-S1 dan S3 dengan aturan six-tenths di atas basis, S2 bertangga per unit tungku), kru S3 ikut tonase, lalu hitung ulang titik silang, Gambar 3, Gambar 4a, tabel Ag minimum per skala, dan G2 di Lampiran L. Bila tidak sempat: nyatakan terang "CAPEX dianggap tetap sampai X t" dan laporkan titik silang sebagai rentang 18-40 t.
- **Usaha:** sedang (beberapa baris di `tea()`, regenerasi angka dan 3 gambar).

### E-02. Keunggulan L2 atas L1 bergantung pada selisih payable yang diasumsikan, dan Monte Carlo tidak mengujinya
- **Tingkat:** BESAR (menyentuh tesis utama "layak sampai crude tin L2").
- **Jenis:** TIDAK DIDUKUNG, dan tafsir berlebihan.
- **Klaim:** "L2 memberi NPV tertinggi" (`content.py:112`); "L2 terbaik pada 81% iterasi Monte Carlo di 7,5 t" (`content.py:122`); payable 85/93/98% (`case02_model.py:116-121`, sumber: "inferensi tangga harga SMM", `:123`).
- **Pertanyaan juri:** "Selisih NPV L2 dan L1 hanya US$149 ribu. Berapa poin payable L1 boleh naik sebelum L1 menang, dan dari penawaran pembeli mana angka 85% dan 93% itu?"
- **Mengapa cacat:**
  1. Titik balik (hitung ulang): L1 mengalahkan L2 bila payable Sn L1 >= **87,4%** (base 85%) atau payable Sn L2 <= **90,6%** (base 93%). L3 mengalahkan L2 bila payable L2 <= 88,4%. Jadi keputusan bertumpu pada 2,4 poin dari angka yang tidak punya kuotasi. Catatan riset tim menulis rentang L1 0,70-0,85 dan L2 0,90-0,95 (`reports/Data nyata pemurnian solder REMIND.md:12,14`), rentang L2 itu sendiri melewati titik balik 90,6%.
  2. Paduan L1 49Sn-51Pb dengan Cu 0,16% mendekati komposisi solder Sn50Pb50 komersial. Pabrik solder bisa membayarnya lebih dari 85% nilai Sn (PS). EA tidak membahas ini.
  3. `d_pay` menggeser payable semua level bersama-sama (`:93`, `:315`, `:396`). Ketidakpastian SELISIH antar level sama dengan nol menurut konstruksi. Bila tiga payable digeser saling bebas dengan marginal yang sama (segitiga -5/0/+3 poin) dan pengali CAPEX per tahap juga bebas: L2 terbaik **62%**, L1 **19%**, L3 18% (model EA: 81/2/16).
  4. Titik balik lain yang sempit: tambahan OPEX tetap khusus S2 sebesar US$33,7 ribu/tahun (setara 2 operator plus suku cadang grafit) sudah membuat L1 menang.
  5. Inkremental L1 ke L2: investasi tambahan US$212 ribu, arus kas tambahan US$62 ribu/tahun, IRR inkremental 27%, NPV inkremental US$149 ribu. Layak, tetapi tipis untuk tahap berisiko teknis paling tinggi (vakum 1.244 °C, uap Pb).
- **Status bukti:** TV (butir 1, 3, 4, 5); PS (butir 2).
- **Perbaikan:** sampel payable per level secara bebas (atau berkorelasi sebagian) di Monte Carlo; tampilkan titik balik payable di EA ("L2 unggul selama diskon crude tin < 9,4% dan paduan L1 < 87,4%"); minta kuotasi tertulis untuk paduan L1 dan crude tin sebagai gerbang G1 (sekarang G1 hanya soal skala).
- **Usaha:** sedang.

### E-03. p0, parameter paling menentukan, tanpa sitasi dan dengan sebaran yang dipotong tepat di ambang
- **Tingkat:** BESAR.
- **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "L0: solder dijual pada payable p0 = 55%" (`content.py:47`, tanpa sitasi); "Bila payable solder kasar saat ini sudah di atas 76,5%, tidak ada level yang layak" (`content.py:25-26`); Peluang NPV > 0: 98-99%, L0 terbaik 1% (`output_case02.md:307-311`); EVPPI p0 = 0 (`output_case02.md:327`).
- **Pertanyaan juri:** "Angka 55% itu dari mana? Dan mengapa sebaran p0 Anda berhenti di 77%, persis di ambang impas 76,5%?"
- **Mengapa cacat:**
  1. Di 4 halaman EA angka 55% tidak punya rujukan; daftar pustaka tidak memuat satu pun sumber harga skrap. Lampiran A menulis "dealer Tiongkok/India 41-77%".
  2. Sumber aslinya (`research_notes/.../harga_payable_pasar.md:11,22-26`) adalah cuplikan hasil pencarian dari halaman promosi pedagang yang gagal dibuka, untuk dross 62-85% Sn, tanpa tanggal acuan harga ingot. Catatan itu sendiri menulis "wajib diverifikasi ulang sebelum dikutip".
  3. `SEBARAN["p0"] = (0.40, 0.55, 0.77)` (`case02_model.py:394`). Batas atas 0,77 hampir sama dengan ambang 0,765, sehingga "1% tidak layak" adalah hasil pemotongan. Uji ulang: batas atas 0,85 memberi L0 terbaik **7,4%**, P(NPV L2 > 0) 92%; batas atas 0,90 memberi L0 **12,3%**, P(NPV L2 > 0) 87%, dan EVPPI p0 naik dari 0 ke **US$42,6 ribu** (lebih besar dari EVPPI Ag).
  4. Uji kewajaran pasar (PS): menurut model, pembeli solder kasar membayar US$877 ribu/tahun, mengolahnya dengan kettle seharga US$120 ribu dan OPEX US$73 ribu/tahun, lalu menjual US$1,30 juta. IRR 142% dan payback 0,7 tahun untuk operasi yang di Tangerang dikerjakan pengolah informal dengan wajan. Margin sebesar itu tidak bertahan di pasar yang bersaing, jadi salah satu dari p0 = 55% atau payable L1 = 85% kemungkinan terlalu jauh. Brief hanya berkata "potongan besar".
  5. p0 bukan besaran acak bagi REMIND; REMIND tahu angkanya. Sobol 0,86 terutama mengukur ketidaktahuan tim, bukan risiko proyek.
- **Status bukti:** TV (1, 2, 3); PS (4, 5).
- **Perbaikan:** beri sitasi atau nyatakan terang "p0 tidak diketahui, 55% asumsi kerja"; pindahkan ambang 76,5% ke depan sebagai hasil utama; perlebar sebaran sampai minimal 0,85; laporkan P(layak) sebagai fungsi p0, bukan satu angka 99%.
- **Usaha:** kecil.

### E-04. Model tidak punya hubungan harga terhadap kemurnian
- **Tingkat:** BESAR.
- **Jenis:** TIDAK DIDUKUNG (celah struktur).
- **Klaim:** "investasi layak sampai crude tin 98,6% Sn" (`content.py:134`); "MIVM memprediksi Pb 1%... Crude tin (Pb 1,0%; Cu 0,35%)" (`content.py:86-89`).
- **Pertanyaan juri:** "Brief bertanya sampai kemurnian berapa. Bila tungku Anda hanya mencapai 3% Pb seperti data paten satu tahap, berapa payable crude tin dan apakah L2 masih terbaik?"
- **Mengapa cacat:** payable adalah tiga konstanta per level (`case02_model.py:116-121`); `s2_pb_di_crude` hanya masuk neraca massa dan suhu. Tornado EA sendiri: Pb crude 3% lawan 0,5% memberi NPV 1,53 lawan 1,53, rentang 0,00 (`output_case02.md:367`). Laporan riset tim sudah menyebut ini "celah struktural yang perlu ditutup" (`reports/Data nyata pemurnian solder REMIND.md:54`) dan mencatat data industri satu tahap 2,9-3,3% Pb (`:26`). Digabung dengan E-02: turun 2,4 poin payable akibat Pb 3% sudah membalik keputusan ke L1. Jawaban "98,6% Sn" jadinya adalah label produk, bukan hasil optimasi kemurnian.
- **Status bukti:** TV.
- **Perbaikan:** tambah fungsi sederhana payable crude tin terhadap Pb (misal turun X poin per 1% Pb di atas 1%), atau sajikan tabel "NPV L2 bila crude tin 97% Sn dibayar 90%, 88%"; nyatakan batas ini di EA.
- **Usaha:** sedang.

### E-05. Butir wajib brief yang hilang atau lemah di 4 halaman isi
- **Tingkat:** BESAR (kehilangan poin yang mudah dicegah).
- **Jenis:** tidak ada / TIDAK JELAS.
- **Pertanyaan juri:** "Di halaman mana biaya per kg Sn dan pemisahan OPEX tetap dan variabel?"
- **Rincian (semua TV dari pembacaan `content.py` dan halaman 3-4 PDF):**
  1. **Biaya per kg Sn**: tidak ada di teks, tabel, atau gambar isi. Hanya di Lampiran F (OPEX/kg US$2,14/3,09/4,95; terlevelisasi 2,76/4,76/8,26). Definisinya juga perlu dibela: belum memuat biaya umpan (nilai solder pada p0 = US$25,8/kg Sn terjual untuk L2) dan belum dikurangi kredit Pb dan dross. Angka yang sebanding dengan harga jual adalah sekitar US$27/kg Sn untuk L2 terhadap harga terima 0,93 x 40,8 = US$38/kg (hitungan saya).
  2. **OPEX tetap/variabel**: brief memintanya eksplisit; EA hanya memberi total. Tidak ada tabel pemisahan bahkan di Lampiran. Hitung ulang: L2 tetap US$92,4 ribu (88%), variabel + listrik US$12,6 ribu (12%). L1 93% tetap, L3 88% tetap. Fakta "88% tetap" justru penting untuk argumen skala dan tidak dipakai.
  3. **Titik impas**: hanya ambang p0. Tidak ada skala impas (hitung ulang: NPV = 0 pada 1,7 t (L1), 2,35 t (L2), 3,7 t (L3) solder/bulan di p0 55%; 3,5 t untuk L2 di p0 65%) dan tidak ada harga Sn impas (US$6,5 rb/10,9 rb/18,1 rb per t untuk L1/L2/L3).
  4. **Sensitivitas harga**: hanya satu batang di Gambar 4c; tidak ada kalimat. Lihat E-07.
  5. **Pendapatan Sn dan Pb**: pendapatan Pb (US$44 ribu/tahun) hanya terbaca di Gambar 2c, tidak di teks atau Tabel 2.
  6. **Pembeli**: tidak ada nama atau jalur jual di 4 halaman (ada di Lampiran J). Pertanyaan pertama investor.
- **Perbaikan:** tambah tiga baris di Tabel 2 (OPEX tetap, OPEX variabel, biaya per kg Sn) dan satu kalimat titik impas skala dan harga. Ruang bisa diambil dari kalimat EVPPI.
- **Usaha:** kecil.

### E-06. "Layak sampai L2" mencampur layak dengan optimum
- **Tingkat:** SEDANG.
- **Jenis:** TIDAK JELAS.
- **Klaim:** "(3) Pada 7,5 t solder/bulan, investasi layak sampai crude tin 98,6% Sn (L2)" (`content.py:134`), sedangkan Tabel 2 menunjukkan L3 NPV US$1,25 juta, IRR 47%, payback 2,1 tahun.
- **Pertanyaan juri:** "L3 punya IRR 47% di atas WACC 12%. Atas dasar apa Anda menyebutnya tidak layak?"
- **Mengapa cacat:** dengan kriteria baku (NPV > 0, IRR > WACC) ketiga level layak. Yang benar: L3 tidak layak secara inkremental. Hitung ulang: L2 ke L3 butuh tambahan US$300 ribu untuk tambahan arus kas US$1,4 ribu/tahun, NPV inkremental **-US$284 ribu**, IRR inkremental tidak ada. L1 ke L2: +US$212 ribu untuk +US$62 ribu/tahun, IRR inkremental 27%. Angka-angka ini tidak ada di EA maupun Lampiran.
- **Status bukti:** TV.
- **Perbaikan:** tambah baris "NPV inkremental terhadap level sebelumnya" di Tabel 2 dan ubah kalimat kesimpulan menjadi "tambahan investasi layak sampai L2".
- **Usaha:** kecil.

### E-07. Rentang harga Sn sempit dan datar 10 tahun
- **Tingkat:** SEDANG.
- **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** `SEBARAN["harga_sn"] = (36000, 40825, 49000)` dengan sumber "SMM Nov 2026 43-48 rb; proyeksi Q1 2027 40-49 rb" (`case02_model.py:392`); "harga dan volume datar, tanpa eskalasi" (`output_case02.md:232`).
- **Pertanyaan juri:** "Anda memakai proyeksi satu kuartal untuk proyek 10 tahun. Pada harga Sn berapa rekomendasi L2 berubah?"
- **Mengapa cacat:** rentang -12%/+20% berasal dari proyeksi satu kuartal. Hitung ulang: di bawah **US$27,1 rb/t** L1 mengalahkan L2 (Sn 25 rb: L1 0,74; L2 0,72; L3 0,38 juta). Ambang p0 L2 turun ke 71,6% pada Sn 25 rb dan 68,4% pada 20 rb. Titik silang L2-L3 naik ke 24,6 t pada Sn 25 rb. Harga timah LME pernah berada jauh di bawah 36 rb dalam lima tahun terakhir (rata-rata 2023 sekitar US$26 rb/t menurut ingatan saya, TBD di sini tanpa akses data). Upah datar 10 tahun sementara UMK naik 6,31% (catatan tim) dan WACC 12% nominal: campuran riil dan nominal, dampaknya kecil karena gaji hanya ~US$37 ribu/tahun.
- **Status bukti:** TV (titik balik); TBD (riwayat harga).
- **Perbaikan:** rentang harga berbasis riwayat 5-10 tahun, laporkan harga Sn impas dan harga balik L1/L2 di EA.
- **Usaha:** kecil.

### E-08. Dasar CAPEX lemah dan batas sensitivitasnya berhenti tepat sebelum titik balik
- **Tingkat:** SEDANG.
- **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** CAPEX 120/320/620 US$ ribu (`content.py:103`, `case02_model.py:116-121`); "Pengali CAPEX 0,7-1,6... tidak mengubah level" (Lampiran L baris 90).
- **Pertanyaan juri:** "Berapa dari tiga angka CAPEX ini yang berasal dari penawaran vendor, dan apa isinya: bangunan, baghouse, izin, sambungan PLN, bea masuk, kontingensi?"
- **Mengapa cacat:**
  1. L1 dan L3 "asumsi tim" (`:127`). L2 = satu listing Alibaba US$50 ribu yang dibaca dari cuplikan pencarian, "belum diverifikasi penuh" (`capex_opex_peralatan.md:14`), dikali faktor 2,5 yang tidak bersumber (`:94`). Harga listing Alibaba sering harga pancingan. Tidak ada rincian per komponen, tidak ada kontingensi, biaya pemilik, perizinan, bangunan, atau commissioning. Catatan riset tim sendiri menyebut sambungan PLN TM dan bea masuk "belum tercakup".
  2. Hitung ulang: L1 mengalahkan L2 bila pengali CAPEX bersama >= **1,67** (batas tornado dan Monte Carlo: 1,6; pada 1,6 selisih L2-L1 tinggal US$15 ribu) atau bila inkremen S2 >= US$333 ribu (base 200 ribu). Pada pengali 2,0: L1 1,25; L2 1,17; L3 0,55. Estimasi kelas ini (tanpa penawaran, tanpa desain) lazim meleset +100%.
  3. Pengali CAPEX di Monte Carlo sama untuk semua level, padahal ketidakpastian L3 (seluruhnya asumsi) lebih besar dari L1.
- **Status bukti:** TV (angka); PS (akurasi kelas estimasi).
- **Perbaikan:** tabel rincian CAPEX per komponen dengan status sumber, kontingensi eksplisit, batas sensitivitas sampai x2, dan pernyataan titik balik 1,67.
- **Usaha:** sedang.

### E-09. Kredit dross Sn 40% menyumbang 21% NPV, tanpa dasar, dan salah label di Tabel 2
- **Tingkat:** SEDANG.
- **Jenis:** TIDAK DIDUKUNG; catatan tabel SALAH.
- **Klaim:** "dross ini dijual ke smelter dengan kredit 40% nilai Sn" (`content.py:85`); catatan Tabel 2 "ΔPendapatan: tambahan pendapatan Sn dan Pb terhadap L0" (`content.py:110`).
- **Pertanyaan juri:** "Smelter mana yang membayar Sn dalam dross Cu6Sn5 berisi Cu 36%, NaOH, dan sulfur? Bagi smelter tembaga, Sn adalah unsur penalti."
- **Mengapa cacat:** kredit = 370 kg x 12 x 0,40 x 40.825 = US$72,4 ribu/tahun di ketiga level, tidak di L0 (`case02_model.py:318`). Tanpa kredit: NPV L2 1,21 juta dan ambang p0 turun ke 72,0%; pada kredit 20%: 1,37 juta dan 74,3%. Sumber: "asumsi; batas bawah harga dealer dross 62-85% Sn" padahal itu dross oksida solder bersih, bukan intermetalik Cu-Sn. Tidak konsisten juga dengan logika p0: solder kasar yang jauh lebih mudah diolah dihargai 55%, dross kaya Cu 40%. ΔPendapatan L2 US$530 ribu = Sn 414 + Pb 44 + dross 72; untuk L3 termasuk Ag 20. Catatan tabel menyebut hanya "Sn dan Pb".
- **Status bukti:** TV (angka dan label); PS (pasar dross).
- **Perbaikan:** base kredit 0-20% atau jadikan skenario; perbaiki catatan Tabel 2.
- **Usaha:** kecil.

### E-10. DCF tanpa masa bangun dan ramp-up, bertentangan dengan peta jalan EA sendiri
- **Tingkat:** SEDANG.
- **Jenis:** SALAH (inkonsistensi internal).
- **Klaim:** NPV US$1,53 juta, payback 1,2 tahun (`content.py:23-24`); arus kas penuh US$336 ribu sejak tahun 1 (`output_case02.md:221`); peta jalan: L1 commissioning bulan 3-6, tungku S2 6-9, "operasi penuh mulai bulan ke-9" (`EA/lampiran/Lampiran_L_peta_jalan.md:17-19`).
- **Pertanyaan juri:** "Peta jalan Anda baru mengoperasikan L2 penuh pada bulan ke-9, tetapi tabel arus kas memberi ΔEBITDA penuh di tahun pertama. Yang mana yang benar?"
- **Mengapa cacat:** `cf = [-capex - wc] + [dcf ...] * 10` (`case02_model.py:336`). Dengan jadwal peta jalan (0-3 kosong, 3-9 L1 tanpa ramp-up, 9-12 L2) NPV turun sekitar **US$100 ribu**; bila tahun pertama hanya 50%, turun US$148 ribu. Payback 1,2 tahun dihitung dari saat operasi penuh, bukan dari keputusan investasi; dari bulan ke-0 menjadi sekitar 1,7-2 tahun. Waktu tunggu tungku 3 bulan adalah "asumsi tim" (Lampiran L baris 26).
- **Status bukti:** TV.
- **Perbaikan:** faktor produksi tahun 1 (misal 50-60%) di `tea()`, atau kalimat eksplisit bahwa payback dihitung sejak operasi penuh.
- **Usaha:** kecil.

### E-11. Modal kerja terlalu kecil dan sama untuk L2 dan L3
- **Tingkat:** SEDANG.
- **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "modal kerja 1 bulan pendapatan L0" (`output_case02.md:211`); modal kerja L2 = L3 = US$85.223 (`:208-209`).
- **Pertanyaan juri:** "Berapa hari logam tertahan di rumah sel dan berapa hari termin pembayaran pembeli industri, dibanding lapak yang bayar tunai?"
- **Mengapa cacat:** stok dinilai pada payable L0 (55%), bukan nilai produk, dan tidak ada piutang (`case02_model.py:331`). Elektrorefining menahan logam dalam anoda, katoda, elektrolit, dan anode scrap yang didaur; EA memberi L3 modal kerja yang sama dengan L2. Hitung ulang: 2 bulan pada nilai produk untuk L2 = US$235 ribu, NPV turun **US$101 ribu**. Bila L3 menahan tambahan 1 bulan stok, titik silang L2-L3 bergeser ke **22,9 t**; tambahan 2 bulan: 33,0 t.
- **Status bukti:** TV (hitungan); PS (lama tahan stok).
- **Perbaikan:** modal kerja per level (stok + piutang) dinilai pada nilai produk.
- **Usaha:** kecil.

### E-12. "17,6 t" adalah presisi semu
- **Tingkat:** SEDANG.
- **Jenis:** tafsir berlebihan.
- **Klaim:** abstrak "L3 baru unggul di atas 17,6 t solder/bulan" (`content.py:24-25`).
- **Pertanyaan juri:** "Berapa selang kepercayaan angka 17,6 itu menurut Monte Carlo Anda sendiri?"
- **Mengapa cacat:** angka itu bersyarat pada Ag 0,02% (tidak diukur; dasar: dua lot solder AS tahun 1976) dan Sn ke katoda 97,5% (asumsi). Hitung ulang: Ag 0 memberi 30,0 t; Sn ke katoda 96% memberi 30,5 t; keduanya bersama **108,8 t**; payable Ag 50% memberi 19,9 t. Di bawah sebaran tim sendiri (400 sampel) titik silang: P5 5,5; P10 6,4; **median 12,1**; P90 23,6; P95 28,6 t. Angka base 17,6 berada di sekitar kuartil atas sebaran itu karena rata-rata prior Ag (570 ppm) hampir 3 kali base (200 ppm). Ditambah E-01 (skala CAPEX) dan E-11, rentang jujur adalah "belasan sampai lebih dari 100 t".
- **Status bukti:** TV.
- **Perbaikan:** tulis "sekitar 18 t (P10-P90: 6-24 t pada CAPEX tetap)" dan sebut syarat Ag di kalimat yang sama.
- **Usaha:** kecil.

### E-13. "EVPPI tertinggi di Ag" dan "EVPI sebagai plafon biaya validasi" adalah artefak prior
- **Tingkat:** SEDANG.
- **Jenis:** tafsir berlebihan.
- **Klaim:** "EVPPI tertinggi ada pada kadar Ag umpan (US$12 ribu)... Assay ICP-OES Ag, Sb, Bi, dan As menjadi data pertama yang diambil" (`content.py:122-125`); "Nilai semua informasi (EVPI) paling tinggi US$18,9 rb... Biaya validasi Fase 0 tidak boleh melebihi angka ini" (`Lampiran_L_peta_jalan.md:80`).
- **Pertanyaan juri:** "Bila batas atas prior Ag Anda 0,05% dan bukan 0,15%, berapa EVPPI Ag? Dan mengapa due diligence untuk investasi US$320 ribu dibatasi US$19 ribu?"
- **Mengapa cacat:**
  1. Prior Ag segitiga (0; 0,02%; 0,15%) (`case02_model.py:405`): rata-rata 0,057% dan P(Ag > ambang 0,085%) = **21,7%** sudah ditetapkan oleh bentuk prior. Batas atas 0,15% adalah skenario ">5% solder SAC" yang menurut tim sendiri bertentangan dengan Sn/Pb 1,08. Uji ulang dengan prior (0; 0,02%; 0,05%): EVPPI Ag = **0**, L3 terbaik 0%, EVPI total US$1,7 ribu.
  2. EVPPI p0 = 0 hanya karena prior p0 dipotong di 0,77 (E-03); dengan batas 0,90 EVPPI p0 = US$42,6 ribu, lebih besar dari Ag.
  3. Parameter yang tidak disampel bebas (payable per level, CAPEX per level) otomatis ber-EVPPI nol. Bila disampel bebas: EVPI total naik ke **US$43 ribu**, EVPPI payable L1 US$4,8 ribu dan L2 US$6,8 ribu (Ag tetap tertinggi satuan, US$11,9 ribu, tetapi tidak lagi sendirian).
  4. EVPI hanya menilai pilihan level, bukan besar NPV atau keputusan pendanaan; memakainya sebagai plafon anggaran validasi tidak tepat.
- **Catatan jujur:** rumus EVPI/EVPPI di kode benar (`:456-463`), dan klaim "Ag menentukan L2 lawan L3" benar arahnya. Yang berlebihan adalah peringkat dan plafonnya.
- **Status bukti:** TV.
- **Perbaikan:** tulis "di bawah prior kami"; hapus kalimat plafon di Lampiran L; assay Ag dan kuotasi p0/payable dijadikan prioritas setara.
- **Usaha:** kecil.

### E-14. "99% layak" bertumpu pada input saling bebas; base case berada di sisi baik sebaran
- **Tingkat:** SEDANG.
- **Jenis:** tafsir berlebihan.
- **Klaim:** Peluang NPV > 0: L2 99% (`output_case02.md:308`); "Sebaran input: distribusi segitiga, saling bebas" (`:311`); NPV US$1,53 juta sebagai angka utama.
- **Pertanyaan juri:** "Berapa NPV bila tiga atau empat asumsi Anda meleset bersamaan ke arah yang sama, sesuatu yang biasa terjadi pada proyek pertama?"
- **Mengapa cacat:**
  1. Dua puluh input bebas membuat gabungan buruk hampir mustahil secara hitungan. Kasus tekanan saya, tiap butir di dalam atau dekat rentang tim: p0 0,65; Sn US$33 rb; kredit dross 0,2; CAPEX x1,5; OPEX tetap x1,3; payable -3 poin; Cu seluruhnya ke Cu6Sn5; logam terbawa dross 5%. Hasil: L1 **-0,12**, L2 **-0,21**, L3 **-0,74** juta; IRR L2 3%; ambang p0 L2 turun ke 61,4%. Hanya p0 0,65 dan Sn 33 rb: L2 tinggal 0,55 juta.
  2. Median Monte Carlo L2 US$1,25 juta dan rata-rata 1,23 juta, lebih rendah dari base 1,53 juta, karena banyak sebaran condong ke sisi buruk (rata-rata p0 0,573; pengali CAPEX 1,1; komposisi V1). Abstrak hanya melaporkan 1,53.
  3. Harga logam, payable, dan p0 di dunia nyata berkorelasi; CAPEX dan jadwal juga.
- **Status bukti:** TV.
- **Perbaikan:** laporkan P50 di samping base; tambah satu skenario buruk gabungan; sebut asumsi kebebasan sebagai keterbatasan.
- **Usaha:** kecil.

### E-15. Aturan gerbang G1 di Lampiran L memakai ambang skala 7,5 t pada skala di bawah 5 t
- **Tingkat:** SEDANG.
- **Jenis:** SALAH (logika).
- **Klaim:** G1 gagal (skala < 5 t/bulan): "Bertahan di L1 bila p0 < 74,4%. Bila tidak, tetap lanjut ke L2 dan mengisi kapasitas tungku lewat toll refining" (`Lampiran_L_peta_jalan.md:71`).
- **Pertanyaan juri:** "Pada 4 t solder/bulan dan p0 72%, aturan Anda menyuruh bertahan di L1. Berapa NPV L1 di titik itu?"
- **Mengapa cacat:** 74,4% dan 76,5% adalah ambang pada 7,5 t. Hitung ulang ambang p0: pada 5,0 t L1 71,6% dan L2 71,6%; pada 4,0 t L1 **69,4%**, L2 67,9%; pada 2,5 t L1 63,0%, L2 56,9%. Jadi pada 4 t dan p0 70-74% aturan itu menyuruh bertahan di level yang NPV-nya negatif. Cabang "lanjut ke L2 dan isi dengan toll refining" bertumpu pada pendapatan yang tidak dimodelkan dan izin pihak ketiga yang belum ada. Peta keputusan EA sendiri menunjukkan L0 pada (5 t; 75%) (`output_case02.md:298`).
- **Status bukti:** TV.
- **Perbaikan:** ganti dengan tabel ambang p0 per skala (2,5/4/5/7,5 t) dan hapus cabang toll refining atau tandai spekulatif.
- **Usaha:** kecil.

### E-16. Asumsi recovery yang diam-diam menguntungkan
- **Tingkat:** SEDANG.
- **Jenis:** SALAH (butir 1, inkonsistensi internal); TIDAK DIDUKUNG (butir 2).
- **Klaim:** recovery Sn 87,7/87,1/84,9% (`content.py:133`); `s1_cu_ke_cu6sn5 = 0,80` "sisanya ke Cu2S" (`case02_model.py:61`); dross S1 786 kg berisi Pb 18 kg (`output_case02.md:82`).
- **Pertanyaan juri:** "Menurut CALPHAD Anda, saat lelehan turun ke 250 °C berapa persen Cu sudah mengendap sebagai Cu6Sn5 sebelum sulfur ditambahkan? Dan bagaimana kristal Cu6Sn5 diangkat dari lelehan 50% Pb dengan hanya 2% Pb ikut?"
- **Mengapa cacat:**
  1. CALPHAD tim: Cu larut tersisa 10 kg dari 291 kg, jadi 281 kg (96,6%) sudah menjadi intermetalik sebelum langkah sulfur. Model hanya mengikat 80% dari 281 kg itu dengan Sn (`:169`). Dengan 100%: Sn terkunci di dross 457 kg/bulan (bukan 370), recovery L2 **84,4%**, NPV L2 1,43 juta (-US$100 ribu).
  2. Dross S1 model berkadar Pb 2,3%: artinya kristal intermetalik terangkat hampir kering. Logam terbawa hanya dimodelkan lewat "oksida 1%". Dross tembaga pada pemurnian Pb/Sn lazim membawa logam induk dalam porsi besar (PS). Dengan logam terbawa 5%: recovery L2 84,7%, NPV 1,44 juta, ambang 75,2%; 10%: 81,8%, 1,32 juta, ambang 73,6%.
  3. Keduanya menurunkan ketiga level hampir sama, jadi urutan level tidak berubah; yang berubah besar NPV dan ambang p0 (76,5% menjadi sekitar 72-74% bila digabung dengan E-09).
- **Status bukti:** TV (butir 1 dan angka); PS (kadar logam terbawa).
- **Perbaikan:** set fraksi Cu ke Cu6Sn5 konsisten dengan CALPHAD; tambah parameter logam terbawa dross dengan rentang 5-30% massa dross; uji lab drossing yang sudah direncanakan menjadi syarat G0.
- **Usaha:** kecil.

### E-17. Biaya listrik US$41/t tidak memuat start-up yang disebut di kalimat sebelumnya
- **Tingkat:** KECIL. **Jenis:** SALAH.
- **Klaim:** "Energi S2 efektif 906 kWh/t paduan, termasuk start-up kampanye... Biaya listrik ~US$41/t umpan" (`content.py:92-93`).
- **Bukti:** `case02_model.py:719` membagi `sum(en.values())` tanpa `kwh_mulai`. Dengan start-up 21.600 kWh/tahun: **US$51/t** (L2) atau **US$56/t** (L3). Klaim "kurang dari 1% nilai Sn" tetap benar. TV.
- **Perbaikan:** ganti angka. Usaha kecil.

### E-18. Rujukan gambar salah
- **Tingkat:** KECIL. **Jenis:** SALAH.
- **Klaim:** "indeks Sobol 0,86; Gambar 4c" (`content.py:114-115`). Gambar 4c adalah tornado (rentang US$ juta), bukan indeks Sobol; Sobol hanya ada di Lampiran I. TV (hal. 4 PDF).
- **Perbaikan:** rujuk Lampiran I atau tulis "rentang tornado US$2,64 juta; Gambar 4c". Usaha kecil.

### E-19. Utilisasi 3,2% dijual sebagai peluang toll refining
- **Tingkat:** KECIL sampai SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "Utilisasi tungku S2 hanya 3,2%, sehingga kapasitas sisanya dapat dijual sebagai jasa toll refining" (`content.py:127-128`); "angka NPV L2 di atas konservatif" (Lampiran L baris 123).
- **Pertanyaan juri:** "Aset yang menganggur 97% adalah tanda salah ukuran. Sudahkah Anda bandingkan dengan mengirim paduan L1 ke refiner yang sudah ada, atau tungku batch 200-500 kg?"
- **Mengapa cacat:** tidak ada data pasar, tarif, atau calon pelanggan; menerima limbah B3 pihak ketiga butuh izin pengolah yang berbeda (diakui di Lampiran L); kettle S0-S1 dan kru tidak diukur untuk tonase luar. Alternatif yang tidak dimodelkan: toll-out paduan L1, tungku batch kecil buatan khusus (klaim "unit kecil hanya untuk lab" bersumber satu vendor), atau menjual paduan L1 sebagai bahan solder Sn50Pb50. Klaim "konservatif" tidak sah selama E-08 sampai E-11 belum dikoreksi. PS.
- **Perbaikan:** turunkan menjadi "opsi yang belum dinilai". Usaha kecil.

### E-20. OPEX L2 US$105 ribu/tahun tidak lengkap untuk pabrik pengolah timbal
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** OPEX 73/105/164 US$ ribu/tahun (`content.py:105`).
- **Pertanyaan juri:** "Di pos mana asuransi, sewa lahan dan bangunan, overhead, perizinan dan pemantauan lingkungan, suku cadang grafit tungku vakum, oli pompa vakum, dan biaya jual?"
- **Mengapa cacat:** rincian hitung ulang L2: gaji US$37,4 ribu + lab/K3/B3 US$39 ribu + perawatan 5% CAPEX US$16 ribu + variabel US$8 ribu + listrik US$4,6 ribu. Lab, K3, B3, variabel per t semuanya "asumsi tim" tanpa rincian. Tidak ada overhead, asuransi, sewa, biaya angkut dan uji per lot, atau penggantian komponen grafit. Rekening minimum PLN golongan I-3 (40 jam nyala x 200 kVA) sekitar US$5,9 ribu/tahun sudah melebihi listrik model US$4,6 ribu (PS, kecil). Yang penting: keputusan L2 lawan L1 berbalik pada tambahan OPEX khusus S2 US$33,7 ribu/tahun (E-02). Kelayakan total tetap kuat: OPEX L2 dua kali lipat masih memberi NPV sekitar US$1,07 juta.
- **Status bukti:** TV (rincian dan titik balik); PS (pos yang hilang).
- **Perbaikan:** tabel rincian OPEX tetap dengan pos overhead dan suku cadang; pengali OPEX per tahap di Monte Carlo.
- **Usaha:** kecil sampai sedang.

### E-21. Skala dasar 7,5 t lebih besar dari operasi nyata dan berdekatan dengan titik balik L1/L2
- **Tingkat:** SEDANG. **Jenis:** TIDAK JELAS.
- **Klaim:** "L2 melampaui L1 pada 5,0 t" (`content.py:121`); Lampiran J: "~175 t/bulan [semua e-waste]... brief 300 t board/bulan ≈ 1,7x laju rata-rata" dan "skala realistis 4,5-12 t solder/bulan" (`output_case02.md:406-407`).
- **Pertanyaan juri:** "Data Anda sendiri bilang REMIND mengolah 175 t semua jenis e-waste per bulan. Pada tonase board TV yang sebenarnya, level mana yang Anda rekomendasikan?"
- **Mengapa cacat:** rentang "realistis" tim (4,5-12 t) memuat titik balik 5,0 t; yield 1,67% (di dalam rentang 1,5-4% tim) sudah membalik ke L1. Bila board TV hanya separuh dari 175 t/bulan, solder sekitar 2,2 t/bulan: peta keputusan memberi L1 (NPV 0,2 juta) atau L0 pada p0 >= 65%, dan itu di bawah skala impas L2 (2,35 t). Di bawah sebaran tim, titik silang L1-L2: P5 4,2; median 5,5; P95 7,1 t; base 7,5 t hanya sedikit di atas P95. Selain itu papan TV ber-solder Sn-Pb adalah stok lama (pra-RoHS); pasokan 10 tahun datar dengan komposisi tetap tidak dibahas (PS). EA memang memakai basis brief (sah), tetapi kesimpulan (3) tidak menyebut seberapa dekat basis itu dengan titik balik.
- **Status bukti:** TV (angka); PS (pasokan).
- **Perbaikan:** satu kalimat: "bila solder aktual < 5 t/bulan, berhenti di L1; < 2,4 t, L2 tidak balik modal".
- **Usaha:** kecil.

### E-22. Hal kecil lain
- **KECIL, SALAH:** batas `min(pay_sn + d_pay, 0.995)` (`case02_model.py:315`) membuat geseran naik 3 poin hanya memberi L3 +1,5 poin; bias kecil melawan L3 di Monte Carlo. TV.
- **KECIL, TIDAK JELAS:** judul §11 "Validasi terhadap data independen" memuat baris "NPV L2 laporan lama 1,54 lawan 1,54" yang merupakan uji regresi terhadap laporan tim sendiri, dan dua baris yang oleh tim sendiri ditandai "bukan uji independen". Tidak ada satu pun keluaran ekonomi (CAPEX, OPEX, NPV) yang dibandingkan dengan pabrik nyata; kalimat EA "Validasi model terhadap data industri ada di Lampiran J" (`content.py:72-73`) hanya benar untuk termodinamika dan energi. TV.
- **KECIL, TIDAK DIDUKUNG:** susut 16 tahun: "Lampiran (scan) belum dicek per jenis mesin" (`case02_model.py:98-99`). Dampak NPV US$0,01 juta. Sisa nilai buku dihapus di tahun 10 tanpa pelepasan aset nyata (perisai pajak kecil). TBD.
- **KECIL:** perisai pajak dari rugi inkremental mengandaikan REMIND punya laba kena pajak; untuk startup yang masih merugi, pajak tertunda (arahnya konservatif, bukan menguntungkan). PS.

---

## Skenario yang tidak dimodelkan tetapi akan ditanyakan investor
1. **Offtake:** siapa pembeli crude tin 98,6% Sn ber-Pb 1% dan kondensat Pb, dengan kontrak atau kuotasi apa. Catatan tim sendiri: "pembeli domestik yang nyata belum teridentifikasi".
2. **Jalur legal:** solder kasar, paduan, dan crude tin tidak masuk kategori ekspor; katoda wajib lewat bursa; status B3 produk antara. EA tidak menghitung biaya atau risiko ini, dan tidak menguji kemungkinan L0 sendiri tidak tersedia secara legal (yang justru akan memperkuat kasus).
3. **Siklus harga Sn** (E-07) dan harga Sn di bawah US$27 rb.
4. **Keterlambatan dan pembengkakan** (E-08, E-10): kombinasi CAPEX x2 dan terlambat 1 tahun.
5. **Kegagalan teknis S2:** crude tin 3% Pb (E-04), ketersediaan tungku, penggantian grafit; tidak ada faktor ketersediaan (uptime) di model.
6. **Penurunan pasokan** board ber-solder Sn-Pb dan pergeseran ke solder bebas Pb (Ag naik, Pb turun) selama 10 tahun.
7. **Kendala modal:** CAPEX L2 = 25% putaran pendanaan US$1,3 juta; investor dengan modal terbatas memilih L1 dulu (IRR 142%). Indeks profitabilitas tidak ditampilkan.
8. **Alternatif tanpa investasi S2:** toll-out paduan L1 ke refiner, atau jual L1 ke pabrik solder (E-19).
9. **Biaya penutupan dan remediasi** lokasi pengolah timbal di akhir umur: tidak ada.

---

## Sudah diperiksa, kokoh
- **Mekanika arus kas** (`case02_model.py:308-342`): inkremental terhadap L0, pajak atas (ΔEBITDA - susut), modal kerja keluar tahun 0 dan pulih tahun 10, diskonto akhir tahun. Tidak ada kesalahan rumus atau tanda.
- **IRR dan payback** (`:287-305`): biseksi dan interpolasi benar; uji [-100, 60, 60] lolos.
- **Satuan dan kurs:** gaji Rp ke US$, kWh x Rp/kWh / kurs, kJ ke kWh, 451,6 Ah/kg Sn, kg/bulan ke t/tahun: benar.
- **EOQ kampanye** (`:252-272`): turunan n = sqrt(wacc x nilai / 24c) benar; 3 kampanye/bulan terverifikasi; biaya kampanye tidak dihitung ganda.
- **Ambang p0 linear:** selisih terhadap biseksi eksak hanya 0,02 poin (76,48% lawan 76,50%).
- **"Titik silang L2-L3 tidak bergantung p0":** benar (modal kerja L2 dan L3 identik, p0 saling meniadakan).
- **"p0 tidak mengubah urutan L1-L3":** benar di dalam model (lihat E-02 untuk batasnya).
- **Angka EA cocok dengan keluaran model:** abstrak, Tabel 1, Tabel 2, 96,1% nilai Sn, US$159 ribu per 10 poin, US$414 ribu, 97,5% Pb ke kondensat, 81%/97%, 13,7-30,5 t, 0,085% Ag. Monte Carlo tereproduksi (seed 42: L2 80,8%, EVPI US$18.897, EVPPI Ag US$11.899).
- **Rumus Sobol orde-1, EVPI, EVPPI** (`:447-463`): benar; jumlah S1 sekitar 1 sesuai model yang hampir aditif.
- **Energi tidak menentukan:** benar; listrik < US$5 ribu/tahun. Rentang energi dan tegangan sel tidak mengubah keputusan.
- **Kelayakan total terhadap biaya:** OPEX x2 atau CAPEX x2 saja tidak membuat NPV negatif. Kelemahan EA ada di sisi pendapatan (p0, payable, kredit dross), bukan biaya.
- **Keterbukaan:** tabel asumsi lengkap dengan status sumber; banyak kelemahan di atas sudah dicatat tim di catatan riset. Masalahnya, catatan itu tidak sampai ke 4 halaman isi.

---

## Skor (0-100)

| Kriteria | Skor | Alasan |
|---|---|---|
| Kelayakan & implementasi, sisi ekonomi (15%) | **63** | Mesin DCF benar, setelah pajak, lengkap dengan peta keputusan dan gerbang, jauh di atas rata-rata EA mahasiswa. Namun jawaban skala bertumpu pada CAPEX beku (E-01), keunggulan L2 tidak tahan 2,4 poin payable (E-02), dan butir wajib brief (biaya/kg Sn, OPEX tetap/variabel, titik impas skala) tidak ada di isi (E-05). |
| Data, referensi & asumsi, sisi ekonomi (10%) | **55** | Tabel asumsi terpisah dan jujur soal status sumber adalah nilai tambah. Tetapi semua angka penentu ekonomi (p0, tiga payable, tiga CAPEX, kredit dross) adalah asumsi tim atau cuplikan pencarian tanpa satu pun sitasi di daftar pustaka, dan batas sebaran dipilih tepat di dalam titik balik (E-03, E-08). |
| Koherensi argumentasi (5%) | **70** | Alur masalah, model, keputusan, gerbang rapi dan angka konsisten antarbagian. Terganggu oleh "layak" yang berarti "optimum" (E-06), DCF yang bertentangan dengan peta jalan (E-10), aturan G1 yang salah ambang (E-15), dan tafsir EVPPI/EVPI yang berlebihan (E-13). |

## Tiga pertanyaan paling mematikan
1. "Pada 30 t solder/bulan produksi katoda Anda empat kali lipat, tetapi CAPEX L3 tetap US$620 ribu dan operatornya tetap 9 orang. Bila rumah sel diskalakan dengan aturan six-tenths, titik silang Anda pindah dari 17,6 ke sekitar 38 t; bila linear, tidak pernah. Angka mana yang Anda pertahankan?" (E-01)
2. "Selisih NPV L2 dan L1 hanya US$149 ribu dan berbalik bila paduan L1 dibayar 87,4% atau crude tin 90,6%. Tunjukkan satu penawaran pembeli untuk angka 85% dan 93%, dan jelaskan mengapa Monte Carlo Anda menggeser semua payable bersama-sama sehingga risiko ini tidak pernah muncul." (E-02, E-04)
3. "Seluruh NPV Anda berasal dari selisih antara p0 = 55% dan payable produk. Angka 55% tidak punya sitasi, sebarannya berhenti di 77% padahal ambang impas Anda 76,5%. Bila REMIND sebenarnya sudah menerima 75-80%, apa yang tersisa dari rekomendasi Anda?" (E-03)

## Yang tidak sempat diperiksa
- Halaman 1-2 dan 5-24 PDF tidak dilihat sebagai gambar (isi diperiksa lewat `content.py` dan `output_case02.md`); kesesuaian render Lampiran dengan sumber tidak dicek.
- `model/gambar.py` tidak dibaca; kesesuaian Gambar 2-4 dengan angka model hanya dicek sekilas dari halaman 3-4.
- PDF case brief asli tidak dibuka; dipakai ringkasan `KNOWLEDGE_BASE_ECC.md:199-224`.
- Tidak ada verifikasi ke sumber luar: harga listing tungku, kuotasi dealer, riwayat harga Sn LME, PMK 72/2023, tarif I-3 dan rekening minimum PLN. Semua ditandai PS atau TBD.
- `research_notes/.../remind_dan_biaya_indonesia.md`, `komposisi_solder_papan_tv.md`, `kasus_nyata_kilang_sn_sekunder.md`, dan Lampiran K tidak dibaca (dipakai ringkasan di `reports/`).
- Sensitivitas terhadap WACC dan umur proyek tidak dijalankan (keduanya angka brief).
