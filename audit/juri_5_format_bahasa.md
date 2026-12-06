# Audit Juri 5: Format, Sistematika, Bahasa, Keterbacaan

Peran: juri teknis penulisan dan pemeriksa administrasi. Objek: `paper/output/*.pdf` (24 halaman: isi hlm. 1-4, Daftar Pustaka hlm. 5, Lampiran hlm. 6-24), `paper/script/content.py`, `paper/script/build.py`, `paper/README.md`.

Status file: SELESAI (6 Des 2026). 23 temuan: 0 FATAL, 6 BESAR, 14 SEDANG, 3 KECIL. Yang tidak sempat atau tidak bisa diperiksa ada di bagian akhir.

Dokumen aturan yang dibaca langsung:
- Preliminary Guidebook ECC.pdf, dirender per halaman lalu dibaca sebagai gambar: hlm. 2, 4-23. Aturan format ada di hlm. 10-11, sistematika hlm. 12-13, pengumpulan hlm. 13-14, matriks hlm. 19-21, penalti hlm. 22-23.
- TM 1_ECC.pptx: teks semua slide dan catatan pembicara.
- Notula TM #1: teks penuh.
- Template resmi Google Docs: ternyata bisa dibuka (lihat F-04). Dibaca hanya sebagai teks lewat ekspor; tata letak visualnya tidak terlihat.

Ukuran dari PDF diambil dengan pymupdf (ukuran halaman, kotak teks, font, ukuran font, jarak baris, jumlah kata).

---

## Temuan

### F-01 Judul melanggar "sesuai kaidah kebahasaan": kata tugas dikapitalkan
- Tingkat: BESAR
- Yang diserang: "Distilasi Vakum Bertahap **Untuk** Memisahkan Timah **Dari** Timbal **Pada** Solder Board TV: Penentuan Kemurnian **Dan** Skala **Yang** Layak" (PDF hlm. 1; `content.py:8`; komentar `content.py:7` "Aturan lomba: kapital tiap awal kata."). Nama file juga memuat "Dari".
- Mengapa cacat: Guidebook hlm. 11 butir 1 berbunyi "Judul wajib ditulis menggunakan huruf kapital setiap awal kata **sesuai kaidah kebahasaan**, dicetak tebal (bold), dan ditempatkan di tengah halaman (centered)". Kaidah ejaan (EYD V, pemakaian huruf kapital pada judul) mengecualikan kata tugas seperti di, ke, dari, dan, yang, untuk, pada bila tidak di awal judul. Lima kata tugas dikapitalkan. Ini baris pertama yang dibaca juri dan langsung menyentuh dua kriteria (format 4%, bahasa 3%).
- Status bukti: TERVERIFIKASI (bunyi aturan dari Guidebook hlm. 11; template resmi memuat frasa yang sama). Isi kaidah EYD V: pengetahuan saya, tidak dicek ke dokumen EYD.
- Perbaikan: "Distilasi Vakum untuk Memisahkan Timah dari Timbal pada Solder Board TV: Penentuan Kemurnian dan Skala yang Layak" (lihat juga F-07 soal kata "Bertahap"). Hapus komentar `content.py:7` yang salah.
- Usaha: kecil

### F-02 Judul di nama file berbeda dari judul di naskah
- Tingkat: BESAR (risiko penalti -3)
- Yang diserang: nama file "Distilasi Vakum Bertahap Pemisahan Timah Dari Timbal Solder Board TV_IRIS x GMBB_Extended Abstract_Engineering Case Competition.pdf" (`content.py:9` `JUDUL_FILE`, `build.py:361`) melawan judul naskah di `content.py:8` (18 kata, memakai "Untuk Memisahkan ... Pada ...: Penentuan Kemurnian Dan Skala Yang Layak").
- Mengapa cacat: Guidebook hlm. 11 butir 2: nama dokumen "Judul_Nama Tim_Extended Abstract_Engineering Case Competition". Penalti hlm. 22: "Ketidaksesuaian format penamaan berkas, pengurangan 3 poin". Pemeriksa administrasi yang mencocokkan bagian "Judul" dengan judul di halaman 1 akan melihat judul lain (kata diganti, subjudul dibuang), bukan sekadar titik dua yang dihapus.
- Status bukti: aturan TERVERIFIKASI (Guidebook hlm. 11 dan 22). Apakah panitia menghukum judul yang dipendekkan: PENALARAN SAYA.
- Perbaikan: buat judul tanpa titik dua dan tanpa karakter terlarang, lalu pakai judul itu apa adanya di nama file. Satu variabel saja di `content.py` (hapus `JUDUL_FILE`). Cocokkan juga ejaan nama tim dengan yang terdaftar di platform.
- Usaha: kecil

### F-03 Batas 1.500 kata: selisih aman hanya 47 kata dan bergantung pada cara hitung
- Tingkat: BESAR (risiko penalti -5)
- Yang diserang: hlm. 1-4. `build.py:28` `BATAS_KATA = 1470`, cek di `build.py:345`.
- Hasil ukur saya dari PDF (hlm. 1-4):
  - dipisah spasi (gaya Word): **1.453** (judul+identitas 44, abstrak 132, isi 1.265, kata kunci 11; tabel dan caption ikut)
  - token yang memuat huruf atau angka: 1.448
  - bila tanda hubung dan garis miring memisahkan kata ("Sn-Pb", "solder/bulan", "tekno-ekonomi"): **1.617**, melewati batas
  - bila Daftar Pustaka ikut dihitung: 1.453 + 462 = **1.915**
  - seluruh PDF: sekitar 8.900 kata (Lampiran 6.998 kata)
  - teks di dalam lima gambar tidak terhitung oleh alat mana pun, padahal Gambar 1, 2, 4, 5 memuat banyak teks dan angka
- Mengapa cacat: Guidebook hlm. 11 hanya menulis "Jumlah Kata: 500-1500 kata". Pengecualian "exc. Daftar Pustaka & Lampiran" tertulis hanya pada baris jumlah halaman, tidak pada baris jumlah kata. Template resmi juga tidak menjelaskan apa yang dihitung. Notula: pertanyaan apakah kata dihitung tidak dijawab. Penalti hlm. 22: "Melebihi batas jumlah kata atau halaman yang ditentukan, pengurangan 5 poin". Dengan selisih 3%, satu cara hitung yang berbeda (konversi PDF ke Word, pemisahan tanda hubung, pemenggalan "13,7–" di ujung baris) cukup untuk melewati batas.
- Status bukti: angka TERVERIFIKASI (pymupdf); cara hitung panitia TIDAK BISA DICEK.
- Perbaikan: tanya narahubung secara tertulis apa yang dihitung (simpan jawabannya). Terlepas dari jawaban, turunkan ke sekitar 1.300-1.350 kata. Yang paling murah dipangkas: pengulangan angka abstrak di Kesimpulan, kalimat EVPPI/Sobol, rincian parameter ekonomi di 2.2 yang sudah ada di Lampiran A.
- Usaha: sedang

