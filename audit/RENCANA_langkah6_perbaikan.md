# Rencana langkah 6: perbaikan hasil juri ronde 3

Dasar: `audit/ronde3/juri_2_tekno_ekonomi.md` (E3-01 sampai E3-09) dan `audit/ronde3/juri_4_praktisi.md` (P3-01 sampai P3-12), ditambah sisa ronde 2 yang masih terbuka. Skor ronde 3: Juri 2 74/63/68, Juri 4 79/66/64/72.

## Masalah inti dan arah perbaikan

**1. Gerbang ditulis sebagai ambang satu per satu lalu digabung dengan "dan" (P3-01 FATAL, E3-01 BESAR, E3-02/P3-04).**
Sudah saya cek ulang di model. Bila selisih 21,8 poin dan pemulihan 43% sama-sama tepat di ambang (4,4 t), NPV L1 −US$0,22 juta. Pada 7,5 t, dengan 18,0 poin dan 25%, NPV −US$0,52 juta. Penyebabnya:

- Ambang selisih payable mengandaikan pemulihan 80%.
- Ambang pemulihan mengandaikan payable 85%.
- Kebutuhan payable L1 juga tidak sejajar dengan p0. Kenaikan p0 1 poin menuntut kenaikan payable L1 sebesar 1,28 poin pada pemulihan 80%, dan 1,45 poin pada pemulihan 40%. Sebabnya, p0 dikalikan Sn umpan, sedangkan payable L1 dikalikan Sn di paduan.

Uji cepat menunjukkan rumus garis lurus untuk payable minimum (p0, pemulihan, status dross) meleset sampai 5 poin. Jadi gerbang tidak bisa ditulis sebagai rumus sederhana.

**Arah perbaikan:** G0 menjadi **satu uji gabungan**: bangun L1 bila NPV L1 ≥ 0 setelah semua data Fase 0 dimasukkan sekaligus (skala, p0 dari faktur, kuotasi paduan, pemulihan uji lab, harga dross, penawaran CAPEX). Untuk manajer disediakan **tabel baca cepat**: payable paduan L1 minimum (% nilai Sn, Pb dibayar 60% LME) menurut p0 × pemulihan dross, per skala dan per status dross. Contoh pada 4,4 t, p0 55%, dross dijual: pemulihan 40/50/60/70/80/90% menuntut payable 85,7/83,3/81,0/78,9/76,8/75,0%. G1 juga menjadi uji gabungan dengan tabel selisih crude tin − paduan minimum menurut tekanan tungku, per skala. `cek()` ditambah uji: titik-titik tabel memberi NPV = 0 bila dimasukkan bersama.

**2. Pesan "rata-rata NPV Monte Carlo negatif" bersumber dari p0 yang diacak 40–90%, padahal REMIND tahu p0 dari fakturnya (P3-02 BESAR, E3-03, E2-11, P2-13).**
Hasil juri: bila p0 dipatok 55%, rata-rata NPV L2 pada 7,5 t +0,35 juta dan peluang L0 7%. Sebaliknya, pada 4,4 t median NPV L1 −0,05 juta. Selain itu, 13,6% iterasi tidak fisik (p0 > payable L1).

**Arah perbaikan:**
- Monte Carlo utama dibuat **bersyarat p0** (55% asumsi dasar), dengan tabel kepekaan p0 50/55/60/65%, dilaporkan pada 4,4 t dan 7,5 t.
- p0 keluar dari daftar "data yang dibeli": cukup salinan faktur.
- Rentang p0 tornado disamakan (E2-10).
- Alasan "data dulu" diganti dari "rata-rata negatif" menjadi: pada skala realistis, NPV L1 kira-kira setengah peluang negatif karena payable paduan, pemulihan dross, dan harga dross belum diukur. Nilai informasinya (EVPI bersyarat p0, dihitung ulang) jauh di atas biaya Fase 0.
- Kalimat "US$233 ribu di antaranya dari p0" dan "L2 rata-rata tertinggi" dibetulkan (E3-06).

**3. Fase 0 belum bisa dijalankan (P3-03 BESAR, E3-05, P3-07).**
Fase 0 ditulis ulang menjadi langkah konkret:

