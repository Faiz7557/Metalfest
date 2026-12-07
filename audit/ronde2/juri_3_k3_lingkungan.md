# Audit Ronde 2 Juri 3: K3, Lingkungan, Regulasi, dan Keberlanjutan (Case 02)

Tanggal audit: 7 Desember 2026. Auditor berperan sebagai juri lawan. Hanya membaca; satu-satunya file yang ditulis adalah laporan ini.

Bahan yang diperiksa:
- Naskah final PDF `paper/output/Pemurnian Bertahap Solder Sn-Pb ... Engineering Case Competition.pdf` (27 halaman: isi hlm. 1–4, pustaka hlm. 5–7, Lampiran A hlm. 8–10, B hlm. 11, E hlm. 13–14, F hlm. 15–16, J hlm. 20–21, K hlm. 21–24, L hlm. 24–27).
- `paper/script/content.py` (disingkat `content.py`), `EA/lampiran/Lampiran_K_K3_lingkungan.md` (`Lamp-K`), `EA/lampiran/Lampiran_L_peta_jalan.md` (`Lamp-L`), `model/case02_model.py` (`model.py`), `model/angka_naskah.json`.
- Laporan ronde 1: `audit/juri_3_k3_lingkungan.md`.

Arti status bukti:
- TERVERIFIKASI (sumber) = teks peraturan atau dokumen resmi dibuka pada sesi ini.
- TERVERIFIKASI (model) = dihitung ulang atau dibaca langsung dari file model dan naskah.
- DUGAAN = penalaran profesi; belum dicek ke sumber primer pada sesi ini.

---

## 1. Ringkasan

Naskah ronde 2 memperbaiki tiga cacat terbesar ronde 1. Klaim emisi Sn primer terhindar dihapus dan diganti emisi tambahan terhadap L0 (Lampiran E, hlm. 14). Status *dross* kini konsisten: limbah B3, diserahkan ke pemanfaat berizin, dengan skenario berbiaya di Tabel 3. Bahaya arsin/stibin kini masuk register dan naskah utama. Masalah yang tersisa ada di perizinan. Unit ini kemungkinan besar masuk daftar wajib AMDAL untuk semua besaran ("industri peleburan timah hitam", Permen LHK 4/2021), padahal peta jalan menjadwalkan seluruh persetujuan terbit di bulan ke-3. Naskah utama juga salah menyebut nama izin operasinya ("Sertifikat Laik Operasi"), dan indikator sirkularitas "86% logam umpan" sebenarnya hanya menghitung Sn+Pb.

| Tingkat | Temuan baru (K2-) | Temuan ronde 1 yang belum selesai (MASIH ADA + SEBAGIAN) |
|---|---|---|
| FATAL | 0 | 0 |
| BESAR | 1 | 1 (K-06) |
| SEDANG | 4 | 12 |
| KECIL | 5 | 3 |

Status 22 temuan ronde 1: SELESAI 5, SEBAGIAN 10, MASIH ADA 6, TIDAK RELEVAN LAGI 1.

---

## 2. Status temuan ronde 1

