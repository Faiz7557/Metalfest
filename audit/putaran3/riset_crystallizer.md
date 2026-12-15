# Riset L3b: continuous crystallizer sebagai pengganti electrorefining

Tanggal riset: 2026-12-16. Aturan: angka hanya dengan sumber; "inferred" = hitungan saya dari angka sumber. Kutipan maks 15 kata.

Catatan akses: Google Patents, freepatentsonline, LME contract page, techniques-ingenieur, CNIPA/CIPO gagal difetch (503/403/429). Isi halaman itu TIDAK ditebak. Teks US 2022/0074022 A1 diperoleh dari PDF publikasi (text layer, diekstrak lokal) sehingga nomor paragraf valid. US 11,913,091 B2 hanya dibaca halaman depan (gambar) plus ringkasan hasil pencarian; badan teksnya belum terbaca.

## Temuan kunci (baca dulu)

1. Kristalizer Metallo BUKAN pemurni Pb untuk produk akhir. Fungsinya membuang Ag (dan Pb pelarutnya) dari bottom VD1, SEBELUM VD2. Produk kristal masih Pb 0,24% sehingga masih perlu VD2 (US 2022/0074022 A1, Tabel 5, [0219]-[0220]).
2. Kristalizer Yunnan (literatur Cina) didesain untuk umpan Pb >15% (bukan ~1%): produk Pb <0,04%, Bi <0,015%, tail ~32% Pb (baike.mysteel.com). Umpan kita (~1% Pb) di luar rezim desain; untuk Pb 1% Metallo hanya mencapai ~0,24% dalam dua kristalizer 12 zona.
3. Cu: dalam data Metallo Cu terkonsentrasi di drain cair, dan drain Cu-tinggi justru dikembalikan ke pra-perlakuan, bukan ke VD ([0143], [0216]). Recycle tail ke VD2 akan mengakumulasi Cu dan Ag (inferred).
4. Spesifikasi LME Sn99.85 hanya mencantumkan Sn, Al, As, Bi, Cd, Cu, Fe, Pb, Sb, Zn, total (tidak ada Ag, S, Ni+Co di lembar LME).

## 1. Kinerja kristalizer untuk umpan kaya Sn

**Metallo (US 2022/0074022 A1, aplikasi Metallo Belgium, Coletti et al., pub. 10 Mar 2022):**
- Kristalizer dirujuk sebagai langkah opsional setelah VD1 (step 300, bottom 8 diumpan ke 300) untuk memisahkan "silver-enriched liquid drain" dari "tin-enriched product" ([0066], [0130], [0132]).
- Rentang Pb umpan kristalizer: 0,1 sampai 20,0 %wt, makin rendah makin baik; opsi sampai "at most 1.50 % wt" ([0134], [0136]). Pb berfungsi sebagai pelarut Ag; komposisi drain mendekati eutektik 38,1/61,9 Pb/Sn ([0135]).
- Rasio Pb:Ag umpan minimal 3 (pref. 7) ([0137]); Ag umpan 10 ppm sampai 0,85 % ([0138]); Sb umpan min 0,1 % ([0139]).
- Contoh operasi ([0212]-[0217]): dua kristalizer silinder miring, masing-masing 12 zona suhu (0-11), screw internal; umpan masuk zona 3 pada ~210 C; zona 3 ke 11 naik 230-250 C (ujung kristal); zona 0 dinaikkan ~220 C agar tidak ada padatan di bilah screw. Kristal kristalizer 1 masuk zona 3 kristalizer 2; drain kristalizer 2 dikembalikan ke umpan kristalizer 1. Jadi 2 kristalizer x 12 zona (24 zona; jumlah "stage" ekuivalen tidak dinyatakan).
- Hasil (Tabel 5, [0217]; pembacaan kolom dari teks hasil ekstraksi PDF, confidence medium): drain 9 sekitar 1,3 t/hari: Pb 16,5 %, Sn 79,5 %, Ag 2,8 %, Cu 0,29 %, Sb 0,40 %. Produk kristal 10 sekitar 27,0 t/hari: Pb 0,2387 %, Sn 97,05 %, Sb 2,1 %, Ag 0,0100 %, Cu 0,0014 %, Bi 0,0010 %.
- Umpan (Tabel 3, bottom VD1, 24,8 t/hari; [0208]): Pb 1,0055 %, Sb 1,98 %, Sn 96,31 %, Ag 0,14 %, Cu 0,0122 %, Bi 0,0014 % (pembacaan kolom medium). VD1: 982 C, 0,012 mbar (1,2 Pa), kontinu, 3 tahun tanpa penyumbatan ([0208]-[0209]). Ini identik dengan kondisi S2 kita.
- Hitungan inferred dari Tabel 3/5: fraksi umpan ke drain sekitar 4,6 % massa (1,3 dari 28,3 t/hari, termasuk recycle bottom ke-3); Pb umpan gabungan sekitar 1,0 %; Sn hilang ke drain sekitar 3,8 % dari Sn masuk (1,03 dari ~27,3 t/hari); reduksi Pb dari ~1,0 ke 0,24 % (sekitar 76 %).
- Pb 0,24 % tidak memenuhi LME (Pb maks 0,050 %). Metallo lanjut ke VD2 (1049 C, 0,5 Pa) yang menghasilkan bottom Pb 0,0011 % (Tabel 7, [0219]-[0220]; medium).

