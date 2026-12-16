# Riset: spesifikasi solder Sn-Pb, penghilangan Zn, dekopperisasi sulfur, pelarutan Cu, dross, termodinamika

Tanggal riset: 2026-12-16. Aturan: angka hanya dengan sumber; "inferred" = hasil olahan sendiri; "TIDAK TERAKSES" = halaman/PDF tidak bisa dibaca, isinya tidak ditebak.
Lingkungan riset: tanpa OCR; banyak PDF paten USPTO berupa gambar scan (tidak terbaca), Springer/ScienceDirect/Google Patents memblokir (403/303/503).

---

## 1. Batas pengotor ISO 9453, ASTM B32, JIS Z 3282

### 1a. ISO 9453:2006 (edisi 2, sudah withdrawn) - TERBACA
Sumber: https://cdn.standards.iteh.ai/samples/41923/8bea747c92a348408a23d8d531e1e089/ISO-9453-2006.pdf (preview iTeh, Tabel 2 "Chemical compositions of lead containing solder alloys", halaman ke-3 dokumen). PDF diekstrak dengan pdftotext; urutan kolom pada tabel: Sb, Bi, Cd, Cu, Au, In, Ag, Al, As, Fe, Ni, Zn (fraksi massa %, nilai maksimum). Pemetaan kolom ke angka saya cocokkan antar baris (varian "E" punya Sb 0,05 dan Bi 0,05, selebihnya sama), jadi konsisten, tetapi tata letak teks hasil ekstraksi berantakan; confidence medium-high.

| Alloy (ISO 9453:2006) | Sn | Sb | Bi | Cd | Cu | Au | In | Ag | Al | As | Fe | Ni | Zn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 S-Sn63Pb37 | 62,5-63,5 | 0,20 | 0,10 | 0,002 | 0,08 | 0,05 | 0,10 | 0,10 | 0,001 | 0,03 | 0,02 | 0,01 | 0,001 |
| 102 S-Sn63Pb37E | 62,5-63,5 | 0,05 | 0,05 | 0,002 | 0,08 | 0,05 | 0,10 | 0,10 | 0,001 | 0,03 | 0,02 | 0,01 | 0,001 |
| 103 S-Sn60Pb40 | 59,5-60,5 | 0,20 | 0,10 | 0,002 | 0,08 | 0,05 | 0,10 | 0,10 | 0,001 | 0,03 | 0,02 | 0,01 | 0,001 |
| 104 S-Sn60Pb40E | 59,5-60,5 | 0,05 | 0,05 | 0,002 | 0,08 | 0,05 | 0,10 | 0,10 | 0,001 | 0,03 | 0,02 | 0,01 | 0,001 |
| 111 S-Pb50Sn50 | 49,5-50,5 | 0,20 | 0,10 | 0,002 | 0,08 | 0,05 | 0,10 | 0,10 | 0,001 | 0,03 | 0,02 | 0,01 | 0,001 |
| 112 S-Pb50Sn50E | 49,5-50,5 | 0,05 | 0,05 | 0,002 | 0,08 | 0,05 | 0,10 | 0,10 | 0,001 | 0,03 | 0,02 | 0,01 | 0,001 |

