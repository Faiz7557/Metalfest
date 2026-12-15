# 5. TEKNO-EKONOMI: SAMPAI KEMURNIAN BERAPA (RM4)

## 5.1 Basis perhitungan

Seluruh ekonomi dihitung sebagai tambahan terhadap L0, yaitu menjual solder kasar pada p0 = 55% nilai Sn. Pendapatan mencakup Sn, Pb, kredit *dross* S1, dan Ag pada *slime* L3. *Payable* Sn diasumsikan 85% (L1), 93% (L2), dan 98% (L3 dan L3v); Pb dibayar 60% LME dalam paduan dan 70% sebagai kondensat. Semua *payable* belum memiliki kuotasi, sehingga Bab 5.5 menghitung batas bawahnya.

Parameter keuangan: tingkat diskonto 12% [@brief], PPh badan 22% [@uu7], susut garis lurus 16 tahun [@pmk72], harga dan biaya datar, serta modal kerja dua bulan pendapatan L0 (satu bulan stok dan satu bulan termin pembeli). Tahun pertama hanya mencapai 50% ΔEBITDA untuk L1, 35% untuk L2, dan 25% untuk L3 dan L3v. Upah operator Rp5,4 juta per bulan [@brief], 13 bulan gaji, iuran pemberi kerja 11% [@bpjs].

**Tabel 5.1.** CAPEX terpasang (AACE Kelas 5 [@aacere]; daftar alat di Lampiran M).

{{tabel:capex}}

Harga alat pada Tabel 5.1 berasal dari *listing* dan katalog, dikalikan faktor impor 1,10–1,12 dan instalasi 2,5–3,0. Pengendalian Pb dan gas (pengisap lokal, *baghouse*, *scrubber*, detektor, ruang ganti dan cuci) menyerap US${=k3_l1}–{=k3_l3} ribu per level dan merupakan syarat izin. CAPEX juga memuat pompa vakum, sirkuit pendingin, komisioning, suku cadang awal, tambah daya listrik, dan kontingensi 20%. PPN impor dianggap dapat dikreditkan.

Harga tungku adalah pos paling lemah: US$50 ribu FOB dari satu *listing* [@alibaba]. Bila harga sebenarnya dua kali lipat, NPV L2 pada 7,5 t menjadi nol; pada tiga kali lipat, US${=npv_l2_tungku3} juta.

## 5.2 Hasil kasus dasar

**Tabel 5.2.** Hasil setelah pajak pada 7,5 t solder/bulan.

{{tabel:hasil}}

Pada skala brief, L1 dan L2 bernilai hampir sama: US${=npv_l1} juta dan US${=npv_l2} juta (Tabel 5.2). *Crude tin* menerima harga lebih tinggi per kg Sn, tetapi tambahan CAPEX tungku menghabiskan selisihnya pada volume sekecil ini. L3v lebih tinggi hanya bila assay umpan lolos, dan L3 tidak menutup biayanya.

Kasus dasar bukan nilai harapan. Beberapa asumsinya berada di sisi baik rentang (Pb 1%, pemulihan *dross* 80%, *payable* tanpa potongan status limbah). Rata-rata Monte Carlo L2 pada 7,5 t US${=mc_l2} juta (Bab 6), dan angka itulah yang sebaiknya dipakai untuk memutuskan.

## 5.3 NPV terhadap kemurnian

Nilai terbesar berasal dari pengeluaran Pb, asalkan skalanya cukup (Gambar 5.1, Tabel 5.3). Pada 15 t, langkah dari L1 ke *crude tin* menambah US${=lompat_15} juta, sedangkan menurunkan Pb dari 1% ke 0,6% tidak menambah apa-apa karena belum ada pembeli yang membayar selisih itu.

{{gambar:kurva_kemurnian.png|Gambar 5.1. NPV terhadap kadar Sn produk per skala. Lingkaran: NPV tertinggi tiap skala. L3v muncul dua kali, sesuai hasil assay.}}

**Tabel 5.3.** NPV setelah pajak menurut kadar Sn produk dan skala (US$ juta).

{{tabel:kemurnian}}

Kemurnian yang tidak lolos spesifikasi tidak dibayar. L3v pada {=kadar_l3v}% Sn bernilai lebih rendah daripada *crude tin* {=kadar_l2}%, sebab biayanya naik tetapi harganya tidak.

## 5.4 Skala

L2 melampaui L1 mulai {=x12} t solder per bulan, setara {=x12_board} t *board* (Tabel 5.4, Gambar 5.2). Skala brief berada sedikit di bawahnya. REMIND mengolah sekitar 175 t limbah elektronik per bulan sampai Mei 2025 dan menargetkan total 6.000 t pada akhir tahun itu [@remind2025]. Target tersebut menyiratkan laju 357 t per bulan, setara paling banyak 8,9 t solder bila semuanya *board* TV. Tonase *board* TV yang sebenarnya termasuk data pertama yang dicari.

**Tabel 5.4.** Titik silang skala (p0 55%, kasus dasar).

{{tabel:silang}}

{{gambar:peta_keputusan.png|Gambar 5.2. Level dengan NPV tertinggi menurut skala dan p0 pada kasus dasar (Ag 0,02%, Sb 0,125%).}}

