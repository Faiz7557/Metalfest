# Daftar Temuan Audit EA Case 02

Disusun 7 Desember 2026 dari tujuh pemeriksaan independen. Tenggat pengumpulan 13 Desember 2026 pukul 23.59 WIB.

Belum ada file naskah, model, atau lampiran yang diubah. Dokumen ini adalah daftar untuk dipilih.

## Sumber

| Pemeriksa | Laporan | Temuan |
|---|---|---|
| Juri 1, metalurgi proses | `audit/juri_1_metalurgi.md` | 22 (M-01 sampai M-22) |
| Juri 2, tekno-ekonomi | `audit/juri_2_tekno_ekonomi.md` | 22 (E-01 sampai E-22) |
| Juri 3, K3 dan lingkungan | `audit/juri_3_k3_lingkungan.md` | 22 (K-01 sampai K-22) |
| Juri 4, praktisi REMIND | `audit/juri_4_praktisi.md` | 20 (P-01 sampai P-20) |
| Juri 5, format dan bahasa | `audit/juri_5_format_bahasa.md` | 23 (F-01 sampai F-23) |
| Cek angka naskah terhadap model | `audit/cek_angka.md` | 145 angka: 137 cocok, 5 beda pembulatan, 3 tidak cocok |
| Cek sitasi | `audit/cek_sitasi.md` | 16 entri: tidak ada yang fiktif, 1 fatal, 5 besar |

Daftar di bawah menggabungkan 109 temuan juri dan dua laporan cek menjadi 36 butir. Kolom "Cek saya" menyatakan apakah saya sudah memeriksa sendiri klaim juri itu: **ya** berarti saya lihat langsung di kode, keluaran model, atau naskah; **tidak** berarti masih bersandar pada laporan juri.

## Skor juri

Juri diperintah menyerang, jadi skor ini condong rendah. Gunanya untuk melihat kriteria mana yang paling lemah, bukan untuk meramal nilai.

| Kriteria (bobot) | Skor | Penilai |
|---|---|---|
| Ketepatan teknis dan logika engineering (20%) | 57 | Juri 1 |
| Identifikasi masalah dan relevansi (15%) | 62 dan 72 | Juri 1, Juri 4 |
| Inovasi dan orisinalitas (15%) | 62 | Juri 4 |
| Kelayakan dan implementasi (15%) | 63, 58, 58 | Juri 2, 3, 4 |
| Data, referensi, dan asumsi (10%) | 55 dan 55 | Juri 1, Juri 2 |
| Keberlanjutan dan kesesuaian tema (10%) | 50 | Juri 3 |
| Koherensi argumentasi (5%) | 70 dan 68 | Juri 2, Juri 4 |
| Format dan sistematika (4%) | 62 | Juri 5 |
| Bahasa Indonesia dan terminologi (3%) | 58 | Juri 5 |
| Keterbacaan dan penyajian (3%) | 52 | Juri 5 |
| **Total berbobot** | **sekitar 59** | |

Tiga kriteria terlemah berdasarkan bobot kali kekurangan: ketepatan teknis, kelayakan, dan keberlanjutan.

## Yang kokoh

- Tidak ada referensi fiktif. Keenam belas entri ada.
- Semua angka kunci di abstrak dan kesimpulan cocok dengan keluaran model. Keluaran model di project tidak basi.
- Mekanika NPV, pajak, penyusutan, modal kerja, IRR, dan *payback* benar; NPV L2 terhitung ulang dari nol sama.
- Stoikiometri Cu₆Sn₅, rasio tekanan uap Pb/Sn, dan hasil CALPHAD lolos pemeriksaan.
- Judul dan angka peraturan yang dikutip benar. Angka brief dikutip persis.
- Geometri halaman, font, spasi, margin, dan jumlah halaman terukur patuh.

---

## Tingkat A: bisa dibaca sebagai pemalsuan referensi, atau meruntuhkan tesis

