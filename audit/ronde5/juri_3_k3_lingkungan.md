# Audit Ronde 5 Juri 3: K3, Lingkungan, Regulasi, dan Keberlanjutan (Case 02)

Tanggal: 8 Desember 2026. Branch `perbaikan-audit`, commit 8b1d7a0. Peran: juri lawan. Hanya membaca; satu-satunya file yang ditulis adalah laporan ini.

Bahan: PDF 35 hlm. (isi hlm. 1–4, pustaka hlm. 5–7, Lampiran E hlm. 14–15, F hlm. 15–16, J hlm. 26, K hlm. 26–30, L hlm. 30–35). Sumber: `content.py`, `Lampiran_K_K3_lingkungan.md` (`Lamp-K`), `Lampiran_L_peta_jalan.md` (`Lamp-L`). Pratinjau hlm. 4 (Gambar 6) dan hlm. 35 (Gambar L.1) dilihat sebagai gambar.

Label bukti: TERVERIFIKASI (sumber/model/naskah) atau DUGAAN.

---

## 1. Ringkasan

Perizinan membaik paling banyak sejak ronde 2. AMDAL kini menjadi jalur dasar. Pra-gerbang G0a mencegah biaya AMDAL hangus. Nama SLO sudah benar. Pertek limbah B3 dan Pertek air limbah sudah masuk. Kerja sendirian di S2 sudah dilarang. Sisa masalah ada di tiga tempat: biaya AMDAL belum ada di model, jalur cepat "L1 saja lewat UKL-UPL" tidak berdasar, dan sitasi harga *dross* tetap tidak cocok dengan halamannya. Tema keberlanjutan di naskah isi justru menyusut. Kesimpulan tidak lagi memuat sirkularitas.

| Tingkat | Temuan baru (K5-) | ID |
|---|---|---|
| FATAL | 0 | tidak ada |
| BESAR | 0 | tidak ada |
| SEDANG | 2 | K5-01, K5-02 |
| KECIL | 4 | K5-03, K5-04, K5-05, K5-06 |

Status 10 temuan ronde 2: SELESAI 5, SEBAGIAN 1, MASIH ADA 4. K2-10 naik dari KECIL ke SEDANG.

---

## 2. Status temuan ronde 2

| ID | Tingkat r2 | Status r5 | Bukti |
|---|---|---|---|
| K2-01 AMDAL dan G0 bulan 3 | BESAR | **SELESAI** | K.1 mengutip baris 5 Permen LHK 4/2021 dan menetapkan AMDAL sebagai jalur dasar (hlm. 27; `Lamp-K:12`). G0 kini bulan 18, UKL-UPL bulan 9 (`Lamp-L:12,17`). Faktor penundaan 0,84 dan 0,92 dilaporkan (`Lamp-L:17`; dihitung ulang: 1/1,12^1,5 = 0,844). Hlm. 4: "kemungkinan besar melalui AMDAL". Sisa biaya AMDAL dipindah ke K5-01. |
| K2-02 Nama SLO salah | SEDANG | **SELESAI** | Hlm. 4: "Surat Kelayakan Operasional (SLO) instalasi pengendali emisi [12]". K.1 juga benar (`Lamp-K:13`). |
| K2-03 Pertek limbah B3 dan air limbah | SEDANG | **SELESAI** | K.1 baris "Pemanfaatan limbah B3" dan "Air limbah S3" (`Lamp-K:14-15`). Pertek air limbah menjadi syarat G2 (`Lamp-L:14`). Naskah isi hanya menyebut Persetujuan Lingkungan dan SLO. Itu wajar mengingat batas kata. |
| K2-04 Label 86% | SEDANG | **SELESAI** | Hlm. 4: "86% Sn+Pb umpan menjadi produk jual". E.1 memakai label yang sama (hlm. 14). |
| K2-05 Batas sistem CO2 | KECIL | **SEBAGIAN** | EF 0,87 kini bersumber [28] dengan catatan *combined margin* 2019 (E.1, hlm. 14). E.1 juga menjelaskan mengapa L1 lebih rendah. Hlm. 4 masih menulis "Intensitas rute L2 ... 2,07 t CO2 per ton Sn" tanpa kata "listrik tambahan" atau "gate-to-gate". |
| K2-06 Sif S2 dan lembur | SEDANG | **SELESAI** | K.2 S2: "dua operator hadir ... tidak ada kerja sendirian" (hlm. 28). E.2 menyatakan skenario kru bersama melanggar PP 35/2021 Pasal 26 [31] dan hanya pembanding (hlm. 15). KEP.102 sudah tidak dirujuk. |
| K2-07 Batas waktu simpan B3 | KECIL | **MASIH ADA** | Tidak ada "90 hari", kapasitas gudang, atau frekuensi kirim di K.2 dan K.4 (grep `Lamp-K`: tidak ada). |
| K2-08 Nama zat dan nomor lampiran Permenaker 5/2018 | KECIL | **MASIH ADA** | Tertulis "Timbal dan persenyawaannya" dan "Lampiran III/IV ... dibaca langsung" (`Lamp-K:9-10`). Kata "anorganik" tetap tidak ada. |
| K2-09 *Toll refining* "pengolahan" | KECIL | **MASIH ADA** | L.4: "perizinan berusaha pengolahan limbah B3 milik pihak lain" (`Lamp-L:76`). Kegiatannya pemanfaatan, bukan pengolahan. |
| K2-10 Harga *dross* [13] | KECIL | **MASIH ADA, naik ke SEDANG** | Judul [13] kini "40–49% Sn solder; solder dross" (hlm. 5), tetapi URL-nya sama. Halaman yang dibuka 8 Des 2026 hanya memuat "40-49% Sn Solder: $4.46/lb". Kata "dross" tidak muncul. Hlm. 2 bersandar ke [13]: "setara harga lapak dross solder AS [13]". Kredit *dross* US$35 ribu/th, sekitar 18% ΔEBITDA L1 (F.1, hlm. 15). TERVERIFIKASI (sumber). |