### F-04 Template resmi ternyata dapat dibuka, tetapi naskah belum pernah dibandingkan dengannya
- Tingkat: BESAR (celah proses; beberapa selisih nyata di bawah)
- Yang diserang: `paper/README.md:41` "Template resmi Google Docs ... tidak ditemukan di Drive yang bisa diakses. Layout ini mengikuti KB §5. Bandingkan dengan template resmi sebelum submit."
- Fakta: tautan template ada di `TM 1_ECC.pptx` slide 13 (hyperlink "Format Extended Abstract ECC"): `https://docs.google.com/document/d/1Wh-XbZdLHNiEgNTMJ8P8P17fG7HdU0rSHDz9IW5YjpQ/edit`. Pada 6 Des 2026 dokumen itu terbuka tanpa login (ekspor teks berhasil). Guidebook hlm. 13 butir 3: "Setiap tim wajib mengikuti ketentuan dan format yang berlaku dalam penulisan Extended Abstract, **mengikuti template**".
- Isi template yang terbaca (teks saja):
  - tabel format sama dengan Guidebook, ditambah baris "Ukuran Huruf (Judul): 14 pt" dan "Ukuran Huruf (Isi): 12 pt"
  - urutan: Judul; baris penulis "Nama Ketua1, Nama Anggota2, Nama Anggota3"; **tiga** baris afiliasi bernomor 1, 2, 3 dengan pola "Program Studi X, Fakultas X, Nama Universitas"; ABSTRAK; 1. PENDAHULUAN; 2. METODOLOGI; 3. HASIL DAN PEMBAHASAN; 4. KESIMPULAN; "Kata Kunci:"; DAFTAR PUSTAKA; LAMPIRAN; "Lampiran X. Judul"
  - tidak ada subjudul (2.1 dst.) di contoh; caption contoh "Gambar X. ..." di bawah gambar; sitasi ganda dicontohkan "[1, 2]"
  - tidak ada abstrak bahasa Inggris, tidak ada nomor halaman
- Selisih naskah terhadap template yang terbaca: (a) dua baris afiliasi untuk tiga penulis, penulis ke-3 memakai superskrip 1 (template: satu baris per penulis); (b) sitasi ganda ditulis "[3], [4]" (benar menurut IEEE, tetapi berbeda dari contoh template "[1, 2]"); (c) subjudul 2.1-3.4 tidak ada di template. Urutan penulis pertama harus ketua tim.
- Yang TIDAK BISA DICEK dari teks: apakah judul, identitas, dan abstrak di template membentang satu kolom penuh atau ikut dua kolom; ukuran huruf afiliasi dan caption; indentasi paragraf; gaya judul bab. Naskah memakai blok satu kolom untuk judul sampai abstrak (`build.py:169-180`); bila template dua kolom sejak awal, itu selisih yang langsung terlihat.
- Status bukti: keberadaan dan isi teks template TERVERIFIKASI (dibaca lewat ekspor teks, diringkas alat baca, bukan kutipan kata per kata); tata letak visual TIDAK BISA DICEK.
- Perbaikan: buka tautan itu di peramban, salin ke Google Docs sendiri, bandingkan halaman 1 berdampingan dengan PDF tim. Sesuaikan blok identitas (tiga baris afiliasi) dan kolom bila berbeda. Perbarui README.
- Usaha: kecil (membandingkan) sampai sedang (bila kolom harus diubah)

### F-05 Banyak teks bukan 12 pt
- Tingkat: SEDANG
- Yang diserang (ukuran terukur di PDF): afiliasi 11 pt (`build.py:173`), caption gambar dan tabel 10 pt (`build.py:193,196`), isi tabel dan catatan tabel 9 pt (`build.py:197-198`), tabel Lampiran 8,5 pt (`build.py:249`), spasi baris tabel 1,0 (`build.py:153`). Hlm. 2: 424 dari 2.380 karakter bukan 12 pt; hlm. 3: 490 dari 1.539.
- Mengapa cacat: Guidebook hlm. 10 "Ukuran Huruf: 12 pt" dan hlm. 11 "Spasi: 1,15"; template "Ukuran Huruf (Isi): 12 pt". Tidak ada pengecualian tertulis untuk caption, tabel, atau afiliasi. Pemeriksa yang kaku bisa memotong nilai "kesesuaian format"; pemeriksa yang longgar tetap melihat Tabel 1 dan 2 sebagai huruf kecil yang dipadatkan untuk menghemat halaman.
- Status bukti: ukuran TERVERIFIKASI (pymupdf); apakah dihitung pelanggaran: PENALARAN SAYA.
- Perbaikan: afiliasi dan caption 12 pt (biaya ruang kecil). Tabel isi minimal 10 pt, atau pindahkan sebagian kolom ke Lampiran. Tanyakan ke narahubung apakah tabel boleh lebih kecil.
- Usaha: sedang (halaman 4 sudah hampir penuh)

### F-06 Sembilan butir sistematika Guidebook tidak tampak sebagai penanda
- Tingkat: SEDANG
- Yang diserang: judul bab dan subbab hlm. 1-4 (`content.py:33,52,53,64,75,76,91,100,118,131`).
- Mengapa cacat: Guidebook hlm. 12-13 mewajibkan sistematika: Judul; Latar Belakang dan Rumusan Masalah; Tujuan dan Ruang Lingkup (wajib memuat "batasan permasalahan, asumsi utama, dan target teknis"); Usulan Solusi Rekayasa; Metodologi; Analisis Awal Kelayakan; Kesimpulan; Kata Kunci; Daftar Pustaka. Naskah memakai empat judul template, lalu menambah subjudul buatan sendiri ("Rute proses", "Model dan data", "Neraca massa, kemurnian, dan recovery", "Peta keputusan dan implementasi"). Karena subjudul toh ditambahkan, juri yang mencentang daftar sembilan butir tidak menemukan satu pun kata "rumusan masalah", "tujuan", "ruang lingkup", "batasan", "usulan solusi", atau "kelayakan" sebagai penanda. Rumusan masalah tidak pernah dinyatakan sebagai pertanyaan; tujuan hanya satu kalimat ("Kajian ini menentukan sampai kemurnian berapa ..."); "batasan permasalahan" tidak ada; "target teknis" hanya tersirat (≥99,9% Sn). Urgensi dan relevansi industri (butir 2) hanya tersirat dari angka nilai Sn.
- Status bukti: isi butir TERVERIFIKASI (Guidebook hlm. 12-13); penilaian keterlihatan: PENALARAN SAYA.
- Perbaikan: ganti nama subjudul agar memuat kata kunci Guidebook, misalnya "2.1 Usulan solusi rekayasa: rute S0-S3", "2.2 Metode, model, dan data", "3.x Analisis awal kelayakan ekonomi". Di paragraf akhir Pendahuluan tulis eksplisit: "Tujuan ...", "Ruang lingkup dan batasan ...", "Asumsi utama ...", "Target teknis ...".
- Usaha: kecil

### F-07 Judul menjanjikan "Distilasi Vakum Bertahap", isi menyatakan distilasi satu langkah
- Tingkat: SEDANG
- Yang diserang: judul (`content.py:8`) melawan hlm. 2 "Distilasi vakum dipilih karena menurunkan Pb dari 51% ke ~1% **dalam satu langkah**" (`content.py:58-59`); satu-satunya "dua tahap" adalah data pabrik pembanding (`content.py:68`).
- Mengapa cacat: Guidebook hlm. 12 butir 1: judul harus "merepresentasikan permasalahan dan konsep solusi engineering yang diajukan secara ringkas dan spesifik". "Bertahap" menempel pada "Distilasi Vakum", sehingga dibaca sebagai distilasi multitahap. Yang bertahap di naskah adalah rute pemurnian (S0-S3) dan investasinya. Judul juga tidak menyebut drossing dan elektrorefining padahal L3 bergantung pada S3. Juri teknis akan menanyakan "tahap distilasi yang mana".
- Status bukti: kutipan TERVERIFIKASI dari naskah; penilaian ambigu: PENALARAN SAYA.
- Perbaikan: pindahkan "bertahap" ke kata yang benar, misalnya "Pemurnian Bertahap Solder Sn-Pb Board TV dengan Distilasi Vakum: ..." atau buang kata itu.
- Usaha: kecil

