# Lampiran L. Peta Jalan Implementasi dan Gerbang Keputusan

Pada skala brief ({=skala} t solder/bulan, p0 {=p0}), model memilih **{=terbaik}** (NPV US${=npv_l2} juta, IRR {=irr_l2}, *payback* {=pb_l2} tahun). Pada skala realistis {=skala_real} t/bulan, pilihan terbaik adalah **{=terbaik_real}** (NPV US${=npv_real_l1} juta). Monte Carlo pada {=skala} t/bulan memilih L0, L1, L2, dan L3 pada {=mc_l0}, {=mc_l1}, {=mc_l2}, dan {=mc_l3} iterasi, dan rata-rata NPV ketiga level negatif (L1 US${=mc_rata_l1}, L2 US${=mc_rata_l2}, L3 US${=mc_rata_l3} juta). Penentu terbesarnya p0, *payable* paduan L1, pemulihan dross, skala aktual, dan selisih *payable* antarlevel, dan semuanya belum diukur. Karena itu data diambil dulu, lalu investasi dibuat bertahap: setiap tahap baru dimulai bila gerbangnya lolos dengan data primer. Semua ambang di lampiran ini dihitung model pada parameter lain bernilai base (Lampiran F–I).

## L.1 Tahapan dan gerbang

| Fase | Bulan ke- | Kegiatan | CAPEX kumulatif | Gerbang sebelum fase berikutnya |
|---|---|---|---|---|
| 0. Validasi data dan perizinan | 0–3 (UKL-UPL) atau 0–9/12 (AMDAL, Lampiran K) | Ukur porsi *board* TV dan yield solder per bulan; assay ICP-OES (Ag, Sb, Bi, As); penawaran tertulis pembeli untuk solder kasar, paduan, dan crude tin; penawaran vendor tungku dengan jaminan tekanan pada ≤{=t_s2_maks} °C; uji lab pemisah dross pada bubur Cu₆Sn₅; perubahan Persetujuan Lingkungan serta Persetujuan Teknis emisi dan pengelolaan limbah B3 | biaya analisis dan dokumen lingkungan | **G0**: skala ≥{=skala_min_l1} t/bulan; kuotasi paduan L1 ≥{=sel_l1_min_real} poin di atas p0 dan pemulihan dross ≥{=pulih_min_l1_real} (pada {=skala_real} t; {=sel_l1_min} poin dan {=pulih_min_l1} pada {=skala} t; tabel per skala di Gambar 3 naskah); persetujuan terbit |
| 1. L1: *kettle* S0–S1 dan pemisah dross | 3 bulan konstruksi setelah G0; operasi setelah SLO | Ukur yield solder, dross dan lelehan terbawa, kinerja pemisah dross, serta debit gas *baghouse* | US${=capex_l1} ribu | **G1** (3 bulan data L1): skala ≥{=x12} t/bulan, selisih *payable* tertulis crude tin terhadap paduan ≥{=impas_pay} poin (nilai pada {=skala} t; lebih besar pada skala kecil, Lampiran G), **dan** tungku dijamin vendor ≤{=p_maks} Pa pada ≤{=t_s2_maks} °C |
| 2. L2: tungku vakum S2 | 6 bulan pemesanan, pemasangan, *commissioning* | Distilasi vakum per kampanye; produk crude tin dan kondensat Pb | US${=capex_l2} ribu | **G2** (6 bulan data L2): skala ≥{=x23} t/bulan **atau** Ag umpan di atas ambang Lampiran H ({=ag_ambang} pada {=skala} t), **dan** Sb, Bi, As di bawah batas Lampiran H, **dan** Persetujuan Teknis air limbah S3 terbit |
| 3. L3: elektrorefining S3 | 21–27, bersyarat | Sel sulfat; katode ≥99,9% Sn untuk produsen solder domestik | US${=capex_l3} ribu | katode memenuhi spesifikasi LME pada 3 lot berturut-turut |

Bulan pada Gambar L.1 memakai jalur UKL-UPL (G0 di bulan 3); bila AMDAL wajib, seluruh jadwal bergeser 6–9 bulan. Model memberi tahun pertama {=ramp_l1} ΔEBITDA penuh untuk L1, dan {=ramp_l2} serta {=ramp_l3} untuk jalur L2 dan L3. Pada jadwal ini tahun pertama jalur L2/L3 hanya berisi L1 bulan 6–12, setara ~37% ΔEBITDA L2, jadi angka model sedikit konservatif. Tahun kedua L2 sedikit di bawah penuh karena tungku baru beroperasi bulan 15; selisih ini tidak dimodelkan.

### Mengapa L1 dibangun lebih dulu

- **L1 sudah optimum pada skala realistis.** Di bawah {=x12} t/bulan, menambah S2 justru menurunkan NPV.
- **Tidak ada aset terbuang.** *Kettle* S0–S1 dan pemisah dross adalah bagian dari L2 dan L3.
- **Data penentu datang sebelum uang S2 keluar.** Skala aktual, kinerja pemisah dross, dan kuotasi *payable* crude tin terukur selama operasi L1.
- **Bila p0 di antara {=ambang_l1} dan {=ambang_l2} pada {=skala} t,** L1 saja rugi tetapi L2 masih layak. Dalam kasus ini L1 adalah tahap transisi dan G1 dinilai lebih cepat.