- **0a. Peleburan uji 50–100 kg solder** di lab metalurgi, lalu drossing ~250 °C. Hasilnya:
  - contoh paduan untuk kuotasi 2–3 pembeli;
  - bubur dross Cu₆Sn₅ untuk uji pemisah;
  - data lelehan terbawa.
- **0b. Contoh crude tin** lewat uji distilasi di vendor atau tungku lab sewaan. Risiko pengiriman contoh berstatus limbah B3 ke luar negeri dicatat; uji di dalam negeri diutamakan.
- **0c. Kuotasi tertulis:**
  - pembeli paduan dan crude tin (pemegang izin, daftar dari registri perizinan limbah B3);
  - **pemanfaat B3 untuk dross S1** (membayar atau menagih per kg); ini masuk G0.
- **0d.** Faktur p0, neraca massa satu bulan (porsi board TV), dan assay ICP-OES.
- **0e.** Penawaran vendor tungku: suhu maksimum dan tekanan yang dijamin, satu baris.

Tiap langkah diberi perkiraan biaya (rupiah) dan durasi berlabel **asumsi tim**, karena tidak ada sumber yang bisa dikutip. Urutan prioritas L.2 ditulis sesuai EVPPI hitung ulang, atau disebut terang bila berdasarkan penilaian tim.

## Perbaikan lain

- **Perizinan (P3-05):** jalur dasar jadwal = **AMDAL** untuk satu amplop L1–L2(–L3) di Fase 0, dengan UKL-UPL sebagai jalur cepat bila penapisan memutuskan lain. K.1, L.1, Gambar L.1, dan L.3 disamakan. Klaim "sejalan rencana REMIND 1–3 tahun" dihapus (P2-09). NPV tetap dihitung pada saat konstruksi mulai. Penundaan dan biaya Fase 0 dilaporkan terpisah dan dibandingkan dengan nilai informasi.
- **Tungku (P3-06, E3-08):** batas 1.200 °C kini diakui berasal dari judul listing tungku lab lain dan dipakai sebagai **asumsi konservatif**. Batas suhu tungku yang dihargai (CHMM) belum diketahui. G1 menjadi pasangan (tekanan, suhu maksimum) dari jaminan vendor.
- **Skala (P3-08):** 4,4 t ditulis sebagai "laju historis bila semua e-waste adalah board TV". Proyeksi REMIND sendiri (~357 t/bulan pada akhir 2025, setara ≤8,9 t solder) disebut sebagai arah ke atas yang bisa meloloskan G1.
- **Konsistensi gerbang (E3-04, P3-10, P3-11):**
  - Lampiran L menjadi satu sumber gerbang; Gambar 3, Gambar L.1, dan abstrak merujuk ke sana.
  - Abstrak memakai satu skala per syarat.
  - G2 memakai ambang Ag per skala, tanpa "skala ≥77 t atau".
  - Kalimat "L1 transisi" diganti jalur paket L1+L2.
- **Kontribusi (P3-09):** satu kalimat di naskah: pemulihan dross adalah praktik industri [5]–[7]; kontribusi kajian ini adalah aturan keputusan bergerbang per skala yang juga menyatakan kapan *tidak* membangun. Label "(kebaruan)" di Lampiran F dihapus. Judul: lihat keputusan 2.
- **Status produk (P3-12):** satu kalimat. Bila paduan atau crude tin tetap berstatus limbah B3, pembeli terbatas pada pemegang izin; status ditanyakan bersama kuotasi.
- **Basis kuotasi (E3-07):** payable paduan ditulis "% nilai Sn, Pb dibayar 60% LME". Ekuivalen US$/kg paduan diberi di Lampiran G.
- **Lampiran kecil:**
  - pendapatan Sn dan Pb dipisah di Lampiran F (E2-07);
  - label "biaya terlevelisasi" dijelaskan bahwa tanpa biaya umpan;
  - aritmetika CAPEX S2 di Lampiran A dibetulkan (E2-09);
  - satuan "poin" di tornado (E3-09);
  - rujukan rusak "Lampiran I–9.2" dan G.2 yang merujuk dirinya sendiri;
  - "lapak skrap AS" di naskah (P2-07);
  - kriteria akhir L3 memakai spesifikasi pembeli, bukan LME (P2-12);
  - kesimpulan (3) "L3 di atas 77 t" diberi "pada asumsi dasar".

