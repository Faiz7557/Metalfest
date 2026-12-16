# PRD: Stannum, kokpit keputusan pemurnian timah REMIND

Dokumen 1 dari 6. Urutan baca: PRD, `02_ALUR_APLIKASI.md`, `03_SKEMA_BACKEND.md`, `04_TRD.md`, `05_DESIGN_BRIEF.md`, `06_RENCANA_IMPLEMENTASI.md`.

"Stannum" adalah nama kerja (bahasa Latin untuk timah). Tim boleh menggantinya; nama hanya muncul di `lib/brand.ts`.

## 1. Latar

Tim IRIS x GMBB mengerjakan Case 02 ECC MetalFest ITB 2027: pemisahan Sn dan Pb dari solder kasar board TV milik REMIND. Extended Abstract menjawabnya dengan rute bertahap S0 sampai S3 dan aturan keputusan tentang level mana yang dibangun (L0 jual solder kasar, L1 paduan bersih, L2 *crude tin*, L3 katode). Seluruh angka berasal dari satu model Python (`case02_model.py`).

Panitia menyatakan prototipe tidak menambah nilai juri. Prototype ini tetap dibangun karena tiga alasan yang ditetapkan tim:

1. **Mesin analisis untuk Full Paper** (2 sampai 25 Januari 2027): gambar, sensitivitas, dan skenario dihasilkan dari dashboard, tidak dari skrip lepas.
2. **Demo saat pitch final** (20 Februari 2027): alur tiga menit yang membuat aturan keputusan terlihat bekerja.
3. **Alat atau simulasi untuk REMIND:** memperlihatkan bagaimana aturan itu dipakai sehari-hari ketika kuotasi pembeli dan assay lot masuk.

## 2. Masalah yang dipecahkan

REMIND harus memutuskan investasi kilang timah tanpa tiga data kunci: *payable* yang mereka terima sekarang (p0), *payable* tiap tingkat produk dari pembeli, dan komposisi lot yang sebenarnya. Model menunjukkan keputusan sangat peka terhadap ketiganya. Laporan statis tidak bisa menjawab "bagaimana kalau kuotasi yang datang berbeda". Dashboard menjawabnya dengan memasukkan data begitu tersedia dan memperlihatkan apakah keputusan berubah.

## 3. Pengguna

| Peran | Pertanyaan di kepalanya | Beranda |
|---|---|---|
| Manajemen | Kita bangun sampai level mana, dan apa syaratnya? | Keputusan |
| Produksi dan metalurgi | Lot ini diolah sampai mana, dan kapan tungku dinyalakan? | Lot |
| K3L | Bahaya dan izin apa yang berlaku pada level yang dipilih? | K3 dan lingkungan |
| Komersial | Kuotasi mana yang mengubah keputusan? | Kuotasi |
| Juri (final) | Apakah rekomendasi ini berdiri di atas angka yang bisa diperiksa? | Jalur demo |
| Tim penulis (Full Paper) | Berapa angkanya pada skenario X, dan dari asumsi mana? | Ekonomi, Ketidakpastian, Asumsi |

## 4. Tujuan dan ukuran keberhasilan

| Tujuan | Ukuran |
|---|---|
| Angka dashboard sama dengan model | Uji otomatis: skenario dasar di dashboard sama dengan `model/angka.json` sampai pembulatan tampilan |
| Jawaban terbaca tanpa pengetahuan metalurgi | Uji lima detik: orang non-teknis melihat halaman Keputusan lima detik dan bisa menyebut level yang disarankan dan syaratnya |
| What-if terasa langsung | Evaluasi tunggal di bawah 1 detik; Monte Carlo 2.000 iterasi di bawah 10 detik |
| Setiap angka bisa dilacak | Setiap angka di layar membuka asal-usulnya (asumsi, sumber, status verifikasi) paling banyak dua klik |
| Berguna untuk Full Paper | Setiap grafik bisa diekspor sebagai PNG dan CSV dengan versi model tercantum |
| Demo final lancar | Jalur demo (§8) selesai di bawah 3 menit pada laptop dan ponsel |

## 5. Bukan tujuan

- Sistem kendali proses atau SCADA. Kilang belum ada; tidak ada sensor.
- Akuntansi, pembelian, atau penggajian.
- Menggantikan assay laboratorium atau kuotasi pembeli. Dashboard meminta data itu, tidak mengarangnya.
- Multi-perusahaan. Satu organisasi, satu kilang.
- Aplikasi ponsel asli. Cukup web yang nyaman di 375 px.

## 6. Anti-tujuan (gagal walau berfungsi)

