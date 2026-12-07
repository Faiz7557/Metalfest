# Audit Ronde 2, Juri 1: Metalurgi Ekstraksi (Case 02)

Status file: 7 Des 2026. Peran: akademisi pirometalurgi, distilasi vakum, elektrometalurgi, CALPHAD/MIVM.
Naskah yang diserang: `paper/output/Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross ... .pdf` (27 halaman; isi hlm. 1-4, pustaka hlm. 5-7, lampiran A-L hlm. 8-27), sumber teksnya `paper/script/content.py`, dan model `model/case02_model.py`, `model/mivm_pbsn.py`, `model/calphad/`.
Sumber luar yang dibuka langsung pada 7 Des 2026: US 6.666.370 B2, US 4.678.507, US 4.033.761, EP 3385409 B1 (Google Patents); halaman produk CHMM [25] dan listing Alibaba [28]. Paten US 11.839.938 dan CN 101570827B sudah dibaca di ronde 1.

Label jenis: **SALAH** = bertentangan dengan sumber atau fisika; **TIDAK DIDUKUNG** = mungkin benar, tetapi tanpa bukti; **TIDAK JELAS** = pembaca tidak bisa memeriksanya.

---

## Ringkasan

Naskah ini jauh lebih baik daripada versi ronde 1. Dari 22 temuan lama, 9 selesai, 13 selesai sebagian, dan tidak ada yang masih utuh. Kesalahan terbesar ronde 1 sudah diperbaiki: koreksi suhu 255 K (M-01), sitasi S3 yang berlawanan dengan isinya (M-09), dan model dross tanpa lelehan terbawa (M-04).

Temuan baru: **0 FATAL, 2 BESAR, 3 SEDANG, 5 KECIL.**

Dua temuan BESAR sama-sama mengenai angka yang menentukan keputusan:
- **M2-01.** Titik desain S2 (1,2 Pa) tidak dapat dicapai tungku yang dipakai sebagai dasar harga dan daya (10-30 Pa). Pada 10 Pa, model tim sendiri memberi Pb 5,5% di crude tin. Dengan kadar itu L2 kalah dari L1 pada skala brief.
- **M2-02.** Angka "kebaruan" (pemisah dross mengembalikan 80% lelehan) diambil dari paten mesin rol untuk dross oksida wave-solder, bukan untuk bubur kristal Cu6Sn5. Parameter ini juga tidak diacak di Monte Carlo. Pada 60%, NPV L1 di skala realistis dengan dross B3 menjadi nol.

| Tingkat | Temuan baru | Status temuan ronde 1 |
|---|---|---|
| FATAL | 0 | - |
| BESAR | 2 (M2-01, M2-02) | - |
| SEDANG | 3 (M2-03, M2-04, M2-05) | - |
| KECIL | 5 (M2-06 s.d. M2-10) | - |
| Selesai / sebagian / masih ada / tidak relevan | - | 9 / 13 / 0 / 0 |

---

## Status temuan ronde 1

