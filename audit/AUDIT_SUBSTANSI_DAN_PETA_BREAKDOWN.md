# Audit Substansi EA Case 02 dan Peta Breakdown untuk Full Paper

*Status 16 Desember 2026. Basis audit: naskah H10 di branch `perbaikan-audit` (commit 6efb0db, 8 Des 2026), `model/output_case02.md` dan `model/angka_naskah.json` di commit yang sama, serta brief Case 02. Lima ronde audit sebelumnya (`audit/ronde*/` di branch itu) banyak menggarap format, sitasi, dan konsistensi angka. Dokumen ini fokus pada tiga hal: pemahaman case, kualitas solusi, dan akurasi keteknikan. Tujuannya menyiapkan Full Paper (pengerjaan 2 sampai 25 Januari 2027).*

> **Catatan repo.** Branch `main` belum memuat naskah H10. `main` berisi commit awal ditambah commit video; semua perbaikan ronde 1 sampai 5 (H0 sampai H10) ada di `perbaikan-audit`. Kerja Full Paper sebaiknya berangkat dari `perbaikan-audit`, atau branch itu digabung ke `main` dahulu.

---

## 1. Ringkasan

1. **Fondasi kuantitatif sudah kuat.** Isinya neraca massa tertutup (7.500 kg masuk = 7.500 kg keluar), MIVM yang mereproduksi Tabel 6 sumbernya, CALPHAD untuk Cu di S1, energi S2 dan S3 yang cocok dengan pembanding industri, TEA setelah pajak, serta Monte Carlo dengan EVPI/EVPPI. Jawaban RM3 dan RM4 sudah di atas rata-rata lomba.
2. **Tiga celah dapat mengubah jawaban "sampai kemurnian berapa":**
   - **S-01.** L3 hanya diuji lewat elektrorefining sulfat. Praktik industri untuk *crude tin* adalah *crystallizer* dengan resirkulasi cairan kaya-Pb ke distilasi.
   - **S-02.** Model menganggap umpan 100% logam, padahal data brief menyiratkan ada fraksi non-logam.
   - **S-03.** Produk L1 belum punya spesifikasi. Dua pengotornya (Zn dan Cu) kemungkinan melanggar spesifikasi solder, padahal L1 adalah rekomendasi pada skala 4,4 t.
3. **Peluang terbesar untuk pemahaman case belum dipakai (S-04).** Data V1 ke Y2 menunjukkan rasio Sn/Pb naik dari 0,79 ke 1,10 (+39%) karena kondisi tungku pembongkar, jauh lebih besar daripada efek flux (1,10 ke 1,08). Oksidasi selektif Sn dan pelarutan Cu di tungku pembongkar menunjuk ke tuas hulu yang belum dibahas.
4. **Risiko narasi (S-05).** Judul, abstrak, dan kesimpulan memimpin dengan "aturan keputusan" dan "data dahulu". Angka utamanya memakai skala 4,4 t, yaitu batas atas hasil inferensi siaran pers, bukan skala brief. Brief meminta rekomendasi yang tegas. Full Paper perlu memimpin dengan rute dan angka; gerbang menjadi mekanisme pengaman.

---

## 2. Keterlacakan: yang diminta brief dan yang sudah dijawab

| Butir brief | Jawaban naskah sekarang | Status | Celah utama |
|---|---|---|---|
| RM1: mekanisme flux, apa yang bisa dan tidak bisa | Flux melarutkan kulit oksida sehingga tetesan bergabung; Sn-Pb satu fasa cair | Sebagian | Perubahan V1 ke Y2 tidak dibahas. Penurunan Zn (−52,8%) dan Al (−24,7%) oleh flux tidak dijelaskan. "Apa yang bisa" flux belum dirumuskan sebagai daftar |
| RM2: rute, kondisi operasi, alasan, tahap keluarnya tiap pengotor | S0 sampai S3 dengan suhu dan tekanan; Tabel 1 pembanding rute; kolom "Pengotor" di Tabel 2 | Kuat untuk Sn, Pb, Cu, Al. Sebagian untuk unsur lain | Zn, Ni, Ca, Fe, Sb, Bi, As, Cd, S tidak dipetakan per tahap. Alternatif L3 (*crystallizer*) tidak ada |
| RM3: neraca tertutup, recovery per tahap, komposisi aliran keluar, kadar vs LME | Tabel §2 dan §3 model, Gambar 1 | Kuat | Basis 100% logam. Reagen tidak masuk neraca. Katode dicatat 100% Sn (pengotor katode tidak dimodelkan) |
| RM4: CAPEX, OPEX tetap dan variabel, NPV, IRR, payback, kemurnian layak, skala berubah | Tabel 3, ambang p0, titik silang 2,3 / 6,3 / 76,8 t | Kuat | CAPEX tidak dirinci. Biaya dan waktu perizinan di luar NPV utama. Rentang harga Sn sempit. Jawaban kemurnian masih diskrit (L1/L2/L3) |
| Lingkup teknis: diagram alir, kondisi operasi, neraca massa dan energi, recovery per tahap | Ada | Kuat | Kinetika S2 dan pemisahan kristal Cu₆Sn₅ belum dikuantifikasi |
| Lingkup ekonomi: biaya per kg Sn, sensitivitas harga dan skala, titik impas | Ada | Kuat | Korelasi antar-*payable*; basis riil atau nominal |
| Lingkup K3 dan lingkungan | Lampiran K, §3.4 | Cukup kuat | SO₂ dari drossing sulfur, kabut asam S3, dan air limbah S3 belum dikuantifikasi |
| Keluaran: rekomendasi tegas, diagram alir, lampiran perhitungan, tabel asumsi, sensitivitas, referensi | Ada semua | Sebagian | Ketegasan rekomendasi (S-05) |

---

## 3. Yang sudah kuat (pertahankan di Full Paper)

- Neraca massa per unsur yang tertutup, dengan nasib Sn yang dilacak sampai dross, skim, kondensat, dan slime.
- MIVM yang diuji terhadap data industri (CN101570827B) dan diberi koreksi empiris ΔT. Naskah jujur bahwa kesetimbangan memberi Pb 10 sampai 100 kali lebih rendah daripada pabrik.
- CALPHAD yang mengubah keputusan desain: drossing dipindah dari 350 °C ke 250 °C (Cu sisa 0,86% menjadi 0,16%).
- Energi S2 dan S3 yang dicek terhadap pembanding. Perhitungan teoretis juga benar: S3 = 451,6 Ah/kg × 0,35 V = 158 kWh/t, dan S2 ≈ 33 kWh/t panas sensibel + 128 kWh/t penguapan Pb.
- Analisis operasi kampanye tungku S2 (EOQ, energi start-up), yang menunjukkan pemahaman praktis.
- Nilai informasi (EVPI/EVPPI) dan ambang Ag per skala. Ini pembeda tim data science dan bisa menjadi "inovasi" yang sah.
- Penghapusan klaim emisi Sn primer terhindar, karena L0 juga didaur ulang. Logikanya benar dan juri akan menghargai.
- Regulasi K3 yang dicek ke naskah aslinya (NAB Pb 0,05 mg/m³, IPB Pb darah 30 µg/100 ml).

---

## 4. Temuan substansi

Format: lokasi, observasi, akibat terhadap klaim, perbaikan. "Sisa ronde X" berarti temuan pernah diangkat tetapi belum tuntas.

### 4.1 Kritis (dapat mengubah jawaban utama)