- **Angka yang tidak berasal dari model.** LLM atau UI tidak boleh menampilkan angka yang tidak ada di keluaran model atau basis data.
- **Data simulasi yang terbaca sebagai data REMIND.** Setiap lot, kuotasi, dan kampanye simulasi berlabel "Simulasi" di setiap tampilan.
- **Kepastian palsu.** Rekomendasi level selalu tampil bersama syaratnya dan peluangnya.
- **Tata letak 3D yang terbaca sebagai gambar teknik.** Adegan 3D berlabel "Tata letak skematik, bukan gambar teknik".
- **Padat angka kecil.** Paling banyak empat kartu angka per halaman.

## 7. Fitur

Prioritas: P0 wajib untuk Full Paper dan demo; P1 melengkapi cerita REMIND dan efek demo; P2 dikerjakan bila waktu tersisa.

### 7.1 Kokpit keputusan

| ID | Fitur | Prioritas | Kriteria terima |
|---|---|---|---|
| F1 | **Keputusan.** Satu kalimat rekomendasi level beserta syarat, peluang tiap level terbaik, NPV inkremental antarlevel, dan tiga syarat yang paling dekat dilanggar. | P0 | Kalimat dibentuk dari templat dan angka model; berubah ketika skenario aktif berubah |
| F2 | **Peta keputusan.** Level optimum pada bidang skala terhadap p0, dengan pemilih selisih *payable* L2 terhadap L1. Titik "kondisi brief" dan "kondisi dari data nyata" ditandai. | P0 | Klik sel membuka skenario itu di Ekonomi |
| F3 | **Neraca massa dan energi.** Diagram alir S0 sampai S3 per unsur, *recovery* per level, energi per ton Sn. | P0 | Jumlah aliran keluar sama dengan umpan per unsur |
| F4 | **Ekonomi dan what-if.** NPV, IRR, *payback*, biaya per kg Sn, OPEX tetap dan variabel, arus kas tahunan. Slider untuk parameter utama. | P0 | Perubahan slider menjalankan model dan menyimpan skenario |
| F5 | **Ketidakpastian.** Monte Carlo, tornado, indeks Sobol, nilai informasi. Daftar "ukur ini lebih dulu" diurutkan menurut nilai informasi. | P0 | Daftar memuat biaya pengukuran bila diisi dan nilai informasinya |
| F6 | **Asumsi dan sumber.** Setiap parameter: nilai, satuan, sumber, status (brief, terukur, literatur, asumsi tim, belum terverifikasi), sebaran. | P0 | Parameter berstatus "belum terverifikasi" terhitung dan tampil di kepala halaman |
| F7 | **Gerbang dan peta jalan.** G0 sampai G2 dengan aturan, nilai sekarang, status, dan bukti. | P0 | Status gerbang dihitung ulang ketika kuotasi atau assay nyata masuk |
| F8 | **K3 dan lingkungan.** Register bahaya per tahap, izin, residu dan statusnya, intensitas energi dan emisi terhadap L0. | P1 | Isi mengikuti level yang dipilih |

### 7.2 Irisan operasional (data simulasi sampai data nyata masuk)

| ID | Fitur | Prioritas | Kriteria terima |
|---|---|---|---|
| F9 | **Lot.** Daftar lot solder, assay per lot, dan rute yang disarankan per lot pada kilang dengan level terpasang tertentu. Setuju atau tolak dengan alasan. | P0 | Rute per lot memakai biaya variabel saja (CAPEX sudah tertanam) dan berubah bila assay berubah |
| F10 | **Kuotasi.** Daftar kuotasi pembeli per tingkat produk dengan masa berlaku. Kuotasi nyata yang dikonfirmasi menggantikan asumsi *payable* pada skenario "data nyata". | P0 | Kuotasi kedaluwarsa tidak dipakai menilai gerbang |
| F11 | **Kampanye tungku.** Jadwal penyalaan S2 dalam sebulan dari rumus EOQ model, lot yang masuk tiap kampanye, energi *start-up*. | P1 | Jumlah kampanye sama dengan `kampanye()` model untuk tonase bulan itu |

### 7.3 Kilang 3D