| ID | Inti temuan ronde 1 | Status | Bukti di naskah baru |
|---|---|---|---|
| M-01 | Koreksi 255 K dari paten CN ber-Sb; suhu 1.244 °C | **SELESAI** | Hlm. 2: "Pb diuapkan pada 982 °C dan 1,2 Pa, titik industri ... ber-Pb 1,0% [3]". Koreksi CN "hanya dipakai sebagai batas atas" (hlm. 2; Lamp. C hlm. 12). Sisa kecil: Sn kondensat masih 0,73% dari CN tahap 1, bukan 0,10% Metallo. Arahnya konservatif dan dampaknya ke NPV ≤US$0,05 juta (tornado hlm. 20). |
| M-02 | Pembanding direct yield dipilih pada suhu yang salah | **SELESAI** | Lamp. J.1 hlm. 20: model 99,20% @1255 K dibanding interpolasi Pu 2018 (98,9-99,4%) pada suhu yang sama. |
| M-03 | Batas Cu 0,1% salah kutip | **SELESAI** | Hlm. 2: "Ni, Fe, Zn, Al ≤0,1% dan Cu ≤0,5% [3]". Crude tin Cu 0,34% konsisten dengan batas itu. |
| M-04 | Dross tanpa lelehan terbawa | **SEBAGIAN** | Lelehan terbawa 1,5 kg/kg dimodelkan (hlm. 2; Lamp. A hlm. 8, rentang MC 0,8-2,8). Perolehan L1 turun dari 87,7% ke 79,1%, dan 70,1% tanpa pemisah. Yang tersisa ada di M2-02 dan M2-10: cara memisahkan kristal dan basis analogi. |
| M-05 | Sn terkunci di FeSn2/Ni3Sn4 tidak dihitung | **SEBAGIAN** | `s1_sn_per_lain` 1 kg Sn/kg "lain" (rentang 0-2) masuk model (Lamp. A hlm. 8; `case02_model.py:238`). Masih ada dua lubang: 50% "lain" keluar di S0 tanpa membawa Sn, padahal Fe diangkat di S0 (hlm. 2); Zn dan Ca dibuang seluruhnya di S0/S1 tanpa mekanisme (`case02_model.py:222-243`), dan NaOH tidak disebut di naskah utama. |
| M-06 | Rumusan 1 tidak memakai seluruh data brief | **SELESAI** | Hlm. 1: faktor ~15% logam per massa sampel, Fe dan Ca diakui tak terjelaskan, V1 vs Y2 dibahas, flux klorida tidak lagi diandaikan, kesimpulan (1). Sisa kecil di M2-09. |
| M-07 | "Mendekati ideal" | **SELESAI** | Hlm. 1: "larut sempurna dalam satu fasa cair [2]". |
| M-08 | "Baru mungkin lewat tekanan uap atau potensial" | **SELESAI** | Hlm. 1: "Pemisahan memerlukan fasa kedua: uap, kristal, garam tak larut (PbSO4), atau oksida selektif." |
| M-09 | Sitasi S3 (Yang 2025) berlawanan dengan kalimat | **SELESAI** (sitasi palsu hilang) | Yang 2025 kini hanya muncul di Lamp. H hlm. 18 dengan label "fluosilikat ... partisi pada elektrolit sulfat belum terverifikasi". Sumber pengganti di hlm. 2 lemah; lihat M2-04. |
| M-10 | "Al hampir pasti heat sink" | **SEBAGIAN** | Hlm. 1: "Al diduga partikel padat; dugaan ini perlu diuji dengan penyaringan lelehan." Model masih menaruh Al = 0 di paduan S1 (B.1 hlm. 11; `case02_model.py:243`) tanpa membahas Al terlarut (~0,5% di Sn pada eutektik 228 °C). |
| M-11 | Ag menguap pada 1.244 °C | **SELESAI** | Suhu desain 982 °C; Lamp. H hlm. 17 merujuk [3]. Temuan ini hidup lagi bila M2-01 memaksa suhu ~1.150 °C. |
| M-12 | Cara MIVM dipakai dan divalidasi lemah | **SEBAGIAN** | Reproduksi γ kini disebut "Cek implementasi" dan "bukan uji independen" (Lamp. C hlm. 12; J.1 hlm. 20). Yang tersisa: (a) "Pb residu = garis gelembung" tetap tanpa kinetika; (b) modifikasi parameter B tidak disebut; (c) J.1 dan Lamp. C masih membandingkan dengan "0,6-10%", bukan Pb 1,0055% terukur; (d) MIVM tidak lagi memengaruhi keputusan (M2-05). |
| M-13 | Neraca tertutup karena definisi; produk akhir tidak dihitung | **SEBAGIAN** | Ditambahkan: PbSO4 38 kg (B.1 hlm. 11), batas Sb/Bi/As umpan (Lamp. H hlm. 17), recovery per tahap yang bisa diturunkan dari Tabel 2. Masih: aliran sisa dihitung dengan selisih (`case02_model.py:225,246,254,258`); Fe, Al, Zn di katode tidak dimodelkan ("kadar 100% ... artefak", hlm. 11). |
| M-14 | Kimia Cu S0-S1 tidak konsisten | **SEBAGIAN** | "Hingga 12%" sudah hilang. Label `s1_cu_ke_cu6sn5` "sisanya ke Cu2S" masih bertentangan dengan "Tanpa kredit langkah sulfur" (Lamp. A hlm. 8). Opsi skim Cu3Sn pada 350 °C belum dibahas; lihat M2-08. |
| M-15 | Alternatif rute tidak dibandingkan | **SEBAGIAN** | Tabel 1 hlm. 2 sudah ditambahkan, tetapi baris kristalisasi salah dan dua alternatif penting tidak ada; lihat M2-03. |
| M-16 | Bahaya H2 dan arsin/stibin | **SEBAGIAN** | Arsin, stibin, dan hidrogen dari skim/dross basah masuk register (Lamp. K hlm. 22-23; hlm. 4). H2 dari NaOH + Zn/Al di kettle S1, yang disebut paten [3], belum ada di baris S1 (hlm. 22: hanya SO2/H2S dan NaOH kaustik). |
| M-17 | Katode bukan ingot; merek LME | **SEBAGIAN** | Hlm. 3 mengakui merek LME butuh kapasitas besar, dan pembeli L3 diganti produsen solder. Langkah lebur-cetak katode masih tidak ada di rute dan neraca. |
| M-18 | Nilai Cu diabaikan ("96% nilai logam") | **SEBAGIAN** | Isi hlm. 1 sudah "96% dari Sn+Pb", tetapi abstrak masih "96% nilai logamnya". Kredit Cu dross tersirat dalam harga lapak `pay_dross_sn`. |
| M-19 | Validasi CALPHAD melingkar; terner ekstrapolasi | **SEBAGIAN** | Kini disebut "Cek konsistensi" (Lamp. D hlm. 13), bukan validasi. Status ekstrapolasi terner (NIST) dan pembanding paten 334 °C belum ditulis. |
| M-20 | Pembanding energi S2 tidak setara | **SEBAGIAN** | J.1 hlm. 21 menulis 929 kWh/t "dalam rentang" 792-850; ≤950, padahal 929 berada di luar 792-850. Pembanding CN tetap dua tahap, ber-Sb, 0,1-0,5 Pa. |
| M-21 | Tungku kontinu dijalankan 3% waktu | **SEBAGIAN** | Lamp. E.2 hlm. 14 menambah EOQ kampanye, 6 jam pemanasan, dan energi start-up 56%. Siklus termal, waktu pemvakuman, dan produk off-spec selama transien belum dibahas. Kapasitas listing [28] juga diragukan (M2-01). |
| M-22 | Emisi terhindar berbeda garis dasar | **SELESAI** | Lamp. E.1 hlm. 14: "Tidak ada klaim emisi Sn primer terhindar." |

---

## Temuan baru