### Bila gerbang gagal

| Gerbang | Kondisi gagal | Tindakan |
|---|---|---|
| G0 | Skala, selisih *payable* paduan, atau pemulihan dross di bawah ambang, atau persetujuan belum terbit | Tidak membangun apa pun; REMIND tetap menjual solder kasar (L0) dan mengulang penawaran harga tiap tahun |
| G1 | Skala di bawah {=x12} t/bulan, selisih *payable* di bawah impas, atau tidak ada vendor yang menjamin tekanan | Bertahan di L1 |
| G2 | Kedua kondisi L3 tidak terpenuhi, atau Sb/Bi/As di atas batas | Bertahan di L2; tinjau ulang tiap tahun dengan data skala dan assay terbaru. Umpan yang bergeser ke solder bebas timbal (Pb turun, Ag naik) dapat memindahkan keputusan ke L3 |

## L.2 Rencana validasi data primer

Urutan prioritas mengikuti nilai informasi (EVPPI, Lampiran I). Nilai informasi sempurna seluruh parameter (EVPI) pada {=skala} t adalah US${=evpi} ribu, jadi biaya validasi Fase 0 tidak boleh melebihi angka ini.

| Prioritas | Data | Nilai di model | Cara memperoleh | Alasan |
|---|---|---|---|---|
| 1 | p0 dan *payable* paduan L1 dari pembeli yang sama | p0 {=p0}, L1 {=pay_l1} (asumsi) | Penawaran tertulis 2–3 pembeli berizin untuk solder kasar dan paduan | p0 cukup dari salinan faktur; *payable* paduan memberi EVPPI terbesar pada {=skala_real} t (Lampiran I); keduanya masuk uji gabungan G0 |
| 2 | Skala: porsi *board* TV di umpan REMIND dan yield solder per ton board | ≤{=skala_real} t/bulan (batas atas); 2,5% (brief) | Neraca massa satu bulan di lini pembongkaran | Di bawah {=skala_min_l1} t/bulan tidak ada level layak; titik silang {=x12} dan {=x23} t/bulan |
| 3 | Selisih *payable* crude tin terhadap paduan L1 | {=pay_l2} vs {=pay_l1} (asumsi) | Penawaran tertulis untuk kedua produk | Menentukan G1 (impas {=impas_pay} poin pada {=skala} t) |
| 4 | Ag, Sb, Bi, As di solder | Ag 0,02% (inferensi); Sb, Bi, As belum diukur | ICP-OES, 3 sampel dari lot berbeda | Ag menentukan G2 dan nilai informasinya terbesar kedua pada 30 t; As dan Sb juga menentukan risiko arsin/stibin (Lampiran K) |
| 5 | Kinerja pemisah dross dan lelehan terbawa | pemulihan {=pulih_a} (analogi; Monte Carlo 40–90%); 1,5 kg/kg padatan | Uji lab pada bubur Cu₆Sn₅ di Fase 0, lalu dikonfirmasi saat operasi L1 | Syarat G0 (≥{=pulih_min_l1_real} pada {=skala_real} t); menentukan perolehan Sn L1–L3 (Gambar 2 naskah) |
| 5b | Tekanan tungku pada ≤{=t_s2_maks} °C | {=p_s2} Pa (titik paten); Monte Carlo 1–30 Pa | Jaminan tertulis vendor dan uji terima | Syarat G1 (≤{=p_maks} Pa) |
| 6 | Sn ke katode S3 | 97,5% | Pilot sel 1–2 anode sebelum G2 | Menggeser titik silang L2–L3 (Lampiran G) |
| 7 | CAPEX *kettle*, pemisah dross, dan tungku | estimasi kelas rendah | Penawaran vendor | Rentang tornado terbesar kedua (Lampiran I) |

## L.3 Jadwal ringkas

Jadwal L.1 digambarkan pada Gambar L.1. Penyusunan SMK3 berjalan bersamaan dengan perizinan di Fase 0, dan pilot sel S3 dijalankan selama operasi L2 (bulan 15–21). Bulan ke-0 adalah tanggal keputusan memulai Fase 0. Rencana 27 bulan ini sejalan dengan rencana REMIND membangun fasilitas pemurnian dalam 1–3 tahun [@remind2025].

## L.4 Opsi jasa *toll refining*

Tungku pada listing penjual (6 t/hari) hanya terpakai {=utilisasi} pada {=skala} t solder/bulan (Lampiran E). Kapasitas menganggur dapat dijual sebagai jasa pemurnian solder atau dross Sn-Pb untuk pendaur ulang lain tanpa CAPEX tambahan. Pendapatan ini belum dihitung di NPV. Jasa ini baru dijalankan setelah operasi L2 stabil dan REMIND memegang perizinan berusaha pengolahan limbah B3 milik pihak lain, yang berbeda dari pengelolaan limbah sendiri.