**S-01. L3 tidak dibandingkan dengan S2 + crystallizer.** *Sisa ronde 2 (M2-03 bagian 2).*
- **Lokasi:** Tabel 1; §3.2 ("tambahan investasi L2 ke L3 merugi"); Kesimpulan (2) ("L3 baru unggul pada puluhan t/bulan").
- **Observasi:** Tabel 1 sudah benar bahwa kristalisasi tidak bisa dipakai pada umpan 47,5% Sn (sisi kaya-Pb dari eutektik 61,9%). Namun *crude tin* S2 (1% Pb) berada di sisi kaya-Sn. Di sisi itu kristalisasi adalah rute industri baku untuk menurunkan Pb dan Bi; catatan riset tim sendiri menyebut ~10% Pb menjadi ~0,05% Pb (`research_notes/.../case02_rute_pemurnian.md` baris 150–153). Paten Metallo yang dipakai sebagai jangkar S2 berasal dari rumpun yang sama dengan paten *crystallizer* US 2022/0074022 A1 (atribusi perlu dicek ke halamannya).
- **Akibat:** Kesimpulan "L3 merugi di bawah 76,8 t" bergantung pada pilihan elektrorefining sulfat. Pilihan itu membawa kehilangan Sn 2,5% ke slime, CAPEX US$300 rb, dan 3 operator tambahan. Model sendiri menunjukkan titik silang L2 ke L3 turun dari 76,8 t ke 41,8 t bila Sn ke katode naik dari 97,5% ke 98,5% (§7). Pada *crystallizer* dengan resirkulasi cairan kaya-Pb ke S2, kehilangan Sn pada tahap ini mendekati nol, sehingga titik silang bisa turun lebih jauh.
- **Perbaikan:**
  - Tambahkan L3b = S2 + *crystallizer* + resirkulasi ke S2 di samping L3a (elektrorefining).
  - Data yang dicari: Pb umpan maksimum, Pb dan Bi produk, kapasitas per unit, energi, CAPEX, dan nasib Ag (kemungkinan ikut cairan sehingga kredit Ag hilang).
  - Bandingkan L3a dan L3b di peta keputusan dan titik silang.

**S-02. Basis massa umpan: model menganggap solder kasar 100% logam.** *Baru (juri 1 ronde 1 hanya memakainya untuk paragraf flux).*
- **Lokasi:** `case02_model.py:232` (komposisi dinormalisasi); Tabel 2 brief berlabel "komposisi ternormalisasi".
- **Observasi:** Brief: Sn terukur naik 26,1% dengan flux, sedangkan Sn ternormalisasi hanya naik 9,6% (39,58 ke 43,39). Rasio 1,261/1,096 = 1,150, dan angkanya sama untuk Pb. Artinya jumlah logam terukur per massa sampel naik 15%. Sampel tanpa flux memuat lebih banyak bahan non-logam (oksigen dalam oksida, residu flux, organik). Sampel dengan flux kemungkinan juga belum 100% logam, tetapi besarnya tidak diketahui.
- **Akibat:** Bila "solder kasar" misalnya 85% logam, Sn per bulan turun 15% dan skim S0 membesar (logam terbawa ikut naik). Semua NPV bergeser, termasuk L0, jadi efek inkrementalnya perlu dihitung. Skala minimum L1 (2,3 t) dan titik silang ikut bergeser. RM3 meminta neraca tertutup; neraca sekarang tertutup untuk logam, bukan untuk material yang ditimbang.
- **Perbaikan:**
  - Tambahkan parameter `x_nonlogam` (0–20%) di neraca dan Monte Carlo.
  - Tanyakan ke REMIND/panitia total analisis sebelum normalisasi, atau kadar oksigen/LOI.
  - Nyatakan skala dalam t logam dan t material sekaligus.

**S-03. Produk L1 belum punya spesifikasi; Zn dan Cu kemungkinan melanggar spesifikasi solder.** *Baru.*
- **Lokasi:** §2.1 ("sulfur mengikat Cu sisa hingga ≤0,5%"); Tabel 2 (kolom pengotor); neraca §2 (paduan S1: "Lain" = 0); asumsi *payable* L1 85%.
- **Observasi:**
  1. Neraca menempatkan seluruh "Lain" (Zn+Ca+Ni+Fe) keluar di S0–S1. Fe (FeSn₂) dan Ni (Ni₃Sn₄) memang padat pada 250 °C. Zn tidak: Zn larut tinggi dalam Sn (eutektik Sn-Zn ~8,8% Zn pada 198 °C), jadi Zn tidak terpisah sebagai padatan di S1. Zn tinggal di paduan L1, lalu menguap ke kondensat Pb di S2, atau larut ke elektrolit di S3.
  2. Cu sisa 0,16% (CALPHAD, 250 °C) lebih tinggi daripada batas Cu solder Sn-Pb komersial, yang berorde 0,05–0,08% (ISO 9453 / ASTM B32 / JIS Z 3282; angka pasti perlu dicek ke teks standar). Langkah sulfur ditulis di naskah, tetapi targetnya ≤0,5% (batas umpan distilasi, bukan spesifikasi produk). Langkah itu juga tidak dimodelkan: tidak ada reagen, massa dross Cu₂S, SO₂, atau kendali K3-nya.
  3. Satu-satunya pembanding pasar membayar solder Sn-Pb bersih ~53–55% nilai Sn, sama dengan p0 dasar. *Payable* L1 85% hanya masuk akal bila paduan memenuhi spesifikasi dan dibeli produsen solder sebagai pengganti Sn dan Pb murni. Itu syarat yang belum dibuktikan.
- **Akibat:** L1 adalah level yang direkomendasikan pada 4,4 t. Bila L1 tidak memenuhi spesifikasi solder, *payable*-nya turun ke harga lapak dan L1 gagal pada gerbang G0.
- **Perbaikan:**
  - Pilih spesifikasi target L1 (misalnya Sn50Pb50 menurut ISO 9453). Tulis batas Cu, Zn, Al, Fe, Sb, Bi, As, dan Cd.
  - Tambahkan langkah penghilang Zn (drossing oksidatif atau NH₄Cl) dan sulfur untuk Cu, lengkap dengan reagen, dross, SO₂, dan biayanya.
  - Pecah "Lain" per unsur. Minta data Zn terpisah, atau pakai rentang asumsi.

### 4.2 Penting (memengaruhi interpretasi dan skor, tidak membalik kesimpulan)

**S-04. RM1 dan pemahaman case: rasio Sn/Pb berubah karena tungku pembongkar, bukan flux.** *Baru.*
- **Observasi:**
  - V1 (PR-04) memiliki Sn/Pb 0,79, Y2 1,10 (+39%). Keduanya jauh di bawah solder eutektik Sn63Pb37 (1,70).
  - Naskah hanya membahas 1,10 ke 1,08 (efek flux).
  - Tiga hipotesis yang bisa diuji:
    - (i) **Oksidasi selektif Sn.** ΔG° pembentukan SnO₂ ~140 kJ/mol O₂ lebih negatif daripada 2PbO pada 25 °C, dan selisihnya bertahan pada suhu operasi. Jadi Sn masuk dross tungku lebih dahulu daripada Pb.
    - (ii) **Sumber Pb tambahan,** yaitu solder kaya-Pb di komponen atau lapisan kaki komponen.
    - (iii) **Pelelehan bertingkat:** cairan dekat eutektik mengalir lebih dahulu pada suhu rendah.
  - Flux menaikkan Sn (+26,1%) dan Pb (+28,3%) hampir sama. Ini mendukung mekanisme fisik (penggabungan tetesan), bukan reduksi kimia oksida Sn.
  - Flux juga menurunkan Zn 52,8% dan Al 24,7%. Itu yang **bisa** dilakukan flux: membersihkan pengotor yang mudah teroksidasi.
- **Akibat:** Juri REMIND akan menghargai analisis yang menjelaskan data mereka sendiri. Bila hipotesis (i) benar, kehilangan Sn terbesar mungkin terjadi di hulu (dross tungku pembongkar, tidak diukur). Mengendalikan suhu, waktu, atmosfer, atau tutup flux di tungku bisa menaikkan Sn lebih murah daripada tahap hilir mana pun. Pelarutan Cu dari jalur PCB ke solder juga naik tajam dengan suhu. Menurunkan suhu tungku dapat mengurangi Cu₆Sn₅, padahal Cu₆Sn₅ adalah kehilangan Sn terbesar (S-11).
- **Perbaikan:**
  - Tambahkan sub-bab "akar masalah di hulu" dengan argumen Ellingham dan kelarutan Cu.
  - Tanyakan ke REMIND apa beda V1 dan Y2 (suhu, waktu, jenis board, flux).
  - Usulkan assay dross tungku pembongkar di Fase 0.

**S-05. Tesis dan skala acuan.** *Sisa sebagian ronde 3–4.*
- **Lokasi:** judul; abstrak (angka utama pada 4,4 t); Kesimpulan (3) ("Pada laju historis REMIND, peluang NPV L1 negatif lebih dari 50%").
- **Observasi:** Angka 4,4 t berasal dari 3.500 t limbah elektronik semua jenis dalam 20 bulan, dengan anggapan semuanya board TV. Jadi 4,4 t adalah batas atas solder board TV, bukan "laju historis". Brief menetapkan 7,5 t sebagai asumsi yang boleh diubah. Kesimpulan (3) dibaca sebagai fakta bahwa proyek lebih mungkin rugi, dan itu bertentangan dengan permintaan "rekomendasi yang tegas".
- **Perbaikan:**
  - Jadikan 7,5 t skala acuan, dan 4,4 t serta skala lain sebagai sensitivitas yang diberi label "batas atas bila seluruh limbah adalah board TV".
  - Pakai rumus rekomendasi tegas bersyarat. Contoh: "Bangun L1 sekarang; tambah S2 bila skala ≥6,3 t dan selisih *payable* ≥7 poin; S3 hanya bila Ag ≥0,105% atau skala ≥77 t."
  - Judul memimpin dengan rute dan jawaban kemurnian. Gerbang menjadi subjudul atau bab.