### A1. Sitasi S3 berlawanan dengan kalimatnya
- **Pertanyaan juri:** "Sumber [8] Anda memakai asam fluosilikat dan melaporkan 75% Pb ikut terdeposit di katoda. Tunjukkan sumber yang membuat katoda sel sulfat Anda ≤0,050% Pb."
- **Cacat:** naskah menulis elektrorefining sulfat dengan Pb mengendap sebagai PbSO₄ lalu menyitir Yang dkk. 2025. Makalah itu memakai sistem asam fluosilikat dan menulis 81,2% Sn dan 75,2% Pb terdeposit bersama di katoda. Kata PbSO₄ tidak ada di dalamnya.
- **Asal:** M-09, cek sitasi B1, P-14, F-14. Empat pemeriksa menemukannya terpisah.
- **Cek saya:** ya. Judul entri di `content.py:157-158` sendiri berbunyi "fluosilicic acid system", sedangkan `content.py:21` dan `:60-61` menulis sulfat.
- **Perbaikan:** ganti sumber dengan yang memang membahas elektrolit sulfat untuk timah kasar (kandidat yang sudah dibuka pemeriksa: GB 50919-2013 pasal 3.6; Kim, Kim, dan Pandey 2014) dan tulis ulang kalimat mekanisme sesuai isi sumber itu. Sumber primer yang menulis "PbSO₄" secara harfiah belum ditemukan.
- **Usaha:** kecil. Menyentuh naskah.

### A2. "Mendekati ideal" berlawanan dengan sumber dan dengan model sendiri
- **Pertanyaan juri:** "Gao menulis fasa cairnya bukan larutan ideal, dan model Anda memakai koefisien aktivitas 2,2 dan 6,8. Mengapa naskah menulis mendekati ideal?"
- **Cacat:** Gao 2018 hlm. 246 menulis "the liquid phase is not an ideal solution".
- **Asal:** cek sitasi B9, M-07.
- **Cek saya:** ya untuk sisi model: `mivm_pbsn.py:16` memakai γ∞ 2,195 dan 6,816. Kutipan halaman Gao belum saya buka sendiri.
- **Perbaikan:** hapus "mendekati ideal". Yang perlu dikatakan hanya bahwa Sn dan Pb saling larut penuh dalam satu fasa cair.
- **Usaha:** kecil. Menyentuh naskah.

### A3. Keunggulan L2 atas L1 tidak tahan uji
- **Pertanyaan juri:** "Selisih L2 dan L1 hanya US$149 ribu dan berbalik pada 2,4 poin *payable*. Mana penawaran pembeli untuk 85% dan 93%, dan mengapa Monte Carlo menggeser semua *payable* bersama?"
- **Cacat:** *payable* 85/93/98% adalah asumsi tim tanpa kuotasi. Parameter `d_pay` menggeser ketiga level sekaligus, sehingga selisih antarlevel tidak pernah diuji. Bila *payable* tiap level diacak bebas, juri menghitung L2 terbaik di 62% iterasi, bukan 81%. Kadar Pb di *crude tin* juga tidak memengaruhi harga jual di model.
- **Asal:** E-02, E-04, P-01 (satu-satunya yang oleh juri praktisi ditandai fatal).
- **Cek saya:** ya. `case02_model.py:315` dan `:396` memang begitu; hitungan tangan saya memberi titik balik 2,44 poin. Angka 62% belum saya jalankan ulang.
- **Perbaikan:** acak *payable* per level secara bebas, tambahkan potongan harga terhadap kadar Pb, lalu laporkan hasil apa adanya. Tesis lalu ditulis sebagai aturan: L2 mengalahkan L1 bila selisih *payable* minimal sekian poin, dan kuotasi pembeli menjadi gerbang sebelum tungku dibeli.
- **Usaha:** sedang. Menyentuh model, gambar, naskah. Bisa mengubah tesis.

