# Rencana Perbaikan EA Case 02

> **Untuk agen pelaksana:** kerjakan tugas demi tugas. Setiap langkah memakai kotak centang (`- [ ]`). Baca `audit/DAFTAR_TEMUAN.md` lebih dulu; rencana ini berargumen dari daftar itu dan tidak mengulang isinya.

**Tujuan:** menutup semua 36 butir temuan audit pada Extended Abstract Case 02 sebelum pengumpulan 13 Desember 2026.

**Cara kerja:** model diperbaiki lebih dulu, tesis diputuskan tim dari angka baru, lalu naskah ditulis ulang dengan angka yang ditarik otomatis dari model. Dua gerbang menghentikan agen sampai tim memutuskan.

**Berkas yang disentuh:** `model/case02_model.py`, `model/gambar.py`, `paper/script/content.py`, `paper/script/build.py`, `EA/lampiran/Lampiran_K_K3_lingkungan.md`, `EA/lampiran/Lampiran_L_peta_jalan.md`.

**Sumber kebenaran temuan:** `audit/DAFTAR_TEMUAN.md` dan tujuh laporan di `audit/`.

---

## 1. Skema agen

| Peran | Model | Effort | Dipakai untuk |
|---|---|---|---|
| Orkestrator | Fable 5.2 (sesi utama) | bawaan sesi | Membagi tugas, menjaga kontrak antartugas, menggabungkan hasil, menjalankan gerbang, memeriksa bukti selesai |
| Pekerja berat | Opus 5.5 | high | Perubahan model yang menyentuh tesis, pencarian sumber primer, penulisan ulang pendahuluan dan abstrak |
| Pekerja sedang | Sonnet 5.5 | medium | Perubahan model yang terdefinisi jelas, penulisan ulang bagian naskah, lampiran, gambar |
| Pekerja ringan | Haiku 5.5 | high | Metadata pustaka, ejaan, singkatan, pemeriksaan mekanis |

Aturan yang berlaku untuk semua tugas:

1. **Satu penulis per berkas.** `case02_model.py` dan `content.py` masing-masing satu berkas. Tugas yang menulis berkas yang sama dijalankan berurutan. Tugas pada berkas berbeda boleh sejajar.
2. **Pemeriksa bukan penulis.** Hasil Opus diperiksa Sonnet atau orkestrator; hasil Sonnet diperiksa Opus atau orkestrator.
3. **Tidak ada angka diketik tangan di naskah** setelah tugas E0.2 selesai.
4. **Setiap perubahan model menambah satu `assert` di `cek()`** yang gagal bila logikanya rusak.
5. **Sumber yang tidak bisa dibuka tidak boleh dikutip sebagai fakta.** Tulis "asumsi, belum terverifikasi ke sumber primer".
6. **Agen tidak memutuskan tesis.** Itu keputusan tim di Gerbang 1.

## 2. Jadwal

| Tanggal | Fase | Keluaran |
|---|---|---|
| 7 Des | Fase 0: pengaman | Git, `angka.json`, template resmi terbuka, pertanyaan tim terkirim |
| 7 sampai 8 Des | Fase 1: sitasi dan klaim | A1, A2, B2, B17, C1 tertutup |
| 8 sampai 9 Des | Fase 2: model | Model baru, `output_case02.md` baru, gambar baru |
| 9 Des malam | **Gerbang 1** | Tim memutuskan tesis |
| 10 sampai 11 Des | Fase 3: naskah | `content.py` ditulis ulang |
| 11 sampai 12 Des | Fase 4: lampiran dan format | Lampiran bersih, format cocok dengan template |
| 12 Des | Fase 5: audit putaran kedua | Laporan di `audit/putaran2/` |
| 12 Des malam | **Gerbang 2** | Tim menyetujui PDF |
| 13 Des | Cadangan | Kumpulkan sebelum pukul 18.00 WIB, bukan 23.59 |

## 3. Yang hanya bisa dilakukan tim (mulai 7 Des pagi)