**S-06. Jawaban "sampai kemurnian berapa" masih diskrit.** *Baru.*
- **Observasi:** Brief bertanya tingkat kemurnian. Naskah menjawab dalam label level (L1/L2/L3).
- **Perbaikan:** Buat kurva NPV terhadap kadar Sn produk per skala (garis batas kemurnian). Masukkan juga titik antara: *crude tin* 0,5/1/3% Pb lewat suhu S2, 99,85% vs 99,9% vs 99,99%, dan L3a vs L3b. Satu gambar ini menjawab RM4 secara langsung.

**S-07. S2: titik akhir dari kesetimbangan, tanpa kinetika dan ukuran alat.** *Sisa ronde 2 (M-12).*
- **Observasi:**
  - Pb residu dihitung sebagai komposisi garis gelembung pada tekanan ruang, ditambah ΔT empiris. Pada distilasi vakum, titik akhir sebenarnya ditentukan laju penguapan (Hertz-Knudsen-Langmuir), luas permukaan lelehan, kedalaman, dan waktu tinggal.
  - Tungku 6 t/hari dipakai pada utilisasi 3% dengan 3 kali start dingin per bulan. Konsekuensinya belum dibahas: siklus termal (krusibel, seal vakum, elemen pemanas), pembersihan kondensor Pb tiap kampanye, dan pemilihan tungku lebih kecil yang bisa beroperasi kontinu.
- **Perbaikan:**
  - Hitung laju penguapan Pb maksimum dan luas evaporasi yang dibutuhkan, lalu periksa waktu distilasi 7,2 jam per kampanye.
  - Bandingkan tungku besar dalam kampanye dengan tungku kecil kontinu (CAPEX, energi, risiko).
  - Bahas nasib Sb, Bi, dan As di S2. Sekarang model konservatif menganggap ketiganya tidak tersisih sama sekali.

**S-08. CAPEX tidak dirinci; biaya dan waktu perizinan di luar NPV utama.** *Sisa sebagian ronde 1 dan 5 (K5-01).*
- **Observasi:**
  - CAPEX L1 US$120 rb dan L3 US$300 rb tertulis "asumsi tim" tanpa daftar alat.
  - CAPEX K3 dan lingkungan (LEV, *baghouse*, bangunan berventilasi, fasilitas ganti dan cuci untuk Pb, lab assay) tidak terlihat.
  - Biaya AMDAL Rp0,65 miliar hanya dipakai pada pra-gerbang G0a. NPV Tabel 3 tidak memuatnya, begitu pula penundaan operasi ~12 bulan akibat perizinan.
- **Perbaikan:**
  - Buat daftar alat per tahap dengan harga dasar, faktor instalasi, dan kelas estimasi AACE.
  - Pisahkan CAPEX K3 dan lingkungan.
  - Masukkan biaya dan jadwal perizinan ke arus kas utama.

**S-09. Basis finansial dan ketidakpastian.** *Sisa sebagian ronde 1 dan 3.*
- **Observasi:**
  1. WACC 12% (nominal) dipakai dengan harga datar (riil). Basisnya tidak konsisten. Bila inflasi ~3%, WACC riil ≈ 8,7%, jadi NPV sekarang konservatif. Nyatakan pilihan itu.
  2. Rentang harga Sn US$36–49 rb berasal dari proyeksi satu kuartal. LME Sn pernah ~US$13 rb (2020) dan ~US$51 rb (2022). Untuk proyek 10 tahun, rentang ini terlalu sempit. Juri 2 ronde 1 menghitung L1 mengalahkan L2 di bawah ~US$27 rb, tetapi pada versi model lama; hitung ulang dengan model sekarang.
  3. *Payable* L1, L2, dan L3 diacak saling bebas. Di pasar nyata ketiganya berkorelasi, sehingga angka "peluang menjadi level terbaik" bisa berubah.
- **Perbaikan:**
  - Tulis satu paragraf basis finansial.
  - Ganti rentang harga dengan skenario jangka panjang (misalnya persentil 10 tahun).
  - Jalankan satu skenario *payable* berkorelasi.

**S-10. Pasar dan regulasi produk.** *Sisa sebagian ronde 2–4.*
- **Observasi:**
  - Pembeli tiap produk masih asumsi. Tata niaga timah Indonesia ketat: ekspor produk timah diatur Permendag (5 dan 6/2026 sudah disitasi sebagai risiko), dan smelter domestik terkonsentrasi.
  - Status produk (masih limbah B3 atau sudah bukan limbah) menentukan siapa yang boleh membeli.
  - Kondensat Pb hanya bisa dijual ke peleburan Pb sekunder berizin.
- **Perbaikan:**
  - Buat peta pembeli per produk: L1 ke produsen solder, L2 ke smelter timah, katode ke pasar Sn, kondensat ke peleburan Pb sekunder, dross ke pemanfaat B3 atau smelter Cu.
  - Untuk tiap produk, tulis syarat izin, status B3, dan acuan *payable* (TC/RC, penalti unsur).

**S-11. Dross Cu₆Sn₅ mengunci 20% Sn umpan, tetapi hanya dikredit 11% LME.** *Baru sebagai paket kerja.*
- **Observasi:** 650 kg Sn/bulan tertahan di dross S1, sebagian besar terikat stoikiometrik di Cu₆Sn₅ (~1,56 kg Sn per kg Cu). Ini kehilangan terbesar di rute.
- **Perbaikan:** Kaji opsi berikut:
  - (a) mengurangi pelarutan Cu di hulu (S-04);
  - (b) pemisahan kristal yang lebih baik (filtrasi atau sentrifugal untuk menurunkan lelehan terbawa dari 1,5 kg/kg);
  - (c) menjual dross ke smelter Cu dengan perhitungan penalti Sn;
  - (d) mengolah dross untuk memulihkan Sn.

**S-12. Matriks nasib pengotor belum lengkap (RM2).** *Baru sebagai tabel.*
- **Observasi:** RM2 meminta tahap keluarnya setiap pengotor. Naskah memetakan Al, Fe, Cu, Pb, dan Ag. Spesifikasi LME juga membatasi Zn, Ni+Co, Sb, Bi, As, Cd, dan S.
- **Perbaikan:**
  - Buat satu tabel unsur × tahap: S0 skim, S1 dross, S2 uap atau residu, S3 slime, elektrolit, atau katode.
  - Isi tiap sel dengan mekanisme dan kadar target.
  - Masukkan juga S dari langkah sulfur. Batas LME untuk S ~0,001%.

### 4.3 Minor

- **S-13.** Cu₆Sn₅ "mengapung": densitas 8,28 g/cm³ dan lelehan ~8,5 g/cm³ hanya berbeda ~0,2. Laju naik kristal (Stokes) kecil, jadi waktu tahan dan ukuran kristal perlu dihitung. *Sisa ronde 1.*
- **S-14.** Sn di slime S3 (2,5%) dianggap hilang permanen. Di praktik, slime dilebur ulang. Ini menggeser L3a (terkait S-01).
- **S-15.** Sumber panas kettle S0–S1 (listrik atau gas) belum dinyatakan. Bila gas, ada emisi langsung di luar faktor emisi listrik. Pemanfaatan lelehan panas dari tungku pembongkar baru disebut di lampiran.
- **S-16.** Rencana sampling belum ada: tiap kondisi hanya satu sampel. Full Paper perlu rencana sampling (jumlah inkremen, massa lot, replikasi) dan metode assay (ICP-OES, *fire assay* untuk Ag).

---

## 5. Peta breakdown untuk Full Paper