Temuan ronde 1 yang masih terbuka di ronde 2 (ringkas):

| ID | Status r5 | Bukti singkat |
|---|---|---|
| K-03 Batas emisi | SEBAGIAN | Gate-to-gate dan hanya listrik dinyatakan di E.1. Pos yang tidak dihitung (reagen, angkutan residu) belum didaftar. |
| K-04 "Biaya listrik total US$38,6/t" | MASIH ADA | E.1 hlm. 14. Angka ini belum memasukkan *start-up* 21.600 kWh. Dengan *start-up*, L3 = 78.605 kWh, sekitar US$53/t umpan. |
| K-05 Baku mutu emisi | SEBAGIAN, sedikit mundur | Catatan cakupan K.1 masih menulis "angka terketat yang terverifikasi". Hlm. 4 kini hanya "[18]" tanpa "sektor tambang" (lihat K5-06). |
| K-08 Skim ke pelebur Al | MASIH ADA | K.4 tidak berubah (hlm. 29). |
| K-09 Neraca Pb | SEBAGIAN | Neraca 3.003 = 2.814 + 189 cocok. "Tidak ada Pb yang dibuang ke tanah atau air" masih mutlak. Debu *baghouse* tidak dimodelkan. |
| K-11 SO2 dari sulfur | MASIH ADA | K.2 S1: "SO₂/H₂S ... R: kap isap + baghouse" (hlm. 28). *Baghouse* tidak menangkap gas. |
| K-12 Bahaya tungku vakum | SEBAGIAN | "UPS untuk kontrol dan pendingin" masih ada. Kebocoran air pendingin dan oli pompa ber-Pb belum dibahas. |
| K-14 Pemantauan Pb pekerja | MASIH ADA | K.3 tidak berubah: "lalu berkala" tanpa frekuensi. |
| K-15 Regulasi K3 alat | MASIH ADA | Pengesahan bejana, instalasi listrik, dan pesawat angkat belum ada di K.1. |
| K-16 Residu, ambien, TCLP | SEBAGIAN | Tidak berubah. Dengan AMDAL sebagai jalur dasar, rona awal Pb ambien kini lebih relevan. |
| K-17 Tema keberlanjutan | SEBAGIAN, mundur | Kesimpulan r2 memuat kalimat sirkularitas. Kesimpulan r5 (hlm. 4) tidak memuat sirkularitas, emisi, atau K3. Abstrak dan kata kunci tetap tidak memuatnya. |
| K-18 Ukuran *baghouse* | MASIH ADA | K.6 butir 3: ukuran *baghouse* bersama ditentukan sesudah *commissioning* L1. Pertek emisi untuk amplop L1–L2 terbit di G0 (bulan 18), sebelum data itu ada. Pertek kemungkinan perlu diubah sebelum S2 (DUGAAN). |
| K-19 Organik dan fluks di umpan | MASIH ADA | Register penerimaan dan S0 tidak menyebutnya. |
| K-20 Tanggap darurat | SEBAGIAN | K.5 tidak berubah. "Pb darah ≥30" masih dicatat sebagai darurat. |
| K-21 Lokasi dan masyarakat | MASIH ADA | Grep "Tangerang", "permukiman", "ambien" di `Lamp-K`, `Lamp-L`, `content.py`: tidak ada. AMDAL mewajibkan konsultasi publik. |

