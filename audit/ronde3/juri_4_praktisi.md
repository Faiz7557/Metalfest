# Audit Ronde 3, Juri 4: Praktisi Industri (pihak REMIND, pendaur ulang e-waste dan pedagang logam sekunder)

Naskah yang diaudit: `paper/output/Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross Batas Kemurnian dan Skala yang Layak_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf` (29 halaman; isi hlm. 1-4, pustaka hlm. 5-7, lampiran hlm. 8-29). Sumber naskah: `paper/script/content.py`, `EA/lampiran/Lampiran_K_K3_lingkungan.md`, `EA/lampiran/Lampiran_L_peta_jalan.md`, `model/case02_model.py`, dan gambar di `EA/lampiran/gambar/`.

Pembanding: brief Case 02 (hlm. 3-4 PDF case), laporan ronde 2 saya (`audit/ronde2/juri_4_praktisi.md`), dan sumber web yang disitasi naskah (dibuka 7 Des 2026). Saya juga menghitung ulang dengan salinan model tim di folder sementara di luar proyek. File proyek tidak saya ubah, kecuali laporan ini.

Arti status bukti:
- **TERVERIFIKASI (sumber):** saya buka sumbernya, dan URL-nya dicantumkan.
- **TERVERIFIKASI (model):** saya jalankan `case02_model.py` dengan parameter base tim dan hanya mengubah parameter yang disebut.
- **TERVERIFIKASI (naskah):** dibuktikan dari tabel atau teks naskah sendiri.
- **DUGAAN:** penilaian saya tanpa sumber luar yang saya buka sendiri.

Jenis cacat: SALAH (bertentangan dengan bukti), TIDAK DIDUKUNG (tidak ada dasar), TIDAK JELAS (pembaca tidak bisa tahu maksudnya).

---

## 1. Ringkasan

Tim menanggapi hampir semua temuan prioritas saya di ronde 2:
- Aturan L1 kini dinyatakan sebagai selisih payable paduan terhadap p0.
- Pemulihan pemisah dross masuk Monte Carlo, tornado, dan G0.
- Skala minimum 2,3 t muncul sebagai jalan keluar ke L0.
- Pohon keputusan memuat tabel ambang per skala.
- Tabel impas L3 tidak lagi palsu.
- Jalur AMDAL disebut.

Arah naskah sekarang benar: aturan keputusan, bukan teknologinya, yang menjadi isi utama.

Masalahnya, alat yang kini menjadi inti naskah justru cacat di tempat yang paling penting:
- **Gerbang G0 dan G1 menggabungkan ambang marjinal dengan "dan".** Tiap ambang dihitung dengan parameter lain pada nilai base. Akibatnya REMIND yang lolos semua syarat G0 tepat di ambangnya akan membangun L1 dengan NPV −US$0,21 juta pada 4,4 t/bulan, atau −US$0,51 juta pada 7,5 t/bulan (P3-01).
- **Pesan "rata-rata NPV Monte Carlo negatif" di 7,5 t berasal dari ketidakpastian p0.** REMIND sudah mengetahui p0 dari fakturnya sendiri. Bila p0 dipatok 55%, rata-rata NPV ketiga level positif.
- **Sebaliknya, di 4,4 t median NPV L1 negatif walau p0 = 55%.** Angka utama US$0,24 juta adalah nilai modus yang optimistis (P3-02).
- **Fase 0 belum bisa dijalankan besok pagi.** Pembeli tidak akan memberi kuotasi tertulis untuk paduan atau crude tin yang belum ada contohnya. Uji pemisah dross butuh dross Cu₆Sn₅, padahal kettle-nya belum dibangun. Tidak ada lab, vendor, biaya, atau durasi yang disebut (P3-03).

| Tingkat | Temuan baru ronde 3 | Temuan ronde 2 yang belum selesai |
|---|---|---|
| FATAL | 1 (P3-01) | 0 |
| BESAR | 2 (P3-02, P3-03) | 0 (P2-01 turun dari FATAL ke SEDANG karena substansinya diperbaiki; sisanya pindah ke P3-01 dan P3-04) |
| SEDANG | 7 (P3-04 sampai P3-09, P3-12) | 4 (P2-01, P2-02, P2-04, P2-07) |
| KECIL | 2 (P3-10, P3-11) | 5 (P2-03, P2-09, P2-11, P2-12, P2-13; P2-13 kini terangkat ke P3-02) |

Status 13 temuan ronde 2: **SELESAI 4, SEBAGIAN 6, MASIH ADA 3, TIDAK RELEVAN LAGI 0.**

---

## 2. Status temuan ronde 2