```mermaid
mindmap
  root((Case 02 Full Paper))
    A Pemahaman case
      A1 Basis dan variabilitas umpan
      A2 Mekanisme flux dan kondisi tungku pembongkar
      A3 Baseline L0 dan pasar timah
      A4 Skala dan konteks REMIND
    B Rute dan produk
      B1 Spesifikasi produk per level
      B2 Matriks nasib pengotor
      B3 Alternatif L3
      B4 Rantai nilai dross S1
      B5 Integrasi hulu
    C Akurasi keteknikan
      C1 S1 CALPHAD dan pemisahan kristal
      C2 S2 kesetimbangan dan kinetika
      C3 S3 atau crystallizer
      C4 Neraca massa lengkap
      C5 Neraca energi
      C6 Validasi independen
    D Tekno-ekonomi
      D1 CAPEX rinci
      D2 OPEX rinci
      D3 Basis finansial
      D4 Pendapatan dan payable
      D5 Ketidakpastian
      D6 Kurva NPV vs kemurnian
    E Implementasi
      E1 Perizinan dan status B3
      E2 K3
      E3 Lingkungan dan sirkularitas
      E4 Peta jalan Fase 0
    F Narasi
      F1 Tesis dan judul
      F2 Skala acuan
      F3 Struktur bab
```

Prioritas: **P1** = dapat mengubah kesimpulan atau skor besar, kerjakan dahulu; **P2** = memperdalam dan menutup pertanyaan juri; **P3** = pelengkap. Kolom "Juri" memetakan ke matriks penilaian (Identifikasi 15%, Teknis 20%, Inovasi 15%, Data 10%, Kelayakan 15%, Keberlanjutan 10%, Koherensi 5%).

### A. Pemahaman case dan akar masalah

| Kode | Pertanyaan kunci | Status | Yang dibutuhkan | Keluaran Full Paper | Prioritas | Juri |
|---|---|---|---|---|---|---|
| A1 | Berapa logam sebenarnya per t solder kasar, dan seberapa besar variasinya antar-lot? | Basis 100% logam; variasi V1–Y2 lewat `w_v1` | Total analisis tak ternormalisasi atau LOI dari REMIND; parameter `x_nonlogam`; rencana sampling | Tabel karakterisasi umpan dengan basis eksplisit | P1 (S-02) | Data, Teknis |
| A2 | Mengapa flux tidak memisahkan Sn/Pb, dan mengapa kondisi tungku pembongkar mengubah rasio 0,79 ke 1,10? | Hanya mekanisme penggabungan tetesan | Argumen Ellingham (SnO₂ vs PbO), kelarutan Cu vs suhu, keterangan V1/Y2 dari REMIND | Sub-bab RM1 lengkap: bisa (gabungkan tetesan, buang Zn/Al) dan tidak bisa (memisahkan fasa cair tunggal); tuas hulu | P1 (S-04) | Identifikasi |
| A3 | Kepada siapa REMIND menjual sekarang, berapa p0, dan bagaimana struktur pasar timah domestik? | p0 55% asumsi; pembanding lapak AS | Faktur atau kuotasi; peta smelter dan produsen solder domestik; aturan tata niaga | Peta rantai nilai L0 sampai L3 | P2 (S-10) | Identifikasi, Kelayakan |
| A4 | Berapa tonase board TV REMIND sebenarnya? | 4,4 t sebagai inferensi batas atas | Porsi board TV dari REMIND; target 6.000 t/tahun | Skala acuan 7,5 t + rentang dengan label jelas | P1 (S-05) | Identifikasi |

### B. Desain rute dan produk

| Kode | Pertanyaan kunci | Status | Yang dibutuhkan | Keluaran Full Paper | Prioritas | Juri |
|---|---|---|---|---|---|---|
| B1 | Spesifikasi apa yang harus dipenuhi tiap produk agar *payable*-nya berlaku? | Hanya LME untuk L3 | ISO 9453/ASTM B32 untuk L1; spesifikasi pembeli *crude tin*; BS EN 610 lengkap; spesifikasi Pb sekunder | Tabel spesifikasi produk vs kadar model per unsur | P1 (S-03) | Teknis, Kelayakan |
| B2 | Di tahap mana tiap pengotor keluar, lewat mekanisme apa? | Sn, Pb, Cu, Al, Fe, Ag saja | Data termodinamika (kelarutan, tekanan uap, potensial elektroda) untuk Zn, Ni, Ca, Sb, Bi, As, Cd, S | Matriks unsur × tahap | P1 (S-12, S-03) | Teknis |
| B3 | Rute L3 mana yang paling murah ke spesifikasi LME? | Elektrorefining sulfat saja | Data *crystallizer* (umpan, produk, energi, CAPEX); distilasi dua tahap | Perbandingan L3a vs L3b; peta keputusan baru | P1 (S-01) | Teknis, Inovasi |
| B4 | Bagaimana memulihkan Sn dari dross Cu₆Sn₅? | Kredit 11% LME; pemisah dross 80% | Opsi filtrasi atau sentrifugal; syarat smelter Cu; pengolahan dross | Pohon opsi dross dengan NPV tiap opsi | P2 (S-11) | Teknis, Keberlanjutan |
| B5 | Apa yang bisa diubah di tungku pembongkar agar Sn tidak hilang ke dross dan Cu tidak larut? | Belum dibahas (hanya hemat energi lelehan panas di lampiran) | Parameter tungku dari REMIND; literatur pelarutan Cu di solder | Rekomendasi hulu tanpa CAPEX + uji Fase 0 | P2 (S-04) | Inovasi, Identifikasi |

### C. Akurasi keteknikan

| Kode | Pertanyaan kunci | Status | Yang dibutuhkan | Keluaran Full Paper | Prioritas | Juri |
|---|---|---|---|---|---|---|
| C1 | Berapa waktu tahan agar Cu₆Sn₅ terpisah, dan berapa lelehan terbawa yang realistis? | CALPHAD kuat; pemisahan pakai analogi paten | Stokes (Δρ ~0,2 g/cm³), ukuran kristal; data filtrasi solder | Desain S1: suhu, waktu tahan, alat pisah | P2 (S-13) | Teknis |
| C2 | Berapa waktu dan luas evaporasi untuk 1% Pb, dan apakah tungku 6 t/hari dalam kampanye masuk akal? | VLE + ΔT empiris | Laju Hertz-Knudsen-Langmuir dengan koefisien; geometri tungku vendor | Desain S2 berbasis laju; pembanding tungku kecil kontinu | P2 (S-07) | Teknis |
| C3 | Berapa toleransi Pb anode, *bleed* elektrolit, dan partisi Sb/Bi/As/Ag di S3, atau kinerja *crystallizer*? | EP409 + asumsi 93,3% ke slime | Data partisi elektrolit sulfat; data *crystallizer* | Desain tahap akhir terpilih | P2 | Teknis |
| C4 | Apakah neraca tertutup untuk material yang ditimbang, termasuk reagen? | Tertutup untuk logam | `x_nonlogam`, reagen (S, NaOH/NH₄Cl, H₂SO₄, flux), unsur minor | Neraca lengkap per aliran, termasuk reagen dan residu | P1 (S-02, S-03) | Teknis, Data |
| C5 | Apakah energi per tahap dan sumber panasnya benar? | Terkalibrasi; sumber panas kettle tidak disebut | Jenis pemanas kettle; pemanfaatan lelehan panas tungku pembongkar | Neraca energi dengan sumber panas | P3 (S-15) | Keberlanjutan |
| C6 | Angka mana yang tervalidasi independen, dan mana yang hanya dikalibrasi? | Tabel §11 sudah memisahkan | Satu atau dua data holdout (misalnya Kong 2012, Jia 2013) | Tabel validasi jujur | P3 | Data |

### D. Tekno-ekonomi dan keputusan

| Kode | Pertanyaan kunci | Status | Yang dibutuhkan | Keluaran Full Paper | Prioritas | Juri |
|---|---|---|---|---|---|---|
| D1 | Berapa CAPEX per alat, termasuk K3 dan perizinan? | Angka bulat "asumsi tim" | Daftar alat, kuotasi vendor, faktor instalasi | Tabel CAPEX per tahap, kelas AACE | P1 (S-08) | Kelayakan, Data |
| D2 | OPEX apa saja yang belum masuk? | Gaji, lab, K3, B3, listrik, rawat | Reagen, krusibel, oli pompa vakum, elektrolit, anode/katode awal | Tabel OPEX tetap dan variabel lengkap | P2 | Kelayakan |
| D3 | Basis riil atau nominal, dan kapan arus kas mulai? | Nominal WACC, harga datar; perizinan di luar NPV | Inflasi; jadwal izin | Paragraf basis finansial; arus kas dengan jadwal izin | P2 (S-08, S-09) | Kelayakan |
| D4 | Dari mana *payable* tiap produk? | Asumsi 85/93/98% | Kuotasi; struktur TC/RC dan penalti; logika *avoided cost* produsen solder | Tabel *payable* dengan sumber dan rentang | P1 (S-03, S-10) | Data, Kelayakan |
| D5 | Seberapa kuat pilihan level terhadap harga Sn jangka panjang dan korelasi *payable*? | MC saling bebas; rentang harga sempit | Skenario harga 10 tahun; matriks korelasi | Robustness pilihan level | P2 (S-09) | Data |
| D6 | Sampai kemurnian berapa layak, per skala? | Diskrit L1/L2/L3 | Hasil B3, B1, A1 | Kurva NPV terhadap kadar Sn per skala | P1 (S-06) | Teknis, Kelayakan |