## Urutan kerja dan commit

| Bagian | Isi | File utama |
|---|---|---|
| H0 | Model: fungsi uji gabungan G0/G1 dan tabel baca cepat; MC bersyarat p0 (4,4 t dan 7,5 t, tabel p0 50–65%); EVPI bersyarat; uji gabungan di `cek()`; sumber `s2_t_maks`; rentang p0 tornado; laporan §6, §9, §10 diperbarui; kunci JSON baru | `model/case02_model.py`, `waterfall.py` (langkah 14: MC bersyarat p0) |
| H1 | Gambar 3: pohon gerbang dengan tabel baca cepat 4,4 t (payable minimum menurut p0 × pemulihan). Gambar L.1 dan Gambar I.1 ikut | `model/gambar.py` |
| H2 | Naskah: abstrak, 3.3, kesimpulan, kalimat kontribusi, skala, tungku, status produk; tetap ≤1.470 kata dan 4 halaman | `paper/script/content.py` |
| H3 | Lampiran K dan L (Fase 0 konkret, AMDAL sebagai dasar, satu sumber gerbang), J, F, E, A | `EA/lampiran/*.md`, teks laporan di model |
| H4 | Build penuh, cek otomatis, cek visual semua halaman | — |
| H5 (opsional) | Juri ronde 4: hanya juri 2 dan 4, hanya untuk temuan ronde 3; perkiraan ~500 ribu token bila penuh | — |

Satu commit per bagian, tanpa baris atribusi Claude. Push hanya bila diminta.

## Keputusan (dijawab 7 Des 2026)

1. Gerbang: uji gabungan **NPV ≥ 0 tanpa margin** + tabel baca cepat.
2. **Judul diganti** agar menonjolkan aturan keputusan; nama file ikut berubah.
3. Jalur izin dasar: **AMDAL**; UKL-UPL sebagai jalur cepat.
4. Biaya dan durasi Fase 0: **angka kasar berlabel asumsi tim**.

## Pilihan yang ditanyakan

1. **Bentuk G0/G1:** uji gabungan NPV ≥ 0 dengan semua data Fase 0, ditambah tabel baca cepat. Rekomendasi saya **tanpa margin tambahan**, karena CAPEX, harga dross, dan lelehan terbawa kini ikut diukur di Fase 0. Risiko sisa (peluang rugi walau lolos) dilaporkan dari Monte Carlo. Alternatif: syarat NPV ≥ 0 pada CAPEX ×1,2.
2. **Judul.** Pilihan:
   - (a) tetap;
   - (b) diganti agar menonjolkan aturan keputusan, misalnya "Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb Board TV: Kapan Membangun dan Sampai Kemurnian Berapa". Nama file PDF/DOCX ikut berubah.
3. **Jalur izin dasar AMDAL** (direkomendasikan, sesuai alasan tim sendiri) atau UKL-UPL.
4. **Biaya dan durasi Fase 0 sebagai asumsi tim berlabel**, karena tidak ada sumber. Alternatifnya hanya disebut kualitatif, tetapi juri 4 akan menilainya kurang.
5. **Pesan abstrak berubah:** "rata-rata NPV negatif" diganti hasil MC bersyarat p0. Akibatnya, pada 7,5 t L2 tampak positif rata-rata, dan pada 4,4 t L1 sekitar impas. Pesan "data dulu" tetap, dengan alasan baru.

## Risiko

- Batas kata (sekarang 1.468 dari 1.470). Tabel gerbang ditaruh di Gambar 3 (gambar tidak dihitung). Teks lain diganti, bukan ditambah.
- Waktu hitung: MC bersyarat di dua skala dan EVPI bersyarat menambah beberapa menit per jalan model.
- Angka base case (NPV, IRR) tidak berubah. Yang berubah: gerbang, MC, EVPI, dan teks.