### F-08 Kata tidak baku menurut KBBI dan perlakuan istilah asing tidak konsisten
- Tingkat: SEDANG
- Yang diserang:
  - "katoda" (abstrak, Tabel 1, 2.1, Kesimpulan; `content.py:24,48,61,82,135`), "anoda" (`content.py:60`): bentuk baku KBBI "katode", "anode".
  - "kap hisap" (hlm. 3; `content.py:97`): baku "isap".
  - "elektrorefining" (abstrak, Gambar 1; `content.py:21`): bentukan campuran, bukan kata Indonesia dan tidak dimiringkan. Padanan: "pemurnian elektrolitik" atau "elektrorafinasi".
  - "terdeposit" (`content.py:61`), "berkoalesensi" (`content.py:42`), "dijalankan per kampanye" (`content.py:68-69`, serapan mentah dari campaign), "menyasar pasar".
  - Istilah Inggris dimiringkan: liquation, drossing, crude tin, payable, payback, heat sink, start-up, direct yield, baghouse, toll refining, dismantling machine furnace. Istilah Inggris TIDAK dimiringkan: flux, recovery, board, brief, level, slag, skim, dross, slime, kettle, fume, smelter, liquidus, database, base case ("Base case memakai Ag", `content.py:124`), assay ("Assay ICP-OES", `content.py:125`), "Rec." di Tabel 1. Juri melihat dua perlakuan untuk hal yang sama dalam satu paragraf (mis. "*drossing*" miring tetapi "dross" tegak).
  - Tersedia padanan baku yang tidak dipakai: fluks (flux), terak (slag), perolehan (recovery), papan sirkuit (board), tingkat (level), lumpur anode (slime).
- Mengapa cacat: Guidebook hlm. 7 butir 1: karya "wajib disusun menggunakan bahasa Indonesia baik dan benar mengacu pada Kamus Besar Bahasa Indonesia (KBBI) Edisi VI". Kriteria "Kualitas Penulisan Bahasa Indonesia dan Penggunaan Terminologi". Kaidah ejaan: unsur bahasa asing yang belum diserap ditulis miring.
- Status bukti: aturan TERVERIFIKASI (Guidebook hlm. 7). Status baku tiap kata: pengetahuan saya, belum dicek ke KBBI VI daring (cek "katode", "anode", "isap", "fluks", "koalesensi" sebelum mengganti).
- Perbaikan: ganti ke bentuk baku; tetapkan satu aturan: istilah asing dimiringkan setiap kali muncul, atau diberi padanan Indonesia pada kemunculan pertama lalu padanan itu dipakai terus.
- Usaha: kecil sampai sedang (juga teks di dalam gambar dan Lampiran)

### F-09 Singkatan, simbol, dan kode tidak dijelaskan saat pertama muncul
- Tingkat: SEDANG
- Yang diserang:
  - Abstrak: "MIVM", "CALPHAD", "NPV", "IRR", "REMIND", "(S0)...(S3)", "(L2)", "(L3)" tanpa kepanjangan. MIVM baru dipanjangkan di 2.2 (`content.py:67`); CALPHAD tidak pernah.
  - Tidak pernah dipanjangkan di mana pun di isi: LME, WACC, CAPEX, OPEX, PPh, EOQ, EVPI/EVPPI, NAB, ICP-OES, K3, B3, PCB, BS EN, CO2e, "Nm3".
  - "payable": istilah kunci seluruh keputusan, tidak pernah didefinisikan (persentase nilai logam terkandung yang dibayar pembeli). Dipakai dengan dua arti: payable solder kasar saat ini (p0) dan payable produk.
  - "p0": ditulis "p0" tegak tanpa subskrip (`content.py:47`), padahal Cu6Sn5 dan CO2 diberi subskrip. Muncul di Tabel 2, Gambar 3, Kesimpulan tanpa pengingat.
  - "S" dan "L" tidak pernah dinyatakan singkatan dari apa (tahap proses, level produk). Pembaca harus menghafal delapan kode (S0-S3, L0-L3). L0 dan p0 didefinisikan hanya sekali di dalam tanda kurung di hlm. 1; hlm. 3-4 dan Kesimpulan memakainya tanpa pengingat. Gambar 1 menandai L1-L3 dengan garis biru kecil tanpa keterangan.
  - Tabel 2: "rb", "jt", "th" bukan singkatan baku; teks memakai "ribu/tahun", "juta". "ΔPendapatan" dijelaskan di catatan, tetapi "Ambang p0" butuh dua kali baca.
- Mengapa cacat: kriteria "Kualitas Penulisan Bahasa Indonesia dan Penggunaan Terminologi" (3%) dan "Keterbacaan dan Kejelasan Penyajian Dokumen" (3%). Abstrak harus bisa berdiri sendiri. Juri case 02 berlatar metalurgi belum tentu akrab dengan EVPPI, Sobol, EOQ; juri ekonomi belum tentu akrab dengan MIVM dan CALPHAD.
- Status bukti: TERVERIFIKASI dari naskah (pencarian di `content.py`); dampak: PENALARAN SAYA.
- Perbaikan: panjangkan tiap singkatan pada kemunculan pertama (abstrak dan isi diperlakukan terpisah). Tulis "tahap proses S0-S3" dan "level produk L0-L3" sekali. Definisikan payable dalam satu klausa. Buang singkatan yang muncul sekali saja (EOQ, EVPI). Ulangi arti L2 dan p0 di Kesimpulan.
- Usaha: sedang (menambah kata, bertabrakan dengan F-03)

### F-10 Gambar dirujuk tidak berurutan
- Tingkat: SEDANG
- Yang diserang: urutan rujukan pertama di teks: Gambar 1 (hlm. 1), Gambar 2a (hlm. 2), Gambar 2c lalu 2b (hlm. 3; `content.py:113-114`), **Gambar 4c (hlm. 3; `content.py:115`) sebelum Gambar 3** (hlm. 4; `content.py:121`), Gambar 4a-b, Gambar 5. Gambar 3 diletakkan di hlm. 3 sebelum kalimat yang merujuknya (hlm. 4). Gambar 4 berada di hlm. 4 padahal pertama dirujuk di hlm. 3.
- Mengapa cacat: konvensi penulisan ilmiah (dan gaya IEEE yang diwajibkan untuk sitasi): gambar dinomori menurut urutan rujukan pertama. Pembaca yang mengikuti "Gambar 4c" di hlm. 3 harus membalik ke hlm. 4, melewati Gambar 3 yang belum diperkenalkan.
- Status bukti: TERVERIFIKASI dari naskah; aturan urutan: PENALARAN SAYA (tidak tertulis di Guidebook).
- Perbaikan: pindahkan kalimat Sobol ke 3.4 setelah Gambar 3, atau tukar nomor; rujuk 2b sebelum 2c atau tukar panel.
- Usaha: kecil

