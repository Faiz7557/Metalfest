# Design Brief: Stannum

Dokumen 5 dari 6. Mengatur rupa, bahasa, dan perilaku antarmuka. Susunan halaman ada di `02_ALUR_APLIKASI.md`.

## 1. Kesan yang dituju

Alat kerja seorang insinyur proses yang jujur soal ketidakpastian: tenang, terang, angka besar yang sedikit, dan setiap angka bisa ditanya asalnya. Bukan panel futuristik. Satu-satunya tempat yang boleh memukau adalah Kilang 3D.

Diwarisi dari proyek acuan (PartPulse) karena sudah teruji: judul halaman berupa pertanyaan, satu kalimat jawaban di atas, paling banyak empat kartu, status selalu warna ditambah ikon ditambah kata, dan setiap angka bisa diklik.

## 2. Aturan keterbacaan (wajib di semua halaman)

1. **Satu halaman, satu pertanyaan.** Judul halaman adalah pertanyaannya.
2. **Kalimat dulu, angka kedua, model terakhir.** Bagian pertama adalah kalimat jawaban dari templat. Rumus dan istilah model ada di panel "Lihat hitungannya" yang tertutup.
3. **Rekomendasi selalu bersama syarat dan peluangnya.** Tidak pernah "Bangun L2" saja.
4. **Paling banyak empat kartu angka per halaman,** masing-masing dengan satu baris arti.
5. **Setiap angka bisa diklik** ke halaman atau daftar yang menjelaskannya.
6. **Setiap angka membawa asalnya** lewat label asal (§4.3).
7. **Data simulasi selalu berlabel "Simulasi"** di baris, kartu, dan kepala halaman yang memuatnya.
8. **Ketidakpastian digambar, bukan disembunyikan:** rentang P10 sampai P90 tampil sebagai pita atau garis galat di samping angka tengah.

## 3. Bahasa

- Antarmuka berbahasa Indonesia baku. Kalimat pendek, kata kerja aktif.
- Istilah asing yang tidak punya padanan lazim dicetak miring pada kemunculan pertama per halaman: *payable*, *crude tin*, *dross*, *drossing*.
- Tombol memakai kata kerja: "Simpan skenario", "Setujui rute", "Tolak", "Susun memo".

### 3.1 Glosarium (istilah model ke istilah layar)

| Di model | Di layar | Contoh |
|---|---|---|
| `p0` | "Harga jual solder kasar sekarang (persen dari harga timah)" | "55% dari harga timah" |
| `pay_sn_L2` | "Harga jual *crude tin* (persen dari harga timah)" | "93%" |
| selisih *payable* | "Selisih harga antara *crude tin* dan paduan bersih" | "8 poin" |
| NPV | "Nilai tambah selama 10 tahun (nilai kini)" | "US$1,5 juta" |
| NPV inkremental | "Tambahan nilai bila naik satu level" | "+US$0,2 juta dari L1 ke L2" |
| IRR | "Imbal hasil per tahun" | "47%" |
| *payback* | "Balik modal dalam" | "2,1 tahun" |
| `p_best` | "Peluang level ini yang terbaik" | "6 dari 10 kemungkinan" |
| EVPPI | "Nilai mengetahui angka ini lebih dulu" | "Mengukur ini bernilai sampai US$40 ribu" |
| Sobol | "Seberapa besar angka ini menggerakkan hasil" | "menggerakkan 8 dari 10 bagian variasi" |
| *recovery* | "Timah yang berhasil dijual dari tiap 100 kg timah di umpan" | "87 kg" |
| L0, L1, L2, L3 | Lencana level ditambah nama produk | "L2 · *crude tin*" |
| G0, G1, G2 | "Gerbang 0: jual atau olah", "Gerbang 1: naik ke L2", "Gerbang 2: naik ke L3" | |

Istilah asli boleh muncul di panel "Lihat hitungannya", di halaman Asumsi, dan di ekspor.

### 3.2 Format angka