### A4. Titik silang 17,6 t bias, dan 7,5 t bukan skala REMIND
- **Pertanyaan juri:** "Pada 30 t produksi katoda empat kali lipat tetapi CAPEX L3 tetap US$620 ribu. Angka mana yang Anda pertahankan? Dan pada tonase REMIND yang sebenarnya, level mana yang Anda rekomendasikan?"
- **Cacat:** CAPEX dan jumlah operator per level tetap pada skala 2,5 sampai 150 t. Dengan pangkat skala 0,6 pada tahap S3, juri menghitung titik silang pindah ke 36–38 t. Selain itu 300 t board/bulan adalah asumsi brief; Lampiran J sendiri mencatat sekitar 175 t e-waste/bulan semua jenis, di bawah titik silang L1–L2 (5,0 t solder), sehingga model sendiri memilih L1.
- **Asal:** E-01, E-12, P-03, P-04.
- **Cek saya:** ya untuk struktur model (`case02_model.py:116-121`, `:322`) dan angka 175 t (`output_case02.md:406`). Angka 36–38 t belum saya hitung ulang.
- **Perbaikan:** beri CAPEX dan tenaga kerja suku skala, laporkan titik silang sebagai rentang, dan sebut 7,5 t sebagai skenario brief dengan satu kalimat tentang apa yang berlaku di bawah 5 t.
- **Usaha:** sedang sampai besar. Menyentuh model, peta keputusan, naskah.

### A5. p0 = 55% tanpa sitasi, dan sebarannya berhenti tepat di ambang
- **Pertanyaan juri:** "Angka 55% tanpa sumber dan sebarannya berhenti di 77% padahal ambang Anda 76,5%. Bila REMIND sudah menerima 75–80%, apa yang tersisa dari rekomendasi?"
- **Cacat:** p0 menentukan 86% variasi NPV, bersumber dari cuplikan hasil pencarian yang tidak bisa dibuka, dan Lampiran J mengakuinya dengan kata-kata itu. Dengan batas atas 0,90, juri menghitung peluang tidak ada level yang layak naik dari 1% ke 12%.
- **Asal:** E-03, cek sitasi C4, F-17.
- **Cek saya:** ya. Sebaran (0,40; 0,55; 0,77) ada di `case02_model.py:394`; pengakuan ada di `output_case02.md:388`.
- **Perbaikan:** perlebar sebaran, laporkan peluang L0 dengan jujur, dan ubah kedudukan p0 dari asumsi menjadi data pertama yang diminta dari REMIND. Ambang 76,5% tetap menjadi jawaban berangka.
- **Usaha:** kecil sampai sedang. Menyentuh model, naskah.

---

## Tingkat B: kehilangan poin yang nyata

### B1. Koreksi 255 K dibantah sumber tim sendiri
- **Pertanyaan juri:** "Paten Metallo yang Anda sitasi mencapai Pb 1,0% pada 982 °C dan 1,2 Pa. Paten Tiongkok yang Anda pakai untuk koreksi mengolah paduan ber-Sb. Mengapa Anda menambah 255 K?"
- **Cacat:** koreksi diambil dari paten untuk paduan Sn-Pb-Sb (Sb 6–13%). Suhu operasi 1.244 °C jadi kemungkinan terlalu tinggi, dan dua klaim lain ikut jatuh: pembanding *yield* 99,4–99,99% diambil pada 900 °C sedangkan sumber yang sama memberi 97,6–98,3% pada 1.200 °C; dan "Pb dari 51% ke ~1% dalam satu langkah" tidak ada di paten yang disitir (satu tahap industri memberi sekitar 3%).
- **Asal:** M-01, M-02, M-11, cek sitasi B3, B6, B10, cek angka.
- **Cek saya:** sebagian. Titik Metallo 982 °C dan 1,2 Pa memang ada di model sebagai pembanding dan MIVM memberi 0,65% di sana (`output_case02.md:376`). Angka "1,0055%" dari contoh paten belum saya buka.
- **Perbaikan:** pakai titik Metallo sebagai titik desain dan validasi MIVM, jadikan koreksi paten Tiongkok sebagai batas atas, dan ganti pembanding *yield* dengan angka pada suhu yang sesuai. Juri 1 menilai ini menyelesaikan tiga temuan sekaligus.
- **Usaha:** sedang. Menyentuh model (suhu, energi, perilaku Ag), naskah, lampiran.

