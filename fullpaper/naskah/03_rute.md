<!-- Draf G3. RM2. Menjawab Q2 dan Q4. Sumber: model/output_case02.md §3b, §3c, §3d, §3e, §4c, §7b; audit/putaran3, putaran4. -->

## 3. PEMILIHAN RUTE DAN KONDISI OPERASI (RM2)

*Bab ini menjawab RM2: rute apa yang memisahkan Sn dari Pb dan pengotor, pada kondisi apa, dan mengapa alternatifnya ditolak (Q2, Q4).*

### 3.1 Kriteria pemilihan

Skala REMIND kecil: 7,5 t solder/bulan setara ~250 kg/hari. Rute dinilai dengan lima kriteria:

1. Pb keluar sebagai produk jual, bukan residu B3.
2. Reagen sedikit, karena setiap reagen menambah OPEX dan residu.
3. Dapat dijalankan per kampanye pada utilisasi rendah.
4. Produk memenuhi spesifikasi yang dibayar pembeli (ISO 9453 untuk paduan, LME untuk Sn).
5. Paparan Pb dapat dikendalikan dengan LEV dan higiene standar.

### 3.2 Pembanding rute pemisahan Sn-Pb

**Tabel 3.1.** Rute pemisahan Pb dari paduan Sn-Pb.

| Rute | Prinsip | Kelebihan | Kendala untuk umpan REMIND | Keputusan |
|---|---|---|---|---|
| Distilasi vakum | Pb menguap (β_Pb ~10⁴), Sn tinggal di residu | Tanpa reagen; Pb menjadi kondensat jual | Suhu ~1.000 °C; tungku vakum | **Dipilih (S2)** |
| Kristalisasi | Kristal kaya satu unsur terpisah dari cairan eutektik | Tanpa reagen | Umpan 47,5% Sn berada di sisi kaya Pb dari eutektik 61,9% Sn: kristal yang terbentuk kaya Pb, Sn tertahan di cairan eutektik | Ditolak sebagai tahap utama |
| Klorinasi, proses Harris | Pb atau Sn diikat sebagai garam selektif | Selektif | Reagen besar, residu garam Pb | Ditolak |
| Elektrorefining langsung | Pb mengendap sebagai PbSO₄ di elektrolit sulfat | Kemurnian tinggi | Anode ~50% Pb: *slime* PbSO₄ sebesar separuh massa anode | Ditolak; dipakai hanya setelah S2 (L3) |
| Distilasi vakum dua tahap | Tahap kedua pada tekanan lebih rendah | Pb <0,05% | Dirancang untuk umpan besar [@cn827] | Diadaptasi sebagai VD2 di tungku yang sama (L3v) |

Distilasi vakum dipilih karena memenuhi kriteria 1–3 sekaligus. Rute lengkap ditunjukkan Gambar 3.1.

*Gambar 3.1. Diagram alir S0–S2, cabang spesifikasi L1, lintasan kedua VD2 (L3v), dan S3 (L3), dengan neraca massa (kg/bulan) pada 7,5 t solder/bulan.* **[GAMBAR PERLU DIPERBARUI: `diagram_alir_kolom.png` masih S0–S3 tanpa VD2 dan cabang L1]**

### 3.3 S0 *liquation* dan S1 *drossing* Cu₆Sn₅

**S0.** Solder kasar dilelehkan dalam *kettle* besi tuang pada 250–350 °C. Al padat dan intermetalik Fe naik ke permukaan dan diangkat sebagai *skim*: 890 kg/bulan, membawa 95% Al umpan. Lelehan basah yang terbawa *skim* (3% Sn+Pb) dipulihkan sebagian lewat *sweating*.

**S1.** Lelehan kemudian didinginkan ke dekat *liquidus*, ~250 °C, agar Cu mengkristal sebagai Cu₆Sn₅ yang mengapung. Suhu ini ditentukan dengan CALPHAD (pycalphad [@pycalphad], basis data solder NIST [@nist]).

**Tabel 3.2.** Kelarutan Cu di lelehan S1 menurut suhu (CALPHAD).

| Suhu | Fasa padat setimbang | Cu di lelehan | Cu sisa (kg/bulan) |
|---|---|---|---|
| 250 °C | Cu₆Sn₅ | 0,16% | 10 |
| 300 °C | Cu₆Sn₅ | 0,38% | 23 |
| 350 °C | Cu₃Sn | 0,86% | 54 |
| 400 °C | Cu₃Sn | 1,50% | 94 |