### M2-01 | BESAR | SALAH (tidak konsisten dengan sumber sendiri) | Tekanan desain S2 1,2 Pa tidak dapat dicapai tungku yang dijadikan dasar biaya; pada tekanan tungku itu L2 kehilangan keunggulannya

- **Klaim:**
  - Hlm. 2: "Di S2, Pb diuapkan pada 982 °C dan 1,2 Pa, titik industri yang menghasilkan crude tin ber-Pb 1,0% [3]".
  - Lamp. A hlm. 9, `s2_p`: "Tungku penjual 10–30 Pa [25] tidak mencapai ini, karena itu rentang CAPEX dilebarkan".
  - Lamp. A hlm. 10, `s2_daya_kw` 100 kW, "spesifikasi penjual unit Pb-Sn 5–10 t/hari [25]".
  - Lamp. E.1 hlm. 13: "≤950 (penjual [25])".
  - CAPEX L2 memakai "tungku vakum Pb-Sn 6 t/hari US$50 rb FOB [28]" (hlm. 10).
- **Pertanyaan juri:** "Tungku yang harganya Anda pakai hanya mencapai 10-30 Pa. Pada 10 Pa dan 982 °C, MIVM Anda sendiri memberi Pb berapa di crude tin? Kalau Anda naikkan suhunya, Ag dan Sn ikut menguap. Mana yang Anda pilih, dan apakah L2 masih optimum?"
- **Mengapa cacat:**
  1. Halaman CHMM [25] menulis "vacuum degree 10-30 Pa", kapasitas 5-10 t/d, 100 kW, ≤950 kWh/t. Tim mengambil daya dan konsumsi energinya dari halaman ini, tetapi membuang batas tekanannya. Listing Alibaba [28], dasar harga US$50 rb, tidak mencantumkan tekanan sama sekali. Tabel modelnya juga menulis 100-130 kg/jam (2,4-3,1 t/hari), bukan 6 t/hari seperti judulnya.
  2. Tabel MIVM tim sendiri (Lamp. C hlm. 12) memberi, untuk Pb 1% di residu, 953 °C pada 1,2 Pa tetapi 1.117 °C pada 10 Pa. Saya menjalankan `mivm_pbsn.w_residu`: pada 982 °C, Pb residu 0,65% (1,2 Pa), 5,5% (10 Pa), 11% (20 Pa), 16% (30 Pa).
  3. Saya menjalankan `case02_model.tea` dengan `s2_pb_di_crude` = 0,055 (10 Pa, 982 °C). NPV L2 turun dari US$0,67 ke US$0,44 juta, di bawah L1 (US$0,61 juta). Level optimum pada skala brief berbalik dari L2 ke L1. Batas atas Monte Carlo (Pb 3%) sudah membuat L2 hanya setara L1 (0,57 vs 0,61).
  4. Jalan lain adalah menaikkan suhu ke ~1.146 °C (1.117 + ΔT 29 K). Model memberi NPV hampir sama, tetapi hanya karena suhu S2 tidak terhubung dengan kehilangan Sn maupun Ag (M2-05). Secara fisika, suhu itu menghidupkan lagi M-11 (Ag ~30-50 kali lebih volatil dari Sn) dan menaikkan Sn di kondensat.
  5. "Rentang CAPEX dilebarkan" tidak terbukti: `m_capex` 0,5-2 adalah pengali umum untuk semua level, bukan penyesuaian sistem vakum ke ~1 Pa (pompa Roots bertingkat).
- **Sumber:** https://www.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/pb-vacuum-distillation-unit.html ; https://www.alibaba.com/product-introduction/Tin-Lead-vacuum-distillation-furnace_1600114642312.html ; `model/mivm_pbsn.py`; `model/case02_model.py:396-441`.
- **Status bukti:** spesifikasi 10-30 Pa TERVERIFIKASI dari sumber. Pb residu dan pembalikan NPV TERVERIFIKASI dari model (dijalankan 7 Des 2026). Kapasitas listing Alibaba TERVERIFIKASI, tetapi halamannya dinamis.
- **Perbaikan yang memuaskan:** (a) nyatakan spesifikasi tekanan tungku yang akan dibeli dan minta kuotasi vendor untuk ≤2 Pa; (b) bila hanya 10-30 Pa tersedia, jadikan Pb crude 5-10% atau suhu ~1.150 °C sebagai base case dan jalankan ulang; (c) tambahkan `s2_p` ke Monte Carlo dan pasangkan dengan Pb crude lewat MIVM; (d) ubah aturan G1 di Lamp. L: "beli S2 hanya bila vendor menjamin ≤X Pa".
- **Usaha:** sedang (kuotasi vendor, satu parameter dikopel, jalankan ulang, ubah Gambar 3-4 bila keputusan berubah).

### M2-02 | BESAR | TIDAK DIDUKUNG | Angka "kebaruan" (pemisah dross mengembalikan 80% lelehan) dipinjam dari mesin untuk jenis dross lain dan tidak diuji ketidakpastiannya

- **Klaim:**
  - Abstrak hlm. 1: "Kebaruannya, pemulihan lelehan yang terbawa dross menaikkan perolehan Sn ke crude tin dari 69,5% menjadi 78,5% dan ... NPV dari US$0,20 menjadi US$0,67 juta".
  - Hlm. 2: "Pemisah dross (skenario a) mengembalikan 80% lelehan itu ke S1, sesuai perolehan 80–90% mesin pemisah solder-dross [6]".
  - Hlm. 3: "L1 tetap layak pada skala realistis walau dross berbiaya (Gambar 2)".