### B2. Batas Cu sebelum distilasi salah kutip
- **Cacat:** naskah menulis Cu, Ni, Fe, Zn, Al ≤0,1%. Paten membatasi Ni, Fe, Zn, Al pada 0,1% dan Cu pada 1–5.000 ppm. Tabel 1 sendiri menulis Cu sisa 0,16%, melanggar syarat yang ditulis naskah.
- **Asal:** M-03, cek sitasi B4, cek angka (temuan terberatnya).
- **Cek saya:** tidak ke paten; tiga pemeriksa sepakat.
- **Perbaikan:** tulis batas Cu yang benar. **Usaha:** kecil.

### B3. Kehilangan Sn di S1 kemungkinan terlalu kecil
- **Pertanyaan juri:** "Anda punya sekitar 740 kg kristal Cu₆Sn₅ berapat massa 8,28 dalam lelehan 8,4 g/cm³. Mengapa dross hanya membawa 18 kg Pb, dan berapa Sn yang terkunci di FeSn₂ dan Ni₃Sn₄?"
- **Cacat:** lelehan yang terbawa dross tidak dimodelkan; Sn di intermetalik Fe dan Ni tidak dihitung; fraksi Cu ke Cu₆Sn₅ 80% bertentangan dengan CALPHAD tim (96,6%); "hingga 12%" tidak cocok dengan batas stoikiometri 16,4%.
- **Asal:** M-04, M-05, M-14, E-16, cek angka.
- **Cek saya:** tidak. Besar kehilangan tambahan adalah penalaran juri.
- **Perbaikan:** tambah parameter lelehan terbawa dengan rentang dari literatur drossing dan masukkan ke Monte Carlo; selaraskan fraksi Cu dengan CALPHAD; betulkan kalimat 12%. Recovery 87% hampir pasti turun.
- **Usaha:** sedang. Menyentuh model, Tabel 1, naskah.

### B4. Jawaban rumusan masalah 1 lemah
- **Cacat:** mekanisme flux hanya memakai separuh data brief (Fe +41,2%, Ca +10,9%, Cu −6,4%, Ni −16,8% tidak dibahas; pergeseran Sn/Pb V1 0,79 ke Y2 1,10 diabaikan). "Pemisahan baru mungkin lewat tekanan uap atau potensial elektrokimia" salah prinsip: potensial standar Sn dan Pb hanya berbeda sekitar 10 mV. "Al hampir pasti *heat sink*" dan "kelarutan Al sangat rendah" tanpa sumber.
- **Asal:** M-06, M-08, M-10, cek sitasi C3, C5.
- **Cek saya:** tidak.
- **Perbaikan:** tulis ulang dua paragraf pendahuluan dengan semua unsur di data brief, lunakkan klaim Al menjadi dugaan yang diuji assay, dan betulkan kalimat prinsip pemisahan.
- **Usaha:** kecil sampai sedang. Menyentuh naskah.

### B5. Butir wajib brief tidak ada di 4 halaman isi
- **Cacat:** biaya per kg Sn, pemisahan OPEX tetap dan variabel, titik impas skala dan harga, serta nama pembeli tidak muncul di isi. Sebagian angkanya sudah ada di model (`opex_per_kg`, `biaya_level_per_kg`).
- **Asal:** E-05, P-06, P-13.
- **Cek saya:** ya, tidak ada di `content.py`.
- **Perbaikan:** tambah tiga baris ke Tabel 2 dan satu kalimat pembeli. **Usaha:** kecil.

### B6. "Layak sampai L2" salah kata
- **Cacat:** L3 juga layak (NPV US$1,25 juta, IRR 47%). Yang tidak layak adalah tambahan investasi L2 ke L3 (NPV sekitar −US$0,28 juta).
- **Asal:** E-06, P-02. **Cek saya:** ya, dari Tabel 2.
- **Perbaikan:** laporkan NPV inkremental antarlevel dan pakai kata "optimum". **Usaha:** kecil.