### F-11 Teks di dalam gambar 5-7 pt, sebagian abu-abu, sebagian bertumpuk
- Tingkat: SEDANG
- Yang diserang: Gambar 1, 2, 4, 5 (hlm. 2-4). `model/gambar.py` membuat gambar selebar 3,05 inci lalu ditempel 7,6 cm (2,99 inci), jadi ukuran huruf cetak hampir sama dengan angka di kode: label sumbu 6 pt (`gambar.py:243,264,302,326,340,381`), label tik dan anotasi 5,5-5,8 pt (`gambar.py:210,212,216,241,263,322,337,339,378`), "operasi" 5 pt dan "CAPEX US$... rb" 5,3 pt di Gambar 5 (`gambar.py:367,369,375`), subjudul kotak proses Gambar 1 5,8 pt abu-abu #666666 (`gambar.py:146`), massa aliran 5,6 pt (`gambar.py:165,169`). Gambar 3 (3,5 inci diperkecil ke 2,99) jatuh ke 5,6-6,8 pt.
- Cacat yang terlihat:
  - Seluruh teks gambar kurang dari separuh ukuran teks isi (12 pt). Kondisi operasi tiap tahap, yang justru diminta case ("kondisi operasi"), hanya ada sebagai teks abu-abu 5,8 pt di Gambar 1 ("250–350 °C", "~250 °C, Cu6Sn5 + S", "sulfat, 0,35 V").
  - Gambar 5: label "CAPEX US$320 rb" tertimpa garis putus-putus G2 tepat di "rb"; kotak keterangan G0-G2 diletakkan di dalam baris "L3 sel S3" dan dipotong garis G0 dan G1.
  - Gambar 2b: catatan "payback (○): L1 0,7; L2 1,2; L3 2,1 th" abu-abu 5,8 pt; sumbu memakai "-0,5" (tanda hubung) sedangkan Gambar 2c memakai "−105" (tanda minus).
  - Gambar 2a: segmen ditulis "87,7%", "11,4", "0,9%": satu baris, dua cara menulis persen.
  - Gambar 5 punya judul di dalam gambar ("Peta jalan bertahap dan gerbang keputusan") yang mengulang caption; Gambar 2 dan 4 memakai judul panel di dalam gambar, sedangkan caption tidak menjelaskan panel (a), (b), (c) ("Gambar 2. Kinerja L1–L3 pada 7,5 t solder/bulan.", "Gambar 4. Ketidakpastian keputusan (Monte Carlo, 20 parameter).").
  - Huruf gambar sans-serif (bawaan matplotlib), teks naskah Times New Roman.
  - Garis penanda L1, L2, L3 di kiri Gambar 1 tanpa legenda warna; warna yang sama dipakai di Gambar 2-4 tanpa pernyataan.
- Mengapa cacat: kriteria "Keterbacaan dan Kejelasan Penyajian Dokumen" (3%). Dicetak A4 atau dibaca di layar 100%, huruf 5 pt abu-abu sulit dibaca; juri tidak akan memperbesar.
- Status bukti: ukuran huruf TERVERIFIKASI (kode gambar dan lebar tempel terukur di PDF); tumpukan label TERVERIFIKASI (potongan render 260 dpi); dampak: PENALARAN SAYA.
- Perbaikan: naikkan semua huruf gambar ke minimal 7 pt dan warna teks ke #191919; kurangi isi tiap gambar (Gambar 4 cukup panel a; panel b-c ke Lampiran); geser label CAPEX L2 dan kotak gerbang; tulis panel di caption.
- Usaha: sedang

### F-12 Tata letak teks: celah kata lebar, satuan terpisah, subjudul yatim
- Tingkat: SEDANG
- Yang diserang (hlm. 1-4 seperti terlihat juri):
  - Rata kiri-kanan pada kolom 7,6 cm, 12 pt, tanpa pemenggalan kata: banyak baris berisi 3-4 kata dengan celah lebar. Contoh hlm. 1 "Kajian    ini    menentukan    sampai"; hlm. 2 "≤0,1%    sebelum    distilasi    karena", "Kelayakan    dihitung    inkremental"; hlm. 3 "limbah    B3    berizin    [13].    Distilasi", "L2    melampaui    L1    pada    5,0    t".
  - Angka terpisah dari satuannya di ujung baris: hlm. 1 "7,5 t | solder/bulan"; hlm. 3 "~73 t | CO2e/tahun"; hlm. 4 "7,5 | t, L3 pada 97%", "13,7– | 30,5 t"; hlm. 2 "6 | t/hari".
  - Subjudul yatim: "3.2 Energi, emisi, dan K3" berdiri sendiri di dasar kolom kanan hlm. 2, isinya mulai di hlm. 3.
  - Subjudul menempel tanpa jarak pada caption atau tabel di atasnya: "2.2 Model dan data" tepat di bawah caption Gambar 1; "3.3 Kelayakan ekonomi" tepat di bawah "(Lampiran K)."; "3.4 ..." tepat di bawah caption Gambar 2.
  - Subjudul "3.1 Neraca massa, kemurnian, dan recovery" patah dua baris.
  - Hlm. 3 kolom kanan dan hlm. 4 kolom kiri hampir seluruhnya gambar; teks 3.4 terpotong-potong di antara empat gambar.
- Mengapa cacat: kriteria "Keterbacaan dan Kejelasan Penyajian Dokumen" (3%).
- Status bukti: TERVERIFIKASI dari render PDF; dampak nilai: PENALARAN SAYA.
- Perbaikan: aktifkan pemenggalan otomatis bahasa Indonesia di Word (atau sisipkan tanda hubung lunak pada kata panjang); pakai spasi tak-putus antara angka dan satuan (U+00A0) di `content.py`; `keep_with_next` untuk h2 (`build.py:188`); beri satu baris kosong sebelum h2 yang mengikuti gambar atau tabel.
- Usaha: kecil sampai sedang

### F-13 Kesimpulan tidak memuat dampak keberlanjutan dan hanya mengulang angka abstrak
- Tingkat: SEDANG
- Yang diserang: 4. KESIMPULAN (hlm. 4; `content.py:132-136`).
- Mengapa cacat: Guidebook hlm. 13 butir 7: kesimpulan "memuat sintesis dari solusi engineering yang diajukan, kontribusi teknis yang diharapkan, serta potensi dampaknya terhadap penyelesaian permasalahan **dan keberlanjutan industri**". Empat butir kesimpulan seluruhnya soal mekanisme flux, recovery, NPV, dan ambang. Tidak ada kata tentang emisi (padahal 3.2 punya angka 73 t CO2e/tahun), pengelolaan Pb, atau sirkularitas, yang justru tema lomba. Butir (3) dan (4) hampir kata per kata sama dengan tiga kalimat terakhir abstrak. Rekomendasi tindakan untuk REMIND (mis. assay dulu) tidak muncul di kesimpulan.
- Status bukti: aturan TERVERIFIKASI (Guidebook hlm. 13); penilaian: PENALARAN SAYA.
- Perbaikan: ganti satu butir dengan kalimat dampak keberlanjutan (Pb 97,5% keluar sebagai kondensat terjual, emisi terhindar) dan satu kalimat rekomendasi langkah pertama.
- Usaha: kecil

### F-14 Daftar Pustaka: entri IEEE tidak lengkap dan tidak seragam
- Tingkat: SEDANG
- Yang diserang (hlm. 5; `content.py:141-178`):
  - [2] LME dan [10] NIST: sumber daring tanpa tanggal akses; [2] juga tanpa tahun. IEEE mensyaratkan tanggal akses untuk sumber web.
  - [6] paten CN 101570827B: tanpa nama penemu maupun pemegang paten, langsung judul. Ini sumber yang paling sering disitasi di isi (lima kali) dan dasar koreksi 255 K, tetapi entri paling kurus.
  - [13] PP 22/2021 ditutup "Jakarta, 2021" tanpa nomor Lembaran Negara, sedangkan [14] dan [15] memakai "Berita Negara RI Tahun ... Nomor ...": tiga peraturan, dua pola.
  - [8] berjudul "... in a **fluosilicic acid** system", tetapi disitasi untuk "elektrorefining **sulfat**" dan pengendapan PbSO4 (hlm. 2; `content.py:60-61`). Juri yang membaca daftar pustaka melihat judul sumber tidak cocok dengan klaim. (Substansi: wilayah juri lain; di sini dicatat karena terlihat dari daftar pustaka saja.)
  - [14] berjudul baku mutu emisi "bagi Usaha dan/atau Kegiatan **Pertambangan**", dipakai sebagai dasar target emisi Pb fasilitas daur ulang (hlm. 3). Keberlakuannya akan dipertanyakan.
  - [1] sumber utama adalah case brief panitia: wajar, tetapi tanpa nomor halaman atau tautan.
  - Tanda petik lurus ("...") di semua entri, bukan petik tipografis; "hlm." dan "dan" dilokalkan (konsisten, boleh), tetapi nama bulan campur ("12 Des. 2023", "1 Sep. 2010").
  - Notula TM: referensi "disarankan 5-10 tahun ke belakang". Tiga entri lebih tua dari 10 tahun: [11] 2000, [6] 2010, [3] 2012. Bukan pelanggaran, tetapi [6] dan [11] menopang inti model.