| ID | Tingkat r1 | Status | Bukti di naskah baru |
|---|---|---|---|
| K-01 Emisi terhindar tanpa baseline | BESAR | **SELESAI** | Lampiran E.1 (hlm. 14): "Emisi dihitung tambahan terhadap L0 ... Tidak ada klaim emisi Sn primer terhindar". `model.py:316-319` (docstring `emisi`). Naskah utama hlm. 4 hanya memuat intensitas. |
| K-02 EF Sn pada satuan fungsional salah | BESAR | **TIDAK RELEVAN LAGI** | EF Sn primer/sekunder (6.632; 2.559) tidak lagi dipakai di PDF maupun model (grep di teks PDF: tidak ada). |
| K-03 Batas emisi hanya listrik; EF jaringan lemah | SEDANG | **SEBAGIAN** | Satuan kini konsisten (t CO2). Batas sistem "hanya dari listrik" disebut di E.1 (hlm. 14), dan EF 0,87 diberi label "asumsi ... belum terverifikasi" (Lampiran A, hlm. 9). Belum ada daftar apa saja yang tidak dihitung (reagen, angkutan residu, pompa vakum, air pendingin). Naskah utama hlm. 4 tidak menyebut bahwa angkanya hanya emisi listrik tambahan. Catatan: nilai 0,87 sebenarnya bisa diverifikasi (lihat K2-05). |
| K-04 Biaya listrik US$41/t | KECIL | **SEBAGIAN** | Angka di naskah utama diganti "0,3% nilai Sn" (hlm. 4; benar, basis Sn umpan, `model.py:1258`). Lampiran E (hlm. 13) masih menulis "Biaya listrik total US$38,6/t umpan (L3)". Angka itu belum memasukkan *start-up* 21.600 kWh/th. Dengan *start-up*: 78.605 kWh × Rp1.114,74 ÷ 18.275 = US$4.795/th = US$53/t umpan. Kata "total" menyesatkan. |
| K-05 Baku mutu emisi | BESAR | **SEBAGIAN** (turun ke SEDANG) | Naskah utama kini jujur: "mengacu baku mutu sektor tambang [18]" (hlm. 4). Koreksi O2 10% sudah dibuang dari K.1. Yang tersisa: (a) "angka terketat yang terverifikasi" masih tertulis (`Lamp-K:18`, hlm. 22); (b) baku mutu yang berlaku untuk kegiatan non-tambang (Kepmen LH 13/1995 Lampiran V-B) masih belum dikutip; (c) SO2 dari sulfur tetap tanpa *scrubber* (lihat K-11). |
| K-06 Perizinan | BESAR | **SEBAGIAN** (tetap BESAR, diperberat K2-01) | "Izin TPS LB3" sudah hilang. Perubahan Persetujuan Lingkungan, Pertek emisi, dan SLO sudah muncul (K.1 hlm. 22; L.1 hlm. 25). Jadwal sudah konsisten: konstruksi bulan 3–6 sesudah G0, operasi bulan 6 sesudah SLO. Yang masih kurang: jenis dokumen lingkungan "belum dicek ke daftar wajib AMDAL" (hlm. 22), padahal daftarnya kemungkinan mewajibkan AMDAL (K2-01). Pertek pengelolaan limbah B3 dan Pertek air limbah tidak ada (K2-03). Biaya perizinan masih "biaya analisis" (hlm. 25). PP 28/2025 tidak disebut. Nama SLO salah (K2-02). |
| K-07 Dross dijual atau diserahkan | BESAR | **SELESAI** | Naskah utama hlm. 2: "Dross S1 diserahkan ke pemanfaat limbah B3 berizin [13] dengan kompensasi ... skenario tanpa kompensasi berbiaya Rp4.900/kg ditampilkan berdampingan"; Tabel 3 (hlm. 3) memuat baris "NPV, dross B3"; abstrak menyebut penurunan ambang 2,4 poin. Sisa kecil: belum ada pemanfaat domestik yang bernama, dan sumber harga kompensasi lemah (K2-10). |
| K-08 Skim ke pelebur Al | SEDANG | **SEBAGIAN** | Kalimat "bukan limbah yang ditimbun" sudah hilang. Tujuan skim masih "peleburan Al sekunder atau pengolah limbah B3 berizin" (K.4, hlm. 24), tanpa bukti ada pelebur Al yang mau menerima skim ber-Pb 3%. |
| K-09 Neraca Pb | SEDANG | **SEBAGIAN** | Neraca kini untuk L2: masuk 3.003, kondensat 2.814 (93,7%), sisa 189 = skim 27 + dross 136 + crude tin 26 kg/bulan. Saya cocokkan dengan Lampiran B.1 (hlm. 11): **benar**. Kata "slime" untuk L2 sudah hilang. Klaim mutlak "Tidak ada Pb yang dibuang ke tanah atau air" (hlm. 24) masih ada. Debu *baghouse* masih "tidak dimodelkan", dan beban Pb lewat cerobong tidak diperkirakan. |
| K-10 Arsin/stibin | BESAR | **SELESAI** | Register K.2 punya baris khusus penyimpanan skim/dross: tanpa pembersihan basah, ruang kering, detektor gas, assay As/Sb sebelum operasi (hlm. 22–23). Naskah utama hlm. 4: "Dross ber-Al yang basah dapat melepaskan arsin dan stibin, sehingga disimpan kering". Assay As/Sb dijadikan gerbang Fase 0 (L.2 prioritas 4, hlm. 26). Sisa kecil: jenis detektor (sensor arsin tingkat ppb) dan H2 dari NaOH + Al di S1 belum dirinci. |
| K-11 S1: SO2 dan NaOH | SEDANG | **MASIH ADA** | Register S1 masih "SO₂/H₂S dari sulfur ... R: kap isap + baghouse" (hlm. 22). *Baghouse* tidak menangkap gas. Massa reagen masih tidak dihitung (B.1 hlm. 11: "Reagen (NaOH, S, O) tidak dihitung"), meskipun biaya B3 diberi catatan "batas bawah" (hlm. 8). |
| K-12 S2: klaim tertutup, mode operasi, bahaya tungku vakum | BESAR | **SEBAGIAN** (turun ke SEDANG) | Klaim naskah utama sudah dikoreksi: "Paparan Pb tertinggi terjadi saat pengumpanan dan pembersihan kondensor" (hlm. 4). Label "E" sudah hilang dari register S2. Mode operasi kini jelas: kampanye dari dingin, 3×/bulan (E.2, hlm. 14). Yang masih ada: kebocoran air pendingin ke ruang vakum, CO dari grafit, gas inert, oli pompa ber-Pb, dan "UPS untuk ... pendingin" (hlm. 23), padahal UPS tidak sanggup memutar pompa pendingin berjam-jam. Pengaturan sif ternyata lebih buruk dari dugaan (K2-06). |
| K-13 Elektrolit sulfat vs fluosilikat | SEDANG | **SELESAI** | S3 kini dirujuk ke [7] GB 50919 dan [8] Kim (asam sulfat) (hlm. 2). [33] Yang 2025 hanya dipakai untuk partisi Bi, dengan keterangan "partisi pada elektrolit sulfat belum terverifikasi" (hlm. 18). |
| K-14 Pemantauan Pb pekerja | SEDANG | **MASIH ADA** | K.3 (hlm. 23) tidak berubah: "Pada ≥50% NAB, setara action level OSHA" (50% × 0,05 = 25 µg/m³, OSHA AL = 30); "lalu berkala" tanpa frekuensi; tidak ada ambang tindakan dini di bawah 30 µg/100 ml; Directive (EU) 2024/869 tidak dirujuk; ketentuan pekerja perempuan usia subur dan penatu pakaian kerja tidak ada. |
| K-15 Peraturan K3 alat dan bahan | SEDANG | **MASIH ADA** | K.1 (hlm. 21–22) masih hanya memuat Permenaker 5/2018, OSHA, dan PP 50/2012. Pengesahan tungku/bejana/listrik/pesawat angkat dan pengendalian bahan kimia berbahaya belum disebut. |
| K-16 Karakterisasi residu, simpan, ambien, ekspor | SEDANG | **SEBAGIAN** | Ekspor sudah dicatat sebagai risiko regulasi (J.2, [35]). Kode limbah dross diakui "belum dikonfirmasi" (hlm. 22). Belum ada: uji TCLP, batas waktu simpan (K2-07), baku mutu udara ambien Pb, dan pemantauan di batas pagar. Berita KLH Agustus 2026 [22] dipakai hanya untuk tarif, tidak untuk kewajiban kontrak dengan pengelola. |
| K-17 Tema keberlanjutan | BESAR | **SEBAGIAN** (turun ke SEDANG) | Kini ada subbab 3.4 berisi intensitas energi dan CO2 serta indikator sirkularitas, dan satu kalimat sirkularitas di kesimpulan (hlm. 4). Abstrak dan kata kunci masih tidak memuat apa pun tentang emisi, K3, atau sirkularitas. Indikator "86% logam umpan" salah label (K2-04). Tidak ada tuas dekarbonisasi di naskah utama; umpan panas dari ST1 hanya disebut di Lampiran E (hlm. 14). |
| K-18 Baghouse | SEDANG | **MASIH ADA** | "debit gas ... diukur saat commissioning L1, lalu dipakai untuk menentukan ukuran baghouse bersama sebelum S2 dibangun" (K.6 butir 3, hlm. 24). Ukuran *baghouse* L1 tetap tidak jelas, padahal SLO menuntut alat pengendali sudah terbangun sebelum L1 beroperasi. Belum ada pos CAPEX *baghouse*. Debu *baghouse* masih "dikembalikan ke kettle S0". |
| K-19 Sisa organik/flux di umpan | SEDANG | **MASIH ADA** | Register S0 tidak berubah (hlm. 22). |
| K-20 Tanggap darurat | KECIL | **SEBAGIAN** | Skenario "detektor gas berbunyi" sudah ditambah, dan larangan air pada dross ber-Al sudah ada (hlm. 24). "APAR kelas D" untuk area *kettle* masih ada. "Pb darah ≥30" masih dicatat sebagai keadaan darurat. Skenario kantong filter robek, lepasan SO2, dan hilangnya air pendingin tungku belum ada. |
| K-21 Lokasi dan masyarakat sekitar | KECIL | **MASIH ADA** | Tidak ada kata Tangerang, permukiman, tata ruang, atau ambien di PDF. |
| K-22 *Toll refining* | SEDANG | **SELESAI** | *Toll refining* sudah keluar dari naskah utama. L.4 (hlm. 26) mensyaratkan "perizinan berusaha pengolahan limbah B3 milik pihak lain", dan pendapatannya tidak dihitung. Sisa: istilah izinnya keliru (K2-09). |

