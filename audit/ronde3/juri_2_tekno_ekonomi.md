# Audit Ronde 3, Juri 2: Tekno-Ekonomi (Case 02, EA "Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross")

Peran: juri analis investasi industri proses. Kriteria yang dinilai: Kelayakan dan implementasi (15%), Data, referensi, dan asumsi (10%), Koherensi argumentasi (5%).

**Bahan yang diperiksa.**
- PDF final `paper/output/Pemurnian Bertahap ... .pdf` (29 halaman; isi hlm. 1–4, pustaka hlm. 5–7, lampiran hlm. 8–29). Seluruh teks dibaca lewat pymupdf. Hlm. 3 dilihat sebagai gambar, begitu pula `EA/lampiran/gambar/pohon_keputusan.png`, `peta_keputusan.png`, `ketidakpastian.png`, dan `peta_jalan.png`.
- Sumber: `paper/script/content.py` (abstrak, isi, kesimpulan) dan `EA/lampiran/Lampiran_L_peta_jalan.md`.
- Model: `model/case02_model.py`, khususnya `LEVEL`, `tea()`, fungsi ambang, `SEBARAN`, `TORNADO`, `cek()`, `laporan()` bagian G dan I, serta `angka_naskah()`.
- Pendukung: `audit/waterfall.md` dan `audit/RENCANA_langkah5_perbaikan.md`, hanya untuk mengetahui klaim perbaikan tim.