Pada 350 °C, Cu sisa lima kali lebih besar daripada pada 250 °C (Tabel 3.2). Cek konsistensi dengan basis data yang sama memberi Cu cair 0,89% pada 227 °C, sesuai eutektik Sn-0,9Cu. Cu sisa tidak menguap di S2, jadi ikut ke *crude tin*. Batas Cu umpan distilasi industri ≤0,5% [@us938] terpenuhi dengan *drossing* pada 250 °C.

**Lelehan terbawa dan pemisah *dross*.** Padatan *dross* membawa lelehan ~1,5 kg per kg padatan. Angka ini median *dross* Cu industri (0,8–2,8 kg/kg) [@us507; @us761]; analoginya *dross* berbasis sulfida pada *bullion* Pb, bukan Cu₆Sn₅ dalam Sn-Pb, sehingga diacak lebar di Monte Carlo. Mesin pemisah solder-*dross* mengembalikan 80–90% solder dari campuran solder-*dross* oksida [@us370]; model memakai batas bawah 80%. Tanpa pemisah, Sn yang terkunci di *dross* naik dari 608 ke 880 kg/bulan dan NPV L2 turun dari US$0,59 juta ke US$0,16 juta. Pemisah *dross* karena itu adalah bagian inti rute, bukan opsi.

### 3.4 Cabang spesifikasi L1

Paduan S1 melanggar ISO 9453:2006 untuk Sn50/Sn60/Sn63 pada dua unsur: Cu 0,159% (batas 0,08%) dan Zn 0,559% (batas 0,001%) [@iso9453]. Tanpa koreksi, paduan itu bersaing dengan solder skrap pada ~53–55% nilai Sn [@rockaway], bukan pada *payable* paduan 85% yang diasumsikan untuk L1.

Cabang L1 menambah dua langkah di *kettle* yang sama:
- **Zn** dibuang lewat *drossing* klorida dengan NH₄Cl (2,5 kg/kg Zn, 1,5× stoikiometri). Zn teroksidasi sebelum Sn (Bab 2.4), sehingga Sn yang ikut terbuang kecil.
- **Cu** sisa diikat sulfur sebagai Cu₂S (0,33 kg S/kg Cu, ~130% stoikiometri); Cu₂S dominan di bawah 250 °C.

Hasilnya: *dross* L1 141 kg/bulan membawa 51 kg Sn, reagen US$234/tahun, dan SO₂ ~11 kg/tahun ke kap isap. Produk L1 (47,8% Sn, Cu 0,080%, Zn 0,001%) sengaja di bawah rentang Sn50 (49,5–50,5% Sn), sehingga dijual ke produsen solder sebagai bahan baku, bukan solder jadi. Langkah ini menurunkan NPV L1 pada 4,4 t dari US$0,18 juta ke US$0,13 juta, tetapi tanpanya *payable* 85% tidak dapat dipertahankan.

Tiga parameter cabang ini belum bersumber (logam terbawa 3 kg/kg Zn dan Cu yang dibuang, porsi sulfur yang terbakar menjadi SO₂) dan diuji di Fase 0.

### 3.5 S2 distilasi vakum

**Termodinamika.** Faktor pemisahan β_Pb = γ_Pb·p*_Pb/(γ_Sn·p*_Sn) dihitung dengan MIVM [@tao2000] memakai parameter dan tekanan uap Gao dkk. [@gao2018]. Implementasi mereproduksi Tabel 6 sumber itu dalam 0,5%. Pada 900–1.100 °C, β_Pb bernilai 8×10³ sampai 4,6×10⁴: Pb terkonsentrasi di uap, Sn di residu.

**Tabel 3.3.** Suhu minimum agar residu mencapai kadar Pb tertentu (MIVM, kesetimbangan).

| Tekanan | Pb 5% | Pb 1% | Pb 0,1% | Pb 0,05% (LME) |
|---|---|---|---|---|
| 1,2 Pa | 853 °C | 953 °C | 1.121 °C | 1.164 °C |
| 5 Pa | 941 °C | 1.058 °C | 1.244 °C | 1.282 °C |
| 10 Pa | 989 °C | 1.117 °C | 1.308 °C | 1.342 °C |