**Yunnan-type electrically heated continuous crystallizer (sumber Cina, sekunder):**
- Umpan: Pb >15 %, Bi <1 %, atau Pb/Bi >6. Produk: Pb <0,04 %, Bi <0,015 %. Tail (solder kasar): Pb ~32 %. Rasio drag/slag 2-3 %, Sn recovery 99,8 %. Sumber: https://baike.mysteel.com/doc/view/47760.html (entri ensiklopedia, confidence low-medium, tanpa kutipan primer).
- Paten CN85107356A (1985, dilaporkan via ringkasan pencarian, halaman tidak berhasil difetch): direct recovery Sn 96-97 %, Pb 97-98 %; satu contoh Sn produk Pb 0,037 %. Confidence low (ringkasan sekunder).
- Proyek Yunnan Tin/KUST 2022 "centrifugal liquation - directional oxidation - continuous crystallization - vacuum volatilization": removal impurities >99 %, Sn direct recovery naik 6,5 % (tak jelas poin atau relatif), slag rate turun 38,95 % ([cnmn.com.cn id=436455](https://www.cnmn.com.cn/ShowNews1.aspx?id=436455)). Tidak ada angka per langkah kristalisasi.
- Paper Green Mining & Metallurgy 2023 (enfijournals.enfi.com.cn/lsky/article/pdf/20230104; hanya ringkasan hasil pencarian, PDF timeout): kristalisasi kontinu dipakai untuk menghilangkan Ag; vakum untuk Pb dan Bi; produk 99,99 % Sn. Ini berarti urutan Cina memakai VAKUM untuk Pb/Bi setelah kristalizer, kebalikan dari L3b.

## 2. Perilaku Cu, Ag, Sb, As, Bi, Fe

- Ag: pergi ke drain cair, bersama Pb. Drain 2,8 % Ag vs produk 0,0100 % (Tabel 5, medium). Abstrak US 11,913,091 B2 (WO2020/157167, halaman depan terbaca): drain Pb 6,0-30,0 %, Sn 70-91 %, Ag 0,75-5,00 %, Sb >=0,24 %. Kandidat penting: untuk umpan kita Ag 0,05 %, kristalizer memang efektif membuang Ag ke tail.
- Cu: drain mengandung Cu 0,05-0,6 % (abstrak US 11,913,091 B2) dan 0,29 % (Tabel 5); produk 0,0014 %. Cu terkonsentrasi di tail. Metallo mengembalikan drain kristalizer 2 yang tinggi Cu ke langkah pra-perlakuan (dross Cu) ([0143], [0216]) dan memakai sulfur di pra-perlakuan sebelum VD1 ([0207]; Cu umpan VD1 turun dari 3,0 % ke 0,0122 %, [0205], Tabel 3).
- Konfirmasi "Cina menghilangkan Cu dengan sulfur sebelum kristalizer": TIDAK terkonfirmasi oleh sumber saya. Ringkasan paper KUST 2023 menyebut oksidasi untuk Cu/Ni/Sb (bukan sulfur). Batas Cu umpan kristalizer: tidak ditemukan dalam sumber mana pun.
- Sb: sebagian besar tetap bersama Sn di kristal; Sb menaikkan titik leleh kristal dan mempertegas pemisahan ([0140], [0217]). Sb produk 2,1 % vs drain 0,40 %. Sb tidak dibuang oleh kristalizer; dibuang oleh VD2.
- As: Tabel 5 (medium): produk ~0,068 %, drain ~0,11 %; hampir tidak terpisah. Abstrak 11,913,091: drain As 0,05-0,5 %.
- Bi: Tabel 5 produk 0,0010 %, drain 0,0079 %; umpan sudah rendah (0,0014 %). Bi mengikuti Pb ke drain secara kualitatif (mysteel: Pb/Bi >6). Tidak ada data Bi untuk umpan tinggi.
- Fe: Tabel 5 produk 0,0016 %, drain 0,0012 % (medium); tak terpisah (kadar sangat rendah).
- Akumulasi bila tail didaur ke S2: Metallo sendiri hanya sesekali (temporarily) mendaur drain ke VD1 saat Pb berlebih, untuk menaikkan faktor konsentrasi Ag ([0142], [0216]); Cu didaur ke pra-perlakuan. Pada rancangan kita (tail ke S2 tanpa buangan Ag/Cu) Ag, Cu berakumulasi tanpa batas karena VD tidak membuang Ag/Cu ke overhead (inferred; kecuali ada purge). Perlu purge drain atau Ag recovery. Dalam Tabel 7, overhead VD2 membawa Ag 0,056 % (medium), jadi sebagian Ag memang lewat overhead VD2.

## 3. Energi, throughput, ukuran, biaya

- Energi: 40-100 kWh/t粗锡 (mysteel; low-medium). Terhadap target kita 2,6 t/bulan, itu 104-260 kWh/bulan (inferred), sepele dibanding electrorefining.
- Throughput unit: 5-30 t/hari per unit tergantung model (mysteel). Skala kita (2,6 t/bulan, sekitar 0,09 t/hari rata-rata) berada ~50-300x di bawah unit Cina terkecil (inferred). Metallo contoh: 24,8 t/hari bottom VD1.
- Unit size, operator, CAPEX/harga: TIDAK ditemukan dalam sumber yang bisa diakses. Tidak ada angka.
- Klaim ringkas dari ringkasan pencarian: kristalizer elektrik meningkatkan direct recovery Sn dan Pb 5-6 % dan menurunkan biaya operasi 60 % (sumber sekunder tanpa URL primer yang terverifikasi; low).

## 4. Verifikasi paten Metallo

- US 2022/0074022 A1: judul "Improved method for producing high purity lead", Metallo Belgium, Beerse; PCT/EP2020/052222; prioritas EP 19154606.8 (30 Jan 2019). Klaim abstrak: produksi soft lead dari solder dengan VD1. Ya, deskripsi memuat kristalizer setelah VD1 dan sebelum VD2 (step 300), bukan sebagai pengganti elektrorefining.
- Paragraf: [0066] (kristalizer pada bottom VD1 dengan sedikit Pb), [0130]-[0132] (CN102534249: operasi kristalizer 4 tahap), [0134]-[0142], [0143], [0144] (VD2 pada produk kristal), [0205]-[0208] (pra-perlakuan dan VD1), [0212]-[0217] (kristalizer contoh), [0218] (drain diproses elektrolisis, anoda, slimes ~20 % Ag), [0219]-[0220] (VD2), [0222] (pemurnian Sn bottom batch dengan Al lalu langkah lain).
- Anggota keluarga yang terkonfirmasi dari halaman depan: US 11,913,091 B2 (Coletti et al., 27 Feb 2024; PCT/EP2020/052225; WO2020/157167; pub. sebelumnya US 2022/0074020 A1) "Tin production, which includes a composition comprising tin, lead, silver and antimony". EP3935198B1 dan CN113316654A adalah anggota yang sama menurut ringkasan pencarian. WO2020/157168 yang Anda sebut tidak terverifikasi; WO2020157165A1 (judul "Improved method for producing high purity lead") hanya terlihat pada hasil pencarian, isinya tidak dibaca.
- Ringkasan pencarian (belum diverifikasi ke badan teks): paten 11,913,091 membatasi Pb umpan kristalizer 0,1-7,0 %, suhu maks 260-265 C, minimal satu tahap tambahan antara umpan dan outlet produk. Confidence low sampai badan teks terbaca.
- Kesimpulan: dalam jalur Metallo kristalizer ada untuk Ag, dan Pb akhir dikurangi oleh VD2 pada 1049 C/0,5 Pa. Elektrorefining tidak ada di jalur Sn Metallo ([0150]-[0152] memakai Al dan seterusnya).

## 5. Distilasi vakum dua tahap (CN101570827B)

- Halaman CN101570827B tidak berhasil difetch. Dari ringkasan hasil pencarian (mengutip uraian dari literatur paten lain): pemisahan Pb dan Sn dengan Sb hadir, dua tahap VD, bottom tahap 1 didistilasi lagi di tahap 2, bottom akhir Sn 99 %+, dan overhead tahap 2 (Sn-Pb-Sb) dikembalikan ke tahap 1. Angka kondisi dan kehilangan Sn TIDAK tersedia. Confidence low.
- Analog terverifikasi, Metallo VD2 (US 2022/0074022 A1 [0219]-[0220], Tabel 7; medium): 1049 C, 0,5 Pa; bottom 25,6 t/hari Sn 99,46 %, Pb 0,0011 %, Sb 0,38 %; overhead 3,6 t/hari Sn 47,7 %, Pb 37,9 %, Sb 13 %. Hitungan inferred: 6,3 % Sn masuk VD2 pergi ke overhead (1,72 dari 27,2 t/hari), tetapi overhead diproses lanjut (VD3) dan bottom ke-3 didaur ([0146]-[0148]), jadi bukan kehilangan akhir.
- Metallo menambahkan 2,2 t/hari umpan berisi Pb ke VD2 agar titik leleh overhead rendah ([0219]) dan karena Pb membantu menguapkan Sb ([0145]).

## 6. Spesifikasi LME tin (BS EN 610:1996, grade 99.85)

Sumber: LME "Special Contract Rules for Tin" (https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf; teks diekstrak lokal dari PDF yang diunduh; halaman LME 2 ).

| Unsur | Batas % |
|---|---|
| Sn | min 99,85 |
| Al | maks 0,0010 |
| As | maks 0,030 |
| Bi | maks 0,030 |
| Cd | maks 0,0010 |
| Cu | maks 0,050 |
| Fe | maks 0,010 |
| Pb | maks 0,050 |
| Sb | maks 0,050 |
| Zn | maks 0,0010 |
| Total semua pengotor | maks 0,150 |

- Ag, S, Ni+Co: tidak tercantum di lembar LME ini. Batas Ag/S/Ni+Co dalam teks penuh EN 610 tidak terverifikasi (paywall); jangan diasumsikan.

## Angka untuk model

| parameter | nilai | rentang | sumber | confidence |
|---|---|---|---|---|
| Pb umpan kristalizer, desain Metallo | ~1,0 % | 0,1-20 % | US 2022/0074022 A1 [0134]-[0136], Tabel 3 | high (rentang), medium (nilai tabel) |
| Pb umpan, desain Yunnan | >15 % | - | baike.mysteel.com | low-medium |
| Pb produk kristal (umpan ~1 % Pb, 2 kristalizer) | 0,24 % | - | US 2022/0074022 A1 Tabel 5 | medium |
| Pb produk kristal (umpan >15 % Pb, Yunnan) | <0,04 % | - | baike.mysteel.com | low-medium |
| Bi produk | <0,015 % (Yunnan); 0,0010 % (Metallo) | - | mysteel; Tabel 5 | low-medium |
| Pb tail/drain | 16,5 % (Metallo); ~32 % (Yunnan) | 6-30 % | Tabel 5; mysteel; abstrak US 11,913,091 | medium |
| Fraksi umpan ke tail | ~4,6 % massa | - | inferred dari Tabel 3/5 | low-medium |
| Sn hilang ke tail (tanpa daur) | ~3,8 % | - | inferred dari Tabel 5 | low-medium |
| Sn recovery kristalizer | 99,8 % (Yunnan, rasio slag 2-3 %) | 96-97 % (1985) | mysteel; CN85107356A via ringkasan | low |
| Ag di produk / di drain | 0,0100 % / 2,8 % | drain 0,75-5 % | Tabel 5; abstrak US 11,913,091 | medium |
| Cu di produk / di drain | 0,0014 % / 0,29 % | drain 0,05-0,6 % | Tabel 5; abstrak US 11,913,091 | medium |
| Sb produk/drain | 2,1 % / 0,40 % (Sb ikut Sn) | - | Tabel 5; [0140] | medium |
| Jumlah tahap | 2 kristalizer x 12 zona | - | [0212]-[0215] | high |
| Suhu operasi | 199-250 C (umpan 210 C) | maks 260-265 C | [0212]; ringkasan 11,913,091 | high / low |
| Energi | 40-100 kWh/t | - | baike.mysteel.com | low-medium |
| Throughput per unit | 5-30 t/hari | - | baike.mysteel.com | low-medium |
| Batas Cu umpan kristalizer | tidak ditemukan | - | - | - |
| CAPEX, operator | tidak ditemukan | - | - | - |
| VD2 Metallo bottom Pb | 0,0011 % | 1049 C, 0,5 Pa | Tabel 7, [0219] | medium |
| LME Sn99.85 Pb/Cu/Sb/Bi/As/Fe | 0,050/0,050/0,050/0,030/0,030/0,010 % | total 0,150 | LME Special Contract Rules for Tin | high |
| LME Zn/Al/Cd | 0,0010 % masing-masing | - | idem | high |

## Penilaian kelayakan L3b (inferred)

- Tidak layak sebagai pengganti elektrorefining pada umpan kita (Pb ~1 %, Cu 0,34 %): produk Pb ~0,24 % (>LME 0,050 %) dan tidak ada data Cu 0,34 % di umpan kristalizer. Satu kristalizer tidak cukup; Metallo butuh VD2 sesudahnya.
- Skala 2,6 t/bulan jauh di bawah unit komersial terkecil (5 t/hari), jadi unit harus didesain khusus atau dioperasikan batch.
- Pemakaian realistis: kristalizer sebagai pembuang Ag/Cu (bukan Pb) sebelum VD kedua, dengan purge tail; atau VD dua tahap.
