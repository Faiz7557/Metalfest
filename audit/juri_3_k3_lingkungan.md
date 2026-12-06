# Audit Juri 3: K3, Lingkungan, Regulasi, dan Keberlanjutan (Case 02)

Tanggal audit: 6 Desember 2026. Auditor berperan sebagai juri lawan. Hanya membaca; tidak ada file proyek yang diubah.

Singkatan lokasi:
- `content.py` = `paper/script/content.py`
- `Lamp-K` = `EA/lampiran/Lampiran_K_K3_lingkungan.md`
- `Lamp-L` = `EA/lampiran/Lampiran_L_peta_jalan.md`
- `model.py` = `model/case02_model.py`; `output.md` = `model/output_case02.md`

Arti status bukti:
- TERVERIFIKASI = saya buka sumber resminya atau saya hitung ulang dari file model.
- PENALARAN SAYA = penalaran teknis atau pengetahuan profesi, belum dicek ke sumber pada sesi ini.
- TIDAK BISA DICEK = sudah dicoba, sumber tidak terbuka.

Catatan sesi: pencarian web sempat terputus oleh batas kuota. Butir yang terdampak ditandai.

---

## A. Temuan

### K-01 | BESAR | Emisi terhindar tidak dihitung terhadap baseline L0 (SALAH)

- **Klaim:** "Emisi proses 66 t CO2/tahun; karena Sn sekunder menggantikan Sn primer, emisi bersih yang terhindar ~73 t CO2e/tahun (indikatif)." (`content.py:94-95`; rumus di `model.py:240-246`; tabel di `output.md:164-170`)
- **Pertanyaan juri:** Pada L0, solder kasar Anda juga dijual ke smelter yang memulihkan Sn-nya. Lalu Sn primer mana yang tergantikan KARENA proyek ini, yang tidak tergantikan tanpa proyek ini?
- **Mengapa cacat:**
  - Seluruh ekonomi dihitung inkremental terhadap L0 (`output.md:3`), tetapi emisi terhindar dihitung absolut: Sn ke pasar × (EF primer − EF sekunder).
  - Di L0, Sn yang sama tetap masuk rantai sekunder lewat pembeli solder. Penggantian Sn primer terjadi dengan atau tanpa proyek. Emisi terhindar inkremental mendekati nol.
  - Yang benar-benar bertambah karena proyek adalah 66 t CO2/tahun emisi listrik, dikurangi emisi pemurnian yang tidak lagi dilakukan pembeli (tidak dihitung).
  - Tabel model sendiri memperlihatkan keanehannya: "bersih" L1 128,8 > L2 72,7 > L3 63,6 t CO2e/tahun (`output.md:166-168`). Menurut metrik ini, makin sedikit memurnikan makin "hijau", dan level yang direkomendasikan (L2) kalah dari L1. Naskah utama hanya mengutip angka L2.
- **Status bukti:** TERVERIFIKASI (angka direproduksi: 75.626 kWh × 0,87 = 65,8 t; 34,0 t Sn × 4,073 = 138,5 t; selisih 72,7 t). Kesimpulan soal baseline: PENALARAN SAYA.
- **Jawaban yang memuaskan:** Nyatakan batas sistem dan baseline secara eksplisit. Pilih salah satu: (a) laporkan hanya emisi proses tambahan dan intensitasnya (t CO2/t Sn), tanpa klaim "terhindar"; atau (b) bandingkan dua rantai lengkap (L0: solder ke smelter pembeli; L2: pemurnian di lokasi), termasuk transportasi dan pemurnian di pihak pembeli.
- **Usaha perbaikan:** sedang.

### K-02 | BESAR | Faktor emisi dipakai pada satuan fungsional yang salah (SALAH sebagian, TIDAK JELAS sebagian)

- **Klaim:** EF Sn primer 6,632 t CO2e/t ("rata-rata global ITA 2020") dan EF Sn sekunder 2,559 t CO2e/t ("Aurubis EFD Tin 2025 (basis tidak identik)") (`model.py:88-89`; `output.md:51-52`).
- **Pertanyaan juri:** Kedua angka itu untuk ingot timah murni. Produk L2 Anda *crude tin* 98,6% dan produk L1 paduan 49% Sn. Atas dasar apa satu ton Sn di dalam paduan 49% disetarakan dengan satu ton ingot LME?
- **Mengapa cacat:**
  - Angka Aurubis 2.559 kg CO2e/t berlaku untuk ingot timah >99,95% Sn dari pabrik Beerse, data tahun 2024, 100% bahan sekunder. Deklarasinya terbit Oktober 2025, jadi "2025" adalah tahun terbit, bukan tahun data. Sumber: https://www.aurubis.com/dam/jcr:9b7e309e-b876-4ff4-b6a2-8d382132b629/Aurubis_EFD_Tin_2025.pdf
  - Angka ITA 6.632 kg CO2e/t berlaku untuk timah olahan (refined). Saya hanya menemukannya lewat kutipan Aurubis dan halaman ITA TinAI; laporan ITA aslinya tidak terbuka. ITA sudah menerbitkan LCA baru bertahun acuan 2024, jadi angka 2020 bukan lagi yang terbaru. Sumber: https://www.internationaltin.org/?p=34485
  - Produk L1 dan L2 masih harus dimurnikan pihak lain sebelum setara ingot. Emisi pemurnian lanjutan itu tidak dihitung, jadi angka terhindar L1 dan L2 terlalu besar.
  - EF sekunder 2,559 sudah memuat emisi proses pemurnian sekunder. Model lalu mengurangi lagi emisi proses REMIND (66 t). Proses yang sama dihitung dua kali di sisi debit. Arahnya konservatif, tetapi menunjukkan rumusnya tidak punya dasar metodologi.
  - Satuan bercampur: emisi proses "t CO2", emisi terhindar "t CO2e".
- **Status bukti:** TERVERIFIKASI untuk angka dan cakupan Aurubis; TIDAK BISA DICEK untuk laporan ITA asli.
- **Jawaban yang memuaskan:** Sebut satuan fungsional tiap EF, tahun data, dan cakupan (cradle-to-gate). Untuk L1/L2 tambahkan emisi pemurnian lanjutan, atau batasi klaim hanya pada L3.
- **Usaha perbaikan:** kecil sampai sedang.

### K-03 | SEDANG | Batas emisi proses hanya listrik; faktor emisi jaringan lemah (TIDAK DIDUKUNG)