- Pemisah ribuan titik, desimal koma: `1.530.000`, `87,3%`.
- Uang: `US$1,53 juta`, `US$149 ribu`, `Rp5,4 juta`. Tidak memakai "M" atau "B".
- Massa: `kg` di bawah 1.000 kg, `t` di atasnya dengan satu desimal.
- Fraksi tampil sebagai persen; kadar di bawah 0,1% tampil sebagai ppm.
- Tanggal: `12 Jan 2027`; tenggat disertai sisa hari: "berlaku sampai 12 Jan · 8 hari lagi".
- Peluang di kalimat memakai "x dari 10"; di grafik memakai persen.

## 4. Kosakata visual

### 4.1 Level (kategori, bukan baik atau buruk)

| Level | Arti | Warna awal | Ikon |
|---|---|---|---|
| L0 | Jual solder kasar | abu `#6B7280` | `package` |
| L1 | Paduan Sn-Pb bersih | biru `#2563EB` | `flask-conical` |
| L2 | *Crude tin* dan Pb kondensat | toska `#0F766E` | `flame` |
| L3 | Katode Sn | ungu `#7C3AED` | `zap` |

Level tidak pernah memakai merah, kuning, atau hijau, supaya tidak terbaca sebagai bahaya atau aman.

### 4.2 Status (baik atau buruk)

| Status | Dipakai untuk | Warna awal | Ikon |
|---|---|---|---|
| Lolos | gerbang, syarat terpenuhi | hijau `#15803D` | `check-circle` |
| Belum lolos | gerbang, syarat dilanggar | merah `#C9372C` | `x-octagon` |
| Belum ada data | gerbang menunggu data nyata | kuning tua `#B86E00` | `help-circle` |
| Perlu keputusan | lot menunggu rute | kuning tua `#B86E00` | `clock` |
| Selesai | lot dirute, kampanye selesai | abu `#6B7280` | `check` |

### 4.3 Label asal angka

Label kecil bergaris tepi, tanpa warna isi yang kuat:

| Label | Arti |
|---|---|
| `Brief` | Dari case brief panitia |
| `Terukur` | Dari assay atau kuotasi nyata yang dikonfirmasi |
| `Literatur` | Dari sumber yang sudah dibuka dan dicocokkan |
| `Asumsi` | Asumsi tim |
| `Belum diverifikasi` | Sumber belum bisa dibuka; garis tepi putus-putus |
| `Hitungan` | Keluaran model |
| `Simulasi` | Data buatan untuk peragaan; latar berarsir |

Warna hex di §4.1 dan §4.2 adalah titik awal. Tugas T13 memvalidasi kontras dan keterbedaan (termasuk untuk buta warna) dengan skill `dataviz` dan menetapkan nilai akhir di `app/globals.css` sebagai token. Enam warna unsur untuk diagram alir (Sn, Pb, Al, Cu, lain, Ag) juga ditetapkan di T13; aliran selalu berlabel langsung sehingga tidak bergantung pada warna.

### 4.4 Warna dasar

- Latar halaman putih gading, permukaan kartu putih, garis abu muda.
- Tinta dan elemen interaktif (tombol utama, tautan, tab aktif) biru tua kehitaman, supaya biru level L1 tidak terbaca sebagai tautan.
- Hanya tema terang.

## 5. Tipografi dan tata letak

- Huruf: IBM Plex Sans untuk teks, IBM Plex Mono untuk kode lot, kunci parameter, dan angka dalam tabel (angka tabular).
- Skala: kalimat jawaban 24 sampai 28 px; angka kartu 28 sampai 32 px; teks isi 15 px; keterangan 13 px. Tidak ada teks di bawah 12 px.
- Kisi 12 kolom, lebar isi paling besar 1.280 px, jarak dasar 8 px.
- Bilah sisi 240 px, bisa dilipat. Di bawah 768 px diganti navigasi bawah.
- Sudut kartu 8 px, bayangan sangat tipis atau garis tepi saja.

## 6. Komponen inti

