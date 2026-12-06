# Lampiran L. Peta Jalan Implementasi dan Gerbang Keputusan

Pada skala REMIND saat ini (7,5 t solder/bulan, p0 55%), model memilih **L2** sebagai level dengan NPV tertinggi:
- NPV US$1,53 juta
- IRR 83%
- payback 1,2 tahun
- L2 terbaik di 81% iterasi Monte Carlo

Namun angka-angka penentu masih berupa asumsi: p0, kadar Ag/Sb/Bi/As, dan skala aktual. Karena itu investasi dibuat bertahap. Setiap tahap hanya dimulai bila gerbangnya lolos dengan data primer.

Semua ambang di lampiran ini dihitung dari model (Lampiran G–I). Bila data berubah, ambang dapat dihitung ulang.

## L.1 Tahapan dan gerbang

| Fase | Waktu (bulan ke-) | Kegiatan | CAPEX kumulatif | Gerbang keluar |
|---|---|---|---|---|
| 0. Validasi data dan perizinan | 0–3 | Assay umpan; penawaran harga; uji lab drossing; persetujuan teknis emisi; izin TPS LB3 (L.2 dan Lampiran K) | ~0 (biaya analisis) | **G0**: p0 aktual < 76,5% (ambang L2, level target) dan izin terbit |
| 1. L1: kettle S0–S1 | 3–6 | Commissioning liquation dan drossing. Ukur yield solder, Cu₆Sn₅ di dross, dan debit gas baghouse. Tungku vakum S2 dipesan pada bulan ke-3 | US$120 rb | **G1**: skala rata-rata 3 bulan ≥5,0 t solder/bulan (titik L2 melampaui L1) |
| 2. L2: tungku vakum S2 | 6–9; operasi penuh mulai bulan ke-9 | Distilasi vakum, 3 kampanye/bulan. Produk: crude tin ~99% dan kondensat Pb | US$320 rb | **G2**, ditinjau bulan ke-15 setelah 6 bulan data (kondisi di bawah) |
| 3. L3: elektrorefining S3 | 15–21, bersyarat | Sel sulfat. Katoda ≥99,9% Sn untuk pasar solder kelas LME | US$620 rb | Katoda memenuhi BS EN 610 pada 3 lot berturut-turut |

### Mengapa L1 dibangun lebih dulu

NPV L2 lebih tinggi dari L1, tetapi membangun L1 lebih dulu tetap menguntungkan:
- **Tidak ada aset terbuang.** Kettle S0–S1 adalah bagian dari L2; CAPEX L2 sudah mencakup L1.
- **Waktu tunggu tungku terpakai.** Kettle bisa langsung dipakai selama tungku S2 dipesan. Waktu tunggu tungku sekitar 3 bulan; ini asumsi tim dan perlu dikonfirmasi ke vendor.
- **Data primer datang lebih awal.** Yield solder aktual dan jumlah dross Cu₆Sn₅ paling memengaruhi besar NPV. Keduanya terukur sebelum US$200 rb untuk S2 dikeluarkan.
- **Bila p0 di antara 74,4% dan 76,5%,** L1 saja rugi tetapi L2 masih layak. Dalam kasus ini L1 diperlakukan sebagai tahap transisi, bukan level akhir.

### Kondisi G2: kapan L3 dibangun

L3 dibangun bila SALAH SATU kondisi berikut terpenuhi:
- Skala operasi ≥17,6 t solder/bulan (pada Ag 0,02%; Lampiran G).
- Kadar Ag di umpan, menurut skala operasi (Lampiran H):

| Skala operasi | Ag minimum di umpan |
|---|---|
| 5 t solder/bulan | 0,141% |
| 7,5 t solder/bulan | 0,085% |
| 15 t solder/bulan | 0,028% |

### Syarat tambahan untuk katoda L3

Katoda baru lolos spesifikasi LME bila kadar unsur di umpan tidak melebihi batas ini (asumsi konservatif Lampiran H):

| Unsur | Batas di umpan |
|---|---|
| Sb | ≤0,27% |
| Bi | ≤0,16% |
| As | ≤0,16% |

Bila batas terlampaui, S3 butuh elektrorefining dua tahap. Biaya tahap kedua ini belum dihitung.

### Kepekaan titik silang L2–L3

Titik silang L2–L3 sangat peka terhadap porsi Sn yang masuk ke katoda:

| Sn ke katoda | L3 melampaui L2 pada |
|---|---|
| 98,5% | 13,7 t solder/bulan |
| 97,5% (base) | 17,6 t solder/bulan |
| 96,0% | 30,5 t solder/bulan |

Karena itu angka Sn ke katoda diuji dengan pilot sebelum G2 (L.2).

### Bila gerbang gagal

| Gerbang | Kondisi gagal | Tindakan |
|---|---|---|
| G0 | p0 ≥76,5% | Tidak membangun apa pun. REMIND tetap menjual solder kasar (L0), karena tidak ada level layak pada 7,5 t (peta keputusan, Lampiran G) |
| G1 | Skala <5 t/bulan | Bertahan di L1 bila p0 < 74,4%. Bila tidak, tetap lanjut ke L2 dan mengisi kapasitas tungku lewat toll refining (L.4) |
| G2 | Kedua kondisi L3 tidak terpenuhi | Bertahan di L2. Tinjau ulang setiap tahun dengan data skala dan assay terbaru |