| ID | Fitur | Prioritas | Kriteria terima |
|---|---|---|---|
| F12 | **Kilang 3D.** Adegan skematik empat unit proses (kettle likuasi S0, kettle *drossing* S1, tungku distilasi vakum S2 dengan kondensor, sel elektrorefining S3). Pemilih level L0 sampai L3 membangun atau menghilangkan unit. Aliran bahan bergerak antarunit dengan ketebalan sebanding kg per bulan dari neraca. Klik unit membuka panel: neraca unit, suhu, energi, bahaya utama, CAPEX inkremental. | P1 | Ketebalan aliran dan angka panel berasal dari skenario aktif; mengganti level mengubah adegan di bawah 1 detik; ada pengganti 2D |
| F13 | **Di dalam tungku S2.** Potongan tungku: uap Pb naik ke kondensor. Slider suhu dan tekanan menghitung Pb sisa di *crude tin* lewat model MIVM. | P2 | Angka Pb sisa sama dengan `mivm_pbsn` pada titik yang sama |
| F14 | **Permukaan keputusan 3D.** NPV terhadap skala dan p0 sebagai permukaan, diwarnai level optimum. Tombol alih dari peta 2D. | P2 | Peta 2D tetap tampilan bawaan |

Mengapa 3D layak di sini, berbeda dari proyek acuan: objeknya memang fisik dan berurutan (empat unit yang dibangun bertahap), dan tesis EA adalah "bertahap". Adegan yang memperlihatkan kilang tumbuh dari L1 ke L3 menyampaikan tesis itu tanpa kata. Tidak ada informasi yang hanya tersedia di 3D; semuanya juga ada di halaman 2D.

### 7.4 LLM (OpenAI)

| ID | Fitur | Prioritas | Kriteria terima |
|---|---|---|---|
| F15 | **Penjelas angka.** Tombol "Mengapa?" pada kartu dan halaman. | P0 | Setiap bilangan di jawaban ada di fakta yang dikirim; bila tidak, tampil kalimat templat |
| F16 | **Asisten tanya-jawab.** Panel obrolan yang membaca skenario, asumsi, sumber, lot, kuotasi, dan menjalankan what-if lewat model. | P1 | Jawaban berangka selalu menyertakan tautan ke skenario yang dijalankan |
| F17 | **Ekstraksi dokumen.** Unggah sertifikat assay atau kuotasi (PDF, PNG, JPG). Hasil ekstraksi tampil sebagai draf yang harus dikonfirmasi manusia. | P1 | Tidak ada data hasil ekstraksi yang dipakai model sebelum dikonfirmasi |
| F18 | **Penyusun memo.** Draf memo gerbang dan ringkasan manajemen dari fakta model. | P1 | Memo menyimpan fakta yang dipakai dan versi model |

### 7.5 Lintas fitur

| ID | Fitur | Prioritas |
|---|---|---|
| F19 | Login demo dan ganti peran | P0 |
| F20 | Ekspor PNG dan CSV tiap grafik, dengan versi model | P0 |
| F21 | Tur demo terpandu | P1 |
| F22 | Jejak audit untuk setiap tulis | P0 |

## 8. Jalur demo final (3 menit)

1. **Kilang 3D** terbuka pada L0: lantai kosong, solder kasar keluar gerbang. Pilih L1, L2, L3: unit muncul satu per satu, aliran berubah.
2. **Keputusan:** baca kalimat rekomendasi dan syaratnya.
3. **Kuotasi:** unggah satu kuotasi pembeli (berkas contoh). Ekstraksi mengisi kolom, pengguna mengonfirmasi. Gerbang G1 berubah status.
4. **Peta keputusan:** titik "data nyata" bergeser; level optimum berubah atau bertahan.
5. **Lot:** buka satu lot dengan Sn/Pb rendah; rute yang disarankan berbeda dari lot lain. Tekan "Mengapa?".
6. **Asumsi:** tunjukkan jumlah parameter yang masih asumsi dan satu yang baru berubah menjadi "terukur".

## 9. Batasan

- Jendela bangun: 14 Desember 2026 sampai 1 Januari 2027.
- Bahasa antarmuka: Indonesia. Istilah teknis asing dicetak miring pada kemunculan pertama per halaman.
- Model Python adalah satu-satunya sumber angka.
- Kunci OpenAI hanya di server; ada batas pemakaian harian per pengguna.
- Deploy di Vercel dengan Postgres terkelola.
- Hanya tema terang.

## 10. Pertanyaan terbuka

| Pertanyaan | Pemilik | Dampak |
|---|---|---|
| Apakah REMIND memberi data p0 dan tonase? | Tim | Bila ya, skenario "data nyata" berisi data sungguhan pada demo final |
| Model OpenAI mana yang dipakai? | Ditetapkan pada tugas T21 dari dokumentasi OpenAI saat itu | Biaya dan mutu ekstraksi |
| Apakah tim ingin nama selain "Stannum"? | Tim | Hanya `lib/brand.ts` |
