# Simulasi Juri Ronde 2: Ringkasan

Disusun 7 Desember 2026 untuk naskah commit `e0ec5ea` (PDF 27 halaman, isi 4 halaman, 1.380 kata). Laporan lengkap tiap juri ada di folder ini. Juri diminta menyerang naskah, jadi skornya condong rendah.

## Skor

| Kriteria (bobot) | Ronde 1 | Ronde 2 | Penilai |
|---|---|---|---|
| Ketepatan teknis dan logika engineering (20%) | 57 | 72 | Juri 1 |
| Identifikasi masalah dan relevansi (15%) | 62 / 72 | 77 / 77 | Juri 1, Juri 4 |
| Inovasi dan orisinalitas (15%) | 62 | 64 | Juri 4 |
| Kelayakan dan implementasi (15%) | 63 / 58 / 58 | 70 / 62 / 63 | Juri 2, 3, 4 |
| Data, referensi, dan asumsi (10%) | 55 / 55 | 68 / 60 | Juri 1, Juri 2 |
| Keberlanjutan dan kesesuaian tema (10%) | 50 | 64 | Juri 3 |
| Koherensi argumentasi (5%) | 70 / 68 | 65 / 74 | Juri 2, Juri 4 |
| Format dan sistematika (4%) | 62 | 75 | Juri 5 |
| Bahasa Indonesia dan terminologi (3%) | 58 | 70 | Juri 5 |
| Keterbacaan dan penyajian (3%) | 52 | 65 | Juri 5 |
| **Total berbobot** | **sekitar 59** | **sekitar 69** | |

Kriteria dengan beberapa penilai dirata-ratakan. Kriteria terlemah: inovasi (64), keberlanjutan (64), data (64), dan kelayakan (65).

## Status temuan ronde 1

| Juri | Selesai | Sebagian | Masih ada | Tidak relevan |
|---|---|---|---|---|
| 1 Metalurgi (22) | 9 | 13 | 0 | 0 |
| 2 Tekno-ekonomi (22) | 10 | 9 | 3 | 0 |
| 3 K3 dan lingkungan (22) | 5 | 10 | 6 | 1 |
| 4 Praktisi (20) | 5 | 13 | 2 | 0 |
| 5 Format dan bahasa (23) | 5 | 14 | 4 | 0 |

## Temuan baru, digabung

Kolom "Cek saya": **ya** = saya periksa sendiri di model, kode, atau naskah; **juri** = baru bersandar pada laporan juri.

### Prioritas 1: dapat membalik keputusan

| No | Temuan | Juri | Cek saya |
|---|---|---|---|
| 1 | **Payable L1 85% bertentangan dengan sumber naskah sendiri.** Naskah hlm. 3 menulis lapak membayar solder Sn-Pb bersih ~53–55% nilai Sn [14], dan produk L1 adalah solder Sn-Pb bersih 47,5% Sn. Model membayar L1 85%. NPV L1 pada payable 80/70/55%: 0,36 / −0,15 / −0,92 juta (7,5 t) dan 0,09 / −0,21 / −0,66 juta (4,4 t). Aturan "bangun bila p0 di bawah ambang" mengabaikan bahwa yang menentukan adalah selisih payable L1 terhadap p0 di pembeli yang sama; G0 tidak meminta kuotasi paduan L1. | P2-01 (FATAL), E2-01 | ya |
| 2 | **Pemisah dross 80% tidak diuji ketidakpastiannya.** `s1_pulih_a` tidak ada di Monte Carlo maupun tornado; yang diacak `s1_dross_pulih`, yang tidak berpengaruh di rute usulan (`case02_model.py:509,585`). NPV L1/L2 pada pemulihan 60%: 0,39/0,43 (7,5 t), 0,11/0,02 (4,4 t); pada 40%, L1 di 4,4 t negatif. Angka 80% berasal dari mesin dross oksida *wave solder* [6], bukan bubur Cu₆Sn₅. | M2-02, E2-02, P2-05 | ya |
| 3 | **Tekanan S2 1,2 Pa, sedangkan tungku yang dihargai bekerja 10–30 Pa.** Model mematok Pb di crude tin 1% sehingga tekanan tidak memengaruhi NPV (submodel S2 tidak terkopel). Tabel Lampiran C sendiri: pada 10 Pa, Pb 5% baru tercapai di ~989 °C. Dengan Pb 5,5%, NPV L2 = 0,44 juta < L1 0,61 juta: L2 tidak lagi optimum pada 7,5 t. | M2-01, M2-05, E2-09 | ya |
| 4 | **Pohon keputusan (Gambar 3) memakai impas 7,0 poin di semua skala.** Tabel Lampiran G sendiri: impas 9,6 / 7,0 / 4,2 / 2,8 poin pada 5 / 7,5 / 15 / 30 t. Akibatnya pada 30 t dan selisih 5 poin pohon memilih L1, model memilih L2. Pohon juga tidak punya batas skala bawah (L1 rugi di bawah ~2,3 t) dan cabang Ag. | P2-03, E2-06 | ya (dari tabel G) |
| 5 | **"L2 optimum pada 7,5 t" rapuh.** Monte Carlo tim sendiri: rata-rata NPV L1 0,135 lawan L2 0,117 juta; L2 berbalik ke L1 bila CAPEX naik 23% atau selisih payable turun 1 poin. | E2-03 | sebagian (pangsa MC sudah diketahui) |