- [ ] Tanya narahubung: cara panitia menghitung kata (apakah tanda hubung dan garis miring memisah kata), dan apakah teks tabel dan caption di bawah 12 pt dihukum.
- [ ] Bila ada jalur ke REMIND: tanya *payable* solder kasar yang mereka terima sekarang dan tonase board TV per bulan. Jawabannya masuk sebagai data, menggantikan asumsi p0 dan skala.
- [ ] Bila agen gagal membuka template resmi di E0.3: unduh sebagai DOCX ke `EA/template/`.

Rencana tidak menunggu jawaban ini. Bila jawaban datang sebelum Gerbang 1, orkestrator memasukkannya ke model dan menjalankan ulang.

---

## 4. Fase 0: pengaman

### E0.1 Git dan salinan aman (Haiku)

- [ ] Jalankan `git init` di akar project, tambah `.gitignore` untuk `__pycache__/` dan berkas sementara Word (`~$*`), lalu commit keadaan sekarang dengan pesan `chore: snapshot sebelum perbaikan audit`.
- [ ] Jalankan `python model/case02_model.py` dan `python paper/script/build.py --cepat`. Keduanya harus selesai tanpa galat sebelum ada yang diubah.

### E0.2 Angka naskah ditarik dari model (Sonnet). Menutup C14.

**Berkas:** `model/case02_model.py`, `paper/script/content.py`, `paper/script/build.py`.

**Antarmuka yang dihasilkan:**
- `angka() -> dict[str, float]` di `case02_model.py`: semua angka kunci yang muncul di naskah, dengan kunci huruf kecil bergaris bawah, misalnya `npv_l2`, `irr_l2`, `rec_sn_l2`, `ambang_p0_l2`, `silang_l1_l2`, `ambang_ag`.
- `laporan()` menulis `model/angka.json` selain `output_case02.md`.
- Di `content.py`: penanda `{{kunci|format}}`, misalnya `{{npv_l2|juta2}}`. Format yang tersedia: `juta2` (US$ juta, dua desimal), `rb0`, `pct0`, `pct1`, `n0`, `n1`, `n2`.
- `build.py` mengganti penanda dari `angka.json` dan gagal bila ada penanda tanpa kunci.

- [ ] Tulis uji di `cek()`: setiap nilai `angka()` berhingga dan bukan `None`.
- [ ] Tambah cek di `build.py`: setelah penggantian, tidak ada `{{` tersisa di naskah.
- [ ] Ganti setiap angka hasil model di `content.py` dengan penanda. Angka brief dan angka dari pustaka tetap diketik.
- [ ] Bangun ulang. PDF harus memuat angka yang sama dengan sebelum perubahan (bandingkan teks halaman 1 sampai 4).
- [ ] Commit.

### E0.3 Buka template resmi (Sonnet). Bagian pertama B13.

- [ ] Buka Google Docs id `1Wh-XbZdLHNiEgNTMJ8P8P17fG7HdU0rSHDz9IW5YjpQ` (tautan di `TM 1_ECC.pptx` slide 13). Simpan salinan DOCX ke `EA/template/template_resmi.docx`.
- [ ] Tulis `audit/banding_template.md`: tabel beda antara template dan `build.py` untuk judul, identitas, abstrak, kolom, ukuran font tabel dan caption, daftar pustaka, penomoran lampiran, dan sembilan butir sistematika Guidebook.

---

## 5. Fase 1: sitasi dan klaim yang salah

Fase ini dikerjakan lebih dulu karena A1 dan A2 bisa dibaca sebagai pemalsuan referensi.