Catatan: baris 111 teks mentah menunjukkan Sb 0,20 / Bi 0,10 (sama dengan 101/103). Edisi terkini ISO 9453:2020 (Tabel 2) per katalog iTeh/ISO masih berlaku (https://standards.iteh.ai/catalog/standards/iso/7b259df8-6e4c-4e3b-becb-62256c65d618/iso-9453-2020), TETAPI teks tabelnya TIDAK TERAKSES; angka 2006 di atas belum diverifikasi terhadap edisi 2020.

### 1b. ASTM B32 - TIDAK TERBACA LANGSUNG
Semua PDF sampel iTeh ASTM B32 (B32-20, -08, -04, -00) memberi 404/akses ditolak; ASTM store dan ANSI webstore berbayar. Yang ada hanya ringkasan hasil mesin pencari atas salinan OCR (bukan teks standar); kolom tidak berlabel jelas, jadi LOW confidence:
- Sn63 dan Sn50 (OCR): Sb 0,50; Ag 0,015; Cu 0,08; Cd 0,001; Al 0,005; Bi 0,25; As 0,03 (Sn50: 0,025); Fe 0,02; Zn 0,005. Ringkasan mesin pencari juga menyebut Sn60 sama dengan Sn63 untuk Cu 0,08, Cd 0,001, Al 0,005, Zn 0,005. Tidak ada nilai Ni/In/Au untuk B32 yang dapat saya konfirmasi.
- Catatan lama (B32-00, via Scribd https://www.scribd.com/document/454366085/Astm-b32-2000, TIDAK dibuka langsung): Sb 0,5; Ag 0,015; Cu 0,08; Cd 0,005; Al 0,05; Bi 0,15; As 0,02; Fe 0,02; Zn 0,005 - nilai edisi lama berbeda dari di atas, jadi edisi penting.
- Komposisi nominal Sn (OCR): Sn63 62,5-63,5; Sn60 59,5-61,5; Sn50 49,5-51,5.
Tindakan: ambil B32-20 Tabel 1 dari ASTM/ANSI sebelum dikutip di makalah.

### 1c. JIS Z 3282:2017 - TIDAK TERAKSES
Pratinjau JSA (https://webdesk.jsa.or.jp/preview/pre_jis_z_03282_000_000_2017_j_ed10_ch.pdf) muncul di pencarian tetapi isi tabel pengotor tidak terbaca; tidak ada angka JIS yang saya laporkan. Sumber sekunder (datasheet solder bersertifikat JIS) tidak ditemukan.

### 1d. Perbandingan (yang terverifikasi saja)
| Unsur | ISO 9453:2006 Sn63/Sn60/Sn50 | ASTM B32 (OCR, low) | JIS Z 3282 |
|---|---|---|---|
| Cu | 0,08 | 0,08 | n/a |
| Zn | 0,001 | 0,005 | n/a |
| Al | 0,001 | 0,005 | n/a |
| Fe | 0,02 | 0,02 | n/a |
| Sb | 0,20 (0,05 varian E) | 0,50 | n/a |
| Bi | 0,10 (0,05 E) | 0,25 | n/a |
| As | 0,03 | 0,03 | n/a |
| Cd | 0,002 | 0,001 | n/a |
| Ag | 0,10 | 0,015 | n/a |
| Ni | 0,01 | n/a | n/a |
| Au | 0,05 | n/a | n/a |
| In | 0,10 | n/a | n/a |

Implikasi (inferred): Cu 0,16% di L1 = 2x batas Cu 0,08% (ISO dan ASTM). Zn terlarut sedikit saja (>0,001% = 10 ppm menurut ISO; >0,005% = 50 ppm menurut ASTM) sudah membuat produk off-spec. Komposisi L1 (47,5% Sn) juga di luar rentang Sn50 (49,5-50,5 ISO; 49,5-51,5 ASTM) - perlu koreksi Sn atau jual sebagai "alloy non-standar/lebur ulang" (inferred).

---

## 2. Zn dalam lelehan Sn-Pb; metode penghilangan

### 2a. Eutektik Sn-Zn
- 8,8% Zn (berat), ~198,5 C menurut makalah IPC (https://www.ipc.org/system/files/technical_resource/E6&S32_01.pdf, hanya dari ringkasan pencarian; PDF tidak dibuka). Paten US 6936219 (https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6936219) mengutip titik leleh eutektik 199,5 C per ringkasan pencarian. Jadi 198,5-199,5 C bergantung sumber. Confidence medium.

### 2b. Kelarutan Zn pada Sn-Pb cair ~250 C
- TIDAK DITEMUKAN angka kuantitatif. Yang ada: kajian kalorimetri dan EMF sistem cair Pb-Sn-Zn menyebut miscibility gap yang luas terutama dekat sisi biner Pb-Zn (https://researchportal.ip-paris.fr/en/publications/emf-measurements-and-thermodynamic-description-of-the-pb-sn-zn-li/ , hanya abstrak via pencarian). PDF Vassilev 2001 yang saya coba ternyata sistem Ag-Sn-Zn (tidak relevan).
- Bukti praktik: Zn bisa turun ke 10-15 ppm dengan perlakuan kimia (lihat 2c), artinya Zn berada TERLARUT dalam lelehan solder (bukan fasa padat terpisah) dan tidak ikut dross padat dengan sendirinya. Kesimpulan "terlarut" ini inferred dari fakta bahwa semua metode industri yang ditemukan memakai reagen kimia (SnCl2, NaOH) atau penguapan vakum, bukan sekadar skim.
- Untuk Sn-rich: eutektik Sn-Zn pada 8,8% Zn mencair di bawah 250 C, jadi pada 250 C Zn beberapa % masih larut penuh dalam Sn (inferred dari diagram biner; kelarutan di Sn-Pb tidak diverifikasi).

### 2c. Metode penghilangan Zn
| Metode | Kondisi / hasil | Sumber | Catatan |
|---|---|---|---|
| Reaksi dengan SnCl2 cair (Zn + SnCl2 -> ZnCl2 + Sn; garam SnCl2-ZnCl2 dikeraskan dan di-skim) | Zn dalam solder turun hingga <10 ppm; SnCl2 dipilih karena titik leleh 246 C vs PbCl2 501 C | Ringkasan pencarian atas laporan US Bureau of Mines (https://stacks.cdc.gov/view/cdc/201859/cdc_201859_DS1.pdf) | PDF adalah scan, TIDAK TERBACA; angka <10 ppm dari ringkasan pencarian; konsumsi reagen dan kehilangan Sn tidak diketahui |
| NaOH padat (Zn -> dross natrium zinkat) | Zn turun ke ~13-15 ppm | Paten "Process for the production of crude solder" US 12202076 / 12558744 (https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12202076); isi scan TIDAK TERBACA, angka dari ringkasan pencarian | Dosis NaOH, suhu, Sn hilang tidak diketahui |
| Distilasi vakum solder (setelah NaOH) | rata-rata 982 C, 1,2 Pa; langkah sesudah Zn ~15 ppm | idem (ringkasan pencarian) | Hanya langkah polishing; bukan data dezinking murni |
| Distilasi vakum paduan Sn-Zn | 973-1273 K, 15-200 Pa; pada 1073 K, 15 Pa, 100 min Sn dalam uap sangat rendah | MDPI Metals 12(5):703 (https://www.mdpi.com/2075-4701/12/5/703), ringkasan pencarian | Suhu jauh di atas 250 C; Pb ikut menguap pada tekanan rendah (paten molten-salt, ringkasan pencarian) |
| Sulfur (ZnS dan SnS ikut dross) | Disebut di forum (goldrefiningforum.com), "tin reacts with sulfur, hence some lost" | https://goldrefiningforum.com/threads/question-about-tin-lead-alloys.24776/ | Sumber informal, confidence rendah |

TIDAK DITEMUKAN sumber untuk: oksidasi udara, flux NH4Cl/ZnCl2, atau klorin gas pada Sn-Pb (pencarian hanya mengembalikan sumber pelelehan Zn, bukan Sn). Tidak ada angka konsumsi reagen (kg/t) maupun kehilangan Sn ke dross untuk dezinking. Jangan dikutip sebagai fakta; tandai sebagai asumsi model.

Efek samping: dross hasil NaOH/Al-removal serta SnCl2 skimming membawa Sn (tidak terkuantifikasi). Dross di permukaan Sn cair berisi 60-80% Sn menurut paten US 7972411 (ringkasan pencarian, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7972411), dan abu timah hasil proses lain ~30% Sn - ini menunjukkan loss Sn besar jika oksidasi dipakai.

---

## 3. Dekopperisasi sulfur

- Stoikiometri: 2Cu + S -> Cu2S: 32,06 / (2 x 63,55) = 0,252 kg S per kg Cu (inferred, hitungan sendiri dari massa atom; cocok dengan 0,25 di soal).
- Dosis aktual: paten timah-solder melaporkan S elementer ~130% stoikiometri relatif Cu fasa logam, membentuk sulfida Cu di dross supernatan (ringkasan pencarian atas US 11913091 / 12060626 Metallo; PDF scan TIDAK TERBACA). Jadi aktual ~0,33 kg S/kg Cu (inferred: 1,3 x 0,252). Confidence medium-low.
- Suhu: studi JOM 2026 (Chen dkk., "Clean and Efficient Removal of Copper and Sulfur from Crude Tin", https://link.springer.com/article/10.1007/s11837-025-08075-7; hanya abstrak dari ringkasan pencarian) - model Sn-S, Cu-S pada 495-673 K; di bawah 523 K (250 C) Cu dan S terutama membentuk Cu2S (bukan SnS); pada 553 K SnS bereaksi dengan Cu menghasilkan Sn + Cu2S; proses 30% lebih sedikit sulfur dari metode konvensional; Cu akhir <0,0024% (memenuhi GB/T 728-2020). Ini mendukung 250 C sebagai suhu dekopperisasi.
- AusIMM 1970 "Refining metals with sulphur" (https://www.ausimm.com/publications/conference-proceedings/ausimm-annual-conference-victoria-august-1970/refining-metals-with-sulphur/) hanya abstrak: dekopperisasi Sn analog dengan Pb, sistem Cu-Sn-S dipelajari pada 300 C, CuS (bukan fasa kesetimbangan) ditemukan di dross. Tidak ada angka kg S/kg Cu.
- Sulfur untuk Pb keras berisi Sn: ~0,1% S pada 320-400 C (AusIMM, https://www.ausimm.com/publications/conference-proceedings/australiajapan-extractive-metallurgy-symposium-sydney/decoppering-of-lead-and-hard-lead-by-stirring-with-sulfur-and-pyrites/, abstrak).
- Cu residu: Pb bullion 0,001-0,005% setelah cold drossing dengan 1-2 lb S/ton (paten US 4033761, ringkasan pencarian; Pb, bukan Sn). Timah mentah (CN102492861) Cu 0,0032% (ringkasan pencarian atas paten Cina).
- Komposisi dross: Cu2S, CuS, PbS, dan logam terbawa (ringkasan pencarian); sulfur slag timah Yunnan ~96% total Sn+Cu+S (ScienceDirect S1383586625001741, abstrak; angka per unsur TIDAK TERAKSES - 403). Sn loss ke dross dan SO2: TIDAK DITEMUKAN angka. SO2 muncul bila S terbakar di udara (inferred, kimia umum); cegah dengan penutup/pengadukan terendam.
- Batas fisik penting (inferred): kelarutan Cu di Sn-Pb pada 250 C jauh di atas 0,08% jika eutektik Cu6Sn5 belum jenuh, jadi dekopperisasi sulfur atau liquation ke ~190-200 C diperlukan untuk Cu <0,08%; angka kelarutan tidak diverifikasi di sini.

---

## 4. Laju pelarutan Cu ke solder Sn-Pb vs suhu

- TIDAK ADA angka um/s untuk 250/300/350/400 C yang berhasil dibaca. Yeh, Song, Lin, J. Electron. Mater. 35 (2006) 978-987 (DOI 10.1007/BF02692557) menguji Cu dan Ag dalam Sn, Sn-37Pb, dll. pada 300, 350, 400 C; kinetika linear dan naik dengan suhu (tesis NCKU pendamping; abstrak). Halaman Springer 303 -> nilai TIDAK TERAKSES.
- Di Maio dan Hunt, Soldering & Surface Mount Technology 21(4), 2009 (https://emerald.com/insight/content/doi/10.1108/09540910910989402/full/html): Sn-Pb dan 7 paduan Pb-free pada 255, 275, 300 C, foil Cu ~36 um (1 oz), laju dihitung dari waktu tembus foil; angka hanya di Gambar 8 (tidak ditabulasi).
- Liang dkk., IPC, "A Study on Copper Dissolution in Liquid Lead Free Solders under Static and Dynamic Conditions" (https://www.electronics.org/system/files/technical_resource/E8%26S08_03.pdf; terbaca penuh via pdftotext): Sn-37Pb hanya diuji pada 245 C sebagai acuan. Laju relatif paduan Pb-free terhadap Sn-Pb 245 C (Tabel 1): SAC305 1,98 / 2,30 / 4,40 / 7,00 pada 245/260/280/300 C; SN100C 0,73 / 1,30 / 2,13 / 3,20; K100LD 0,80 / 1,50 / 2,23 / 3,33. Kutipan: SAC305 "7 times higher dissolution rate at 300 C". Peningkatan suhu memberi faktor hampir konstan 245-280 C. Aliran 12 ft/min menaikkan laju hingga 10x vs statis.
- Dukungan argumen "turunkan suhu tungku": laju naik dengan suhu secara Arrhenius dan karena kelarutan Cu jenuh naik (kutipan IPC Liang dkk.: "higher temperature higher copper dissolution rate"). Perkiraan kuantitatif untuk Sn-Pb (inferred, ekstrapolasi dari rasio paduan Pb-free, BUKAN data Sn-Pb): 300 C bisa 3-7x laju 245 C pada paduan berbasis Sn; faktor untuk Sn-Pb sendiri belum terukur di sumber ini.

---

## 5. Dross solder diperkaya oksida timah

- AIM Solder, "Understanding Solder Dross" (https://www.aimsolder.com/wp-content/uploads/AIMTechnicalPaper_UnderstandingSolderDross.pdf, dibaca via pdftotext): oksida yang terbentuk "primarily tin oxide in most electronic solders" (paragraf pembuka). Tidak ada komposisi numerik.
- Wikipedia "Solder" (via pencarian, tidak dibuka): lapisan oksida solder 60/40: SnO2 di permukaan, di bawahnya SnO dengan Pb tersebar; tidak ada wt%.
- Lucheva, Tsonev, Iliev, "Recycling of lead solder dross using boron containing compounds", Annual of the Univ. of Mining and Geology "St. Ivan Rilski" 53(I), 2010 (https://mgu.bg/wp-content//uploads/2021/10/blccpi.pdf): PDF sebagian rusak (bagian Bulgaria); dari teks terbaca: dross ukuran <1 mm mengandung 74,30% (fraksi logam, kemungkinan) dan "SnO ~22%, PbO 2,5%" serta 59,36% / 40,44% (kemungkinan Sn/Pb pada fraksi logam). Pemetaan angka ke fasa TIDAK pasti (teks rusak) -> LOW confidence. Jika benar: rasio mol Sn:Pb dalam oksida ~ (22/134,7):(2,5/223,2) = 0,163:0,0112 = 14,6:1 vs ~2,6:1 dalam logam (59/118,7 : 40/207,2 = 0,50:0,19) - pengayaan Sn ~5,6x (inferred).
- Paten US 6666370 / lainnya: dross = tetesan logam dalam jaringan oksida; hingga 3/4 atau lebih dross dapat berupa solder terbawa (ringkasan pencarian).
- Penguat termodinamik: lihat bagian 6 (SnO2 jauh lebih stabil dari PbO per mol O2; inferred).
- Pb-rich kettle dross 81,4% Pb, 5,1% Sn (paten, ringkasan pencarian) adalah kasus lain (Sb-bearing kettle), bukan wave solder.

Referensi tambahan tidak terbuka: Henao dkk., Int. J. Miner. Process. 2015, "Metallic tin recovery from wave solder dross".

---

## 6. Data termodinamika 298,15 K

PbO, Al2O3, Cu2O dari NIST-JANAF (tabel .txt resmi, kolom delta-f H, delta-f G, S; kJ/mol dan J/mol/K):

| Spesies | delta-f H (kJ/mol) | delta-f G (kJ/mol) | S (J/mol/K) | Sumber |
|---|---|---|---|---|
| PbO (merah, cr) | -219,409 | -189,283 | 66,316 | https://janaf.nist.gov/tables/O-005.txt |
| PbO (kuning, cr) | -218,062 | -188,647 | 68,701 | https://janaf.nist.gov/tables/O-006.txt |
| alpha-Al2O3 (cr) | -1675,692 | -1582,275 | 50,950 | https://janaf.nist.gov/tables/Al-096.txt |
| Cu2O (cr) | -170,707 | -147,886 | 92,360 | https://janaf.nist.gov/tables/Cu-019.txt |

SnO2, SnO, ZnO: tidak ada tabel di NIST-JANAF online (indeks formula tidak memuatnya). Dipakai CODATA Key Values for Thermodynamics (Cox, Wagman, Medvedev 1984), terbaca via https://www.science.co.il/chemistry/databases/Codata-key-values-for-thermodynamics.pdf dan NIST WebBook (SnO2 dikonfirmasi: https://webbook.nist.gov/cgi/cbook.cgi?ID=C18282105&Units=SI&Mask=2):
| Spesies | delta-f H (kJ/mol) | S (J/mol/K) | delta-f G |
|---|---|---|---|
| SnO2 (tetragonal) | -577,63 +-0,20 | 49,04 +-0,10 | tidak ada di CODATA |
| SnO (tetragonal) | -280,71 +-0,20 | 57,17 +-0,30 | idem |
| ZnO | -350,46 +-0,27 | 43,65 +-0,40 | idem |

delta-f G ZnO/SnO2/SnO untuk garis Ellingham: hitung dari delta-f H dan S unsur (S standar elemen harus diambil dari tabel yang sama; tidak diverifikasi di sini). Nilai delta-f G dari tabel NBS via Scribd (SnO -256,9; SnO2 -519,6; ZnO -318,30 kJ/mol) tidak dapat dikonfirmasi dari sumber primer; pakai hanya sebagai cek silang. Catatan: delta-f H SnO2 ada di literatur dengan nilai berbeda (-580,7), jadi sebutkan kompilasi yang dipakai.

---

## Angka untuk model

| Parameter | Nilai | Rentang | Sumber | Confidence |
|---|---|---|---|---|
| Batas Cu Sn50/60/63 (ISO 9453:2006) | 0,08% | - | ISO 9453:2006 Tabel 2 (iTeh preview) | high (edisi 2006); 2020 tidak diverifikasi |
| Batas Cu ASTM B32 | 0,08% | - | ringkasan OCR via pencarian | low |
| Batas Zn ISO 9453:2006 | 0,001% (10 ppm) | - | ISO 9453:2006 Tabel 2 | medium-high |
| Batas Zn ASTM B32 | 0,005% (50 ppm) | - | ringkasan OCR via pencarian | low |
| Batas Al ISO / ASTM | 0,001% / 0,005% | - | idem | medium / low |
| Batas Fe ISO | 0,02% | - | idem | medium-high |
| Batas Sb ISO / Bi ISO | 0,20% (0,05% grade E) / 0,10% (0,05%) | - | idem | medium-high |
| Batas Cd ISO | 0,002% | - | idem | medium-high |
| Batas As / Ni / Ag / Au / In ISO | 0,03 / 0,01 / 0,10 / 0,05 / 0,10% | - | idem | medium-high |
| Batas JIS Z 3282 | tidak diperoleh | - | - | n/a |
| Rentang Sn Sn50 ISO / ASTM | 49,5-50,5 / 49,5-51,5% | - | ISO 2006; ASTM OCR | medium / low |
| Eutektik Sn-Zn | 8,8% Zn, 198,5-199,5 C | - | IPC E6&S32_01 / US 6936219 (via pencarian) | medium |
| Zn residu setelah SnCl2 | <10 ppm | - | laporan USBM (via pencarian; PDF scan) | low-medium |
| Zn residu setelah NaOH | 13-15 ppm | - | paten US 12202076/12558744 (via pencarian) | low-medium |
| Kelarutan Zn di Sn-Pb 250 C | tidak diperoleh | - | - | n/a |
| S stoikiometri Cu2S | 0,252 kg S/kg Cu | - | hitung dari massa atom | high (inferred, tapi eksak) |
| S aktual | ~130% stoik = ~0,33 kg S/kg Cu | 1,0-1,3x stoik | paten tin-solder (via pencarian) | low-medium |
| Suhu dekopperisasi S | 250 C (Cu2S dominan di <523 K) | 250-300 C | JOM 2026 Chen dkk. (abstrak); AusIMM 1970 (300 C) | medium |
| Cu residu setelah S pada Sn kasar | 0,0024-0,0032% | - | JOM 2026; CN102492861 (abstrak/ringkasan) | medium |
| Sn loss ke dross sulfur | tidak diperoleh | - | - | n/a |
| Laju relatif pelarutan Cu vs suhu (Pb-free, ref Sn-Pb 245 C=1) | SAC305: 1,98/2,30/4,40/7,00 pada 245/260/280/300 C | SN100C 0,73-3,20 | Liang dkk., IPC E8&S08_03, Tabel 1 | high (untuk Pb-free); Sn-Pb sendiri hanya 245 C |
| Laju pelarutan Cu Sn-Pb, um/s | tidak diperoleh | - | Yeh 2006; Di Maio 2009 (angka tidak terakses) | n/a |
| Pengayaan SnO dalam dross | oksida didominasi timah; SnO ~22% vs PbO 2,5% | - | Lucheva 2010 (teks rusak); AIM | low |
| delta-f H298 PbO (merah) | -219,409 kJ/mol | -218,06 (kuning) | NIST-JANAF O-005/O-006 | high |
| delta-f G298 PbO | -189,283 kJ/mol | -188,65 (kuning) | idem | high |
| delta-f H298 Al2O3 (alpha) | -1675,692 kJ/mol | - | NIST-JANAF Al-096 | high |
| delta-f G298 Al2O3 | -1582,275 kJ/mol | - | idem | high |
| delta-f H298 Cu2O | -170,707 kJ/mol | - | NIST-JANAF Cu-019 | high |
| delta-f G298 Cu2O | -147,886 kJ/mol | - | idem | high |
| S298 PbO / Al2O3 / Cu2O | 66,316 / 50,950 / 92,360 J/mol/K | - | JANAF | high |
| delta-f H298 SnO2 / SnO / ZnO | -577,63 / -280,71 / -350,46 kJ/mol | +-0,2-0,3 | CODATA 1984 (science.co.il PDF; WebBook SnO2) | high |
| S298 SnO2 / SnO / ZnO | 49,04 / 57,17 / 43,65 J/mol/K | - | CODATA | high |

## Jawaban inti: apakah L1 (Cu 0,16%, Zn tidak dihilangkan) gagal spek?

Ya, gagal. Cu 0,16% adalah 2x batas 0,08% (ISO 9453 dan ASTM B32); perlu dekopperisasi tambahan (sulfur ~0,3 kg S/kg Cu atau pendinginan/liquation) sampai <0,08%. Zn: batas 0,001% (ISO) / 0,005% (ASTM); karena Zn larut dalam lelehan dan tidak ikut dross padat, Zn sisa pakan (bagian dari 2,1% Zn+Ca+Ni+Fe) hampir pasti melampaui batas kecuali dihilangkan dengan SnCl2 atau NaOH (~10-15 ppm dilaporkan, belum terverifikasi penuh). Komposisi 47,5% Sn juga di luar rentang Sn50 (49,5-50,5%).