**Cara uji.** Model disalin ke `C:\Users\LENOVO\AppData\Local\Temp\claude\s\683077359792\scratchpad\j2r3\model_copy\`. Skrip uji `t1.py`–`t7.py` ada di folder yang sama. `cek()` lolos. `angka_naskah(mc=False)` identik dengan `model/angka_naskah.json` untuk semua kunci non-MC. Monte Carlo (seed 42, 10.000 iterasi) mereproduksi persis peluang 46/15/31/8%, rata-rata −0,33/−0,07/−0,24, EVPI US$296.651, dan EVPPI p0 US$232.938. Tidak ada file proyek yang diubah selain laporan ini.

**Status bukti.** **TV-S** = terverifikasi dari sumber atau dari naskah sendiri. **TV-M** = terverifikasi dengan menjalankan model atau menghitung ulang. **D** = dugaan atau penalaran juri.

---

## 1. Ringkasan

Naskah ronde 3 menjawab kritik pokok ronde 2 dengan jujur. Pemulihan dross dan payable L1 kini diacak di Monte Carlo. Rata-rata NPV yang negatif diakui di abstrak. Rekomendasi diubah menjadi "data dulu, baru bangun" dengan ambang berangka per skala. Arah keputusannya benar: menurut uji saya, data Fase 0 menangkap sebagian besar nilai informasi (lihat bagian 4).

Cacat utamanya kini ada pada **cara aturan itu dioperasikan**:
1. Setiap ambang gerbang dihitung satu per satu, dengan syarat lain pada nilai base. Gabungannya dipakai sebagai syarat cukup di abstrak, Gambar 3, dan Lampiran L. Bila semua syarat G0 tepat terpenuhi, NPV L1 justru **−US$0,22 juta** (4,4 t) atau **−US$0,52 juta** (7,5 t) (E3-01).
2. Klaim "selisih L1 − p0 minimum hampir tidak bergantung p0" salah. Kesalahan ini sudah terlihat dari Tabel 3 sendiri (E3-02).
3. Kalimat utama abstrak, "rata-rata NPV Monte Carlo negatif", berbalik tanda bila iterasi yang tidak fisik dibuang, yaitu iterasi di mana solder kasar dibayar lebih mahal daripada paduan bersihnya (E3-03).

**Temuan baru ronde 3:**

| Tingkat | Jumlah | ID |
|---|---|---|
| FATAL | 0 | – |
| BESAR | 1 | E3-01 |
| SEDANG | 4 | E3-02, E3-03, E3-04, E3-05 |
| KECIL | 4 | E3-06, E3-07, E3-08, E3-09 |

**Status temuan ronde 2 (14):** SELESAI 5, SEBAGIAN 7, MASIH ADA 2, TIDAK RELEVAN LAGI 0.

---

## 2. Status temuan ronde 2

| ID | Inti temuan ronde 2 | Status | Bukti singkat |
|---|---|---|---|
| E2-01 | Payable L1 85% dibantah sumber p0 [13] | **SEBAGIAN** | Payable 85/93/98% kini disebut asumsi, dan harga lapak ~53–55% dikutip sebagai satu-satunya harga pasar (hlm. 3; Lampiran G hlm. 16). Payable L1 diacak 55–90% di MC (`SEBARAN` `d_pay_L1`). G0 dinyatakan sebagai selisih L1 − p0. **Sisa masalah:** base tetap 85% tanpa kuotasi, dan naskah tidak menulis akibatnya. Pada satu-satunya data pasar (selisih ~0 poin), G0 gagal jauh (butuh 21,8 poin). Rumusan selisihnya pun salah (E3-02). |
| E2-02 | Kebaruan (pemulihan dross 80%) tidak diuji | **SELESAI** | `s1_pulih_a` 0,4/0,8/0,9 dan `capex_pulih_a` masuk `SEBARAN` dan `TORNADO`. Parameter mati `s1_dross_pulih` dihapus. Tornado L2: 0,19–0,79 (hlm. 21). Uji lab menjadi syarat G0 dengan ambang 43% pada 4,4 t. "Pada asumsi dasar" ditulis di abstrak. |
| E2-03 | "L2 optimum" bertentangan dengan MC sendiri | **SEBAGIAN** | Rata-rata NPV dilaporkan di isi (hlm. 4), dan kesimpulan (4) menjadi "data dulu". **Sisa:** (a) Lampiran I.2 dan Gambar I.1a memilih L3 pada 30 t (rata-rata 2,06 > 1,69; L3 terbaik 48%), sedangkan kesimpulan (3) menulis "L3 baru unggul di atas 77 t". (b) Lampiran I.1 menulis "Level dengan rata-rata NPV tertinggi: L2" padahal ketiganya negatif, sehingga keputusan Bayes adalah L0 (E3-06). (c) IRR inkremental tidak ditambahkan. |
| E2-04 | "Silang L2–L3 tidak bergantung p0" salah; 77 t rapuh | **SEBAGIAN** | Klaim dihapus. Kini tertulis "bergeser dengan p0", dan ada rentang 53,4–140 t untuk eksponen CAPEX (hlm. 17). **Sisa:** kesimpulan (3) dan G2 Lampiran L masih memakai satu angka "77 t". Ramp L3 0,25 tetap tidak konsisten dengan peta jalan: tahun 1 hanya berisi L1, setara ~38% ΔEBITDA L3 menurut komentar model sendiri (`case02_model.py:169-171`). "Dibulatkan 0,25" bukan pembulatan. |
| E2-05 | Impas L3–L2 6,5 poin adalah artefak batas | **SELESAI** | Kini "tidak tercapai = L3 butuh payable katode di atas 99,5%" (hlm. 17). `cek()` (p) menguji ini. |
| E2-06 | Pohon keputusan tidak konsisten dengan G0 dan model | **SEBAGIAN** | Ambang tunggal 6,3 t dan 7,0 poin diganti tabel per skala di Gambar 3. G0 di Gambar 3 cocok dengan Lampiran L. **Sisa:** ambang satu per satu dipakai bersama (E3-01). Syarat G1 dan G2 berbeda antara abstrak, Gambar 3, Lampiran L, dan Gambar L.1 (E3-04). |
| E2-07 | Biaya per kg Sn menyesatkan; pendapatan Sn/Pb tidak dipisah | **SEBAGIAN** | Baris biaya per kg Sn dihapus dari Tabel 3. Skala impas dilaporkan (L1 2,3 t, L2 3,3 t; hlm. 4 dan 17). **Sisa:** pendapatan Sn dan Pb terpisah tetap tidak ada di mana pun (grep `output_case02.md`, `content.py`). Harga Sn impas tidak ada. Lampiran F.1 masih memuat "biaya terlevelisasi per kg Sn" 3,15/5,36/9,25 tanpa biaya umpan. |
| E2-08 | Skala 4,4 t sebagai titik; G0 tidak menguji skala | **SELESAI** | "Solder paling banyak ~4,4 t/bulan; porsi board TV diukur di Fase 0" (hlm. 3–4). G0 memuat "skala ≥2,3 t/bulan" (Gambar 3, Lampiran L). |
| E2-09 | CAPEX S2 tidak menutup; tungku tidak mencapai 1,2 Pa | **SEBAGIAN** | Tekanan kini dimodelkan (kopel suhu–tekanan, Lampiran C hlm. 13). Syarat vendor ≤27,5 Pa pada ≤1.200 °C masuk G1. **Sisa:** aritmetika "US$50 rb × 2,5 + L1" = US$245 rb, sedangkan model US$320 rb (hlm. 10, tidak berubah). Titik balik pengali CAPEX tidak ditulis. Batas 1.200 °C diambil dari penjual lain (E3-08). |
| E2-10 | Rentang p0 tornado ≠ MC | **MASIH ADA** | Tornado I.4, I.5, dan Gambar I.1c masih memakai p0 0,40 → 0,77 (`TORNADO` baris 1), sedangkan MC dan Lampiran A memakai 0,40–0,90. |
| E2-11 | "% L0" hanya mengulang prior p0 | **MASIH ADA** | "46% L0" dan rata-rata negatif dilaporkan tanpa MC bersyarat p0. Kini lebih berat karena menjadi kalimat utama abstrak (E3-03). |
| E2-12 | "86% logam umpan" | **SELESAI** | "86% Sn+Pb umpan menjadi produk jual" (hlm. 4). |
| E2-13 | Kesimpulan (4) mencampur ambang antarskala | **SELESAI** | Kalimat diganti. Masalah pencampuran skala kini pindah ke abstrak (E3-04). |
| E2-14 | Urutan prioritas "mengikuti EVPPI" tidak dihitung | **SEBAGIAN** | `s1_pulih_a` kini punya EVPPI (US$19,7 rb). **Sisa:** skala tetap tidak disampel. Kredit dross (EVPPI US$26,7 rb, **terbesar kedua** pada 7,5 t) tidak ada di daftar prioritas (E3-05). CAPEX disebut "rentang tornado terbesar kedua" (Lampiran L.2 baris 7), padahal di tornado L2 CAPEX ketiga (0,55, di bawah pemulihan dross 0,60) dan di tornado L1 4,4 t kesepuluh. |

Catatan warisan ronde 1 yang masih terlihat dan tidak dihitung ulang sebagai temuan baru:
- Modal kerja L2 = L3 = US$85 rb (E-11).
- "Biaya listrik total US$38,6/t umpan (L3)" tanpa start-up (Lampiran E hlm. 14; E-17).
- Toll refining "adalah peluang … tanpa CAPEX tambahan" di Lampiran E (hlm. 15; E-19), padahal L.4 sudah berhati-hati.

---

## 3. Temuan baru

### E3-01. Ambang gerbang dihitung satu per satu tetapi dipakai bersama; lolos semua gerbang bisa berarti rugi besar
- **Tingkat:** BESAR. **Jenis:** SALAH (logika aturan keputusan).
- **Klaim:**
  - Abstrak (hlm. 1; `content.py:42-45`): "*kettle* L1 bila solder ≥2,3 t/bulan, kuotasi paduan ≥21,8 poin di atas *payable* solder kasar, dan uji lab pemisah memulihkan ≥43% lelehan pada 4,4 t/bulan; tungku L2 bila *crude tin* dibayar ≥7,0 poin di atas paduan dan tungku mencapai ≤27,5 Pa."
  - Gambar 3: "G0: payable paduan L1 − p0 **dan** pemulihan dross ≥ tabel?" dan "G1: crude tin − paduan L1 ≥ tabel, tungku ≤27,5 Pa?"
  - Lampiran G (hlm. 16) dan Lampiran L (hlm. 27): "Semua syarat dihitung dengan parameter lain pada nilai base."
- **Pertanyaan juri:** "Misalkan Fase 0 memberi tepat angka abstrak Anda: kuotasi paduan 21,8 poin di atas p0 dan uji lab 43% pada 4,4 t. Semua gerbang lolos. Berapa NPV L1 menurut model Anda?"
- **Mengapa cacat:**
  1. Ambang selisih 21,8 poin dihitung dengan pemulihan 80%. Ambang pemulihan 43% dihitung dengan selisih 30 poin (85 − 55). Ambang skala 2,3 t dihitung dengan keduanya pada base. Masing-masing hanya membuat NPV = 0 bila syarat lain berada di base, sehingga gabungannya bukan syarat cukup. Hasil model (TV-M):

     | Kondisi (tepat di ambang) | NPV L1 |
     |---|---|
     | 4,4 t; selisih 21,8; pemulihan 43% | **−US$218 rb** |
     | 7,5 t; selisih 18,0; pemulihan 25% | **−US$518 rb** |
     | 2,5 t; selisih 28,4; pemulihan 73% | −US$26 rb |
     | Abstrak harfiah: 2,3 t; 21,8 poin; 43% | −US$237 rb |

  2. G1 mengalami hal yang sama. Batas 27,5 Pa dihitung pada selisih 8,0 poin. Pada selisih 7,0 poin, yang masih lolos G1, tekanan maksimum hanya **8,6 Pa**. Pada 7,0 poin dan 27,5 Pa, NPV L2 lebih rendah **US$49 rb** daripada L1 (TV-M).
  3. Self-check model hanya menguji tiap ambang sendiri-sendiri (`cek()` (o), `case02_model.py:811-821`). Kombinasinya tidak pernah diuji.
  4. Uji MC dengan sebaran tim sendiri, aturan diterapkan per iterasi (TV-M):

     | Skala | P(NPV L1 < 0 \| lolos G0) | E[NPV] aturan naskah | E[NPV] aturan gabungan* | E[maks] info sempurna |
     |---|---|---|---|---|
     | 7,5 t | **20%** | US$213 rb | US$259 rb | US$297 rb |
     | 4,4 t | **23%** | US$60 rb | US$67 rb | US$86 rb |

     \*Aturan gabungan: level dipilih dari NPV model dengan semua besaran terukur Fase 0 (p0, payable L1/L2, pemulihan, tekanan, Ag) dimasukkan bersama, dan parameter lain di base. Aturan gabungan tetap gagal 15% (7,5 t) dan 24% (4,4 t), karena CAPEX, kredit dross, dan lelehan terbawa tidak digerbang. Ambang ditetapkan tepat di NPV = 0 tanpa margin.
- **Status bukti:** TV-M; TV-S untuk kutipan.
- **Perbaikan yang memuaskan:** ganti daftar ambang dengan satu syarat. Masukkan semua besaran terukur Fase 0 ke model sekaligus, lalu bangun bila NPV ≥ margin (misalnya ≥ 0 pada CAPEX ×1,2), atau bila P(NPV > 0 | data) ≥ 80%. Bila tabel tetap ingin dipakai, beri kurva iso-NPV dua dimensi (selisih × pemulihan) per skala. Ubah kalimat abstrak menjadi "syarat perlu, bukan cukup". Tambahkan uji gabungan ke `cek()`.
- **Usaha:** kecil sampai sedang (fungsi sudah ada; perlu teks dan satu gambar kecil).

### E3-02. "Selisih L1 − p0 minimum hampir tidak bergantung p0" salah, dan Tabel 3 sendiri membantahnya
- **Tingkat:** SEDANG. **Jenis:** SALAH.
- **Klaim:** "Selisih L1 − p0 minimum hampir tidak bergantung p0, karena kedua *payable* dikalikan Sn yang sama" (Lampiran G hlm. 17; `case02_model.py:1190`). G0 memakai satu angka per skala (18,0 poin pada 7,5 t; 21,8 pada 4,4 t).
- **Pertanyaan juri:** "Tabel 3 Anda menulis ambang p0 L1 64,4% dengan payable L1 85%. Itu berarti selisih 20,6 poin, bukan 18,0. Bila pembeli menawar p0 75% dan paduan 93% (selisih 18), apakah L1 layak pada 7,5 t?"
- **Mengapa cacat:**
  1. Kedua payable tidak dikalikan Sn yang sama. p0 dikalikan Sn umpan (3.253 kg/bulan), sedangkan payable L1 dikalikan Sn di paduan (2.574 kg; perolehan 79,1%) ditambah Pb 60%. Akibatnya, setiap kenaikan p0 sebesar 1 poin menuntut kenaikan payable L1 sekitar 1,28 poin.
  2. Selisih minimum yang sebenarnya (TV-M):

     | Skala | p0 40% | 55% | 65% | 75% | 85% |
     |---|---|---|---|---|---|
     | 4,4 t | 17,6 | 21,8 | 24,7 | 27,5 | 30,3 |
     | 7,5 t | 13,8 | 18,0 | 20,8 | 23,6 | 26,5 |

  3. Contoh: p0 75% dan paduan 93% pada 7,5 t memberi NPV L1 **−US$288 rb**, padahal lolos G0 (18 ≥ 18,0). Pada 4,4 t, p0 75% dengan selisih 21,8 dan pemulihan 80% memberi −US$171 rb. Sebaliknya, pada p0 40% gerbang terlalu ketat dan menolak proyek layak.
  4. Akibatnya, kasus "p0 di antara 64,4 dan 65,4% → L1 transisi" di Lampiran L (hlm. 28) lolos G0 hanya karena rumus yang salah.
- **Status bukti:** TV-M; TV-S (Tabel 3 vs Lampiran G, dapat dihitung dengan tangan).
- **Perbaikan:** nyatakan G0 sebagai "payable L1 ≥ a + b·p0" (pada 7,5 t, a + b·p0 ≈ 73,0 + 1,28 (p0 − 55)), atau tabel dua dimensi skala × p0. Hapus kalimat "hampir tidak bergantung p0".
- **Usaha:** kecil.

### E3-03. "Rata-rata NPV Monte Carlo negatif" bergantung pada iterasi tidak fisik dan ekor prior p0
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "… tetapi rata-rata NPV Monte Carlo negatif dan nilai informasi sempurna US$297 ribu" (abstrak). "(4) Karena rata-rata NPV Monte Carlo negatif, REMIND sebaiknya mengambil data dulu" (kesimpulan). "Sebaran input … saling bebas" (Lampiran I.1).
- **Pertanyaan juri:** "Di berapa persen iterasi Anda, solder kasar yang kotor (Al 10%, Cu 4,6%) dibayar lebih mahal per kg Sn daripada paduan bersihnya sendiri? Apa yang terjadi pada rata-rata NPV bila iterasi itu dibuang?"
- **Mengapa cacat (TV-M, sampel MC tim, 7,5 t):**
  1. p0 (0,40/0,55/0,90) dan payable L1 (0,55/0,85/0,90) diacak saling bebas. Akibatnya, pada **13,6%** iterasi p0 > payable L1. Pembeli membayar solder kotor lebih tinggi daripada paduan bersih, padahal tim sendiri mengusulkan kuotasi "dari pembeli yang sama" (Lampiran L.2 prioritas 1).
  2. Rata-rata NPV L1/L2/L3 bila iterasi itu dibuang: −0,13 / **+0,07** / −0,10 juta. Bila p0 ≤ 70%: −0,04 / **+0,21** / +0,04. Pada p0 53–57% (base tim): +0,10 / **+0,34** / +0,17, dan L0 terbaik hanya 7% (bukan 46%).
  3. Batas atas p0 90% dipilih "agar mencakup kemungkinan REMIND sudah menerima di atas ambang" (Lampiran A hlm. 9). Itu pilihan prior, bukan informasi proyek. Padahal REMIND sudah mengetahui p0-nya sendiri.
  4. Kesimpulan "data dulu" tetap benar, tetapi alasannya bukan tanda rata-rata NPV. Alasannya EVPI lebih besar daripada biaya menunda. Bila rata-rata positif pun, data dulu tetap bisa optimal.
- **Status bukti:** TV-M; TV-S (Lampiran A, I.1).
- **Perbaikan:** korelasikan p0 dan payable L1 (atau batasi p0 ≤ payable L1), atau laporkan MC bersyarat p0 (kurva peluang terhadap p0). Ganti alasan di abstrak dan kesimpulan (4) menjadi "nilai informasi Fase 0 (US$… rb) jauh di atas biaya dan penundaannya".
- **Usaha:** kecil.

### E3-04. Gerbang berbeda di empat tempat, dan abstrak mencampur ambang antarskala
- **Tingkat:** SEDANG. **Jenis:** SALAH / TIDAK JELAS (koherensi).
- **Klaim:**
  - Abstrak: syarat L1 diberi pada 4,4 t (21,8 poin; 43%), syarat L2 pada 7,5 t (7,0 poin; 27,5 Pa), dan skala pada 2,3 t.
  - Gambar 3 G1: "crude tin − paduan L1 ≥ tabel, tungku ≤27,5 Pa" tanpa syarat skala, dengan tabel 10,8 poin pada 4,4 t.
  - Lampiran L G1 (hlm. 27): "skala ≥6,3 t/bulan, selisih … ≥7,0 poin …, **dan** tungku ≤27,5 Pa". Tabel "Bila gerbang gagal": "Skala di bawah 6,3 t/bulan → Bertahan di L1".
  - Gambar L.1: "G1: crude tin − L1 ≥7,0 poin (7,5 t); tungku ≤27,5 Pa" (tanpa skala). G0 di gambar yang sama memakai angka 4,4 t.
  - Lampiran L G2: "skala ≥77 t/bulan **atau** Ag … di atas ambang". Gambar 3 G2: hanya "Ag ≥ tabel; Sb, Bi, As di bawah batas LME".
- **Pertanyaan juri:** "REMIND di 4,4 t mendapat selisih crude tin 11 poin dan tungku 20 Pa. Gambar 3 menyuruh membangun L2, Lampiran L menyuruh bertahan di L1. Mana yang berlaku, dan apa kata model?"
- **Mengapa cacat (TV-M kecuali disebut):**
  1. Pada 4,4 t dengan 10,8 poin, L2 ≥ L1 hanya bila tekanan ≤ **8,6 Pa**. Pada 27,5 Pa, L2 kalah US$29 rb. Gambar 3 memilih L2, Lampiran L memilih L1, dan model memilih L1. Batas tekanan per skala (4,4 t "–"; 15 t 75 Pa) ada di Lampiran G, tetapi tidak di Gambar 3.
  2. "Skala ≥77 t **atau** Ag" salah untuk Ag rendah. Pada Ag 0%, L3 baru melampaui L2 di 390 t (Lampiran H hlm. 18).
  3. "Di bawah batas LME" untuk Sb/Bi/As di Gambar 3 berbeda dengan batas umpan di Lampiran H (0,25/0,15/0,15%, lima kali batas LME).
  4. Abstrak memadukan syarat L1 pada skala realistis dengan syarat L2 pada skala brief. Pembaca abstrak saja akan memakai 7,0 poin dan 27,5 Pa pada 4,4 t, padahal ambang di sana 10,8 poin dan ≤8,6 Pa (TV-S/TV-M).
- **Status bukti:** TV-S (empat lokasi teks/gambar); TV-M (butir 1–2).
- **Perbaikan:** satu sumber gerbang (Lampiran L), dan Gambar 3, Gambar L.1, serta abstrak merujuk ke sana. Di abstrak, pakai satu skala (4,4 t) untuk L1 dan L2. Tambah baris tekanan per skala di tabel Gambar 3. Ganti "atau" G2 dengan ambang Ag per skala.
- **Usaha:** kecil.

### E3-05. Kredit dross, parameter dengan nilai informasi terbesar kedua, tidak digerbang; ambang G0 bergeser besar bila dross menjadi B3
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:**
  - "Urutan prioritas mengikuti nilai informasi (EVPPI, Lampiran I)" (Lampiran L.2 hlm. 28).
  - Dross diserahkan "dengan kompensasi US$2,5/kg, setara harga lapak dross solder [13]" (hlm. 2). Lampiran A mengakui: "Pembanding tidak setara: dross lapak berupa oksida, dross S1 kaya Cu6Sn5."
  - Lampiran K: "kode limbah dross belum dikonfirmasi".
- **Pertanyaan juri:** "EVPPI kredit dross Anda US$26,7 rb, lebih besar dari pemulihan dross (US$19,7 rb) yang Anda jadikan syarat G0. Di mana kuotasi pemanfaat B3 untuk dross di Fase 0, dan berapa ambang G0 bila dross ternyata berbiaya?"
- **Mengapa cacat:**
  1. EVPPI pada 7,5 t (Lampiran I.3; TV-M): p0 233 rb, **pay_dross_sn 26,7 rb**, d_pay_L1 23,5 rb, s1_pulih_a 19,7 rb, m_capex 16,3 rb. Kredit dross tidak ada di daftar prioritas L.2, tidak ada di kegiatan Fase 0, dan tidak ada di gerbang mana pun.
  2. Ambang G0 pada 4,4 t bila dross menjadi B3 berbiaya (TV-M): selisih 21,8 → **24,9 poin**, pemulihan 43% → **60%**, skala minimum 2,3 → **2,8 t**. Pada kredit 0 tanpa biaya: 24,6 poin, 58%, dan 2,7 t. Tabel ambang hanya diberi untuk skenario dross dijual.
  3. Urutan L.2 tidak mengikuti EVPPI. CAPEX (EVPPI 16 rb) berada di urutan 7, di bawah tekanan tungku (6 rb) dan Sn ke katode (1 rb).
- **Status bukti:** TV-M; TV-S (Lampiran A, I.3, K, L.2).
- **Perbaikan:** tambahkan "penawaran tertulis pemanfaat/pengolah B3 untuk dross S1 (kompensasi atau biaya)" ke Fase 0, dan jadikan syarat G0. Beri ambang G0 untuk kedua skenario dross. Tulis urutan L.2 sesuai EVPPI, atau sebut terang mana yang berdasarkan penilaian tim.
- **Usaha:** kecil.

### E3-06. Pemakaian EVPI dan "level dengan rata-rata tertinggi" kurang tepat
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:**
  - "Nilai informasi sempurna US$297 ribu, US$233 ribu **di antaranya** dari p0" (hlm. 4).
  - "EVPI pada 7,5 t adalah US$297 ribu, jadi biaya validasi Fase 0 tidak boleh melebihi angka ini" (Lampiran L.2).
  - "Level dengan rata-rata NPV tertinggi: L2" (Lampiran I.1).
- **Mengapa cacat (TV-M):**
  1. EVPPI tidak aditif terhadap EVPI. Jumlah EVPPI ke-27 parameter adalah US$362 rb, lebih besar dari EVPI 297 rb, jadi "di antaranya" salah makna.
  2. Tim sendiri menyebut skala realistis 4,4 t. Di sana EVPI hanya **US$86 rb**, jadi plafon biaya Fase 0 yang relevan sekitar sepertiga dari angka yang ditulis. Sebagian EVPI pun datang dari iterasi tidak fisik (E3-03).
  3. Karena ketiga rata-rata negatif, keputusan Bayes adalah L0. `angka_naskah` sudah benar (`mc_terbaik_rata` = L0), tetapi teks laporan (`case02_model.py:1276-1278`) mengambil maksimum tanpa L0.
- **Perbaikan:** "EVPPI p0 sendiri US$233 rb". Pakai EVPI pada 4,4 t sebagai plafon. Tulis "L0 (tidak ada level dengan rata-rata positif)".
- **Usaha:** kecil.

### E3-07. Kuotasi paduan L1 di G0 tidak menyebut basis Pb
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim:** "kuotasi paduan ≥21,8 poin di atas *payable* solder kasar" (abstrak). Model membayar L1 = 85% Sn **+ 60% Pb** (Lampiran A hlm. 10), sedangkan p0 hanya atas nilai Sn (`tea()`: `pend_0 = sn_t × p0 × harga_sn`).
- **Mengapa cacat:** kredit Pb 60% pada L1 setara **2,9 poin** payable Sn (TV-M). Harga lapak [13] dinyatakan per lb paduan tanpa kredit Pb terpisah. Bila pembeli mengutip paduan dengan basis yang sama seperti lapak, ambang 21,8 sebenarnya ~24,7 poin.
- **Perbaikan:** definisikan kuotasi dalam US$/kg paduan dan konversikan secara eksplisit, atau nyatakan "payable Sn, dengan Pb dibayar ≥60% LME".
- **Usaha:** kecil.

### E3-08. Batas suhu tungku 1.200 °C diambil dari tungku lain, bukan tungku yang dihargai
- **Tingkat:** KECIL. **Jenis:** TIDAK DIDUKUNG.
- **Klaim:** "Tungku yang dihargai hanya sampai 1.200 °C [16]" (hlm. 4).
- **Mengapa cacat:** tungku yang dihargai adalah [30] (CHMM 6 t/hari, US$50 rb; Lampiran A `s2_kapasitas`). [16] adalah unit penjual lain berkapasitas "5–100 kg/batch" (Lampiran A hlm. 10), dan rentang 10–30 Pa diambil dari penjual ketiga [25]. Harga, kapasitas, tekanan, dan suhu maksimum S2 dirakit dari tiga penjual berbeda. Batas 1.200 °C menentukan ambang 27,5 Pa di G1 (TV-S dari naskah; listing tidak saya buka).
- **Perbaikan:** tulis "suhu maksimum dari penjual [16]; tungku yang dihargai [30] belum diketahui batas suhunya", dan masukkan jaminan suhu ke penawaran vendor (sudah ada di Fase 0).
- **Usaha:** kecil.

### E3-09. Satuan dan rujukan di Lampiran I
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Klaim dan masalah:**
  - Tornado I.4 dan I.5: "Geser payable produk (poin) −0,05 → 0,03" dan "Geser payable paduan L1 (poin) −0,3 → 0,05". Satuannya "poin", tetapi nilainya fraksi (−0,05 berarti −5 poin).
  - Catatan I.3: "Estimasi binning … dari sampel Lampiran I–9.2" adalah sisa penomoran "§9.1–9.2" dari `output_case02.md`.
  - G.2: "bergeser dengan p0 (Lampiran G)" merujuk ke dirinya sendiri.
- **Perbaikan:** tulis −5 → +3 poin, dan perbaiki rujukan. **Usaha:** kecil.

---

## 4. Sudah diperiksa, kokoh

- **Angka naskah = model = JSON.** Abstrak; Tabel 2; Tabel 3 (CAPEX 132/332/632; OPEX 74/106/164; NPV 0,61/0,67/0,35; B3 0,46/0,51/0,20; IRR 60/39/21%; payback 1,8/2,7/4,2; ambang 64,4/65,4/60,6%); F.1, F.2 (NPV US$665.920); G.1; tabel syarat per skala (ambang p0, payable minimum, selisih, pemulihan, impas L2−L1, tekanan 27,5/75,3/99,8 Pa); skala minimum 2,26/3,35 t; G.2 (6,3/76,8/14,4 t); G.3; H (Ag 0,218/0,137/0,105/0,067/0,042%); I.1–I.2; EVPI US$296.651; EVPPI p0 US$232.938. Semua tereproduksi persis (TV-M).
- **Gambar 3 (tabel) = Lampiran G = model** (28,4/21,8/18,0/15,0/13,2 poin; 73/43/25/11/3%; –/10,8/7,0/4,2/2,8 poin; Ag 0,22/0,15/0,11/0,07/0,04%). **Gambar 4 = G.3**: batas L1/L2 ~6,3–6,6 t, batas L0 di 64–65% pada 7,5 t, dan batas L3 bergeser dari ~110 t (p0 40%) ke ~60 t (p0 65–70%). **Gambar 2 = Lampiran F**: enam pasang NPV pada 7,5 t dan 4,4 t. **Gambar I.1a** cocok dengan I.1 dan I.2.
- **Tiap ambang benar secara individual.** NPV = 0 tepat di ambangnya (`cek()` (o) dan uji saya). Masalahnya hanya pada pemakaian gabungan (E3-01).
- **"Parameter lain bernilai base" bukan sumber bias utama.** Bila parameter non-gerbang diganti rata-rata sebarannya (CAPEX 1,17×, lelehan terbawa 1,7, w_v1 0,33, kredit dross 0,17, ΔT 117 K, dan seterusnya), ambang G0 hampir sama: selisih 22,1 vs 21,8 poin (4,4 t) dan 17,8 vs 18,0 (7,5 t); pemulihan 45% vs 43%; skala 2,4 vs 2,3 t. Rata-rata NPV yang negatif terutama datang dari parameter yang memang digerbang (p0, payable L1). Jadi ambang "pada base" tetap bermakna sebagai syarat perlu (TV-M).
- **Arah "data dulu, baru bangun" benar.** Di bawah prior tim, membangun sekarang punya E[NPV] < 0. Data yang memang diambil di Fase 0 (p0, payable L1/L2, pemulihan, tekanan, Ag), bila dipakai bersama, menangkap US$259 rb dari EVPI US$297 rb (87%) pada 7,5 t dan US$67 rb dari 86 rb pada 4,4 t (TV-M). Urutan L1 → L2 → L3 tanpa aset terbuang juga logis.
- **Asumsi harga dan payable diakui terang.** Harga Sn/Pb dan kurs berasal dari brief (LME 24 Nov 2026). Payable 85/93/98% ditulis "asumsi" di isi hlm. 3, Lampiran A, G, dan J. Payable Pb 70% bersumber [32]. p0 bersumber [13] dengan catatan "cenderung batas atas". Pembeli domestik: "belum ada kuotasi tertulis".
- **Pemulihan dross dan tekanan S2 masuk MC.** Ada 27 parameter, dan jumlah itu benar. Tidak ada lagi parameter mati yang berpengaruh nol di rute usulan. Kopel tekanan–suhu (Lampiran C) konsisten: 10 Pa → 1.146 °C, NPV 0,66; 30 Pa → L1; 10 Pa tanpa menaikkan suhu → 0,30.
- **Mekanika arus kas** (inkremental, pajak 22%, susut 16 th dengan nilai buku sisa di tahun 10, modal kerja keluar dan pulih, ramp tahun 1) tercek ulang lewat F.2. IRR dan payback cocok.
- **Perbaikan ronde 2 yang benar:** impas L3–L2 "tidak tercapai", "86% Sn+Pb umpan", skala realistis sebagai batas atas, dan porsi board TV diukur di Fase 0.

## 5. Tidak sempat atau tidak bisa diperiksa

- Sumber daring ([13] Rockaway, [16] Dming, [25] CHMM, [30] Alibaba, [32] MetalCharts) tidak dibuka ulang. Kecocokan harga, suhu maksimum, dan tekanan dengan listing tidak diverifikasi. Status E3-08 hanya dari isi naskah.
- Sobol dan EVPPI pada 30 t tidak dihitung ulang. Yang dicek hanya EVPI, EVPPI p0, dan empat EVPPI pada 7,5 t.
- `waterfall.py` tidak dijalankan ulang. Hanya `audit/waterfall.md` yang dibaca.
- Case brief dan Guidebook tidak dibaca ulang. Butir wajib brief (pendapatan Sn/Pb) mengacu pada pemeriksaan ronde 2.
- Kelayakan jadwal Fase 0 tiga bulan (perubahan Persetujuan Lingkungan, Persetujuan Teknis, dan uji lab sekaligus) tidak dinilai. Ini wilayah Juri 3 dan 4.
- Biaya Fase 0 (analisis, dokumen lingkungan, uji lab) tidak diestimasi di naskah, jadi tidak bisa dibandingkan dengan EVPI.

## 6. Skor

| Kriteria | Ronde 2 | Ronde 3 | Alasan |
|---|---|---|---|
| Kelayakan dan implementasi (15%) | 70 | **74** | Naik. Kebaruan kini diuji di MC dan tornado. Rata-rata NPV negatif diakui. Rekomendasi diubah menjadi investasi bertahap berbasis data dengan ambang berangka per skala. Arah keputusan ini terbukti bernilai (87% EVPI tertangkap). Ditahan oleh aturan gerbang yang dioperasikan salah: ambang satu per satu dipakai sebagai syarat cukup, sehingga lolos semua gerbang bisa berarti NPV −US$0,2 sampai −0,5 juta (E3-01). Rumus selisih L1 − p0 juga salah (E3-02), dan dross offtake tidak digerbang (E3-05). |
| Data, referensi, dan asumsi (10%) | 60 | **63** | Naik sedikit. Payable diakui asumsi di isi dan diberi rentang yang mencakup satu-satunya harga pasar. Tekanan tungku dikaitkan ke listing vendor. Pemulihan dross diberi rentang 40–90%. Ditahan oleh beberapa hal: tidak ada satu pun kuotasi untuk payable, p0, maupun kredit dross; aritmetika CAPEX S2 masih tidak menutup; spesifikasi S2 dirakit dari tiga penjual; dan prior p0 sampai 90% saling bebas dengan payable L1 menghasilkan iterasi tidak fisik yang menentukan tanda rata-rata NPV (E3-03). |
| Koherensi argumentasi (5%) | 65 | **68** | Naik. Alur kini konsisten: asumsi dasar → ketidakpastian → nilai informasi → gerbang. Klaim "tidak bergantung p0" dan tabel impas palsu sudah hilang. Ditahan oleh gerbang yang berbeda di abstrak, Gambar 3, Lampiran L, dan Gambar L.1 (E3-04), klaim "hampir tidak bergantung p0" yang dibantah Tabel 3 sendiri (E3-02), dan kesimpulan "L3 di atas 77 t" yang bertentangan dengan MC 30 t. |

Skor tertimbang kontribusi kriteria Juri 2 terhadap total: 0,15 × 74 + 0,10 × 63 + 0,05 × 68 = **20,8 dari 30** (ronde 2: 19,8).

## 7. Tiga pertanyaan paling mematikan

1. **(E3-01)** "Abstrak Anda berkata: bangun L1 bila kuotasi paduan ≥21,8 poin di atas p0 dan uji lab ≥43% pada 4,4 t. Bila Fase 0 memberi tepat dua angka itu, model Anda sendiri memberi NPV L1 −US$0,22 juta, dan pada 7,5 t (18,0 poin dan 25%) −US$0,52 juta. Di Monte Carlo Anda, satu dari lima proyek yang lolos G0 merugi. Mengapa gerbang yang semuanya lolos menghasilkan investasi rugi?"
2. **(E3-02)** "Tabel 3 menulis ambang p0 L1 64,4% dengan payable paduan 85%, jadi selisihnya 20,6 poin. Lampiran G menulis 18,0 poin dan menyebutnya hampir tidak bergantung p0. Bila pembeli menawar solder kasar 75% dan paduan 93%, selisih 18 poin lolos G0, tetapi model Anda memberi NPV L1 −US$0,29 juta. Rumus gerbang mana yang benar?"
3. **(E3-03 / E3-05)** "Kalimat utama abstrak Anda, rata-rata NPV negatif, bergantung pada 14% iterasi di mana solder kotor dibayar lebih mahal dari paduan bersihnya. Tanpa iterasi itu, rata-rata L2 positif. Sementara itu, kredit dross, parameter dengan nilai informasi terbesar kedua, tidak ada di gerbang mana pun. Bila dross ternyata limbah berbiaya, ambang pemulihan Anda naik dari 43% ke 60%. Apa sebenarnya yang harus diukur REMIND lebih dulu?"
