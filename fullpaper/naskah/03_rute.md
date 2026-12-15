# 3. PEMILIHAN RUTE DAN KONDISI OPERASI (RM2)

## 3.1 Kriteria

Skala REMIND kecil: 7,5 t solder per bulan setara 250 kg per hari. Rute dinilai menurut lima kriteria, yaitu Pb keluar sebagai produk jual, kebutuhan reagen rendah, dapat dijalankan per kampanye, produk memenuhi spesifikasi yang dibayar pembeli, dan paparan Pb dapat dikendalikan. Tabel 3.1 menilai lima rute terhadap kriteria itu.

## 3.2 Pembanding rute Sn-Pb

**Tabel 3.1.** Rute pemisahan Pb dari paduan Sn-Pb untuk umpan REMIND.

| Rute | Prinsip | Kendala pada umpan 47,5% Sn | Keputusan |
|---|---|---|---|
| Distilasi vakum | Pb menguap (β_Pb ~10⁴), Sn tinggal | Suhu ~1.000 °C dan tungku vakum | **Dipilih (S2)** |
| Kristalisasi | Pendinginan ke 183 °C mengendapkan kristal kaya Pb; cairan mendekati 61,9% Sn | Tidak dapat melampaui komposisi eutektik; Sn terbawa kristal | Opsi L1 (Bab 3.4) |
| Pemurnian basa (proses Harris) | NaOH/NaNO₃ mengoksidasi As, Sn, Sb dari Pb [@us845] | Dirancang untuk Sn kecil di Pb; pada 47,5% Sn, produk utamanya justru terbuang sebagai stanat | Ditolak |
| Elektrorefining langsung, sulfat | Pb mengendap sebagai PbSO₄ | Anode separuh Pb; *slime* besar dan pasivasi | Hanya setelah S2 (L3) |
| Elektrorefining langsung, fluosilikat atau metanasulfonat | Sn dan Pb sama-sama larut dan mengendap | Menghasilkan paduan Sn+Pb murni [@yang2025], tidak memisahkan keduanya | Ditolak untuk tujuan ini |

Distilasi vakum memenuhi tiga kriteria pertama sekaligus. Gambar 3.1 menunjukkan rute lengkapnya.

{{gambar:diagram_alir.png|Gambar 3.1. Diagram alir rute utama S0–S2, cabang spesifikasi L1, dan dua tahap akhir bersyarat.}}

## 3.3 S0 *liquation* dan S1 *drossing* Cu₆Sn₅

**S0.** Solder kasar dilelehkan dalam *kettle* listrik pada 250–350 °C. Al dan intermetalik Fe tetap padat, naik ke permukaan, lalu diangkat sebagai *skim* sebanyak {=m_skim_s0} kg per bulan yang membawa 95% Al umpan. Lelehan yang terbawa *skim* diasumsikan 6% Sn+Pb sebelum *sweating* dan diacak 3–12%, karena datanya belum ada.

**S1.** Lelehan didinginkan ke dekat *liquidus*, sekitar 250 °C, agar Cu mengkristal sebagai Cu₆Sn₅. Suhu ini dipilih dengan CALPHAD (pycalphad [@pycalphad] dan basis data solder NIST [@nist]).

**Tabel 3.2.** Kelarutan Cu di lelehan S1 menurut suhu (CALPHAD).

| Suhu | Fasa padat setimbang | Cu di lelehan | Cu sisa (kg/bulan) |
|---|---|---|---|
| 250 °C | Cu₆Sn₅ | 0,16% | 10 |
| 300 °C | Cu₆Sn₅ | 0,38% | 23 |
| 350 °C | Cu₃Sn | 0,86% | 54 |
| 400 °C | Cu₃Sn | 1,50% | 94 |

Cu sisa pada 350 °C lima kali lebih besar daripada pada 250 °C (Tabel 3.2). Basis data yang sama memberi Cu cair 0,89% pada 227 °C untuk biner Cu-Sn, sesuai eutektik Sn-0,9Cu. Batas Cu umpan distilasi industri, ≤0,5% [@us938], terpenuhi pada 250 °C.

Kristal harus diberi waktu untuk naik. Dengan selisih densitas sekitar 0,25 g/cm³ dan viskositas 2 mPa·s (perkiraan tim), hukum Stokes memberi 29 menit untuk kristal 50 µm naik setinggi 0,3 m, tetapi 12 jam untuk kristal 10 µm. Pendinginan dibuat lambat agar kristal tumbuh, dan waktu tahan dipastikan di uji lab.

**Pemisah *dross*.** Padatan *dross* membawa lelehan sekitar 1,5 kg per kg padatan. Angka ini median *dross* Cu industri (0,8–2,8 kg/kg) [@us507; @us761]. Sumbernya *dross* sulfida pada *bullion* Pb, jadi hanya analogi. Mesin pemisah solder-*dross* mengembalikan 80–90% solder dari *dross* oksida [@us370], dan model memakai 80%. Tanpa pemisah, Sn di *dross* naik dari {=dross_sn} ke {=dross_sn_tanpa} kg per bulan dan NPV L2 turun dari US${=npv_l2} juta ke US${=npv_l2_tanpa} juta. Rute ini hanya layak dengan pemisah *dross* yang memulihkan minimal {=pulih_min_l2}.