---

## 3. Temuan baru

### K2-01 | BESAR | Unit ini kemungkinan wajib AMDAL untuk semua besaran; G0 di bulan ke-3 tidak dapat dipertahankan (TIDAK DIDUKUNG)

- **Klaim:** "jenis dokumen (AMDAL atau UKL-UPL) ditentukan saat penapisan | belum dicek ke daftar wajib AMDAL" (K.1, hlm. 22; `Lamp-K:12`). Fase 0 bulan 0–3: "perubahan Persetujuan Lingkungan dan Persetujuan Teknis emisi", CAPEX "biaya analisis", G0 bulan 3: "persetujuan terbit" (L.1, hlm. 25; `Lamp-L` tabel L.1).
- **Pertanyaan juri:** Unit Anda memurnikan Pb sampai 34 t/tahun kondensat ~99% Pb. Daftar wajib AMDAL menulis "semua besaran industri peleburan timah hitam". Bagaimana AMDAL baru, atau adendum ANDAL dan RKL-RPL, bisa selesai dan terbit dalam tiga bulan, sekaligus dengan assay dan penawaran harga?
- **Mengapa cacat:**
  - Lampiran I Permen LHK 4/2021, baris 5, KBLI 24202 "Industri Pembuatan Logam Dasar Bukan Besi". Kolom skala wajib AMDAL berbunyi "Semua besaran industri peleburan timah hitam". Kolom UKL-UPL berbunyi "sesuai besaran di multisektor, selain industri peleburan timah hitam". Kategori A.
  - Pada daftar yang sama, baris 61 mewajibkan AMDAL untuk semua besaran pada pemanfaatan aki bekas lewat peleburan timbal. Baris 55 juga mewajibkan AMDAL untuk semua besaran pada jasa pengelolaan limbah B3 yang menggabungkan dua kegiatan atau lebih. Pola daftar ini jelas: unit yang melelehkan dan memisahkan Pb dianggap berdampak penting.
  - Rute L2 menghasilkan 2.835 kg kondensat Pb per bulan (B.1, hlm. 11). Secara fungsi, ini peleburan dan pemurnian timah hitam. Pejabat penapisan hampir pasti mengarah ke baris itu.
  - Bila AMDAL wajib, tiga bulan tidak realistis. Waktu penilaian saja (uji kelayakan ANDAL dan RKL-RPL) sudah memakan puluhan hari kerja, di luar penyusunan dokumen, pengumpulan data rona awal, dan konsultasi publik (DUGAAN untuk durasi total; perkiraan profesi 6–12 bulan).
  - Biaya AMDAL tidak ada di CAPEX Fase 0. Hanya tertulis "biaya analisis" (hlm. 25).
  - Gerbang G0 mensyaratkan "persetujuan terbit" (hlm. 25). Jadi seluruh jadwal L1 (operasi bulan 6), G1 (bulan 9), dan asumsi masa naik produksi di model ikut bergeser.
