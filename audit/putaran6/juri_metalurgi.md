# Juri metalurgi ekstraksi: Full Paper Case 02

Dasar: PDF hlm. 1–67, brief, output dan kode model. Teks PDF diekstrak; hanya hlm. 5 dan 7 yang diperiksa sebagai gambar.

## 1. Skor

| Kriteria | Bobot | Skor |
|---|---|---|
| Format dan sistematika | 4 | 3,4 |
| Bahasa dan terminologi | 3 | 2,7 |
| Keterbacaan | 3 | 2,4 |
| Identifikasi masalah dan relevansi | 15 | 13,5 |
| Ketepatan teknis dan logika | 20 | 15,5 |
| Inovasi dan orisinalitas | 15 | 10,5 |
| Data, referensi, asumsi | 10 | 8,0 |
| Kelayakan dan implementasi | 15 | 12,0 |
| Keberlanjutan dan tema | 10 | 7,5 |
| Koherensi argumentasi | 5 | 4,5 |
| **Total** | **100** | **80,0** |

Kekuatan: inti Pb-Sn (MIVM, Rayleigh, Ellingham, CALPHAD Cu) dapat direproduksi, dan klaim L3v ditahan dengan jujur. Kelemahan: nasib Al, kehilangan logam di S0, dan daya tungku.

## 2. Temuan

Tidak ada temuan Kritis.

| ID | Lokasi | Tingkat | Temuan | Bukti | Perbaikan |
|---|---|---|---|---|---|
| MT-01 | Bab 3.3; Tabel 4.1, 4.3; Lamp. H.1 | Mayor | Al terlarut dianggap nol. Al hilang dari tabel spesifikasi utama, padahal brief menyebut batas LME 0,0010%. | Model mengirim semua sisa Al (37 kg) ke dross S1. Lamp. H.1 menulis Al "~0" tanpa dasar; basis data NIST yang dipakai tidak memuat Al. Estimasi saya: Al larut ~0,6% di Sn dan ~0,02–0,05% di paduan 47,5% Sn pada 250 °C. Al hampir tidak menguap di S2, sehingga crude tin ~0,04–0,11%. Total pengotor L3v "lolos" (0,130%) menjadi >0,15%. | Tambah baris Al dan Fe di Tabel 4.3. Nyatakan kelarutan Al, tambahkan langkah buang Al (NH₄Cl atau oksidasi) di rute utama, dan assay Al paduan di Fase 0. Beri syarat Al pada "L3v lolos". |
| MT-02 | Bab 3.3; Tabel 4.1; Lamp. A, I | Mayor | Logam terbawa skim S0 sangat optimistis, tidak konsisten dengan S1, dan tidak diuji. | Skim: 56 kg Sn+Pb untuk 834 kg padatan, yaitu 0,07 kg/kg. S1 memakai 1,5 × (1 − 0,8) = 0,30 kg/kg. Dengan 0,30 di S0: perolehan L2 79,8% → 76,7%, NPV L2 US$0,40 → 0,21 juta. Dengan 0,20: NPV L1 pada 4,4 t ≈ 0. Parameter `s0_*` tidak ada di Monte Carlo maupun tornado. | Masukkan ke tabel asumsi penentu, Monte Carlo, dan tornado. Ukur logam di skim pada peleburan uji. |
| MT-03 | Tabel 3.4; Bab 4.4; Lamp. E.2 | Mayor | Waktu distilasi tidak menutup neraca panas tungku 100 kW. | 592 kWh/t × 1,84 t = 1.087 kWh per kampanye, jadi 10,9 jam pada 100 kW, bukan 7,3 atau 3,7 jam. Kapasitas pada daya itu ~4,1 t/hari, bukan 6. Laju awal kasus dasar memerlukan 164 kW untuk panas laten saja. | Pakai maks(waktu laju, waktu daya, waktu kapasitas). Ubah kampanye menjadi ~17 jam, perbarui shift dan utilisasi, atau minta tungku ≥150 kW. Dampak listrik ke NPV kecil. |
| MT-04 | Tabel 4.6 | Mayor | Judul menyebut data "yang tidak dipakai untuk menyusunnya", tetapi sebagian pembanding ikut menyusun model. | Sn di kondensat 0,73% diambil dari [30], lalu Sn tertahan 99,2% dibandingkan dengan [30]. Metallo [5] dipakai menetapkan ΔT 29 K, lalu menjadi pembanding Pb. Energi 919 kWh/t memuat efisiensi terkalibrasi dan berada di atas 792–850. | Pisahkan "kalibrasi/konsistensi" dari "uji luar". Uji luar yang tersisa: [35] dan energi S3. |
| MT-05 | Tabel 3.5; Bab 3.6; Lamp. H.1 | Mayor | Crystallizer ditolak dari satu contoh paten, padahal prinsipnya bertahap. | Hitungan saya dengan basis data NIST tim: lelehan 1% Pb memberi kristal 0,22% Pb (230 °C); kristal 0,2% Pb yang dilebur lagi memberi 0,05% (231,5 °C). Angka 0,24% setara satu tahap. Ag juga tertolak: 0,10% di lelehan, 0,003% di kristal. Ag justru penghambat L3v. | Ubah status menjadi "belum dievaluasi penuh". Hitung 2–4 tahap berlawanan arah beserta Sn di cairan daur, atau tolak karena skala dan CAPEX dengan angka. |
| MT-06 | Judul, Abstrak, Tabel 4.1–4.3 | Minor | Kadar 98,6% tidak memuat Sb dan Ag dasar milik model sendiri. | Sb 9,4 kg dan Ag 1,5 kg per bulan memberi 98,2% Sn. L3v memperhitungkan keduanya, crude tin tidak. | Tulis "~98%" atau "98,6% di luar Sb dan Ag". |
| MT-07 | Bab 4.3; Lamp. A | Minor | "L1 memenuhi ISO 9453" adalah masukan, bukan hasil. | `cu_spek_l1` 0,0008 dan `zn_spek_l1` dipatok tepat di batas. Bukti Zn 10–15 ppm diberi label keyakinan rendah oleh tim. | Tulis "ditargetkan memenuhi" dan sisakan margin, misalnya Cu ≤0,06%. |