- Mengapa cacat: Guidebook hlm. 13 butir 9-10: "Seluruh sumber wajib dicantumkan sesuai dengan gaya sitasi yang ditetapkan", "Gaya sitasi: IEEE". Kriteria format 4%.
- Status bukti: isi entri TERVERIFIKASI dari PDF hlm. 5; ketentuan IEEE: pengetahuan saya. Metadata tujuh entri ber-DOI dicek ke Crossref, hasilnya di F-21.
- Perbaikan: tambah "(diakses 3 Des. 2026)" pada [2], [10]; isi penemu dan pemegang paten [6]; seragamkan pola peraturan; ganti atau tambah sumber untuk elektrolit sulfat.
- Usaha: kecil

### F-15 Metadata PDF menunjukkan pembuatan otomatis
- Tingkat: KECIL
- Yang diserang: properti PDF: Author = "python-docx", Creator = "WPS Writer", Title kosong.
- Mengapa cacat: pemeriksaan orisinalitas (Guidebook hlm. 19 butir 1) bisa membuka properti berkas. "python-docx" sebagai penulis memancing pertanyaan tentang cara naskah dibuat; judul kosong tampak tidak rapi.
- Status bukti: TERVERIFIKASI (pymupdf `metadata`).
- Perbaikan: isi `doc.core_properties.author` dengan nama tim dan `title` dengan judul sebelum menyimpan.
- Usaha: kecil

### F-16 Font di luar Times New Roman dan garis tabel masuk margin (Lampiran)
- Tingkat: KECIL
- Yang diserang: font "MS-PGothic" muncul di hlm. 10, 18, 19, 20 (glif pengganti untuk simbol); garis tabel Lampiran hlm. 8, 9, 11, 12, 13 berakhir di 18,56-18,70 cm (margin kanan seharusnya mulai 18,50 cm); teks rata kanan-kiri di hlm. 1, 2, 5 menjorok sampai 18,64 cm.
- Mengapa cacat: Guidebook hlm. 10-11: Times New Roman; margin kanan 2,5 cm. Selisih 1-2 mm, tidak terlihat mata, tetapi terukur.
- Status bukti: TERVERIFIKASI (pymupdf).
- Perbaikan: simbol yang jatuh ke MS-PGothic adalah "≫" (hlm. 10) dan angka berlingkar ①-⑧ (hlm. 18-20); ganti dengan ">>"/"jauh lebih besar dari" dan "(1)"-"(8)". Set lebar tabel Lampiran eksplisit 16,0 cm.
- Usaha: kecil

### F-17 Lampiran memuat catatan kerja internal dan pengakuan bahwa sebagian angka berasal dari "cuplikan pencarian (sumber tidak bisa dibuka)"
- Tingkat: BESAR (menyentuh ketentuan integritas; bukan FATAL selama angkanya benar, tetapi mengundang pemeriksaan)
- Yang diserang (teks yang akan dibaca juri):
  - hlm. 17, Lampiran J.1, judul tabel tebal: "**Ketahanan terhadap angka yang hanya dari cuplikan pencarian** (sumber tidak bisa dibuka)", lalu baris "600 (cuplikan)", "GB50919 (cuplikan)", "55% (dealer, cuplikan)", "p0 = 60% (asumsi lama)", "p0 = 70% (tanpa bukti dealer, sisi pesimis)", dan kalimat "Keputusan level tidak bergantung pada angka cuplikan".
  - hlm. 7, Lampiran A: "(Chin. J. Nonferrous Met. 2013, cuplikan)", "(praktik pabrik Sn Tiongkok, cuplikan)".
  - hlm. 8, Lampiran A, baris `susut_tahun`: "Lampiran (scan) **belum dicek** per jenis mesin".
  - hlm. 17, Lampiran J.1: "NPV L2 sebelum pajak, recovery **laporan lama**", sumber "laporan Analisis case (cek konsistensi **mesin TEA**)".
  - hlm. 17-18, kolom Sumber: "**catatan riset tim (Des 2026)**" empat kali (hasil penggantian otomatis nama file di `build.py:237`).
  - hlm. 15: "partisi sulfat belum terverifikasi"; hlm. 22: "Biaya tahap kedua ini belum dihitung".
- Mengapa cacat: Guidebook hlm. 7 butir 2: "Peserta wajib memastikan bahwa seluruh data, referensi, asumsi, model, perhitungan, dan informasi pendukung yang digunakan memiliki dasar yang dapat dipertanggungjawabkan"; butir 3 dan penalti hlm. 23: pemalsuan data atau referensi berakibat diskualifikasi. Naskah sendiri menyatakan ada angka yang sumbernya tidak pernah dibuka. "Cuplikan pencarian" juga terbaca sebagai jejak riset lewat mesin pencari atau AI (notula: AI boleh, asalkan dapat dipertanggungjawabkan). Parameter p0 = 55%, yang menurut naskah paling menentukan NPV (indeks Sobol 0,86), termasuk yang berlabel "cuplikan". "Laporan lama", "asumsi lama", "mesin TEA", "belum dicek" adalah bahasa kerja tim, bukan bahasa laporan.
- Status bukti: kutipan TERVERIFIKASI dari teks PDF hlm. 7, 8, 15, 17, 18, 22; aturan TERVERIFIKASI (Guidebook hlm. 7, 23); reaksi juri: PENALARAN SAYA.
- Perbaikan: buka dan verifikasi tiap sumber berlabel "cuplikan", lalu sitasi secara penuh, atau ganti dengan sumber yang bisa dibuka (paten, standar). Bila tetap tidak bisa dibuka, nyatakan sebagai "asumsi" dengan rentang, tanpa kata "cuplikan". Hapus "laporan lama", "asumsi lama", "mesin TEA", "belum dicek"; selesaikan pengecekan lampiran PMK atau hapus kalimatnya. Ganti "catatan riset tim" dengan sumber aslinya.
- Usaha: sedang