## 5.5 Harga Sn dan *payable*

Harga Sn menggeser pendapatan semua level, termasuk L0. Pada 7,5 t, L2 impas pada US${=h_l2} ribu/t dan baru mengungguli L1 di atas US${=h_l2l1} ribu/t, lebih tinggi daripada harga brief (Tabel 5.5). Selama 2016–2025, hanya 2025 yang rata-rata tahunannya di atas harga impas L2 (Gambar 5.3). Bila harga turun linear dari US$40,8 ribu ke median 2021–2025 dalam lima tahun, nilainya setara harga datar US${=harga_setara} ribu/t dan NPV L2 tinggal US${=npv_l2_turun} juta.

{{gambar:harga_impas.png|Gambar 5.3. Harga Sn rata-rata tahunan [@imffred] terhadap harga impas pada 7,5 t solder/bulan.}}

**Tabel 5.5.** Harga Sn impas (US$/t).

{{tabel:harga}}

L2 hanya menoleransi penurunan *payable* {=ruang_l2} poin dan L1 {=ruang_l1} poin (Tabel 5.6). Penurunan sebesar itu realistis bila produk tetap berstatus limbah B3 dan pembelinya terbatas. L2 juga harus dibayar minimal {=selisih} poin di atas paduan L1 agar tungku vakum lebih menguntungkan daripada berhenti di L1.

**Tabel 5.6.** *Payable* Sn minimum (NPV = 0) dan NPV pada *payable* yang lebih rendah, 7,5 t (US$ juta).

{{tabel:payable}}

## 5.6 Solder bebas timbal di umpan

Campuran SAC305 sebesar 5% membuat L3 menjadi pilihan terbaik pada 7,5 t, karena Ag terkumpul di *slime* dan dibayar (Tabel 5.7). *Board* TV setelah 2006 makin banyak memakai solder ini, sehingga keputusan tidak membangun elektrorefining berlaku untuk umpan sekarang dan ditinjau bila assay Ag naik.

**Tabel 5.7.** Pengaruh campuran SAC305 terhadap pilihan level (NPV dalam US$ juta).

{{tabel:sac}}

## 5.7 Dua tuas yang mengubah kelayakan

**Tabel 5.8.** Nilai opsi pemulihan Sn dari *dross* (7,5 t).

{{tabel:dross}}

ΔNPV pada Tabel 5.8 adalah batas CAPEX tambahan yang masih dibenarkan tiap opsi. Dua tuas tidak memerlukan alat baru: menjual *dross* ke *smelter* Sn dan mengurangi Cu yang larut di tungku pembongkar. Bila *dross* dibayar 25% nilai Sn dan Cu umpan turun 25%, NPV L2 pada 7,5 t naik dari US${=npv_l2} juta ke US${=npv_l2_tuas} juta. Keduanya belum berdata, sehingga tidak dipakai di kasus dasar.

Laju pelarutan Cu naik dengan suhu, jadi arah tuas kedua diketahui, sedangkan besarnya belum terukur. Suhu tungku yang lebih rendah juga dapat memperlambat pelepasan komponen. Uji Fase 0 memakai rancangan 2×2 (suhu dan waktu) dengan tiga ukuran hasil: Cu di solder, Sn/Pb, dan t *board* per jam.

## 5.8 Basis keuangan, urutan pembangunan, dan kebutuhan kas

**Tabel 5.9.** NPV menurut basis keuangan (7,5 t, US$ juta).

{{tabel:finansial}}

Harga datar dengan tingkat diskonto nominal 12% bersifat konservatif; dua basis yang konsisten memberi nilai lebih tinggi (Tabel 5.9). Perusahaan rintisan lazim memakai tingkat diskonto di atas 12%, dan pada 20% L2 tidak lagi layak.

Urutan pembangunan hampir tidak mengubah nilai. Perhitungan bulanan memberi NPV US${=npv_paket} juta bila tungku dipesan bersama *kettle*, dan US${=npv_tahap} juta bila dipesan delapan bulan setelahnya. Angka ini sedikit di atas Tabel 5.2, yang memakai anggapan tahun pertama yang lebih berat. Jalur bertahap memberi waktu untuk belajar dari operasi L1, tetapi hanya masuk akal bila L1 sendiri layak.

Kas yang diperlukan sampai L2 beroperasi, termasuk Fase 0, AMDAL, dan modal kerja, sekitar US${=kas_l2} ribu, atau {=kas_pct_l2} dari pendanaan Mei 2025 yang sudah dialokasikan untuk pemisahan fisik [@remind2025]. Proyek ini memerlukan pendanaan baru.

## 5.9 Jawaban RM4 pada kasus dasar

Kemurnian paling bernilai ialah *crude tin* {=kadar_l2}% Sn mulai {=x12} t solder per bulan. Di antara {=x_l1} dan {=x12} t, paduan S-Pb55Sn45 sedikit lebih baik; di bawah {=x_l1} t, menjual solder kasar lebih baik. Jawaban ini memerlukan p0 di bawah {=ambang_l2} dan harga Sn di atas US${=h_l2} ribu/t pada 7,5 t. Bab 6 menunjukkan bahwa rentang L1 itu tidak bertahan setelah ketidakpastian dihitung.