- **Klaim:** "Emisi proses 66 t CO2/tahun" (`content.py:94`); EF jaringan 0,87 t CO2/MWh, "combined margin JAMALI (Kepmen ESDM 163.K/2021, sekunder)" (`model.py:87`).
- **Pertanyaan juri:** Apa saja yang tidak masuk ke 66 ton itu, dan mengapa memakai *combined margin* untuk jejak karbon listrik yang dibeli?
- **Mengapa cacat:**
  - Yang dihitung hanya kWh S0–S3 dan *start-up* (`model.py:242`). Tidak masuk: reagen (NaOH, sulfur, H2SO4), grafit dan krusibel, kipas *baghouse*, pompa vakum dan air pendingin (tidak jelas apakah tercakup di 100 kW), LPG bila kettle berbahan bakar gas (opsi yang disebut di `output.md:161`), angkutan residu B3, dan tungku pembongkaran board di hulu.
  - Kredit Pb sekunder (35 t/tahun) dan kehilangan Al (8,4 t/tahun ke skim) tidak dihitung. Neracanya berat sebelah.
  - *Combined margin* adalah besaran baseline proyek mitigasi (gaya CDM), bukan faktor emisi rata-rata jaringan untuk Scope 2.
  - Nilai 0,87 tidak berhasil saya temukan di sumber resmi. Satu makalah menyebut *combined margin ex-ante* JAMALI 2019 sebesar 0,83. Kepmen ESDM 163.K/HK.02/MEM.S/2021 memang dipakai pihak lain sebagai acuan faktor emisi jaringan (contoh: jaringan Mahakam 1,14). Model sendiri menandai sumbernya "sekunder". Data dasarnya tahun 2019, tujuh tahun sebelum naskah.
  - Intensitas langkah ini saja: 65,8 t ÷ 34,0 t Sn = 1,94 t CO2/t Sn. Itu sudah 76% dari jejak penuh ingot sekunder Aurubis (2,559), padahal produk L2 belum ingot. Energi *start-up* menambah 52% di atas energi distilasi (`output.md:181`) karena utilisasi tungku 3,2%.
- **Status bukti:** TERVERIFIKASI untuk cakupan hitungan (baca kode); TIDAK BISA DICEK untuk nilai 0,87.
- **Jawaban yang memuaskan:** Tabel batas sistem (masuk/tidak masuk), EF jaringan dari publikasi Ditjen Gatrik yang dikutip langsung beserta tahun datanya, dan intensitas t CO2/t Sn sebagai angka utama.
- **Usaha perbaikan:** sedang.

### K-04 | KECIL | Biaya listrik "~US$41/t umpan" tidak cocok dengan kalimat di sebelahnya (SALAH)

- **Klaim:** "Energi S2 efektif 906 kWh/t paduan, termasuk *start-up* kampanye ... Biaya listrik ~US$41/t umpan" (`content.py:92-93`).
- **Mengapa cacat:** US$41,0/t adalah total L3 (S0–S3) TANPA *start-up* (`output.md:161`: 751 + 2.544 + 396 = 3.691 US$/tahun ÷ 90 t). Dengan *start-up*, L2 = 75.626 kWh × Rp1.114,74 ÷ 18.275 = US$4.613/tahun = US$51/t umpan; L3 = US$56/t. Kesimpulan "<1% nilai Sn" tetap benar (0,3%).
- **Status bukti:** TERVERIFIKASI (hitung ulang).
- **Perbaikan:** ganti angka menjadi ~US$51/t (L2). Usaha: kecil.

### K-05 | BESAR | Baku mutu emisi: peraturan yang dikutip tidak berlaku untuk kegiatan ini, dan yang berlaku belum dibaca (TIDAK DIDUKUNG)

- **Klaim:** "*baghouse* dengan target emisi Pb 5 mg/Nm^3 [@permenlh4]" (`content.py:97-98`). Lampiran: "Baku mutu emisi (pembanding terketat)" dan "Lampiran tersebut tidak berhasil kami unduh" (`Lamp-K:12, 18-21`).
- **Pertanyaan juri:** Anda mengutip baku mutu pengolahan BIJIH timah untuk fasilitas pemanfaatan limbah B3 elektronik. Baku mutu mana yang akan ditulis pejabat penerbit persetujuan teknis, dan sudahkah Anda membacanya?
- **Mengapa cacat:**
  - Permen LH 4/2014 hanya mengatur usaha pertambangan (Pasal 4: bijih nikel, bauksit, timah, besi, mineral lain, batubara). Lampiran K mengakuinya, tetapi naskah utama mengutipnya tanpa keterangan itu. Pembaca empat halaman utama akan mengira ada dasar hukum.
  - Lampiran K menulis sendiri bahwa peraturan yang relevan untuk "kegiatan lain" (Kepmen LH 13/1995 Lampiran V-B) tidak berhasil diunduh. Itu pengakuan tertulis bahwa dasar hukum yang berlaku belum dibaca.
  - "Terketat" SALAH. Pembandingnya hanya dua lampiran dari peraturan yang sama. Kesimpulan BAT Uni Eropa untuk produksi timbal dan/atau timah (Keputusan 2016/1032, BAT 96 dan 97: pengumpanan, peleburan, pengeluaran; peleburan ulang, pemurnian, pencetakan) menetapkan debu 2–4 mg/Nm^3 dan Pb ≤1 mg/Nm^3. Target tim (Pb 5; partikulat 150) lima kali lebih longgar untuk Pb dan sekitar 40 kali lebih longgar untuk debu. Sumber: https://www.legislation.gov.uk/eudn/2016/1032/data.htm?view=plain
  - Tidak ada pembanding ke baku mutu pengolahan limbah B3 secara termal (Permen LHK 6/2021).
  - Koreksi O2 10% (`Lamp-K:12`) tidak bisa diterapkan pada udara hisapan kap kettle yang bukan gas pembakaran. Pada O2 mendekati 21%, faktor koreksi (21−10)/(21−O2 terukur) menjadi tak terhingga.
  - *Baghouse* hanya menangkap partikel. SO2 dari sulfur (S1) dan kabut asam (S3) butuh *scrubber*; tidak ada di desain atau anggaran.