- **Sumber:** Permen LHK 4/2021 Lampiran I, salinan PDF di https://sdmhutkadipaten.bp2sdm.kehutanan.go.id/wp-content/uploads/2022/05/PERMEN-LHK-NO.-4-TAHUN-2021-PERMENHUT-DAFTAR-USAHA-WAJIB-AMDAL-1_2.pdf. Baris 5 ada di bagian perindustrian; baris 55–63 ada di hlm. 272–275 salinan itu.
- **Status bukti:** TERVERIFIKASI (sumber) untuk isi daftar. DUGAAN untuk dua hal: bahwa unit ini akan digolongkan sebagai "peleburan timah hitam", dan berapa lama AMDAL berjalan. Status berlaku Permen LHK 4/2021 sesudah PP 28/2025 tidak saya cek ulang.
- **Perbaikan yang memuaskan:** Cantumkan baris daftar itu di K.1 dan nyatakan skenario terburuk: AMDAL atau adendum. Geser G0 menjadi rentang (bulan 3 bila UKL-UPL, bulan 9–12 bila AMDAL), masukkan biaya dokumen lingkungan dan Pertek ke CAPEX Fase 0, dan uji pengaruh penundaan 6–9 bulan pada NPV. Opsi lain yang juga sah: jelaskan mengapa unit ini tidak tergolong peleburan timah hitam, misalnya karena Pb bukan produk utama, lalu akui bahwa penapisan bisa berkata lain.
- **Usaha:** sedang.

### K2-02 | SEDANG | Nama izin operasi salah: "Sertifikat Laik Operasi" (SALAH)

- **Klaim:** "Unit ini memerlukan perubahan Persetujuan Lingkungan dan Sertifikat Laik Operasi emisi [13]" (naskah utama hlm. 4; `content.py:149-150`). "lalu Sertifikat Laik Operasi (SLO) sebelum operasi" (K.1, hlm. 22; `Lamp-K:13`).
- **Pertanyaan juri:** Dokumen persisnya apa? "Sertifikat Laik Operasi" adalah istilah instalasi tenaga listrik. Dokumen yang dikeluarkan otoritas lingkungan untuk alat pengendali emisi namanya lain.
- **Mengapa cacat:**
  - PP 22/2021 Pasal 1 angka 94: "Surat Kelayakan Operasional yang selanjutnya disingkat SLO adalah surat yang memuat pernyataan pemenuhan ... standar Perlindungan dan Pengelolaan Lingkungan Hidup". Istilah "Sertifikat Laik Operasi" tidak ada di Pasal 1 PP itu.
  - Singkatannya sama-sama SLO, jadi kekeliruannya mudah terjadi. Tetapi ini satu-satunya nama izin selain Persetujuan Lingkungan di naskah utama, dan juri regulasi akan langsung melihatnya. Rekomendasi ronde 1 (K-06) sudah memakai nama yang benar.
  - Ironisnya, tungku 100 kW dan instalasi listrik baru memang memerlukan Sertifikat Laik Operasi ketenagalistrikan (DUGAAN; rezim ESDM, tidak saya cek). Izin itu tidak disebut, sehingga pembaca bisa mengira dua izin yang berbeda adalah satu.
  - Ketentuan teknis SLO lingkungan ada di Permen LHK 5/2021, yang tidak dikutip.
- **Sumber:** https://pasal.id/peraturan/pp/pp-no-22-tahun-2021/pasal-1 (angka 93: Persetujuan Teknis; angka 94: SLO).
- **Status bukti:** TERVERIFIKASI (sumber).
- **Perbaikan:** Ganti dengan "Surat Kelayakan Operasional (SLO) untuk instalasi pengendali emisi". Bila ruang cukup, tambahkan Permen LHK 5/2021.
- **Usaha:** kecil.

### K2-03 | SEDANG | Izin pengelolaan limbah B3 dan air limbah untuk unit baru tidak ada di daftar dan jadwal (TIDAK DIDUKUNG)

- **Klaim:** Naskah utama menyebut perizinan hanya "perubahan Persetujuan Lingkungan dan Sertifikat Laik Operasi emisi" (hlm. 4). K.1 membahas Pertek emisi dan penyimpanan B3 (hlm. 22). *Bleed* elektrolit S3: "air limbah; baku mutu di Persetujuan Teknis" (K.4, hlm. 24). Fase 0 hanya memuat "Persetujuan Teknis emisi" (hlm. 25).
- **Pertanyaan juri:** Board TV adalah limbah B3 elektronik. Solder kasar Anda adalah hasil antara dari pemanfaatan limbah itu. Apakah Pertek pemanfaatan limbah B3 REMIND sudah mencakup peleburan ulang dan distilasi Pb? Bila belum, kapan perubahannya diajukan? Dan Pertek air limbah untuk S3 ada di gerbang mana?
- **Mengapa cacat:**
  - Kode B107d mencakup limbah elektronik termasuk PCB (lampiran peraturan daerah yang mengutip daftar nasional). Dengan begitu, unit pemurnian adalah perluasan proses pemanfaatan limbah B3. PP 22/2021 Pasal 1 angka 89 mendefinisikan pemanfaatan sebagai "penggunaan kembali, daur ulang, dan/atau perolehan kembali" yang mengubah limbah B3 menjadi produk. Perluasan itu memerlukan Pertek pengelolaan limbah B3 dan SLO-nya, bukan hanya Pertek emisi (DUGAAN untuk penerapan pada REMIND).
  - Status umpan (B3 atau produk) kini tidak disebut sama sekali. Ronde 1 masih menulis "B107d ... perlu dikonfirmasi"; sekarang hilang.
  - Kondensat Pb disebut "produk" (K.4, hlm. 24). Hasil pemanfaatan limbah B3 baru diakui sebagai produk bila memenuhi standar produk yang dirujuk. Tidak ada standar yang disebut untuk Pb ~99% dengan 0,73% Sn (DUGAAN; ketentuan rinci Permen LHK 6/2021 tidak saya buka).
  - Pertek air limbah tidak ada di daftar izin maupun di gerbang G2, padahal S3 membuang filtrat ke IPAL. Karena L3 bersyarat, ini cukup satu baris.