### E. Implementasi, K3, lingkungan

| Kode | Pertanyaan kunci | Status | Yang dibutuhkan | Keluaran Full Paper | Prioritas | Juri |
|---|---|---|---|---|---|---|
| E1 | Izin apa, berapa lama, dan apakah produk masih B3? | Lampiran K dan L cukup rinci | Status izin REMIND saat ini; jalur *end-of-waste* | Jadwal izin dalam arus kas | P2 | Kelayakan |
| E2 | Bahaya apa per tahap dan kendalinya (hierarki kendali)? | Pb, arsin/stibin sudah | SO₂ (sulfur), kabut H₂SO₄, oli vakum ber-Pb, pembersihan kondensor | Matriks bahaya × tahap × kendali × biaya | P2 | Kelayakan |
| E3 | Berapa emisi, residu B3, dan indikator sirkularitas? | Emisi listrik gate-to-gate; 86% logam terjual | Massa residu per aliran (dross, skim, slime), air limbah S3 | Neraca residu B3 + indikator | P3 | Keberlanjutan |
| E4 | Apa saja yang diuji di Fase 0, berapa biayanya, oleh siapa? | Lampiran L | Daftar uji (assay, uji pemisah dross, uji distilasi vendor, kuotasi) | Rencana Fase 0 dengan biaya vs nilai data US$70–89 rb | P2 | Kelayakan |

### F. Narasi dan argumen

| Kode | Pertanyaan kunci | Status | Yang dibutuhkan | Keluaran Full Paper | Prioritas | Juri |
|---|---|---|---|---|---|---|
| F1 | Apa satu kalimat jawaban kita? | "Data dahulu, baru bangun" | Hasil D6 | Judul dan abstrak yang memimpin dengan rute + kemurnian + skala; gerbang sebagai pengaman | P1 (S-05) | Koherensi, Teknis |
| F2 | Skala mana yang menjadi acuan? | Dua skala bergantian (7,5 dan 4,4 t) | - | 7,5 t acuan; lainnya sensitivitas | P1 (S-05) | Koherensi |
| F3 | Bagaimana bab Full Paper memetakan RM1 sampai RM4? | EA 4 bab | - | Bab per RM + bab implementasi + bab risiko | P2 | Format |

---

## 6. Urutan kerja yang disarankan

| Gelombang | Waktu | Isi | Ketergantungan |
|---|---|---|---|
| 1 | 16–31 Des (sambil menunggu pengumuman) | A1/C4 parameter non-logam; B1+B2 spesifikasi dan matriks pengotor (termasuk Zn dan sulfur); riset B3 *crystallizer*; argumen A2; daftar pertanyaan TM2 | Murah, tidak menunggu data REMIND |
| 2 | 1–12 Jan (dikerjakan 16 Des kecuali TM2, §10) | Jawaban TM2 masuk; D1/D2 rincian CAPEX-OPEX; C2 kinetika S2; B4 opsi dross; D3/D5; jalankan ulang model; D6 kurva kemurnian; peta keputusan baru | D6 butuh B1, B3, A1. D1 butuh B3 (daftar alat) |
| 3 | 13–25 Jan | F1–F3 tesis dan struktur; tulis Full Paper; satu ronde juri simulasi (metalurgi + praktisi REMIND) | Semua di atas |

---

## 7. Pertanyaan untuk REMIND/panitia (TM2, 1 Jan 2027)

1. Apa beda kondisi V1 (PR-04) dan Y2: suhu, waktu tahan, jenis board, dan jenis serta dosis flux?
2. Berapa jumlah total hasil analisis sebelum normalisasi? Adakah data oksigen, LOI, atau residu tak larut?
3. Berapa kadar Zn, Ni, Ca, dan Fe masing-masing (bukan gabungan)?
4. Apakah dross atau terak tungku pembongkar ditimbang dan dianalisis? Berapa Sn di dalamnya?
5. Berapa tonase board TV per bulan saat ini, dan berapa porsinya dari total limbah elektronik?
6. Kepada siapa solder kasar dijual sekarang, dan berapa persen nilai Sn yang dibayar?
7. Apakah lelehan dari tungku pembongkar bisa dialirkan panas ke tahap berikutnya?
8. Izin pengelolaan limbah B3 apa yang sudah dimiliki REMIND, dan apakah lokasi punya ruang serta daya listrik untuk unit baru?
9. Apakah tersedia sampel tambahan untuk assay Ag, Sb, Bi, As, dan Cd?

---

## 8. Klaim di dokumen ini yang perlu diverifikasi sebelum dipakai di naskah

| Klaim | Status |
|---|---|
| *Crystallizer* tipe Yunnan menurunkan ~10% Pb ke ~0,05% Pb | Dari catatan riset tim; sumber paten belum dicek per halaman |
| Rumpun paten Metallo memakai *crystallizer* setelah distilasi (US 2022/0074022 A1) | Atribusi dari ringkasan pencarian; cek halaman paten |
| Batas Cu, Zn, Al untuk solder Sn-Pb (ISO 9453 / ASTM B32 / JIS Z 3282) | Orde besaran; angka pasti cek ke teks standar |
| Eutektik Sn-Zn ~8,8% Zn pada 198 °C | Diagram fase baku; cek ke ASM Handbook atau basis data NIST yang sama |
| Selisih ΔG° SnO₂ vs 2PbO ~140 kJ/mol O₂ | Dari ΔfG°298 tabel termokimia; hitung ulang pada suhu operasi |
| Harga LME Sn ~US$13 rb (2020) dan ~US$51 rb (2022) | Cek ke data historis LME |
| Aturan tata niaga dan ekspor produk timah | Cek ke Permendag 5 dan 6/2026 yang sudah disitasi |

---

## 9. Hasil gelombang 1 (16 Desember 2026)

Dikerjakan di branch `perbaikan-audit` (worktree `.wt/perbaikan-audit`). Riset: `audit/putaran3/riset_crystallizer.md`, `audit/putaran3/riset_spesifikasi_zn_sulfur.md`. Model: `model/case02_model.py` (self-check lolos), `model/analisis_rm1.py`. Kerangka nilai: `fullpaper/KERANGKA_5_PERTANYAAN.md`.

| Temuan | Yang dikerjakan | Hasil |
|---|---|---|
| S-01 tahap akhir | Riset *crystallizer* dan distilasi dua tahap; level baru L3v di model (§3e) | *Crystallizer* ditolak: Metallo hanya mencapai Pb 0,24% dari umpan ~1% Pb (LME 0,050%); tipe Yunnan dirancang untuk umpan Pb >15% dan 5–30 t/hari. **L3v** = sulfur pada *crude tin* + lintasan kedua distilasi vakum (1.049 °C, 0,5 Pa, data Metallo VD2) di tungku S2 yang sama, CAPEX tambahan US$50 rb (asumsi). Deterministik: NPV US$0,82 juta pada 7,5 t, di atas L2 (0,73) dan elektrorefining L3 (0,42). Syaratnya: produk lolos anggaran pengotor LME, yaitu Ag umpan ≤~0,04% dan Sb ≤~0,08%. Monte Carlo: L2 terbaik menurut rata-rata (0,41 vs 0,33 juta); L3v terbaik di 15% iterasi |
| S-02 basis massa | Parameter `x_nonlogam`, tabel §2b | Non-logam 20%: NPV L2 0,73 → 0,45 juta; silang L1–L2 4,8 → 6,1 t; pada 4,4 t pilihan bergeser ke L1 mulai 10% |
| S-03 spesifikasi L1 | Batas ISO 9453:2006; Zn dipisah dari "lain"; cabang pemurnian L1 (§3d) | Paduan S1 melanggar Cu (0,159% vs 0,08%) dan Zn (0,56% vs 0,001%). Langkah Zn (klorida) dan sulfur: dross L1 141 kg/bulan, reagen US$234/tahun, SO₂ ~11 kg/tahun; NPV L1 pada 4,4 t turun 0,28 → 0,23 juta. Zn yang tidak lagi dianggap mengikat Sn menurunkan Sn di dross S1 650 → 608 kg/bulan, sehingga NPV L2 naik 0,67 → 0,73 juta |
| S-04 RM1 | `model/analisis_rm1.py` → `model/output_rm1.md` | Urutan oksidasi Al > Zn > Sn > Pb > Cu (ΔfG° cocok NIST-JANAF dalam 0,5 kJ/mol); Sn + 2PbO → SnO₂ + 2Pb, K ≈ 2×10¹¹ pada 350 °C. Total logam terukur naik 15% dengan flux (Sn, Pb, Al konsisten). Zn umpan 0,6–1,1%. Hipotesis kehilangan Sn di hulu 28–36% (US$0,61–0,91 juta/tahun nilai terkandung), menunggu assay dross tungku pembongkar |