- **Status bukti:** TERVERIFIKASI untuk isi Permen LH 4/2014 (Pasal 4, 25, 26, Lampiran III-B, Lampiran V dibaca dari Berita Negara: https://peraturan.go.id/files/bn1535-2014.pdf) dan untuk angka BAT Uni Eropa. PENALARAN SAYA untuk koreksi O2 dan *scrubber*. TIDAK BISA DICEK: angka baku mutu termal Permen LHK 6/2021 (dua kali dicari, lampirannya tidak terbuka) dan NESHAP AS.
- **Jawaban yang memuaskan:** Di naskah utama tulis terus terang: "belum ada baku mutu sektoral untuk pemurnian solder sekunder; baku mutu ditetapkan dalam persetujuan teknis; sebagai target desain dipakai Pb 5 mg/Nm^3 (analogi Permen LH 4/2014 Lampiran III-B)". Baca Kepmen 13/1995 Lampiran V-B dan lampiran emisi Permen LHK 6/2021, lalu hapus kata "terketat" atau buktikan.
- **Usaha perbaikan:** kecil (kalimat) sampai sedang (membaca dua peraturan).

### K-06 | BESAR | Perizinan: istilah usang, daftar tidak lengkap, jadwal tidak realistis (SALAH dan TIDAK DIDUKUNG)

- **Klaim:** Fase 0, bulan 0–3: "persetujuan teknis emisi; izin TPS LB3", CAPEX "~0 (biaya analisis)", gerbang G0 "izin terbit" (`Lamp-L:17`). "Kettle tidak boleh beroperasi sebelum persetujuan teknis emisi dan izin TPS LB3 terbit" (`Lamp-K:93`). Jadwal: konstruksi kettle bertanda di kolom bulan 0–3 dan 3–6 (`Lamp-L:107`).
- **Pertanyaan juri:** "Izin TPS LB3" sudah tidak ada sejak 2021. Izin apa persisnya yang Anda ajukan, ke siapa, berapa lama, dan berapa biayanya?
- **Mengapa cacat:**
  - Sejak PP 22/2021, izin TPS limbah B3 diganti rincian teknis penyimpanan yang diintegrasikan ke Persetujuan Lingkungan. Sumber: dokumen DLHK Provinsi Banten https://dlhk.bantenprov.go.id/storage/dlhk/upload/article/2021/Perubahan_Mekanisme_Pengelolaan_Limbah_B3.pdf dan https://www.hukumonline.com/berita/a/mengenal-aturan-dan-proses-pengelolaan-limbah-b3-era-uu-cipta-kerja-lt614190b13b43b
  - Yang tidak disebut sama sekali: perubahan Persetujuan Lingkungan (adendum AMDAL atau UKL-UPL karena menambah unit peleburan dan pemurnian), persetujuan teknis PENGELOLAAN limbah B3 (pemanfaatan) untuk unit baru, persetujuan teknis air limbah, dan Surat Kelayakan Operasional (SLO). Menurut KLHK, pengelolaan limbah B3 berjalan atas dasar Pertek dan dilengkapi SLO (sumber hukumonline di atas).
  - Waktu: penilaian substansi Pertek saja paling lama 30 hari kerja, ditambah 10 hari kerja perbaikan (Permen LHK 5/2021, via https://pasal.id/peraturan/permen/permen-lhk-no-5-tahun-2021). SLO baru bisa diminta setelah alat pengendali emisi selesai dibangun. Jadi "izin terbit" di bulan ke-3 sebelum kettle dibangun mustahil untuk SLO, dan adendum dokumen lingkungan biasanya makan waktu lebih dari tiga bulan (bagian terakhir: PENALARAN SAYA).
  - Biaya konsultan dokumen lingkungan dan Pertek tidak ada di model. Catatan riset tim sendiri mengakuinya: "biaya konsultan dan dokumen lingkungan (UKL-UPL/AMDAL) tidak terdata" (`research_notes/Data nyata pemurnian solder REMIND/remind_dan_biaya_indonesia.md:149`).
  - Jadwal tidak konsisten: `Lamp-L:17-18` menaruh L1 di bulan 3–6 setelah G0, tetapi `Lamp-L:107` menandai konstruksi kettle sejak bulan 0–3, sebelum gerbang izin.
  - PP 28/2025 (perizinan berbasis risiko, pengganti PP 5/2021) mengubah urutan: Persetujuan Lingkungan diproses paralel dengan Pertek lewat Amdalnet, tetapi emisi dan pengelolaan limbah B3 baru boleh berjalan setelah Pertek terbit. Naskah tidak menyebut PP 28/2025. Sumber: https://www.hukumonline.com/berita/a/mengenal-ulang-persetujuan-lingkungan-dan-amdalnet-pasca-terbitnya-pp-28-2025-lt68f8e764e4566
- **Status bukti:** TERVERIFIKASI (penggantian izin TPS; tenggat Pertek; PP 28/2025). TIDAK BISA DICEK pada sesi ini: apakah unit ini wajib AMDAL atau UKL-UPL menurut Lampiran I Permen LHK 4/2021 (berkas >10 MB tidak terbuka).
- **Jawaban yang memuaskan:** Tabel perizinan: jenis dokumen, dasar hukum, instansi penerbit, perkiraan waktu, biaya, dan posisinya di jalur kritis. Geser G0 atau pisahkan "Pertek terbit" dari "SLO terbit". Masukkan biaya perizinan ke CAPEX Fase 0.
- **Usaha perbaikan:** sedang.

### K-07 | BESAR | "Dijual" atau "diserahkan"? Status hukum dross, kondensat Pb, dan umpan tidak konsisten (SALAH: kontradiksi internal)

- **Klaim A:** "dross ini dijual ke smelter dengan kredit 40% nilai Sn" (`content.py:85`).
- **Klaim B:** "sisanya (skim, dross, slime) diserahkan ke pengelola limbah B3 berizin" (`content.py:95-96`).
- **Klaim C:** dross S1 berstatus "B3, sebagai bahan baku smelter"; kondensat Pb berstatus "produk (payable 70%)" ke "Smelter Pb sekunder atau pabrik aki berizin" (`Lamp-K:67-68`).
- **Pertanyaan juri:** Dross S1 itu sumber pendapatan atau limbah B3 yang Anda bayar untuk diolah? Sebutkan satu perusahaan di Indonesia yang berizin memanfaatkan dross Cu-Sn ber-Pb dan mau membayar 40% nilai Sn.
- **Mengapa cacat:**
  - Dua kalimat di naskah utama saling bertentangan. Di model, dross adalah pendapatan: 370 kg × 12 × 0,40 × US$40.825/t = US$72,5 ribu/tahun (`model.py:318`), atau 13,7% dari ΔPendapatan L2.
  - Bila dross berstatus limbah B3, pembelinya harus pemegang persetujuan pemanfaatan limbah B3 untuk kode itu, diangkut pengangkut berizin dengan manifes elektronik. Catatan riset tim: "Daftar resmi pemegang izin pemanfaatan limbah B3 yang menerima solder dross di Banten dan Jawa Barat: tidak ditemukan" (`remind_dan_biaya_indonesia.md:86`). Dasar harga 40% adalah dealer Tiongkok dan India (`model.py:68-69`), padahal ekspor limbah B3 tunduk pada notifikasi lintas batas.
  - Bila kredit dross nol, NPV L2 turun kira-kira US$72,5 rb × (1 − 0,22) × 5,65 ≈ US$0,32 juta, menjadi sekitar US$1,2 juta. Keputusan tidak runtuh, tetapi angka utama abstrak berubah. (Tornado tim memang menguji 0–0,6; naskah utama tidak menyebut risiko hukumnya.)
  - Kondensat Pb ~99% dengan 0,73% Sn bukan timbal murni niaga. Statusnya "produk" belum punya dasar: tidak ada standar produk yang dirujuk, dan pembelinya tidak bernama.
  - Status umpan sendiri menggantung: kode B107d "dari literatur; perlu dikonfirmasi" (`Lamp-K:14`). Bila solder kasar berstatus limbah B3, penjualan L0 saat ini pun hanya sah ke pemanfaat berizin, dan itu memengaruhi p0.
- **Status bukti:** TERVERIFIKASI (kontradiksi dan hitungan dari file). PENALARAN SAYA untuk konsekuensi hukum pembeli.
- **Jawaban yang memuaskan:** Satu tabel status hukum per aliran: limbah B3 atau produk, kode, penerima bernama atau jenis izinnya, arus uang (masuk/keluar). Selaraskan dua kalimat di naskah utama. Tambahkan satu kalimat: kredit dross bergantung pada adanya pemanfaat domestik berizin; tanpa itu NPV L2 ≈ US$1,2 juta.
- **Usaha perbaikan:** kecil (kalimat) sampai sedang (tabel).

### K-08 | SEDANG | Skim S0 ke "peleburan Al sekunder" tidak realistis; klaim "bukan limbah yang ditimbun" tidak didukung (TIDAK DIDUKUNG)

- **Klaim:** "Setiap aliran keluar dirancang menjadi produk atau umpan smelter lain, bukan limbah yang ditimbun." Skim S0 890 kg/bulan ke "Peleburan Al sekunder atau pengolah B3 berizin" (`Lamp-K:62, 66`).
- **Pertanyaan juri:** Pelebur aluminium mana yang menerima skim berisi 3% Pb?
- **Mengapa cacat:**
  - Skim: Al 702 kg, Sn 29 kg, Pb 27 kg, Cu 51 kg dari 890 kg (`output.md:81`). Kadar Pb 3%. Pb adalah pengotor yang dibatasi ketat pada paduan aluminium; pelebur Al tidak punya alasan menerima, dan tetap perlu izin pemanfaatan limbah B3.
  - Tujuan realistisnya pengolah B3 (stabilisasi dan penimbunan). Artinya 890 kg/bulan = 11,9% massa umpan berakhir ditimbun, dan 8,4 t Al/tahun hilang. Ini bertentangan dengan kalimat pembuka K.4.
  - Pada L2, produk = *crude tin* 2.873 + kondensat 2.951 = 5.824 kg dari 7.500 kg (77,7%). Sisanya 22,3% keluar sebagai residu ber-Pb.
  - Anggaran B3 US$9 ribu/tahun (`Lamp-K:52-53`) tidak dirinci. OPEX variabel juga diberi label "reagen, disposal B3" (`model.py:113`). Tidak jelas pos mana menanggung apa. Uji kasar saya: skim 10,7 t/tahun × Rp4,6–5,2 juta/t (angka riset tim, `remind_dan_biaya_indonesia.md:143`) ≈ US$2,7–3,0 ribu; bila dross ikut dibuang, tambah US$2,4–2,7 ribu. Masih muat, tetapi tanpa ruang untuk uji TCLP, kantong filter, oli pompa, dan stok darurat.
- **Status bukti:** TERVERIFIKASI (angka dari file); PENALARAN SAYA (penerimaan pelebur Al).
- **Jawaban yang memuaskan:** Tulis jujur bahwa skim ditimbun lewat pengolah B3 sampai ada opsi pemulihan Al, cantumkan fraksi massa ke produk (77,7%) sebagai indikator sirkularitas, dan rinci anggaran B3.
- **Usaha perbaikan:** kecil.

### K-09 | SEDANG | Neraca Pb: klaim mutlak tanpa data, dan dihitung untuk rute L3 padahal rekomendasinya L2 (SALAH sebagian)

- **Klaim:** "Sisanya, 74 kg/bulan, keluar lewat aliran ②, ③, dan ⑧. Semuanya diserahkan ke pihak berizin. Tidak ada Pb yang dibuang ke tanah atau air." (`Lamp-K:77-78`). Naskah utama: "sisanya (skim, dross, slime)" (`content.py:96`).
- **Pertanyaan juri:** Berapa kilogram Pb per tahun keluar lewat cerobong, dan di mana angka itu di neraca Anda?
- **Mengapa cacat:**
  - Pada L2 tidak ada S3, jadi tidak ada slime. 29 kg Pb/bulan tetap di dalam *crude tin* 1% Pb yang dijual (`output.md:85`). Yang ke pihak berizin 45 kg, bukan 74 kg. Naskah utama menyebut "slime" untuk level yang tidak punya slime.
  - Neraca menutup 100% karena aliran yang sulit sengaja tidak dimodelkan: debu *baghouse* ("tidak dimodelkan", `Lamp-K:70`), emisi cerobong, endapan Pb di dinding tungku dan kondensor, oli pompa vakum, air cuci lantai (pembersihan basah diwajibkan di `Lamp-K:33`), kantong filter bekas.
  - "Tidak ada Pb ke tanah atau air" adalah klaim mutlak. Debit gas belum diketahui (`Lamp-K:94`), jadi beban emisi Pb (kg/tahun) pada target 5 mg/Nm^3 pun belum bisa dihitung. Tidak ada rujukan ke baku mutu udara ambien Pb (PP 22/2021 Lampiran VII: 2 µg/m^3 rata-rata 24 jam; salinan Setkab https://jdih.setkab.go.id//puu/buka_puu/176367/Lampiran_VII_Salinan_PP_Nomor_22_Tahun_2021.pdf, terbaca lewat hasil pindai yang buruk, jadi cek ulang angkanya).
- **Status bukti:** TERVERIFIKASI (angka dan ketiadaan aliran dari file).
- **Jawaban yang memuaskan:** Neraca Pb untuk L2, satu baris "tidak teralokasi/emisi/debu" dengan rentang perkiraan, dan ganti klaim mutlak dengan "dirancang tanpa pembuangan langsung; beban emisi diukur saat *commissioning*".
- **Usaha perbaikan:** kecil.

### K-10 | BESAR | Bahaya arsin dan stibin tidak ada di register, padahal umpan berisi 10% Al dan As/Sb belum diukur (bahaya terlewat)

- **Klaim:** Register bahaya K.2 (`Lamp-K:31-38`) tidak menyebut AsH3/SbH3. Naskah mengakui "Ag, Sb, Bi, dan As tidak diukur" (`content.py:39-40`) dan Al 9,9% keluar sebagai skim.
- **Pertanyaan juri:** Skim dan dross Anda mengandung aluminium bersama arsen dan antimon yang belum diukur. Apa yang terjadi bila residu itu terkena air cucian lantai atau udara lembap Tangerang?
- **Mengapa cacat:**
  - Senyawa aluminium-arsen dan aluminium-antimon di dross bereaksi dengan uap air menghasilkan gas arsin dan stibin. Catatan berbasis NIOSH: 13 pekerja keracunan, 3 meninggal, saat pemurnian paduan timbal; arsin terbentuk dari uap air yang bereaksi dengan aluminium arsenida di dross. Sumber: https://corpora.tika.apache.org/base/docs/govdocs1/569/569615.html ; panduan pemerintah Inggris mencantumkan pemurnian logam sebagai proses yang dapat membentuk arsin/stibin tanpa sengaja: https://www.gov.uk/government/publications/arsenic-hydride-properties-incident-management-and-toxicology/arsine-and-stibine-general-information
  - Dross aluminium sendiri tergolong berbahaya bila basah (UN 3170): melepas hidrogen, amonia, metana. Sumber: https://cameochemicals.noaa.gov/unna/3170
  - Register K.2 justru mewajibkan pembersihan basah di gudang (`Lamp-K:33`) dan penanganan slime dalam keadaan basah (`Lamp-K:37`). Dross "didinginkan di wadah logam tertutup" (`Lamp-K:35`) tanpa syarat kering dan tanpa pemantauan gas.
  - NaOH pada S1 bertemu sisa Al (37 kg/bulan ke dross, `output.md:82`) juga menghasilkan hidrogen. Di S3, As/Sb di anoda dalam elektrolit asam membuka jalur arsin/stibin kedua.
  - Gejala hemolisis muncul tertunda beberapa jam, jadi tanpa detektor pekerja tidak sadar terpapar.
- **Status bukti:** TERVERIFIKASI (mekanisme dan kasus dari sumber di atas). Besarnya risiko pada umpan ini: TIDAK BISA DICEK sebelum ada assay As/Sb.
- **Jawaban yang memuaskan:** Tambah baris register: skim dan dross disimpan kering, tertutup, berventilasi; larangan kontak air; detektor arsin saat penanganan residu; assay As/Sb (yang memang sudah dijadwalkan untuk alasan ekonomi) dijadikan juga syarat K3 sebelum S0 beroperasi.
- **Usaha perbaikan:** kecil.

### K-11 | SEDANG | S1: kimia reagen dan pengendalian gasnya tidak cocok (TIDAK JELAS)

- **Klaim:** "S1 drossing (~250 °C, Cu6Sn5 lalu NaOH + S) ... SO2/H2S dari penambahan sulfur ... R: LEV + baghouse" (`Lamp-K:35`).
- **Pertanyaan juri:** Alat apa yang menangkap SO2 Anda? *Baghouse* tidak.
- **Mengapa cacat:**
  - Sulfur menyala sendiri di sekitar 230 °C; menaburkannya ke kettle 250–350 °C berarti sebagian terbakar menjadi SO2. *Baghouse* tidak menangkap gas. Tidak ada *scrubber*, tidak ada detektor SO2, tidak ada NAB SO2 yang dirujuk.
  - NaOH meleleh pada 318 °C. Pada ~250 °C ia padat; mekanisme kerjanya pada suhu itu tidak dijelaskan, dan menaikkan suhu bertentangan dengan alasan CALPHAD untuk tetap dekat 250 °C (`content.py:85-86`).
  - Neraca massa tidak memuat reagen ("Reagen (NaOH, S, O) tidak dihitung", `output.md:89`), jadi massa dross kaustik (korosif, B3) lebih besar dari 786 kg/bulan dan belum dianggarkan.
- **Status bukti:** PENALARAN SAYA (sifat sulfur dan NaOH dari pengetahuan umum kimia, belum dicek ulang ke sumber).
- **Perbaikan:** jelaskan urutan suhu S1, tambahkan *scrubber* basa atau batasi dosis sulfur dengan pemantauan SO2, hitung massa reagen ke dross. Usaha: sedang.

### K-12 | BESAR | S2: klaim "tanpa fume Pb terbuka" berlebihan; mode operasi tungku tidak jelas; bahaya utama tungku vakum terlewat (TIDAK DIDUKUNG)

- **Klaim:** "Distilasi berlangsung dalam ruang vakum tertutup tanpa fume Pb terbuka." (`content.py:96-97`). Register: "E: ... tidak ada fume Pb terbuka ... tungku dibuka hanya setelah dingin ... respirator P100 saat memanen kondensat ... UPS untuk kontrol dan pendingin" (`Lamp-K:36`). Darurat: "Katup vakum menutup otomatis (fail-safe). Tungku mendingin dalam keadaan tertutup" (`Lamp-K:86`).
- **Pertanyaan juri:** Tungku 6 t/hari itu kontinu atau batch? Bagaimana logam cair 1.244 °C masuk dan keluar tanpa membuka sistem, dan apa yang mendinginkan dinding tungku selama listrik padam?
- **Mengapa cacat:**
  - Yang tertutup hanya tahap penguapan. Paparan Pb terjadi saat mengumpankan paduan cair, mengeluarkan *crude tin* dan Pb cair, membuka tungku, dan membersihkan kondensor. Kondensat Pb halus di dinding adalah sumber debu Pb paling pekat di seluruh pabrik. Kata "E = eliminasi" di register tidak tepat; ini pengendalian rekayasa.
  - Mode operasi kabur. CAPEX memakai tungku 6 t/hari yang dijalankan 7,8 jam per kampanye (`output.md:177-180`), ciri tungku kontinu. Register K3 menggambarkan tungku batch yang dibuka dan "dipanen" setelah dingin. Bahaya dan pengendaliannya berbeda.
  - Bahaya yang tidak disebut: kebocoran air pendingin ke ruang vakum berisi logam 1.244 °C (ledakan uap); hilangnya sirkulasi air pendingin saat listrik padam (UPS tidak sanggup memutar pompa berjam-jam; perlu genset atau tangki gravitasi); udara masuk saat vakum bocor (uap Pb teroksidasi, grafit terbakar menjadi CO); gas inert pengisi (asfiksia); pelepas tekanan; oli pompa vakum tercemar Pb (limbah B3 baru); 36 kali pemanasan dari dingin per tahun (kelelahan termal krusibel dan pemanas).
  - Pekerjaan paling berisiko (membersihkan kondensor) hanya dilindungi respirator P100 tanpa spesifikasi jenis masker atau faktor proteksi, dan tanpa pembersihan vakum HEPA.
  - Dua operator S2 (`output.md:192`) untuk kampanye 6 jam pemanasan + 7,8 jam distilasi + pendinginan: melewati satu sif. Tidak ada aturan kerja sendirian atau pergantian.
- **Status bukti:** TERVERIFIKASI (ketidakcocokan antar-bagian dari file); PENALARAN SAYA (daftar bahaya tungku vakum).
- **Jawaban yang memuaskan:** Ubah kalimat naskah menjadi "penguapan Pb berlangsung tertutup; paparan tersisa saat pengumpanan, pengeluaran, dan pembersihan dikendalikan dengan ...". Tetapkan mode operasi. Tambah baris bahaya air pendingin, CO, dan daya cadangan.
- **Usaha perbaikan:** kecil (kalimat) sampai sedang (register).

### K-13 | SEDANG | S3: elektrolit "sulfat" dirujuk ke makalah sistem asam fluosilikat; bahaya dan air limbahnya berbeda (TIDAK JELAS)

- **Klaim:** "elektrorefining sulfat (S3)" (`content.py:21`), "Pb mengendap sebagai PbSO4 ... [@yang2025]" (`content.py:60-61`); pustaka yang2025 berjudul "... in a fluosilicic acid system" (`content.py:157-159`). Register hanya menyebut H2SO4 (`Lamp-K:37`).
- **Pertanyaan juri:** Elektrolit Anda asam sulfat atau asam fluosilikat? Lembar data keselamatan mana yang dipegang operator?
- **Mengapa cacat:**
  - Sumber yang dikutip memakai H2SiF6 (bahaya HF/SiF4, fluorida di air limbah). Catatan riset tim sendiri menyebut "spent H2SiF6" (`research_notes/Analisis case ECC MetalFest 2027/case02_ekonomi_pasar_k3.md:188`). Register K3 hanya membahas H2SO4.
  - Elektrolit sulfat untuk timah lazimnya butuh aditif organik (asam kresol- atau fenolsulfonat) agar Sn2+ stabil. Itu bahan toksik yang masuk ke *bleed* dan IPAL. Tidak disebut. (PENALARAN SAYA)
  - *Bleed* elektrolit "kecil" tanpa angka (`Lamp-K:71`). Baku mutu air limbah tidak dirujuk ke peraturan apa pun; persetujuan teknis air limbah tidak ada di daftar izin.
  - Tidak disebut: hidrogen di katoda, arsin/stibin (lihat K-10), debu slime Pb bila mengering.
- **Status bukti:** TERVERIFIKASI (ketidakcocokan sitasi dari file); PENALARAN SAYA (aditif).
- **Perbaikan:** selaraskan elektrolit dengan sitasi, atau ganti sitasi; tambah bahaya dan izin air limbah. Karena L3 bersyarat, cukup satu kalimat jujur. Usaha: kecil.

### K-14 | SEDANG | Pemantauan Pb pekerja: ambang tindakan lemah dan pembandingnya usang (TIDAK DIDUKUNG)

- **Klaim:** "Pekerja dengan Pb darah ≥30 µg/100 ml dipindahkan dari area Pb. Batas ini lebih ketat dari batas pemindahan OSHA (≥60, atau rata-rata ≥50)" (`Lamp-K:45`). "Pada ≥50% NAB, setara action level OSHA 30 µg/m^3" (`Lamp-K:44`). "uji berkala" tanpa frekuensi.
- **Pertanyaan juri:** Anda baru bertindak ketika pekerja sudah menyentuh batas. Di angka berapa Anda mulai bertindak, dan seberapa sering darah diuji?
- **Mengapa cacat:**
  - Pembanding OSHA berasal dari standar tahun 1978. Uni Eropa lewat Directive (EU) 2024/869: batas udara 0,03 mg/m^3; batas biologis 30 µg/100 ml hanya sampai 31 Desember 2028, lalu 15 µg/100 ml; pengawasan medis rinci dimulai di atas 0,015 mg/m^3 atau 9 µg/100 ml. Sumber: https://eur-lex.europa.eu/eli/dir/2024/869/oj
  - Jadi "lebih ketat dari OSHA" benar tetapi menyesatkan; ambang 30 adalah batas hukum Indonesia sendiri, bukan margin keselamatan. Tidak ada ambang tindakan dini di bawah 30.
  - 50% × 0,05 mg/m^3 = 25 µg/m^3, bukan 30 µg/m^3. Kalimat "setara" keliru hitung.
  - Tidak ada: frekuensi uji darah dan udara, ketentuan pekerja perempuan usia subur, kamar mandi dan penatu pakaian kerja (hanya ruang ganti), larangan membawa pulang pakaian kerja.
  - Penulisan zat: Lampiran K menulis "Timbal hitam dan persenyawaan" (`Lamp-K:9`). Peraturan pendahulunya (Permenakertrans 13/2011) menulis "Timah hitam, logam dan persenyawaan anorganik sebagai Pb", NAB 0,05; A3. Kemungkinan salah salin.
- **Status bukti:** TERVERIFIKASI (Directive UE; hitungan 25 vs 30; teks 2011). TIDAK BISA DICEK langsung: lampiran Permenaker 5/2018 (berkas Berita Negara >10 MB tidak terbuka), jadi angka 0,05 dan 30 hanya terkonfirmasi tidak langsung.
- **Perbaikan:** tambah ambang tindakan internal (misalnya 20 µg/100 ml), frekuensi uji, dan ganti kalimat pembanding. Usaha: kecil.

### K-15 | SEDANG | Peraturan K3 yang semestinya ada untuk tungku, bejana, listrik, dan bahan kimia tidak disebut (kelalaian)

- **Klaim:** Dasar regulasi K.1 hanya memuat Permenaker 5/2018, OSHA, dan PP 50/2012 dengan kolom ketentuan "–" (`Lamp-K:9-15`).
- **Pertanyaan juri:** Siapa yang mengesahkan tungku 1.244 °C dan instalasi listrik 100 kW Anda sebelum dipakai?
- **Yang hilang (daftar dari pengetahuan profesi, belum dicek status berlakunya pada sesi ini):** UU 1/1970 Keselamatan Kerja; Permenaker 38/2016 (pesawat tenaga dan produksi, termasuk tanur: pemeriksaan dan pengujian); Permenaker 37/2016 (bejana tekanan dan tangki timbun); Permenaker 12/2015 (K3 listrik); Permenaker 8/2020 (pesawat angkat dan angkut, untuk ladel); Kepmenaker 187/1999 (pengendalian bahan kimia berbahaya: H2SO4, NaOH, sulfur; petugas atau ahli K3 kimia); Permenaker 2/1980 (pemeriksaan kesehatan); Perpres 7/2019 (penyakit akibat kerja, termasuk keracunan timbal); Permenakertrans 8/2010 (APD); Kepmenaker 186/1999 (penanggulangan kebakaran).
- **Bahaya fisik yang juga diatur Permenaker 5/2018 tetapi tidak ada di register:** tekanan panas (ISBB) di sekitar kettle dan tungku, kebisingan pompa vakum dan kipas.
- **Status bukti:** PENALARAN SAYA.
- **Perbaikan:** satu baris tabel "peralatan dan bahan: peraturan dan pengesahan", setelah nomor-nomornya dicek. Usaha: kecil.

### K-16 | SEDANG | Peraturan lingkungan dan tata niaga yang tidak dibahas (kelalaian)

- **Yang hilang:**
  - Karakterisasi residu: uji TCLP dan kode limbah untuk skim, dross, slime, debu *baghouse*. Lampiran K hanya memberi satu kode (B107d) untuk umpan, itu pun "dari literatur" (`Lamp-K:14`).
  - Batas waktu simpan limbah B3, pelaporan berkala, dan kewajiban kontrak langsung dengan pengelola (bukan pengangkut) yang ditegaskan Menteri LH pada Agustus 2026. Tim sudah mencatatnya (`remind_dan_biaya_indonesia.md:125`) tetapi tidak memakainya.
  - Baku mutu udara ambien Pb dan pemantauan di batas pagar; baku mutu air limbah.
  - Tata niaga timah. Klaim L3 "untuk pasar solder kelas LME" (`Lamp-L:20`) tidak menyinggung aturan ekspor timah, yang berubah pada 2026: Permendag 5/2026 dan 6/2026 (diundangkan 26 Maret, berlaku 1 April 2026) mengubah syarat ekspor timah industri menjadi persetujuan ekspor dan laporan surveyor, serta melonggarkan sumber bahan baku. Sumber: https://ekonomi.bisnis.com/read/20260408/44/1965027/kemendag-longgarkan-aturan-ekspor-timah-industri-hingga-batu-bara dan https://industri.kontan.co.id/news/kemendag-terbitkan-permendag-5-dan-6-tahun-2026-pangkas-proses-perizinan-ekspor . Ada juga judul berita Februari 2026 tentang rencana pelarangan ekspor timah; isinya tidak terkonfirmasi. Katoda yang memenuhi BS EN 610 juga belum otomatis bisa diserahkan ke LME tanpa merek terdaftar (PENALARAN SAYA).
- **Status bukti:** TERVERIFIKASI (ketiadaan di file; adanya perubahan aturan ekspor 2026). TIDAK BISA DICEK: isi rinci Permendag terbaru dan kode limbah Lampiran IX PP 22/2021.
- **Perbaikan:** satu paragraf "belum dikaji" yang jujur lebih baik daripada diam. Usaha: kecil.

### K-17 | BESAR | Tema lomba hanya menempel: satu paragraf, tanpa indikator sirkularitas, tanpa tuas rendah karbon

- **Klaim:** Tema ECC "Engineering Low-Carbon and Circular Solutions"; subtema 2 daur ulang logam. Kriteria matriks: "emisi, efisiensi, recovery, sirkularitas" (10%).
- **Pertanyaan juri:** Tunjukkan satu keputusan desain di naskah ini yang diambil KARENA pertimbangan karbon atau sirkularitas, bukan karena NPV.
- **Mengapa cacat:**
  - Abstrak (`content.py:17-27`), kata kunci (`content.py:29`), dan kesimpulan (`content.py:131-136`) tidak memuat satu kata pun tentang emisi, K3, residu, atau sirkularitas. Empat butir kesimpulan semuanya teknis-ekonomi. Brief mewajibkan lingkungan dan K3 dibahas (timbal dan residu B3, fume, energi, keselamatan, regulasi).
  - Seluruh bahasan keberlanjutan ada di satu paragraf 3.2 (`content.py:92-99`), dan satu-satunya angka manfaatnya cacat (K-01, K-02).
  - Tidak ada indikator sirkularitas: fraksi massa menjadi produk (77,7% pada L2), fraksi ke penimbunan B3, nasib Al.
  - Recovery Sn 87,1% dijual sebagai capaian, padahal pada L0 seluruh Sn sampai ke pembeli. Proyek ini memindahkan 11,4% Sn ke dross yang nasibnya belum pasti (K-07).
  - Tidak ada tuas dekarbonisasi. Integrasi panas dengan tungku pembongkaran hanya muncul sebagai kalimat "bila" di lampiran (`output.md:161`). Pilihan kampanye dari dingin menambah 52% energi distilasi dan tidak dibahas sebagai kompromi karbon.
  - Level terpilih (L2) lebih buruk dari L1 pada metrik emisi tim sendiri, tanpa pembahasan.
- **Status bukti:** TERVERIFIKASI (dari file).
- **Jawaban yang memuaskan:** Satu kalimat keberlanjutan di abstrak dan satu butir di kesimpulan; tabel kecil indikator (t CO2/t Sn, % massa ke produk, kg residu B3/t umpan, kWh/t); pengakuan terbuka atas kompromi L1 vs L2.
- **Usaha perbaikan:** sedang (ruang kata terbatas).

### K-18 | SEDANG | *Baghouse* belum diukur, belum dihargai, dan urutan pembangunannya bertentangan (TIDAK DIDUKUNG)

- **Klaim:** "Debit gas dan kadar Pb di inlet baghouse belum diketahui. Keduanya diukur saat commissioning L1, lalu dipakai untuk menentukan ukuran baghouse bersama S0–S1 sebelum S2 dibangun." (`Lamp-K:94`). Tetapi S0 dan S1 dikendalikan dengan "LEV + baghouse" (`Lamp-K:34-35`).
- **Pertanyaan juri:** Kettle L1 dijalankan dulu untuk mengukur gas, baru *baghouse* ditentukan ukurannya. Selama pengukuran itu fume Pb ke mana?
- **Mengapa cacat:**
  - Urutan itu berarti *commissioning* kettle berlangsung sebelum alat pengendali emisi final ada, padahal Pertek emisi meminta desain alat pengendali di muka dan SLO meminta alatnya sudah terbangun.
  - Harga *baghouse* tidak pernah ditemukan tim: "Tidak ditemukan harga baghouse yang sesuai" (`research_notes/Data nyata pemurnian solder REMIND/capex_opex_peralatan.md:104`). CAPEX L1 US$120 ribu adalah "asumsi tim" (`output.md:74`) tanpa rincian pos pengendali emisi.
  - "Debu baghouse dikembalikan ke kettle S0" (`Lamp-K:70`): debu oksida halus tidak larut ke lelehan 250–350 °C tanpa reduktor; ia kembali menjadi skim dan sebagian terhisap lagi. Penanganan debu ini adalah tugas paparan tertinggi dan tidak ada di register.
- **Status bukti:** TERVERIFIKASI (dari file); PENALARAN SAYA (perilaku debu).
- **Perbaikan:** tentukan ukuran awal dari laju hisap kap standar (perkiraan teknik), beri pos CAPEX tersendiri, ukur ulang saat *commissioning* untuk verifikasi, bukan untuk desain. Usaha: sedang.

### K-19 | SEDANG | Sisa organik dan flux di umpan tidak dianggap sumber emisi (bahaya terlewat)

- **Klaim:** Umpan adalah solder dari tungku pembongkaran board yang memakai flux; "oksida dan kloridanya masuk ke slag" (`content.py:43-44`). Register S0 hanya menyebut "Fume Pb/Sn; percikan logam cair" (`Lamp-K:34`).
- **Pertanyaan juri:** Solder kasar Anda membawa sisa resin berbromin dan flux klorida. Apa yang keluar dari kettle saat itu dipanaskan ke 350 °C?
- **Mengapa cacat:** Sisa resin dan flux dapat melepas HCl, klorida logam yang mudah menguap, senyawa organik, dan asap saat dilelehkan ulang; klorida juga terbawa ke tungku vakum. Tidak ada langkah pemeriksaan atau pembersihan umpan, dan parameter HCl/TVOC yang ada di baku mutu acuan tim sendiri (`Lamp-K:12`) tidak dikaitkan ke sumbernya.
- **Status bukti:** PENALARAN SAYA.
- **Perbaikan:** satu baris register dan satu kalimat tentang inspeksi umpan. Usaha: kecil.

### K-20 | KECIL | Tanggap darurat: skenario kurang dan satu pilihan pemadam keliru

- **Klaim:** "Kebakaran di area kettle: Pakai APAR kelas D atau serbuk kering" (`Lamp-K:85`); lima skenario (`Lamp-K:84-88`).
- **Mengapa cacat:** Sn dan Pb cair bukan kebakaran logam kelas D. Kebakaran yang mungkin: sulfur, oli pompa, listrik, LPG. Skenario yang tidak ada: kantong filter robek (lepasan debu Pb), lepasan SO2, arsin, hilangnya air pendingin tungku, logam cair tumpah dari kettle bocor (bak penampung), paparan masyarakat sekitar. "Pb darah ≥30" bukan keadaan darurat melainkan hasil surveilans. Bak cuci mata hanya disebut di area kettle, tidak di S3.
- **Status bukti:** PENALARAN SAYA.
- **Perbaikan:** kecil.

### K-21 | KECIL | Lokasi, tata ruang, dan masyarakat sekitar tidak dibahas

- **Mengapa cacat:** Catatan riset menempatkan fasilitas di Tigaraksa/Cikupa, Kab. Tangerang. Naskah tidak menyebut jarak ke permukiman, kesesuaian tata ruang untuk kegiatan peleburan ber-Pb, atau pemantauan tanah dan udara di batas pagar. Pemeriksa lingkungan akan menanyakannya lebih dulu daripada NPV.
- **Status bukti:** PENALARAN SAYA.
- **Perbaikan:** satu kalimat batasan kajian. Usaha: kecil.

### K-22 | SEDANG | *Toll refining* dijual sebagai keuntungan di naskah utama tanpa konsekuensi lingkungannya

- **Klaim:** "Utilisasi tungku S2 hanya 3,2%, sehingga kapasitas sisanya dapat dijual sebagai jasa *toll refining*." (`content.py:127-128`). "Jasa ini tidak butuh CAPEX tambahan untuk S2." (`Lamp-L:121`).
- **Pertanyaan juri:** Mengisi tungku dari 3% ke 100% berarti 30 kali lipat timbal lewat pabrik Anda. Izin, *baghouse*, dan gudang B3 mana yang sudah dihitung untuk itu?
- **Mengapa cacat:** Lampiran L mengakui perlu izin mengolah limbah B3 pihak ketiga (`Lamp-L:125-127`), tetapi naskah utama tidak. Menerima limbah B3 pihak lain mengubah kelas kegiatan menjadi jasa pengelolaan limbah B3, dengan beban emisi, residu, dan penyimpanan yang naik sebanding. "Tanpa CAPEX tambahan" hanya benar untuk tungku, tidak untuk pengendali emisi, kettle S0–S1, dan gudang.
- **Status bukti:** TERVERIFIKASI (dari file); PENALARAN SAYA (kelas izin).
- **Perbaikan:** tambahkan "setelah izin jasa pengelolaan limbah B3 terbit" di kalimat naskah utama. Usaha: kecil.

---

## B. Sudah diperiksa, kokoh

- **Permen LH 4/2014:** judul, Berita Negara 2014 No. 1535, dan angka Lampiran III-B (partikulat 150; SO2 800; NOx 750; NH3 0,5; HCl 5; Sn 5; Pb 5; TVOC 5 mg/Nm^3; opasitas 20%; 25 °C, 1 atm, O2 10%) persis seperti `Lamp-K:12`. Lampiran V (Pb 12; Sb 8; As 8; Cd 8; partikel 350) persis seperti `Lamp-K:13`. Pasal 26 memang menyatakan Kepmen 13/1995 Lampiran V-A/V-B tidak berlaku hanya bagi pertambangan. Label "kegiatan baru" untuk bagian B sesuai Pasal 25. Dibaca dari https://peraturan.go.id/files/bn1535-2014.pdf
- **PP 22/2021:** judul benar; status "Berlaku", tidak ada perubahan atau pencabutan yang tercatat; mencabut PP 101/2014. Sumber: https://peraturan.bpk.go.id/Details/161852/pp-no-22-tahun-2021
- **Permen LHK 6/2021:** ada, judul benar, status "Berlaku" (BN 2021 No. 294). Tidak ditemukan Permen LH 2025–2026 yang menggantinya. Sumber: https://peraturan.bpk.go.id/Details/211000/permen-lhk-no-6-tahun-2021
- **Permenaker 5/2018:** judul benar, status berlaku, mencabut Permenakertrans 13/2011. Sumber: https://jdih.kemnaker.go.id/peraturan/detail/1546/peraturan-menteri . NAB Pb 0,05 mg/m^3 konsisten dengan peraturan pendahulu; nilai 30 µg/100 ml tidak terbuka langsung (lihat K-14).
- **Angka EF:** 6.632 dan 2.559 kg CO2e/t memang ada di sumber yang disebut (cakupannya yang bermasalah, K-02).
- **Aritmetika:** emisi proses, emisi terhindar, dan 97,5% Pb ke kondensat (2.929/3.003) terhitung ulang benar.
- **Prinsip yang benar di Lampiran K:** larangan air pada logam cair, alat dikeringkan dan dipanaskan dahulu, penyerahan residu hanya ke pihak berizin dengan manifes elektronik, tanggul 110% untuk elektrolit, pengakuan bahwa *toll refining* butuh izin terpisah, dan pengakuan bahwa Permen LH 4/2014 tidak berlaku langsung.
- **Anggaran pembuangan B3:** orde besarnya masuk akal terhadap tarif Rp4.000/kg + angkut (uji kasar di K-08).

---

## C. Skor

| Kriteria | Skor | Alasan |
|---|---|---|
| Keberlanjutan & kesesuaian tema (10%) | 50/100 | Satu-satunya angka manfaat iklim tidak dihitung terhadap baseline dan memakai faktor emisi pada produk yang salah, sementara abstrak dan kesimpulan tidak menyebut keberlanjutan sama sekali. Nilai tertolong oleh adanya neraca energi yang terhitung, label "indikatif", dan lampiran K3 yang mengakui keterbatasannya. |
| Kelayakan & implementasi, sisi safety/operasional (15%) | 58/100 | Register bahaya per unit dan pemantauan Pb ada dan sebagian besar arahnya benar, tetapi bahaya paling mematikan (arsin/stibin, air pendingin tungku vakum, SO2) terlewat dan mode operasi S2 tidak jelas. Jalur perizinan memakai istilah usang, tanpa SLO dan dokumen lingkungan, dengan jadwal tiga bulan yang tidak bisa dipertahankan. |

## D. Tiga pertanyaan paling mematikan

1. Pada L0 solder kasar Anda juga didaur ulang oleh pembelinya. Jadi berapa ton CO2e yang terhindar KARENA proyek ini, dan mengapa menurut tabel Anda sendiri L1 lebih "hijau" daripada L2 yang Anda rekomendasikan?
2. Skim dan dross Anda berisi aluminium bersama arsen dan antimon yang belum pernah diukur, lalu Anda mewajibkan pembersihan basah. Apa rencana Anda terhadap gas arsin, yang sudah pernah menewaskan pekerja pemurnian timbal?
3. Dross S1 Anda catat sebagai pendapatan US$72 ribu per tahun sekaligus sebagai limbah B3 yang "diserahkan ke pengelola berizin". Yang mana, siapa penerimanya di Indonesia, dan izin apa yang ia pegang?

## E. Yang tidak sempat atau tidak bisa diperiksa

- Lampiran Permenaker 5/2018 (NAB dan IPB Pb) tidak terbuka langsung; berkas Berita Negara >10 MB.
- Lampiran I Permen LHK 4/2021 (wajib AMDAL atau UKL-UPL untuk unit ini) tidak terbuka; berkas >10 MB.
- Kode limbah Lampiran IX PP 22/2021 untuk residu peleburan Pb/Sn dan kebenaran kode B107d.
- Angka baku mutu emisi pengolahan termal di Permen LHK 6/2021; angka NESHAP AS untuk Pb sekunder. (Angka BAT Uni Eropa sudah terverifikasi, lihat K-05.)
- Nilai resmi faktor emisi JAMALI 0,87 dan isi Kepmen ESDM 163.K/2021.
- Laporan LCA ITA asli (tahun acuan 2020 dan pembaruan 2024).
- Isi rinci Permendag 5/2026 dan 6/2026 (kadar Sn minimum, kewajiban bursa, perlakuan timah sekunder).
- Nilai BEI timbal ACGIH terkini (pencarian hanya mengembalikan nilai lama 30 µg/dL), sehingga tidak dipakai di K-14.
- Status berlaku tiap peraturan K3 di K-15.
- PDF jadi dan pratinjau halaman tidak dibuka; audit ini berdasar teks sumber (`content.py`), lampiran K dan L, serta model.