- **Pertanyaan juri:** "Paten [6] memeras dross oksida dari bak wave soldering. Dross Anda adalah bubur kristal Cu6Sn5 dengan lelehan 1,5 kg per kg padatan. Data apa yang menunjukkan keduanya berperilaku sama? Mengapa 80% tidak diacak di Monte Carlo?"
- **Mengapa cacat:**
  1. US 6.666.370 B2 menggambarkan dross oksida dari bak solder wave soldering, yaitu tetesan logam berkulit oksida yang membentuk "sponge-like network". Pemisahnya dua rol halus berputar berlawanan dengan celah 0,001-0,015 inci pada 450-500 °F. Paten itu tidak menyebut intermetalik. Angka "80-90%" diberikan "in some embodiments" tanpa data uji. Paten itu juga tidak memberi harga atau kapasitas, jadi CAPEX US$12.500 sepenuhnya asumsi tim (Lamp. A hlm. 9).
  2. Pembanding nol-pemulihan (pengepresan 40%, `s1_dross_pulih`) juga asumsi tim. Seluruh "kebaruan" adalah selisih antara dua angka asumsi untuk dua cara memeras yang mirip, dan sumber hanya menyentuh salah satunya.
  3. Dasar 1,5 kg/kg (US 4.678.507 dan US 4.033.761, Lamp. A hlm. 8) adalah dross Cu-sulfida dari bullion timbal. Padatannya jauh lebih ringan dari Pb cair (Cu2S ~5,6 vs Pb ~10,6 g/cm3), sehingga mengapung tegas. Hasil hitung ulang saya cocok dengan angka tim: Hollis Tabel II Pb logam 47,6% ≈ 0,9 kg/kg; US 761 Gbr. 1 ≈ 2,0 kg/kg padatan; Contoh 1 ≈ 2,6 kg/kg. Lampiran A jujur menyebutnya analogi, tetapi naskah utama menulisnya sebagai fakta bersumber.
  4. `s1_pulih_a` tidak ada di `SEBARAN` (`case02_model.py:499-525`). Monte Carlo malah mengacak `s1_dross_pulih`, yang tidak berpengaruh pada base case skenario a (Sobol 0, tornado 0,00, hlm. 19-20). Parameter yang paling menentukan "kebaruan" diperlakukan pasti.
  5. Kepekaannya besar (saya menjalankan `tea`):

     | `s1_pulih_a` | NPV L2 @7,5 t | NPV L1 @4,4 t, dross dijual | NPV L1 @4,4 t, dross B3 | Ambang p0 L1 @4,4 t |
     |---|---|---|---|---|
     | 0,8 | 0,67 | 0,24 | 0,15 | 61,4% |
     | 0,6 | - | 0,11 | 0,00 | 58,0% |
     | 0,5 | 0,31 | 0,05 | -0,08 | 56,2% (p0 base 55%) |

     Kalimat "L1 tetap layak pada skala realistis walau dross berbiaya" hanya berlaku bila pemisah mencapai >60%.
- **Sumber:** https://patents.google.com/patent/US6666370B2/en ; https://patents.google.com/patent/US4678507A/en ; https://patents.google.com/patent/US4033761A/en.
- **Status bukti:** isi paten TERVERIFIKASI dari sumber; kepekaan TERVERIFIKASI dari model; perilaku bubur Cu6Sn5 di mesin rol adalah dugaan.
- **Perbaikan yang memuaskan:** (a) masukkan `s1_pulih_a` (misalnya 0,4-0,8-0,9) dan `capex_pulih_a` ke Monte Carlo dan tornado; (b) tulis di hlm. 2 bahwa 80% berasal dari dross oksida dan belum diuji untuk dross intermetalik; (c) nyatakan ambang: "pemisah layak bila memulihkan ≥X%", dan masukkan X ke gerbang G1 (Lamp. L sudah menjadwalkan uji lab, jadi tinggal menyambungkannya); (d) sebut pembanding industri yang lebih dekat, misalnya dross press di kilang timbal atau pemisahan Cu6Sn5 pada solder bebas timbal.
- **Usaha:** kecil-sedang (dua parameter MC, satu ambang, dua kalimat).

### M2-03 | SEDANG | SALAH | Tabel 1: baris kristalisasi salah untuk umpan ini, dan dua alternatif yang paling relevan tidak ada

- **Klaim:** Tabel 1 hlm. 2: "Kristalisasi | Sn padat | perlu banyak tahap"; "Distilasi dipilih karena tanpa reagen dan Pb keluar sebagai produk." Lamp. C hlm. 12: "spesifikasi LME butuh S3 (elektrorefining), bukan distilasi satu tahap."
- **Pertanyaan juri:** "Paduan L1 Anda 47,5% Sn, di sisi kaya-Pb dari eutektik 61,9% Sn. Fasa padat apa yang pertama terbentuk saat didinginkan? Dan mengapa crystallizer tidak dipertimbangkan sebagai pengganti S3 untuk crude tin 1% Pb, seperti praktik kilang timah Tiongkok?"
- **Mengapa cacat:**
  1. Saat paduan 47,5Sn-52,5Pb didinginkan, padatan primer adalah larutan padat kaya-Pb, bukan Sn. Crystallizer berlawanan arus hanya bisa memisahkan umpan menjadi komponen di sisinya sendiri dan cairan eutektik. Dari umpan ini, timah murni tidak dapat diperoleh dengan kristalisasi, berapa pun jumlah tahapnya. Kendala sebenarnya adalah penghalang eutektik, bukan "banyak tahap".
  2. Di sisi kaya-Sn, kristalisasi justru merupakan rute industri untuk menurunkan Pb dan Bi dari crude tin. Kombinasi S2 + crystallizer adalah pembanding langsung untuk S3 dan tidak dibahas.
  3. Paten CN [12] yang disitasi tim mencapai Pb 0,028-0,035% (di bawah batas LME 0,050%) pada tahap distilasi kedua (0,1 Pa, 1.200-1.250 °C). Distilasi dua tahap juga alternatif S3 untuk Pb. S3 tetap dibutuhkan untuk Cu, Ag, dan Sb, dan ini argumen yang lebih jujur.
  4. Baris "Elektrorefining langsung" hanya menimbang elektrolit sulfat. Elektrolisis solder dalam fluosilikat (sumber [33] tim sendiri) menghasilkan katode Sn-Pb dan merupakan alternatif nyata untuk produk L1.