**Akibat terhadap kesimpulan EA**
1. Jawaban "sampai kemurnian berapa" kini bergantung pada assay, bukan hanya skala.
   - Bila Ag dan Sb umpan rendah, kelas LME dicapai lebih murah lewat L3v daripada lewat elektrorefining.
   - Bila tidak, berhenti di L2.
   - Elektrorefining baru unggul bila Ag ≥0,105% (pada 7,5 t) atau skala ≥75 t.
2. Titik silang L2 di atas L1 turun dari 6,3 ke 4,8 t, sehingga pada 4,4 t L1 dan L2 hampir setara.
3. Nilai data Fase 0 menjadi US$53 rb (7,5 t) dan US$96 rb (4,4 t). Assay Ag dan Sb sekarang menentukan teknologi tahap akhir, bukan hanya kredit Ag.

**Asumsi baru yang belum bersumber** (perlu diuji di Fase 0 atau dicari di gelombang 2):
- `logam_per_zn` dan `logam_per_cu_s` (3 kg logam terbawa per kg Zn atau Cu yang dibuang).
- `s_ke_so2` (0,3).
- CAPEX L3v (US$50 rb).
- Kemampuan tungku vendor mencapai 0,5 Pa.

Batas model yang sudah diketahui:
- Penyisihan Sb di VD2 sebesar 83% adalah inferensi dari satu tabel paten.
- Bi dan As belum dimodelkan.
- Jam tungku tambahan untuk VD2 belum masuk perhitungan kampanye.

---

## 10. Hasil gelombang 2 (16 Desember 2026)

Dikerjakan lebih awal dari jadwal (rencana 1–12 Jan) tanpa jawaban TM2; butir yang menunggu REMIND ditandai. Riset: `audit/putaran4/riset_capex_opex.md`, `riset_kinetika_s2.md`, `riset_dross_harga.md`. Model: `model/case02_model.py` (self-check lolos, uji baru (u)), bagian baru di `model/output_case02.md` §4c, §5c–§5g, §7b, §9.7, §9.8. Gambar baru: `EA/lampiran/gambar/kurva_kemurnian.png`.

| Paket | Yang dikerjakan | Hasil (7,5 t, p0 55%, kecuali disebut) |
|---|---|---|
| D1 CAPEX rinci | Daftar alat per blok (FOB × landed × instalasi tanpa bangunan) + baris K3; parameter `capex_rinci` (base 1) | Angka bulat lama S0–S2 masuk rentang bersumber; S3 tampak tinggi (FOB alat ~US$60 rb). **CAPEX K3 tidak ada di model lama**: LEV + baghouse, ruang ganti, XRF, scrubber = US$120–185 rb per level. CAPEX L1/L2/L3/L3v: 142/332/632/382 → 212/408/630/477 rb. AACE Kelas 5 (−50%/+100%), sama dengan rentang `m_capex` |
| D2 OPEX | Sewa bangunan 400–800 m² (Rp42.500/m²/bulan) | US$11–22 rb/th. Krusibel, oli vakum, APD, uji emisi tidak berharga di sumber; dianggap masuk rawat 5% + anggaran K3 |
| D1+D2 akibat | Jalankan ulang | NPV L1/L2/L3/L3v: 0,59/0,73/0,42/0,82 → **0,47/0,59/0,33/0,66 juta**. Urutan level tetap. Skala minimum L1 2,3 → 3,2 t; silang L1–L2 4,8 → 5,3 t; L3v > L2 2,4 → 4,5 t. Pada 4,4 t L1 terbaik (0,13), L2 dan L3v 0,08 |
| C2 kinetika S2 | Hertz-Knudsen-Langmuir + integrasi batch (`fluks_pb`, `jam_distilasi`); α 0,13 dari koefisien perpindahan massa Zhao 2017; jam VD2 masuk kampanye | Laju turun ~49× dari 52% ke 1% Pb. Pada luas 9 m² (turunan ~1,5 m² per t/hari, bukan data vendor): S2 3,7 jam dan VD2 0,9 jam per kampanye, di bawah 7,3 jam kapasitas listing. Jadi kapasitas tungku masuk akal bila tray bertingkat; luas dan jam per siklus termal dimintakan ke vendor. Bukti umur krusibel hanya dari operasi kontinu: operasi per kampanye adalah risiko belum berbukti |
| C2 unsur minor | Partisi S2 dari tabel Metallo VD1 | Bi 1–5% tinggal di crude tin (ikut Pb), As 20–60%, Sb 60–85% (model tetap 100%). Batas umpan agar L3v lolos LME: Sb 0,10%, Bi 0,21%, **As 0,017%**. Bi bukan kendala; As menjadi assay yang menentukan bersama Sb dan Ag |
| B4 opsi dross | Pohon opsi §5f, ΔNPV L2 sebagai batas CAPEX yang dibenarkan | Tanpa pemisah: −0,43 juta. Pemisahan kristal lebih baik (terbawa 1,0/0,5 kg/kg): +71/+141 rb. Na₂S: +88 rb. Dross ke smelter Sn pada payable 25/40%: +165/+341 rb. Hulu, Cu umpan −25/−50%: +222/+444 rb tanpa CAPEX. Angka sentrifugal, payable smelter, dan efek suhu tungku pada Cu **tidak ditemukan**, jadi semua opsi kecuali a dan b adalah asumsi uji |
| D3 basis finansial | Parameter `eskalasi`, `inflasi` (2,5%, sasaran BI); `npv_bulan0` jalur AMDAL dan UKL-UPL; §5c | Base (harga datar, WACC 12% nominal) konservatif: basis riil konsisten (WACC 9,3%) NPV L2 0,74, nominal dengan eskalasi 0,72. Dilihat dari bulan 0 termasuk dokumen: AMDAL 0,46, UKL-UPL 0,53. Urutan level tidak berubah di semua basis |
| D5 harga Sn | Harga impas §5d; Monte Carlo harga jangka panjang §9.8; payable berkorelasi §9.7 | Harga impas pada 7,5 t: L1 19,0 rb, L2 22,2 rb, L3v 22,5 rb; **L2 > L1 hanya di atas US$28,8 rb**, L3v > L2 di atas 25,1 rb. Pada 4,4 t L1 butuh ≥30,7 rb. Sebaran historis 2016–2025 (median 23 rb): **L0 terbaik menurut rata-rata pada kedua skala** (peluang L0 67% pada 7,5 t). Rezim 2021–2026: L2 0,14 juta. Korelasi payable ρ 0,9 hampir tidak mengubah keputusan (L2 tetap; EVPI 113 → 96 rb) |
| D6 kurva kemurnian | `kurva_kemurnian()`, tabel §5e, Gambar kurva_kemurnian | Optimum: 4,4 t L1 (47,8% Sn); 7,5–30 t L3v (99,87% Sn) bila lolos LME; bila tidak, kurva turun ke crude tin 98,6% (L2). Menurunkan Pb crude di bawah 1% tidak menambah nilai tanpa kuotasi yang membayarnya. Elektrorefining selalu di bawah L3v |
| Peta keputusan | §8 dijalankan ulang | Pada p0 55%: L1 dari ~5 t ke bawah, L3v dari 7,5 t ke atas; L0 di 2,5 t. Monte Carlo 7,5 t tetap memilih **L2** (rata-rata 0,25 juta; L3v terbaik hanya di 10% iterasi karena syarat assay) |