### F-18 Puluhan sumber di Lampiran tidak ada di Daftar Pustaka dan tidak disitasi dengan IEEE
- Tingkat: BESAR
- Yang diserang: Lampiran A, C, H, I, J, K (hlm. 6-8, 10, 15-19). Sumber yang disebut gaya penulis-tahun atau nama saja dan TIDAK ada di Daftar Pustaka hlm. 5: "Dai & Yang 2000", "USBM RI 8169", "USBM 1976", "Chin. J. Nonferrous Met. 2013", "GB50919-2013", "ITA 2020", "Aurubis EFD Tin 2025", "Vacuum 2025", "Mysteel", "OneMine", "metalcharts, 3 Des 2026", "Fortune 30 Okt 2026", "listing CHMM", "Henan Dming", "Kepgub Banten 703/2025", "UU 7/2021 (HPP)", "PMK 72/2023", "Kepmen ESDM 163.K/2021", "Kepmenakertrans 102/2004", "Permendag 5-6/2026", "OSHA", "liputan pendanaan Mei 2025", "pernyataan perusahaan, Mei 2025", "klaim perusahaan". Sumber yang ada di Daftar Pustaka pun di Lampiran ditulis "Gao dkk. 2018", "Kong 2012", "Adie dkk. 2017", "Pu dkk. 2018", "Yang dkk. 2025", bukan [4], [3], [16], [12], [8].
- Mengapa cacat: Guidebook hlm. 13 butir 9: Daftar Pustaka "memuat **seluruh** referensi yang digunakan dalam penyusunan Extended Abstract. Seluruh sumber wajib dicantumkan sesuai dengan gaya sitasi yang ditetapkan"; butir 10 "Gaya sitasi: IEEE". Lampiran adalah bagian dari berkas yang dinilai. Kriteria "Data, Referensi & Asumsi" 10% (wilayah juri lain) ikut terkena: tabel asumsi adalah jawaban tim atas permintaan case "tabel asumsi terpisah", tetapi sumbernya tidak bisa dilacak pembaca.
- Status bukti: TERVERIFIKASI (teks Lampiran dibandingkan dengan 16 entri hlm. 5; aturan Guidebook hlm. 13).
- Perbaikan: tambahkan sumber Lampiran ke Daftar Pustaka (Daftar Pustaka tidak dihitung dalam batas halaman) dan ganti penyebutan di Lampiran dengan nomor [n]. `build.py:44-55` saat ini hanya menomori sitasi dari abstrak dan isi; perluas ke Lampiran.
- Usaha: sedang

### F-19 Lampiran berupa keluaran program yang belum disunting: nama variabel kode, notasi ASCII, rujukan silang rusak, tabel tanpa nomor
- Tingkat: SEDANG
- Yang diserang (hlm. 6-24, 19 halaman, sekitar 7.000 kata, hampir lima kali panjang isi):
  - Lampiran A dan I menampilkan nama variabel kode sebagai "Parameter": `harga_sn`, `s1_cu_ke_cu6sn5`, `s0_snpb_ke_skim`, `s2_dt_industri`, `eta_vdf`, `d_pay`, `w_v1`, `m_capex`, `s2_kru_bersama` (hlm. 6-8, 15-16), dan label baris `skim_S0`, `dross_S1`, `crude_S2` (hlm. 9). Sekitar 70 kemunculan pengenal bergaya snake_case di hlm. 6-8 dan 15-16.
  - Notasi ketikan: "250 C", "1.200 C" tanpa tanda derajat (hlm. 6-7) padahal hlm. 10 memakai "°C"; "<=10 Pa", ">=99,9%", "->", "x" untuk kali, "@300 C", "@7,5 t", "@12%" (hlm. 6-8, 10, 13-17, 23); "4,64e+04" (hlm. 10); "γ_Pb", "β_Pb", "p*_Pb", "η_vdf", "V_sel" dengan garis bawah sebagai pengganti subskrip (hlm. 10, 16, 17); "OKSIDA" dan "SALAH SATU" huruf kapital semua (hlm. 7, 22).
  - Rujukan silang rusak akibat penggantian otomatis (`build.py:228-232`): hlm. 17 "lihat **Lampiran G dan Lampiran G**" dan "lihat **Lampiran G–Lampiran G**"; hlm. 16 "sampel **Lampiran I–9.2**".
  - Tabel Lampiran tidak bernomor dan tidak bercaption; tabel yang terpotong halaman tidak mengulang kepala tabel (hlm. 7, 8, 17, 24 dibuka dengan baris lanjutan tanpa kepala). Tabel level di hlm. 8 muncul tanpa judul apa pun.
  - Huruf tabel 8,5 pt (lihat F-05). Kolom "Sumber / status" di Lampiran A sempit sehingga satu sel memanjang 10 baris.
  - Gambar G.1 (hlm. 14) adalah Gambar 3 yang sama, diperbesar hingga setengah halaman dengan huruf sekitar 14 pt; Gambar B.1 memuat tabel aliran sebagai gambar dengan huruf sekitar 5,7 pt, lalu tabel yang hampir sama diulang di bawahnya (B.1).
  - "L.5 Gambar pendukung" (hlm. 24) hanya daftar gambar lampiran lain; hlm. 24 dibuka dengan dua baris sisa tabel jadwal.
  - Istilah Inggris tegak di Lampiran K: eyewash, safety shower, interlock, LOTO, busbar, ladel, goggle, baseline, action level, throughput, entrainment, commissioning; "kap hisap"; "paper" ("Tabel 9 paper yang sama", hlm. 10).
  - Lampiran B mengaku "kadar 100% di tabel hanya artefak" (hlm. 9, juga di Gambar B.1): angka yang diakui salah tetap dicetak di tabel neraca massa.
- Mengapa cacat: template: "Lampiran X. Data dan Dokumen Pendukung (jika diperlukan)". Lampiran 19 halaman untuk naskah 4 halaman terbaca sebagai cara menghindari batas halaman, dan kualitas suntingannya jauh di bawah hlm. 1-4. Kriteria keterbacaan dan bahasa berlaku untuk seluruh dokumen.
- Status bukti: TERVERIFIKASI (teks dan render PDF hlm. 6-24).
- Perbaikan: beri nama Indonesia untuk tiap parameter (simbol kode boleh di kolom kedua); ganti notasi ASCII di `model/case02_model.py` pada tahap cetak; perbaiki `ganti_rujukan_seksi` agar rentang "§6–§7" menjadi "Lampiran G" sekali; nomori tabel ("Tabel A.1 ..."), aktifkan pengulangan baris kepala; buang Gambar G.1 dan L.5; pangkas Lampiran ke yang benar-benar dirujuk.
- Usaha: sedang sampai besar

### F-20 Tabel 1 dan delapan dari dua belas Lampiran tidak pernah dirujuk dari isi
- Tingkat: SEDANG
- Yang diserang: isi hlm. 1-4 hanya merujuk Lampiran A, J, K, L (`content.py:50,73,99,127`). Lampiran B, C, D, E, F, G, H, I tidak disebut sama sekali, padahal memuat neraca massa, MIVM, CALPHAD, arus kas, dan Monte Carlo yang menjadi dasar angka di isi. "Tabel 1" tidak pernah dirujuk di kalimat mana pun (hanya ada di caption); Tabel 2 dirujuk sekali.
- Mengapa cacat: konvensi penulisan ilmiah: setiap tabel, gambar, dan lampiran dirujuk dari teks. Juri yang ingin memeriksa "989 °C" atau "EVPPI US$12 ribu" tidak diberi tahu harus membuka lampiran mana, dan Lampiran tidak bernomor halaman.
- Status bukti: TERVERIFIKASI (pencarian "Lampiran [A-L]" dan "Tabel 1" pada teks hlm. 1-4).
- Perbaikan: tambahkan rujukan pendek di tempat angka muncul: "(Tabel 1)", "(Lampiran B)", "(Lampiran C)", "(Lampiran D)", "(Lampiran F)", "(Lampiran G)", "(Lampiran H)", "(Lampiran I)". Biaya sekitar 16 kata.
- Usaha: kecil