| ID | Inti temuan ronde 2 | Status | Bukti di naskah baru |
|---|---|---|---|
| P2-01 | Payable L1 85% bertentangan dengan harga lapak 53–55% dari sumber naskah sendiri; aturan p0 salah rumus | SEBAGIAN | Diperbaiki: (a) syarat L1 dinyatakan sebagai selisih terhadap p0, dan naskah mengakui "satu-satunya harga pasar yang dikutip ... membayar solder Sn-Pb bersih ~53–55%" (hlm. 3); (b) `d_pay_L1` diacak −30 sampai +5 poin, yaitu payable 55–90% (`case02_model.py:593`; hlm. 2); (c) kuotasi paduan menjadi syarat G0 (hlm. 27). Sisa: (1) abstrak dan kesimpulan tetap memimpin dengan NPV berbasis 85%, yaitu modus sebaran yang paling optimistis (P3-02); (2) cara gerbang memakai selisih itu cacat (P3-01, P3-04). |
| P2-02 | "Skala realistis 4,4 t" mengandaikan semua e-waste adalah board TV | SEBAGIAN | Kini "solder paling banyak ~4,4 t/bulan; porsi board TV diukur di Fase 0, dan di bawah 2,3 t/bulan tidak ada level yang layak" (hlm. 3-4). Sisa: label "batas atas" berlawanan dengan proyeksi di sumber yang sama (P3-08). Abstrak, Gambar 2(c), Gambar 4, Lampiran F, dan Lampiran L tetap menyebut 4,4 t sebagai "skala realistis". |
| P2-03 | Pohon keputusan memakai ambang 7,5 t untuk semua skala, tanpa jalan keluar L0 dan tanpa cabang Ag | SEBAGIAN | Gambar 3 digambar ulang: skala ≥2,3 t → L0 dulu, tabel ambang per skala 2,5–30 t, dan cabang Ag di G2. Sisa: ambang digabung dengan "dan" (P3-01); tekanan 27,5 Pa dipakai di semua skala; G2 menghilangkan jalur "skala ≥77 t" (P3-10). |
| P2-04 | Kebaruan "pemulihan dross" sudah ada di paten yang dikutip sendiri | SEBAGIAN | Klaim "Kebaruannya ..." hilang dari abstrak, dan [7] disebut sebagai mesin untuk dross oksida (hlm. 2). Sisa: judul tetap "... dengan Pemulihan Logam dari Dross"; Lampiran F masih menulis "(kebaruan; rute usulan = a ...)" (hlm. 15); naskah utama kini tidak punya pernyataan kontribusi sama sekali (P3-09). |
| P2-05 | Perolehan pemisah dross 80% di luar analisis ketidakpastian | SELESAI | `s1_pulih_a` segitiga 0,4–0,8–0,9 dan `capex_pulih_a` masuk Monte Carlo (`case02_model.py:598-599`), tornado (I.4 dan I.5), dan EVPPI (US$19.680). Pemulihan minimum per skala menjadi syarat G0 (Lampiran G hlm. 17, Gambar 3). Kalimat "karena dross kristal belum diuji di mesin itu, perolehannya diacak 40–90%" ada di hlm. 2. |
| P2-06 | G0 tidak menguji skala, harga paduan, dan pemisah dross | SELESAI | G0 = skala ≥2,3 t, kuotasi paduan ≥ ambang, pemulihan ≥ ambang, dan persetujuan terbit (hlm. 27). Porsi board TV diukur di Fase 0. Kesimpulan (4) menyebut kuotasi, uji lab, porsi board TV, dan assay (hlm. 4). Cara penggabungannya bermasalah (P3-01), tetapi isi temuan P2-06 sudah dipenuhi. |
| P2-07 | Jangkar harga dari lapak AS ditulis sebagai "lapak"; pembeli domestik ditulis sebagai fakta | SEBAGIAN | Lampiran A kini menulis "Lapak skrap AS" (hlm. 9). Naskah utama tetap menulis "lapak skrap" tanpa "AS" (hlm. 3), dan "Pembelinya smelter timah sekunder domestik ..., smelter Pb sekunder berizin ..., dan produsen solder" (hlm. 3) tetap ditulis sebagai fakta tanpa satu nama pun. Kompensasi dross US$2,5/kg tetap "setara harga lapak dross solder [13]" AS (hlm. 2). |
| P2-08 | Impas L3 vs L2 "6,5 poin" adalah artefak batas 99,5% | SELESAI | Tabel kini berbunyi "tidak tercapai = L3 butuh payable katode di atas 99,5%" (hlm. 17), dan `pay_sn_mentah` menandainya (`case02_model.py:407-410, 500-502`). |
| P2-09 | Pendanaan REMIND dan jendela 1–3 tahun dilebih-lebihkan | MASIH ADA | Lampiran J tetap menulis "CAPEX L2 = 25%, L3 = 48% dari putaran itu" (hlm. 23), padahal dana itu untuk "physical separation processing capabilities" (sumber dibuka ulang 7 Des 2026). L.3 tetap menulis "Rencana 27 bulan ini sejalan dengan rencana REMIND ... 1–3 tahun" (hlm. 29). Jendela itu dihitung sejak Mei 2025, dan bila jalur AMDAL berlaku, L2 dan L3 jatuh di luarnya. |
| P2-10 | Abstrak dan kesimpulan mencampur ambang antarlevel dan antarskala | SELESAI | Rentang "61,4%–65,4%" hilang dari abstrak dan kesimpulan. Ada sisa baru yang lebih kecil: abstrak menulis syarat L1 pada 4,4 t dan syarat L2 pada 7,5 t dalam satu kalimat (P3-10). |
| P2-11 | Kapasitas "6 t/hari" dari listing yang isinya bertentangan | SEBAGIAN | Kini ditambah "penjual lain menawarkan unit 5–100 kg/batch [16] dan 5–10 t/hari [25]. Klaim penjual, bukan data operasi" (hlm. 10). Laju 100–130 kg/jam pada tabel listing yang sama tetap tidak dicatat, dan durasi distilasi tetap 7,2 jam per kampanye (hlm. 14). |
| P2-12 | Gerbang akhir L3 "spesifikasi LME", padahal pembelinya produsen solder; pilot S3 dan modal kerja S3 tidak dianggarkan | MASIH ADA | Kriteria akhir L3 tetap "katode memenuhi spesifikasi LME pada 3 lot berturut-turut" (hlm. 27). Modal kerja L3 tetap sama dengan L2, US$85 ribu (hlm. 15). Pilot sel S3 bulan 15–21 tetap tanpa biaya. |
| P2-13 | Peluang "L0 37%" mencerminkan sebaran p0 yang dipilih tim | MASIH ADA, dan kini lebih berat | p0 tetap segitiga 0,40–0,55–0,90 (`case02_model.py:592`). Angka ini kini menopang pesan utama abstrak ("rata-rata NPV Monte Carlo negatif", "nilai informasi sempurna US$297 ribu"). Lihat P3-02. |

Butir ronde 1 yang masih terbuka dan tetap saya catat:
- **P-12:** Fe, Al, dan Zn dari spesifikasi brief tetap tidak dibahas; catatan Tabel 2 hanya memuat Sn, Pb, dan Cu.
- **P-15:** ambang masih dalam persen LME, belum dalam rupiah per kg.
- **P-16:** orang (metalurgis, teknisi vakum) dan rincian CAPEX tetap tidak ada.
- **P-20:** naskah menulis 96%, sedangkan brief menulis sekitar 95%.

---

## 3. Temuan baru

### P3-01. Gerbang G0 dan G1 menggabungkan ambang marjinal dengan "dan", sehingga aturan keputusan meloloskan investasi yang rugi
- **Tingkat:** FATAL (aturan keputusan adalah inti abstrak dan kesimpulan). **Jenis:** SALAH.
- **Klaim:**
  - Abstrak hlm. 1: "kettle L1 bila solder ≥2,3 t/bulan, kuotasi paduan ≥21,8 poin di atas payable solder kasar, dan uji lab pemisah memulihkan ≥43% lelehan pada 4,4 t/bulan; tungku L2 bila crude tin dibayar ≥7,0 poin di atas paduan dan tungku mencapai ≤27,5 Pa."
  - Gambar 3: "G0: payable paduan L1 − p0 dan pemulihan dross ≥ tabel?"
  - Lampiran G hlm. 17: "Semua syarat dihitung dengan parameter lain pada nilai base."
  - Lampiran L hlm. 27: G0 dan G1 berisi syarat yang sama.