| Tugas | Butir | Model | Yang dikerjakan | Bukti selesai |
|---|---|---|---|---|
| E1.1 | A1 | Opus | Cari sumber primer elektrorefining Sn dengan elektrolit sulfat. Kandidat: GB 50919-2013 pasal 3.6; Kim, Kim, dan Pandey 2014. Tulis ulang kalimat mekanisme S3 sesuai isi sumber. Bila tidak ada sumber yang menulis PbSO₄ secara harfiah, kalimat hanya memuat yang didukung sumber. Entri Yang dkk. 2025 dihapus atau dipakai hanya untuk klaim yang memang ada di dalamnya. | `audit/cek_sitasi_putaran2.md` memuat kutipan halaman yang mendukung tiap klaim S3 |
| E1.2 | A2 | Sonnet | Hapus "mendekati ideal". Kalimat pengganti: Sn dan Pb saling larut penuh dalam satu fasa cair, dengan koefisien aktivitas dari model MIVM. | Kata "ideal" tidak muncul di `content.py` kecuali dalam "tidak ideal" |
| E1.3 | B2 | Sonnet | Betulkan batas pengotor sebelum distilasi: Ni, Fe, Zn, Al paling banyak 0,1%; Cu 1 sampai 5.000 ppm menurut paten. Cocokkan dengan Cu sisa di Tabel 1. | Tabel 1 tidak melanggar batas yang ditulis naskah |
| E1.4 | B17 | Sonnet | Sitir USBM RI 8169 untuk angka Ag 0,02% dan sebut batasnya: satu lot solder bak *wave soldering*, bukan solder board TV. Hapus klaim "Ag sebagian besar di komponen" atau cari sumber yang mendukung. | Entri `usbm8169` ada di `PUSTAKA` dan disitir |
| E1.5 | C1 | Haiku | Lengkapi metadata `lme`, `us938`, `us709`, `yang2025`, `cn827`: semua penulis atau penemu, tanggal akses, judul persis. | `audit/cek_sitasi_putaran2.md`: lima entri berstatus lengkap |

E1.1 berjalan sejajar dengan Fase 2 karena tidak menyentuh model. E1.2 sampai E1.5 menulis `content.py` berurutan.

---

## 6. Fase 2: model

Semua tugas menulis `model/case02_model.py`, jadi dikerjakan berurutan menurut tabel. Setiap tugas: tulis `assert` di `cek()`, jalankan dan lihat gagal, ubah model, jalankan dan lihat lolos, commit.

Nama parameter dan fungsi di bawah adalah kontrak. Dashboard prototype memakai nama yang sama.

### E2.1 Payable per level bebas dan potongan Pb (Opus). Menutup A3.

**Perubahan:**
- Pindahkan *payable* dari `LEVEL` ke `ASUMSI`: `pay_sn_L1` 0,85; `pay_sn_L2` 0,93; `pay_sn_L3` 0,98; `pay_pb_L1` 0,60; `pay_pb_L2` 0,70; `pay_pb_L3` 0,70. Status sumber: "asumsi tim, tanpa kuotasi pembeli".
- Tambah `k_pb_crude` (poin *payable* Sn yang dipotong per 1% Pb di atas 1% pada *crude tin*). Nilai dasar dan rentang ditetapkan Opus dari sumber yang bisa dibuka; bila tidak ada, nilai dasar 0 dengan rentang yang dinyatakan sebagai asumsi.
- `SEBARAN`: tiga `pay_sn_L*` diacak bebas. `d_pay` dihapus dari `SEBARAN` dan dipertahankan hanya di `TORNADO`.
- Fungsi baru `selisih_payable_impas(p, s) -> float`: selisih `pay_sn_L2 - pay_sn_L1` terkecil yang membuat NPV L2 sama dengan NPV L1 pada skala `s`.

**Uji di `cek()`:**
- `tea(base(), "L2", 7.5)["npv"]` tidak berubah lebih dari US$1 terhadap nilai sebelum tugas ini bila `k_pb_crude` nol.
- Pada `p` dengan `pay_sn_L2 = pay_sn_L1 + selisih_payable_impas(p, 7.5)`, selisih NPV L2 dan L1 di bawah US$100.

**Laporan:** tabel baru di `output_case02.md`: peluang tiap level terbaik dengan *payable* bebas, dan nilai `selisih_payable_impas` pada 2,5; 7,5; dan 30 t.