Satu lintasan pada 1,2 Pa memerlukan ≥953 °C untuk *crude tin* 1% Pb (Tabel 3.3). Untuk Pb 0,05%, suhunya mendekati titik didih Sn murni pada tekanan itu (1.235 °C), sehingga Sn ikut menguap. Inilah dasar termodinamika mengapa kelas LME tidak dicapai dalam satu lintasan.

**Titik desain.** S2 dijalankan pada 982 °C dan 1,2 Pa, titik industri Metallo untuk paduan Sn-Pb yang menghasilkan *crude tin* ~1% Pb [@us938]. MIVM memberi 0,65% Pb di titik itu, jadi titik desain berada 29 K di atas kesetimbangan. Pembanding lain lebih pesimis: pabrik pada paten CN101570827B menyisakan Pb 10–100× di atas kesetimbangan (ΔT 185–323 K) [@cn827], tetapi umpannya paduan ber-Sb 6–13%. Koreksi itu dipakai hanya sebagai batas atas Monte Carlo. Sn di kondensat memakai data industri tahap 1 (0,73%, rentang 0,61–0,85%) [@cn827], bukan nilai kesetimbangan 0,012%, karena percikan dan *entrainment* pada *throughput* industri.

**Tekanan tungku.** Tungku penjual dispesifikasikan 10–30 Pa [@chmm]. Tekanan lebih buruk dikompensasi dengan suhu sampai batas tungku 1.200 °C (asumsi konservatif [@dming]). Pada 10 Pa suhu naik ke 1.146 °C dan NPV L2 hampir tidak berubah (0,58 vs 0,59); pada 30 Pa Pb *crude tin* naik ke 1,67% dan NPV L2 0,53. Kasus yang merugikan adalah tungku 10 Pa yang dijalankan tanpa menaikkan suhu: NPV L2 jatuh ke 0,21. Karena itu, gerbang G1 memakai tekanan dan suhu yang dijamin vendor, bukan spesifikasi katalog.

**Kinetika dan ukuran tungku.** Kesetimbangan tidak menyatakan waktu. Laju penguapan per luas permukaan dihitung dengan persamaan Hertz-Knudsen-Langmuir,

J = α·γ_Pb·x_Pb·p*_Pb·√(M/2πRT),

dengan α efektif 0,13 yang diturunkan dari koefisien perpindahan massa Pb terukur 2,7×10⁻⁶ sampai 1,9×10⁻⁵ m/s pada 1.200–1.400 K [@zhao2017]. Nilai α ini sudah memuat hambatan difusi di lelehan. Laju turun ~49 kali dari Pb 52% ke 1%, jadi sebagian besar waktu habis untuk persen Pb terakhir. Pada luas evaporasi 9 m² (turunan ~1,5 m² per t/hari tungku *multi-tray*, bukan data vendor), satu kampanye S2 (872 kg Sn) selesai dalam 3,7 jam dan VD2 dalam 0,9 jam, di bawah 7,3 jam yang tersirat dari kapasitas *listing*. Operasi kontinu pada keluaran 1% Pb butuh luas berkali lipat, karena laju akhir yang rendah berlaku di seluruh lelehan; itulah alasan tungku industri memakai *tray* bertingkat. Luas evaporasi dan jam operasi per siklus termal dimintakan ke vendor bersama jaminan tekanan **[TM2]**.

### 3.6 Tahap akhir: ke kelas LME atau berhenti di *crude tin*

*Crude tin* S2 (98,6% Sn; 1,0% Pb; 0,33% Cu) belum memenuhi spesifikasi LME: Sn ≥99,85%, Pb ≤0,050%, Cu ≤0,050% [@lme]. Tiga opsi tahap akhir dibandingkan (Tabel 3.4).

**Tabel 3.4.** Opsi tahap akhir ke spesifikasi LME.