### B7. Klaim emisi terhindar tidak berdiri
- **Pertanyaan juri:** "Pada L0 solder kasar juga didaur ulang pembelinya. Berapa yang terhindar karena proyek ini, dan mengapa menurut tabel Anda L1 lebih hijau daripada L2?"
- **Cacat:** tidak dihitung terhadap kondisi sekarang; faktor emisi untuk ingot murni dipakai pada *crude tin* dan paduan; faktor Sn primer yang dipakai sudah diganti (dengan angka baru sekitar 48 t menurut pemeriksa sitasi); emisi proses hanya listrik.
- **Asal:** K-01, K-02, K-03, cek sitasi C1.
- **Cek saya:** tidak.
- **Perbaikan:** hapus klaim "terhindar" atau hitung terhadap L0; ganti dengan intensitas energi per ton Sn dan satu indikator sirkularitas.
- **Usaha:** kecil sampai sedang. Menyentuh model, naskah.

### B8. Regulasi dan perizinan
- **Cacat:** baku mutu Pb 5 mg/Nm³ diambil dari Permen LH 4/2014 yang hanya berlaku untuk pengolahan bijih tambang; izin TPS LB3 sudah dihapus PP 22/2021; SLO dan perubahan Persetujuan Lingkungan tidak disebut; dross S1 ditulis "dijual" di satu kalimat dan "diserahkan ke pengelola limbah B3" di kalimat lain, sementara model mencatatnya sebagai pendapatan US$72,5 ribu/tahun.
- **Asal:** K-05, K-06, K-07, P-09, E-09.
- **Cek saya:** tidak. Apakah kegiatan ini wajib AMDAL atau UKL-UPL tidak bisa dicek pemeriksa.
- **Perbaikan:** betulkan istilah dan acuan, putuskan satu status untuk dross, dan uji NPV tanpa kredit dross.
- **Usaha:** kecil sampai sedang. Menyentuh naskah, Lampiran K dan L, model.

### B9. Bahaya proses yang terlewat
- **Cacat:** gas arsin dan stibin (umpan ber-Al dengan As dan Sb belum diukur, ditambah pembersihan basah) tidak ada di register bahaya; "tanpa fume Pb terbuka" terlalu kuat karena paparan terjadi saat pengumpanan, pengeluaran, dan pembersihan kondensor.
- **Asal:** K-10, K-12, M-16. **Cek saya:** tidak.
- **Perbaikan:** tambah baris register dan lunakkan kalimat. **Usaha:** kecil.

### B10. Tungku: spesifikasi dan harga jangkar tidak cocok dengan rancangan
- **Pertanyaan juri:** "Tungku yang Anda hargai US$50 ribu bekerja pada 10–30 Pa menurut penjualnya, sedangkan rancangan Anda 2 Pa dan dinyalakan dari dingin tiga kali sebulan. Pemasok mana yang menjamin itu?"
- **Cacat:** "tungku terkecil 6 t/hari" bersandar pada satu listing; catatan tim sendiri memuat unit 5–100 kg. CAPEX L2 dibangun dari listing itu kali 2,5, dan titik balik ke L1 ada di pengali 1,67, tepat di luar batas uji 1,6.
- **Asal:** P-08, E-08, cek sitasi C2, C6. **Cek saya:** tidak.
- **Perbaikan:** nyatakan CAPEX sebagai estimasi kelas rendah dengan rentang yang lebih lebar, hapus kata "terkecil", dan selaraskan tekanan rancangan dengan spesifikasi yang bisa dibeli (ini terkait B1).
- **Usaha:** sedang. Menyentuh model, naskah.

### B11. Peta jalan melanggar gerbangnya sendiri
- **Cacat:** tungku S2 dipesan bulan ke-3 sebelum G1 bisa dinilai; kettle dibangun sebelum G0; arus kas penuh sejak tahun 1 padahal L2 baru beroperasi penuh bulan ke-9 (koreksi sekitar −US$100 ribu); aturan G1 memakai ambang skala yang salah.
- **Asal:** P-10, E-10, E-15, cek angka. **Cek saya:** tidak.
- **Perbaikan:** betulkan urutan dan beri DCF masa naik produksi. **Usaha:** kecil sampai sedang. Menyentuh Lampiran L, Gambar 5, model.