### E2.2 Sebaran p0 dan peluang L0 (Sonnet). Menutup A5.

- `SEBARAN["p0"]` menjadi `(0.40, 0.55, 0.90)`.
- `angka()` memuat `p_l0_7_5` (peluang tidak ada level yang layak).
- Uji: `monte_carlo(7.5, n=2000)[1]["L0"]` di atas nol.

### E2.3 CAPEX dan tenaga kerja berskala (Opus). Menutup A4.

- Parameter baru: `skala_ref` 7,5 t/bulan; `eksp_skala` 0,6.
- CAPEX tahap kettle (L1) dan tahap S3 diskalakan dengan `(s / skala_ref) ** eksp_skala` untuk `s` di atas `skala_ref`. Tahap S2 tetap sampai kapasitas tungku jenuh (sekitar 236 t solder/bulan), lalu bertambah per unit tungku.
- Jumlah operator menjadi fungsi tangga terhadap skala; aturannya ditulis di tabel asumsi.
- `silang_skala` dilaporkan sebagai rentang: `eksp_skala = 0` (model lama) sampai `eksp_skala = 0,6`.
- `angka()` memuat `silang_l2_l3_bawah`, `silang_l2_l3_atas`, dan `level_terbaik_175t` (level pada 175 t e-waste/bulan yang dicatat Lampiran J, dikonversi ke t solder dengan *yield* brief).
- Uji: pada `s = skala_ref`, CAPEX tiap level sama dengan nilai lama; `silang_l2_l3_atas > silang_l2_l3_bawah`.

### E2.4 Titik desain S2 (Opus). Menutup B1, C7, sebagian B10.

- Titik desain S2 menjadi titik Metallo: 982 °C dan 1,2 Pa. `s2_p` 1,2.
- `s2_dt_industri` dikalibrasi ulang ke titik Metallo. Koreksi paten Tiongkok (255 K, paduan ber-Sb) menjadi batas atas `SEBARAN`, bukan nilai dasar.
- Energi S2 dan perilaku Ag dihitung ulang pada suhu baru.
- Pembanding *yield* diganti dengan angka pada suhu yang sesuai (97,6 sampai 98,3% pada 1.200 °C dari sumber yang sama).
- Bila tekanan rancangan tidak cocok dengan tungku yang dihargai (10 sampai 30 Pa menurut penjual), laporkan suhu yang diperlukan pada 10 Pa sebagai skenario.
- Kata "divalidasi" untuk MIVM diganti: model mereproduksi parameter sumbernya dan meleset 40 sampai 175 K dari eksperimen Gao; titik Metallo adalah pembanding independen.
- Uji: `mivm` pada 982 °C dan 1,2 Pa memberi Pb di *crude* dalam rentang 0,3 sampai 1,5%.

### E2.5 Kehilangan Sn di S1 (Opus). Menutup B3.

- Parameter baru `s1_lelehan_terbawa`: fraksi massa dross yang berupa lelehan Sn-Pb terperangkap. Rentang dari literatur *drossing* yang bisa dibuka; masuk `SEBARAN`.
- `s1_cu_ke_cu6sn5` menjadi 0,966 (CALPHAD tim).
- Sn yang terkunci di FeSn₂ dan Ni₃Sn₄ dihitung dari Fe dan Ni umpan (brief) dengan stoikiometri.
- Kalimat "hingga 12%" diselaraskan dengan batas stoikiometri 16,4%.
- Uji: neraca tetap menutup per unsur; `recovery(nb)["L2"][0]` lebih kecil dari nilai sebelum tugas ini.

### E2.6 Tugas model yang terdefinisi jelas (Sonnet, berurutan)

