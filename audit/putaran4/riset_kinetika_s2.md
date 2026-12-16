# Riset C2: kinetika distilasi vakum S2 (Sn-Pb), putaran 4

Tanggal riset: 16 Des 2026. Sumber diambil lewat pencarian web dan pembacaan paten/artikel. Beberapa artikel jurnal berbayar (Vacuum 2017, TNMSC 2013, MMTB 2012) hanya terbaca lewat abstrak/cuplikan, dan ditandai. Tingkat keyakinan: T = tinggi (angka terbaca langsung dari sumber primer), S = sedang (dari cuplikan/ringkasan, atau turunan saya dari angka sumber), R = rendah (turunan bertumpuk asumsi atau sumber tidak teridentifikasi tuntas).

## Ringkasan

- Hanya satu kinetika terukur untuk Pb dari lelehan Pb-Sn yang ditemukan: Zhao dkk. 2017 (Vacuum 141:10-14), koefisien perpindahan massa total Pb 2,68e-6 / 5,01e-6 / 1,92e-5 m/s pada 1200/1300/1400 K, 10 Pa, orde-1, dikendalikan campuran penguapan permukaan dan difusi fase cair. Fluks g/cm2.s langsung tidak dilaporkan di cuplikan yang terbaca.
- Perhitungan Hertz-Knudsen-Langmuir (HKL) saya pada 1.255 K memberi alpha efektif sekitar 0,13 (0,11-0,15 untuk gamma 1,2-1,5), jadi pakai 0,13 sebagai nilai pusat dengan rentang 0,05-0,30. Ini alpha "terlumpuk" (permukaan + difusi cair + lapisan Knudsen), bukan alpha murni.
- Dengan alpha efektif 0,13, luas penguapan untuk kaskade multi-tray aliran sumbat adalah sekitar 1,5 m2 per t/hari (0,65-3,9 untuk alpha 0,3-0,05). Satu kolam teraduk sempurna yang langsung ke 1% Pb butuh luas sekitar 15x lebih besar (sekitar 150 m2 untuk umpan 6 t/hari). Ini alasan teknis memakai tray bertingkat.
- Cek silang batch: dengan k Zhao, kedalaman lelehan 1-2 cm menghabiskan Pb dari 48% ke 1% dalam 3,3-6,6 jam, cocok dengan kampanye 7 jam. Kedalaman 10 cm butuh sekitar 33 jam.
- Sumber industri yang kuat: Metallo US 2022/0074022 (VD1 982 °C, 1,2 Pa; VD2 1.049 °C, 0,5 Pa; tiga langkah vakum beroperasi kontinu sekitar 3 tahun tanpa penyumbatan intermetalik). Paten KUST CN101570827B memakai 0,1-0,5 Pa, 10-20 menit, dua tungku (1# 6-6,5 t/hari, 2# 3-3,5 t/hari).
- Nasib minor di VD1 (turunan dari tabel Metallo): Bi hampir semua ikut Pb ke kondensat (tinggal 1-5%), Zn menguap, Sb sebagian besar tinggal di crude tin (sekitar 65-75%), Cu/Ag/Fe/Ni tinggal (sekitar 85-100%), As tinggal sebagian (sekitar 20-40%). As baru benar-benar terusir di 1.473 K / 5 Pa (84%, Mater. Trans. 2018), jadi tidak di 982 °C.
- Cek silang daya: US9540709 450 kW untuk 20-30 t/hari = 15-22,5 kW per t/hari; tungku vendor 100 kW / 6 t/hari = 16,7 kW per t/hari. Sama orde.
- Tidak ditemukan: alpha Pb terukur langsung, luas evaporasi aktual per t/hari, umur tray/elemen grafit, waktu pemanasan/pendinginan, rekomendasi vendor soal operasi kontinu vs kampanye, harga tungku kecil 0,5-2 t/hari, kemampuan tungku 10-30 Pa mencapai 0,5 Pa.
- Operasi per kampanye (start-stop) tidak punya bukti industri bersumber; semua bukti umur panjang berasal dari operasi kontinu. Risiko start-stop pada dokumen ini adalah penilaian teknik saya (ditandai), bukan temuan sumber.

## 1. Laju penguapan Pb dari lelehan Pb-Sn

| Besaran | Nilai | Kondisi | Sumber | Keyakinan |
|---|---|---|---|---|
| Koefisien perpindahan massa total Pb, k | 2,68e-6 m/s (1200 K); 5,01e-6 m/s (1300 K); 1,92e-5 m/s (1400 K) | Pb-Sn cair, 10 Pa, orde-1 terhadap konsentrasi Pb, kendali campuran penguapan + difusi cair; transport fase uap tidak membatasi. Komposisi paduan dan geometri wadah tidak terbaca. | Zhao, Yang, Nan, Yang, Liu, Xu, Vacuum 141 (2017) 10-14, doi:10.1016/j.vacuum.2017.03.004; https://www.sciencedirect.com/science/article/abs/pii/S0042207X16310338 | S-T (angka dari abstrak, dua listing; isi paper tidak terbaca) |
| Energi aktivasi semu Pb (Zhao) | Nilai paper tidak terbaca. Turunan saya dari tiga k: 81 kJ/mol (1200-1300 K), 203 kJ/mol (1300-1400 K), 138 kJ/mol (1200-1400 K) | Kemiringan tidak lurus, jadi k pada 1255 K saya interpolasi log-linear dari dua titik terdekat | Turunan dari data di atas | R |
| k Pb pada 1.255 K | 3,78e-6 m/s (interpolasi) | Titik desain | Turunan | S |
| Fluks Pb terukur-ekivalen pada 1.255 K | 48% berat Pb: 54 kg/m2.jam (1,5e-3 g/cm2.s). 1% berat Pb: 0,94 kg/m2.jam (2,6e-5 g/cm2.s) | J = k.C_Pb, dengan rapat massa lelehan saya taksir 8.300 kg/m3 (48% Pb) dan 6.900 kg/m3 (1% Pb) | Turunan dari k Zhao | R-S |
| Rezim pengendali | Campuran penguapan permukaan + perpindahan massa cair; tahap cair dominan pada kondisi uji | 1200-1400 K, 10 Pa | Zhao 2017 (di atas) | S |
| Pemisahan termodinamika | Sn dalam uap 0,085 wt% pada 1173 K, 20 menit; model MIVM cocok dengan eksperimen | 1173-1273 K, 20-80 menit, 20 Pa | Kong dkk., Metall. Mater. Trans. B 2012, doi:10.1007/s11663-012-9726-3 | T (abstrak) |
| Laju penguapan terhitung (MIVM modifikasi) | Pb orde 1e-1 sampai 1e1 (satuan tidak terbaca), 1e4-1e6 kali lebih besar dari Sn | 1173, 1273, 1373 K, sistem Pb-Sn, Ag-Pb | Mater. Res. Express 2021, doi:10.1088/2053-1591/ac1001 | S (satuan tidak jelas, jangan dipakai tanpa cek) |
| Kinetika paduan Sb-Pb-Ag (analog) | Orde-1, kendali perpindahan massa terutama fase cair; Ea semu 150-280 kJ/mol | Distilasi vakum Sb-Pb-Ag | Korolev dkk., https://vst.susu.ru/metallurgy/article/view/7142 | S |
| k total Pb, Sb, Sn pada paduan Sb-Pb-Sn (analog) | sekitar (2,8-13,8)e-7 m/s | 823-1073 K, 13,3 Pa; satu cuplikan pencarian, makalah tidak diidentifikasi | Cuplikan hasil pencarian, sumber Rusia | R |
| Alpha (koefisien penguapan) umum | Alpha terukur umumnya < 1; galat 50% mudah muncul antar laboratorium (Langmuir vs Knudsen) | Review umum logam | Pound, J. Phys. Chem. Ref. Data 1972, https://srd.nist.gov/jpcrdreprint/1.3253096.pdf | S |
| Faktor 1,66 untuk penguapan lemah | Koefisien HK menjadi 1,66 pada formulasi teori kinetik penguapan lemah (konvensi berbeda dari alpha=1) | Logam murni, teori | Metall. Mater. Trans. A 2012, doi:10.1007/s11661-012-1464-2 | R (cuplikan; jangan dicampur dengan alpha) |
| Efek jarak evaporator-kondensor | Tidak ditemukan nilai terukur. Untuk Pb-Sn, Zhao melaporkan transport fase uap tidak membatasi di 10 Pa | | Zhao 2017 | S |
| Jalan bebas rata-rata gas pada 1.255 K | 2,7 cm pada 1,2 Pa; 3,2 mm pada 10 Pa (diameter keras 3,5 Å asumsi saya) | Hitungan saya | Turunan | S |
| Waktu tinggal dan kondisi industri KUST | 10-20 menit tiap tahap, 1# tungku 1.100-1.150 °C, 2# tungku 1.200-1.250 °C, kedua 0,1-0,5 Pa. Pb dalam crude tin 2,94% menjadi 0,028% (contoh 1) | Umpan 20 t (Pb 66,9%, Sn 26,4%, Sb 6,3%) | CN101570827B, https://patents.google.com/patent/CN101570827B/zh | T |
| Deep removal Pb dari crude tin | Sisa Pb di bawah 0,01% setelah dua distilasi; Pb overhead > 99,5% | Dikutip sebagai prior art Jia dkk. | Jia, Yang, Liu, TNMSC 23(6) 2013 1822-1831 (http://tnmsc.csu.edu.cn/EN/Y2013/V23/I6/1822), via kutipan di US12060626B2 | R-S (abstrak asli tidak terbaca) |

### Perhitungan HKL (langkah)

Rumus: J_Pb = alpha . gamma_Pb . x_Pb . p*_Pb . sqrt(M_Pb / (2 pi R T)), T = 1.255 K, M_Pb = 0,2072 kg/mol, R = 8,314 J/mol.K.

1. Tekanan uap Pb murni: lg p = -10130/1255 - 0,985 . lg(1255) + 13,28 = -8,0717 - 3,0522 + 13,28 = 2,156, jadi p* = 143 Pa. (Cek: pada 1.273 K rumus yang sama memberi 184 Pa.)
2. Faktor kinetik: sqrt(0,2072 / (2 pi . 8,314 . 1255)) = 1,778e-3 s/m. Fluks massa maksimum (alpha = gamma = x = 1): 143 x 1,778e-3 = 0,2547 kg/m2.s = 1,229 mol/m2.s = 917 kg/m2.jam = 2,5e-2 g/cm2.s.
3. Fraksi mol Pb: x = (w/207,2) / (w/207,2 + (100-w)/118,71). Pada 48% berat: x = 0,346. Pada 1% berat: x = 0,00575.
4. Fluks ideal (alpha = 1) dengan gamma_Pb = 1,2 / 1,35 / 1,5:

| x_Pb | gamma | J (kg/m2.jam) | J (g/cm2.s) |
|---|---|---|---|
| 0,346 (48% berat) | 1,2 | 381 | 1,06e-2 |
| 0,346 | 1,35 | 428 | 1,19e-2 |
| 0,346 | 1,5 | 476 | 1,32e-2 |
| 0,00575 (1% berat) | 1,2 | 6,3 | 1,76e-4 |
| 0,00575 | 1,35 | 7,1 | 1,98e-4 |
| 0,00575 | 1,5 | 7,9 | 2,2e-4 |

5. Bandingkan dengan fluks terukur-ekivalen Zhao (butir atas): 54 kg/m2.jam (48%) dan 0,94 kg/m2.jam (1%).
   - alpha_eff (48%) = 54 / 381-476 = 0,11-0,14 (gamma 1,5 sampai 1,2; 0,127 pada 1,35).
   - alpha_eff (1%) = 0,94 / 6,3-7,9 = 0,12-0,15 (0,132 pada 1,35).
   - Keduanya sama karena k orde-1 dan gamma dianggap konstan.
6. Tafsir: alpha_eff 0,13 menyerap tiga hal sekaligus: hambatan fisik permukaan, tahanan difusi dalam lelehan (dominan pada kondisi Zhao), dan lapisan Knudsen/fluks balik. Catatan fisik: tekanan uap Pb di permukaan pada 48% = 0,346 x 1,35 x 143 = 67 Pa, jauh di atas tekanan ruang 1,2 Pa; jalan bebas Pb pada 67 Pa sekitar 0,5 mm, jadi dekat permukaan uap bersifat viskos dan HKL tanpa fluks balik melebihkan fluks. Angka 0,13 tidak boleh dibaca sebagai alpha murni.
7. Keterbatasan: komposisi paduan, geometri, dan kedalaman lelehan di paper Zhao tidak terbaca; uji pada 10 Pa, bukan 1,2 Pa; k diinterpolasi antara 1200 dan 1300 K. Keyakinan alpha_eff: R-S.

## 2. Geometri tungku vakum kontinu Pb-Sn

| Besaran | Nilai | Kondisi | Sumber | Keyakinan |
|---|---|---|---|---|
| Tungku "vacuum refining furnace" laminasi evaporator (KUST; pemegang paten tidak diverifikasi) | Banyak evaporator cakram bertumpuk dan bertingkat, pemanas grafit sampai 450 kW; kapasitas 20-30 t/hari Pb-Sn; vakum ≤ 10 Pa | Contoh 1-4; Pb dalam timah keluaran dari 5-7% (contoh 2) sampai ≤ 0,001% (contoh 3); Pb sisa dapat < 5 ppm; jumlah tray, luas, kedalaman, waktu tinggal tidak dinyatakan | US9540709B2, https://patents.google.com/patent/US9540709B2/en | T (angka tertulis); geometri tidak ditemukan |
| Cek daya spesifik | 450 kW / 20-30 t/hari = 15-22,5 kW per t/hari. Vendor: 100 kW / 6 t/hari = 16,7 kW per t/hari | | Turunan | S |
| Tungku distilasi internal-panas kontinu | 1 tray umpan + 6 tray tipe II (dasar miring 5-10°, tutup gelembung) + 7 tray tipe III (miring 2-5°); pemanas grafit (radiasi); vakum sekitar 10 Pa; setpoint 973-1.273 K; reflux lewat kolam umpan. Throughput, luas, kedalaman tidak dinyatakan | Contoh uji Zn, Pb-Sn-Sb: Sn 99,95% dan Pb kasar 99% | CN107523696B, https://patents.google.com/patent/CN107523696B/zh | T (struktur); angka kapasitas tidak ditemukan |
| Kolom tray grafit klasik | Tiga tray pada gambar; kondensor 400 °C (di atas titik leleh Pb 327 °C, jadi kondensat cair mengalir keluar); ukuran, kedalaman, kapasitas tidak dinyatakan | Pemurnian Sn dari Pb dan Bi | US3948495, https://patents.google.com/patent/US3948495 | T (kondensor), lainnya tidak ditemukan |
| Kapasitas dan umpan KUST dua tungku | 1# tungku 6-6,5 t/hari, 2# tungku 3-3,5 t/hari; satu umpan 20 t; jumlah lapis tray dan luas tidak dinyatakan | 0,1-0,5 Pa, 10-20 menit | CN101570827B (URL di atas) | T |
| Uji industri 50 t, semi-industri 20 t | Vakum < 10 Pa, 1.000-1.200 °C; Pb removal > 92% dan Bi > 99% (50 t); Pb 85% dan Bi 98% (20 t); peralatan "kontinu internal-panas" terkait CN107523696B (kaitan lewat daftar pustaka, keyakinan S) | Crude tin 17,8 t masuk, residu 13,4 t (20 t); 48,0 t masuk, residu 38,9 t (50 t); crude Pb 0,051% dan Bi 0,33% (20 t) | Yang, Pang, Kong dkk., Green Mining and Metallurgy 2023(1) 21-32, doi:10.19610/j.cnki.cn11-4011/tf.2023.01.004 | S (tabel PDF terbaca dengan ekstraksi teks yang kacau; angka kolom bisa tertukar) |
| Tungku Metallo VD1 | Umpan sekitar 72 t/hari (stream 6) pada 982 °C, 1,2 Pa; neraca massa tabel paten tidak menutup (overhead 61,8 + bottoms 24,8 t/hari tidak sama dengan umpan 72), jadi gunakan hanya sebagai orde besar | Operasi kontinu sekitar 3 tahun tanpa penyumbatan | US20220074022A1, https://patents.google.com/patent/US20220074022A1/en | S |
| Luas evaporasi per t/hari | Tidak ditemukan dari sumber mana pun. Turunan saya (alpha_eff 0,13): 1,5 m2 per t/hari untuk kaskade aliran sumbat (rentang 0,65-3,9 untuk alpha 0,3-0,05) | Basis: umpan 6 t/hari, Pb 2,88 t/hari (33,3 g/s), rata-rata log fluks dari 48% ke 1% | Turunan, bagian "Usulan" | R |
| Kedalaman lelehan, waktu tinggal industri | Tidak ditemukan (hanya waktu tinggal 10-20 menit pada tungku KUST bersuhu 1.100-1.250 °C dan 0,1-0,5 Pa). Cek silang batch dari k Zhao: kedalaman 1 / 2 cm memberi 3,3 / 6,6 jam untuk 48% ke 1% pada 1.255 K | | Turunan | R |
| Kapasitas 0,5-2 t/hari dan harga | Tidak ditemukan | | | |

## 3. Nasib unsur minor di distilasi vakum Sn-Pb

Data kunci adalah tabel komposisi Metallo US20220074022A1 (stream 6 = umpan VD1, stream 7 = overhead Pb, stream 8 = bottoms Sn, stream 12 dan 13 = overhead dan bottoms VD2). Dalam wt%:

| Unsur | Umpan VD1 | Overhead VD1 | Bottoms VD1 | Overhead VD2 | Bottoms VD2 |
|---|---|---|---|---|---|
| Pb | 73,12 | 99,54 | 1,006 | 37,86 | 0,0011 |
| Sn | 25,87 | 0,10 | 96,31 | 47,71 | 99,46 |
| Sb | 0,801 | 0,223 | 1,980 | 13,0 | 0,38 |
| Bi | 0,0326 | 0,0425 | 0,0014 | 0,0189 | 0,0004 |
| As | 0,0871 | 0,0746 | 0,0700 | 0,39 | 0,0178 |
| Cu | 0,0038 | 0,0000 | 0,0122 | 0,0000 | 0,0028 |
| Ag | 0,0500 | 0,0031 | 0,1400 | 0,056 | 0,0029 |
| Zn | 0,0013 | 0,0018 | 0,0001 | 0,0000 | 0,0000 |
| Fe | 0,0004 | 0,0000 | 0,0015 | 0,0000 | 0,0019 |
| Ni | 0,0009 | 0,0000 | 0,0028 | 0,0000 | 0,0025 |

Keyakinan angka tabel: T (dibaca dari paten, tetapi dari satu cuplikan teks; kolom mungkin salah ketik). Umpan VD2 bukan stream 8 langsung, karena di antaranya ada pendinginan dan kristalisasi (aliran keluar VD1 sekitar 562 °C, dikendalikan sekitar 450 °C sebelum pemurnian), sehingga retensi di VD2 tidak bisa diturunkan dari tabel ini.

Fraksi unsur yang tinggal di bottoms VD1 (turunan saya): retensi = (C_bottoms / C_umpan) / (C_Sn,bottoms / C_Sn,umpan), dengan Sn dianggap tertinggal 100% (faktor 3,72). Penutupan neraca (bottoms + overhead) terhitung 0,80-1,03, jadi ada ketidakpastian.

| Unsur | Tinggal di crude tin (VD1) | Penutupan neraca | Catatan |
|---|---|---|---|
| Pb | 0,4% | 1,00 | Target 1% Pb tercapai |
| Bi | 1,2% | 0,97 | Bi ikut Pb ke kondensat; Yang 2023: Bi removal > 99% pada 1.000-1.200 °C, < 10 Pa |
| Zn | 2% | 1,03 | Menguap; Zn juga memicu busur listrik antar elektroda (US12060626) |
| Sb | 66-76% | 0,87 | Tinggal terbanyak di tin; US11839938: bottoms memuat "majoritas" Sb |
| As | 22-40% | 0,84 | Paten: "signifikan" As tinggal di bottoms. Pada 1.473 K, 5 Pa, 35 menit: As turun 84% (Mater. Trans. 2018) |
| Ag | 75-95% | 0,80 | Tinggal di tin; dikeluarkan kemudian lewat kristalisasi/langkah lain |
| Cu | 86-100% | 0,86 | Tidak menguap; pendinginan dan skim di hilir |
| Fe, Ni | sekitar 85-100% | | Tidak menguap |

Sumber pendukung: 
- US12060626B2 (https://patents.google.com/patent/US12060626B2/en): Pb jadi pembawa yang menarik Sb dan Ag ke uap; Sb sebagian tinggal; As kebanyakan overhead di langkah d (setelah VD1) dan sedikit tinggal; In menguap ke residu distilasi; Cu dibatasi umpan 2-450 ppm karena intermetalik; Zn dibatasi 0,10% umpan; Bi hanya disebut sebagai pengotor tanpa perilaku. Keyakinan S.
- US11839938B2 (https://patents.google.com/patent/US11839938B2/en): pada 982 °C dan 1,2 Pa; Bi "mungkin relatif mudah menguap"; bottoms memuat mayoritas Sb. Keyakinan S.
- Mater. Trans. 59(2) 2018 (https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en): As 0,25% turun ke 0,04% pada 1.473 K, 5 Pa, 35 menit (84% removal), residu Sn 98,67%, hasil langsung Sn 97,60%; di atas 1.473 K Sn mulai menguap. Pb, Sb, Bi hanya dilaporkan di umpan (Pb 5,2-5,3%, Sb 0,50-0,71%, Bi 0,27-0,36%). Keyakinan T.
- Satu hasil pencarian x-mol (judul artikel tidak teridentifikasi; https://www.x-mol.com/paper/1511956693923192832): Pb, Bi, Zn terusir efektif dari crude tin, tetapi koefisien pemisahan efektif As dan Sb "jauh lebih kecil dari nilai hitung" (artinya As dan Sb lebih sulit lepas dari prediksi termodinamika); 150 menit menaikkan Sn residu dari 91,55% ke 96,18%. Keyakinan R.
- Yang dkk. 2023 (Green Mining & Metallurgy): Sn-Pb dan Sn-Bi mudah dipisah; beta jauh lebih kecil dari 1. Residu di uji industri Pb 0,0015-0,003% dan Bi 0,001-0,0023% (kolom bisa tertukar). Keyakinan S.

Bi dan As ikut Pb ke kondensat? Bi: ya, hampir seluruhnya (sekitar 95-99% ke kondensat; sifat uapnya dekat Pb, jadi tidak ada pemisahan Bi dari Pb di tahap ini). As: sebagian (sekitar 60-80% ke uap pada 982 °C berdasarkan tabel, dengan ketidakpastian besar); jangan mengandalkan penyisihan As di S2. Sb: penyisihan parsial saja di VD1 (sekitar 25-35%), VD2 membuang lebih banyak (overhead VD2 13% Sb pada aliran kecil 3,6 t/hari).

## 4. Masalah operasi per kampanye (start-stop)

| Butir | Temuan | Sumber | Keyakinan |
|---|---|---|---|
| Operasi kontinu industri | Tiga langkah vakum Metallo berjalan kontinu sekitar 3 tahun tanpa penyumbatan atau kemacetan intermetalik | US20220074022A1, US11839938B2 | T |
| Risiko intermetalik | Risiko naik saat Pb rendah dan suhu rendah; paten mempertahankan sisa Pb minimal 0,10% di bottoms; suhu tinggi mengurangi penumpukan intermetalik di dinding | US20220074022A1, US12060626B2 | S |
| Risiko elektrik | Busur listrik (dipicu uap Zn) merusak elektroda dan membakar dinding tungku, bisa menyebabkan shutdown | US12060626B2, US11839938B2 | S |
| Padatan di dinding | Padatan menempel pada peralatan dan dapat memaksa shutdown (konteks pembuka paten) | US11839938B2 | S |
| Kondensor | Kondensor 400 °C (di atas titik leleh Pb) membuat kondensat cair dan mengalir keluar. Satu studi lab lama memakai liner yang bisa dilepas untuk mengupas kondensat | US3948495; hasil pencarian atas studi lab | S-R |
| Pemanas grafit | Kabel arus dilindungi tabung grafit atau kuarsa untuk membatasi efek uap dan kondensat | Cuplikan pencarian atas paten tungku kontinu (US4045006 dan sejenisnya, tidak dibaca penuh) | R |
| Umur krusibel, tray, elemen grafit; interval pembersihan kondensor; kebocoran seal akibat siklus termal; waktu pemanasan dan pendinginan dari dingin | Tidak ditemukan angka bersumber | | |
| Vendor menyarankan operasi kontinu? | Tidak ditemukan pernyataan vendor. Paten dan makalah KUST menggambarkan tungku sebagai kontinu (CN107523696B, Yang 2023 "continuous vacuum volatilization equipment") | CN107523696B, Yang 2023 | S |

Penilaian teknik saya (bukan temuan sumber), perlu diverifikasi vendor: pada operasi kampanye, lelehan Pb-Sn akan membeku di tray saat pendinginan (eutektik 183 °C), grafit mengalami siklus termal 3x per bulan, seal vakum dan elemen pemanas mengalami siklus panas-dingin, dan Pb yang membeku di kondensor perlu dilelehkan atau dikeruk. Minta vendor menjamin jumlah siklus termal grafit dan seal.

## 5. Pompa vakum 0,1-0,5 Pa dan harga

| Besaran | Nilai | Kondisi | Sumber | Keyakinan |
|---|---|---|---|---|
| Vakum yang dipakai tungku Pb-Sn industri | CN101570827B: 0,1-0,5 Pa; Metallo VD2: 0,5 Pa, VD1 1,2 Pa; US9540709B2 dan Yang 2023: ≤ 10 Pa | | paten-paten di atas | T |
| Pompa tidak disebut | US9540709B2: hanya "vacuum extraction device"; CN107523696B: pompa di dasar tungku, sekitar 10 Pa | | | T |
| Harga booster Roots (bekas/rekondisi) | Edwards QMB250: US$4.495; QMB1200F: US$10.995 | Harga daftar dealer | https://www.idealvac.com | S-R |
| Pompa backing vane rotary | Leybold D16B: US$9.452,86 | Harga daftar dealer | https://www.idealvac.com | S-R |
| Sistem lengkap | Leybold Sogevac SV630B + blower RUVAC WH4400FC: US$63.657,46 (stok habis) | Harga daftar | https://www.idealvac.com | S-R |
| Sistem difusi + rotary skala lab | Sistem MICROtorr 11D: US$9.462,11; tekanan akhir sekitar 1e-4 Torr (0,013 Pa) | Skala laboratorium | https://www.idealvac.com | R untuk skala tungku |
| Apakah tungku vendor biasa (10-30 Pa) bisa mencapai 0,5 Pa | Tidak ditemukan. Penilaian teknik: 10-30 Pa biasanya cukup dengan satu Roots + vane rotary; 0,5 Pa pada beban uap Pb dan kebocoran tungku grafit biasanya butuh booster Roots dua tingkat atau pompa difusi/oil booster dan laju bocor lebih rendah. Minta vendor menjamin tekanan kerja (bukan tekanan akhir kosong) pada 982 °C dan 1.049 °C | | | R |

## Usulan parameter untuk model

| Parameter | Nilai pusat | Rentang | Dasar | Keyakinan |
|---|---|---|---|---|
| alpha efektif HKL (terlumpuk, luas permukaan lelehan geometrik) | 0,13 | 0,05-0,30; batas atas fisik 1,0 | Turunan dari k Zhao 2017 pada 1.255 K, gamma 1,2-1,5 | R-S |
| Luas penguapan, kaskade multi-tray aliran sumbat, umpan 6 t/hari (Pb 2,88 t/hari) | 1,5 m2 per t/hari (sekitar 9 m2 untuk 6 t/hari) | 0,65-3,9 m2 per t/hari (alpha 0,3 sampai 0,05) | Rata-rata log fluks 48% ke 1%, gamma 1,35 | R |
| Luas satu kolam teraduk sempurna langsung ke 1% Pb (kenapa perlu tray) | 38,7 g/s / 0,257 g/m2.s = sekitar 150 m2 (alpha 0,13) | 65 m2 (alpha 0,3) sampai 390 m2 (alpha 0,05) | Fluks pada x = 1% | R |
| Luas per kampanye (976 kg Pb dalam 7 jam = 38,7 g/s) | 10,4 m2 | 4,5-27 m2 (alpha 0,3 sampai 0,05) | Turunan | R |
| Kedalaman lelehan (cek batch dari k) | 1-2 cm | 3,3-6,6 jam untuk 48% ke 1% pada 1.255 K; 5 mm: 1,7 jam; 10 cm: 33 jam | t = (h/k) ln(rasio Pb/Sn 48% ke 1%), rasio = 91 | R |
| Daya spesifik | 15-22 kW per t/hari | | US9540709B2 vs vendor | S |
| Partisi VD1 (982 °C, 1,2 Pa), fraksi yang tinggal di crude tin: Sb | 70% | 60-85% | Tabel Metallo | S-R |
| Bi | 3% | 1-5% | Tabel Metallo; Yang 2023 | S |
| As | 35% | 20-60% | Tabel Metallo; Mater. Trans. 2018 | R |
| Zn | 2% | 0-5% | Tabel Metallo | S |
| Ag | 85% | 75-100% | Tabel Metallo | S-R |
| Cu | 90% | 85-100% | Tabel Metallo | S |
| Fe, Ni | 100% | | Tabel Metallo | S |
| Pb di crude tin | 1% (titik desain), kondensat Pb 99,5% berisi Bi, Sb, As kecil | | Tabel Metallo (overhead 99,54% Pb) | T |
| Vakum kerja yang realistis | 1,2 Pa (VD1), 0,5 Pa (VD2) | 0,1-0,5 Pa dipakai paten KUST | | T |
| Umur krusibel/tray grafit | Tidak ada angka bersumber. Perlakukan sebagai asumsi dan analisis sensitivitas; mintakan jaminan vendor (jam operasi dan jumlah siklus termal). Operasi per kampanye (3 siklus per bulan) diperkirakan lebih berat bagi grafit dan seal daripada operasi kontinu, tetapi ini penilaian, bukan data | | | tidak ditemukan |

Catatan penggunaan: alpha_eff 0,13 menyerap tahanan difusi cair pada kondisi uji 10 Pa dan kedalaman yang tidak diketahui. Jangan menyebutnya "alpha Pb" tanpa kualifikasi. Bila model ingin mengklaim luas tray tertentu, tulis sebagai turunan dengan rentang, bukan sebagai data vendor.

## Tidak ditemukan

- Alpha (koefisien penguapan/kondensasi) Pb cair yang dilaporkan langsung; hanya review umum (alpha < 1) dan formulasi teori.
- Fluks Pb terukur (g/cm2.s atau kg/m2.jam) pada 1-20 Pa dan 900-1.100 °C: hanya k total Zhao 2017 (abstrak). Isi makalah Zhao 2017 (komposisi, geometri, Ea) tidak terbaca (halaman berbayar, 403).
- Abstrak Jia dkk. 2013 (TNMSC) tidak terbaca; hanya kutipan sekunder. Makalah Kong dkk. 2012 (MMTB) hanya abstrak.
- Publikasi Dai Yongnian tentang kinetika Pb-Sn: hanya buku "Vacuum Metallurgy of Nonferrous Metals" (Dai dan Yang, 2000) yang muncul sebagai kutipan; tidak terbaca.
- Pengaruh jarak evaporator-kondensor terukur untuk Pb-Sn.
- Luas penguapan aktual per t/hari, kedalaman lelehan, jumlah tray tungku industri (hanya jumlah tray tungku CN107523696B: 1+6+7).
- Tungku kecil 0,5-2 t/hari dan harganya.
- Umur tray/krusibel grafit, elemen pemanas grafit, seal vakum; interval pembersihan kondensor; waktu pemanasan dan pendinginan dari dingin; rekomendasi vendor soal operasi kontinu.
- Data residu crude tin industri yang mencantumkan Sb/Bi/As secara terpisah dari paten (selain tabel Metallo dan Yang 2023).
- Harga tungku vakum Pb-Sn lengkap; harga pompa khusus tungku Pb-Sn (hanya harga daftar dealer pompa umum); bukti tungku vendor 10-30 Pa mencapai 0,5 Pa.