| Komponen | Isi | Catatan |
|---|---|---|
| `HeadlineSentence` | Kalimat jawaban dari templat dengan angka ditebalkan | Angka adalah tautan |
| `StatTile` | Label ditambah ikon, satu angka besar, satu baris arti, label asal | Garis warna 2 px di atas; tanpa cincin atau meteran |
| `LevelBadge` | Kode level, ikon, nama produk | Tiga ukuran |
| `ProvenanceTag` | Label asal (§4.3) | Klik membuka asumsi atau sumber |
| `StatusChip` | Status (§4.2) | Selalu ikon ditambah kata |
| `WhyButton` | "Mengapa?" membuka penjelasan | Menampilkan fakta yang dipakai di bawah jawaban |
| `ScenarioPicker` | Dasar brief, Data nyata, skenario tersimpan | Di kepala halaman |
| `WhatIfSlider` | Label awam, nilai, rentang sebaran sebagai pita di rel, tanda nilai dasar | Tombol "kembali ke dasar" per slider |
| `RouteCard` | Rekomendasi rute lot, satu kalimat alasan, Setujui, Tolak, Mengapa? | Satu tombol utama |
| `GateCard` | Aturan, nilai sekarang, ambang, status, bukti | Batang dengan penanda ambang |
| `AssistantDrawer` | Obrolan, tombol "Buka skenario ini" pada jawaban berangka | Laci kanan 420 px |
| `ExtractionReview` | Dokumen di kiri, kolom hasil di kanan, tiap kolom dengan kutipan buktinya | Kolom kosong bertanda |
| `ExportMenu` | PNG, CSV | Menyertakan versi model |

## 7. Grafik per halaman

| Halaman | Grafik | Bentuk |
|---|---|---|
| Keputusan | Tangga level | Empat anak tangga; tinggi anak tangga adalah tambahan nilai; anak tangga negatif turun |
| Keputusan | Peluang tiap level terbaik | Satu batang 100% bertumpuk, berlabel langsung |
| Peta keputusan | Peta level optimum | Kisi sel berwarna level; sumbu skala (logaritmik) dan p0; penanda "brief" dan "data nyata"; garis titik silang sebagai pita rentang |
| Neraca | Diagram alir | Sankey per unsur dari umpan ke produk dan residu; residu di bawah, produk di kanan |
| Neraca | Energi per ton Sn | Batang bertumpuk per tahap |
| Ekonomi | Arus kas | Batang per tahun ditambah garis kumulatif |
| Ekonomi | Rincian pendapatan dan biaya | Air terjun dari pendapatan L0 ke nilai tambah level |
| Ketidakpastian | Sebaran NPV | Histogram per level dengan garis P10, P50, P90 dan garis nol |
| Ketidakpastian | Tornado | Batang mendatar, diurutkan menurut lebar |
| Ketidakpastian | Ukur ini lebih dulu | Daftar berperingkat dengan batang nilai informasi |
| Gerbang | Peta jalan | Gantt dengan belah ketupat gerbang |
| Lot | Assay lot terhadap brief | Batang berpasangan per unsur |
| Lot | Nilai per rute | Batang mendatar, rute terpilih ditonjolkan |
| Kampanye | Kalender bulan | Blok kampanye pada garis waktu harian |
| K3L | Matriks risiko | Kisi 5 x 5 keparahan terhadap kemungkinan, titik berlabel nomor register |

Aturan grafik: label langsung lebih diutamakan daripada legenda; sumbu selalu bersatuan; tidak ada donat atau pai; garis nol selalu tampak pada grafik NPV; setiap grafik punya judul berupa kalimat temuan, bukan nama grafik. Pelaksana memuat skill `dataviz` sebelum menulis kode grafik pertama.

## 8. Kilang 3D

### 8.1 Yang diperlihatkan

Satu lantai pabrik skematik dengan alur kiri ke kanan:

| Unit | Bentuk | Tampak saat |
|---|---|---|
| Gudang umpan | Tumpukan balok solder kasar | selalu |
| S0, kettle likuasi | Bejana silinder terbuka dengan tungku di bawah, bak skim di samping | L1 ke atas |
| S1, kettle *drossing* | Bejana silinder dengan pengaduk, bak *dross* | L1 ke atas |
| S2, tungku distilasi vakum | Silinder tegak tertutup, kondensor di atas, pompa vakum, wadah Pb kondensat | L2 ke atas |
| S3, sel elektrorefining | Deret bak persegi dengan lembar katode, penyearah arus | L3 |
| Gudang produk | Rak produk sesuai level: balok paduan, *crude tin*, lembar katode | selalu, isinya berubah |

