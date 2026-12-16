# 1. PENDAHULUAN

## 1.1 Latar belakang

REMIND membongkar *board* TV dengan *dismantling machine furnace*. Panas tungku melelehkan sambungan solder sehingga komponen terlepas, dan solder yang terkumpul dijual sebagai solder kasar [@brief]. Pada skala brief, 300 t *board* per bulan dengan *yield* solder 2,5% menghasilkan 7,5 t solder kasar. Sampel Y2 dengan fluks berkomposisi 43,39% Sn, 40,05% Pb, 9,86% Al, 4,57% Cu, dan 2,14% Zn+Ca+Ni+Fe [@brief].

Pada harga London Metal Exchange (LME) di brief (Sn US$40.825/t, Pb US$1.786/t), solder kasar itu memuat {=sn_umpan} kg Sn per bulan, atau {=sn_umpan_th} t per tahun senilai US${=nilai_sn_th} juta. Nilai solder kasar hampir seluruhnya ditentukan oleh banyaknya Sn yang dapat dijual pada kemurnian yang dibayar pembeli.

REMIND memperoleh pendanaan US$1,3 juta pada Mei 2025 dan merencanakan fasilitas pemurnian hidro- dan pirometalurgi dalam 1–3 tahun [@remind2025]. Semua unit proses yang dibahas di sini sudah dipraktikkan industri, jadi pertanyaan bagi REMIND ialah sampai kemurnian berapa investasinya kembali pada skala mereka, dan data apa yang harus dimiliki sebelum membangun.

## 1.2 Tiga lapis masalah

Tabel 1.1 memisahkan gejala dari akar masalahnya. Setiap lapis menentukan satu bagian solusi.

**Tabel 1.1.** Gejala dan akar masalah solder kasar REMIND.

| Lapis | Gejala | Akar masalah | Bab |
|---|---|---|---|
| Fisik-kimia | Fluks menaikkan logam terukur, tetapi Sn/Pb tetap (1,10 menjadi 1,08) | Sn dan Pb larut sempurna dalam satu fasa cair | 2, 3 |
| Kehilangan nilai | Tanpa pemisah, {=dross_pct_mentah} Sn umpan tertahan di *dross* Cu | Cu dari PCB larut ke solder lalu mengikat Sn sebagai Cu₆Sn₅ | 3, 4, 5 |
| Keputusan | Kemurnian dan skala yang layak belum dapat ditetapkan | Harga beli produk, status limbah B3, kadar Ag, Sb, As, dan tonase belum terukur | 5, 6, 7 |

## 1.3 Ukuran masalah

Kajian ini menganggap REMIND menerima 55% nilai Sn terkandung (p0). Angka itu asumsi, karena faktur penjualan belum tersedia. Pembanding terdekat, lapak skrap Amerika Serikat, membayar solder Sn-Pb bersih sekitar 53–55% nilai Sn [@rockaway]; umpan REMIND lebih kotor, jadi 55% cenderung batas atas. Pada p0 itu, nilai yang tertinggal di tangan pembeli sekitar US${=nilai_tertinggal} juta per tahun.

Angka tersebut adalah plafon. Pemurnian sampai *crude tin* menaikkan porsi yang diterima dari 55% ke {=porsi_l2}, dan sebagian besar kenaikan itu dipakai untuk membayar operator, pengendalian Pb, dan modal (Bab 5).

## 1.4 Rumusan masalah

1. **RM1.** Apa pengaruh fluks terhadap komposisi solder kasar, dan apa yang tidak dapat dilakukannya? (Bab 2)
2. **RM2.** Rute dan kondisi operasi apa yang memisahkan Sn dari Pb dan pengotor lain? (Bab 3)
3. **RM3.** Berapa perolehan, kadar, dan kebutuhan energi tiap tahap? (Bab 4)
4. **RM4.** Sampai kemurnian berapa pemurnian layak, dan pada skala berapa jawabannya berubah? (Bab 5 dan 6)

## 1.5 Lingkup dan batasan

Batas sistem adalah unit pemurnian dari solder kasar masuk sampai produk dan residu keluar. Unit ditempatkan di bangunan sewa, karena peleburan Pb memerlukan lokasi dengan izin tersendiri (Bab 7.3); angkutan solder kasar antarlokasi belum dihitung. Umur proyek 10 tahun dan tingkat diskonto 12% mengikuti brief. Empat level produk dibandingkan dengan kondisi sekarang (L0, menjual solder kasar):

- **L1**: paduan S-Pb55Sn45 sesuai ISO 9453 (tahap S0–S1).
- **L2**: *crude tin* sekitar 98% Sn (S0–S2).
- **L3v**: Sn ≥99,85% lewat lintasan distilasi vakum kedua (S0–S2 + VD2).
- **L3**: katode Sn ≥99,9% lewat elektrorefining (S0–S3).

Skala acuan ialah 7,5 t solder/bulan. Skala 4,4 t/bulan dipakai sebagai uji bawah. Angka itu diturunkan dari 3.500 t limbah elektronik yang diolah REMIND dalam 20 bulan [@remind2025] dengan anggapan semuanya *board* TV, sehingga merupakan batas atas laju historis.

Tabel 1.2 mencantumkan masukan yang paling menentukan dan belum terukur. Semuanya dapat diperoleh dalam Fase 0 (Bab 6).

**Tabel 1.2.** Asumsi yang menentukan hasil.

| Asumsi | Nilai dasar | Rentang uji | Cara memastikan |
|---|---|---|---|
| p0, bayaran solder kasar sekarang | 55% nilai Sn | 40–70% | Faktur penjualan |
| *Payable* Sn: L1 / L2 / L3v dan L3 | 85 / 93 / 98% LME | 55–90 / 78–96 / 88–99,5% | Kuotasi tertulis untuk dua status produk |
| Kadar Ag / Sb umpan | 0,02 / 0,125% | 0–0,27 / 0–0,20% | Assay ICP-OES tiga sampel |
| Pemulihan pemisah *dross* | 80% | 40–90% | Uji 50–100 kg |
| CAPEX | AACE Kelas 5 [@aacere] | −50% / +100% | Penawaran vendor |

## 1.6 Kontribusi

Kontribusi kajian terletak pada integrasi dan cara memutuskan; unit prosesnya sendiri sudah dikenal [@us938; @us507; @ep409].

1. Jawaban kemurnian dalam bentuk kurva NPV terhadap kadar Sn per skala, lengkap dengan harga Sn impas dan *payable* minimum tiap level (Bab 5).
2. Kehilangan Sn di *dross* Cu₆Sn₅ yang dihitung dari CALPHAD dan data lelehan terbawa, beserta nilai tiap opsi pemulihannya (Bab 3 dan 5).
3. Pemilihan tahap akhir dari assay umpan, dengan anggaran pengotor per unsur yang diuji terhadap spesifikasi produk dan aturan ekspor (Bab 3 dan 4).
4. Aturan bergerbang berbasis nilai informasi yang menyatakan data mana yang dibeli dahulu dan kapan tidak membangun (Bab 6).