**Akibat terhadap tesis Full Paper**
1. Jawaban kemurnian bersyarat tiga: skala, assay (Ag, Sb, As), dan harga Sn. Rute S0–S2 adalah inti yang kuat; lintasan kedua (L3v) ditambahkan bila assay lolos; elektrorefining hanya bila Ag ≥0,088%.
2. Risiko terbesar yang belum dibahas EA adalah harga Sn. Proyek layak pada rezim harga sejak 2021, tidak pada rata-rata 2016–2025. Full Paper perlu menyatakan harga impas (L2 ~22 rb, L2 > L1 ~29 rb) sebagai gerbang, sama seperti p0.
3. Tuas termurah setelah pemisah dross ada di hulu (Cu umpan lebih rendah) dan di pembeli dross (smelter Sn). Keduanya tanpa CAPEX dan menunggu data REMIND (TM2 pertanyaan 1, 4, 6).

**Masih terbuka untuk gelombang 3 atau setelah TM2**
- Jawaban TM2 (§7): komposisi tak ternormalisasi, Zn terpisah, dross tungku pembongkar, tonase board TV, faktur p0.
- Kuotasi: tungku (luas tray, tekanan, jam per siklus), payable dross smelter Sn, biaya dokumen lingkungan.
- Kriteria AMDAL vs UKL-UPL dan efek PP 28/2025 belum dibaca.
- Biaya UKL-UPL Rp0,15 miliar dan semua alat bertanda "asumsi" di §5g.
- Harga Sn 2026 dari IMF/FRED (~51 rb Jan–Okt) lebih tinggi dari harga brief (40,8 rb, 24 Nov 2026); model tetap memakai brief.

**Catatan EA.** `paper/script/content.py` masih berisi teks EA. Angka di `model/angka_naskah.json` sudah berubah (L3v ikut level), jadi build EA sekarang tidak lagi mereproduksi PDF yang dikumpulkan. Versi EA yang dikumpulkan tetap ada di commit 6efb0db.

---

## 11. Hasil gelombang 3 (16 Desember 2026)

Dikerjakan lebih awal dari jadwal (rencana 13–25 Jan), tanpa jawaban TM2:
- F1–F3: `fullpaper/TESIS_DAN_STRUKTUR.md`. Keputusan tim: tesis memimpin dengan rute dan kemurnian (L2 inti, L3v bersyarat assay), gerbang sebagai pengaman; draf Markdown per bab.
- Draf Full Paper 8 bab: `fullpaper/naskah/00–08_*.md`, ~10.700 kata. Gerbang harga Sn (Gh) dan gerbang VD2 (G2v) ditambahkan.
- Satu ronde juri simulasi: `audit/putaran5/juri_g3_metalurgi.md` (skor perkiraan 69/100), `audit/putaran5/juri_g3_praktisi.md` (~71/100).

Sesi dihentikan dekat batas kuota yang ditetapkan tim, jadi **perbaikan temuan belum dikerjakan**.

**Temuan Kritis dan Mayor** (ringkasan; rincian dan bukti di laporan juri). Kolom cek: diperiksa orkestrator terhadap `model/output_case02.md`.

| ID | Tingkat | Lokasi | Temuan | Cek |
|---|---|---|---|---|
| M-01 | Kritis | 03 §3.5–3.6; model §3b | Kalimat "dasar termodinamika mengapa LME tidak tercapai dalam satu lintasan" bertentangan dengan L3v. Tabel suhu gelembung bukan batas bagi penguapan batch ke vakum (Rayleigh, β ~10⁴). Kendala satu lintasan adalah penguapan Sn dan waktu, bukan kesetimbangan | Benar; kalimat yang sama ada di teks model §3b |
| P-01 | Kritis | 04 §4.4, 05 §5.1, §5.8 | Tidak ada peta pembeli dan tata niaga di Indonesia untuk paduan, *crude tin*, dan Sn tanpa merek. *Payable* 85/93/98% diturunkan dari biaya olah konsentrat. Risiko Permendag 5 dan 6/2026 hanya ada di model | Benar |
| P-02 | Kritis | 07 §7.2–7.3 | Status limbah B3 produk hanya disebut sambil lalu; bila produk tetap B3, pembeli menyempit dan *payable* jatuh | Benar |
| P-04, P-05, M-08 | Mayor | 00, 05 §5.3, 06, 08 | Angka utama deterministik, padahal Monte Carlo berbeda. Pada 4,4 t L0 terbaik 61%. Pada 7,5 t rata-rata L3 0,16 > L3v 0,14. Pada 30 t L3 terbaik 65%. Klaim "elektrorefining selalu di bawah L3v" hanya berlaku deterministik. "77% ke 14%" memakai penyebut berbeda | Benar (§9.1–§9.3, §9.6) |
| M-02 | Mayor | 02 §2.6, 03 §3.6 | Inferensi Ag sirkular: rasio Sn/Pb dipakai sekaligus untuk hipotesis hulu dan untuk menyingkirkan SAC; 10% SAC sudah memberi Ag ~0,3% | Belum dicek |
| M-03 | Mayor | 03 Tabel 3.5, abstrak | Base Sb 0,03% bertentangan dengan satu-satunya data (0,125%), di atas batas L3v 0,10% | Benar; base dari ISO kelas E, data dari solder bak *wave*, bukan *board* TV |
| M-04 | Mayor | 03 §3.6, 04 Tabel 4.3 | Anggaran pengotor tidak per unsur (Ag 0,055%, Fe, Ni+Co, S, Zn, Cd); produk tanpa merek LME tetapi dibayar 98% | Belum dicek |
| M-05 | Mayor | 02 §2.4–2.5, 08 | Hipotesis oksidasi selektif Sn bertentangan dengan Zn yang masih tersisa di solder; nilainya masuk kesimpulan | Belum dicek |
| M-06 | Mayor | 03 Tabel 3.1 | Kristalisasi ke eutektik ~Sn63Pb37 (produk solder) terlewat; mekanisme Harris salah; elektrolit fluosilikat atau MSA tidak dibahas | Belum dicek |
| M-07 | Mayor | 03 §3.5, 04 Tabel 4.6 | Pb 1% diambil dari ujung terbaik rentang industri 0,6–10% lalu disebut validasi | Benar (§11 model menyebut "batas bawah") |
| M-09 | Mayor | 03 §3.5 | α 0,13 dan luas 9 m² berasal dari abstrak dan turunan, tetapi 3,7 jam disajikan sebagai hasil | Benar |
| P-03 | Mayor | 06 §6.5, 08 §8.2 | Fase 0 tanpa pelaksana dan tanpa biaya bawah-ke-atas (US$38–80 rb adalah nilai informasi, bukan anggaran); kirim sampel B3 ke vendor luar negeri terhalang aturan | Benar |
| P-06 | Mayor | 03 §3.5, 04 §4.5 | Satu tungku vendor Tiongkok tanpa faktor ketersediaan, suku cadang, rencana saat tungku mati | Benar |
| P-07 | Mayor | 05 §5.1 | CAPEX terlewat: bea impor, tambah daya PLN, komisioning, kontingensi, assay wasit; modal kerja 1 bulan | Belum dicek |
| P-08 | Mayor | 07 §7.3 | PP 28/2025, daftar wajib AMDAL, KBLI, lokasi belum dipetakan; UKL-UPL 9 bulan menopang klaim "masuk jendela REMIND" | Benar (sudah tercatat terbuka di §10) |
| P-09 | Mayor | 01 §1.1, 05 | Kas L2 ~US$0,6 juta ≈ 45% dana US$1,3 juta tidak dibahas; WACC 12% rendah untuk perusahaan rintisan; perisai pajak grup | Benar |

**Catatan orkestrator (di luar juri):** lokasi "Kabupaten Tangerang, Banten" di 01 §1.1 disimpulkan dari UMK dan faktor emisi model, perlu dicek ke brief. Kalimat "*dross* solder terutama oksida timah" di 02 §2.4 belum bersitasi. Lima kunci pustaka baru (`zhao2017`, `aacere`, `imffred`, `metals2022`, `janaf`) belum ada di `PUSTAKA`.