| Tugas | Butir | Perubahan | Uji |
|---|---|---|---|
| E2.6a | B6 | Fungsi `inkremental(p, s) -> dict`: NPV L1 terhadap L0, L2 terhadap L1, L3 terhadap L2. Masuk `angka()`. | Jumlah ketiganya sama dengan NPV L3 |
| E2.6b | B7 | `emisi()` diganti `intensitas(p, nb, lv) -> dict` dengan `kwh_per_t_sn`, `tco2_per_t_sn`, dan `selisih_tco2_vs_l0`. Faktor Sn primer diperbarui ke angka yang berlaku (pemeriksa sitasi menyebut sekitar 48 t; verifikasi ke sumber). Klaim "terhindar" hanya terhadap L0. | `selisih_tco2_vs_l0` untuk L0 nol |
| E2.6c | B8 | Skenario tanpa kredit dross: `pay_dross_sn = 0`. `angka()` memuat `npv_l2_tanpa_dross`. | Nilainya lebih kecil dari `npv_l2` |
| E2.6d | B10 | `SEBARAN["m_capex"]` batas atas 2,0. `angka()` memuat `pengali_capex_impas_l2_l1`. | Titik impas ada di dalam rentang uji |
| E2.6e | B11 | Parameter `ramp_tahun1` (fraksi produksi tahun pertama; L2 penuh mulai bulan ke-9). Arus kas tahun 1 dikalikan faktor ini. | NPV L2 turun terhadap `ramp_tahun1 = 1` |
| E2.6f | B16 | Skenario umpan bergeser ke bebas timbal: Pb turun, Ag naik, linear selama umur proyek. `angka()` memuat `npv_l2_umpan_geser` dan `npv_l3_umpan_geser`. | Kedua nilai berhingga |
| E2.6g | C2 | EVPPI Ag dilaporkan untuk dua batas atas sebaran (0,15% dan 0,05%). Kata "tertinggi" hanya dipakai bila bertahan di keduanya. | Kedua nilai ada di `output_case02.md` |
| E2.6h | C3 | Laporkan median Monte Carlo L2 di samping angka dasar. Tambah korelasi `harga_sn` dan `harga_pb` bila ada sumber; bila tidak, nyatakan kebebasan sebagai batasan. | `angka()` memuat `npv_l2_median` |
| E2.6i | C5 | Listrik per ton memuat *start-up*. `angka()` memuat `listrik_per_t_l2`. Kalimat pembanding 906 kWh/t ditulis "di atas rentang paten 792 sampai 850". | Nilai sama dengan `tea()` |
| E2.6j | C8 | `angka()` membedakan `kadar_katoda_target` (99,9, target) dari hasil neraca. | Kunci ada |
| E2.6k | C4 | `angka()` memuat `sn_basis_snpb` (52%) dan `sn_basis_bebas_al` (48,1%). | Keduanya ada |

### E2.7 Gambar (Sonnet). Menutup C6, C10.

- [ ] Jalankan ulang `model/gambar.py` dengan model baru.
- [ ] Teks dalam Gambar 1, 2, 4, 5 paling kecil 8 pt pada ukuran cetak. Label Gambar 5 tidak tertimpa garis.
- [ ] Gambar 4 diberi panel Sobol sungguhan, atau rujukan "Sobol 0,86" dipindah ke tabel.
- [ ] Peta keputusan memuat rentang titik silang dari E2.3 dan garis `selisih_payable_impas` dari E2.1.

### E2.8 Jalankan semuanya (orkestrator)

- [ ] `python model/case02_model.py` selesai, `cek()` lolos.
- [ ] `git diff model/angka.json` dibaca: setiap angka yang berubah punya tugas yang menjelaskannya.

---

## 7. Gerbang 1: tim memutuskan tesis

Orkestrator berhenti dan menyajikan satu tabel:

| Ukuran | Nilai lama | Nilai baru |
|---|---|---|
| NPV L1, L2, L3 pada 7,5 t | | |
| NPV inkremental L1→L2 dan L2→L3 | | |
| Peluang L2 terbaik, *payable* bebas | 81% (*payable* digeser bersama) | |
| Peluang L0 | 1% | |
| Selisih *payable* impas L2 terhadap L1 | 2,44 poin (hitung tangan) | |
| Rentang titik silang L2→L3 | 17,6 t | |
| Level terbaik pada tonase REMIND yang tercatat | | |
| *Recovery* Sn L2 | 87% | |