- **Status bukti:** butir 1-2 PENALARAN SAYA dari diagram fasa Sn-Pb (eutektik 61,9% Sn, 183 °C); butir 3 TERVERIFIKASI (CN101570827B, dibaca ronde 1).
- **Perbaikan:** ubah baris kristalisasi menjadi "padatan kaya-Pb; dibatasi eutektik 61,9% Sn, tidak menghasilkan Sn dari umpan ini". Tambah dua baris: "S2 + crystallizer (Pb dari crude tin)" dan "distilasi dua tahap (Pb <0,05%, Cu/Ag/Sb tetap)", masing-masing dengan alasan tolak.
- **Usaha:** kecil.

### M2-04 | SEDANG | TIDAK DIDUKUNG | Dua sumber pengganti untuk S3 tidak menunjukkan apa yang disitasi

- **Klaim:** hlm. 2: "Pb tertahan sebagai PbSO4 di lumpur anode [7], dan Sn >99,9% terdeposit di katode [8]." [7] adalah GB 50919-2013 *Code for Design of Energy Conservation of Non-ferrous Metals Smelter*, pasal 3.6. [8] adalah Kim dkk. 2014, "Recovery of tin from used **lead-free** solder by electro-refining in sulfuric acid".
- **Pertanyaan juri:** "Standar desain hemat energi menjelaskan kimia PbSO4? Dan sumber katode 99,9% Anda memakai solder bebas timbal. Mana data sel sulfat dengan anode ber-Pb ~1% yang menghasilkan katode Pb ≤0,050%?"
- **Mengapa cacat:**
  1. Standar hemat energi wajar dijadikan sumber tegangan sel 0,2-0,4 V dan efisiensi arus 80-85% (Lamp. A). Sebagai sumber mekanisme kimia, standar itu meragukan. Isi pasal 3.6 tidak dapat saya buka.
  2. Anode pada [8] tidak mengandung Pb, sehingga sumber itu tidak menguji klaim yang relevan, yaitu Pb tidak ikut terdeposit.
  3. Sumber yang tepat ada. EP 3385409 B1 (bak elektrorefining timah asam sulfat) memakai anode ber-Pb 2,16% dan 3,58%, menyebut sulfat membantu mengendapkan Pb dan Sb sebagai garam tak larut, dan melaporkan Pb katode <0,0003% dengan Sn 99,998-99,999%. Paten itu juga menekankan bahwa aditif menentukan mutu deposit (gelatin saja menghasilkan deposit berpori). Biaya aditif tidak ada di OPEX L3.
  4. Jadi mekanisme S3 secara fisika benar, tetapi sitasinya tidak menunjukkannya. Juri yang membuka [7] dan [8] akan menilai sitasi lemah.
- **Sumber:** https://patents.google.com/patent/EP3385409B1/en.
- **Status bukti:** isi EP 3385409 B1 TERVERIFIKASI. Isi GB 50919 pasal 3.6 TIDAK BISA DICEK. Kim 2014 hanya dicek lewat judul, karena halaman OneMine menolak akses (403).
- **Perbaikan:** ganti atau tambah sitasi EP 3385409 B1 untuk nasib Pb dan kemurnian katode; batasi [7] untuk V_sel dan CE; sebut aditif dan biayanya.
- **Usaha:** kecil.

### M2-05 | SEDANG | TIDAK JELAS | Submodel S2 terputus: suhu, Pb sisa, Sn di kondensat, dan Ag tidak saling terhubung, sehingga MIVM tidak memengaruhi satu keputusan pun

- **Klaim:** hlm. 2: "Kadar Pb di crude tin dihitung dengan ... MIVM ..., yang memberi 0,65% Pb pada titik industri itu". Lamp. A hlm. 9: `s2_pb_di_crude` 0,01 "target", `s2_dt_industri` 29 K, `s2_sn_kondensat` 0,0073 dari CN. Monte Carlo "merentang ΔT 0–323 K" (hlm. 12).
- **Pertanyaan juri:** "Tornado Anda memberi ΔT 0-323 K pengaruh NPV 0,00. Artinya menaikkan suhu 300 K tidak mengubah kadar Pb, kehilangan Sn, maupun Ag. Lalu apa peran MIVM dalam keputusan?"
- **Mengapa cacat:**
  1. Neraca S2 memakai Pb crude dan Sn kondensat sebagai input tetap (`case02_model.py:250-254`). MIVM hanya menghitung suhu untuk energi (`t_operasi`, baris 293-295). Ketiganya diacak saling bebas di Monte Carlo, padahal secara fisika terkopel: suhu lebih tinggi menurunkan Pb crude dan menaikkan Sn serta Ag di kondensat.
  2. Akibatnya, kalimat "dihitung dengan MIVM" menyesatkan. Angka 1,0% yang dipakai berasal dari paten, dan MIVM memberi 0,65%. Kalimat yang lebih tepat: "dipakai untuk memeriksa bahwa titik industri berada dekat kesetimbangan".
  3. Inilah sebabnya M2-01 tidak terlihat di model: tekanan dan suhu tidak menyentuh pendapatan.