**Urutan perbaikan yang disarankan (gelombang 3b)**
1. Teks saja: M-01 (juga teks model §3b), P-04/P-05/M-08 (angka utama menyandingkan deterministik dan rata-rata Monte Carlo), M-07, M-09, M-06.
2. Model: skenario Sb dan Ag dari data (M-02, M-03), anggaran pengotor per unsur (M-04), pos CAPEX terlewat dan kontingensi (P-07), kepekaan WACC dan tanpa perisai pajak grup (P-09), ketersediaan tungku (P-06).
3. Riset: peta pembeli dan tata niaga timah (P-01), status B3 produk dan PP 28/2025 (P-02, P-08), anggaran Fase 0 bawah-ke-atas (P-03).
4. Gambar: Ellingham, harga impas terhadap sebaran historis, diagram alir dengan VD2 dan cabang L1; bangun ulang peta keputusan, pohon keputusan, peta jalan.

---

## 12. Hasil gelombang 3b (16 Desember 2026): temuan §11 dan lima juri baru

Keputusan tim lewat pilihan ganda: basis konservatif sebagai angka utama; L2 utama dan L3v opsi bersyarat; PDF, DOCX, dan lampiran lengkap; bahasa formal tanpa em dash dan dirapikan; lima juri simulasi; commit dan push. Riset regulasi dan pasar: `audit/putaran6/riset_regulasi_pasar.md`. Hasil: `paper/output/fullpaper/`.

**Keputusan yang diambil orkestrator dan perlu dikonfirmasi tim.** Setelah temuan lima juri masuk model, tesis "L2 layak pada 7,5 t" tidak bertahan. Pertanyaan pilihan tesis ditutup tanpa jawaban, jadi naskah memakai opsi yang direkomendasikan: *crude tin* adalah target kemurnian, dan REMIND tidak membangun pada 7,5 t sebelum Fase 0.

### 12.1 Pergeseran angka (7,5 t/bulan, p0 55%)

| Besaran | Gelombang 2–3 | Setelah §11 | Setelah lima juri |
|---|---|---|---|
| CAPEX L2 (US$ ribu) | 408 | 532 | 634 |
| NPV L1 / L2 kasus dasar (US$ juta) | 0,47 / 0,59 | 0,35 / 0,40 | 0,25 / 0,22 |
| Rata-rata Monte Carlo L2 (US$ juta) | 0,25 | 0,16 | −0,19 |
| Peluang NPV L2 > 0 | 81% | 72% | 32% |
| Silang L1–L2 (t/bulan) | 5,3 | 6,6 | 8,0 |
| Skala agar rata-rata L2 positif (t/bulan) | – | – | ~9,4 |
| Harapan NPV setelah Fase 0 (US$ ribu) | 331 | 253 | 116 |

### 12.2 Status temuan §11

| ID | Status | Penanganan |
|---|---|---|
| M-01 | Selesai | Klaim "dasar termodinamika" dihapus dari naskah dan model; Rayleigh, kinetika, dan batas gelembung VD2 ditampilkan (Bab 3.5–3.6) |
| P-01 | Sebagian | Tabel calon pembeli dan larangan ekspor Permendag 6/2026 dari teks asli; kuotasi tetap belum ada |
| P-02 | Selesai di naskah | Status B3 menjadi gerbang G0s; Pasal 107 dan 109 Permen LHK 6/2021; perlu konfirmasi KLH |
| P-04, P-05, M-08 | Selesai | Kasus dasar selalu disandingkan dengan Monte Carlo; peluang memakai satu penyebut |
| M-02 | Selesai | Rasio Sn/Pb tidak lagi dipakai sebagai bukti; skenario SAC305 0–10% |
| M-03 | Selesai | Base Sb 0,125% |
| M-04 | Selesai | Tabel spesifikasi per unsur; sebutan "kimia Sn99,85" |
| M-05 | Selesai | Hipotesis hulu diturunkan; bukti tandingan Sn/Pb PCB TV 0,76–1,34 |
| M-06 | Selesai | Harris dikoreksi; kristalisasi ke Sn60Pb40 dihitung; elektrolit non-sulfat dibahas |
| M-07, M-09 | Selesai | Pb 1% dinyatakan optimistis; waktu distilasi berupa rentang |
| P-03 | Selesai | Tabel Fase 0 dengan pelaksana dan biaya Rp73–161 juta |
| P-06 | Selesai | Skenario tungku berhenti; suku cadang dan uji terima masuk CAPEX |
| P-07 | Selesai | Kontingensi, komisioning, daya, modal kerja 2 bulan |
| P-08 | Selesai | PP 28/2025 dan Permen LHK 4/2021 dibaca; jalur dasar AMDAL, jalur cepat RKL-RPL rinci kawasan industri |
| P-09 | Selesai | Kebutuhan kas, diskonto 15–20% |
| M-10 sampai M-15, P-10 sampai P-13 | Selesai | Di Bab 3–8 |

### 12.3 Lima juri baru (`audit/putaran6/juri_*.md`)

Skor naskah sebelum perbaikan 12.3: REMIND 80,6; metalurgi 80,0; akademisi 79,6; praktisi 79,1; lingkungan 78,5 (rata-rata 79,6; gelombang 3: 69 dan 71). **Naskah setelah perbaikan belum dinilai ulang.**

| Temuan | Status | Penanganan |
|---|---|---|
| AK-01 (Kritis), RM-01, AK-09, PR-02: L1 disarankan padahal rata-ratanya negatif; jalur paket terlewat | Selesai | Rekomendasi L1 dicabut; jalur paket dan NPV bertahap (`npv_bertahap`) dihitung |
| AK-02: rentang CAPEX terhadap estimasi setelah kontingensi | Selesai | Segitiga 0,5; 0,667; 2 (median 1) |
| AK-03: sebaran *payable* L2 terlalu sempit | Selesai | 78–96%; L3 dan L3v 88–99,5% |
| AK-04: p0 dipatok | Selesai | EVPPI p0 US$82 ribu; semua peluang disebut bersyarat p0 |
| AK-05, MT-04: tabel validasi sirkular | Selesai | Tabel 4.6 memisahkan masukan dari uji |
| AK-06, RM-02: harga Sn | Selesai | Penurunan ke median lima tahun; rezim historis di kesimpulan |
| AK-07, RM-04, PR-08: target 6.000 t | Selesai | Ditulis sebagai kumulatif akhir 2025 |
| AK-08: CAPEX lama di lampiran | Selesai | Tabel A memakai CAPEX rinci |
| RM-03: umpan V1, satu sampel | Selesai | Bab 2.1 dan 2.6 |
| RM-05, PR-04: alat terlewat | Selesai | Pompa 1,2 Pa, pendingin, UPS, *scrubber*, detektor, katrol |
| RM-06, PR-06: uji tungku 2×2 tidak dianggarkan | Selesai | Tabel 6.4, Lampiran L langkah 0f |
| RM-07: OPEX tetap dan variabel | Selesai | Tabel 5.2 |
| RM-08: tungku kecil dan jasa *toll* | Sebagian | Ongkos jasa impas dihitung; harga tungku kecil belum diperoleh |
| MT-01: Al terlarut | Sebagian | Dibahas dan masuk assay; belum dimodelkan |
| MT-02: logam terbawa *skim* S0 | Selesai | Base 6%, sebaran 3–12% |
| MT-03, PR-01: neraca panas dan kru | Selesai | Jam distilasi dibatasi 100 kW; 5 kampanye per bulan dalam satu *shift*; satu operator pengganti |
| MT-05: *crystallizer* bertahap | Sebagian | Alasan penolakan dilunakkan; tidak dimodelkan |
| PR-03: jadwal S2 | Selesai | 10 bulan dari pesan sampai operasi |
| PR-05: harga tungku | Selesai | Uji 2× dan 3× |
| PR-07: batas sistem dan lokasi | Sebagian | Bangunan sewa dinyatakan; angkutan antarlokasi belum dihitung |
| LK-01: Pasal 107 karena Pb ditambahkan | Selesai di naskah | Perlu konfirmasi KLH |
| LK-02, LK-03, LK-04: air *scrubber*, dioksin, NH₃, emisi Pb | Selesai | Bab 4.6, 7.3–7.5, Lampiran K |

### 12.4 Masih terbuka

1. Konfirmasi tim atas tesis (lihat atas).
2. Jawaban TM2 dan data REMIND: p0, tonase, total analisis, beda V1 dan Y2.
3. Kuotasi *payable* dan tungku, termasuk tungku yang lebih kecil dari 6 t/hari.
4. Konfirmasi KLH tentang status produk dan Pasal 107 atau 109; kode limbah solder kasar.
5. Teks asli AACE 18R-97, PP 22/2021, ASTM B339, dan metadata `jsdewes` serta `us845`.
6. Penilaian ulang naskah oleh juri setelah perbaikan 12.3.