| Opsi | Prinsip | Pb produk | Kendala | Status |
|---|---|---|---|---|
| L3: elektrorefining sulfat (S3) | Pb mengendap sebagai PbSO₄ | 99,998% Sn dari anode 2,16% Pb [@ep409] | CAPEX dan operator terbesar; *slime* PbSO₄ dan air asam | Dimodelkan; Ag ke *slime* dan dibayar |
| L3b: *crystallizer* setelah S2 | Kristal kaya Sn, cairan kaya Pb didaur | 0,24% dari umpan ~1% Pb [@us022] | Di atas batas LME 0,050%; tipe Yunnan dirancang untuk umpan Pb >15% dan 5–30 t/hari | Ditolak |
| L3v: sulfur + VD2 | Cu diikat sulfur; Pb diuapkan lagi pada 1.049 °C, 0,5 Pa | 0,0011% di Metallo VD2 [@us022]; model memakai 0,03% | Sb, Bi, As, Ag tidak tersisih dan tinggal di produk | Dimodelkan, bersyarat assay |

**L3v.** Lintasan kedua memakai tungku S2 yang sama, yang pada skala REMIND hanya terpakai 3%. Tambahannya: pompa Roots dan rotari untuk 0,5 Pa, *kettle* sulfur untuk Cu, serta perpipaan dan *cold trap*, dengan CAPEX alat terpasang US$69 ribu. Pembandingnya, blok elektrorefining S3 berharga US$223 ribu termasuk *scrubber* kabut asam. Pada 7,5 t, L3v memberi perolehan Sn 79,1% dan produk 99,88% Sn.

**Anggaran pengotor L3v.** LME membatasi total pengotor 0,15% dan Sb 0,050% [@lme]. L3v tidak punya *slime*, jadi Ag, Cu, Pb, dan Sb sisa tinggal di produk. Pada base (Sb umpan 0,03%, Ag 0,02%), Sb produk 0,015% dan total pengotor 0,130%: lolos. Tabel 3.5 memberi batas umpan.

**Tabel 3.5.** Kadar maksimum unsur minor di umpan agar produk L3v lolos LME.

| Unsur | Batas LME | Penyisihan di S2 dan VD2 | Kadar maks. di umpan | Terukur di solder 60/40 bekas [@ferrell1976] |
|---|---|---|---|---|
| Sb | 0,050% | 83% ke *overhead* VD2 (inferensi satu tabel paten [@us022]) | 0,10% | 0,125% (2 lot) |
| Bi | 0,030% | 95–99% ikut Pb ke kondensat S2 | 0,21% | <0,002–0,02% |
| As | 0,030% | 40–80% menguap di S2 (orde besar) | 0,017% | tidak diukur |
| Ag | total ≤0,15% | tidak menguap [@us938] | ~0,04% | 179 ppm (1 lot) |

Bi bukan kendala karena ikut Pb ke kondensat. Sb dan As menjadi assay yang menentukan bersama Ag. Bila salah satunya di atas batas, produk L3v dijual setara *crude tin* (*payable* 93%), dan NPV turun dari 0,66 ke 0,41.

**Elektrorefining (L3)** tetap relevan pada dua kondisi: Ag umpan cukup tinggi untuk dibayar sebagai *slime*, atau skala besar. Ambang Ag agar L3 mengalahkan L2 adalah 0,088% pada 7,5 t dan 0,030% pada 30 t (Bab 5). Pada L3, Sb, Bi, dan As ~93% ke *slime* (batas bawah pada elektrolit fluosilikat [@yang2025]; partisi pada elektrolit sulfat belum terverifikasi).

**Aturan pemilihan tahap akhir:**
1. Assay ICP-OES Ag, Sb, Bi, dan As pada tiga sampel solder.
2. Bila Sb ≤0,10%, As ≤0,017%, dan Ag ≤~0,04%: tambahkan VD2 (L3v).
3. Bila Ag di atas ambang skala operasi: pertimbangkan S3 (L3).
4. Bila tidak keduanya: berhenti di *crude tin* (L2).

### 3.7 Jawaban RM2

Rute yang dipilih adalah S0 *liquation* (250–350 °C), S1 *drossing* Cu₆Sn₅ pada ~250 °C dengan pemisah *dross*, dan S2 distilasi vakum pada 982 °C dan 1,2 Pa dalam tungku *tray* bertingkat yang dijalankan per kampanye. Distilasi dipilih karena tanpa reagen dan mengubah Pb menjadi produk. Kristalisasi ditolak karena umpan berada di sisi kaya Pb dari eutektik, dan *crystallizer* setelah S2 tidak mencapai batas Pb LME. Tahap akhir ditentukan assay: VD2 di tungku yang sama bila Sb, As, dan Ag rendah; elektrorefining hanya bila Ag tinggi atau skala besar.