---

## 3. Temuan baru

### K5-01 | SEDANG | Biaya AMDAL tidak ada di model, padahal menentukan G0a pada 4,4 t

- **Lokasi:** K.6 butir 2 (hlm. 30; `Lamp-K:77`); L.1 baris 0-data dan L.2 penutup (`Lamp-L:11,52`); abstrak dan Tabel 3 (hlm. 1, 3).
- **Bukti:** "Biaya dokumen AMDAL belum ada di model; penawarannya diminta di langkah 0e dan masuk uji gabungan G0a" (`Lamp-K:77`). Abstrak: NPV L1 US$0,24 juta, median US$−0,05 juta pada 4,4 t. Nilai data Fase 0 ≤US$89 ribu. TERVERIFIKASI (naskah).
- **Mengapa cacat:**
  - Pada G0 (bulan 18), biaya AMDAL sudah *sunk*. Jadi aturan G0 di abstrak benar tanpa biaya itu.
  - Pada G0a, uang AMDAL dipertaruhkan. Ambang G0a lebih tinggi daripada ambang di abstrak, tetapi naskah tidak memberi angkanya.
  - Orde biaya AMDAL industri kecil kira-kira Rp0,3–1 miliar, setara US$16–55 ribu (DUGAAN, perkiraan profesi). Angka ini setara 7–23% NPV L1 pada 4,4 t. Orde besarnya sama dengan nilai data Fase 0 (US$89 ribu).
  - Ditambah faktor 0,84, NPV L1 dilihat dari bulan 0 turun dari 0,24 ke sekitar 0,15–0,19 (DUGAAN untuk rentang biaya). Median sudah negatif sebelum dikurangi biaya ini.
  - Juri akan bertanya: berapa NPV program dilihat dari bulan 0, termasuk izin?
- **Akibat:** Aturan "data dulu, baru bangun" kehilangan satu angka di gerbang yang paling mahal ditunda.
- **Saran:** Masukkan biaya AMDAL sebagai asumsi tim berlabel, misalnya Rp0,3–1 miliar, sebagai CAPEX tahun 0 untuk G0a. Laporkan NPV L1 dilihat dari bulan 0 di L.1. Tambahkan satu baris ambang G0a di G.1. Naskah isi tidak perlu diubah.
- **Usaha:** sedang (satu skenario model, dua baris lampiran).

### K5-02 | SEDANG | Jalur cepat "L1 saja lewat UKL-UPL" tidak berdasar; jendela pendanaan tidak konsisten

- **Lokasi:** L.3 (`Lamp-L:72`); K.6 butir 2 (`Lamp-K:77`); J.2 (hlm. 26).
- **Bukti:**
  - L.3: "penapisan di Fase 0 juga menanyakan apakah L1 saja, yang tidak menghasilkan kondensat Pb, cukup dengan UKL-UPL (penilaian tim, belum diverifikasi)". TERVERIFIKASI (naskah).
  - J.2: "L1 dapat masuk, L2–L3 kemungkinan di luarnya". L.3: L1 jalur AMDAL beroperasi ~akhir 2028, "di luar jendela itu". Kedua kalimat bertentangan. TERVERIFIKASI (naskah).