- **Sumber:** PP 22/2021 Pasal 1 angka 89, 90, 93 (pasal.id, tautan di K2-02). B107d: hasil penelusuran https://peraturan.bpk.go.id/Download/204789/79%20Lampiran%20perwal%20Limbah%20B3%20(%20jadi).pdf (lampiran peraturan wali kota; bukan Lampiran IX PP 22/2021 asli).
- **Status bukti:** TERVERIFIKASI (sumber) untuk definisi. Untuk B107d, terverifikasi dari sumber sekunder. DUGAAN untuk kewajiban Pertek pemanfaatan pada REMIND.
- **Perbaikan:** Tambahkan satu baris di tabel K.1: "Pengelolaan limbah B3 (pemanfaatan): perubahan Persetujuan Teknis + SLO; status umpan dan produk ditetapkan di situ". Tambahkan Pertek air limbah ke G2. Di naskah utama, ganti kalimat izin menjadi "perubahan Persetujuan Lingkungan beserta Persetujuan Teknis emisi dan pengelolaan limbah B3, lalu SLO".
- **Usaha:** kecil.

### K2-04 | SEDANG | "86% logam umpan menjadi produk jual": yang dihitung hanya Sn+Pb (SALAH, label)

- **Klaim:** "86% logam umpan menjadi produk jual" (hlm. 4, §3.4) dan "Rute ini menjual 86% logam umpan sebagai produk" (kesimpulan, hlm. 4; `content.py:149, 161`).
- **Pertanyaan juri:** Umpan Anda 7.500 kg logam per bulan. Berapa kilogram yang benar-benar keluar sebagai produk jual?
- **Mengapa cacat:**
  - Rumus model: `logam = (Sn × rec_sn + Pb × rec_pb) / (Sn + Pb)` (`model.py:326`). Penyebutnya hanya Sn+Pb (6.256 kg), bukan seluruh logam umpan (7.500 kg). Lampiran E.1 memberi label yang benar, "Sn+Pb umpan ke produk jual" (hlm. 14). Naskah utama membuang kualifikasi itu.
  - Dengan seluruh logam umpan sebagai penyebut, produk L2 = *crude tin* 2.589 + kondensat 2.835 = 5.424 kg = 72,3%. Logam yang dibayar (Sn di crude + Pb di kondensat) = 5.367 kg = 71,6% (B.1, hlm. 11).
  - Sisanya 27,7%: *dross* 1.186 kg (15,8%) ke pemanfaat, dan skim 890 kg (11,9%) yang kemungkinan besar berakhir di pengolah B3. Hampir seluruh Al (702 dari 739 kg) dan 83% Cu hilang ke residu.
  - Untuk kriteria "sirkularitas", selisih 86% dan 72% adalah inti persoalannya.
- **Sumber:** `model.py:316-328`; `angka_naskah.json` ("logam_jual": "86%"); Lampiran B.1.
- **Status bukti:** TERVERIFIKASI (model).
- **Perbaikan:** Tulis "86% Sn+Pb umpan (72% seluruh logam umpan) dijual sebagai produk; 16% dross ke pemanfaat, 12% skim ke pengolah B3". Kalimat ini justru lebih kuat karena jujur.
- **Usaha:** kecil.

### K2-05 | KECIL | Intensitas CO2 di naskah utama tanpa batas sistem; faktor emisi sebenarnya bisa dirujuk (TIDAK JELAS)

- **Klaim:** "Intensitas rute L2 2.375 kWh dan 2,07 t CO2 per ton Sn" (hlm. 4). ef_grid 0,87 "asumsi ... belum terverifikasi ke dokumen resmi" (Lampiran A, hlm. 9; `model.py:123`).
- **Pertanyaan juri:** Angka 2,07 itu intensitas apa? Seluruh rute, atau hanya listrik tambahan di pabrik Anda? Dan mengapa L1 hanya 0,35?
- **Mengapa cacat:**
  - Di naskah utama tidak tertulis bahwa angka ini emisi listrik **tambahan** terhadap L0 (E.1 menulisnya, hlm. 14). Pembaca bisa mengira ini jejak karbon rute.
  - Perbandingan L1 (0,35 t CO2/t Sn) dengan L2 (2,07) tidak setara. Paduan L1 masih harus dipisahkan Pb-nya oleh pembeli, dan emisi pembeli itu berada di luar batas sistem. Tanpa catatan batas, juri bisa bertanya mengapa level yang direkomendasikan pada 7,5 t justru enam kali lebih boros karbon demi ΔNPV US$0,05 juta.
  - Nilai 0,87 sebenarnya terdokumentasi. Materi Kalkulator Hijau Bank Indonesia 2026 (Lampiran 1) mencantumkan "Banten - Jamali 0.87" kgCO2e/kWh, berdasar data Faktor Emisi 2019 KESDM, *combined margin* (50% OM, 50% BM). Label "belum terverifikasi" bisa diganti sumber, dengan catatan bahwa itu CM tahun data 2019, bukan rata-rata jaringan terkini. Faktor emisi nasional di dokumen yang sama 0,79.
- **Sumber:** https://www.bi.go.id/id/fungsi-utama/stabilitas-sistem-keuangan/Keuangan-Hijau/Documents/Materi_Kalkulator_Hijau-2026.pdf (hlm. 20 dan 42).
- **Status bukti:** TERVERIFIKASI (sumber) untuk 0,87. TERVERIFIKASI (model) untuk aritmetika: 72.759 kWh × 0,87 = 63,3 t; ÷ 30,6 t Sn = 2,07.
- **Perbaikan:** Di hlm. 4 tulis "emisi listrik tambahan 2,07 t CO2/t Sn (gate-to-gate, EF Jamali 0,87 [BI/KESDM 2019])". Tambahkan satu klausa bahwa L1 lebih rendah karena pemisahan Pb dipindahkan ke pembeli.
- **Usaha:** kecil.