Pada L0 lantai kosong: solder kasar langsung menuju gerbang keluar.

### 8.2 Perilaku

- **Pemilih level** L0 sampai L3 di atas adegan. Unit baru naik dari lantai selama 600 ms; unit yang hilang turun.
- **Aliran** berupa pipa atau sabuk dengan butir bergerak. Ketebalan sebanding kg per bulan (skala akar supaya aliran kecil tetap tampak). Warna menurut unsur dominan; label langsung menyebut nama dan massa.
- **Klik unit** membuka panel kanan: nama dan fungsi satu kalimat, masuk dan keluar per unsur, suhu dan tekanan operasi, energi, bahaya utama dari register K3, CAPEX inkremental. Setiap angka berlabel asal.
- **Kamera** mengorbit terbatas (tidak bisa ke bawah lantai), tombol "Tampilan awal".
- **Label tetap** di sudut: "Tata letak skematik, bukan gambar teknik."
- **Tombol "Tampilan 2D"** menukar ke diagram isometrik dengan isi yang sama.

### 8.3 Gaya

Bahan polos tanpa tekstur, pencahayaan lembut, bayangan kontak tipis, latar sewarna halaman. Unit berwarna netral; warna hanya untuk aliran dan untuk unit yang sedang dipilih (garis tepi tinta). Tidak ada kabut, pendar, atau partikel hiasan.

### 8.4 Di dalam tungku S2 (P2)

Potongan melintang tungku: lelehan di bawah, uap Pb naik, mengembun di kondensor. Dua slider (suhu dan tekanan) mengubah kerapatan uap dan angka "Pb tersisa di *crude tin*". Titik desain ditandai di kedua slider.

## 9. Gerak

- Transisi halaman dan kartu 150 sampai 200 ms, kurva keluar-pelan.
- Angka yang berubah karena what-if berganti dengan hitungan singkat 300 ms dan kilas latar tipis, supaya perubahan terlihat.
- `prefers-reduced-motion`: semua gerak dimatikan; Kilang 3D diganti tampilan 2D.

## 10. Aksesibilitas

- Kontras teks paling sedikit 4,5:1; elemen grafik paling sedikit 3:1.
- Tidak ada makna yang hanya dibawa warna.
- Semua aksi bisa dengan papan ketik; fokus terlihat; laci dan dialog mengurung fokus.
- Grafik punya ringkasan teks (kalimat temuan) dan tabel data yang bisa dibuka.
- Kanvas 3D punya `aria-label` dan seluruh isinya tersedia di tampilan 2D dan di `/neraca`.
- Sasaran sentuh paling kecil 44 px.

## 11. Ponsel (375 px)

Tidak ada gulir mendatar. Kartu satu kolom. Tabel lot menjadi kartu. Peta keputusan bisa digeser dengan sumbu tetap. Angka utama paling kecil 28 px. Asisten menjadi halaman penuh.

## 12. Daftar periksa sebelum beku

- [ ] Setiap halaman dibuka dengan satu kalimat jawaban.
- [ ] Tidak ada `NPV`, `IRR`, `EVPPI`, `Sobol`, `p0`, `payable` tanpa padanan glosarium di luar "Lihat hitungannya", Asumsi, dan ekspor.
- [ ] Setiap status punya ikon dan kata.
- [ ] Setiap angka punya label asal dan bisa diklik.
- [ ] Setiap data simulasi berlabel "Simulasi".
- [ ] Paling banyak empat kartu per halaman.
- [ ] Rekomendasi level tidak pernah tampil tanpa syarat dan peluang.
- [ ] Uji lima detik pada halaman Keputusan dengan satu orang non-teknis.
- [ ] 375 px: tanpa gulir mendatar, tombol paling kecil 44 px.
- [ ] Kilang 3D berlabel skematik dan punya pengganti 2D.