- **Mengapa cacat:**
  - L1 melebur solder ber-Pb 40,1% dan menjual paduan 47,5% Sn yang masih ber-Pb. Fungsi itu tetap dekat dengan "peleburan timah hitam" pada baris 5 (DUGAAN untuk tafsir pejabat penapisan).
  - Memecah rencana usaha L1–L2 agar tahap pertama lolos UKL-UPL berisiko dinilai sebagai penghindaran AMDAL (DUGAAN).
  - Bila L1 lolos lewat UKL-UPL, L2 memerlukan AMDAL baru sesudah G1. Asumsi tim sendiri 12 bulan, jadi L2 mundur sekitar setahun. Penundaan ini tidak ada di L.1, jalur paket, maupun G1.
  - REMIND mengelola limbah elektronik pihak lain. Bila REMIND sudah memegang AMDAL (baris 55, jasa pengelolaan limbah B3), jalurnya mungkin adendum ANDAL dan RKL-RPL, yang biasanya lebih cepat. Opsi ini tidak dibahas (DUGAAN; status dokumen REMIND tidak diketahui).
- **Akibat:** Satu-satunya jalur yang masuk jendela pendanaan bersandar pada tafsir yang belum diuji. Konsekuensinya untuk L2 juga tidak dihitung.
- **Saran (lampiran saja):**
  - Di L.3, tambahkan satu kalimat: "Bila L1 lewat UKL-UPL, L2 memerlukan AMDAL sendiri; G1 mundur ~12 bulan."
  - Tambahkan pertanyaan penapisan: "jenis dokumen lingkungan REMIND saat ini; bila AMDAL, jalur adendum".
  - Samakan J.2 dengan L.3.
- **Usaha:** kecil.

### K5-03 | KECIL | Gambar 6 dan Gambar L.1 memulai operasi L1 di bulan 21, teks di bulan 23

- **Lokasi:** Gambar 6 (hlm. 4), Gambar L.1 (hlm. 35); L.1 baris Fase 1 (`Lamp-L:13`).
- **Bukti:** Teks: "18–21 konstruksi; SLO ~2 bulan ...; operasi mulai ~bulan 23". Di kedua gambar, batang muda "operasi" L1 mulai tepat di bulan 21. Legenda G0 Gambar L.1 hanya menulis "persetujuan lingkungan (AMDAL) terbit". K.6 juga mensyaratkan Pertek emisi dan Pertek limbah B3. TERVERIFIKASI (pratinjau).
- **Akibat:** Juri regulasi akan melihat operasi sebelum SLO.
- **Saran:** Sisipkan segmen "SLO" bulan 21–23 di kedua gambar. Legenda G0: "Persetujuan Lingkungan dan Pertek terbit". Gambar tidak menambah kata naskah.
- **Usaha:** kecil.

### K5-04 | KECIL | Langkah Fase 0 yang memindahkan contoh B3 tidak menyebut manifes dan penerima berizin

- **Lokasi:** L.2 langkah 0a–0c (`Lamp-L:46-48`; hlm. 33).
- **Bukti:** 0a melebur 50–100 kg solder kasar di laboratorium. 0b mengirim paduan ke vendor tungku. 0c mengirim contoh ke 2–3 pembeli dan 1–2 pemanfaat *dross*. Biayanya "Rp5–10 juta (pengiriman contoh)". 0b sendiri menyebut "contoh berstatus limbah B3". TERVERIFIKASI (naskah).
- **Mengapa cacat:**
  - Pengiriman limbah B3 memerlukan manifes elektronik dan pengangkut berizin. Penerima juga harus boleh menerimanya. L.2 tidak menyebut satu pun (DUGAAN untuk ketentuan uji coba atau penelitian; Permen LHK 6/2021 tidak dibuka).
  - Residu uji 0a (skim, *dross*, fume) menjadi limbah B3 di laboratorium. Tidak disebut siapa yang menanganinya.
  - *Drossing* dengan sulfur di laboratorium melepaskan SO2 dan fume Pb. Persyaratan K3 laboratorium tidak disebut.
  - Bila vendor tungku hanya ada di luar negeri, 0b berada di jalur kritis tanpa rencana cadangan.