## 3. Hitung ulang

| Besaran | Naskah | Hasil saya | Status |
|---|---|---|---|
| Pb setimbang, 982 °C, 1,2 Pa | 0,65% | 0,654% | Cocok |
| Suhu untuk Pb 1%, 1,2 Pa | 953 °C | 952,6 °C | Cocok |
| Sn menguap, Pb 52% → 0,05% (Rayleigh) | 0,03% | 0,026% | Cocok |
| Pb setimbang VD2 | 0,10% | 0,104% | Cocok |
| Waktu S2 dasar, laju saja | 3,7 jam | 3,72 jam | Cocok |
| Waktu S2, batas 100 kW | 7,3 jam | 10,9 jam | **Tidak cocok** |
| Kebutuhan panas S2 | 162,8 kWh/t | 159,7 (tanpa Zn, Cu, uap Sn) | Cocok |
| Cu di lelehan 250/300 °C | 0,16/0,38% | 0,160/0,377% | Cocok |
| K reaksi Sn + 2PbO dari ΔG° | 2×10¹¹ | 2,07×10¹¹ | Cocok |
| Porsi Sn ke cairan, kristalisasi | 87,0% | 86,9% | Cocok |
| Naik kristal 50 µm | 29 menit | 29,4 menit | Cocok |
| NPV/IRR L2 dari arus kas | 0,40 juta/23% | 0,401 juta/22,9% | Cocok |
| Sn crude dengan Sb dan Ag | 98,6% | 98,2% | **Berbeda** |

MIVM, laju, dan NPV skenario memakai fungsi tim. Daya, tuas, Stokes, arus kas, dan Al dihitung terpisah. Kelarutan Al memakai parameter Al-Sn COST507 dari ingatan dan interaksi Al-Pb perkiraan (35–45 kJ/mol), jadi hanya orde besar.

## 4. Pertanyaan tersulit

1. Umpan memuat 9,9% Al dan basis data Anda tidak mengenal Al. Di tahap mana Al terlarut turun ke 0,001%, dan apa buktinya?
2. Skim S0 hanya membawa 0,07 kg logam per kg padatan, sedangkan dross S1 0,30. Mengapa, dan masihkah L2 layak bila keduanya sama?
3. Pabrik pada [30] memerlukan 185–323 K di atas kesetimbangan dan uji [22] menyisakan 8% Pb. Mengapa Anda yakin cukup 29 K, dan apa rencana bila tungku 100 kW menghasilkan 5% Pb?