### Prioritas 2: klaim yang salah atau berlebihan

| No | Temuan | Juri | Cek saya |
|---|---|---|---|
| 6 | Lampiran H: "titik silang L2–L3 tidak bergantung p0" salah; Gambar 4 menunjukkan batas L2/L3 bergeser 60–100 t menurut p0. | E2-04 | ya (Gambar 4) |
| 7 | Impas "L3 vs L2 6,5 poin" di semua skala adalah artefak batas payable 99,5% (`case02_model.py:368`); nilai sebenarnya ~11,7 poin, artinya katode harus dibayar >100%. | E2-05, P2-08 | ya (kode) |
| 8 | Kebaruan "pemulihan logam dari dross" sudah ada di paten yang disitasi tim sendiri (Asarco 1977, Hollis 1987, Metallo). Kebaruan perlu dirumuskan sebagai integrasi ke aturan keputusan, bukan teknologinya. | P2-04, M2-02 | juri |
| 9 | Permen LHK 4/2021, KBLI 24202: AMDAL wajib untuk semua besaran peleburan timah hitam. Bila unit ini tergolong ke sana, G0 bulan 3 tidak realistis dan biaya dokumen belum masuk. Isi daftar terverifikasi juri; penggolongan masih dugaan. | K2-01 | juri |
| 10 | Skala realistis 4,4 t menganggap seluruh 175 t e-waste REMIND adalah board TV; G0 tidak mengukur skala sebelum CAPEX keluar. | P2-02, E2-08 | juri |
| 11 | Tabel 1: baris kristalisasi tidak cocok untuk umpan 47,5% Sn (sisi kaya-Pb eutektik). | M2-03 | juri |
| 12 | Sitasi S3: [7] standar hemat energi dan [8] solder bebas timbal tidak membuktikan "Pb tertahan sebagai PbSO₄" dan "Sn >99,9%". Pengganti yang diusulkan juri: EP 3385409 B1. | M2-04, F2-03 | juri |

### Prioritas 3: perbaikan teks cepat

| No | Temuan | Juri |
|---|---|---|
| 13 | "86% logam umpan menjadi produk" seharusnya "86% Sn+Pb umpan" (terhadap seluruh logam 72,3%). | K2-04, M2-07 |
| 14 | "Sertifikat Laik Operasi" seharusnya "Surat Kelayakan Operasional" (PP 22/2021 Pasal 1 angka 94). | K2-02 |
| 15 | Cu₆Sn₅ "mengendap" padahal mengapung di lelehan Sn-Pb. | M2-10 |
| 16 | KEP.102/2004 sudah tidak berlaku; lembur mengacu PP 35/2021 (maks. 4 jam/hari). | K2-06 |
| 17 | Faktor emisi 0,87 t CO₂/MWh bisa dirujuk ke angka KESDM 2019 Jamali. | K2 (kokoh) |
| 18 | Entri pustaka: [10] tanpa tanggal akses, [11] tanpa nomor, judul [15] tidak cocok dengan URL. | F2-03 |
| 19 | Tabel F.1 (7 pt) masih memenggal angka di sel. | F2-02 |
| 20 | Sembilan lampiran dan Tabel 1 belum dirujuk dari isi. | Juri 5 |

### Di tangan tim

- Berkas PDF/DOCX berjudul lama masih ada di `paper/output/` (risiko salah unggah, penalti −3). Perlu persetujuan untuk dihapus.
- Template resmi belum dicocokkan dengan halaman 1 (F-04) dan cara hitung kata belum ditanyakan ke panitia.
- Lembar Pernyataan Orisinalitas belum ada.

## Yang kokoh menurut juri

- Semua angka naskah cocok dengan model dan `angka_naskah.json` (Juri 2).
- Fakta REMIND (3.500 t, US$1,3 juta, rencana 1–3 tahun) cocok dengan sumber (Juri 4).
- Neraca Pb L2 menutup: 3.003 = 2.814 + 27 + 136 + 26 kg/bulan (Juri 3).
- NAB Pb, batas Pb darah, angka OSHA, Pasal 297 PP 22/2021 (Juri 3).
- Koreksi 255 K, batas Cu, dan sitasi S3 lama dari ronde 1 sudah tuntas (Juri 1).
- Batas halaman dan kata patuh dengan empat cara hitung (Juri 5).