- **Pertanyaan juri:** "Kuotasi kami 22 poin di atas p0 dan uji lab pemisah 45%. Dua-duanya lolos tabel Anda. Berapa NPV L1 kami?"
- **Mengapa cacat:**
  - Ambang selisih 21,8 poin dihitung dengan pemulihan 80%. Ambang pemulihan 43% dihitung dengan payable 85%, yaitu selisih 30 poin. Masing-masing benar sendirian, tetapi keduanya saling mengandaikan bahwa syarat yang lain berada jauh di atas ambangnya. Bila keduanya tepat di ambang, NPV jauh negatif.

  Hasil model tim (p0 55%, parameter lain base):

  | Skala | Syarat G0 tepat di ambang | NPV L1 bila hanya selisih di ambang | NPV L1 bila hanya pemulihan di ambang | NPV L1 bila keduanya di ambang |
  |---|---|---|---|---|
  | 2,5 t | 28,4 poin; 73% | +1 ribu | +3 ribu | **−22 ribu** |
  | 4,4 t | 21,8 poin; 43% | +2 ribu | +5 ribu | **−212 ribu** |
  | 7,5 t | 18,0 poin; 25% | +5 ribu | +5 ribu | **−509 ribu** |
  | 15 t | 15,0 poin; 11% | +12 ribu | +6 ribu | **−1.221 ribu** |

  - Wilayah ini sangat mungkin terjadi, bukan kasus pinggir. Pada 4,4 t, kombinasi yang lolos gerbang tetapi rugi: selisih 22 poin dengan pemulihan 45/55/65% memberi NPV −0,20/−0,14/−0,08 juta; selisih 25 poin dengan pemulihan 45/55% memberi −0,12/−0,06 juta. NPV L1 baru ≥0 pada pasangan seperti (25 poin, 65%) atau (28 poin, 55%).
  - Hal yang sama terjadi di G1. Batas 27,5 Pa dihitung dengan selisih crude tin − paduan 8 poin. Bila selisih tertulis tepat di ambang 7,0 poin (7,5 t), tekanan maksimum turun ke 10,4 Pa. Pada 27,5 Pa, L2 kalah dari L1 sebesar US$44 ribu (7,5 t) atau US$26 ribu (4,4 t, selisih 10,8 poin).
  - Skala minimum 2,3 t juga hanya berlaku bila payable 85% dan pemulihan 80%. Pada 3,0 t, L1 butuh payable ≥80,9% atau pemulihan ≥61%.
- **Status bukti:** TERVERIFIKASI (model; fungsi `ambang_payable_l1`, `pulih_min`, `tekanan_maks`, dan `tea` tim dengan parameter base).
- **Perbaikan yang memuaskan:** (a) ganti G0 dengan satu uji gabungan, misalnya grafik iso-NPV (sumbu x selisih payable, sumbu y pemulihan, satu kurva NPV = 0 per skala), atau tabel dua arah 3×4; (b) atau beri rumus yang bisa dihitung manajer di kertas: ΔNPV ≈ a·(selisih − s₀) + b·(pemulihan − r₀) per skala; (c) di abstrak, tulis bahwa ambang berlaku "bila syarat lain pada nilai base", atau lebih baik ganti dengan satu kalimat "bangun L1 bila NPV dari kuotasi dan hasil uji ≥ 0 (Gambar 3)"; (d) lakukan hal yang sama untuk G1 (selisih × tekanan).
- **Usaha:** sedang (satu fungsi model, satu gambar ulang, dua kalimat).

### P3-02. Pesan utama "rata-rata NPV Monte Carlo negatif" di 7,5 t berasal dari p0, yang sudah diketahui REMIND; di 4,4 t justru sebaliknya, NPV utama US$0,24 juta adalah modus optimistis
- **Tingkat:** BESAR. **Jenis:** TIDAK JELAS, dan sebagian TIDAK DIDUKUNG.
- **Klaim:**
  - Abstrak hlm. 1: "NPV ... L2 US$0,67 juta pada 7,5 t/bulan dan ... L1 US$0,24 juta pada 4,4 t/bulan, tetapi rata-rata NPV Monte Carlo negatif dan nilai informasi sempurna US$297 ribu. Hasilnya aturan 'data dulu, baru bangun'."
  - Hlm. 4: "US$233 ribu di antaranya dari p0".
  - L.2 prioritas 1: "p0 dan payable paduan L1".
- **Pertanyaan juri:** "p0 ada di faktur penjualan kami setiap bulan; brief juga menulis kami menjual 'dengan potongan harga yang cukup besar'. Kalau p0 kami masukkan, apa kata Monte Carlo Anda?"
- **Mengapa cacat:** Monte Carlo yang sama saya jalankan ulang dengan p0 dipatok, sedangkan 26 parameter lain tetap diacak (3.000 iterasi). Hasil tanpa patokan mereproduksi angka naskah: −0,33/−0,06/−0,23 juta, L0 45%, EVPI US$298 ribu.

  | Skala, p0 | Rata-rata NPV L1/L2/L3 (US$ juta) | Median L1/L2/L3 | L0 terbaik | EVPI |
  |---|---|---|---|---|
  | 7,5 t, p0 acak 40–90% (naskah) | −0,33 / −0,06 / −0,23 | −0,26 / −0,01 / −0,18 | 45% | US$298 ribu |
  | 7,5 t, p0 = 55% | **+0,09 / +0,35 / +0,17** | +0,12 / +0,38 / +0,18 | 7% | US$94 ribu |
  | 7,5 t, p0 = 60% | −0,23 / +0,04 / −0,13 | −0,20 / +0,06 / −0,12 | 32% | US$145 ribu |
  | 4,4 t, p0 = 55% | **−0,07** / −0,04 / −0,25 | **−0,05** / −0,03 / −0,25 | 38% | US$99 ribu |

  - Di skala brief, kalimat "rata-rata NPV negatif" hampir seluruhnya berasal dari batas atas p0 90% yang dipilih tim (sisa P2-13). Begitu REMIND membuka fakturnya dan p0 ternyata 55%, L2 punya rata-rata +0,35 juta dan peluang L0 hanya 7%. "Nilai informasi US$233 ribu dari p0" adalah nilai informasi yang sudah dimiliki REMIND.
  - Di skala yang disebut realistis, gambarnya terbalik. Walau p0 = 55%, median NPV L1 negatif (−0,05 juta), karena sebaran payable L1 (modus 85%, minimum 55%) dan pemulihan (modus 80%, minimum 40%) condong ke bawah. Abstrak, kesimpulan (3), dan Gambar 4 menyebut NPV L1 US$0,24 juta, yaitu nilai pada modus kedua sebaran itu. Pesan "data dulu" benar di 4,4 t, tetapi alasannya payable paduan dan pemisah dross, bukan p0.
- **Status bukti:** TERVERIFIKASI (model; `monte_carlo` tim dengan p0 dipatok). Status p0 sebagai data yang dimiliki REMIND: brief hlm. 3.
- **Perbaikan yang memuaskan:** laporkan Monte Carlo bersyarat pada p0 (atau tabel p0 = 50/55/60%) di 4,4 dan 7,5 t; keluarkan p0 dari daftar "data yang dibeli" (cukup salinan faktur); di abstrak tulis bahwa pada 4,4 t median NPV L1 ≈ 0, sehingga L1 hanya layak bila kuotasi paduan dan uji pemisah berada di atas modus asumsi.
- **Usaha:** kecil sampai sedang (fungsi sudah ada; satu tabel, dua kalimat).

