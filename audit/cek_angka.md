# Audit angka Extended Abstract Case 02

Tanggal audit: 6 Des 2026. Auditor tidak mengubah file apa pun selain file ini.
Status file ini: langkah 1-7 selesai; lihat bagian 9 untuk yang belum/tidak bisa diperiksa.

Singkatan lokasi: `c.py:N` = `paper/script/content.py` baris N. `out §x` = `model/output_case02.md` bagian x.

## 1. Langkah 1: jalankan ulang model

- `model/` disalin ke `C:\Users\FAIZIQ~1\AppData\Local\Temp\claude\s\113946563901\scratchpad\cek_angka\`, lalu `python case02_model.py` dijalankan di salinan (39 detik).
- Hasil: `OK: self-check lolos`.
- `output_case02.md` hasil jalan ulang IDENTIK byte demi byte dengan `model/output_case02.md` (sha256 `ddbe5c90...42df54`, `diff` kosong). Keluaran di project TIDAK basi.
- Catatan: stempel waktu `output_case02.md` (3 Des 09:16:59) lebih tua dari `case02_model.py` (09:25:26), tetapi isinya tetap sama dengan hasil jalan ulang, jadi suntingan terakhir skrip tidak mengubah angka.
- `gambar.py` tidak dijalankan ulang (akan menimpa `EA/lampiran/gambar/`); gambar diperiksa dengan melihat PNG yang ada (3 Des 09:37, lebih baru dari model dan output).

## 2. Ringkasan temuan (urut tingkat)

Tidak ada temuan FATAL: semua angka kunci di abstrak dan kesimpulan (98,6% Sn; NPV US$1,53 juta; IRR 83%; payback 1,2 th; recovery 87,7/87,1/84,9%; 17,6 t; Ag 0,085%; 76,5%) cocok dengan keluaran model.

### BESAR

| # | Nilai naskah | Lokasi | Nilai sumber | Masalah |
|---|---|---|---|---|
| B1 | "Cu, Ni, Fe, Zn, dan Al harus ≤0,1% sebelum distilasi" [us938] | c.py:56 | `research_notes/Analisis case ECC MetalFest 2027/case02_rute_pemurnian.md:41`: Ni, Fe, Zn, Al masing-masing ≤0,1%; **Cu 1-5000 ppm** (≤0,5%). `reports/Analisis case ECC MetalFest 2027.md:170` juga hanya menyebut Ni, Fe, Zn, Al | TIDAK COCOK dengan catatan riset (Cu tidak termasuk batas 0,1%). Sekaligus bertentangan di dalam naskah: Tabel 1 "Cu sisa 0,16%" (c.py:80) dan *crude tin* Cu 0,35% (c.py:89) melebihi batas 0,1% yang ditulis naskah sendiri, sementara langkah sulfur tidak dikreditkan di model. Paten asli tidak saya buka |

### SEDANG

| # | Nilai naskah | Lokasi | Nilai sumber / hitung ulang | Masalah |
|---|---|---|---|---|
| S1 | "pada basis logam solder, kadar Sn sebenarnya 52%" | c.py:38 | Sn/(Sn+Pb) = 52,0%. Basis bebas Al = 43,39/(100,01-9,86) = 48,1%. Basis Sn+Pb+Cu = 49,3% | Kalimatnya membahas pembuangan Al; angka 52% hanya benar bila Al, Cu, DAN Zn+Ca+Ni+Fe semua dibuang. TIDAK COCOK dengan basis yang tersirat |
| S2 | Cu "dapat mengunci hingga 12% Sn umpan" | c.py:39 | Tiga angka berbeda untuk hal yang sama: 12% (c.py:39; Lampiran L.2 baris 4), 11,8% = 383 kg (out §3, Lampiran B), 11,4% = 370 kg (c.py:84, Gambar 2a). Sumber 12%: komentar/assert `cek()` (c) = 395 kg = 12,1%, dihitung dengan `s1_cu_sisa=0` dan TERMASUK oksidasi 1% (bukan Cu). Cu6Sn5 saja di model: 350 kg = 10,8% (363 kg = 11,2% bila Cu sisa 0). Batas stoikiometri bila semua Cu umpan jadi Cu6Sn5: 16,4% | "hingga 12%" bukan batas atas dan tidak tercetak di output; tidak konsisten antar bagian |
| S3 | "Biaya listrik ~US$41/t umpan" | c.py:93 | out §4: US$41,0/t (L3, S0-S3) dihitung TANPA energi *start-up* kampanye 21.600 kWh/th. Dengan *start-up*: L3 US$55,7/t; L2 US$51,3/t (hitung ulang: 82.112 atau 75.626 kWh × Rp1.114,74 / 18.275 / 90 t) | Cocok dengan angka output, tetapi kalimat sebelumnya menyebut 906 kWh/t "termasuk start-up". Angka US$41 tidak memuat start-up dan basisnya L3, bukan L2. Klaim "<1% nilai Sn" tetap benar (0,23-0,31%) |
| S4 | "*direct yield* Sn 99,4-99,99% pada 900 °C [pu2018] konsisten dengan recovery S2" | c.py:88 | out §11: 99,41-99,99% @1.173 K; 97,60-97,80% @1.473 K; model 99,25% @1.517 K | Angkanya cocok, tetapi pembanding diambil pada 900 °C sedangkan suhu operasi naskah ~1.244 °C. Pada 1.200 °C data Pu 97,6-97,8%, di bawah 99,25% model |
| S5 | 906 kWh/t "sebanding dengan rentang paten 792-850 kWh/t" | c.py:92-93 | 906 berada 6,6% di atas batas atas 850. Lampiran J menyebut "dalam rentang" karena memakai 792-950 (≤950 = spesifikasi vendor CHMM, bukan paten) | Angka cocok; klaim rentangnya tidak |
| S6 | CAPEX L2 US$320 rb | c.py:103; out §1 | out §1 "Sumber level": tungku US$50 rb FOB × ~2,5 terpasang + L1 = 125 + 120 = **245**, bukan 320 | Selisih US$75 rb hanya dijelaskan di `research_notes/Data nyata pemurnian solder REMIND/capex_opex_peralatan.md:25` (baghouse, utilitas, trafo), tidak di Lampiran A |
| S7 | Jadwal L1 | Lampiran L.1 vs L.3 vs Gambar 5 | L.1: Fase 1 (kettle L1) bulan 3-6, setelah G0. L.3 dan Gambar 5 (`gambar.py:355`): kettle dibangun bulan 0-6, yaitu SEBELUM G0 (bulan 3) lolos. Tungku S2 dipesan bulan 3, sebelum G1 (bulan 6) | Tidak konsisten antara tabel L.1, jadwal L.3, dan Gambar 5 |
| S8 | "indeks Sobol 0,86; Gambar 4c" | c.py:114-115 | 0,86 ada di out §9.3 (cocok). Gambar 4c adalah tornado; tidak ada indeks Sobol di gambar mana pun | Rujukan gambar salah |

### KECIL

| # | Nilai naskah | Lokasi | Nilai sumber | Masalah |
|---|---|---|---|---|
| K1 | 989 °C; ~1.244 °C | c.py:87; Gambar 1 | 1.261,53 K = 988,4 °C; +255 K = 1.243,4 °C. Output membulatkan K dulu lalu mengurangi 273 (bukan 273,15). out §4b menulis "~1.240 °C" | BEDA PEMBULATAN 1 °C |
| K2 | 97,5% Pb ke kondensat | c.py:95; Lampiran K.4 | 2.929,35/3.002,85 = 97,55% → 97,6% | BEDA PEMBULATAN (97,5 hanya muncul bila dihitung dari angka yang sudah dibulatkan) |
| K3 | "Cu sisa 0,16%" untuk L1 | c.py:80 | 0,16% = kelarutan CALPHAD; kadar Cu aktual di paduan S1 = 9,94/5.823,7 = 0,171% (model menghitung Cu sisa pada massa Sn+Pb sebelum dross keluar) | BEDA PEMBULATAN |
| K4 | Lampiran L.2 baris 4: rentang tornado kredit dross "US$0,49 juta" | Lampiran_L:88 | out §10: kredit Sn dross = 0,48; 0,49 adalah baris "geser payable produk" | TIDAK COCOK. Rentang yang ditulis "kredit 20-60%" (Monte Carlo) sedangkan tornado 0-60% |
| K5 | Lampiran L.4: tungku jenuh "~236 t solder/bulan" | Lampiran_L:119 | out §4b: ~235 (234,9) | TIDAK COCOK |
| K6 | Lampiran L.2: "rentang tornado ≤US$0,06 juta" termasuk ΔT industri | Lampiran_L:92-97 | ΔT industri tidak ada di daftar `TORNADO` (out §10) | TIDAK DITEMUKAN (EVPPI 0 cocok) |
| K7 | Lampiran L.2: "Ambang kelayakan 72-76%" | Lampiran_L:86 | 72,5-76,5% | BEDA PEMBULATAN |
| K8 | Catatan Tabel 2: "ΔPendapatan: tambahan pendapatan Sn dan Pb" | c.py:110 | L2: 530 = Sn 414 + Pb 44 + kredit dross 72; L3 juga memuat kredit Ag 20 | Keterangan tidak lengkap |
| K9 | "L3 pada 97% di 30 t (Gambar 4a-b)" | c.py:122 | out §9.2: 97% (10.000 iterasi). Gambar 4a di luar 7,5 t memakai 2.000 iterasi (`gambar.py:286`): 96,3%. Gambar 4b hanya 7,5 t | Angka teks cocok ke output; gambar yang dirujuk memakai sampel lain |
| K10 | Abstrak "Sn menyumbang 96% nilai logamnya" | c.py:18-19 | Hitung ulang 96,1% (Sn+Pb). Brief: "sekitar 95% nilai gabungan timah dan timbal". Bila Cu (US$12.035/t) ikut dihitung: 93,3% | Tidak dikutip seperti brief; "nilai logamnya" tidak menyebut basis Sn+Pb (isi c.py:35 menyebutnya) |
| K11 | Abstrak "di atas 17,6 t", "melebihi 0,085%", "di atas 76,5%" vs kesimpulan "≥" | c.py:24-25 vs 135-136 | Titik impas: 17,56 t; 0,0848%; 76,498% | Tanda > dan ≥ tidak seragam |
| K12 | "L2 *crude tin* ~99%" | c.py:48 | 98,61% | BEDA PEMBULATAN (98,6 dibulatkan ke 99) |
| K13 | "sisanya (skim, dross, slime)" untuk Pb | c.py:96 | Pada L2 (rekomendasi) 29 kg Pb tinggal di *crude tin*, bukan slime; slime hanya ada di L3 | Konsistensi level |
| K14 | Gambar 2a baris L2: 87,1 + 11,4 + 1,6 = 100,1 | kinerja_level.png | 87,07 + 11,36 + 1,56 = 100,0 | Pembulatan tampilan |
| K15 | Komentar `gambar.py:192` "Gambar 3 naskah" untuk kinerja_level | gambar.py | Di naskah itu Gambar 2 | Hanya komentar kode |
| K16 | "L3 katoda ≥99,9% Sn sesuai BS EN 610" | c.py:48 | Catatan Tabel 1 dan brief: LME Sn ≥99,85% | Dua ambang berbeda disebut untuk standar yang sama |
| K17 | Tabel F.1 di PDF hal. 12 | PDF | Angka terpotong di tengah digit ("1.530.3/42") | Tampilan; nilai benar (bagian 10) |

Catatan di luar pencocokan angka: suhu operasi S2 1.517 K hanya 25 K di bawah titik didih Sn murni pada 2 Pa menurut out §3b (1.542 K); tekanan uap Sn murni pada suhu itu 1,36 Pa (dari `mivm_pbsn.UAP`). Ini menyangkut asumsi Sn kondensat 0,73%, bukan salah ketik.

## 3. Langkah 2: tabel lengkap angka naskah

Status: COCOK / BEDA PEMBULATAN / TIDAK COCOK / TIDAK DITEMUKAN SUMBERNYA. Kode temuan merujuk bagian 2.

### Abstrak

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 1 | Sn 96% nilai logam | c.py:19 | hitung dari brief; reports/Analisis case:147 | 96,12% (Sn+Pb); brief "sekitar 95%" | COCOK (K10) |
| 2 | Sn/Pb 1,10 → 1,08 | c.py:19 | brief hal. 3 | 1,10; 1,08 | COCOK |
| 3 | *drossing* ~250 °C | c.py:21 | out §3c | 250 °C | COCOK |
| 4 | 10.000 iterasi | c.py:23 | out §9.1 | 10.000 | COCOK |
| 5 | 7,5 t solder/bulan | c.py:23 | brief: 300 t × 2,5% | 7,5 | COCOK |
| 6 | *crude tin* 98,6% Sn | c.py:23 | out §3 | 98,61% | COCOK |
| 7 | NPV US$1,53 juta | c.py:23 | out §5 | 1.530.342 | COCOK |
| 8 | IRR 83% | c.py:23 | out §5 | 83% (82,82%) | COCOK |
| 9 | payback 1,2 tahun | c.py:24 | out §5 | 1,2 (1,205) | COCOK |
| 10 | recovery Sn 87,1% | c.py:24 | out §3 | 87,1% (87,07%) | COCOK |
| 11 | katoda ≥99,9% Sn | c.py:24 | out §3 | target ≥99,90 | COCOK |
| 12 | 17,6 t solder/bulan | c.py:24 | out §7 | 17,6 (17,56) | COCOK |
| 13 | Ag 0,085% | c.py:25 | out §7b | 0,085% (0,0848%) | COCOK |
| 14 | payable 76,5% | c.py:25 | out §6 | 76,5% (76,50%) | COCOK |

### 1. Pendahuluan

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 15 | 43,4% Sn | c.py:34 | brief Tabel 2.1 dan teks | 43,39; teks 43,4 | COCOK |
| 16 | 40,1% Pb | c.py:34 | brief | 40,05; teks 40,1 | COCOK |
| 17 | Sn US$40.825/t | c.py:35 | brief | 40.825 | COCOK |
| 18 | Pb US$1.786/t | c.py:35 | brief | 1.786 | COCOK |
| 19 | Sn 96,1% nilai Sn+Pb | c.py:35 | hitung dari brief | 96,12%; brief "sekitar 95%" | COCOK |
| 20 | 7,5 t solder/bulan | c.py:36 | brief | 7,5 | COCOK |
| 21 | 10 poin payable = US$159 ribu/th | c.py:36 | out §5 | 159.378 | COCOK |
| 22 | Al 9,9% | c.py:37 | brief | 9,86 | COCOK |
| 23 | Sn 52% basis logam solder | c.py:38 | hitung dari brief | 52,0% basis Sn+Pb; 48,1% bebas Al | TIDAK COCOK (S1) |
| 24 | Cu 4,6% | c.py:38 | brief | 4,57 | COCOK |
| 25 | 1,56 kg Sn per kg Cu | c.py:39 | `SN_PER_CU` | 1,557 | COCOK |
| 26 | hingga 12% Sn umpan | c.py:39 | `cek()` (c); out §3 | 395 kg = 12,1% (hanya di assert); output cetak 11,8% | TIDAK COCOK (S2) |
| 27 | Sn +26,1% | c.py:41 | brief hal. 3 | +26,1% | COCOK |
| 28 | Pb +28,3% | c.py:41 | brief | +28,3% | COCOK |
| 29 | Zn −52,8% | c.py:43 | brief | −52,8% | COCOK |
| 30 | Al −24,7% | c.py:43 | brief | −24,7% | COCOK |
| 31 | p0 = 55% | c.py:47 | out §1 | 0,55 (asumsi tim) | COCOK |
| 32 | L2 ~99% | c.py:48 | out §3 | 98,61% | BEDA PEMBULATAN (K12) |
| 33 | L3 ≥99,9% | c.py:48 | out §3 | target ≥99,90 | COCOK (K16) |
| 34 | 7,5 t solder/bulan | c.py:49 | brief | 7,5 | COCOK |
| 35 | umur 10 tahun | c.py:49 | brief | 10 | COCOK |
| 36 | WACC 12% | c.py:50 | brief | 12% | COCOK |

### 2. Metodologi

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 37 | S0 250-350 °C | c.py:55 | out §1 `t_leleh`; catatan riset | 350 °C batas atas; 250-350 | COCOK |
| 38 | S1 ~250 °C | c.py:56 | out §3c | 250 °C | COCOK |
| 39 | Cu, Ni, Fe, Zn, Al ≤0,1% | c.py:56 | case02_rute_pemurnian.md:41 | Ni, Fe, Zn, Al ≤0,1%; Cu 1-5000 ppm | TIDAK COCOK (B1) |
| 40 | 2 Pa | c.py:57 | out §1 `s2_p` | 2 | COCOK |
| 41 | tekanan uap Pb ~2.000 kali Sn | c.py:57 | tidak tercetak di output; dihitung dari `mivm_pbsn.UAP` | 2.152 pada 1.243 °C (13.400 pada 989 °C) | COCOK (hitung ulang) |
| 42 | kondensat ~99% Pb | c.py:58 | out §2 | 2.929/2.951 = 99,3% | COCOK |
| 43 | Pb 51% | c.py:59 | out §2 | 2.958/5.824 = 50,8% | COCOK |
| 44 | ke ~1% | c.py:59 | out §1 | 0,01 | COCOK |
| 45 | caption Gambar 1: 7,5 t | c.py:63 | gambar | 7.500 kg | COCOK |
| 46 | eutektik Sn-0,9Cu | c.py:67 | out §3c | Sn-0,9Cu | COCOK |
| 47 | 0,89% Cu | c.py:67 | calphad/validasi_cusn_hasil.csv (x_Cu 0,016507 → 0,890% berat) | 0,89 | COCOK |
| 48 | 227 °C | c.py:67 | csv | 500,15 K | COCOK |
| 49 | koreksi 255 K | c.py:68 | out §1 | 255 | COCOK |
| 50 | 185-323 K | c.py:68 | out §3b | 185-323 | COCOK |
| 51 | tungku 6 t/hari | c.py:68 | out §1 | 6 | COCOK |
| 52 | 3 kali/bulan | c.py:69 | out §4b | 3 | COCOK |
| 53 | Rp1.114,74/kWh | c.py:70 | brief | 1.114,74 | COCOK |
| 54 | PPh 22% | c.py:70 | out §1 | 0,22 | COCOK |
| 55 | susut 16 tahun | c.py:71 | out §1 | 16 | COCOK |
| 56 | 20 parameter | c.py:71 | `SEBARAN`; out §9.3 | 20 | COCOK |

### Tabel 1 dan 3.1

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 57 | caption 7,5 t | c.py:77 | out §2 | 7,5 | COCOK |
| 58 | S0 recovery 99,1% | c.py:79 | out §3 | 99,1% | COCOK |
| 59 | Al 95% | c.py:79 | out §1 | 0,95 | COCOK |
| 60 | S1 Sn 49,0 | c.py:80 | out §3 | 49,0% | COCOK |
| 61 | S1 recovery 87,7% | c.py:80 | out §3 | 87,7% | COCOK |
| 62 | Cu sisa 0,16% | c.py:80 | out §3c | 0,16 (kelarutan); 0,171% di paduan | BEDA PEMBULATAN (K3) |
| 63 | S2 Sn 98,6 | c.py:81 | out §3 | 98,61% | COCOK |
| 64 | S2 recovery 87,1% | c.py:81 | out §3 | 87,1% | COCOK |
| 65 | S3 ≥99,9 | c.py:82 | out §3 | target ≥99,90 | COCOK |
| 66 | S3 recovery 84,9% | c.py:82 | out §3 | 84,9% | COCOK |
| 67 | LME Sn ≥99,85% | c.py:83 | brief | 99,85% | COCOK |
| 68 | Pb ≤0,050% | c.py:83 | brief | 0,050% | COCOK |
| 69 | Cu ≤0,050% | c.py:83 | brief | 0,050% | COCOK |
| 70 | 370 kg/bulan | c.py:84 | out §2 | 370 | COCOK |
| 71 | 11,4% Sn umpan | c.py:84 | 369,69/3.253,27 | 11,36% | COCOK |
| 72 | kredit 40% | c.py:85 | out §1 | 0,4 | COCOK |
| 73 | 0,16% pada 250 °C | c.py:85 | out §3c; csv | 0,160% | COCOK |
| 74 | 0,86% pada 350 °C | c.py:86 | out §3c; csv | 0,863% | COCOK |
| 75 | Pb 1% | c.py:86 | out §1 | 0,01 | COCOK |
| 76 | 989 °C (2 Pa) | c.py:87 | out §3b | 989; eksak 988,4 | BEDA PEMBULATAN (K1) |
| 77 | ~1.244 °C | c.py:87 | out §3b | 1.244; eksak 1.243,4 | BEDA PEMBULATAN (K1) |
| 78 | Sn kondensat 0,73% | c.py:88 | out §1; catatan riset 0,61-0,85% | 0,0073 (titik tengah rentang paten) | COCOK |
| 79 | direct yield 99,4-99,99% | c.py:88 | out §11 | 99,41-99,99% | COCOK (S4) |
| 80 | pada 900 °C | c.py:88 | out §11 | 1.173 K | COCOK |
| 81 | Pb 1,0% | c.py:89 | out §3 | 1,0% (0,996%) | COCOK |
| 82 | Cu 0,35% | c.py:89 | out §3c | 0,35% | COCOK |

### 3.2 Energi, emisi, K3

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 83 | 906 kWh/t paduan | c.py:92 | out §4b | 906 | COCOK |
| 84 | paten 792-850 kWh/t | c.py:93 | out §4; kasus_nyata_kilang_sn_sekunder.md:44,48 | 792; 850 | COCOK (S5) |
| 85 | ~US$41/t umpan | c.py:93 | out §4 | 41,0 (L3, tanpa start-up) | COCOK ke output (S3) |
| 86 | <1% nilai Sn | c.py:93 | hitung | 0,23% | COCOK |
| 87 | 66 t CO2/tahun | c.py:94 | out §4 L2 | 65,8 | COCOK |
| 88 | ~73 t CO2e/tahun | c.py:95 | out §4 L2 | 72,7 | COCOK |
| 89 | 97,5% | c.py:95 | out §2 | 97,55% | BEDA PEMBULATAN (K2) |
| 90 | 3.003 kg Pb/bulan | c.py:95 | out §2 | 3.003 | COCOK |
| 91 | Pb 5 mg/Nm³ | c.py:98 | Lampiran K.1 | 5 | COCOK ke Lampiran K; teks regulasi tidak diperiksa |
| 92 | NAB Pb 0,05 mg/m³ | c.py:98 | Lampiran K.1 | 0,05 | sama |
| 93 | Pb darah 30 µg/100 ml | c.py:99 | Lampiran K.1 | 30 | sama |

### Tabel 2 dan 3.3

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 94 | caption 7,5 t; p0 55% | c.py:101 | out §5 | 7,5; 55% | COCOK |
| 95-97 | CAPEX 120 / 320 / 620 | c.py:103 | out §5 | 120.000 / 320.000 / 620.000 | COCOK (S6) |
| 98-100 | ΔPendapatan 422 / 530 / 586 | c.py:104 | out §5 | 422.478 / 530.439 / 585.767 | COCOK |
| 101-103 | OPEX 73 / 105 / 164 | c.py:105 | out §5 | 73.331 / 105.050 / 163.922 | COCOK |
| 104-106 | NPV 1,38 / 1,53 / 1,25 | c.py:106 | out §5 | 1.381.734 / 1.530.342 / 1.246.001 | COCOK |
| 107-109 | IRR 142% / 83% / 47% | c.py:107 | out §5 | 142 / 83 / 47 | COCOK |
| 110-112 | Payback 0,7 / 1,2 / 2,1 | c.py:108 | out §5 | 0,7 / 1,2 / 2,1 | COCOK |
| 113-115 | Ambang p0 74,4 / 76,5 / 72,5% | c.py:109 | out §6 | 74,4 / 76,5 / 72,5 | COCOK |
| 116 | tambahan pendapatan Sn US$414 ribu/th | c.py:113 | tidak tercetak di output; Gambar 2c; `tea()["pend_rinci"]` | 414.047 | COCOK (hanya lewat gambar/model) |
| 117 | OPEX L2 US$105 ribu/th | c.py:113 | out §5 | 105.050 | COCOK |
| 118 | L2 melampaui L1 sejak tahun ke-4 | c.py:114 | out §5b | kumulatif th 3: L1 629 > L2 603; th 4: 903 < 939 | COCOK |
| 119 | Sobol 0,86 | c.py:115 | out §9.3 | 0,86 | COCOK (S8) |

### 3.4 dan kesimpulan

| No | Nilai di naskah | Lokasi | Sumber | Nilai di sumber | Status |
|---|---|---|---|---|---|
| 120 | L2 > L1 pada 5,0 t | c.py:121 | out §7 | 5,0 (4,98) | COCOK |
| 121 | L3 > L2 pada 17,6 t | c.py:121 | out §7 | 17,6 | COCOK |
| 122 | ~700 t board/bulan | c.py:121 | out §7 | 702 | COCOK |
| 123 | 13,7-30,5 t | c.py:121 | out §7 | 13,7; 30,5 | COCOK |
| 124 | Sn ke katoda 98,5-96,0% | c.py:122 | out §7 | 98,5; 96,0 | COCOK |
| 125 | L2 terbaik 81% | c.py:122 | out §9.1 | 81% | COCOK |
| 126 | di 7,5 t | c.py:122 | out §9.1 | 7,5 | COCOK |
| 127 | L3 97% | c.py:122 | out §9.2 | 97% | COCOK (K9) |
| 128 | di 30 t | c.py:122 | out §9.2 | 30,0 | COCOK |
| 129 | EVPPI Ag US$12 ribu | c.py:123 | out §9.3 | 11.899 | COCOK |
| 130 | Ag ≥0,085% | c.py:124 | out §7b | 0,085% | COCOK |
| 131 | base Ag 0,02% | c.py:124 | out §1 | 0,0002 | COCOK |
| 132 | caption Gambar 4: 20 parameter | c.py:126 | `SEBARAN` | 20 | COCOK |
| 133 | utilisasi 3,2% | c.py:128 | out §4b | 3,2% | COCOK |
| 134-136 | recovery 87,7 / 87,1 / 84,9% | c.py:133 | out §3 | sama | COCOK |
| 137 | 7,5 t solder/bulan | c.py:134 | brief | 7,5 | COCOK |
| 138 | 98,6% Sn | c.py:134 | out §3 | 98,61% | COCOK |
| 139 | NPV US$1,53 juta | c.py:134 | out §5 | 1.530.342 | COCOK |
| 140 | IRR 83% | c.py:135 | out §5 | 83% | COCOK |
| 141 | payback 1,2 tahun | c.py:135 | out §5 | 1,2 | COCOK |
| 142 | ≥99,9% Sn | c.py:135 | out §3 | target | COCOK |
| 143 | ≥17,6 t | c.py:135 | out §7 | 17,6 | COCOK (K11) |
| 144 | Ag ≥0,085% | c.py:136 | out §7b | 0,085% | COCOK |
| 145 | ≥76,5% | c.py:136 | out §6 | 76,5% | COCOK (K11) |

Rekap 145 angka naskah (abstrak, isi, Tabel 1-2, caption, kesimpulan): COCOK 137; BEDA PEMBULATAN 5 (no. 32, 62, 76, 77, 89); TIDAK COCOK 3 (no. 23, 26, 39); TIDAK DITEMUKAN SUMBERNYA 0.
Dari 137 yang COCOK: 2 tidak tercetak di `output_case02.md` dan hanya bisa ditelusuri lewat kode/gambar (no. 41, 116); 3 hanya ditelusuri ke Lampiran K, bukan ke teks regulasi (no. 91-93); 6 cocok angkanya tetapi konteks/klaimnya bermasalah (no. 79 S4, 84 S5, 85 S3, 96 S6, 119 S8, 127 K9).
Di luar 145 itu: ±100 angka di enam gambar (bagian 6, semua cocok) dan ±60 angka di Lampiran K-L (2 TIDAK COCOK: K4, K5; 1 TIDAK DITEMUKAN: K6; 1 BEDA PEMBULATAN: K7).

## 4. Langkah 3: konsistensi di dalam naskah

- Abstrak vs isi vs Tabel 1/2 vs kesimpulan vs Gambar 1/2/4/5 vs Lampiran L: 98,6%; 1,53; 83%; 1,2; 87,7/87,1/84,9; 17,6; 0,085; 76,5; 81% semuanya sama di semua tempat.
- Tidak konsisten: S2 (12% / 11,8% / 11,4%), S3 (listrik dengan/tanpa start-up), S7 (jadwal), B1 (batas Cu 0,1% vs Cu sisa 0,16%), K4, K5, K11, K16.
- Persen yang dijumlah: Gambar 2a L1 87,7+11,4+0,9 = 100,0; L2 100,1 (K14); L3 84,9+11,4+3,7 = 100,0. *Crude tin* 98,61+1,00+0,35+0,05 (Ag) = 100,0. Peluang terbaik 7,5 t: 2+81+16+1 (L0) = 100.
- Turunan dihitung ulang dari angka naskah: 370/3.253 = 11,4% cocok; 2.929/3.003 = 97,5% (K2); 3.003−2.929 = 74 = 27+18+29 cocok; neraca keluar 890+786+2.951+2.762+111 = 7.500 cocok; 2.951+2.873 = 5.824 cocok; 17,6/0,025 = 704 (naskah ~700, output 702 dari 17,56) cocok; Tabel 2 ΔPend−OPEX = 349/425/422 = ΔEBITDA output cocok; waterfall Gambar 2c 414+44+72 = 530 dan 530−105−89 = 336 cocok; payback dan kumulatif Gambar 2b (2,63/3,07/2,81) cocok dengan baris arus kas §5b.
- Satuan: t solder vs t paduan vs t board dipakai benar (906 kWh/t paduan; US$41/t umpan; 700 t board). US$ ribu vs juta benar di Tabel 2. Tidak ditemukan per bulan/per tahun yang tertukar.

## 5. Langkah 4: angka dari brief

Dikutip persis: 43,39→43,4; 40,05→40,1; 9,86→9,9; 4,57→4,6; Sn/Pb 1,10→1,08; +26,1%; +28,3%; −52,8%; −24,7%; US$40.825; US$1.786; Rp1.114,74; 300 t × 2,5% = 7,5 t; WACC 12%; 10 tahun; LME 99,85/0,050/0,050. Model: kurs 18.275, upah Rp5,4 juta, V1 36,17/45,87/11,03/4,62/2,31 persis.
Berbeda dari brief: porsi nilai Sn (brief "sekitar 95%", naskah 96% / 96,1%; hitungan naskah yang benar untuk komposisi Y2). Brief "300 hari operasi per tahun" tidak dipakai model (model: 12 bulan, 30,4 hari/bulan). Harga Cu brief (US$12.035/t) tidak dipakai; kredit Cu di dross tidak dihitung.

## 6. Langkah 5: angka di gambar

- Gambar 1 (diagram_alir_kolom.png): 7.500 kg; 43,4%; skim 890; dross 786; L1 5.824 kg 49,0%; kondensat 2.951; L2 2.873 kg 98,6%; slime 111; L3 2.762 kg; 250-350 °C; ~250 °C; ~1.244 °C, 2 Pa; 0,35 V. Semua cocok dengan out §2-§3 dan teks (K1 untuk 1.244).
- Gambar B.1 (diagram_alir_aliran.png): 8 aliran × (total, Sn, Pb, Sn%) cocok dengan out §2.
- Gambar 2 (kinerja_level.png): (a) 87,7/87,1/84,9; 11,4; 0,9/1,6/3,7. (b) payback 0,7/1,2/2,1; ujung 2,63/3,07/2,81. (c) +414, +44, +72, −105, −89, 336. Cocok dengan model dan Tabel 2.
- Gambar 3 (peta_keputusan.png): titik base 7,5 t; 55% di wilayah L2; batas L1/L2 ~5 t, L2/L3 ~17 t, batas L0 pada 7,5 t ~76-77%. Cocok dengan teks dalam resolusi grid (60×45 sel). Sumbu gambar 2-200 t, tabel §8 2,5-150 t.
- Gambar 4 (ketidakpastian.png): (a) "L2 81%"; (b) P50 1,14/1,25/1,06, terbaik 2/81/16%; (c) rentang 2,64/0,66/0,49/0,48/0,40/0,32, base 1,53. Cocok dengan out §9.1 dan §10 (K9 untuk jumlah iterasi panel a).
- Gambar 5 (peta_jalan.png): G0 p0 <76,5%; G1 ≥5,0 t; G2 ≥17,6 t atau Ag ≥0,085%; CAPEX 120/320/620. Cocok. "≥5,0 t" dan "Ag ≥0,085%" diketik manual di `gambar.py:351-352` (tidak dihitung); S7 untuk jadwal.

## 7. Langkah 6: penjaga angka di `cek()`

Yang dijaga: (a) neraca per unsur menutup; (b) mesin TEA mereproduksi laporan LAMA (sebelum pajak, p0 60%, recovery dipaksa 92/90/88,5%): NPV 1,33/1,54/1,19 dan ambang 74,8/77,1/73,2; uji `irr`/`payback` pada arus kas mainan; (d) energi dalam rentang (S0-S1 30-38, S3 196±1, S2 570-630 kWh/t); (f) EOQ minimum lokal; (e) Sobol/EVPI kasus trivial; (c) 395±2 kg Sn terkunci (dengan `s1_cu_sisa=0`); (g) Cu sisa ≈ kelarutan (toleransi longgar 0,02 poin); `mivm.cek()`: γ vs Tabel 6 Gao, y_Pb, ΔH_uap.
Di `gambar.py:399`: ambang p0 L2 = 76,5 dan silang L2-L3 = 17,6 ("sama dengan teks naskah"), level terbaik L2; hanya jalan bila `gambar.py` dijalankan.

Angka kunci TANPA penjaga:
- NPV setelah pajak L2 1,53 (dan 1,38/1,25), IRR 83%, payback 1,2. Assert (b) hanya menguji jalur sebelum pajak dengan asumsi lama; logika pajak, susut, nilai buku sisa, dan modal kerja tidak diuji sama sekali. Angka lama 1,54 kebetulan mirip 1,53 sekarang, mudah dikira penjaga.
- Recovery 87,7/87,1/84,9% dan kadar 98,6% (hanya penutupan neraca yang diuji, bukan nilainya).
- Ambang Ag 0,085%, silang L1-L2 5,0 t, ambang p0 L1/L3.
- Monte Carlo 81%/97%, Sobol 0,86, EVPPI US$12 rb, EVPI.
- 906 kWh/t, 66/73 t CO2, 989/1.244 °C, 96,1%, US$159 rb, 370 kg/11,4%.
- Tidak ada pemeriksaan otomatis yang mencocokkan angka di `content.py` atau Lampiran K/L (.md, diketik manual) dengan output; README build hanya mengecek format (em dash, kata kunci, pustaka, jumlah halaman/kata).
- Assert (c) menjaga 395 kg pada kondisi yang BUKAN kondisi tercetak (output mencetak 383 kg), sehingga "12%" di naskah bersumber dari assert, bukan dari output.

## 8. Langkah 7: hitung ulang independen (tanpa memanggil model)

| Besaran | Hasil saya | Naskah / output | Beda? |
|---|---|---|---|
| Porsi nilai Sn/(Sn+Pb), 43,39% × 40.825 vs 40,05% × 1.786 | 96,12% | 96% / 96,1% | tidak (brief: ~95%; hanya rasio harga 95,8%; dengan Cu 93,3%) |
| Kadar Sn basis bebas Al, 43,39/(100,01−9,86) | 48,13% | naskah 52% | YA. 52,0% = Sn/(Sn+Pb) |
| kg Sn per kg Cu di Cu6Sn5, 5×118,71/(6×63,546) | 1,557 (Cu6Sn5 = 60,9% Sn) | 1,56 | tidak |
| Porsi Sn umpan yang bisa terkunci | semua Cu umpan: 16,4%; asumsi model (85% Cu lolos S0, 80% ke Cu6Sn5): 11,15%; + oksidasi 1%: 12,14% | "hingga 12%" | YA terhadap batas stoikiometri; 12% hanya cocok dengan asumsi model + oksidasi |
| Nilai tahunan 10 poin payable Sn, 90 t × 43,39% × 40.825 × 0,1 | US$159.426 (model, komposisi dinormalisasi /1,0003: 159.378) | US$159 ribu | tidak |
| NPV L2 dari arus kas §5b (−405.223; 9 × 336.204; 447.827) @12% | US$1.530.344; IRR 82,8%; payback 1,205; kumulatif 3.068.440 | 1.530.342; 83%; 1,2; 3.068.436 | tidak (selisih pembulatan) |
| NPV dari baris US$ ribu §5b | L1 1.382; L2 1.530; L3 1.249 | 1,38; 1,53; 1,25 | tidak |
| Arus kas L2 dibangun ulang (ΔPend−OPEX, pajak 22%, susut 320/16, nilai buku sisa th 10, modal kerja 85.223) | sama per tahun; NPV 1.530.341; sebelum pajak 2.083.543 | sama | tidak |
| OPEX L2 dari Lampiran A (gaji 37.427 + lab/K3/B3 39.000 + rawat 16.000 + variabel 8.010 + listrik 4.613) | 105.050 | 105.050 | tidak |
| Emisi L2: 75.626 kWh × 0,87; terhindar 39,04 t × 87,07% × 4,073 | 65,8; 138,5; bersih 72,7 | 66; ~73 | tidak |
| Energi S2 efektif (41.710+21.600)/(5,8237×12) | 905,9 | 906 | tidak |
| Kelarutan Cu dari CSV CALPHAD (mol → % berat) | 0,160% (250 °C); 0,863% (350 °C); 0,890% (227 °C, biner) | 0,16; 0,86; 0,89 | tidak |
| Batas Sb/Bi/As umpan | 0,275%; 0,165% | 0,27%; 0,16% | tidak |

## 9. Yang tidak bisa atau belum diperiksa

- Sumber primer di luar project (paten US 11.839.938, CN101570827B, US 9.540.709; Pu 2018; Kong 2012; Gao 2018; Adie 2017; Permenaker 5/2018; Permen LH 4/2014; listing CHMM; harga Ag) tidak dibuka. Angka-angka itu hanya ditelusuri sampai `research_notes/`, `reports/`, dan Lampiran K.
- Metadata daftar pustaka (volume, halaman, DOI, nomor dan tanggal paten) tidak dicek.
- `gambar.py` tidak dijalankan ulang; gambar diperiksa visual, bukan dibangkitkan ulang.
- Angka harga/payable level (85/93/98%, 60/70%), CAPEX L1 dan L3, OPEX variabel 52/89/165 berstatus "asumsi tim"; tidak ada sumber untuk dicocokkan.
- Pratinjau PNG: hanya hal_03 dan hal_12 yang dilihat; 22 halaman lain diperiksa lewat teks hasil ekstraksi PDF, bukan visual.
- DOCX tidak dibuka (hanya PDF).

## 10. PDF jadi vs sumber

- Teks PDF hal. 1-4 vs `content.py`: 277 token angka di `content.py` semuanya muncul di PDF dengan jumlah kemunculan yang sama (kelebihan di PDF hanya superskrip afiliasi). PDF dibangun setelah suntingan terakhir `content.py` (09:38:38 vs 09:38:31). PDF tidak basi.
- Lampiran A-J di PDF (hal. 6-18) vs `output_case02.md`: semua angka tabel muncul. Lampiran K-L di PDF vs file .md: semua angka muncul.
- K17 (KECIL, tampilan): di Tabel F.1 (PDF hal. 12) angka terpotong di tengah digit karena kolom sempit: "120.0/00", "73.33/1", "1.530.3/42", "1.381.7/34", "105.0/50", "163.9/22". Nilainya benar, tetapi sulit dibaca.
- Gambar 2 dan 3 di hal. 3 terpasang pada caption yang benar.
- `paper/script/build.py`: assert hanya untuk format (em dash, kata kunci, sitasi, jumlah halaman dan kata, PDF terbentuk). Tidak ada pencocokan angka naskah terhadap output.