### B12. Lampiran memuat catatan kerja dan sumber di luar daftar pustaka
- **Cacat:** frasa "cuplikan pencarian (sumber tidak bisa dibuka)", "Lampiran (scan) belum dicek", "laporan lama", "mesin TEA"; sekitar 24 sumber di lampiran tidak ada di Daftar Pustaka padahal Guidebook hlm. 13 mewajibkan seluruh referensi; beberapa atribusi salah (nama jurnal sumber 600 kWh/t, "desain Mysteel 96%", rentang Kong 2012).
- **Asal:** F-17, F-18, F-19, cek sitasi B11, D1, D3.
- **Cek saya:** ya untuk frasa (`output_case02.md:46-59`, `:384-398`).
- **Perbaikan:** sunting lampiran menjadi dokumen untuk pembaca, masukkan semua sumber ke daftar pustaka, dan pertahankan transparansi dengan bahasa yang wajar ("asumsi, belum terverifikasi ke sumber primer").
- **Usaha:** sedang. Menyentuh model (pembangkit lampiran), `content.py`.

### B13. Format dan penalti
- **Cacat:**
  - Template resmi bisa dibuka lewat tautan di PPT TM slide 13 dan belum pernah dibandingkan dengan naskah.
  - Judul mengapitalkan kata tugas, padahal Guidebook hlm. 11 menulis "sesuai kaidah kebahasaan".
  - Judul di nama file berbeda kata dari judul halaman 1 (risiko −3).
  - Jumlah kata 1.453; bila tanda hubung dan garis miring memisahkan kata menjadi 1.617 (risiko −5). Cara hitung panitia tidak tertulis.
  - Teks tabel, caption, dan afiliasi bukan 12 pt.
- **Asal:** F-01 sampai F-05. **Cek saya:** tidak; template belum saya buka sendiri.
- **Perbaikan:** bandingkan dengan template, betulkan judul dan nama file, dan pangkas naskah ke bawah 1.500 dengan cara hitung yang paling ketat.
- **Usaha:** sedang. Menyentuh `content.py`, `build.py`.

### B14. Kebaruan dan tema tidak dinyatakan
- **Cacat:** rute S0–S3 adalah jawaban baku semua tim. Pembeda nyata naskah (ambang jangan-bangun 76,5%, peta keputusan skala terhadap p0, nilai informasi, *drossing* 250 °C dari CALPHAD) tidak pernah disebut sebagai kebaruan. Tidak ada pembanding rute. Abstrak, kata kunci, dan kesimpulan tidak menyebut emisi, K3, atau residu. Judul "Bertahap" bertentangan dengan "dalam satu langkah".
- **Asal:** P-11, P-18, M-15, K-17, F-07, F-13. **Cek saya:** ya untuk isi naskah.
- **Perbaikan:** satu tabel kecil pembanding rute, satu kalimat kebaruan, satu butir kesimpulan tentang keberlanjutan, dan judul yang cocok dengan isi.
- **Usaha:** kecil sampai sedang. Menyentuh naskah.

### B15. Pasar L3 tidak realistis
- **Cacat:** pendaftaran merek LME menuntut kapasitas minimal 1.000 t/tahun, sedangkan L3 sekitar 33 t/tahun; peleburan dan pencetakan ingot tidak ada di rute. Status aturan bursa timah dalam negeri 2026 tidak bisa dicek pemeriksa.
- **Asal:** P-07, M-17. **Cek saya:** tidak.
- **Perbaikan:** tulis L3 sebagai timah berkadar setara spesifikasi LME yang dijual ke pembeli domestik, bukan ke bursa. **Usaha:** kecil.

### B16. Umpan warisan
- **Cacat:** solder bertimbal menyusut selama 10 tahun umur proyek; pergeseran ke bebas timbal menurunkan Pb dan menaikkan Ag, yang mengubah nilai S2 terhadap S3. Tidak dimodelkan.
- **Asal:** P-05. **Cek saya:** tidak; ini penalaran juri.
- **Perbaikan:** satu skenario sensitivitas dan satu kalimat. **Usaha:** kecil sampai sedang.