Pilihan tesis:

- **Tesis A, "L2 optimum bersyarat":** dipakai bila peluang L2 terbaik minimal 60% dan peluang L0 paling banyak 15%.
- **Tesis B, "aturan keputusan":** dipakai selain itu. Bentuk kalimatnya: jual solder kasar bila p0 minimal X%; bangun L1 bila skala di bawah Y t; naik ke L2 hanya bila kuotasi pembeli memberi selisih *payable* minimal Z poin; L3 hanya di atas rentang W t atau bila Ag melewati ambang.

Saran orkestrator: tulis naskah dengan kerangka Tesis B pada kedua kasus, dengan L2 sebagai hasil aturan pada kondisi brief. Kerangka ini menjawab A3, A4, A5 sekaligus dan menjadi pernyataan kebaruan (B14).

Agen tidak melanjutkan ke Fase 3 sebelum tim memilih.

---

## 8. Fase 3: tulis ulang naskah

Semua tugas menulis `paper/script/content.py`, jadi berurutan. Anggaran kata dijaga `build.py`.

### E3.0 Anggaran kata (orkestrator)

`build.py` menghitung kata dengan cara paling ketat: tanda hubung dan garis miring memisah kata. Batas build 1.470. Sasaran per bagian:

| Bagian | Kata |
|---|---|
| Judul, identitas, kata kunci | 60 |
| Abstrak | 200 |
| Pendahuluan | 260 |
| Metode | 220 |
| Hasil dan pembahasan (termasuk tabel dan caption) | 560 |
| Kesimpulan | 130 |
| **Jumlah** | **1.430** |

Bila tim mendapat jawaban narahubung bahwa cara hitungnya longgar, batas build tidak dinaikkan.

### E3.1 sampai E3.6

| Tugas | Butir | Model | Yang dikerjakan |
|---|---|---|---|
| E3.1 | B14, B13 (judul) | Opus | Judul baru yang cocok dengan isi dan tesis terpilih, huruf kapital menurut kaidah bahasa Indonesia (kata tugas huruf kecil). `JUDUL_FILE` sama kata per kata dengan judul halaman 1. Abstrak dan kata kunci menyebut keberlanjutan. Satu kalimat kebaruan: ambang jangan-bangun, peta keputusan skala terhadap p0, nilai informasi, *drossing* 250 °C dari CALPHAD. |
| E3.2 | B4, C4 | Opus | Dua paragraf pendahuluan: mekanisme flux memakai semua unsur di data brief (Fe +41,2%, Ca +10,9%, Cu −6,4%, Ni −16,8%; Sn/Pb V1 0,79 ke Y2 1,10). Klaim Al menjadi dugaan yang diuji assay. Kalimat prinsip pemisahan dibetulkan: potensial standar Sn dan Pb hanya berbeda sekitar 10 mV, jadi pemisahan elektrokimia bersandar pada kelarutan PbSO₄, bukan pada selisih potensial. |
| E3.3 | B5, B6, B15, C5, C6, C8 | Sonnet | Tabel 2 ditambah tiga baris: biaya per kg Sn, OPEX tetap dan variabel, titik impas skala dan harga. Satu kalimat pembeli. NPV inkremental antarlevel dan kata "optimum" menggantikan "layak sampai L2". L3 ditulis sebagai timah setara spesifikasi LME untuk pembeli domestik, bukan untuk bursa. Temuan baru dari E1.5: dokumen LME yang disitir (`lme`, "Special Contract Rules for Tin", BS EN 610:1996) hanya memuat grade 99,85%, jadi kalimat "katode ≥99,9% sesuai BS EN 610" diganti: spesifikasi LME 99,85%, sedangkan 99,9% adalah target rancangan. Tabel pembanding rute tiga baris (B14). |
| E3.4 | B7, B8, B9, B16 | Sonnet | Klaim emisi diganti intensitas energi per ton Sn dan satu indikator sirkularitas. Istilah izin dibetulkan (TPS LB3 dihapus PP 22/2021; sebut SLO dan perubahan Persetujuan Lingkungan). Baku mutu emisi tidak lagi disandarkan pada Permen LH 4/2014; bila acuan yang berlaku tidak ditemukan, tulis sebagai hal yang ditetapkan dalam Persetujuan Lingkungan. Dross S1 diberi satu status di seluruh naskah. Kalimat "tanpa fume Pb terbuka" dilunakkan. Satu kalimat umpan warisan. |
| E3.5 | Tesis, B11 | Opus | Hasil, pembahasan, dan kesimpulan ditulis menurut tesis Gerbang 1. Kesimpulan menjawab tiap rumusan masalah dengan angka dan memuat satu butir keberlanjutan. Aturan gerbang G0 sampai G2 memakai ambang yang benar. |
| E3.6 | C9, C11, C12, C13 | Haiku, diperiksa Sonnet | Setiap singkatan dipanjangkan pada kemunculan pertama; *payable* didefinisikan; p₀ bersubskrip. Kata baku KBBI VI: "katode", "anode", "isap". Istilah asing diperlakukan satu cara (miring). Tabel 1 dan semua lampiran dirujuk di isi. Tiap paragraf hasil dibuka satu kalimat narasi sebelum angka. |