## L.2 Rencana validasi data primer

Urutan prioritas:
1. Dampak pada pilihan level (EVPPI).
2. Dampak pada besar NPV (indeks Sobol).

Nilai semua informasi (EVPI) paling tinggi US$18,9 rb pada 7,5 t. Biaya validasi Fase 0 tidak boleh melebihi angka ini.

| Prioritas | Data | Nilai di model | Rentang Monte Carlo | Cara memperoleh | Dampak |
|---|---|---|---|---|---|
| 1 | Ag di solder | 0,02% (inferensi) | 0–0,15% | ICP-OES, 3 sampel solder dari lot berbeda | EVPPI tertinggi, US$12 rb @7,5 t. Menjelaskan 87% varians ΔNPV L3−L2 @30 t. Bisa memindahkan keputusan L2/L3 |
| 1 | Sb, Bi, As di solder | Sb 0,125% (USBM 1976); Bi dan As belum diukur | – | Sampel yang sama dengan Ag | Menentukan apakah katoda L3 lolos spesifikasi LME |
| 2 | p0 (payable solder kasar yang diterima REMIND saat ini) | 55% | 40–77% | Penawaran tertulis 2–3 pembeli, termasuk PT Timah Industri | Sobol 0,86 untuk NPV L2. Ambang kelayakan 72–76% tergantung level. Menentukan G0 |
| 3 | Yield solder per t board, yang menentukan skala | 2,5% (brief); 7,5 t/bulan | yield 1,5–4% (4,5–12 t/bulan) | Neraca massa 1 bulan di lini pembongkaran | Menentukan posisi di sumbu skala peta keputusan: L1/L2 di 5,0 t, L2/L3 di 17,6 t |
| 4 | Sn yang terkunci sebagai Cu₆Sn₅ di dross S1 | 12% Sn umpan; kredit 40% | kredit 20–60% | Uji drossing skala lab (kettle 5–10 kg), lalu dikonfirmasi saat operasi L1 | Rentang NPV L2 pada tornado: US$0,49 juta |
| 5 | Sn ke katoda S3 | 97,5% | – | Pilot sel 1–2 anoda sebelum G2 | Menggeser titik silang L2–L3 antara 13,7 dan 30,5 t/bulan |
| 6 | CAPEX tungku vakum dan kettle | US$50 rb FOB × 2,5 terpasang | pengali 0,7–1,6 | Penawaran vendor (CHMM dan pembanding domestik) | Rentang NPV L2 US$0,32 juta, tetapi tidak mengubah level |

Parameter berikut punya EVPPI ≈0 dan rentang tornado ≤US$0,06 juta:
- η_vdf
- tegangan sel
- jam pemanasan kampanye
- ΔT industri
- Sn di kondensat

Kelompok ini cukup diukur selama operasi, tidak perlu didahulukan.

## L.3 Jadwal ringkas

| Kegiatan | Bulan 0–3 | 3–6 | 6–9 | 9–15 | 15–21 |
|---|---|---|---|---|---|
| Assay ICP-OES, penawaran p0 dan CAPEX, uji lab dross | ■ | | | | |
| Persetujuan teknis emisi, izin TPS LB3, SMK3 | ■ | | | | |
| Konstruksi dan commissioning kettle S0–S1 (L1) | ■ | ■ | | | |
| Pemesanan, pemasangan, dan commissioning tungku vakum S2 | | ■ | ■ | | |
| Operasi L2 dan pengumpulan data skala/assay | | | ■ | ■ | |
| Pilot sel S3, lalu keputusan G2 | | | | ■ | |
| Konstruksi L3 (bila G2 lolos) | | | | | ■ |

Bulan ke-0 adalah tanggal keputusan investasi. Rencana 21 bulan ini masih dalam peta jalan REMIND, yaitu refinery dalam 1–3 tahun (pernyataan perusahaan, Mei 2025).

## L.4 Opsi jasa toll refining

Tungku vakum terkecil skala produksi berkapasitas 6 t/hari:
- Pada 7,5 t solder/bulan, utilisasinya hanya 3,2%.
- Tungku baru jenuh pada ~236 t solder/bulan (Lampiran E).

Kapasitas menganggur ini bisa dijual sebagai jasa pemurnian solder atau dross Sn-Pb untuk recycler e-waste dan pabrik solder lain. Jasa ini tidak butuh CAPEX tambahan untuk S2.

Pendapatan toll belum dihitung di NPV, jadi angka NPV L2 di atas konservatif.

Toll refining baru dijalankan bila dua syarat terpenuhi:
- Operasi L2 sudah stabil.
- Izin pengolahan limbah B3 milik pihak ketiga sudah terbit. Izin ini berbeda dari izin mengolah limbah sendiri.

## L.5 Gambar pendukung

- Gambar B.1 (Lampiran B): diagram alir S0–S3 bernomor, batas produk L1/L2/L3, dan tabel aliran pada 7,5 t/bulan.
- Gambar G.1 (Lampiran G): level optimum untuk setiap pasangan skala dan p0. Titik base REMIND (7,5 t; 55%) berada di wilayah L2. Hasil validasi p0 dan yield (L.2) bisa menggeser titik ini; gerbang G0–G2 di atas menentukan tindakan untuk setiap wilayah.