## 3.4 Cabang L1: memenuhi spesifikasi solder

Paduan S1 ({=kadar_s1}% Sn) melanggar ISO 9453:2006 pada Cu (0,159% terhadap batas 0,08%) dan Zn (0,57% terhadap 0,001%) [@iso9453]. Kadar Sn-nya pun tidak masuk paduan mana pun di standar itu. Kesesuaian standar di sini bersifat wajib: produk pemanfaatan limbah B3 harus memenuhi SNI atau standar lain yang setara [@permenlhk6].

Tiga langkah di *kettle* yang sama memperbaikinya:

- Zn dibuang dengan NH₄Cl (2,5 kg/kg Zn). Zn diklorinasi menjadi ZnCl₂ lebih dahulu daripada Sn.
- Cu sisa diikat sulfur menjadi Cu₂S (0,33 kg S/kg Cu).
- {=pb_tambah} kg Pb per bulan ditambahkan untuk menurunkan Sn ke 45%, sehingga produk masuk S-Pb55Sn45. Biaya bersihnya US${=pb_tambah_usd} per tahun karena Pb itu ikut terjual.

*Dross* cabang ini {=m_dross_l1} kg per bulan dan membawa {=sn_dross_l1} kg Sn. Logam yang terbawa per kg Zn dan Cu, serta porsi sulfur yang menjadi SO₂, adalah asumsi yang diuji di Fase 0.

**Kristalisasi sebagai alternatif.** Mendinginkan paduan S1 ke sedikit di atas 183 °C memberi cairan yang dapat diencerkan menjadi S-Sn60Pb40, solder yang lebih umum dipakai.

**Tabel 3.3.** Kristalisasi paduan S1 menjadi solder Sn60Pb40 (aturan tuas; kristal dijual pada p0).

{{tabel:eutektik}}

Opsi ini setara L1 bila solder Sn60Pb40 dibayar {=eut_pay0}–{=eut_pay3} nilai Sn (Tabel 3.3). Nilai itu masuk akal untuk solder jadi, sehingga kuotasinya diminta bersama kuotasi paduan. Opsi ini belum dimasukkan ke rute utama karena pemisahan kristal kaya Pb pada suhu itu belum berdata.

## 3.5 S2 distilasi vakum

**Faktor pemisahan.** β_Pb = γ_Pb·p*_Pb/(γ_Sn·p*_Sn) dihitung dengan MIVM [@tao2000] memakai parameter dan tekanan uap Gao dkk. [@gao2018]; implementasinya mereproduksi koefisien aktivitas di sumber itu dalam 0,5%. Pada 900–1.100 °C, β_Pb bernilai 8×10³ sampai 4,6×10⁴.

**Titik desain.** S2 dijalankan pada 982 °C dan 1,2 Pa dengan Pb akhir 1%. Titik ini diambil dari operasi Metallo, yang melaporkan Pb 0,6–10% [@us938]. Kadar 1% berada di ujung baik rentang itu, jadi merupakan target yang optimistis. Tungku di *listing* hanya dispesifikasikan 10–30 Pa [@chmm], sehingga CAPEX memuat paket pompa Roots untuk mencapai 1,2 Pa. Bila hasilnya 3% Pb, NPV L2 turun dari US${=npv_l2} juta ke US${=npv_l2_pb3} juta. Uji kontinu pada 950 °C bahkan menyisakan 8% Pb [@jia2013].

**Waktu dan luas.** Laju penguapan per luas dihitung dengan persamaan Hertz-Knudsen-Langmuir, J = α·γ_Pb·x_Pb·p*_Pb·√(M/2πRT). Koefisien α 0,13 diturunkan dari koefisien perpindahan massa yang dilaporkan di abstrak satu makalah [@zhao2017], dan luas evaporasi 9 m² berasal dari korelasi kapasitas tungku. Keduanya belum didukung data vendor, sehingga Tabel 3.4 memberi rentang.

**Tabel 3.4.** Waktu distilasi per kampanye ({=sn_kampanye} kg Sn) menurut asumsi laju dan luas.

{{tabel:kinetika}}

Pada kasus dasar, yang membatasi waktu adalah pasokan panas, bukan laju penguapan. Satu kampanye memerlukan {=kwh_kampanye} kWh; tungku 100 kW membutuhkan {=jam_listing} jam untuk memasoknya, setara {=kap_nyata} t paduan per hari, di bawah klaim 6 t per hari di *listing*. Pada kasus pesimis, laju penguapan menjadi pembatas. Daya dan luas evaporasi dimintakan jaminan vendor bersama-sama.