### K2-06 | SEDANG | Operasi S2: sif, kerja sendirian, dan lembur yang melampaui batas jam kerja (TIDAK DIDUKUNG; satu sumber usang)

- **Klaim:** "Durasi per kampanye: 6 jam pemanasan + 7,2 jam distilasi + pendinginan" dengan 2 operator tetap S2. Skenario kru bersama: "S2 dijalankan operator L1 dengan lembur (2 kampanye/bulan, lembur US$2.762/th) ... NPV L2 US$0,67 → 0,69 juta" (E.2, hlm. 14). Dasar lembur: "[30] Kepmenakertrans KEP.102/MEN/VI/2004" (hlm. 6, 10).
- **Pertanyaan juri:** Satu kampanye berlangsung lebih dari 13 jam ditambah pendinginan, di tungku 982 °C dan 1,2 Pa. Siapa yang berjaga di setiap jam, dan apakah ada saat seorang operator bekerja sendirian?
- **Mengapa cacat:**
  - Base case: kampanye 13,2 jam + pendinginan dengan 2 operator berarti dua sif. Pembagian yang realistis adalah satu operator per sif, yaitu kerja sendirian di tungku vakum bersuhu tinggi dan dekat uap Pb. Tidak ada aturan kerja sendirian, pemantauan jarak jauh, atau siapa yang menjaga tahap pendinginan.
  - Skenario kru bersama: model membayar seluruh jam pemanasan + distilasi sebagai lembur untuk dua operator: `lembur = 12 × (n × jam_panas + jam_jalan_bulan) × lembur_jam` (`model.py:350`). Pada 2 kampanye/bulan, durasinya 6 + 10,8 = 16,8 jam per kampanye, di atas sif normal operator L1. PP 35/2021 Pasal 26 membatasi lembur 4 jam per hari dan 18 jam per minggu. Skenario ini, yang dipakai untuk menunjukkan kenaikan NPV, tidak dapat dijalankan secara sah tanpa rotasi orang yang lebih banyak.
  - Dari sisi K3, jam kerja yang panjang di area Pb menaikkan dosis. NAB 0,05 mg/m³ berlaku untuk 8 jam per hari, dan tidak ada penyesuaian untuk sif panjang.
  - KEP.102/MEN/VI/2004 berstatus "Tidak Berlaku" di JDIH Kemnaker dan dicabut lewat Permenaker 23/2021. Rumus 1/173 dan 1,5×/2× kini ada di PP 35/2021, jadi angkanya tetap, tetapi rujukannya usang.
- **Sumber:** https://jdih.kemnaker.go.id/peraturan/detail/289/keputusan-menteri-ketenagakerjaan-nomor-102-tahun-2004 (status). PP 35/2021 Pasal 26 (batas lembur), lewat hasil penelusuran dan https://peraturan.go.id/files3/pp-no-35-tahun-2021_asli.pdf (teks tidak saya buka langsung).
- **Status bukti:** TERVERIFIKASI (model) untuk jam kampanye dan rumus lembur. TERVERIFIKASI (sumber sekunder) untuk status KEP.102 dan batas 4 jam/hari. DUGAAN untuk pembagian sif aktual.
- **Perbaikan:** Satu kalimat jadwal sif S2 (misalnya pemanasan otomatis dengan alarm jarak jauh, dua orang hadir selama distilasi dan pemanenan), larangan kerja sendirian, dan rujukan diganti ke PP 35/2021. Batasi skenario kru bersama sesuai batas 4 jam per hari, atau hapus.
- **Usaha:** kecil.

### K2-07 | KECIL | Batas waktu simpan limbah B3 dan kapasitas gudang residu tidak dibahas (TIDAK DIDUKUNG)

- **Klaim:** Penyimpanan residu dalam "wadah logam tertutup berventilasi, di ruang kering" (hlm. 23). Tidak ada angka kapasitas gudang atau frekuensi pengiriman.
- **Mengapa cacat:**
  - PP 22/2021 Pasal 296: limbah B3 yang timbul ≥50 kg per hari boleh disimpan paling lama 90 hari. Untuk timbulan <50 kg per hari, 180 hari (kategori 1) atau 365 hari (kategori 2). Laporan penyimpanan wajib disampaikan paling sedikit sekali dalam 6 bulan.
  - Skim + dross = 2.076 kg/bulan, atau sekitar 80 kg per hari kerja (26 hari). Batas 90 hari berarti gudang kering harus menampung sekitar 6 t residu ber-Al yang sensitif terhadap air, dengan pengiriman minimal tiap kuartal.
  - Pasal 297, yang dirujuk K.1 untuk penyerahan, justru adalah pasal kewajiban ketika penyimpanan melampaui batas waktu. Rujukannya tepat, tetapi batas waktunya sendiri tidak disebut.
- **Sumber:** https://pasal.id/peraturan/pp/pp-no-22-tahun-2021/pasal-296 dan .../pasal-297 (teks OCR; angka perlu dicocokkan dengan salinan resmi).
- **Status bukti:** TERVERIFIKASI (sumber, salinan OCR) dan TERVERIFIKASI (model) untuk massa residu.
- **Perbaikan:** Satu kalimat di K.4: "timbulan ~80 kg/hari → simpan ≤90 hari; gudang kering ~6 t; pengiriman bulanan".
- **Usaha:** kecil.

### K2-08 | KECIL | Nama zat dan nomor lampiran Permenaker 5/2018 tidak persis (TIDAK JELAS)