Setelah tiap tugas: `python paper/script/build.py --cepat` lolos, lalu commit.

---

## 9. Fase 4: lampiran dan format

| Tugas | Butir | Model | Yang dikerjakan | Bukti selesai |
|---|---|---|---|---|
| E4.1 | B12 | Sonnet | Pembangkit lampiran di `case02_model.py` tidak lagi menulis catatan kerja ("cuplikan pencarian", "belum dicek", "laporan lama", "mesin TEA"). Penggantinya: "asumsi, belum terverifikasi ke sumber primer". Atribusi yang salah dibetulkan (jurnal sumber 600 kWh/t, "desain Mysteel 96%", rentang Kong 2012). | `build.py` gagal bila frasa terlarang muncul di lampiran |
| E4.2 | B12 | Sonnet | Sekitar 24 sumber di lampiran masuk `PUSTAKA`. Aturan build "setiap entri disitasi" diperluas ke lampiran. | Cek build lolos |
| E4.3 | B8, B9, B11 | Sonnet | Lampiran K: baris register untuk arsin dan stibin, paparan saat pengumpanan, pengeluaran, dan pembersihan kondensor; acuan regulasi dibetulkan. Lampiran L: tungku dipesan setelah G1, kettle setelah G0, masa naik produksi tertulis. Gambar 5 mengikuti. | Urutan di Lampiran L tidak melanggar gerbangnya sendiri |
| E4.4 | B13, C12 | Sonnet | `build.py` disesuaikan dengan `audit/banding_template.md`. Template menetapkan: nama penulis dan afiliasi 10 pt (nama tebal), caption gambar 9 pt (label tebal, judul miring), sitasi gabungan "[1, 2]", serta gaya daftar pustaka dan indentasi paragraf menurut `audit/banding_template.md`. Template diam soal isi dan caption tabel, subjudul, dan cara hitung kata: untuk itu pakai 12 pt kecuali tim mendapat jawaban lain dari narahubung (tabel 5 kolom tidak muat di 12 pt, jadi pertanyaan ini mendesak). Cek kata di `build.py` diperketat: hitungan dengan tanda hubung dan garis miring sebagai pemisah juga harus di bawah 1.500. Sembilan butir sistematika Guidebook tampak. | Halaman 1 naskah dan template dibandingkan berdampingan di `audit/banding_template.md` |
| E4.5 | B13 | Haiku | Nama berkas keluaran memakai judul yang sama kata per kata dengan halaman 1. Cek build ditambah: `JUDUL_FILE` sama dengan `JUDUL` setelah karakter terlarang nama berkas dibuang. | Cek build lolos |

---

## 10. Fase 5: audit putaran kedua