### P3-03. Fase 0 belum bisa dijalankan: kuotasi butuh contoh produk yang belum ada, uji pemisah butuh dross yang belum dibuat, dan tidak ada lab, vendor, biaya, atau durasi
- **Tingkat:** BESAR (kriteria kelayakan dan implementasi). **Jenis:** TIDAK JELAS / TIDAK DIDUKUNG.
- **Klaim:**
  - L.1 Fase 0 (hlm. 27): "penawaran tertulis pembeli untuk solder kasar, paduan, dan crude tin; penawaran vendor tungku dengan jaminan tekanan pada ≤1.200 °C; uji lab pemisah dross pada bubur Cu₆Sn₅". Biaya: "biaya analisis dan dokumen lingkungan". Durasi 0–3 bulan.
  - L.2 (hlm. 28): "Penawaran tertulis 2–3 pembeli berizin"; "biaya validasi Fase 0 tidak boleh melebihi [EVPI] US$297 ribu".
- **Pertanyaan juri:** "Hari Senin saya mau mulai Fase 0. Saya telepon siapa? Pembeli mana yang mau memberi harga tertulis untuk paduan yang belum pernah ia lihat assay-nya? Dross Cu₆Sn₅ untuk uji lab saya dapat dari mana, kalau kettle-nya baru dibangun setelah G0? Berapa rupiah dan berapa minggu?"
- **Mengapa cacat:**
  - Di perdagangan logam sekunder, payable ditetapkan dari assay lot contoh. Pembeli smelter timah atau pabrik solder tidak memberi kuotasi tertulis untuk "paduan Sn-Pb bersih 47,5% Sn" atau "crude tin 98,6%" tanpa contoh. Jadi syarat G0 (kuotasi paduan) dan G1 (kuotasi crude tin) menuntut produksi contoh lebih dulu. Rencana tidak memuat langkah ini. (DUGAAN, berdasarkan praktik dagang.)
  - Uji pemisah dross "pada bubur Cu₆Sn₅" butuh lelehan yang sudah di-drossing pada ~250 °C. Sebelum kettle L1 berdiri, bahan ini hanya bisa dibuat lewat peleburan skala lab (puluhan kg) di lab metalurgi. Naskah tidak menyebut lab mana: misalnya lab metalurgi ITB atau UI, atau pusat riset metalurgi BRIN di Serpong yang dekat dengan Tangerang. Naskah juga tidak menyebut siapa pemilik mesin pemisah yang mau menguji. Mesin [7] adalah mesin untuk dross oksida wave solder.
  - Peleburan contoh yang sama sekaligus menghasilkan contoh paduan untuk kuotasi. Satu kegiatan bisa menjawab dua gerbang. Peluang ini tidak dilihat.
  - Untuk crude tin, pilihan realistisnya adalah uji distilasi di vendor. Laman [16] sendiri menawarkan tungku lab 5–100 kg/batch seharga US$20–60 ribu untuk "small-scale purification experiments ... lead-tin alloy". Bila contoh dikirim ke vendor di Tiongkok, solder dari e-waste berstatus limbah B3, sehingga pengirimannya mungkin perlu prosedur ekspor limbah B3 (DUGAAN; belum saya periksa). Naskah tidak membahasnya.
  - "Tidak boleh melebihi US$297 ribu" bukan anggaran. Angka itu lebih dari dua kali CAPEX L1, dan sebagian besar (US$233 ribu) adalah nilai p0 yang sudah dimiliki REMIND (P3-02). Manajer butuh angka seperti "assay ICP-OES 3 sampel × 4 unsur, ~Rp beberapa juta; peleburan uji 50 kg di lab X, ~Rp puluhan juta, 4–6 minggu" (besarnya DUGAAN saya, untuk ilustrasi).
  - Durasi 3 bulan untuk neraca massa satu bulan, peleburan uji, uji pemisah, kuotasi 2–3 pembeli, dan perizinan UKL-UPL dengan dua Persetujuan Teknis tidak berdasar (lihat juga P3-05).
- **Status bukti:** TERVERIFIKASI (naskah; laman [16] dibuka 7 Des 2026). Praktik kuotasi dan kebutuhan ekspor contoh: DUGAAN.
- **Perbaikan yang memuaskan:** tambahkan baris "Fase 0a: peleburan uji 50–100 kg solder di lab [nama] → contoh paduan untuk 2–3 pembeli + dross Cu₆Sn₅ untuk uji pemisah"; sebut jenis pembeli yang dihubungi (pabrik solder domestik, smelter timah sekunder berizin, pemanfaat limbah B3 berizin) dan cara memperoleh daftarnya (daftar perizinan pengelolaan limbah B3 KLH); beri anggaran dan durasi kasar Fase 0 dalam rupiah; jelaskan cara memperoleh contoh crude tin untuk G1 (uji vendor, atau sewa tungku lab).
- **Usaha:** kecil (satu baris tabel dan satu paragraf), dan nilainya besar bagi juri praktisi.

### P3-04. "Selisih L1 − p0 minimum hampir tidak bergantung p0" salah; tabel naskah sendiri membantahnya
- **Tingkat:** SEDANG. **Jenis:** SALAH.
- **Klaim:** "Selisih L1 − p0 minimum hampir tidak bergantung p0, karena kedua payable dikalikan Sn yang sama" (Lampiran G hlm. 17).
- **Pertanyaan juri:** "p0 kami 62%. Cukupkah kuotasi paduan 84%, yaitu 22 poin di atas?"
- **Mengapa cacat:**
  - Payable paduan dikalikan Sn yang *terjual* (perolehan L1 79,1%). p0 dikalikan *seluruh* Sn umpan. Karena itu selisih minimum naik sekitar 0,26 poin untuk setiap kenaikan 1 poin p0.
  - Naskah sendiri membuktikannya. Pada 4,4 t, ambang p0 61,4% berarti selisih 85 − 61,4 = 23,6 poin, sedangkan tabel menulis 21,8 poin pada p0 55%. Pada 7,5 t: 85 − 64,4 = 20,6 poin, sedangkan tabel menulis 18,0 poin.
  - Model tim pada 4,4 t: p0 40/50/55/60/65% → selisih minimum 17,6/20,4/21,8/23,3/24,7 poin. Pada 7,5 t: 13,8/16,6/18,0/19,4/20,8 poin.
  - Manajer dengan p0 62% yang memakai angka 21,8 akan menerima kuotasi yang rugi.