**Apakah satu lintasan cukup untuk Pb 0,05%?** Secara termodinamika, ya. Dengan β_Pb ~10⁴, distilasi *batch* dari 52% ke 0,05% Pb hanya menguapkan {=rayleigh_sn} Sn (persamaan Rayleigh). Pembatasnya ialah laju yang sebanding dengan x_Pb, percikan, dan tekanan parsial Pb di atas lelehan. Tabel 3.4 menunjukkan bahwa satu lintasan *batch* memerlukan {=jam_dasar_lme} jam pada kasus dasar. Uji Fase 0 dirancang untuk mengukur kurva Pb terhadap waktu, agar kedua kemungkinan ini dapat dibedakan.

**Tekanan tungku.** Bila pompa tidak mencapai 1,2 Pa, suhu harus dinaikkan. Pada 10 Pa, suhu operasi menjadi {=t_10pa} °C dan NPV L2 US${=npv_l2_10pa} juta. Pada 30 Pa, batas suhu tungku 1.200 °C membuat Pb naik ke {=pb_30pa} dan NPV US${=npv_l2_30pa} juta. Tungku 10 Pa yang tetap dijalankan pada 982 °C merugikan proyek (NPV US${=npv_l2_10pa_982} juta). Jaminan vendor harus menyebut pasangan tekanan dan suhu.

## 3.6 Tahap akhir: berhenti di *crude tin* atau lanjut

*Crude tin* S2 memuat 1,0% Pb, 0,33% Cu, dan {=sb_crude}% Sb bila umpan berkadar Sb dasar. Tiga cara menaikkannya ke ≥99,85% Sn dibandingkan pada Tabel 3.5.

**Tabel 3.5.** Opsi tahap akhir.

| Opsi | Prinsip | Hasil yang dilaporkan | Kendala | Status |
|---|---|---|---|---|
| L3: elektrorefining sulfat | Pb mengendap sebagai PbSO₄; Sb, Bi, As, Ag ke *slime* | 99,998% Sn dari anode 2,16% Pb [@ep409] | CAPEX tambahan US${=capex_s3_tambah} ribu; air asam dan *slime* | Bila Ag umpan ≥{=ag} atau skala ≥{=x23} t |
| L3v: sulfur + lintasan vakum kedua (VD2) | Cu diikat sulfur; Pb diuapkan lagi pada 1.049 °C, 0,5 Pa | Pb 0,0011% [@us022] | Ag, Bi, dan As tinggal di produk; Sb tersisih sebagian | Bila assay lolos (Tabel 3.6) |
| *Crystallizer* setelah S2 | Kristal kaya Sn; cairan kaya Pb didaur | Pb 0,24% dari umpan ~1% Pb [@us022] | Satu unit belum mencapai 0,050%; beberapa tahap dapat mendekatinya dan ikut menyisihkan Ag | Tidak dimodelkan; unit yang ada berskala 5–30 t/hari |

L3v memakai tungku S2 yang sama dan menambah CAPEX US${=capex_l3v_tambah} ribu, sekitar seperlima tambahan elektrorefining. Kelemahannya, pengotor yang tidak menguap tetap berada di produk.

**Tabel 3.6.** Kadar maksimum unsur minor di umpan agar produk L3v memenuhi kimia Sn99,85.

{{tabel:minor}}

Data yang ada tidak mendukung L3v. Sb terukur (0,125%) melebihi batas {=sb_maks}, dan Ag 0,03% sudah menghabiskan anggaran total pengotor. Pb 0,03% yang dipakai model berasal dari satu contoh paten; garis gelembung MIVM pada kondisi VD2 memberi {=pb_gelembung_vd2}, yang hanya terlampaui bila kondensor menahan tekanan parsial Pb jauh di bawah tekanan ruang. Pada simulasi Monte Carlo (Bab 6), produk L3v memenuhi semua batas hanya di {=p_lolos} iterasi. Produk yang gagal dijual setara *crude tin*.

Rekomendasinya berhenti di *crude tin*. Assay Ag, Sb, Bi, dan As pada tiga sampel kemudian menentukan apakah salah satu tahap akhir dibuka:

1. Sb ≤{=sb_maks}, As ≤{=as_maks}, dan Ag ≤{=ag_maks}: uji VD2.
2. Ag ≥ ambang skala operasi ({=ag} pada 7,5 t; {=ag_30} pada 30 t): pertimbangkan elektrorefining.
3. Selain itu: tetap di *crude tin*.

## 3.7 Jawaban RM2

Rute yang dipilih ialah *liquation* pada 250–350 °C, *drossing* Cu₆Sn₅ pada 250 °C dengan pemisah *dross*, dan distilasi vakum pada 982 °C dan 1,2 Pa dalam tungku *tray* bertingkat yang dijalankan per kampanye. Distilasi dipilih karena tidak memerlukan reagen dan mengubah Pb menjadi produk. Tahap akhir ke ≥99,85% Sn ditunda sampai assay umpan tersedia.