### F-21 Entri [8]: dua penulis hilang; entri [11]: nomor terbitan hilang
- Tingkat: SEDANG
- Yang diserang: hlm. 5 [8] "Y. Yang, Z. Wang, X. Wang, W. Xu, H. Yuan, dan Q. Liu, ..." (`content.py:157-159`). Crossref untuk DOI 10.3390/ma18174122 mencatat **delapan** penulis: Y. Yang, Z. Wang, X. Wang, W. Xu, H. Yuan, Q. Liu, **R. Xu, L. Yang**. [11] Tao 2000: Crossref mencatat vol. 363, no. 1-2; naskah tanpa nomor terbitan (`content.py:164-165`).
- Mengapa cacat: daftar penulis yang dipotong dengan "dan" sebelum nama keenam menyatakan hal yang salah tentang sumber. Gaya IEEE: tulis semua penulis, atau penulis pertama diikuti "et al." (dkk.) bila lebih dari enam. Komentar `content.py:139-140` menyatakan metadata sudah dicek ke Crossref; untuk [8] pengecekan itu meleset. Pada lomba dengan sanksi "pemalsuan referensi", kesalahan metadata sebaiknya nol.
- Status bukti: TERVERIFIKASI (Crossref API, 6 Des 2026). Tujuh DOI dicek: [3], [4], [9], [12], [16] cocok (judul, penulis, jurnal, volume, nomor, halaman); [8] dan [11] seperti di atas. Paten [5], [6], [7] dan peraturan [13]-[15] TIDAK DICEK.
- Perbaikan: tulis delapan penulis atau "Y. Yang dkk."; tambahkan "no. 1–2" pada [11].
- Usaha: kecil

### F-22 Gaya tulisan: kepadatan angka tanpa narasi, pola kalimat seragam, dan jejak proses otomatis
- Tingkat: SEDANG (risiko kepercayaan; AI tidak dilarang)
- Yang diserang:
  - Kepadatan angka: 279 bilangan dalam 1.265 kata isi (satu bilangan tiap 4,5 kata); abstrak 23 bilangan dalam 132 kata. 48 pasang tanda kurung dan 15 titik koma di isi. Contoh satu kalimat (hlm. 4; `content.py:121-122`): "L2 melampaui L1 pada 5,0 t solder/bulan, dan L3 melampaui L2 pada 17,6 t solder/bulan atau ~700 t board/bulan (Gambar 3). Titik silang L2–L3 tidak bergantung pada p0, tetapi bergeser ke 13,7–30,5 t bila Sn ke katoda 98,5–96,0%."
  - Pola berulang: klaim, titik dua, penjelasan ("Rute usulan: ...", "EVPPI tertinggi ada pada kadar Ag umpan (US$12 ribu): Ag ikut ..."); kalimat dibuka simbol atau angka ("Al 9,9% di brief ...", "Cu 4,6% mengikat ...", "Zn (−52,8%) dan Al (−24,7%) turun ..."); "karena" 11 kali, "sehingga" 6 kali; kesimpulan bernomor (1)-(4) dalam satu paragraf.
  - Tidak ada kalimat narasi: siapa REMIND, mengapa masalah ini penting bagi industri, apa arti hasil bagi pabrik. Pembaca langsung dihadapkan pada angka di kalimat pertama.
  - Deretan metode dalam 4 halaman: MIVM, CALPHAD (pycalphad), EOQ, Monte Carlo 10.000 iterasi, indeks Sobol, EVPI/EVPPI, masing-masing satu klausa tanpa penjelasan. Afiliasi di hlm. 1 bukan metalurgi. Juri akan menguji apakah tim menguasai tiap metode; naskah tidak memberi pegangan.
  - Jejak otomatis yang terlihat pembaca: nama variabel kode di Lampiran (F-19), "cuplikan pencarian" (F-17), metadata "python-docx" (F-15), rujukan silang hasil ganti otomatis (F-19).
- Mengapa cacat: Guidebook hlm. 19 butir 1: pemeriksaan administratif dan orisinalitas mendahului penilaian substansi; hlm. 5 butir 6: karya harus "hasil pemikiran dan pekerjaan orisinal peserta". Notula: AI boleh "dengan catatan seluruh penggunaan dari AI dapat dipertanggungjawabkan". Gaya ini tidak melanggar aturan, tetapi menurunkan keterbacaan (3%) dan membuat juri memeriksa lebih keras.
- Status bukti: hitungan TERVERIFIKASI (dari teks PDF); kesan juri: PENALARAN SAYA. Kemiripan teks dengan sumber lain dan skor detektor AI: TIDAK BISA DICEK (tidak ada alatnya di sini, dan naskah tidak boleh dikirim ke layanan luar).
- Perbaikan: di tiap paragraf, satu kalimat pembuka tanpa angka yang menyatakan maksud; pindahkan angka sekunder ke tabel atau Lampiran; buang metode yang hanya disebut (EOQ, EVPI) atau beri satu kalimat alasan; tambah dua kalimat konteks REMIND dan urgensi di awal Pendahuluan.
- Usaha: sedang

### F-23 Ketidakkonsistenan kecil pada batas, notasi, dan satuan
- Tingkat: KECIL
- Yang diserang:
  - Batas keputusan: abstrak "di atas 17,6 t", "melebihi 0,085%", "sudah di atas 76,5%" (`content.py:24-26`); kesimpulan "≥17,6 t", "≥0,085%", "≥76,5%" (`content.py:135-136`); isi "Ag ≥0,085%" (`content.py:124`); Gambar 5 "p0 <76,5%". Tepat di batas, abstrak dan kesimpulan memberi jawaban berbeda.
  - "~" dipakai 10 kali sebagai "kira-kira" ("~250 °C", "~1.244 °C", "~99%", "~US$41/t", "~700 t"); bukan tanda baku Indonesia. Pakai "sekitar" atau "±".
  - Satuan uang dan waktu: teks "US$159 ribu/tahun", "US$1,53 juta"; Tabel 2 "US$ rb/th", "US$ jt", "th"; Gambar 2 "US$ ribu/tahun", "th"; Gambar 5 "rb".
  - Tabel 1: kolom "Sn (%)" tanpa tanda persen di sel, kolom "Rec. Sn" dengan tanda persen di sel; kepala "Rec. Sn" singkatan Inggris.
  - "10 poin payable" (`content.py:36`): maksudnya poin persentase.
  - "Pb darah 30 µg/100 ml": simbol liter sebaiknya "mL" atau tulis "µg/dL".
  - "susut 16 tahun" (`content.py:71`): istilah akuntansi yang dimaksud "penyusutan"; "jadi S2 dijalankan" (`content.py:68`): kata hubung ragam cakap.
  - Kata kunci: dua dari lima berbahasa Inggris ("crude tin", "drossing").
  - Daftar Pustaka dan Lampiran satu kolom, sedangkan aturan menulis "Portrait (2 Kolom)" tanpa pengecualian (bandingkan dengan template, F-04).
- Status bukti: TERVERIFIKASI dari naskah; kaidah: pengetahuan saya.
- Perbaikan: seragamkan operator batas (pilih ≥ atau >), satuan, dan notasi; tulis kepanjangan.
- Usaha: kecil

Tidak ada temuan bertingkat FATAL di wilayah ini. Yang paling dekat adalah F-17 bila juri membaca "sumber tidak bisa dibuka" sebagai data tanpa dasar.

---

## Ketidakcocokan ringkasan tim (KNOWLEDGE_BASE_ECC.md) dengan dokumen asli