- **Status bukti:** TERVERIFIKASI dari model (kode dan tornado hlm. 20).
- **Perbaikan:** kopel Pb crude = f(T, P) lewat MIVM + ΔT, dan Sn kondensat = f(T). Atau tulis terus terang bahwa S2 memakai titik industri dan MIVM hanya cek kesetimbangan.
- **Usaha:** sedang (kopel) atau kecil (ubah kalimat).

### M2-06 | KECIL | TIDAK JELAS | Tabel validasi J.1 sebagian besar melingkar; angka pembanding S2 tidak konsisten antarbagian

- **Klaim:** J.1 hlm. 20-21 berjudul "Validasi terhadap data independen".
- **Mengapa cacat:**
  - Baris "Sn di kondensat Pb, skala industri 0,730% vs 0,61–0,85% [12]" membandingkan input dengan sumber input itu sendiri.
  - Baris "Energi S2 597 vs ~600" adalah kalibrasi. Tim mengakuinya, tetapi baris itu tetap ada di tabel validasi.
  - Baris energi efektif menulis 929 "dalam rentang" 792-850, padahal di luar.
  - Lamp. C hlm. 12 menyebut titik Metallo menghasilkan "0,6–10% Pb", sedangkan naskah hlm. 2 menulis "1,0%". Rentang 0,6-10% adalah rentang klaim paten, bukan hasil pada kondisi itu.
  - Selisih energi S2 ditulis "−1%" di E.1 hlm. 13 tetapi "−0,5%" di J.1 hlm. 20. Hitungannya 597/600 = −0,5%.
- **Status bukti:** TERVERIFIKASI dari naskah.
- **Perbaikan:** pisahkan tabel menjadi "kalibrasi" dan "uji independen". Uji independen yang tersisa: Pb 0,65% model vs 1,0055% terukur (Metallo Tabel 5), dan direct yield vs Pu 2018. Seragamkan angka.
- **Usaha:** kecil.

### M2-07 | KECIL | SALAH (label) | "86% logam umpan menjadi produk jual"

- **Klaim:** hlm. 4 bagian 3.4 dan kesimpulan: "86% logam umpan menjadi produk jual"; "Rute ini menjual 86% logam umpan sebagai produk".
- **Mengapa cacat:** angka 85,8% adalah porsi **Sn+Pb** umpan (E.1 hlm. 14; `case02_model.py:326`). Produk L2 (crude tin 2.589 + kondensat 2.835 kg) hanya 72% dari 7.500 kg logam umpan, karena Al 739, Cu 343, dan "lain" 160 kg tidak dijual sebagai produk.
- **Status bukti:** TERVERIFIKASI dari model.
- **Perbaikan:** "86% Sn+Pb umpan". **Usaha:** kecil.

### M2-08 | KECIL | TIDAK JELAS | CALPHAD memberi Cu3Sn pada 350 °C; tidak dijelaskan, dan implikasinya tidak dipakai

- **Klaim:** Lamp. D hlm. 13: "350 °C | Cu3Sn | 0,86"; `model/calphad/s1_drossing_hasil.csv` (623 K: CU3SN, fraksi mol 0,109).
- **Pertanyaan juri:** "Pada biner Cu-Sn, η-Cu6Sn5 setimbang dengan lelehan kaya-Sn sampai sekitar 415 °C. Mengapa database Anda memberi ε-Cu3Sn pada 350 °C? Kalau itu benar, mengapa Anda tidak mengangkat Cu sebagai Cu3Sn di S0, yang hanya mengunci 0,62 kg Sn per kg Cu, bukan 1,56?"
- **Mengapa cacat:**
  1. Hasil ini menyimpang dari biner. Pb bisa menurunkan aktivitas Sn dan menggeser kestabilan, tetapi terner Cu-Pb-Sn di database NIST hanya ekstrapolasi dari biner (M-19), dan FCC_A1 dikeluarkan secara manual. Hasilnya perlu dibenarkan, bukan hanya dilaporkan.
  2. Bila hasil itu benar, ada peluang yang terlewat: menurut CALPHAD tim, ~80% Cu sudah padat pada 350 °C di S0. Mengangkatnya sebagai Cu3Sn lalu menghabisi sisanya pada 250 °C dapat memangkas Sn terkunci kira-kira separuh. Ini lebih besar daripada efek pemisah dross dan tidak butuh mesin.
- **Status bukti:** keluaran CALPHAD TERVERIFIKASI dari file tim. Kestabilan η sampai ~415 °C adalah pengetahuan diagram fasa Cu-Sn standar (tidak dicek ke URL). Penghematan Sn adalah hitungan saya (dugaan).
- **Perbaikan:** satu kalimat penjelasan (aktivitas Sn atau artefak) dan satu baris skenario "skim Cu3Sn di S0". **Usaha:** kecil-sedang.