- [ ] Orkestrator menjalankan ulang tujuh pemeriksaan (lima juri, cek angka, cek sitasi) dengan agen baru yang tidak ikut menulis. Juri memakai Opus; cek angka dan cek sitasi memakai Sonnet. Keluaran ke `audit/putaran2/`.
- [ ] Setiap juri diberi `audit/DAFTAR_TEMUAN.md` dan diminta dua hal: status tiap butir (tertutup, sebagian, terbuka) dan temuan baru.
- [ ] Orkestrator menulis `audit/putaran2/RINGKASAN.md`: tabel 36 butir dengan status, ditambah temuan baru yang diurutkan menurut risiko.
- [ ] Butir yang masih terbuka dan temuan baru tingkat A atau B diperbaiki pada hari yang sama. Temuan baru tingkat C dicatat untuk Full Paper.

## 11. Gerbang 2: tim menyetujui PDF

Orkestrator menyerahkan PDF, `audit/putaran2/RINGKASAN.md`, dan daftar periksa pengumpulan:

- [ ] Halaman isi paling banyak 4, jumlah kata di bawah 1.500 dengan cara hitung paling ketat.
- [ ] Judul berkas sama dengan judul halaman 1.
- [ ] Setiap sitasi punya entri, setiap entri disitasi, tidak ada sumber yang tidak bisa dibuka dikutip sebagai fakta.
- [ ] Lembar Pernyataan Orisinalitas disiapkan terpisah.
- [ ] Tim membaca empat halaman isi dari awal sampai akhir.

Pengumpulan dilakukan tim, bukan agen.

---

## 12. Cakupan 36 butir

| Butir | Tugas | Butir | Tugas | Butir | Tugas |
|---|---|---|---|---|---|
| A1 | E1.1 | B8 | E2.6c, E3.4, E4.3 | C3 | E2.6h |
| A2 | E1.2 | B9 | E3.4, E4.3 | C4 | E2.6k, E3.2 |
| A3 | E2.1, E3.5 | B10 | E2.4, E2.6d | C5 | E2.6i, E3.3 |
| A4 | E2.3, E3.5 | B11 | E2.6e, E3.5, E4.3 | C6 | E2.7, E3.3 |
| A5 | E2.2, E3.5 | B12 | E4.1, E4.2 | C7 | E2.4 |
| B1 | E2.4 | B13 | E0.3, E3.1, E4.4, E4.5 | C8 | E2.6j, E3.3 |
| B2 | E1.3 | B14 | E3.1, E3.3 | C9 | E3.6 |
| B3 | E2.5 | B15 | E3.3 | C10 | E2.7 |
| B4 | E3.2 | B16 | E2.6f, E3.4 | C11 | E3.6 |
| B5 | E3.3 | B17 | E1.4 | C12 | E3.6, E4.4 |
| B6 | E2.6a, E3.3 | C1 | E1.5 | C13 | E3.6 |
| B7 | E2.6b, E3.4 | C2 | E2.6g | C14 | E0.2 |

## 13. Risiko rencana

| Risiko | Tanda | Tindakan |
|---|---|---|
| Sumber primer A1 tidak ditemukan | E1.1 belum selesai 8 Des malam | Kalimat mekanisme S3 dipersempit ke yang didukung GB 50919-2013; klaim kadar Pb katode ditulis sebagai target yang diuji pada tahap pilot |
| Model baru membuat tidak ada level yang layak pada kondisi brief | Peluang L0 di atas 50% di Gerbang 1 | Tesis B dengan L0 sebagai hasil yang sah; nilai naskah pindah ke aturan keputusan dan nilai informasi |
| Naskah melewati anggaran kata setelah B5 dan B14 ditambah | Build gagal di cek kata | Potong dari Metode lebih dulu, lalu pindahkan rincian ke lampiran |
| Word atau docx2pdf gagal pada 13 Des | Build gagal di konversi | PDF dari build 12 Des malam adalah berkas yang dikumpulkan; 13 Des hanya untuk cadangan |
