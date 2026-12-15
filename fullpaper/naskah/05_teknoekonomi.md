# 5. TEKNO-EKONOMI: SAMPAI KEMURNIAN BERAPA (RM4)

## 5.1 Basis perhitungan

Seluruh ekonomi dihitung sebagai tambahan terhadap L0, yaitu menjual solder kasar pada p0 = 55% nilai Sn. Pendapatan mencakup Sn, Pb, kredit *dross* S1, dan Ag pada *slime* L3. *Payable* Sn diasumsikan 85% (L1), 93% (L2), dan 98% (L3 dan L3v); Pb dibayar 60% LME dalam paduan dan 70% sebagai kondensat. Semua *payable* belum memiliki kuotasi, sehingga Bab 5.5 menghitung batas bawahnya.

Parameter keuangan: tingkat diskonto 12% [@brief], PPh badan 22% [@uu7], susut garis lurus 16 tahun [@pmk72], harga dan biaya datar, serta modal kerja dua bulan pendapatan L0 (satu bulan stok dan satu bulan termin pembeli). Tahun pertama hanya mencapai 50% ΔEBITDA untuk L1, 35% untuk L2, dan 25% untuk L3 dan L3v. Upah operator Rp5,4 juta per bulan [@brief], 13 bulan gaji, iuran pemberi kerja 11% [@bpjs].

**Tabel 5.1.** CAPEX terpasang (AACE Kelas 5 [@aacere]; daftar alat di Lampiran M).

{{tabel:capex}}

Harga alat pada Tabel 5.1 berasal dari *listing* dan katalog, dikalikan faktor impor 1,10–1,12 dan instalasi 2,5–3,0. Pengendalian Pb (pengisap lokal, *baghouse*, ruang ganti dan cuci) menyerap US${=k3_l1}–{=k3_l3} ribu per level dan merupakan syarat izin. PPN impor dianggap dapat dikreditkan. CAPEX juga memuat komisioning, suku cadang awal, tambah daya listrik, dan kontingensi 20%.

## 5.2 Hasil kasus dasar

**Tabel 5.2.** Hasil setelah pajak pada 7,5 t solder/bulan.

{{tabel:hasil}}

L2 memberi NPV tertinggi di antara level yang didukung data sekarang (Tabel 5.2). L3v melampauinya hanya bila assay umpan lolos; pada Sb terukur 0,125%, NPV L3v turun ke US${=npv_l3v} juta karena produknya dijual setara *crude tin*. L3 tidak menutup tambahan CAPEX dan operatornya.

Kasus dasar bukan nilai harapan. Beberapa asumsi dasar berada di sisi baik rentangnya (Pb 1%, tekanan 1,2 Pa, *payable* L1 85%), sehingga rata-rata Monte Carlo untuk L2 hanya US${=mc_l2} juta, median IRR {=irr50_l2}, dan median *payback* {=pb50_l2} tahun (Bab 6). Keputusan investasi sebaiknya memakai angka terakhir ini.

## 5.3 NPV terhadap kemurnian

Nilai terbesar berasal dari pengeluaran Pb (Gambar 5.1, Tabel 5.3). Pada 15 t, langkah dari L1 ke *crude tin* menambah US${=lompat_15} juta, sedangkan menurunkan Pb dari 1% ke 0,6% tidak menambah apa-apa karena belum ada pembeli yang membayar selisih itu.

{{gambar:kurva_kemurnian.png|Gambar 5.1. NPV terhadap kadar Sn produk per skala. Lingkaran: NPV tertinggi tiap skala. L3v muncul dua kali, sesuai hasil assay.}}

**Tabel 5.3.** NPV setelah pajak menurut kadar Sn produk dan skala (US$ juta).

{{tabel:kemurnian}}

Kemurnian yang tidak lolos spesifikasi juga tidak dibayar. L3v pada {=kadar_l3v}% Sn bernilai lebih rendah daripada *crude tin* {=kadar_l2}%, sebab biayanya naik tetapi harganya tidak.

Skala menggeser jawabannya. Pada 4,4 t, hanya L1 yang masih positif (US${=npv_l1_real} juta), dan nilainya terlalu tipis untuk menanggung ketidakpastian apa pun.

## 5.4 Skala

L2 melampaui L1 mulai {=x12} t solder per bulan, setara {=x12_board} t *board* (Tabel 5.4, Gambar 5.2). Target REMIND 6.000 t limbah elektronik per tahun [@remind2025] setara paling banyak 8,9 t solder per bulan bila semuanya *board* TV. Skala brief dengan demikian hanya sedikit di atas titik silang, dan tonase *board* TV yang sebenarnya termasuk data pertama yang dicari.

**Tabel 5.4.** Titik silang skala (p0 55%).

{{tabel:silang}}