### M2-09 | KECIL | TIDAK DIDUKUNG | Dua inferensi dari rasio Sn/Pb ditulis lebih yakin daripada datanya

- **Klaim:** hlm. 1: "Pergeseran Sn/Pb antara umpan V1 (0,79) dan Y2 (1,10) menunjukkan bahwa di bawah liquidus cairan yang menetes lebih kaya Sn." Lamp. A hlm. 8 dan H hlm. 17: "Sn/Pb umpan 1,08 (< Sn63Pb37) = hampir seluruhnya solder Sn-Pb tanpa Ag"; "Ag 0,3% butuh ≥10% solder SAC305, tidak konsisten dengan rasio Sn/Pb terukur."
- **Mengapa cacat:**
  1. Brief hanya menyebut V1 (PR-04) sebagai "kondisi dasar". Suhu dan umpannya tidak diketahui, jadi pergeseran itu "konsisten dengan" peleburan parsial, tetapi tidak "menunjukkan"-nya. Bila tafsir itu benar, sebagian Sn tertinggal di board pada percobaan Y2, dan implikasi hulu ini tidak dibahas.
  2. Rasio 1,08 sudah jauh di bawah semua solder Sn-Pb baku (60/40 = 1,5; 63/37 = 1,7). Umpan ini kekurangan Sn atau kelebihan Pb karena sebab yang tidak diketahui, misalnya Sn yang bereaksi dengan pad Cu atau komponen berlapis Pb. Karena itu rasio ini tidak dapat dipakai untuk membatasi porsi SAC, dan argumen "tidak konsisten" tidak berlaku.
- **Status bukti:** brief TERVERIFIKASI (hlm. 3 PDF panitia); selebihnya PENALARAN SAYA.
- **Perbaikan:** "konsisten dengan"; hapus inferensi Ag dari Sn/Pb dan biarkan Ag sebagai parameter tak diukur (sudah ada di Monte Carlo dan EVPPI). **Usaha:** kecil.

### M2-10 | KECIL | TIDAK JELAS | "Cu mengendap sebagai Cu6Sn5" padahal dross diangkat dari permukaan; cara pemisahan kristal tetap tidak dijelaskan

- **Klaim:** hlm. 2: "lelehan didinginkan ke ~250 °C agar Cu mengendap sebagai Cu6Sn5".
- **Mengapa cacat:** rapat massa Cu6Sn5 8,28 g/cm3 lebih kecil dari lelehan 47,5Sn-52,5Pb (~8,5 g/cm3, dari aditivitas volume). Kristal naik pelan, tidak turun. Hitungan Stokes saya: kristal 100 µm naik ~0,7 mm/s, jadi 20-30 menit untuk bak setinggi 1 m. Pemisahan dengan flotasi lalu skimming memang masuk akal, dan ini memperbaiki keraguan saya di ronde 1. Namun naskah tidak menyebut mekanisme ini, waktu tunggunya, atau pengadukan. Kata "mengendap" membuat pembaca membayangkan endapan di dasar kettle, yang bertentangan dengan Gambar 1 (dross diangkat ke pemisah).
- **Status bukti:** rapat massa Cu6Sn5 TERVERIFIKASI (ronde 1); rapat massa lelehan dan laju Stokes adalah hitungan saya.
- **Perbaikan:** "Cu6Sn5 mengkristal dan mengapung (8,28 vs ~8,5 g/cm3), lalu diangkat bersama lelehan terbawa". **Usaha:** kecil.

---

## Sudah diperiksa, kokoh

- **Neraca massa B.1** tertutup untuk setiap unsur: Sn 29+650+21+2.489+64 = 3.253; Pb 27+136+2.814+26 = 3.003; Al 702+37 = 739; Cu 51+283+9 = 343; lain 80+80 = 160.
- **Slime S3:** Pb 26 kg sebagai PbSO4 = 38 kg (303,3/207,2).
- **MIVM:** saya menjalankan ulang. Pb residu 0,65% pada 982 °C/1,2 Pa; 953 °C untuk 1% Pb pada 1,2 Pa; tabel Lamp. C cocok dengan kode.
- **Titik desain S2 = titik Metallo** (982 °C, 1,2 Pa, Pb bawah ~1,0%, Ag tertahan): sesuai paten US 11.839.938 (diverifikasi di ronde 1). Ini perbaikan terpenting naskah.
- **Direct yield Sn S2 99,20% @1255 K** berada di dalam interpolasi Pu 2018 antara 1.173 K dan 1.473 K (98,9-99,4%).
- **Energi teoretis:** S2 164 kWh/t (sensibel 350→982 °C ~34 + penguapan Pb ~128, dengan ΔH 183,6 kJ/mol); S0-S1 34 kWh/t; S3 451,6 Ah/kg × 0,35 V = 158 kWh/t; 158/(0,85×0,95) = 196 kWh/t.
- **Kampanye S2:**
  - 5,42 t/bulan dibagi 3 kampanye, pada 6 t/hari, = 7,2 jam per kampanye.
  - Start-up 100 kW × 6 jam × 36 kampanye/tahun = 21.600 kWh/tahun (56% dari energi distilasi).
  - Energi efektif 929 kWh/t; listrik L2 72.759 kWh/tahun; emisi 63,3 t/tahun; 2,07 t CO2 per t Sn.
