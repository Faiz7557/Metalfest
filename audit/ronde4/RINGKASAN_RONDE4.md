# Ringkasan audit ronde 4 (H5)

Juri: Juri 2 (tekno-ekonomi) dan Juri 4 (praktisi REMIND). Cakupan: status temuan ronde 3 dan cacat baru akibat perbaikan H0–H4. Naskah diaudit pada commit 7e15cd2. Laporan lengkap: `juri_2_tekno_ekonomi.md`, `juri_4_praktisi.md`.

## Skor

| Juri | Kriteria | Ronde 3 | Ronde 4 |
|---|---|---|---|
| 2 | Kelayakan dan implementasi (15%) | 74 | **80** |
| 2 | Data, referensi, dan asumsi (10%) | 63 | **68** |
| 2 | Koherensi argumentasi (5%) | 68 | **74** |
| 2 | Kontribusi tertimbang (dari 30) | 20,8 | **22,5** |
| 4 | Identifikasi masalah (15%) | 79 | **81** |
| 4 | Inovasi (15%) | 66 | **70** |
| 4 | Kelayakan dan implementasi (15%) | 64 | **71** |
| 4 | Koherensi argumentasi (5%) | 72 | **77** |
| 4 | Skor tertimbang wilayah juri 4 | 69,9 | **74,3** |

## Status temuan lama

- Juri 2: kesembilan temuan ronde 3 (E3-01 sampai E3-09) SELESAI. E2-10 dan E2-11 SELESAI. Masih SEBAGIAN: E2-01 (belum ada kuotasi) dan E2-03 ("L3 di atas 77 t" bertentangan dengan MC 30 t).
- Juri 4: ronde 3 SELESAI 9, SEBAGIAN 3 (P3-03, P3-05, P3-11). Sisa ronde 2: SELESAI 6, SEBAGIAN 2, MASIH ADA 1 (P2-11).
- Uji kunci kedua juri lolos:
  - Titik tabel A Gambar 3 memberi NPV L1 ≈ 0 (±US$1,5 ribu).
  - Angka MC bersyarat p0 (7/26/54/13%, 43%, US$89 ribu) tereproduksi persis.
  - Iterasi tidak fisik tidak lagi menentukan pesan.

## Temuan baru

Tidak ada FATAL atau BESAR. Juri 2: SEDANG 3, KECIL 2. Juri 4: SEDANG 2, KECIL 3. Dua temuan muncul di kedua juri.

| No | Temuan | ID | Tingkat | Usaha |
|---|---|---|---|---|
| 1 | Gambar 3 dan abstrak tidak memuat jalur paket L1+L2 dari Lampiran L. Aturan yang digambar hanya bernilai US$72 rb pada 4,4 t (model: US$90 rb), dan US$288 rb pada 7,5 t, di bawah bangun sekarang (US$343 rb). | E4-01, P4-05 | SEDANG | kecil |
| 2 | AMDAL disusun sejajar dengan data Fase 0, sebelum G0. Biayanya tidak dihitung, dan hangus bila G0 gagal (peluang L0 38% pada 4,4 t). | E4-02, P4-01 | SEDANG | kecil–sedang |
| 3 | "p0 = 55% dari faktur", padahal faktur baru diambil di langkah 0d. Pesan 4,4 t berbalik antara p0 50% (L2 positif) dan 60% (L0 77%). | E4-03 | SEDANG | kecil |
| 4 | Langkah 0a tidak menyebut alat uji pemisah dross; [5] adalah paten, bukan mesin. Pemulihan menggeser payable minimum 9 poin. | P4-02 | SEDANG | kecil |
| 5 | Tabel B (G1) dihitung pada paduan 85% dan pemulihan 80%. Di tepi G0 (pemulihan 40%) tabel B bisa meloloskan L2 yang kalah dari L1 (−US$20 sampai −28 rb). | E4-04 | KECIL | kecil |
| 6 | Rantai 0a → 0b → 0c butuh 4–7 bulan, bukan ~4 bulan. G0 bulan 3 pada jalur cepat UKL-UPL mendahului kuotasi. | P4-03 | KECIL | kecil |
| 7 | Contoh crude tin dari tungku lab (5–10 Pa) lebih bersih daripada tungku industri. Catatan "naik ≤0,5 poin pada 30 Pa" belum memuat potongan Pb. | P4-04 | KECIL | kecil |
| 8 | Nilai data US$89 rb dihitung untuk 11 besaran, bukan tiga yang disebut abstrak. Nilai itu batas atas karena Fase 0 dianggap mengukur tanpa galat. Ambang Ag 0,105% berlaku pada 7,5 t; pada 4,4 t 0,149%. | E4-05 | KECIL | kecil |
| 9 | Abstrak "≥76,8%" berlaku untuk dross dijual (dross B3: 79,9%). Hlm. 4 menulis AMDAL pasti, K.6 "kemungkinan besar". Target REMIND "6.000 t akhir 2025" tanpa status 2026. | P4-05 | KECIL | kecil |

## Usulan perbaikan (H6, bila diambil)

1. **Gambar 3 dan abstrak:** kotak G0 menjadi "NPV terbaik (L1, atau paket L1+L2) ≥ 0 dengan semua data Fase 0", dengan panah "paket → L2". Abstrak memakai kalimat yang sama. Peluang rugi jalur paket dilaporkan di I.6.
2. **AMDAL setelah pra-gerbang:** Fase 0 dipecah menjadi 0-data (0a–0e) dan 0-izin. Pra-gerbang G0a memakai data 0a–0e; konsultan AMDAL dikontrak hanya bila G0a lolos. Jadwal bergeser ~5 bulan, atau biaya AMDAL (asumsi tim berlabel) masuk biaya Fase 0.
3. **p0:** tulis "p0 = 55% (asumsi; dibaca dari faktur di langkah 0d)" dan satu kalimat kepekaan p0 50%/60%.
4. **Langkah 0a:** sebut alat uji pemisah (pres panas atau sentrifugal lab 250–300 °C), atau uji di vendor mesin sebagai langkah tersendiri.
5. **Detail kecil:** judul tabel B memuat basisnya; jalur kritis Fase 0 4–7 bulan; 0b memakai tekanan jaminan vendor; nilai data "≤US$89 ribu" untuk payable, CAPEX, dross, dan pemulihan; "(dross dijual)" di abstrak; "kemungkinan besar" AMDAL di hlm. 4.

Batas kata: naskah 1.465 dari 1.470. Butir 1 dan 3 menambah kata di abstrak dan hlm. 4, jadi teks lain harus dipangkas.