- **Status bukti:** TERVERIFIKASI (naskah dan model).
- **Perbaikan yang memuaskan:** nyatakan syarat dalam nilai per kg solder kasar, yang sekaligus menutup P-15: "Rp per kg dari paduan × 0,79 − Rp per kg dari solder kasar ≥ X Rp/kg". Atau beri ambang sebagai fungsi p0. Hapus kalimat "hampir tidak bergantung p0".
- **Usaha:** kecil.

### P3-05. Jadwal perizinan tidak konsisten: Lampiran K menyebut jadwal dibuat untuk AMDAL, Lampiran L memakai UKL-UPL; G1 tidak memuat izin untuk S2; biaya AMDAL tidak ada di model maupun gerbang
- **Tingkat:** SEDANG. **Jenis:** TIDAK JELAS / TIDAK DIDUKUNG.
- **Klaim:**
  - K.1 hlm. 23: "Unit memisahkan dan menjual kondensat Pb, jadi jadwal disusun untuk skenario terburuk: AMDAL (K.6)".
  - L.1 hlm. 27-28: "Bulan pada Gambar L.1 memakai jalur UKL-UPL (G0 di bulan 3); bila AMDAL wajib, seluruh jadwal bergeser 6–9 bulan".
  - K.6 hlm. 26: "bulan 9–12 bila AMDAL (asumsi tim ...)"; "biaya dokumen AMDAL belum ada di model".
- **Pertanyaan juri:** "Alasan Anda sendiri (kami memproduksi kondensat Pb) mengarah ke AMDAL. Mengapa jadwal, model *ramp*, dan klaim 'sejalan 1–3 tahun' memakai jalur yang lebih cepat? Dan kalau izin Fase 0 hanya untuk L1, kapan izin tungku S2 diurus? G1 tidak menyebutnya."
- **Mengapa cacat:**
  - K.1 dan L.1 bertentangan tentang jalur mana yang menjadi dasar jadwal.
  - Pemicu AMDAL yang disebut naskah ("peleburan timah hitam") paling jelas melekat pada S2, yang menghasilkan kondensat Pb. Ada dua kemungkinan: (a) seluruh amplop L1–L3 diurus di Fase 0, sehingga L1 ikut menunggu 9–12 bulan; atau (b) hanya L1 yang diurus, sehingga G1 butuh syarat "persetujuan S2 terbit" dan tungku tidak bisa dipesan di bulan 9. Naskah tidak memilih, dan Gambar L.1 memesan S2 tepat setelah G1 tanpa gerbang izin.
  - Ringkasan hasil pencarian saya merujuk buku saku layanan Persetujuan Lingkungan yang mengutip PP 22/2021: total pengurusan AMDAL 170–260 hari kerja, belum termasuk perbaikan oleh pemrakarsa. Itu sekitar 8–12 bulan kalender atau lebih, sebelum Persetujuan Teknis dan SLO. Bulan 9–12 sejak keputusan berada di ujung optimistis. (Dokumen aslinya tidak bisa saya buka, karena tautan PDF-nya 404.)
  - Biaya penyusunan AMDAL (konsultan bersertifikat, pengambilan sampel, konsultasi publik) bisa berukuran sebanding dengan bagian berarti dari CAPEX L1 US$132 ribu (DUGAAN). Biaya ini tidak masuk ambang G0, padahal NPV L1 pada 4,4 t hanya US$0,24 juta.
  - Opsi yang tidak dibahas: bila lokasi REMIND berada di kawasan industri yang sudah ber-AMDAL, kewajiban dokumen tenant dapat berbeda (DUGAAN; perlu dicek).