1. KB baris 92 "Judul: Huruf kapital tiap awal kata, bold, centered" menghilangkan frasa "**sesuai kaidah kebahasaan**" (Guidebook hlm. 11). Akibat langsung: F-01. Slide 16 PPT juga menghilangkannya; Guidebook dan template memuatnya.
2. KB baris 99 menulis struktur template seolah sudah dilihat, sedangkan `paper/README.md:41` menyatakan template tidak ditemukan. Template dapat dibuka dari tautan di PPT slide 13 (F-04).
3. KB baris 83 "judul 14 pt (template)": benar menurut template; Guidebook sendiri hanya menulis "Ukuran Huruf: 12 pt" (hlm. 10). Cocok, tetapi sumbernya template, bukan Guidebook.
4. KB baris 95 "Identitas: nama ketua/anggota + prodi/fakultas/universitas": cocok dengan template, tetapi template memberi tiga baris afiliasi (satu per orang); naskah dua baris.
5. KB menyebut sembilan butir sistematika; Guidebook hlm. 12-13 menomori sepuluh (butir 10 "Gaya sitasi: IEEE"). Tidak berdampak.
6. KB 6.2 soal inkonsistensi matriks: cocok. Guidebook hlm. 19 menulis bobot bahasa "12 pt", hlm. 20 Keberlanjutan 15%, hlm. 21 Koherensi 3%; teks hlm. 22 dan PPT slide 17 menulis 10% dan 5%. Bobot 3% untuk bahasa hanya ada di PPT, tidak di Guidebook.
7. KB 6.3 penalti: cocok dengan Guidebook hlm. 22-23 dan PPT slide 19.
8. Jumlah tim lolos: Guidebook hlm. 6 dan 19 "dua puluh (20)", PPT slide 6 dan 19 "40 tim". KB mencatat keduanya: cocok.
9. KB baris 88 "Kata: 500-1.500 kata" tidak mencatat bahwa pengecualian Daftar Pustaka dan Lampiran hanya tertulis untuk jumlah halaman (Guidebook hlm. 11). Akibat: F-03.

---

## Sudah diperiksa, patuh

- Kertas A4 potret: 21,00 x 29,70 cm di semua 24 halaman.
- Font: hanya keluarga Times New Roman di hlm. 1-5 (tertanam).
- Ukuran huruf isi 12 pt; judul 14 pt tebal rata tengah (sesuai baris "Ukuran Huruf (Judul)" di template).
- Spasi 1,15: jarak antarbaris terukur 15,84 pt untuk 12 pt. Before-after 0 pt (jarak antarbagian memakai baris kosong).
- Rata kiri-kanan pada paragraf isi.
- Margin kiri 2,50 cm, kanan 2,50 cm (menjorok paling banyak 1,4 mm, lihat F-16), atas 1,95-2,0 cm, bawah ≥2,0 cm.
- Isi 4 halaman; Daftar Pustaka mulai di hlm. 5, Lampiran di hlm. 6.
- Dua kolom untuk isi (lebar 7,6 cm, jarak 0,8 cm).
- Bahasa Indonesia; format PDF.
- Tidak ada logo: hlm. 1 tanpa gambar; gambar lain hanya diagram dan grafik.
- Kata kunci lima, urut alfabet (crude tin; distilasi vakum; drossing; kelayakan tekno-ekonomi; solder Sn-Pb), diletakkan setelah Kesimpulan seperti template.
- Judul bab sama dengan template: ABSTRAK, 1. PENDAHULUAN, 2. METODOLOGI, 3. HASIL DAN PEMBAHASAN, 4. KESIMPULAN, DAFTAR PUSTAKA, LAMPIRAN.
- Nomor sitasi berurutan menurut kemunculan pertama ([1] sampai [16]); semua entri disitasi di isi; abstrak tanpa sitasi.
- Jumlah kata di atas batas bawah 500.
- Angka memakai koma desimal dan titik ribuan secara konsisten di hlm. 1-4; rentang memakai tanda pisah en.
- Nama dosen pembimbing tidak dicantumkan (sesuai notula).

---

## Tidak sempat atau tidak bisa diperiksa

- Tata letak visual template resmi (kolom untuk judul dan abstrak, ukuran huruf afiliasi dan caption, indentasi, kolom Daftar Pustaka): hanya teks template yang terbaca. Perlu dibuka manual oleh tim.
- Cara panitia menghitung kata (F-03) dan apakah teks selain 12 pt dihukum (F-05): tidak tertulis di dokumen mana pun.
- Kemiripan teks (plagiarisme) dan skor detektor AI: tidak ada alat; naskah tidak dikirim ke layanan luar.
- Status baku tiap kata di KBBI VI daring (F-08) dan bunyi EYD V (F-01): dari pengetahuan saya, tidak dibuka.
- Metadata paten [5], [6], [7] dan peraturan [13]-[15]; kecocokan isi tiap sumber dengan klaim yang disitasi (wilayah juri data dan referensi).
- Kecocokan nama tim di nama file dengan nama terdaftar di platform; siapa ketua tim (urutan penulis); Lembar Pernyataan Orisinalitas.
- Berkas DOCX keluaran tidak dibuka (yang dikumpulkan PDF).
- Lampiran hlm. 11-13, 15-16, 18, 20-21, 23 hanya diperiksa lewat teks dan pola, tidak dilihat sebagai gambar satu per satu (hlm. 6-10, 14, 17, 19, 22, 24 dilihat).
- Rekaman TM (mp4) tidak diputar; hanya PPT dan notula.
- Abstrak bahasa Inggris: notula menjawab "abstrak dapat dituliskan baik dalam bahasa Indonesia dan bahasa Inggris"; template tidak memuat abstrak Inggris. Naskah hanya berbahasa Indonesia, dinilai patuh, tetapi jawaban notula ambigu.

---

## Skor per kriteria (0-100, kondisi berkas saat ini)

| Kriteria | Bobot | Skor | Alasan |
|---|---|---|---|
| Kesesuaian format dan sistematika penulisan | 4% | 62 | Ukuran kertas, margin, spasi, font, jumlah halaman, judul bab, dan kata kunci patuh dan terukur. Nilai turun karena kapitalisasi judul melanggar bunyi aturan, banyak teks bukan 12 pt, sembilan butir sistematika tidak tampak sebagai penanda, sumber Lampiran tidak masuk Daftar Pustaka, dan template resmi belum pernah dibandingkan. |
| Kualitas penulisan Bahasa Indonesia dan penggunaan terminologi | 3% | 58 | Tata kalimat umumnya benar dan notasi angka konsisten di hlm. 1-4. Nilai turun karena bentuk tidak baku menurut KBBI (katoda, anoda, hisap, elektrorefining), istilah asing diperlakukan dua cara, hampir semua singkatan tidak dipanjangkan, dan Lampiran memakai nama variabel kode serta notasi ketikan. |
| Keterbacaan dan kejelasan penyajian dokumen | 3% | 52 | Alur bab jelas dan tiap gambar punya pesan. Nilai turun karena satu bilangan tiap 4,5 kata tanpa kalimat narasi, delapan kode (S0-S3, L0-L3) plus p0 yang harus dihafal, huruf gambar 5-7 pt, celah kata lebar di kolom sempit, gambar dirujuk tidak berurutan, dan Lampiran 19 halaman yang belum disunting. |

Risiko penalti di luar skor: nama file (-3, F-02), jumlah kata (-5, F-03). Logo: tidak ada risiko. Keterlambatan: di luar pemeriksaan ini.

Urutan perbaikan menurut nilai per usaha: F-01, F-02, F-20, F-21, F-13, F-10 (kecil, langsung); F-04 (buka template); F-17, F-18 (integritas Lampiran); F-03 bersama F-09 dan F-22 (pangkas angka, panjangkan singkatan); F-11, F-05, F-12 (tata letak); F-19 (Lampiran).