- **Klaim:** "Permenaker 5/2018, Lampiran III ... Timbal dan persenyawaannya: NAB 0,05 mg/m³ | dibaca langsung"; "Lampiran IV ... Pb dalam darah: 30 µg/100 ml | dibaca langsung" (hlm. 21; `Lamp-K:9-10`).
- **Mengapa cacat:**
  - Pedoman penerapan Permenaker 5/2018 menulis entri NAB sebagai "Timbal hitam dan persenyawaan anorganik, sebagai Pb (7439-92-1) — 0,05; A3; BEI". Kata "anorganik" penting karena senyawa organik (tetraetil/tetrametil timbal) punya entri dan NAB sendiri.
  - Nilai 0,05 mg/m³ dan IPB "Lead, darah, dapat dilakukan kapan saja, 30 μg/100 ml" **benar**.
  - Nomor lampiran (III dan IV) tidak bisa saya konfirmasi. Berkas Berita Negara terlalu besar, dan pedoman hanya menyebut "Lampiran NAB Faktor Kimia" dan "Lampiran Indeks Pajanan Biologis". Bila tim memang membacanya langsung, abaikan bagian ini.
- **Sumber:** Pedoman Permenaker No. 5 Th. 2018 (ITS): https://www.its.ac.id/burb/wp-content/uploads/sites/106/2023/07/Pedoman-Permenaker-No.5-Th.-2018-13072018-ttg-penerapan-K3-lingkungan-kerja.pdf (Bab III, Bab IV Tabel 12 baris 25).
- **Status bukti:** TERVERIFIKASI (sumber sekunder resmi) untuk nama dan nilai. Nomor lampiran tidak terverifikasi.
- **Perbaikan:** Tulis "Timbal (Pb) dan persenyawaan anorganik, sebagai Pb: NAB 0,05 mg/m³ (A3)".
- **Usaha:** kecil.

### K2-09 | KECIL | *Toll refining*: kategori izin keliru, dan jasa itu sendiri masuk daftar wajib AMDAL (SALAH, istilah)

- **Klaim:** "REMIND memegang perizinan berusaha pengolahan limbah B3 milik pihak lain" (L.4, hlm. 26).
- **Mengapa cacat:**
  - Memurnikan solder atau *dross* pihak lain untuk memulihkan Sn dan Pb adalah **pemanfaatan** (PP 22/2021 Pasal 1 angka 89), bukan **pengolahan**. Pengolahan berarti "mengurangi dan/atau menghilangkan sifat bahaya" (angka 90).
  - Permen LHK 4/2021 Lampiran I baris 55 mewajibkan AMDAL untuk semua besaran pada jasa pengelolaan limbah B3 yang menggabungkan dua kegiatan atau lebih. Jasa ini akan membawa beban izin baru, bukan sekadar perluasan.
  - Karena pendapatannya tidak dihitung, dampaknya hanya pada kredibilitas.
- **Sumber:** lihat K2-01 dan K2-02.
- **Status bukti:** TERVERIFIKASI (sumber).
- **Perbaikan:** Ganti "pengolahan" dengan "pemanfaatan"; tambahkan "(kemungkinan wajib AMDAL tersendiri)".
- **Usaha:** kecil.

### K2-10 | KECIL | Kompensasi *dross* US$2,5/kg tidak terlihat di sumber yang dikutip (TIDAK DIDUKUNG)

- **Klaim:** "kompensasi US$2,5/kg, setara harga lapak dross solder [14]" (hlm. 2). Lampiran A: "dikalibrasi ke harga lapak dross solder US$1,10/lb = US$2,43/kg [14]" (hlm. 9).
- **Mengapa cacat:**
  - URL di pustaka [14] adalah halaman "40-49% Sn solder" milik Rockaway Recycling. Saat saya buka (7 Des 2026), halaman itu hanya menampilkan harga solder (US$4,46/lb) dan **tidak memuat harga solder dross**. Harga dross mungkin ada di halaman lain situs yang sama, tetapi halaman itu tidak dirujuk.
  - Pembandingnya pun lapak skrap AS, bukan pemanfaat limbah B3 berizin di Indonesia, yang menerima *dross* di bawah rezim manifes. Naskah sudah mengakui bahwa pembandingnya tidak setara (hlm. 9), dan skenario B3 sudah ditampilkan. Karena itu tingkatnya KECIL.
- **Status bukti:** TERVERIFIKASI (sumber) untuk isi halaman yang dikutip.
- **Perbaikan:** Tambahkan URL halaman "solder dross" di [14], atau sebut satu pemanfaat domestik dan jenis izinnya.
- **Usaha:** kecil.

---

## 4. Sudah diperiksa, kokoh