- **Status bukti:** TERVERIFIKASI (naskah). Durasi AMDAL dari ringkasan hasil pencarian, dokumen asli tidak terbuka. Baris "timah hitam" di Lampiran I Permen LHK 4/2021 tidak bisa saya verifikasi, karena lampirannya berupa hasil pindai tanpa teks (https://www.peraturan.go.id/files/bn267-2021.pdf). Biaya AMDAL: DUGAAN.
- **Perbaikan yang memuaskan:** pilih satu jalur dasar, lebih baik AMDAL karena itu alasan tim sendiri, lalu samakan K.1, L.1, Gambar L.1, *ramp*, dan L.3; tulis apakah izin S2 diurus di Fase 0 atau menjadi syarat G1; masukkan perkiraan biaya dokumen sebagai CAPEX tahun 0 dan tunjukkan pengaruhnya pada ambang G0.
- **Usaha:** kecil sampai sedang.

### P3-06. Batas suhu tungku 1.200 °C diambil dari tungku *laboratorium* vendor lain yang lamannya sendiri menulis 1.800–2.000 °C; batas ini menurunkan syarat G1 "≤27,5 Pa"
- **Tingkat:** SEDANG. **Jenis:** SALAH (atribusi) / TIDAK DIDUKUNG.
- **Klaim:**
  - Hlm. 4: "Tungku yang dihargai hanya sampai 1.200 °C [16]".
  - `s2_t_maks` 1.473,15 K "suhu maksimum tungku penjual 1.200 °C [16]" (hlm. 10).
  - G1: "tungku dijamin vendor ≤27,5 Pa pada ≤1.200 °C".
- **Pertanyaan juri:** "Tungku yang Anda hargai US$50 ribu adalah unit CHMM 6 t/hari dari listing Alibaba [30]. Mengapa batas suhunya diambil dari tungku lab Henan Dming 5–100 kg?"
- **Mengapa cacat:**
  - [16] (Henan Dming, dibuka 7 Des 2026) adalah unit "Laboratory Metal Purification", kapasitas 5–100 kg/batch, "Mainly used for small-scale purification experiments". Angka 1.200 °C hanya muncul di judul URL. Atribut produk menulis "Maximum temperature reaches 1800C", tabel model menulis 2.000 °C, dan vakumnya 5–10 Pa.
  - Laman CHMM [25] (10–30 Pa, 5–10 t/hari, 100 kW, ≤950 kWh/t) tidak menyebut suhu maksimum sama sekali.
  - Jadi "tungku yang dihargai" tidak punya batas suhu yang terdokumentasi, dan batas 1.200 °C tidak berasal dari tungku itu. Batas ini menentukan baris 20–30 Pa di tabel tekanan (hlm. 13), skenario "Tungku penjual 30 Pa → L1" (hlm. 22), dan ambang G1 27,5 Pa.
- **Status bukti:** TERVERIFIKASI (sumber: https://dmingfurnace.en.made-in-china.com/product/vdWGFiHArMVz/China-1200c-Vacuum-Distillation-Furnace-for-Lead-Tin-Alloy-Purification.html; https://www.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/pb-vacuum-distillation-unit.html).
- **Perbaikan yang memuaskan:** tulis bahwa suhu maksimum tungku industri yang dihargai belum diketahui; jadikan "suhu maksimum dan tekanan terjamin" satu baris penawaran vendor; tampilkan ambang G1 sebagai pasangan (tekanan, suhu maksimum). Tungku lab [16] lebih tepat diusulkan sebagai alat uji Fase 0 (lihat P3-03).
- **Usaha:** kecil.

### P3-07. Harga dross untuk pemanfaat B3 menempati EVPPI tertinggi kedua di 7,5 t, tetapi tidak ada di daftar data Fase 0 maupun di G0; klaim "urutan mengikuti EVPPI" tidak benar
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** L.2 hlm. 28: "Urutan prioritas mengikuti nilai informasi (EVPPI, Lampiran I)". Tabel prioritas 1–7 tidak memuat harga atau kompensasi dross. Kompensasi US$2,5/kg "setara harga lapak dross solder [13]" (hlm. 2).
- **Pertanyaan juri:** "Pemanfaat B3 mana yang mau *membayar* kami US$2,4/kg untuk 1,2 t/bulan dross Cu₆Sn₅ bertimbal, bukan *menagih* Rp4.900/kg? Itu belum ditanyakan di Fase 0 Anda."
- **Mengapa cacat:**
  - Tabel I.3 (hlm. 20) memberi EVPPI pada 7,5 t untuk `pay_dross_sn` US$26.685. Angka ini tertinggi kedua sesudah p0, di atas payable L1 (US$23.476) dan pemulihan pemisah (US$19.680).
  - Tornado L1 pada 4,4 t (hlm. 21): kredit dross 0 → 40% menggeser NPV 0,16 → 0,46 juta.
  - Skenario dross B3 menurunkan NPV L1 pada 4,4 t dari 0,24 ke 0,15 juta (Gambar 2c). Karena ambang G0 dihitung dengan dross dijual, skenario B3 juga menggeser ambang (Lampiran F: ambang p0 L1 pada 4,4 t turun dari 61,4% ke 59,0%).
  - Pembandingnya harga lapak AS untuk dross oksida, yang diakui "tidak setara" (hlm. 9).
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan yang memuaskan:** tambahkan "penawaran pemanfaat/pengolah B3 berizin untuk dross S1 (bayar atau tagih, per kg)" sebagai data prioritas Fase 0, dan masukkan hasilnya ke uji G0.
- **Usaha:** kecil.

### P3-08. "Paling banyak 4,4 t/bulan" disebut batas atas, padahal sumber yang sama memproyeksikan laju sekitar dua kali lipat
- **Tingkat:** SEDANG. **Jenis:** SALAH (arah batas).
- **Klaim:** "REMIND mengolah ~3.500 t limbah elektronik campuran dalam 20 bulan [15], sehingga solder paling banyak ~4,4 t/bulan" (hlm. 3); L.2: "≤4,4 t/bulan (batas atas)" (hlm. 28).
- **Pertanyaan juri:** "Rilis yang Anda kutip menulis kami menuju 6.000 t pada akhir 2025 dan lebih dari 90.000 t pada 2030. Mengapa rata-rata historis menjadi batas atas untuk pabrik yang beroperasi mulai 2027?"
- **Mengapa cacat:**
  - Sumber [15] (dibuka ulang 7 Des 2026) memuat "on track to manage an impressive 6,000 tonnes of e-waste by the end of 2025" dan "over 90,000 tonnes by 2030".
  - Dari 3.500 t (Mei 2025) ke 6.000 t (Des 2025) berarti sekitar 357 t/bulan, kira-kira dua kali rata-rata 175 t. Dengan cara hitung naskah, angka itu setara ≤8,9 t solder/bulan, di atas titik silang L2 6,3 t.
  - 4,4 t adalah batas atas *historis* dengan asumsi semua e-waste adalah board TV, bukan batas atas skala proyek. Porsi board TV menarik ke bawah, sedangkan pertumbuhan menarik ke atas. Naskah hanya menyebut satu arah.
  - Gambar 2(c), Gambar 4, Lampiran F, dan Lampiran L tetap memberi label "skala realistis 4,4 t", dan Gambar 2 belum memuat garis pemulihan minimum yang dijanjikan di rencana.
- **Status bukti:** TERVERIFIKASI (sumber: https://remind.co.id/news/remind-secures-us1-3-million-to-revolutionize-e-waste-recycling/). Konversi ke t solder dari model tim (yield 2,5%).
- **Perbaikan yang memuaskan:** sebut 4,4 t sebagai "laju historis bila semua e-waste board TV". Tambahkan satu kalimat bahwa proyeksi REMIND sendiri dapat menggeser skala ke wilayah L2, sehingga G1 bisa lolos karena pertumbuhan.
- **Usaha:** kecil.

### P3-09. Judul masih menjual pemulihan dross, sedangkan naskah utama tidak lagi punya pernyataan kontribusi apa pun
- **Tingkat:** SEDANG (kriteria inovasi). **Jenis:** TIDAK JELAS.
- **Klaim:** Judul "... dengan Pemulihan Logam dari Dross: ..."; Lampiran F hlm. 15 "(kebaruan; rute usulan = a ...)"; `case02_model.py:1109`. Naskah hlm. 1-4 tidak memuat kata "kebaruan", "kontribusi", atau pengakuan bahwa pemulihan dross adalah praktik baku [5]–[7].
- **Pertanyaan juri:** "Judul Anda menonjolkan teknologi yang menurut pustaka Anda sendiri sudah dipatenkan sejak 1977. Apa sumbangan tim yang tidak ada di paten-paten itu?"
- **Mengapa cacat:** Klaim berlebih di abstrak sudah dihapus. Penggantinya tidak ditulis, padahal rencana tim (F2) menjanjikan kalimat kontribusi. Yang benar-benar khas dari naskah ini adalah peta skala × p0, ambang "jangan bangun", gerbang berangka, dan urutan data menurut EVPPI. Bagian ini tidak diklaim. Judul justru menekankan bagian yang paling tidak orisinal dan angka kuncinya (80%) masih pinjaman.
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan yang memuaskan:** satu kalimat di akhir pendahuluan atau metodologi: "Pemulihan dross adalah praktik industri [5]–[7]; kontribusi kajian ini adalah aturan keputusan bergerbang yang menyatakan kapan tidak membangun, per skala." Hapus "(kebaruan)" di Lampiran F. Pertimbangkan judul yang menonjolkan aturan keputusan. Kalimat kontribusi ini baru aman setelah P3-01 diperbaiki.
- **Usaha:** kecil.

### P3-10. Detail Gambar 3 dan abstrak: tekanan 27,5 Pa dipakai di semua skala, jalur L3 karena skala hilang, dan satu kalimat memakai dua skala
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** Simpul G1 Gambar 3 "tungku ≤27,5 Pa pada ≤1.200 °C?" untuk semua skala; simpul G2 "Ag ≥ tabel; Sb, Bi, As di bawah batas LME?". Abstrak: syarat L1 "pada 4,4 t/bulan", lalu syarat L2 "≥7,0 poin ... ≤27,5 Pa" tanpa keterangan skala.
- **Mengapa cacat:**
  - Tabel G hlm. 17 memberi tekanan maksimum "–" (L2 tidak pernah unggul) pada 4,4 t dan 75,3 Pa pada 15 t; 27,5 Pa hanya berlaku pada 7,5 t.
  - G2 di Lampiran L berbunyi "skala ≥77 t/bulan **atau** Ag di atas ambang", tetapi Gambar 3 menghilangkan jalur skala.
  - Abstrak menaruh syarat L1 untuk 4,4 t dan syarat L2 untuk 7,5 t berdampingan. Pada 4,4 t, syarat L2 adalah 10,8 poin dan tidak ada tekanan yang cukup.
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan:** tambahkan baris tekanan maksimum per skala ke tabel Gambar 3; tambahkan "atau skala ≥77 t" ke simpul G2; di abstrak tulis "(pada 7,5 t)" untuk syarat L2.
- **Usaha:** kecil.

### P3-11. Lampiran L memberi dua perintah yang bertentangan untuk p0 64,4–65,4% pada 7,5 t
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "Bila p0 di antara 64,4% dan 65,4% pada 7,5 t, L1 saja rugi tetapi L2 masih layak. Dalam kasus ini L1 adalah tahap transisi dan G1 dinilai lebih cepat" (hlm. 28). Bersamaan dengan itu, tabel gagal gerbang G0 menyatakan: bila selisih payable paduan di bawah ambang, "Tidak membangun apa pun" (hlm. 28).
- **Mengapa cacat:** Pada p0 di rentang itu, L1 ber-NPV negatif, sehingga G0 (selisih L1 − p0 ≥ ambang) gagal dan aturannya berkata L0. Paragraf sebelumnya berkata bangun L1 sebagai transisi. Manajer tidak tahu mana yang berlaku.
- **Status bukti:** TERVERIFIKASI (naskah).
- **Perbaikan:** tambahkan jalur G0' ("bila L1 gagal tetapi L1 + L2 layak dan skala ≥ titik silang, ajukan L1 + L2 sebagai satu paket"), atau hapus kalimat transisi.
- **Usaha:** kecil.

### P3-12. Status produk (paduan, crude tin, kondensat) di bawah Persetujuan Teknis limbah B3 belum dikaitkan dengan siapa yang boleh membeli dan berapa payable-nya
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** K.1 hlm. 23: "Board TV adalah limbah B3 elektronik ... Status umpan dan produk (paduan, crude tin, kondensat Pb) ditetapkan di situ". Hlm. 3: pembeli "smelter timah sekunder domestik (paduan, crude tin) ... dan produsen solder (L3)".
- **Pertanyaan juri:** "Kalau paduan L1 kami tetap berstatus limbah B3, hanya pemegang izin pemanfaatan B3 yang boleh membelinya. Berapa pabrik solder domestik yang memegang izin itu? Payable 85% Anda mengandaikan pasar terbuka."
- **Mengapa cacat:** Naskah mengakui bahwa status produk baru ditetapkan di Persetujuan Teknis, tetapi tidak menarik akibatnya. Bila paduan atau crude tin tidak diakui sebagai produk, kumpulan pembelinya menyempit ke pemegang izin B3. Daya tawar REMIND turun, dan selisih payable terhadap p0 (pembeli yang sama) kemungkinan kecil. Ini justru alasan G0 menuntut kuotasi dari pembeli yang sama, dan naskah dapat memakainya untuk menguatkan argumennya sendiri.
- **Status bukti:** TERVERIFIKASI (naskah). Akibat pada kumpulan pembeli: DUGAAN (rincian Permen LHK 6/2021 tentang status produk pemanfaatan tidak saya buka).
- **Perbaikan:** satu kalimat di 3.2 atau Lampiran J: "Bila produk tetap berstatus limbah B3, pembeli terbatas pada pemegang izin pemanfaatan; status ini ditanyakan bersama kuotasi di Fase 0."
- **Usaha:** kecil.

---

## 4. Sudah diperiksa, kokoh

- **Fakta REMIND:** sekitar 3.500 t sejak September 2023, US$1,3 juta, dan rencana hidro- dan pirometalurgi dalam 1–3 tahun. Semuanya cocok dengan rilis REMIND (dibuka ulang 7 Des 2026). Rilis tidak menyebut board TV atau solder, dan naskah kini tidak lagi mengklaim sebaliknya.
- **Harga Rockaway [13]:** "40-49% Sn Solder" US$4,46/lb, diperbarui 12/07/2026; angka naskah benar. Naskah kini memakainya dengan jujur sebagai satu-satunya harga pasar, dan payable L1 85% disebut asumsi.
- **Spesifikasi CHMM [25]:** 5–10 t/hari, 10–30 Pa, 100 kW, ≤950 kWh/t cocok dengan laman.
- **Reproduksi model:** NPV base L1 4,4 t US$244.741, L1 7,5 t US$614.074, dan L2 7,5 t US$665.920 cocok dengan naskah. Monte Carlo tanpa patokan saya mereproduksi −0,33/−0,06/−0,23 juta, L0 45%, dan EVPI US$298 ribu (naskah: −0,33/−0,07/−0,24, 46%, US$297 ribu; selisihnya karena jumlah iterasi). Angka ambang per skala di Tabel G (selisih 21,8/18,0 poin, pemulihan 43%/25%, skala minimum 2,3 t, tekanan 27,5 Pa) cocok dengan fungsi tim; yang salah adalah cara angka-angka itu digabung (P3-01).
- **Monte Carlo dan tornado kini mencakup asumsi yang saya serang di ronde 2:** payable L1 55–90%, pemulihan pemisah 40–90%, CAPEX pemisah, dan tekanan S2 1–30 Pa. Tornado L1 pada 4,4 t (I.5) adalah tambahan yang sangat berguna bagi manajer.
- **Logika "L1 dulu":** kettle dan pemisah dipakai lagi di L2 dan L3, sehingga uang S2 tetap tertahan sampai ada data operasi L1. Arah peta jalan ini benar.
- **Lampiran K kini menyebut perubahan Persetujuan Lingkungan, Persetujuan Teknis emisi, pengelolaan B3, dan air limbah S3, serta SLO dengan istilah yang tepat:** "Surat Kelayakan Operasional". Lembur memakai PP 35/2021, dan risiko AMDAL diakui. Yang belum adalah konsistensinya (P3-05).
- **Kejujuran batas data tetap baik:** "belum ada kuotasi tertulis" (Lampiran J), "Pembanding tidak setara" untuk dross, dan "Klaim penjual, bukan data operasi" untuk kapasitas tungku.
- **Gambar 4 (peta keputusan):** konsisten dengan Tabel G.3 dan model.

---

## 5. Tidak sempat atau tidak bisa diperiksa

- **Baris "peleburan timah hitam" di Lampiran I Permen LHK 4/2021.** PDF dari peraturan.go.id saya unduh, tetapi lampirannya berupa hasil pindai tanpa lapisan teks. Penggolongan unit ini (AMDAL atau UKL-UPL) tetap belum terverifikasi.
- **Durasi dan biaya resmi.** Durasi AMDAL dan UKL-UPL, Persetujuan Teknis emisi dan B3, serta SLO: dokumen layanan KLH yang dirujuk hasil pencarian mengembalikan 404. Biaya penyusunan AMDAL tidak saya temukan dari sumber yang bisa dikutip.
- **Status lokasi REMIND.** Apakah lokasinya di dalam kawasan industri ber-AMDAL, dan akibatnya pada dokumen yang wajib.
- **Pasar domestik.** Harga solder skrap, paduan Sn-Pb, dan dross di pengepul atau pemanfaat B3 Indonesia. Nama smelter timah sekunder atau pabrik solder domestik yang memegang izin pemanfaatan limbah B3.
- **Ekspor contoh.** Apakah contoh solder atau paduan untuk uji vendor di luar negeri memerlukan prosedur ekspor limbah B3.
- **Listing Alibaba [30].** Laju 100–130 kg/jam diperiksa di ronde 2, dan tidak saya buka ulang.
- **Permen LHK 6/2021.** Ketentuan status produk hasil pemanfaatan limbah B3.

---

## 6. Skor

| Kriteria | Bobot | Ronde 1 | Ronde 2 | Ronde 3 | Alasan singkat |
|---|---|---|---|---|---|
| Identifikasi masalah dan relevansi | 15% | 72 | 77 | **79** | Keempat rumusan brief dijawab dengan angka. Kontradiksi payable L1 kini diakui di naskah utama, dan skala realistis tidak lagi diandaikan semua board TV. Nilai tertahan karena "batas atas 4,4 t" berlawanan arah dengan sumbernya sendiri (P3-08), pembeli tetap tanpa nama, dan status produk B3 tidak dikaitkan dengan pasar (P3-12). |
| Inovasi dan orisinalitas | 15% | 62 | 64 | **66** | Klaim kebaruan yang berlebih dihapus. Aturan keputusan per skala dengan jalan keluar L0 kini menjadi isi naskah, dan ini memang jarang ada. Namun aturan itu tidak diklaim sebagai kontribusi, judul tetap menonjolkan bagian yang paling tidak orisinal (P3-09), dan alat utamanya cacat secara logis (P3-01). |
| Kelayakan dan implementasi | 15% | 58 | 63 | **64** | Isi gerbang kini benar: kuotasi paduan, uji pemisah, skala, dan izin, dengan Monte Carlo yang jujur. Namun gerbang yang digabung dengan "dan" bisa meloloskan L1 yang rugi US$0,2–0,5 juta. Fase 0 belum bisa dijalankan karena tidak ada contoh produk, lab, biaya, atau durasi (P3-03). Jalur izin tidak konsisten (P3-05), dan batas tungku berasal dari alat lab vendor lain (P3-06). Naik sedikit karena perbaikannya nyata, tetapi tertahan oleh cacat baru di inti aturan. |
| Koherensi argumentasi | 5% | 68 | 74 | **72** | Angka antarbagian konsisten dan dapat direproduksi. Turun karena kontradiksi baru: K.1 vs L.1 soal AMDAL, "transisi L1" vs G0, kalimat "hampir tidak bergantung p0" yang dibantah tabel sendiri, dan abstrak yang memimpin dengan NPV modus padahal median pada 4,4 t negatif. |

Skor tertimbang di wilayah saya (50% dari total): (79 × 15 + 66 × 15 + 64 × 15 + 72 × 5) / 50 = **69,9** (ronde 2: 69,6; ronde 1: sekitar 64,3).

Catatan untuk tim: perbaikan P3-01, P3-02, dan P3-03 masing-masing berusaha kecil sampai sedang. Ketiganya akan menaikkan kelayakan ke kisaran 72–75 dan inovasi ke sekitar 70, karena aturan keputusan yang benar dan bisa dijalankan adalah pembeda terkuat naskah ini.

---

## 7. Tiga pertanyaan paling mematikan

1. **"Abstrak Anda bilang bangun L1 bila kuotasi paduan ≥21,8 poin di atas p0 dan pemisah ≥43%. Kami datang dengan 22 poin dan 45%: lolos kedua syarat. Model Anda sendiri memberi NPV −US$0,2 juta. Aturan mana yang harus saya pegang?"** (P3-01, P3-04)
2. **"p0 ada di faktur kami. Kalau saya masukkan 55%, Monte Carlo Anda di 7,5 t memberi rata-rata NPV L2 +US$0,35 juta. Jadi 'rata-rata NPV negatif' di abstrak itu soal p0, yang sudah kami ketahui. Sebaliknya, di 4,4 t median L1 negatif walau p0 = 55%. Mengapa abstrak menulis US$0,24 juta?"** (P3-02)
3. **"Fase 0 Anda menuntut kuotasi tertulis untuk paduan dan crude tin serta uji pemisah pada dross Cu₆Sn₅, semuanya dalam 3 bulan dan sebelum kettle ada. Contoh produknya dibuat di mana, labnya siapa, biayanya berapa? Dan kalau AMDAL wajib, seperti alasan Anda sendiri di Lampiran K, mengapa jadwal Anda memakai UKL-UPL?"** (P3-03, P3-05)

---

### Sumber yang dibuka (7 Des 2026)
- REMIND: https://remind.co.id/news/remind-secures-us1-3-million-to-revolutionize-e-waste-recycling/
- Rockaway Recycling: https://rockawayrecycling.com/metal/40-49-sn-solder/
- Henan Dming [16]: https://dmingfurnace.en.made-in-china.com/product/vdWGFiHArMVz/China-1200c-Vacuum-Distillation-Furnace-for-Lead-Tin-Alloy-Purification.html
- CHMM [25]: https://www.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/pb-vacuum-distillation-unit.html
- Permen LHK 4/2021 (lampiran hasil pindai, tidak bisa dicari): https://www.peraturan.go.id/files/bn267-2021.pdf
- Hasil pencarian tentang durasi AMDAL 170–260 hari kerja (dokumen asli https://pelayananterpadu.kemenlh.go.id/images/dokumen/perizinan/PL_AMDAL.pdf mengembalikan 404)