{{gambar:peta_keputusan.png|Gambar 5.2. Level dengan NPV tertinggi menurut skala dan p0 (Ag 0,02%, Sb 0,125%).}}

## 5.5 Harga Sn dan *payable*

Harga Sn menggeser pendapatan semua level, termasuk L0. Pada 7,5 t, L2 impas pada US${=h_l2} ribu/t dan baru mengungguli L1 di atas US${=h_l2l1} ribu/t (Tabel 5.5). Harga brief (US$40,8 ribu/t) memenuhi keduanya, tetapi lima dari sepuluh tahun terakhir berada di bawah harga impas L1 (Gambar 5.3). Proyek ini bertaruh bahwa rezim harga sejak 2021 bertahan.

{{gambar:harga_impas.png|Gambar 5.3. Harga Sn rata-rata tahunan [@imffred] terhadap harga impas pada 7,5 t solder/bulan.}}

**Tabel 5.5.** Harga Sn impas (US$/t).

{{tabel:harga}}

L2 menoleransi penurunan *payable* {=ruang_l2} poin, L1 {=ruang_l1} poin (Tabel 5.6). Penurunan sebesar itu realistis bila produk tetap berstatus limbah B3 dan pembelinya terbatas. L2 juga harus dibayar minimal {=selisih} poin di atas paduan L1 agar tungku vakum lebih menguntungkan daripada berhenti di L1.

**Tabel 5.6.** *Payable* Sn minimum (NPV = 0) dan NPV pada *payable* yang lebih rendah, 7,5 t (US$ juta).

{{tabel:payable}}

## 5.6 Solder bebas timbal di umpan

Campuran SAC305 sebesar 5% membuat L3 lebih bernilai daripada L2 pada 7,5 t, karena Ag terkumpul di *slime* dan dibayar (Tabel 5.7). *Board* TV setelah 2006 makin banyak memakai solder ini, sehingga keputusan tidak membangun elektrorefining berlaku untuk umpan sekarang dan ditinjau bila assay Ag naik.

**Tabel 5.7.** Pengaruh campuran SAC305 terhadap pilihan level (NPV dalam US$ juta).

{{tabel:sac}}

## 5.7 Opsi untuk *dross* S1

**Tabel 5.8.** Nilai opsi pemulihan Sn dari *dross* (7,5 t).

{{tabel:dross}}

ΔNPV pada Tabel 5.8 adalah batas CAPEX tambahan yang masih dibenarkan tiap opsi. Dua tuas terbesar tidak memerlukan alat baru: mengurangi Cu yang larut di tungku pembongkar dan menjual *dross* ke *smelter* Sn. Laju pelarutan Cu naik dengan suhu, jadi arah tuas pertama pasti, sedangkan besarnya belum terukur. Suhu tungku yang lebih rendah juga dapat memperlambat pelepasan komponen. Karena itu uji Fase 0 memakai rancangan 2×2 (suhu dan waktu) dengan tiga ukuran hasil: Cu di solder, Sn/Pb, dan t *board* per jam.

## 5.8 Basis keuangan dan kebutuhan kas

**Tabel 5.9.** NPV menurut basis keuangan (7,5 t, US$ juta).

{{tabel:finansial}}

Harga datar dengan tingkat diskonto nominal 12% bersifat konservatif; dua basis yang konsisten memberi nilai lebih tinggi (Tabel 5.9). Sebaliknya, perusahaan rintisan lazim memakai tingkat diskonto di atas 12%. Pada 20%, L2 masih positif tetapi tipis (US${=npv_l2_w20} juta) dan kalah dari L1. Tidak ada tahun dengan rugi fiskal pada L1 dan L2, sehingga hasil tidak bergantung pada laba grup.

Kas yang diperlukan sampai L2 beroperasi, termasuk Fase 0, AMDAL, dan modal kerja, sekitar US${=kas_l2} ribu. Jumlah itu {=kas_pct_l2} dari pendanaan Mei 2025, yang sudah dialokasikan untuk pemisahan fisik [@remind2025]. Proyek ini karena itu memerlukan pendanaan baru. Membangun L1 dahulu (US${=kas_l1} ribu) membagi kebutuhan menjadi dua tahap.

## 5.9 Jawaban RM4 pada kasus dasar

Pemurnian layak sampai *crude tin* {=kadar_l2}% Sn pada 7,5 t solder per bulan, dengan NPV US${=npv_l2} juta. Jawaban berubah menjadi L1 di bawah {=x12} t, dan menjadi L0 bila skala di bawah {=x_l1} t, harga Sn di bawah US${=h_l1} ribu/t, atau p0 di atas {=ambang_l2}. Elektrorefining memerlukan Ag ≥{=ag} atau skala ≥{=x23} t.