- **Saran:** Tambahkan satu kalimat di bawah tabel L.2: "Contoh dikirim dengan manifes elektronik lewat pengangkut berizin ke penerima yang boleh menerimanya. Residu uji kembali ke REMIND. Bila tidak ada tungku vakum domestik, 0b memakai uji jasa di laboratorium perguruan tinggi." Naikkan biaya pengiriman bila perlu.
- **Usaha:** kecil.

### K5-05 | KECIL | K.4 menyebut kondensat Pb "produk" tanpa syarat, sementara K.1 dan hlm. 3 menjadikannya bersyarat

- **Lokasi:** K.4 baris 5 (hlm. 29; `Lamp-K:55`) vs K.1 baris pemanfaatan (`Lamp-K:14`) dan hlm. 3.
- **Bukti:** K.1: "Status umpan dan produk (paduan, crude tin, kondensat Pb) ditetapkan di situ". Hlm. 3: "bila produk tetap berstatus limbah B3, hanya pemegang izin yang boleh membeli". K.4: kondensat Pb, kolom Status = "produk". TERVERIFIKASI (naskah).
- **Mengapa cacat:** Naskah isi sudah benar, tetapi lampirannya bertentangan. Juri juga akan bertanya apakah *payable* 85/93% masih berlaku bila pembelinya hanya pemegang izin. Pasarnya akan lebih sempit (DUGAAN).
- **Saran:** Kolom Status K.4: "produk bila Pertek menetapkannya; bila tidak, limbah B3 ke smelter Pb berizin". Tambahkan satu klausa di L.2 0c: "kuotasi diminta untuk kedua status".
- **Usaha:** kecil.

### K5-06 | KECIL | §3.4 menghapus kualifikasi "sektor tambang" untuk Pb 5 mg/Nm³

- **Lokasi:** hlm. 4; `content.py:157`.
- **Bukti:** Naskah r2 menulis "mengacu baku mutu sektor tambang [18]". Naskah r5: "*Baghouse* menargetkan Pb 5 mg/Nm3 [18]". Judul [18] memuat "Kegiatan Pertambangan" (hlm. 6). TERVERIFIKASI (naskah).
- **Akibat:** Juri yang membuka pustaka melihat baku mutu tambang dipakai tanpa penjelasan. Klaim ini tampak salah rujuk, padahal K.1 menjelaskannya.
- **Saran (netral kata):** Ganti "*Baghouse* menargetkan Pb 5 mg/Nm3 [18]" dengan "*Baghouse* menargetkan Pb 5 mg/Nm3 (acuan tambang [18])" (+2 kata). Sekaligus perbaiki K2-05: ganti "Intensitas rute L2 2.375 kWh dan 2,07 t CO2 per ton Sn, dengan biaya listrik hanya 0,3% nilai Sn" dengan "Listrik tambahan L2 2.375 kWh dan 2,07 t CO2 per ton Sn, biayanya 0,3% nilai Sn" (−2 kata). Neto 0 kata.
- **Usaha:** kecil.

**Catatan K-17 (tanpa ID baru):** Untuk mengembalikan sirkularitas ke kesimpulan tanpa menambah kata, hapus rujukan "(Lampiran G.2, I.3)" di butir (2). Ganti dengan "; 86% Sn+Pb dijual, residu ke pihak berizin" pada butir yang sama. Selisihnya sekitar +5 kata, jadi perlu satu potongan kecil lain di §3.3. Keputusan potongan ada di tim.

---

## 4. Sudah diperiksa, kokoh