- **Angka paten dross:** Hollis Tabel II (Pb logam 47,6% ≈ 0,9 kg/kg), US 4.033.761 Gbr. 1 (~2,0 kg/kg padatan), Contoh 1 (10.695 dari 11.322 lb Pb = 94%), Contoh 3 (4.000 lb Na2S untuk 20.485 lb dross; neracanya memang tidak menutup, seperti diakui tim). Semua cocok dengan sumber. Yang lemah hanya analoginya (M2-02).
- **Batas paten Metallo** (Ni, Fe, Zn, Al ≤0,1%; Cu ≤0,5%) dan crude tin Cu 0,34% konsisten.
- **Paragraf flux:** faktor ~15% (Sn ternormalisasi 39,58 → 43,39 vs +26,1% terukur), angka brief, dan rasio 1,10 → 1,08 benar.
- **Sn 96% nilai Sn+Pb** pada Sn/Pb 1,08 dengan harga brief benar (brief membulatkan ke ~95%).
- **Mekanisme S3 secara fisika** (Pb ke slime sebagai garam tak larut di elektrolit sulfat; katode ≥99,9% Sn) didukung EP 3385409 B1, meskipun tidak oleh sitasi tim (M2-04).
- **Arsin, stibin, dan H2** dari dross ber-Al basah kini ada di register K3 dengan pengendalian yang masuk akal.
- **Pemisahan peran CN** (batas atas, umpan ber-Sb) dan Metallo (titik desain) kini ditulis jujur di Lamp. C.
- **Lampiran A** jujur tentang status tiap angka (asumsi, analogi, belum terverifikasi). Ini kekuatan nyata.

## Tidak sempat atau tidak bisa diperiksa

- Isi GB 50919-2013 pasal 3.6 (tidak tersedia daring secara terbuka).
- Kim 2014: OneMine menolak akses (403), jadi saya hanya memeriksa judul.
- Jia dkk. 2013 [24]: ScienceDirect menolak (403) dan situs jurnal tidak merespons. Klaim "~600 kWh/t", "0,1–0,5 Pa", dan "77,99% → 8% pada 950 °C" tidak terverifikasi.
- Gao 2018, Kong 2012, Tao 2000: tidak dibuka; parameter dicek lewat kode tim.
- Kelarutan Al di lelehan Sn-Pb pada 250 °C dan perilaku bubur Cu6Sn5 di mesin rol: tidak ada data primer.
- Ekonomi, payable, regulasi B3 dan K3 di luar wilayah saya, kecuali di titik yang menyentuh angka teknis (M2-01, M2-02).
- Gambar I.1 dan Gambar L.1 tidak saya periksa piksel per piksel. Gambar 1-4 dan B.1 sudah diperiksa terhadap tabel dan cocok, termasuk "logam pulih 1.134 kg" yang konsisten dengan 80% × (903 kg padatan × 1,5) + oksida.

---

## Skor (0-100)

- **Ketepatan teknis dan logika engineering (bobot 20%): 72** (ronde 1: 57). Kondisi S2 kini berdiri di atas data industri yang relevan, mekanisme S3 benar secara fisika, dan model S1 jujur soal lelehan terbawa serta intermetalik Fe/Ni. Skor tertahan oleh tiga hal: tekanan desain yang tidak dapat dicapai tungku yang dihargai (M2-01, yang membalik L2 ke L1), submodel S2 yang tidak terkopel (M2-05), dan baris kristalisasi yang salah secara diagram fasa (M2-03).
- **Identifikasi masalah dan relevansi (bobot 15%): 77** (ronde 1: 62). Rumusan 1 kini memakai seluruh data brief, termasuk faktor 15%, Fe/Ca, dan V1 vs Y2. Pertanyaan "sampai kemurnian berapa dan pada skala berapa" dijawab dengan aturan keputusan yang jelas. Kekurangannya: "kebaruan" diletakkan pada parameter yang paling lemah buktinya (M2-02), dan beberapa inferensi dari rasio Sn/Pb terlalu yakin (M2-09).
- **Data, referensi, dan asumsi, bagian teknis (bobot 10%): 68** (ronde 1: 55). Sitasi yang berlawanan dengan isinya sudah hilang, batas Cu benar, dan Lampiran A transparan. Masih ada sumber yang tidak menunjukkan klaimnya ([6] untuk dross intermetalik, [7] dan [8] untuk Pb di S3), spesifikasi tungku yang dipakai sebagian, dan tabel validasi yang sebagian melingkar.

## Tiga pertanyaan paling mematikan

1. "Halaman tungku CHMM yang daya dan konsumsi energinya Anda kutip menulis vakum 10-30 Pa. Pada 10 Pa dan 982 °C, MIVM Anda sendiri memberi Pb 5,5% di crude tin, dan model ekonomi Anda lalu memilih L1, bukan L2. Tungku mana yang sebenarnya Anda beli, dan berapa tekanannya?"
2. "Kebaruan Anda adalah pemisah dross 80%, yang diambil dari paten mesin rol untuk dross oksida wave-solder. Bubur kristal Cu6Sn5 belum pernah diuji di mesin itu, dan angka 80% tidak Anda acak di Monte Carlo. Pada 60%, L1 di skala realistis dengan dross B3 bernilai nol. Apa dasar Anda?"
3. "Untuk Pb yang tertahan sebagai PbSO4 Anda mengutip standar desain hemat energi, dan untuk katode 99,9% Anda mengutip elektrorefining solder bebas timbal. Tunjukkan data sel sulfat dengan anode ber-Pb ~1% yang menghasilkan katode Pb ≤0,050%, dan jelaskan mengapa crystallizer atau distilasi tahap kedua tidak lebih murah untuk menghilangkan Pb itu."