### B17. Sitasi Ag tidak mendukung klaimnya
- **Cacat:** "Ag sebagian besar ada di komponen, bukan di solder" tidak didukung abstrak Adie 2017. Angka 0,02% sebenarnya dari USBM RI 8169, yang tidak ada di daftar pustaka dan mengukur satu lot solder bak *wave soldering*, bukan solder board TV.
- **Asal:** cek sitasi B2. **Cek saya:** tidak.
- **Perbaikan:** sitir sumber yang benar dan sebut batasnya. **Usaha:** kecil.

---

## Tingkat C: sedang dan kecil

| ID | Cacat | Asal | Usaha |
|---|---|---|---|
| C1 | Metadata lima entri pustaka: `lme` (judul, tanpa tanggal akses), `us938` (4 dari 7 penemu), `us709` (4 dari 8), `yang2025` (6 dari 8 penulis), `cn827` (tanpa penemu) | cek sitasi, F-21 | kecil |
| C2 | EVPPI Ag "tertinggi" adalah artefak sebaran awal Ag; dengan batas atas 0,05% nilainya nol | E-13 | sedang |
| C3 | Dua puluh masukan Monte Carlo saling bebas; median L2 (1,25 juta) lebih rendah dari angka dasar 1,53 juta yang dilaporkan | E-14 | sedang |
| C4 | "Kadar Sn sebenarnya 52%" adalah Sn/(Sn+Pb); pada basis bebas Al 48,1% | cek angka | kecil |
| C5 | Listrik US$41/t tidak memuat *start-up*; seharusnya US$51/t untuk L2. "906 kWh/t sebanding dengan 792–850" padahal di atas batas atas | cek angka, E-17, K-04 | kecil |
| C6 | "Sobol 0,86; Gambar 4c": Gambar 4c adalah tornado | cek angka, E-18 | kecil |
| C7 | MIVM "divalidasi": kecocokan γ hanya mereproduksi sumber parameternya; meleset 40–175 K dari eksperimen Gao | M-12 | terkait B1 |
| C8 | Neraca "ditutup" karena aliran sisa dihitung sebagai selisih; kadar katoda ≥99,9% adalah target, bukan hasil neraca | M-13, P-12 | kecil |
| C9 | Hampir semua singkatan tidak dipanjangkan; *payable* tidak didefinisikan; p0 tanpa subskrip | F-09 | kecil |
| C10 | Teks dalam Gambar 1, 2, 4, 5 tercetak 5–7 pt; label Gambar 5 tertimpa garis | F-11 | sedang |
| C11 | Kata tidak baku ("katoda", "anoda", "hisap"); istilah asing diperlakukan dua cara | F-08 | kecil |
| C12 | Sembilan butir sistematika Guidebook tidak tampak; Tabel 1 dan 8 dari 12 lampiran tidak dirujuk | F-06, F-20 | kecil |
| C13 | Kepadatan angka: satu bilangan tiap 4,5 kata, tanpa kalimat narasi; berisiko terbaca seperti keluaran mesin | F-22 | sedang |
| C14 | Angka kunci (NPV, IRR, recovery, ambang Ag) tidak dijaga `cek()`; `build.py` tidak mencocokkan angka naskah dengan model | cek angka | sedang |

---

## Yang hanya bisa dilakukan tim

1. Tanya narahubung: cara panitia menghitung kata, dan apakah teks tabel dan caption di bawah 12 pt dihukum.
2. Buka template resmi dan bandingkan halaman 1 secara visual.
3. Bila ada jalur ke REMIND: tanya *payable* solder kasar yang mereka terima sekarang dan tonase board TV sebenarnya. Dua angka itu menjawab A4 dan A5 lebih kuat daripada model apa pun.

## Urutan pengerjaan yang saya sarankan

1. **Sitasi dan klaim yang salah** (A1, A2, B2, B17, C1). Risikonya diskualifikasi dan usahanya kecil.
2. **Model** (A3, A4, A5, B1, B3, B7, B10, B11). Hasilnya menentukan apakah tesis "L2 terbaik" bertahan.
3. **Putuskan tesis** setelah angka baru keluar.
4. **Tulis ulang naskah** (B4, B5, B6, B8, B9, B14, B15, B16, Tingkat C) dengan anggaran kata yang ketat.
5. **Lampiran dan format** (B12, B13) terhadap template resmi.
