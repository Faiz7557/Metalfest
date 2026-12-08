# Audit Ronde 4, Juri 2: Tekno-Ekonomi (Case 02, EA "Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb Board TV")

Peran: juri analis investasi industri proses. Kriteria: Kelayakan dan implementasi (15%), Data, referensi, dan asumsi (10%), Koherensi argumentasi (5%).

**Bahan yang diperiksa.**
- PDF `paper/output/Aturan Keputusan Bergerbang ... .pdf` (34 hlm). Teks dibaca lewat pymupdf. Hlm. 3 (Gambar 3, Gambar 4) dan hlm. 34 (Gambar L.1) dilihat sebagai gambar.
- Model `model/case02_model.py`: `payable_l1_min`, `selisih_l2_min`, `monte_carlo(tetap=)`, `nilai_fase0`, `cek()` (q) dan (r), `angka_naskah()`.
- `audit/RENCANA_langkah6_perbaikan.md`, hanya untuk klaim perbaikan tim.

**Cara uji.** Model disalin ke `C:\Users\FAIZIQ~1\AppData\Local\Temp\claude\s\299838223020\scratchpad\j2r4\model\`. Jalan penuh lolos `cek()`. JSON hasil jalan identik dengan `model/angka_naskah.json` di semua kunci, termasuk kunci MC. Skrip uji `uji_a.py`, `uji_b.py`, dan `uji_c.py` ada di folder yang sama. Uji tambahan memakai 4.000 iterasi, seed 42. Tidak ada file proyek yang diubah selain laporan ini.

**Status bukti.** **TV-S** = dari sumber atau naskah. **TV-M** = dari menjalankan model atau menghitung ulang. **D** = dugaan atau penalaran juri.

---

## 1. Ringkasan

Perbaikan H0–H4 menjawab tiga cacat pokok ronde 3:
- Gerbang kini satu uji gabungan. Titik tabel A memberi NPV L1 ≈ 0 bila dimasukkan bersama (TV-M).
- Monte Carlo kini bersyarat p0. Iterasi tidak fisik tidak lagi menentukan pesan.
- Fase 0 kini konkret, berbiaya, dan memuat kuotasi dross.

Ketiga uji kunci lolos:
- (a) Titik tabel A memberi NPV L1 −2 sampai +1 rb, atau nol setelah pembulatan.
- (b) Angka 7/26/54/13%, 43%, dan US$89 rb tereproduksi persis.
- (c) Payable paduan kini 55–90% dengan p0 dipatok 55%, jadi tidak pernah di bawah p0.

Cacat baru lebih kecil dan berasal dari cara gerbang digambar dan dibiayai:
1. Gambar 3 dan abstrak menghapus jalur paket L1+L2 yang ada di Lampiran L. Aturan Gambar 3 kehilangan 20–30% nilai data (E4-01).
2. Biaya AMDAL dikeluarkan sebelum G0, tetapi tidak dihitung sebagai biaya Fase 0 (E4-02).
3. Naskah menulis "p0 = 55% dari faktur", padahal faktur belum ada (E4-03).

**Temuan baru ronde 4:**

| Tingkat | Jumlah | ID |
|---|---|---|
| FATAL | 0 | – |
| BESAR | 0 | – |
| SEDANG | 3 | E4-01, E4-02, E4-03 |
| KECIL | 2 | E4-04, E4-05 |

**Status temuan lama:** ronde 3 (9): SELESAI 9. Ronde 2 yang dicek (E2-10, E2-11, dan sisa SEBAGIAN): SELESAI 8, SEBAGIAN 2.

---

## 2. Status temuan ronde 3 dan sisa ronde 2

| ID | Inti temuan | Status | Bukti singkat |
|---|---|---|---|
| E3-01 | Ambang satu per satu dipakai bersama | **SELESAI** | Gerbang kini "NPV ≥0 dengan semua data Fase 0 sekaligus" (hlm. 3, L.1). Contoh kegagalan gabungan, −US$0,22 juta, ditulis di naskah. Tabel A Gambar 3 adalah payable minimum menurut p0 × pemulihan. 12 titik yang diuji memberi NPV L1 −2,0 sampai +1,1 rb (TV-M, `uji_a.py`). `cek()` (q) menguji titik tabel dan kegagalan gabungan. Sisa kecil ada pada tabel B (E4-04). |
| E3-02 | Selisih L1 − p0 "hampir tidak bergantung p0" | **SELESAI** | Kalimat itu sudah dihapus (grep PDF). Tabel A berbentuk dua dimensi. G.1 menulis kemiringan 1,28/1,45 poin per poin p0. |
| E3-03 | Rata-rata NPV negatif bergantung iterasi tidak fisik | **SELESAI** | MC utama kini dipatok p0 55% (I.1–I.3). I.4 menampilkan kurva p0 40–70%. Baris "acak 40–90%" diberi catatan. Alasan "data dulu" kini peluang rugi dan nilai data. Sisa: asal p0 ditulis "dari faktur" (E4-03). |
| E3-04 | Gerbang berbeda di empat tempat | **SELESAI** | Lampiran L menjadi satu-satunya sumber. Abstrak memakai 4,4 t untuk L1 dan L2. Gambar 3, L.1, dan Gambar L.1 sama-sama memakai 10,8/7,0 poin. "Skala ≥77 t atau" dihapus, dan Sb/Bi/As kini mengikuti spesifikasi pembeli. Ada pertentangan baru soal jalur paket (E4-01). |
| E3-05 | Kredit dross tidak digerbang | **SELESAI** | Langkah 0c meminta kuotasi pemanfaat B3, dan hasilnya masuk G0. G.1 memberi tabel "dross limbah B3 berbiaya" untuk 4,4 t dan 7,5 t. Urutan L.2 (58/20/12/10/3/3 rb) sama dengan `evppi_real_*` di JSON (TV-M). |
| E3-06 | EVPI "di antaranya"; Bayes L0 | **SELESAI** | "Di antaranya" sudah hilang. Teks memakai EVPI 4,4 t (US$100 rb) dan menulis "EVPPI tidak aditif". I.2 menulis "L0 (tidak ada level dengan rata-rata positif)". |
| E3-07 | Basis Pb kuotasi paduan | **SELESAI** | "% nilai Sn, Pb dibayar 60% LME" (hlm. 3). G.1 memberi ekuivalen US$17,03/kg paduan. |
| E3-08 | Suhu 1.200 °C dari tungku lain | **SELESAI** | Kini tertulis "listing tungku lab lain [16] (asumsi konservatif)". G1 memakai tekanan dan suhu jaminan vendor (hlm. 3–4). |
| E3-09 | Satuan dan rujukan Lampiran I | **SELESAI** | Tornado kini memakai "fraksi LME". "Lampiran I–9.2" hilang. G.2 merujuk ke G.3. |
| E2-01 | Payable L1 85% tanpa dasar pasar | **SEBAGIAN** | Gerbang kini dinyatakan dalam payable kuotasi, jadi asumsi 85% tidak lagi menentukan keputusan. Kuotasi tertulis tetap belum ada. Untuk EA, ini wajar. |
| E2-03 | "L2 optimum" vs MC | **SEBAGIAN** | Kesimpulan (2) diberi "pada asumsi dasar". Sisa: kesimpulan masih menulis "L3 baru di atas 77 t". Padahal I.3 pada 30 t memilih L3 (rata-rata 3,70 > 3,35; terbaik 60%). IRR inkremental tidak ada. |
| E2-04 | 77 t rapuh; ramp L3 | **SELESAI** | G.2 memberi rentang eksponen. L.1 menjelaskan ramp sebagai konservatif: 9 bulan operasi L1 setara ~56% ΔEBITDA L2, sedangkan model memakai 35%. |
| E2-06 | Pohon keputusan tidak konsisten | **SELESAI** | Lihat E3-01 dan E3-04. |
| E2-07 | Pendapatan Sn/Pb tidak dipisah | **SELESAI** | F.1 kini memuat "Pendapatan per sumber" (Sn 1.072, Pb 37, dross 35 rb, ...). "Biaya terlevelisasi" diberi keterangan "tanpa biaya umpan". |
| E2-09 | Aritmetika CAPEX S2 | **SELESAI** | "US$50 rb FOB → US$200 rb terpasang (~4×) + L1" = 320 rb. Angka ini sama dengan `LEVEL["L2"]["capex"]`. |
| E2-10 | Rentang p0 tornado ≠ MC | **SELESAI** | `TORNADO` p0 0,40–0,70 sama dengan I.4. MC memakai p0 tetap. |
| E2-11 | "% L0" mengulang prior p0 | **SELESAI** | MC bersyarat p0 dan kurva I.4. |
| E2-14 | Urutan prioritas tidak mengikuti EVPPI | **SELESAI** | L.2 diurutkan menurut EVPPI 4,4 t. Besaran yang tidak disampel diberi tanda "penilaian tim". |

Catatan warisan yang masih terlihat, tidak dihitung sebagai temuan baru:
- modal kerja L2 = L3 = US$85 rb (F.1);
- toll refining "tanpa CAPEX tambahan" (Lampiran E hlm. 15; L.4).

---

## 3. Temuan baru

### E4-01. Gambar 3 dan abstrak tidak memuat jalur paket L1+L2; aturan yang digambar kehilangan sebagian besar nilai data
- **Tingkat:** SEDANG. **Jenis:** SALAH / TIDAK KOHEREN (aturan keputusan).
- **Lokasi:**
  - Gambar 3: "G0: NPV L1 ≥ 0 … tidak → L0".
  - Abstrak: "kettle L1 hanya bila NPV L1 ≥0".
  - Lampiran L.1, yang disebut satu-satunya sumber, menulis: "Jalur paket: bila NPV L1 < 0 tetapi NPV L2 ≥0 …, L1 dan L2 diajukan sebagai satu paket."
  - `nilai_fase0()` memilih level terbaik yang positif, jadi jalur paket ikut dihitung.
- **Bukti (TV-M, `uji_b.py`, `uji_c.py`, p0 55%, 4.000 iterasi):**
  1. Dengan data Fase 0, NPV L1 < 0 tetapi NPV L2 > 0 terjadi pada **22%** iterasi (4,4 t) dan **37%** (7,5 t). Ini terjadi karena payable paduan (55–90%) dan crude tin diacak terpisah.
  2. Harapan NPV menurut aturan:

     | Skala | Aturan model (dasar nilai data) | Aturan Gambar 3 (G0 gagal → L0) | Bangun sekarang |
     |---|---|---|---|
     | 4,4 t | US$90 rb | **US$72 rb** | 0 |
     | 7,5 t | US$415 rb | **US$288 rb** | US$343 rb |

  3. Pada 7,5 t, mengikuti Gambar 3 lebih buruk daripada membangun L2 sekarang. Nilai data US$89/70 rb di naskah dihitung dengan aturan yang tidak digambar.
  4. Iterasi paket pada 4,4 t merugi 21% (183 dari 864). Angka ini dua kali peluang rugi rata-rata 10%. Naskah tidak melaporkannya.
- **Akibat:** pembaca naskah inti akan menolak proyek L2 yang layak. Klaim "satu sumber gerbang" kembali tidak benar.
- **Perbaikan:**
  - Ubah kotak G0 di Gambar 3 menjadi "NPV terbaik (L1, atau paket L1+L2) ≥0 dengan semua data Fase 0".
  - Tambahkan anak panah "paket → L2".
  - Abstrak: "kettle L1, atau paket L1+L2, hanya bila NPV-nya ≥0 …".
  - Laporkan peluang rugi jalur paket di I.6.
- **Usaha:** kecil.

### E4-02. Biaya AMDAL dikeluarkan sebelum G0, tetapi tidak dihitung sebagai biaya Fase 0
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG (logika biaya informasi).
- **Lokasi:**
  - L.2: "Biaya dokumen AMDAL belum ada di model. Biaya itu tetap dikeluarkan bila REMIND membangun pada jalur mana pun, sehingga tidak dihitung sebagai biaya data."
  - L.1: data 0a–0e "berjalan sejajar dengan penyusunan AMDAL".
  - Hlm. 4: "Nilai data Fase 0, yaitu batas atas biayanya, US$89 ribu".
- **Bukti:**
  1. AMDAL disusun pada bulan 0–12, sebelum G0. Menurut I.6, peluang membangun pada 4,4 t hanya 61%. Pada 39% sisanya, biaya AMDAL hilang tanpa proyek. Jadi biaya itu bagian dari biaya mengambil keputusan, bukan biaya membangun (TV-S).
  2. Pada p0 60%, nilai data Fase 0 di 4,4 t turun ke **US$17 rb** (TV-M, `uji_b.py`).
  3. Biaya dokumen AMDAL untuk industri peleburan biasanya ratusan juta rupiah atau lebih, setara puluhan ribu US$ (D, tidak diverifikasi).
  4. Akibatnya, perbandingan "US$3–7 rb jauh di bawah US$89 rb" bisa berubah menjadi selisih tipis, atau bahkan negatif.
- **Perbaikan:** pilih salah satu.
  - (a) Masukkan perkiraan biaya AMDAL (asumsi tim berlabel) ke biaya Fase 0, lalu bandingkan dengan nilai data.
  - (b) Jalankan 0a–0d dulu (~4 bulan) sebagai "pra-gerbang". AMDAL dimulai hanya bila NPV dengan data awal positif, dan penundaan 4 bulan (faktor ~0,96) ikut dilaporkan.
- **Usaha:** kecil.

### E4-03. "p0 = 55% dari faktur" menyiratkan data yang belum ada; pesan 4,4 t berbalik dalam ±5 poin p0
- **Tingkat:** SEDANG. **Jenis:** TIDAK DIDUKUNG.
- **Lokasi:**
  - Hlm. 4: "Monte Carlo memakai p0 = 55% dari faktur".
  - L (pembuka): "Monte Carlo memakai p0 dari faktur".
  - Lampiran A justru menulis "asumsi, belum ada kuotasi … 55% cenderung batas atas", dan L.2 menaruh faktur di langkah 0d.
- **Bukti (TV-S; TV-M dari I.4):** pada 4,4 t, pesan utama bergantung pada p0 yang belum diukur:

  | p0 | Keputusan rata-rata | Peluang L0 | EVPI |
  |---|---|---|---|
  | 50% | L2 US$0,14 juta | 11% | US$107 rb |
  | 55% | L0 | 38% | US$101 rb |
  | 60% | L0 | 77% | US$22 rb |

  Angka utama abstrak (median −0,05; 43%; US$89 rb) berlaku hanya pada p0 = 55%.
- **Akibat:** juri akan bertanya "faktur mana?". Kredibilitas angka MC turun, padahal metodenya sudah benar.
- **Perbaikan:**
  - Tulis "p0 = 55% (asumsi; nilai sebenarnya dibaca dari faktur di Fase 0, langkah 0d)".
  - Tambahkan satu kalimat: "pada p0 50%, L2 rata-rata positif; pada 60%, L0 77%".
- **Usaha:** kecil.

### E4-04. Tabel B (G1 baca cepat) dihitung pada paduan base; bisa meloloskan L2 yang kalah dari L1
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Lokasi:** Gambar 3 tabel B ("G1 pada tungku 1,2 Pa") dan L.1 G1 ("≥10,8 poin pada 4,4 t, ≥7,0 poin pada 7,5 t"). `selisih_l2_min` memakai payable paduan 85% dan pemulihan 80%. `cek()` (q) menguji G1 hanya pada titik base itu.
- **Bukti (TV-M, `uji_a.py`):** G0 lolos tepat di tepi, lalu tabel B dibaca:

  | Skala, p0, pemulihan | Payable paduan | Selisih tabel | Selisih benar | NPV L2 − NPV L1 |
  |---|---|---|---|---|
  | 4,4 t; 55%; 40% | 85,7% | 10,8 | **11,9** | **−US$28 rb** (NPV L2 negatif) |
  | 7,5 t; 55%; 40% | 81,3% | 7,0 | 7,4 | −US$20 rb |
  | 4,4 t; 55%; 80% | 76,8% | 10,8 | 10,5 | +US$8 rb (terlalu ketat) |

  Kenaikan "≤0,5 poin pada 30 Pa" benar: 10,75 → 11,29 dan 6,95 → 7,47 (TV-M).
- **Akibat:** kecil, karena aturan utama tetap uji gabungan. Meski begitu, tabel "baca cepat" bisa meloloskan L2 yang rugi.
- **Perbaikan:**
  - Tulis "pada paduan 85% dan pemulihan 80%" di judul tabel B.
  - Atau beri baris koreksi: "+1 poin bila pemulihan 40%".
  - Tambahkan uji G0-tepi + G1 ke `cek()`.

### E4-05. Ketidakcocokan kecil pada nilai data dan ambang Ag
- **Tingkat:** KECIL. **Jenis:** TIDAK JELAS.
- **Masalah:**
  1. Abstrak menulis "payable paduan, pemulihan dross, dan harga dross … data itu bernilai US$89 ribu". Angka 89 rb dihitung untuk 11 besaran `FASE0`, termasuk CAPEX dan tekanan. Lampiran L menyebut empat penentu, termasuk CAPEX (EVPPI kedua, US$20 rb). Atribusi median ke tiga besaran itu benar: bila ketiganya dipatok base, median NPV L1 menjadi +0,18 (TV-M).
  2. Nilai data menganggap Fase 0 mengukur tanpa galat. Pemulihan dari uji lab 50–100 kg diperlakukan sama dengan skala penuh. L.2 sendiri menulis "0a, lalu operasi L1". Penawaran CAPEX juga diperlakukan sama dengan biaya akhir. Jadi US$89 rb adalah batas atas, dan peluang rugi sisa 10% adalah batas bawah (D).
  3. Ambang Ag di hlm. 4, L.1, dan Gambar L.1 adalah 0,105% "pada 7,5 t". Pada skala realistis 4,4 t, ambangnya 0,149% (tabel B).
- **Perbaikan:**
  - Tulis "data Fase 0 (payable, CAPEX, dross, pemulihan) bernilai ≤US$89 ribu".
  - Tambahkan "bila diukur tanpa galat" di I.6.
  - Kutip Ag 0,149% pada 4,4 t.

---

## 4. Sudah diperiksa, kokoh

- **Reprodusibilitas.** Jalan penuh lolos `cek()`, termasuk uji baru (q) dan (r). JSON identik 100% dengan `model/angka_naskah.json`. MC 7,5 t: 7/26/54/13%, rata-rata L1/L2/L3 0,10/0,34/0,17. MC 4,4 t: P(NPV L1 > 0) 43%, median −0,05, rata-rata −0,07, L0 38%. EVPI 95/100 rb. Nilai data 70/89 rb. Peluang rugi 5/10% (TV-M).
- **Tabel A Gambar 3 = G.1 = model.** Sel 4,4 t (85,7/83,3/81,0/78,9/76,8/75,0% pada p0 55%) dan tabel 7,5 t serta B3 cocok. Titik tabel memberi NPV ≈ 0 bila dimasukkan bersama (TV-M).
- **Tabel B G1 menurut tekanan dan suhu.** Tekanan dikompensasi suhu sampai 1.200 °C pada ~20 Pa. Di atasnya, Pb crude naik (1,11% → 1,67% → 2,8%) dan diserap potongan pembeli. Pola datar 20–30 Pa masuk akal karena selisih dinyatakan setelah potongan (TV-M).
- **Iterasi tidak fisik tidak lagi menentukan pesan.** p0 dipatok 55%, dan payable paduan minimum 55%. Baris kepekaan p0 60–70% masih memuat iterasi p0 > payable paduan, tetapi tidak dipakai untuk kesimpulan.
- **Atribusi median abstrak benar.** Bila payable paduan, pemulihan, dan kredit dross dipatok base, median NPV L1 4,4 t naik dari −0,05 ke +0,18 dan P(>0) menjadi 99%. Bila semua besaran Fase 0 dipatok, median 0,27, mendekati base 0,24 (TV-M).
- **Arah "data dulu" kokoh.** Pada p0 55%, biaya data 0a–0d (US$3–7 rb, asumsi tim) jauh di bawah nilai data, kecuali soal AMDAL di E4-02. Pada p0 50%, nilai data tetap 95 rb (TV-M).
- **Jalur AMDAL dan NPV.** NPV dihitung pada saat konstruksi mulai. Penundaan 12 bulan (faktor 0,89) dilaporkan terpisah dan berlaku pada jalur mana pun. K.6, L.1, L.3, dan Gambar L.1 konsisten (G0 bulan 12, G1 18, G2 30; UKL-UPL maju 9 bulan).
- **Judul baru** sesuai isi: naskah memang menjawab "kapan membangun" (skala dan gerbang) dan "sampai kemurnian berapa" (L1 pada 4,4 t, L2 pada 7,5 t).

## 5. Tidak diperiksa

- Sumber daring ([13], [15], [16], [26], [32]) tidak dibuka ulang.
- Biaya dokumen AMDAL tidak diverifikasi. Besarannya di E4-02 berlabel D.
- EVPPI dan Sobol pada 30 t tidak dihitung ulang terpisah, hanya lewat jalan penuh.
- Gambar selain Gambar 3, 4, dan L.1 tidak dilihat ulang.
- Wilayah Juri 3 dan 4 tidak dinilai: K3, rincian izin, kelayakan jadwal Fase 0, dan biaya langkah 0a–0e.
- Batas kata naskah tidak dihitung.

## 6. Skor

| Kriteria | Ronde 3 | Ronde 4 | Alasan |
|---|---|---|---|
| Kelayakan dan implementasi (15%) | 74 | **80** | Naik. Gerbang kini uji gabungan yang terbukti tidak meloloskan rugi (tabel A). MC bersyarat p0. Fase 0 konkret dengan biaya, durasi, dan kuotasi dross. Jalur AMDAL dan penundaan dilaporkan. Ditahan oleh Gambar 3 tanpa jalur paket, yang kehilangan 20–30% nilai data (E4-01), dan biaya AMDAL pra-G0 yang diabaikan (E4-02). |
| Data, referensi, dan asumsi (10%) | 63 | **68** | Naik. Basis kuotasi tertulis, aritmetika CAPEX S2 menutup, batas suhu tungku diakui sebagai asumsi, pendapatan Sn/Pb dipisah, dan biaya Fase 0 berlabel asumsi. Ditahan oleh "p0 dari faktur" yang belum ada (E4-03) dan belum adanya satu pun kuotasi payable atau dross. |
| Koherensi argumentasi (5%) | 68 | **74** | Naik. Lampiran L menjadi satu sumber gerbang. Abstrak memakai satu skala, dan alasan "data dulu" kini konsisten dengan I.6. Ditahan oleh Gambar 3 dan abstrak yang berbeda dengan L.1 soal jalur paket, dan kesimpulan "L3 di atas 77 t" yang bertentangan dengan MC 30 t. |

Skor tertimbang kontribusi Juri 2: 0,15 × 80 + 0,10 × 68 + 0,05 × 74 = **22,5 dari 30** (ronde 3: 20,8).

## 7. Tiga pertanyaan paling mematikan

1. **(E4-01)** "Gambar 3 menyuruh berhenti di L0 bila NPV L1 negatif. Padahal pada 7,5 t, 37% iterasi Anda punya L1 negatif dan L2 positif. Mengikuti Gambar 3 memberi US$288 ribu, lebih rendah dari membangun L2 sekarang (US$343 ribu). Aturan mana yang berlaku: Gambar 3 atau jalur paket Lampiran L?"
2. **(E4-02)** "AMDAL disusun di bulan 0–12, sebelum G0. Menurut Anda sendiri, peluang tidak membangun pada 4,4 t 39%. Berapa biaya AMDAL itu, dan apakah nilai data US$89 ribu masih melampauinya?"
3. **(E4-03)** "Naskah menulis p0 55% dari faktur. Faktur mana? Lampiran A menyebutnya asumsi dari lapak AS. Pada p0 50%, Monte Carlo Anda memilih L2; pada 60%, L0 77%. Apakah kesimpulan 4,4 t Anda sebenarnya hanya mengulang asumsi p0?"