- **Klaim emisi terhindar sudah dibuang dengan alasan yang benar.** E.1 (hlm. 14) menyatakan baseline L0 secara eksplisit. Ini jawaban yang tepat untuk K-01.
- **Aritmetika energi dan emisi:** L2 = 12.316 + 38.843 + 21.600 (*start-up* = 36 kampanye × 6 jam × 100 kW) = 72.759 kWh; × 0,87 = 63,3 t CO2; ÷ 30,64 t Sn = 2.375 kWh dan 2,07 t/t Sn. Energi S2 efektif (38.843 + 21.600) ÷ 65,1 t paduan = 929 kWh/t. *Start-up* 56% dari energi distilasi. "0,3% nilai Sn" benar pada basis Sn umpan (4.438 ÷ 1.593.800). Semuanya cocok.
- **Faktor emisi 0,87 t CO2/MWh** memang nilai Jamali (Banten) di tabel KESDM 2019 yang dipakai Bank Indonesia (lihat K2-05). Nilainya benar; hanya rujukannya yang belum dipasang.
- **Neraca Pb L2:** 3.003 = 2.814 + 27 + 136 + 26 kg/bulan, cocok dengan B.1. Persentase kondensat 93,7% benar.
- **Biaya skenario dross B3:** 1.186 kg × 12 × Rp4.900 ÷ 18.275 = US$3.816/th, cocok dengan F.1. Tarif minimum Rp4.000/kg memang diucapkan Menteri LH dalam berita [22] (15 Agustus 2026). Catatan: berita itu menyebut larangan kontrak lewat transporter sebagai regulasi yang "akan" dibuat, bukan yang sudah berlaku.
- **PP 22/2021 Pasal 297** memang mengatur penyerahan ke pengumpul, pemanfaat, pengolah, atau penimbun yang memiliki Perizinan Berusaha (ayat 2–3).
- **NAB Pb 0,05 mg/m³ dan IPB Pb darah 30 µg/100 ml** benar menurut pedoman Permenaker 5/2018 (lihat K2-08).
- **OSHA 29 CFR 1910.1025:** PEL 50 µg/m³ TWA 8 jam, *action level* 30 µg/m³, pemindahan pada ≥60 µg/100 g atau rata-rata tiga sampel terakhir ≥50 µg/100 g. Semuanya sesuai standar.
- **Permen LH 4/2014 Lampiran III-B** (Pb 5, Sn 5, partikulat 150, SO2 800, HCl 5 mg/Nm³) sudah terverifikasi di ronde 1. Naskah utama kini jujur menyebutnya "baku mutu sektor tambang".
- **Jadwal L.1 kini konsisten:** konstruksi sesudah G0, operasi sesudah SLO. Pertentangan jadwal di ronde 1 sudah hilang.
- **Status *dross* konsisten** di abstrak, §2.2, Tabel 3, Lampiran A, F, dan K.
- **Anggaran K3 US$6 ribu/th:** orde besarnya masuk akal untuk uji Pb darah 7 orang beberapa kali setahun, sampling personal, dan APD. Uji isokinetik cerobong dua kali setahun membuatnya ketat, tetapi tornado OPEX tetap mencakup risiko ini.

---

## 5. Tidak sempat atau tidak bisa diperiksa

- Lampiran IX PP 22/2021 (kode limbah untuk *dross*, skim, dan debu *baghouse* dari pemurnian Sn-Pb sekunder). Server JDIH Setkab tidak dapat dijangkau. B107d hanya terkonfirmasi dari sumber sekunder.
- Berkas resmi Permenaker 5/2018 (Berita Negara 567/2018, >10 MB). Nomor lampiran III dan IV tidak terkonfirmasi.
- Status berlaku Permen LHK 4/2021 sesudah PP 28/2025, dan apakah ada revisi daftar wajib AMDAL pada 2025–2026.
- Isi Permen LHK 5/2021 (prosedur Pertek dan SLO) dan Permen LHK 6/2021 (standar produk hasil pemanfaatan).
- Teks resmi PP 35/2021 Pasal 26 (dibaca lewat hasil penelusuran, bukan dokumen asli).
- Baku mutu udara ambien Pb (PP 22/2021 Lampiran VII) dan Kepmen LH 13/1995 Lampiran V-B.
- Harga *solder dross* di halaman Rockaway lain.
- Gambar L.1 dan diagram alir hanya dibaca sebagai teks, tidak dirender.

---

## 6. Skor

| Kriteria | Skor r1 | Skor r2 | Alasan |
|---|---|---|---|
| Keberlanjutan dan kesesuaian tema (10%) | 50 | **64** | Klaim emisi terhindar yang cacat sudah diganti emisi tambahan dengan baseline yang benar, ada indikator sirkularitas, dan kesimpulan memuat satu kalimat sirkularitas. Nilai tertahan karena indikator utamanya salah label (86% vs 72% seluruh logam), abstrak dan kata kunci tetap bisu soal karbon dan K3, intensitas di naskah utama tanpa batas sistem, dan tidak ada tuas dekarbonisasi di empat halaman utama. |
| Kelayakan dan implementasi, sisi perizinan dan K3 (15%) | 58 | **62** | Bahaya paling mematikan (arsin/stibin) sudah ditangani, status *dross* sudah jelas, dan jadwal sudah konsisten. Tetapi jalur perizinan, yang dinyatakan sendiri sebagai jalur kritis, kemungkinan salah ukuran: daftar wajib AMDAL menyebut semua besaran peleburan timah hitam, sementara G0 di bulan ke-3. Nama izin operasi di naskah utama salah, Pertek pengelolaan B3 tidak ada, SO2 tetap tanpa pengendali, dan pengaturan sif S2 menyiratkan kerja sendirian atau lembur di atas batas legal. |

---

## 7. Tiga pertanyaan paling mematikan

1. Lampiran I Permen LHK 4/2021 mewajibkan AMDAL untuk "semua besaran industri peleburan timah hitam", dan unit Anda menghasilkan 34 t kondensat Pb per tahun. Bila penapisan menetapkan AMDAL, bagaimana gerbang G0 "persetujuan terbit" di bulan ke-3 bisa bertahan, dan di mana biaya dokumen itu dalam CAPEX Fase 0?
2. Naskah Anda menyebut "Sertifikat Laik Operasi emisi" dan hanya Persetujuan Teknis emisi. Board TV adalah limbah B3 elektronik. Izin pemanfaatan limbah B3 mana yang mencakup peleburan ulang dan distilasi solder kasar, dan atas dasar standar apa kondensat Pb Anda berstatus "produk", bukan limbah B3?
3. Anda menulis bahwa 86% logam umpan menjadi produk jual. Dari 7.500 kg logam per bulan, hanya 5.424 kg yang keluar sebagai produk. Ke mana 702 kg aluminium dan 890 kg skim setiap bulan, dan berapa yang akhirnya ditimbun?