- **Jadwal L.1 konsisten dengan K.6:** G0a bulan 6, G0 bulan 18, G1 bulan 26, G2 bulan 38. UKL-UPL memajukan G0 ke bulan 9. Masa naik produksi (L1 beroperasi bulan 23–30, ~7 bulan) cocok dengan teks.
- **Faktor diskonto:** 1/1,12^1,5 = 0,844; 1/1,12^0,75 = 0,918; 1/1,12^0,5 = 0,945. Ketiganya benar.
- **Logika G0a:** biaya AMDAL hanya dikeluarkan sesudah data murah terkumpul. Ini jawaban yang benar untuk peluang L0 38% pada 4,4 t.
- **SLO dan Pertek:** urutannya Pertek sebelum konstruksi, lalu SLO sebelum operasi (K.1, K.6). Istilahnya sesuai PP 22/2021 Pasal 1 angka 93–94 (diverifikasi di ronde 2).
- **Status produk di naskah isi** (hlm. 3) dan K.1 sudah bersyarat dan dikaitkan dengan langkah 0c.
- **Operasi S2:** dua operator, larangan kerja sendirian, dan alarm jarak jauh untuk pemanasan. Skenario kru bersama diberi label ilegal. Batas PP 35/2021 dikutip dengan benar.
- **Emisi E.1:** 72.759 kWh × 0,87 = 63,3 t; ÷ 30,6 t Sn = 2,07. EF bersumber [28]. Klaim emisi Sn primer terhindar tetap dibuang dengan alasan yang benar.
- **Arsin dan stibin:** ada di register, hlm. 4, K.5, dan gerbang assay. Tetap kokoh.
- **Neraca Pb L2:** 3.003 = 2.814 + 189 kg/bulan (93,7%). Cocok.
- **Biaya *dross* B3:** 1.186 × 12 × 4.900 ÷ 18.275 = US$3.816/th. Cocok dengan F (hlm. 16).
- **Biaya listrik 0,3% nilai Sn:** 4.438 ÷ ~1,59 juta. Benar pada basis Sn umpan.

---

## 5. Tidak diperiksa

- Status berlaku Permen LHK 4/2021 sesudah PP 28/2025, dan revisi daftar wajib AMDAL 2025–2026.
- Ketentuan uji coba pemanfaatan dan pengiriman contoh limbah B3 untuk penelitian (Permen LHK 6/2021). Dasar K5-04 adalah DUGAAN.
- Biaya pasar dokumen AMDAL dan adendum. Rentang di K5-01 adalah perkiraan profesi.
- Jenis dokumen lingkungan REMIND saat ini.
- Lampiran IX PP 22/2021 (kode limbah *dross*), Kepmen LH 13/1995, dan baku mutu ambien Pb.
- Lampiran A–D, G–I, kecuali angka yang dipakai di atas.
- Batas 1.490 kata naskah isi tidak dihitung ulang. Angka 1.487 diambil dari arahan.

---

## 6. Skor

| Kriteria | Ronde 1 | Ronde 2 | Ronde 5 | Alasan |
|---|---|---|---|---|
| Keberlanjutan dan kesesuaian tema (10%) | 50 | 64 | **66** | Label sirkularitas kini jujur. EF bersumber. Batas sistem jelas di E.1. Nilai tertahan karena kesimpulan kehilangan kalimat sirkularitas, abstrak dan kata kunci tetap bisu, dan hlm. 4 tidak menyebut "listrik tambahan". |
| Kelayakan dan implementasi, sisi perizinan dan K3 (15%) | 58 | 62 | **74** | AMDAL jadi jalur dasar, G0a melindungi biaya, SLO benar, Pertek B3 dan air limbah masuk, dan kerja sendirian dilarang. Nilai tertahan karena biaya AMDAL belum dimodelkan, jalur UKL-UPL untuk L1 tidak berdasar, sitasi harga *dross* tidak cocok, dan sisa K3 lama (SO2, pemantauan Pb, pengesahan alat) belum disentuh. |

---

## 7. Tiga pertanyaan paling mematikan

1. Biaya AMDAL belum ada di model Anda. Bila biayanya US$30–50 ribu, berapa NPV L1 pada 4,4 t dilihat dari bulan 0? Dan berapa ambang *payable* paduan di G0a?
2. L1 melebur solder ber-Pb 40% dan menjual paduan ber-Pb. Atas dasar apa L1 bukan "peleburan timah hitam"? Bila L1 lolos lewat UKL-UPL, berapa bulan L2 tertunda oleh AMDAL-nya sendiri?
3. Pustaka [13] berjudul "solder dross", tetapi halamannya hanya memuat harga solder. Dari mana angka US$2,5/kg untuk *dross*, padahal angka itu menopang sekitar 18% ΔEBITDA L1?
