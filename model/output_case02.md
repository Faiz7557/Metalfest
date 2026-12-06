# Output model Case 02 — pemurnian Sn dari solder kasar board TV

> Dihasilkan otomatis oleh `case02_model.py`. Jangan diedit manual; ubah `ASUMSI` lalu jalankan ulang. Semua angka adalah hasil model dengan asumsi di §1, bukan data terukur. L0 = jual solder kasar apa adanya (baseline); seluruh ekonomi bersifat inkremental terhadap L0.

## 1. Tabel asumsi (untuk Lampiran)

| Parameter | Nilai | Satuan | Sumber / status |
|---|---|---|---|
| harga_sn | 40.825 | US$/t | brief, LME cash 24 Nov 2026 |
| harga_pb | 1.786 | US$/t | brief, LME cash 24 Nov 2026 |
| kurs | 18.275 | Rp/US$ | brief |
| tarif_listrik | 1.114,74 | Rp/kWh | brief, golongan I-3/TM; tetap di Q4 2026 (pengumuman PLN) |
| upah_operator | 5.400.000 | Rp/bulan | brief; UMK Kab. Tangerang 2026 Rp5.210.377 (Kepgub Banten 703/2025) |
| bpjs | 0,11 | fraksi gaji | iuran BPJS pemberi kerja: JKK 0,24-1,74% + JKM 0,3% + JHT 3,7% + JP 2% + JKN 4% |
| upah_supervisor | 15.000.000 | Rp/bulan | asumsi tim |
| bulan_gaji | 13 | bulan/tahun | asumsi tim (12 + THR) |
| wacc | 0,12 | - | brief |
| umur | 10 | tahun | brief |
| solder_t_bulan | 7,5 | t/bulan | brief: 300 t board x yield 2,5% |
| x_sn | 0,4339 | fraksi massa | brief, Y2 dengan flux |
| x_pb | 0,4005 | fraksi massa | brief, Y2 dengan flux |
| x_al | 0,0986 | fraksi massa | brief, Y2 dengan flux |
| x_cu | 0,0457 | fraksi massa | brief, Y2 dengan flux |
| x_lain | 0,0214 | fraksi massa | brief, Zn+Ca+Ni+Fe |
| x_ag | 0,0002 | fraksi massa | inferensi; tidak diukur di brief. Sn/Pb umpan 1,08 (< Sn63Pb37) = hampir seluruhnya solder Sn-Pb tanpa Ag; PCB TV CRT 215 g/t Ag (Adie dkk. 2017), USBM RI 8169: 179 ppm di solder 60/40 bekas. Rentang 0-0,15% di Monte Carlo, skenario di §7b |
| harga_ag | 1.607 | US$/kg | US$50/oz, Fortune 30 Okt 2026 (rentang Okt 2026: 50-61) |
| pay_ag_slime | 0,7 | fraksi | asumsi; payable Ag dalam slime S3 dari refiner logam mulia |
| w_v1 | 0 | - | bobot campuran komposisi V1 (0 = Y2 murni); dipakai Monte Carlo |
| s0_al_keluar | 0,95 | fraksi | asumsi; Al logam padat terbawa (kelarutan rendah) |
| s0_cu_keluar | 0,15 | fraksi | asumsi; intermetalik kasar |
| s0_lain_keluar | 0,5 | fraksi | asumsi |
| s0_snpb_ke_skim | 0,03 | fraksi | asumsi; logam basah terbawa skim |
| s0_sweating | 0,7 | fraksi | asumsi; logam skim yang dipulihkan lewat sweating |
| s1_cu_ke_cu6sn5 | 0,966 | fraksi Cu | CALPHAD §3c (96,6% Cu mengendap sebagai Cu6Sn5); sisanya ke Cu2S |
| s1_terbawa | 1,5 | kg lelehan/kg padatan dross | median sumber dross Cu industri (rentang 0,8-2,8 di Monte Carlo): US 4.678.507 (Mount Isa/CSIRO 1987), dross Cu timbal kasar ~50% Pb logam terbawa, Tabel II 47,6% = 0,9-1,0 kg/kg; US 4.033.761 (Asarco 1977), Pb yang dibebaskan dari dross Cu 2,0 (Gbr. 1) dan 2,6-2,8 kg/kg (Contoh 1-2), dross solder Cu-Sn Pb 45% = >=0,8 kg/kg. Analogi: dross sumber berbasis sulfida pada bullion Pb, bukan Cu6Sn5 di Sn-Pb. Lelehan terbawa ikut dipulihkan sebesar s1_dross_pulih |
| s1_sn_per_lain | 1 | kg Sn/kg Zn+Ca+Ni+Fe | asumsi; Fe dan Ni mengikat Sn sebagai FeSn2 (4,25 kg Sn/kg Fe) dan Ni3Sn4 (2,70 kg Sn/kg Ni), Zn dan Ca tidak. Porsi Fe+Ni dalam 'lain' tidak diukur; rentang 0-2 |
| s1_cu_sisa | 0,0016 | fraksi massa | CALPHAD (pycalphad + NIST solder TDB, Kattner 2017): Cu larut di lelehan 52Sn-48Pb setimbang dengan Cu6Sn5 pada 250 C; 0,38% @300 C, 0,86% @350 C (§3c). Tanpa kredit langkah sulfur; Cu sisa ikut crude tin S2 lalu ke slime S3 |
| s1_oksida | 0,01 | fraksi Sn/Pb | asumsi; Sn dan Pb teroksidasi ke dross |
| s1_dross_pulih | 0,4 | fraksi | asumsi; logam Sn-Pb terjebak di dross OKSIDA yang dipulihkan (pressing/sweating 40-70%); Sn di Cu6Sn5 tidak pulih dengan cara ini |
| dross_b3 | 0 | 0/1 | skenario: 1 = dross S1 diserahkan ke pengelola limbah B3 berizin (kredit 0 + biaya_b3), 0 = dijual ke smelter berizin dengan kredit pay_dross_sn (base) |
| biaya_b3 | 4.900 | Rp/kg dross | pengolahan minimal Rp4.000/kg (Menteri LH, 13 Agu 2026, kemenlh.go.id) + angkut Rp600-1.200/kg (Bisnis.com, Jan 2023); catatan riset tim, perlu penawaran PPLI. Massa dross = logam saja (reagen tidak dihitung), jadi biaya ini batas bawah |
| s1_pulih_skenario | 1 | 0/1/2 | pemulihan logam dari dross S1: 0 = tanpa unit pemulihan (s1_dross_pulih); 1 = skenario a, pemisahan solder-dross (rute usulan); 2 = skenario b, perlakuan natrium sulfida (Asarco, opsi lanjutan) |
| s1_pulih_a | 0,8 | fraksi | skenario a: US 6.666.370 (Speedline 2003), 'solder recovery rates of 80-90%' dari campuran solder-dross; dipakai batas bawah. Berlaku untuk lelehan terbawa dan logam di dross oksida |
| capex_pulih_a | 12.500 | US$ | skenario a: listing mesin pemulih dross solder US$4.980 (Alibaba, cuplikan pencarian) x 2,5 terpasang, sama dengan faktor tungku S2 |
| s1_pulih_b | 0,94 | fraksi | skenario b: US 4.033.761 (Asarco 1977) Contoh 1, 10.695 lb Pb dibebaskan dari 11.322 lb Pb di dross Cu (94%), Na2S pada 1.100 F (593 C) dalam kettle besi tuang. Hanya lelehan terbawa; oksida tetap pada s1_dross_pulih. Sn terikat Cu6Sn5 tidak dikredit (Contoh 3 dross solder memindahkan sebagian besar Sn ke logam, tetapi neracanya tidak menutup) |
| na2s_per_kg | 0,195 | kg Na2S basah/kg dross | US 4.033.761 Contoh 3: 4.000 lb Na2S (40% air) untuk 20.485 lb dross solder |
| harga_na2s | 518 | US$/t | harga ekspor Na2S AS Nov 2025 (Intratec, cuplikan); Tiongkok Des 2026 2.700 CNY/t (Guidechem, cuplikan) |
| kwh_per_kg_b | 0,25 | kWh/kg dross | pemanasan dross 25 -> 593 C, cp ~0,4 kJ/kg.K, efisiensi kettle 0,25 (sama dengan eta_kettle); perkiraan tim |
| capex_pulih_b | 40.000 | US$ | asumsi tim tanpa sumber: kettle besi tuang kedua + pembakar + kap hisap, ~1/3 CAPEX S0-S1; rentang 20-80 rb di tornado |
| pay_dross_sn | 0,11 | fraksi LME | dikalibrasi ke harga lapak dross solder US$1,10/lb = US$2,43/kg (Rockaway Recycling, NJ, AS, 6 Des 2026): pada base, kredit per kg dross S1 = US$2,4. Dross diserahkan ke pemanfaat limbah B3 berizin (PP 22/2021 Pasal 297). Pembanding tidak setara: dross lapak berupa oksida, dross S1 kaya Cu6Sn5. Rentang 0-40% di Monte Carlo |
| s2_sn_kondensat | 0,0073 | fraksi massa | industri CN101570827B tahap 1 (20 t, 0,5 Pa, 1.100-1.150 C): 0,61-0,85% Sn di kondensat Pb; Kong 2012 (lab): 0,052-0,085%; kesetimbangan MIVM ~0,02-0,1% |
| s2_pb_di_crude | 0,01 | fraksi massa | target; titik industri Metallo (US 11.839.938): crude Sn ~1% Pb pada 982 C dan 1,2 Pa; rentang paten 0,6-10%. MIVM kesetimbangan memberi 0,65% di titik itu |
| s2_dt_industri | 29 | K | titik desain = titik industri Metallo 982 C, 1,2 Pa (US 11.839.938), yaitu suhu kesetimbangan MIVM untuk 1% Pb (953 C) + 29 K. Koreksi 185-323 K dari CN101570827B (paduan ber-Sb 6-13%) hanya dipakai sebagai batas atas Monte Carlo (§3b) |
| s2_p | 1,2 | Pa | titik industri Metallo (US 11.839.938); tungku industri Tiongkok 0,1-0,5 Pa (CN101570827B, Jia dkk. 2013). Listing CHMM (10-30 Pa) tidak mencapai ini, karena itu rentang CAPEX dilebarkan |
| s3_sn_ke_katoda | 0,975 | fraksi | asumsi setelah anode scrap didaur ulang |
| t_leleh | 623 | K | suhu kettle S0-S1 (350 C, batas atas liquation) |
| eta_kettle | 0,25 | fraksi | asumsi; efisiensi termal kettle terbuka |
| eta_vdf | 0,275 | fraksi | dikalibrasi ke ~600 kWh/t, konsumsi rata-rata tungku vakum Pb-Sn industri >10 t/hari (Jia, Yang, Liu, Trans. Nonferrous Met. Soc. China 23(6), 2013), pada suhu desain S2; rentang 480 (vendor) - 950 (spes. CHMM) di Monte Carlo |
| v_sel | 0,35 | V | GB50919-2013: 0,2-0,4 V, umumnya 0,35 V (praktik pabrik Sn Tiongkok, cuplikan) |
| ce_er | 0,85 | fraksi | GB50919-2013: CE 80-85% di pabrik Tiongkok; desain Mysteel 96% |
| eta_rect | 0,95 | fraksi | asumsi; efisiensi rectifier |
| ef_grid | 0,87 | t CO2/MWh | combined margin JAMALI (Kepmen ESDM 163.K/2021, sekunder; belum terverifikasi ke dokumen resmi) |
| p0 | 0,55 | fraksi LME | asumsi, belum ada kuotasi pembeli untuk REMIND. Blog dealer solder Shenzhen: dross 85% Sn dibayar ~80% nilai Sn; umpan REMIND lebih kotor (Al 10%, Cu 4,6%) -> base 55%. Rentang 40-90% di Monte Carlo agar mencakup kemungkinan REMIND sudah menerima di atas ambang kelayakan |
| d_pay | 0 | poin | geser payable Sn semua level bersama (tornado) |
| d_pay_L1 | 0 | poin | geser payable Sn L1 saja (Monte Carlo, acak bebas per level) |
| d_pay_L2 | 0 | poin | geser payable Sn L2 saja (Monte Carlo, acak bebas per level) |
| d_pay_L3 | 0 | poin | geser payable Sn L3 saja (Monte Carlo, acak bebas per level) |
| pen_pb | 1 | poin payable / 1% Pb | asumsi; potongan payable Sn crude tin L2 per 1% Pb di atas 1%, tanpa kuotasi pembeli |
| m_capex | 1 | x | pengali CAPEX (Monte Carlo/tornado); estimasi kelas rendah, rentang 0,5-2 |
| eksp_capex | 0,6 | - | aturan six-tenths untuk CAPEX S0-S1 dan S3 terhadap skala (basis 7,5 t solder/bulan). CAPEX tungku S2 tetap: satu tungku baru jenuh di ~236 t solder/bulan (§4b) |
| eksp_operator | 0,25 | - | asumsi; jumlah operator sebanding skala^0,25 (basis 7,5 t solder/bulan) |
| ramp | 1 | 0/1 | 1 = tahun 1 memakai masa naik produksi per level (LEVEL ramp1), 0 = penuh sejak tahun 1 |
| m_opex | 1 | x | pengali OPEX tetap (Monte Carlo/tornado) |
| rawat | 0,05 | fraksi CAPEX/tahun | asumsi buku teks |
| pajak | 0,22 | fraksi | PPh badan, UU 7/2021 (HPP) |
| susut_tahun | 16 | tahun | garis lurus; PMK 72/2023 Pasal 2 & 4: harta tidak tercantum di Lampiran = Kelompok 3 (16 th). Lampiran (scan) belum dicek per jenis mesin; Kelompok 2 (8 th) di tornado |
| modal_kerja_bulan | 1 | bulan | asumsi; Sn dalam proses ditahan 1 bulan, dinilai pada payable L0 |
| s2_kapasitas | 6 | t paduan/hari | satu listing penjual (CHMM, Alibaba); penjual lain menawarkan unit 5-100 kg/batch (Henan Dming) dan 5-10 t/hari (situs CHMM) |
| s2_daya_kw | 100 | kW | spesifikasi CHMM unit Pb-Sn 5-10 t/hari |
| s2_jam_panas | 6 | jam | asumsi; pemanasan dari dingin ke suhu operasi pada daya penuh (rentang 4-10 jam) |
| s2_kru_bersama | 0 | 0/1 | skenario: 1 = S2 dijalankan operator L1 dengan lembur, tanpa 2 operator tetap |
| jam_kerja_bulan | 173 | jam | Kepmenakertrans 102/2004: upah sejam = 1/173 upah sebulan |
| faktor_lembur | 2 | x | Kepmenakertrans 102/2004: jam lembur ke-1 1,5x, berikutnya 2x |

| Level | Produk | Payable Sn | Payable Pb | CAPEX kumulatif (US$) | Operator | Supervisor | Lab + K3 + B3 (US$/th) | OPEX variabel (US$/t umpan) |
|---|---|---|---|---|---|---|---|---|
| L1 | Paduan Sn-Pb bersih (S0-S1) | 85% | 60% | 120.000 | 4 | 1 | 33.000 | 52 |
| L2 | Crude tin ~99% + kondensat Pb (S0-S2) | 93% | 70% | 320.000 | 6 | 1 | 39.000 | 89 |
| L3 | Katoda Sn >=99,9% (S0-S3) | 98% | 70% | 620.000 | 9 | 2 | 51.000 | 165 |

Sumber level: payable Sn: inferensi tangga harga SMM; TC konsentrat Sn Tiongkok Apr 2026 = 3,3-4,4% nilai logam mendukung 93-98%. Payable Pb kondensat: 70% (lapak AS soft lead 52-65% LME, metalcharts 3 Des 2026; kondensat ~99% Pb lebih bersih). CAPEX L2: tungku vakum Pb-Sn 6 t/hari US$50 rb FOB (listing CHMM, Des 2026) x ~2,5 terpasang + L1; six-tenths tidak berlaku di bawah ~5 t/hari, jadi tungku dijalankan kampanye. L1 & L3: asumsi tim (L3 seorde dengan TEA hidrometalurgi DES 1.000 t/th US$0,9-1,3 juta setelah six-tenths).

## 2. Neraca massa per bulan (7,5 t solder; logam saja, kg)

| Aliran | Total | Sn | Pb | Al | Cu | Lain | Ag (skenario) | Kadar Sn |
|---|---|---|---|---|---|---|---|---|
| umpan | 7.500 | 3.253 | 3.003 | 739 | 343 | 160 | 1,5 | 43,38% |
| skim_S0 | 890 | 29 | 27 | 702 | 51 | 80 | 0,0 | 3,29% |
| dross_S1 | 1.186 | 650 | 136 | 37 | 283 | 80 | 0,1 | 54,84% |
| paduan_S1 | 5.424 | 2.574 | 2.840 | 0 | 9 | 0 | 1,4 | 47,45% |
| kondensat_S2 | 2.835 | 21 | 2.814 | 0 | 0 | 0 | 0,0 | 0,73% |
| crude_S2 | 2.589 | 2.553 | 26 | 0 | 9 | 0 | 1,4 | 98,61% |
| katoda_S3 | 2.489 | 2.489 | 0 | 0 | 0 | 0 | 0,0 | 100,00% |
| slime_S3 | 100 | 64 | 26 | 0 | 9 | 0 | 1,4 | 64,01% |

Penutupan neraca rute penuh: masuk 7.500 kg, keluar 7.500 kg. Slime S3: Pb sebagai PbSO4 ≈ 38 kg + Sn 64 kg (slime + bleed elektrolit). Reagen (NaOH, S, O) tidak dihitung. Pengotor katoda tidak dimodelkan (kadar 100% di tabel hanya artefak); targetnya ≥99,9% Sn.

## 3. Recovery dan kemurnian per tahap

| Tahap | Recovery Sn kumulatif | Produk | Kadar Sn produk |
|---|---|---|---|
| S0 liquation | 99,1% | lelehan bebas Al | – |
| S1 drossing | 79,1% | paduan Sn-Pb bersih | 47,5% |
| S2 distilasi vakum | 78,5% | crude tin | 98,61% |
| S3 elektrorefining | 76,5% | katoda Sn | target ≥99,90 (Pb ≤0,050) |

Spesifikasi LME (BS EN 610): Sn ≥99,85%, Pb ≤0,050%, Cu ≤0,050%. Crude tin S2 (1,0% Pb) belum memenuhi; hanya L3 yang menargetkan spesifikasi ini.

Kehilangan Sn terbesar ada di dross S1: tanpa pemulihan dross, Cu6Sn5, intermetalik Fe/Ni, oksida, dan lelehan terbawa mengunci 1.239 kg Sn/bulan (38,1% Sn umpan). Tanpa unit pemulihan (pengepresan 40%) sisa 945 kg; dengan pemisahan solder-dross rute usulan (80%) sisa 650 kg.

## 3b. Termodinamika distilasi vakum S2 (MIVM)

Koefisien aktivitas Pb-Sn dari MIVM dengan parameter Gao dkk. 2018 (JMM 54B, Tabel 5), tekanan uap dari Dai & Yang 2000 (Tabel 9 paper yang sama). Validasi: γ terhitung mereproduksi Tabel 6 paper dalam 0,5%.

| Suhu | γ_Pb | γ_Sn | β_Pb (umpan S2) | Pb residu @2 Pa | @5 Pa | @10 Pa |
|---|---|---|---|---|---|---|
| 1173 K (900 °C) | 1,639 | 1,090 | 4,54e+04 | 3,76% | 9,38% | 18,76% |
| 1223 K (950 °C) | 1,621 | 1,092 | 2,80e+04 | 1,74% | 4,35% | 8,70% |
| 1273 K (1000 °C) | 1,604 | 1,094 | 1,78e+04 | 0,85% | 2,14% | 4,29% |
| 1323 K (1050 °C) | 1,587 | 1,095 | 1,18e+04 | 0,44% | 1,11% | 2,23% |
| 1373 K (1100 °C) | 1,570 | 1,096 | 7,97e+03 | 0,23% | 0,60% | 1,22% |

β_Pb = γ_Pb·p*_Pb / (γ_Sn·p*_Sn) ≫ 1: Pb terkonsentrasi di uap, Sn di residu. Pb residu = komposisi kesetimbangan (garis gelembung) pada suhu dan tekanan itu.

| Tekanan | Pb 5% | Pb 1% | Pb 0,1% | Pb 0,05% (LME) |
|---|---|---|---|---|
| 1,2 Pa | 1126 K (853 °C) | 1226 K (953 °C) | 1394 K (1121 °C) | 1437 K (1164 °C) |
| 2 Pa | 1156 K (883 °C) | 1262 K (989 °C) | 1436 K (1163 °C) | 1479 K (1206 °C) |
| 5 Pa | 1214 K (941 °C) | 1331 K (1058 °C) | 1517 K (1244 °C) | 1555 K (1282 °C) |
| 10 Pa | 1262 K (989 °C) | 1390 K (1117 °C) | 1581 K (1308 °C) | 1615 K (1342 °C) |

Suhu minimum agar residu mencapai target Pb. Pembanding industri: 982 °C, 1,2 Pa menghasilkan crude Sn 0,6–10% Pb (US 11.839.938). Model memprediksi <1% Pb pada kondisi itu, setara batas bawah rentang paten; residu nyata lebih tinggi karena kesetimbangan tidak tercapai penuh dalam waktu tinggal. Pada 1,2 Pa, Sn murni mendidih pada 1508 K, sehingga Pb 0,05% hanya tercapai dekat suhu itu (penguapan Sn tinggi). Inilah dasar termodinamika mengapa spesifikasi LME butuh S3 (elektrorefining), bukan distilasi satu tahap.

Batas termodinamika S2: **1,2 Pa, ≥1226 K (953 °C)** untuk crude Sn 1,0% Pb. Distilasi batch kesetimbangan (Rayleigh) pada suhu ini menahan 99,987% Sn di residu dengan kondensat 0,012% Sn. Catatan: suhu gelembung terhitung 40–175 K di bawah suhu munculnya uap pada eksperimen Gao 2018, jadi suhu di tabel adalah batas bawah.

**Uji MIVM terhadap data industri (CN101570827B, umpan 20 t, waktu tinggal 15–20 menit)**

| Tahap | Kondisi pabrik | Pb crude terukur | Pb kesetimbangan MIVM | Suhu lebih yang dibutuhkan pabrik (ΔT) |
|---|---|---|---|---|
| Tahap 1 | 0,5 Pa, 1.100–1.150 °C | 2,940%–3,300% | 0,015%–0,047% | 266–323 K |
| Tahap 2 | 0,1 Pa, 1.200–1.250 °C | 0,028%–0,035% | <0,001% | 185–248 K |

Pabrik CN101570827B menyisakan Pb 10–100× di atas kesetimbangan, tetapi umpannya paduan ber-Sb (Sb 6–13%), sehingga koreksi 185–323 K itu tidak dipakai sebagai titik desain. Titik desain mengikuti titik industri Metallo untuk paduan Sn-Pb (US 11.839.938: 982 °C, 1,2 Pa, crude Sn ~1% Pb), yaitu ΔT = 29 K di atas kesetimbangan MIVM; MIVM memberi 0,65% Pb pada titik itu. **Suhu operasi S2 ≈ 982 °C** pada 1,2 Pa dipakai di neraca energi §4; Monte Carlo merentang ΔT 0–323 K (kesetimbangan sampai koreksi paten CN sebagai batas atas). Satu lintasan industri tidak selalu mencapai 1% Pb: uji kontinu Jia dkk. 2013 pada 950 °C menurunkan Pb 77,99% menjadi 8%; risiko ini diuji lewat Pb crude 0,6–3% dengan potongan payable (pen_pb). Sn di kondensat memakai data industri tahap 1 (0,73%, rentang 0,61–0,85%), bukan kesetimbangan (0,012%) atau Kong 2012 (0,052–0,085%, skala lab), karena percikan dan entrainment pada throughput industri.

## 3c. Kelarutan Cu di lelehan S1 (CALPHAD)

Cu sisa di lelehan setelah intermetalik Cu-Sn mengendap, komposisi lelehan setelah S0 (Sn 3.224, Pb 2.976, Cu 291 kg/bulan; Cu 4,5% berat). pycalphad 0.12.0 + NIST solder TDB (Kattner, 2017), fasa LIQUID + intermetalik Cu-Sn + BCT_A5; FCC_A1 dikeluarkan karena solver menggabungkan FCC kaya Cu dan kaya Pb menjadi satu komposisi tak fisik (Pb 53% + Cu 10%), sedangkan solder 52Sn-48Pb sudah cair penuh di atas ~215 °C. Semua cek neraca pycalphad lolos.

| Suhu drossing | Fasa padat setimbang | Cu di lelehan (% berat) | Cu sisa (kg/bulan) |
|---|---|---|---|
| 250 °C | Cu6Sn5 | 0,16 | 10 |
| 275 °C | Cu6Sn5 | 0,25 | 16 |
| 300 °C | Cu6Sn5 | 0,38 | 23 |
| 325 °C | Cu6Sn5 | 0,55 | 35 |
| 350 °C | Cu3Sn | 0,86 | 54 |
| 400 °C | Cu3Sn | 1,50 | 94 |

Validasi: biner Cu-Sn dengan database yang sama memberi Cu cair 0,89% pada 227 °C, sesuai eutektik Sn-0,9Cu. Implikasi: drossing Cu6Sn5 dijalankan dekat liquidus (~250 °C), bukan pada suhu liquation 350 °C; pada 350 °C Cu sisa 5× lebih besar. Cu sisa tidak menguap di S2, terbawa ke crude tin (0,34% Cu) lalu ke slime S3. Kredit langkah sulfur (Cu2S) untuk menurunkan Cu lebih jauh belum dihitung (rentang 0,05–0,86% di Monte Carlo).

## 4. Energi dan emisi (per tahun)

| Tahap | Basis | Teoretis (kWh/t) | Efisiensi | Model (kWh/t) | Pembanding (kWh/t) | kWh/tahun | Biaya listrik (US$/tahun) |
|---|---|---|---|---|---|---|---|
| S0-S1 pelelehan | t umpan | 34,2 | 25% | 137 | – | 12.316 | 751 |
| S2 distilasi vakum | t paduan S1 | 164,1 | 28% | 597 | ~600 (tungku industri >10 t/hari, Jia dkk. 2013); 480 vendor; ≤950 spes. CHMM; 792–850 dua tahap (CN101570827B) | 38.843 | 2.369 |
| S3 elektrorefining | t katoda | 158,0 | 81% | 196 | 180–220 DC (desain Mysteel, elektrolit asam); 151 (OneMine) | 5.846 | 357 |

Teoretis: S0-S1 = panas sensibel + lebur umpan 25 → 350 °C; S2 = panas paduan 350 → 982 °C (suhu operasi realistis §3b = MIVM + ΔT industri) + penguapan kondensat (ΔH_uap Pb 183,6 kJ/mol dari persamaan tekanan uap); S3 = 451,6 Ah/kg Sn × 0,35 V. Selisih terhadap pembanding: S2 -1% terhadap uji industri 600 (η_vdf dikalibrasi ke sana), S3 -2% terhadap titik tengah 200. Biaya listrik total US$38,6/t umpan (L3), dihitung langsung di OPEX (bukan lagi bagian OPEX variabel tetap), sehingga ketidakpastian η_vdf, V_sel, dan CE ikut ke NPV. Bila kettle S0-S1 berbahan bakar LPG (Rp46.190/kg, ~US$58/MMBtu) alih-alih listrik, biaya S0-S1 naik ~3×, tetapi hanya ~US$1.686/th. Bila lelehan datang panas dari tungku pembongkaran board (ST1), energi S0-S1 (12.316 kWh/th) dapat dihemat sebagian besar.


| Level | Listrik (kWh/th) | Emisi proses tambahan (t CO2/th) | Intensitas (kWh/t Sn jual) | Intensitas (t CO2/t Sn jual) | Sn+Pb umpan ke produk jual |
|---|---|---|---|---|---|
| L1 | 12.316 | 10,7 | 399 | 0,35 | 86,5% |
| L2 | 72.759 | 63,3 | 2.375 | 2,07 | 85,8% |
| L3 | 78.605 | 68,4 | 2.632 | 2,29 | 84,8% |

Emisi dihitung tambahan terhadap L0 dan hanya dari listrik (EF jaringan 0,87 t CO2/MWh, belum terverifikasi ke dokumen resmi). Tidak ada klaim emisi Sn primer terhindar: pada L0 solder kasar juga didaur ulang oleh pembelinya, sehingga penggantian Sn primer bukan dampak proyek ini. Kolom terakhir adalah indikator sirkularitas: porsi Sn+Pb umpan yang keluar sebagai produk jual, bukan residu B3. Listrik L2/L3 sudah termasuk start-up kampanye §4b.

## 4b. Operasi kampanye tungku vakum S2 (7,5 t solder/bulan)

| Besaran | Nilai |
|---|---|
| Paduan S1 ke S2 | 5,42 t/bulan (178 kg/hari) |
| Kapasitas tungku (satu listing penjual) | 6 t/hari, 100 kW |
| Utilisasi tungku | 3,0% |
| Kampanye optimum (EOQ) | 3 kali/bulan, tungku dipanaskan dari dingin tiap kampanye |
| Durasi per kampanye | 6 jam pemanasan + 7,2 jam distilasi + pendinginan |
| Energi start-up | 21.600 kWh/th (56% dari energi distilasi) |
| Energi S2 efektif (distilasi + start-up) | 929 kWh/t paduan (pembanding: 792–850 paten, ≤950 spes. CHMM) |
| Stok paduan menunggu kampanye | 5,1 hari rata-rata, modal kerja +US$12.175 |
| Biaya kampanye (start-up + modal stok) | US$2.779/th |

Menahan tungku tetap panas di antara kampanye lebih boros: daya tahan ~30% × 100 kW × 720 jam ≈ 21.600 kWh/bulan (12× energi start-up). Biaya per jumlah kampanye per bulan:

| Kampanye/bulan | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Biaya (US$/th) | 4.822 | 3.070 | 2.779 | 2.852 | 3.073 | 3.366 |

Kurva datar di sekitar optimum: 2–4 kampanye/bulan berbeda ≤ US$291/th, jadi jadwal bisa mengikuti shift kerja. Skenario kru bersama: S2 dijalankan operator L1 dengan lembur (2 kampanye/bulan, lembur US$2.762/th) alih-alih 2 operator tetap. NPV L2 US$0,67 → 0,69 juta, L3 US$0,35 → 0,37 juta. Base case tetap memakai 2 operator tetap S2 karena tungku vakum bersuhu ~1.240 °C dan uap Pb butuh operator terlatih K3.

| t solder/bulan | Utilisasi tungku | Kampanye/bulan | Jam distilasi/kampanye |
|---|---|---|---|
| 7,5 | 3,0% | 3 | 7,2 |
| 15,0 | 5,9% | 4 | 10,8 |
| 30,0 | 11,9% | 6 | 14,5 |
| 60,0 | 23,8% | 9 | 19,3 |

Tungku 6 t/hari baru jenuh pada ~252 t solder/bulan. Kapasitas menganggur >90% pada skala REMIND adalah peluang: jasa toll refining solder/dross untuk recycler dan pabrik solder lain tanpa CAPEX tambahan untuk S2 (belum dihitung sebagai pendapatan).

## 5. Tekno-ekonomi base case (7,5 t solder/bulan, p0 = 55%)

| Level | Recovery Sn | CAPEX (US$) | Modal kerja (US$) | ΔPendapatan (US$/th) | OPEX (US$/th) | ΔEBITDA (US$/th) | NPV₁₀ sebelum pajak (US$) | NPV₁₀ setelah pajak (US$) | IRR setelah pajak | Payback (th) | OPEX/kg Sn (US$) | Biaya terlevelisasi/kg Sn (US$) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L1 | 79,1% | 132.500 | 73.048 | 266.687 | 73.956 | 192.732 | 956.476 | 614.074 | 60% | 1,8 | 2,39 | 3,15 |
| L2 | 78,5% | 332.500 | 85.223 | 363.824 | 105.500 | 258.324 | 1.127.086 | 665.920 | 39% | 2,7 | 3,44 | 5,36 |
| L3 | 76,5% | 632.500 | 85.223 | 414.861 | 164.333 | 250.528 | 783.042 | 348.923 | 21% | 4,2 | 5,50 | 9,25 |

Setelah pajak: PPh 22%, susut garis lurus 16 tahun (nilai buku sisa dibebankan di tahun 10), modal kerja 1 bulan pendapatan L0 (keluar tahun 0, pulih tahun 10). Analisis inkremental: rugi fiskal tahun awal dianggap mengurangi pajak grup REMIND. Semua NPV di §6–§10 adalah NPV setelah pajak.


**Skenario dross S1 sebagai limbah B3** (kredit 0, biaya 4.900 Rp/kg dross, 1.186 kg dross/bulan):

| Level | Kredit dross base (US$/th) | Biaya B3 (US$/th) | NPV base (US$ juta) | NPV dross B3 (US$ juta) | IRR dross B3 | Payback dross B3 (th) |
|---|---|---|---|---|---|---|
| L1 | 35.048 | 3.816 | 0,61 | 0,46 | 49% | 2,2 |
| L2 | 35.048 | 3.816 | 0,67 | 0,51 | 34% | 3,0 |
| L3 | 35.048 | 3.816 | 0,35 | 0,20 | 17% | 4,8 |

Level optimum skenario dross B3: **L2** (NPV US$0,51 juta).


**Skenario pemulihan logam dari dross S1** (kebaruan; rute usulan = a; tanpa unit pemulihan = pengepresan 40%):

| Skenario | Dross | Rec. Sn L1 | Rec. Sn L2 | NPV L1 | NPV L2 | NPV L3 | Terbaik @7,5 t | Ambang p0 L1 | Ambang p0 L2 | Silang L1-L2 (t) | Terbaik @4,4 t | Ambang p0 L1 @4,4 t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tanpa unit pemulihan | dijual | 70,1% | 69,5% | 0,18 | 0,20 | -0,13 | L2 | 57,8% | 58,2% | 7,0 | L0 | 54,8% |
| Tanpa unit pemulihan | B3 | 70,1% | 69,5% | -0,05 | -0,02 | -0,35 | L0 | 54,3% | 54,7% | 6,8 | L0 | 51,3% |
| a. Pemisahan solder-dross (80%), usulan | dijual | 79,1% | 78,5% | 0,61 | 0,67 | 0,35 | L2 | 64,4% | 65,4% | 6,3 | L1 | 61,4% |
| a. Pemisahan solder-dross (80%), usulan | B3 | 79,1% | 78,5% | 0,46 | 0,51 | 0,20 | L2 | 62,0% | 63,0% | 6,2 | L1 | 59,0% |
| b. Natrium sulfida (94% lelehan terbawa) | dijual | 81,7% | 81,1% | 0,70 | 0,77 | 0,45 | L2 | 65,7% | 67,0% | 6,1 | L1 | 62,6% |
| b. Natrium sulfida (94% lelehan terbawa) | B3 | 81,7% | 81,1% | 0,57 | 0,63 | 0,32 | L2 | 63,6% | 64,9% | 6,0 | L1 | 60,5% |

NPV dalam US$ juta. 4,4 t solder/bulan = skala realistis REMIND (~175 t e-waste/bulan semua jenis, yield 2,5%). CAPEX pemulihan: a US$12.500 (listing), b US$40.000 (asumsi tim). Skenario b: reagen 0,195 kg Na2S/kg dross pada US$518/t + pemanasan 0,25 kWh/kg. Sn terikat Cu6Sn5 tidak dikredit di kedua skenario.


Level optimum base case: **L2** (NPV US$0,67 juta). Nilai 10 poin payable Sn ≈ US$159.378/tahun.

## 5b. Arus kas inkremental per tahun, level L2 (US$, setelah pajak)

| Tahun | CAPEX | Modal kerja | ΔEBITDA | Susut | Pajak | Arus kas | Kumulatif | Nilai kini @12% |
|---|---|---|---|---|---|---|---|---|
| 0 | -332.500 | -85.223 | 0 | 0 | – | -417.723 | -417.723 | -417.723 |
| 1 | – | – | 90.413 | 20.781 | -15.319 | 75.094 | -342.629 | 67.048 |
| 2 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | -136.564 | 164.273 |
| 3 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 69.500 | 146.672 |
| 4 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 275.564 | 130.958 |
| 5 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 481.628 | 116.926 |
| 6 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 687.693 | 104.399 |
| 7 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 893.757 | 93.213 |
| 8 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 1.099.821 | 83.226 |
| 9 | – | – | 258.324 | 20.781 | -52.259 | 206.064 | 1.305.885 | 74.309 |
| 10 | – | 85.223 | 258.324 | 145.469 | -24.828 | 318.718 | 1.624.604 | 102.619 |

ΔEBITDA = ΔPendapatan − OPEX = US$363.824 − US$105.500 per tahun (harga dan volume datar, tanpa eskalasi). Tahun 1 hanya 35% karena masa naik produksi (L1 50%, L2 35%, L3 25%; peta jalan Lampiran L). Pajak bertanda negatif = arus kas keluar; pajak tahun 10 lebih kecil karena nilai buku sisa dibebankan. Jumlah nilai kini = NPV US$665.920.

| Level (US$ rb) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L1 | -206 | 77 | 152 | 152 | 152 | 152 | 152 | 152 | 152 | 152 | 236 |
| L2 | -418 | 75 | 206 | 206 | 206 | 206 | 206 | 206 | 206 | 206 | 319 |
| L3 | -718 | 58 | 204 | 204 | 204 | 204 | 204 | 204 | 204 | 204 | 342 |

## 6. Ambang p0: payable solder kasar saat ini di mana NPV = 0 (7,5 t/bulan)

| Level | Ambang p0 (dross dijual) | Ambang p0 (dross B3) |
|---|---|---|
| L1 | 64,4% | 62,0% |
| L2 | 65,4% | 63,0% |
| L3 | 60,6% | 58,2% |

Bila REMIND saat ini sudah menerima payable di atas ambang, level itu tidak layak pada skala ini.

**Selisih payable impas antarlevel.** Payable Sn 85/93/98% adalah asumsi tanpa kuotasi pembeli. Keunggulan satu level atas level lain hanya bertahan bila selisih payable-nya minimal sebesar ini:

| Pasangan | Selisih asumsi | Impas @5 t | Impas @7,5 t | Impas @15 t | Impas @30 t |
|---|---|---|---|---|---|
| L2 vs L1 | 8,0 poin | 9,6 poin | 7,0 poin | 4,2 poin | 2,8 poin |
| L3 vs L2 | 5,0 poin | 6,5 poin | 6,5 poin | 6,5 poin | 6,5 poin |

Aturan keputusan: bangun tungku S2 hanya bila kuotasi tertulis pembeli untuk crude tin dan paduan L1 berselisih minimal sebesar angka impas pada skala operasi.

## 7. Titik silang skala (p0 base)

| Kondisi | Skala (t solder/bulan) | Rentang (eksponen CAPEX 0,5–0,7) | Setara board (t/bulan, yield 2,5%) |
|---|---|---|---|
| L2 melampaui L1 | 6,3 | 6,3–6,3 | 251 |
| L3 melampaui L2 | 76,8 | 53,4–140,0 | 3.072 |
| L3 melampaui L1 | 14,4 | 13,7–15,2 | 575 |

CAPEX S0–S1 dan S3 serta jumlah operator ikut skala (§1: eksp_capex, eksp_operator); tungku S2 tidak. Skala 7,5 t adalah skenario brief (300 t board/bulan). REMIND melaporkan ~175 t e-waste/bulan semua jenis (§12), sehingga tonase board TV sebenarnya kemungkinan di bawah 300 t; pada skala di bawah titik silang L1–L2, model memilih L1.


Titik silang L2–L3 tidak bergantung p0 (p0 saling meniadakan), tetapi sangat peka terhadap selisih recovery Sn L2 vs L3 (kini 2,0 poin):

- Sn ke katoda 98,5%: L3 melampaui L2 di 41,8 t solder/bulan.
- Sn ke katoda 97,5%: L3 melampaui L2 di 76,8 t solder/bulan.
- Sn ke katoda 96,0%: L3 melampaui L2 di 354,6 t solder/bulan.

## 7b. Unsur minor yang tidak diukur brief (Ag, Sb, Bi, As)

| Ag di umpan | Kredit Ag slime L3 (US$/th) | NPV L3 @7,5 t (US$ juta) | Level terbaik @7,5 t | L3 melampaui L2 (t solder/bulan) |
|---|---|---|---|---|
| 0,00% | 0 | 0,27 | L2 | 389,9 |
| 0,02% | 19.145 | 0,35 | L2 | 76,8 |
| 0,05% | 47.848 | 0,46 | L2 | 23,1 |
| 0,15% | 143.409 | 0,83 | L3 | 4,4 |
| 0,30% | 286.413 | 1,38 | L3 | 1,6 |

Ag tidak menguap di S2 sehingga tetap di crude tin (L2, tidak dibayar) dan baru terpisah ke slime di S3. Harga Ag US$1.607/kg, payable slime 70%. Kadar Ag menggeser titik silang L2–L3, jadi assay Ag adalah informasi yang menentukan keputusan, bukan sekadar pelengkap. Base 0,02% adalah inferensi: Sn/Pb umpan 1,08 (di bawah Sn63Pb37 = 1,70) berarti umpan hampir seluruhnya solder Sn-Pb tanpa Ag; solder 60/40 bekas mengandung 179 ppm Ag (USBM RI 8169) dan PCB TV CRT 215 g/t Ag total (Adie dkk. 2017, sebagian besar di komponen). Ag 0,3% butuh ≥10% solder SAC305, tidak konsisten dengan rasio Sn/Pb terukur.

| Skala (t solder/bulan) | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|---|
| Ag minimum agar L3 > L2 | 0,218% | 0,137% | 0,105% | 0,067% | 0,042% |

Aturan keputusan: assay Ag pada solder; bila kadarnya di atas ambang pada skala operasi, bangun S3 (L3); bila di bawah, berhenti di L2. Ambang dihitung pada p0 base (titik silang L2–L3 tidak bergantung p0).

| Unsur | Batas LME (BS EN 610) | Kadar maks. di umpan solder agar katoda L3 lolos | Terukur di solder 60/40 bekas (USBM RI 8169, 1976) |
|---|---|---|---|
| Sb | 0,050% | 0,25% | 0,125% (2 lot) |
| Bi | 0,030% | 0,15% | <0,002–0,02% |
| As | 0,030% | 0,15% | tidak diukur |

Asumsi konservatif: unsur tidak tersisih di S0–S2 dan 93,3% ke slime di S3 (batas bawah Yang dkk. 2025, elektrorefining fluosilikat; partisi sulfat belum terverifikasi). Penguapan parsial Sb/As/Bi di S2 dan drossing S1 akan melonggarkan batas ini. Di atas batas, katoda perlu elektrorefining dua tahap atau dijual di bawah spesifikasi LME. Rekomendasi: assay ICP-OES Ag, Sb, Bi, As pada tiga sampel solder.

## 8. Peta keputusan: level optimum per skala × p0

**Dross S1 dijual (base)**

| p0 \ t solder/bulan | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 | 60,0 | 150,0 |
|---|---|---|---|---|---|---|---|
| 40% | L1 (0,4) | L1 (1,0) | L2 (1,6) | L2 (3,8) | L2 (8,3) | L2 (17,3) | L3 (44,9) |
| 50% | L1 (0,1) | L1 (0,5) | L2 (1,0) | L2 (2,6) | L2 (5,7) | L2 (12,2) | L3 (32,4) |
| 55% | L1 (0,0) | L1 (0,3) | L2 (0,7) | L2 (1,9) | L2 (4,5) | L2 (9,6) | L3 (26,1) |
| 65% | L0 | L0 | L2 (0,0) | L2 (0,6) | L2 (1,9) | L2 (4,5) | L3 (13,5) |
| 75% | L0 | L0 | L0 | L0 | L0 | L0 | L3 (1,0) |
| 85% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |

**Dross S1 sebagai limbah B3**

| p0 \ t solder/bulan | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 | 60,0 | 150,0 |
|---|---|---|---|---|---|---|---|
| 40% | L1 (0,3) | L1 (0,9) | L2 (1,5) | L2 (3,5) | L2 (7,7) | L2 (16,1) | L3 (41,9) |
| 50% | L1 (0,1) | L1 (0,4) | L2 (0,8) | L2 (2,2) | L2 (5,1) | L2 (11,0) | L3 (29,4) |
| 55% | L0 | L1 (0,2) | L2 (0,5) | L2 (1,6) | L2 (3,8) | L2 (8,4) | L3 (23,1) |
| 65% | L0 | L0 | L0 | L2 (0,3) | L2 (1,3) | L2 (3,3) | L3 (10,5) |
| 75% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |
| 85% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |

Isi sel: level dengan NPV tertinggi (NPV US$ juta). L0 = tidak ada level pemurnian yang layak.

## 9.1 Monte Carlo (7,5 t solder/bulan, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|
| L1 | -0,84 | 0,20 | 0,99 | 60% | 33% |
| L2 | -0,85 | 0,17 | 0,98 | 59% | 24% |
| L3 | -1,07 | -0,05 | 0,79 | 47% | 6% |

Peluang tidak ada level layak (L0 terbaik): 37%. Sebaran input: distribusi segitiga, saling bebas.

## 9.2 Monte Carlo (30,0 t solder/bulan, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|
| L1 | -2,32 | 1,84 | 4,99 | 72% | 1% |
| L2 | -1,40 | 2,66 | 5,81 | 80% | 34% |
| L3 | -1,18 | 2,83 | 6,03 | 81% | 49% |

Peluang tidak ada level layak (L0 terbaik): 17%. Sebaran input: distribusi segitiga, saling bebas.

## 9.3 Sensitivitas global (Sobol) dan nilai informasi (EVPI/EVPPI)

| Parameter | S1 NPV L2 @7,5 t | S1 ΔNPV L3−L2 @30 t | EVPPI @7,5 t (US$) | EVPPI @30 t (US$) |
|---|---|---|---|---|
| p0 | 0,89 | 0,01 | 218.081 | 245.582 |
| m_capex | 0,03 | 0,11 | 19.515 | 35.357 |
| pay_dross_sn | 0,02 | 0,00 | 3.337 | 0 |
| d_pay_L2 | 0,02 | 0,18 | 23.396 | 51.805 |
| w_v1 | 0,01 | 0,00 | 1.169 | 0 |
| s1_terbawa | 0,01 | 0,00 | 0 | 0 |
| s1_sn_per_lain | 0,01 | 0,00 | 624 | 0 |
| harga_sn | 0,00 | 0,00 | 2.004 | 0 |
| m_opex | 0,00 | 0,00 | 0 | 0 |
| s2_pb_di_crude | 0,00 | 0,03 | 3.185 | 0 |
| d_pay_L3 | 0,00 | 0,15 | 0 | 49.859 |
| s2_jam_panas | 0,00 | 0,00 | 0 | 0 |
| s1_cu_sisa | 0,00 | 0,00 | 0 | 0 |
| s1_dross_pulih | 0,00 | 0,00 | 0 | 0 |
| eta_vdf | 0,00 | 0,00 | 0 | 0 |
| x_ag | 0,00 | 0,46 | 1.524 | 114.912 |
| pay_ag_slime | 0,00 | 0,02 | 0 | 1.517 |
| ce_er | 0,00 | 0,00 | 0 | 0 |
| v_sel | 0,00 | 0,00 | 0 | 0 |
| harga_pb | 0,00 | 0,00 | 0 | 0 |
| s2_dt_industri | 0,00 | 0,00 | 0 | 0 |
| s2_sn_kondensat | 0,00 | 0,00 | 936 | 0 |
| harga_ag | 0,00 | 0,01 | 0 | 0 |
| s3_sn_ke_katoda | 0,00 | 0,02 | 0 | 2.773 |
| d_pay_L1 | 0,00 | 0,00 | 25.738 | 0 |

S1 = indeks Sobol orde-1, porsi varians output yang dijelaskan parameter itu sendiri. EVPPI = kenaikan harapan NPV bila nilai parameter itu diketahui pasti sebelum memilih level (L0–L3). EVPI semua parameter: US$258.075 @7,5 t, US$450.231 @30 t. Estimasi binning 20 bin dari sampel §9.1–9.2; parameter acak (dummy) memberi EVPPI 0 pada kedua skala, jadi nilai > 0 bukan noise. Bila EVPPI kecil sementara S1 besar, parameter itu menentukan besar NPV tetapi tidak mengubah keputusan level.

## 10. Tornado NPV L2 (7,5 t solder/bulan)

| Parameter | Rendah | Tinggi | NPV rendah (US$ juta) | NPV tinggi (US$ juta) | Rentang |
|---|---|---|---|---|---|
| Payable solder kasar saat ini p0 | 0,4 | 0,77 | 1,63 | -0,74 | 2,37 |
| Pengali CAPEX | 0,5 | 2 | 0,85 | 0,30 | 0,55 |
| Kredit Sn dross Cu6Sn5 (fraksi LME) | 0 | 0,4 | 0,53 | 1,03 | 0,50 |
| Geser payable produk (poin) | -0,05 | 0,03 | 0,42 | 0,81 | 0,40 |
| Harga Sn (US$/t) | 36.000 | 49.000 | 0,52 | 0,91 | 0,39 |
| Variasi umpan (0=Y2, 1=V1) | 1 | 0 | 0,32 | 0,67 | 0,35 |
| Lelehan terbawa dross (kg/kg padatan) | 2,8 | 0,8 | 0,47 | 0,77 | 0,31 |
| Sn terikat Fe/Ni (kg/kg lain) | 2 | 0 | 0,52 | 0,81 | 0,30 |
| Pengali OPEX tetap | 0,8 | 1,3 | 0,73 | 0,58 | 0,15 |
| Pb di crude tin S2 (fraksi massa) | 0,03 | 0,005 | 0,56 | 0,67 | 0,10 |
| Sn di kondensat S2 (fraksi massa) | 0,011 | 0,0005 | 0,65 | 0,70 | 0,05 |
| Masa susut pajak (tahun) | 16 | 8 | 0,67 | 0,68 | 0,01 |
| Efisiensi termal VDF (950 .. 480 kWh/t) | 0,17 | 0,34 | 0,66 | 0,67 | 0,01 |
| Jam pemanasan tungku per kampanye | 10 | 4 | 0,66 | 0,67 | 0,01 |
| Ag di umpan (fraksi massa) | 0 | 0,0015 | 0,67 | 0,66 | 0,00 |
| ΔT S2 di atas kesetimbangan MIVM (K) | 323 | 0 | 0,67 | 0,67 | 0,00 |
| Logam dross oksida dipulihkan | 0,2 | 0,7 | 0,67 | 0,67 | 0,00 |
| Tegangan sel S3 (V) | 0,4 | 0,25 | 0,67 | 0,67 | 0,00 |

## 11. Validasi terhadap data independen

| Besaran | Model | Pembanding | Sumber | Status |
|---|---|---|---|---|
| γ_Pb, γ_Sn (x_Pb 0,5; 1.050 K) | 1,514; 1,178 | 1,514; 1,178 | Gao dkk. 2018, Tabel 6 (kalibrasi B, bukan uji independen) | sesuai (<0,1%); sesuai (<0,1%) |
| ΔH_uap Pb di titik didih normal (kJ/mol) | 177,4 | 179,5 | CRC Handbook | selisih -1,2% |
| Pb residu, 982 °C & 1,2 Pa | 0,65% | 0,6–10% | US 11.839.938 | dalam rentang (model = kesetimbangan, batas bawah) |
| Sn di kondensat Pb, skala lab | 0,012% (Rayleigh); 0,730% (dipakai) | 0,052–0,085% | Kong dkk. 2012 | batas bawah Monte Carlo (0,05%); nilai dipakai = data industri |
| Sn di kondensat Pb, skala industri | 0,730% | 0,61–0,85% | CN101570827B tahap 1, 20 t, 0,5 Pa, 1.100–1.150 °C (umpan Pb 65–67%, Sb 6–13%) | dalam rentang; Sb ikut menguap, batas atas Monte Carlo 1,1% mencakupnya |
| Sn tertahan di residu S2 (direct yield) | 99,20% @1255 K | 99,41–99,99% @1.173 K; 97,60–97,80% @1.473 K; interpolasi 98,9% @1255 K | Pu dkk. 2018, Mater. Trans. 59(2) 311–315 (crude tin 5% Pb, 80 g, 5 Pa) | dalam rentang interpolasi (konservatif: umpan Pu ber-As/Sb/Bi) |
| Direct yield Sn S2, skala industri | 99,20% | 98,8–99,6% (tahap 1); 92,72% (multi-tahap ke 3N) | CN101570827B; Vacuum 2025 (uji industri crude tin, abstrak) | dalam rentang tahap 1; model satu tahap ke 1% Pb, bukan ke 3N |
| Energi S2 (kWh/t paduan) | 597 | ~600; 480–950 | Jia dkk. 2013 (η_vdf dikalibrasi ke sini, bukan uji independen); vendor | selisih -0,5% |
| Energi S2 efektif dengan kampanye (kWh/t paduan) | 929 | 792–850; ≤950 | CN101570827B (terverifikasi); spes. CHMM (jam pemanasan = asumsi) | dalam rentang |
| Energi S3 (kWh/t katoda) | 196 | 180–220 DC | desain bengkel Mysteel (elektrolit asam); V_sel & CE dari GB50919, bukan dari pembanding ini | dalam rentang |
| NPV L2 sebelum pajak, recovery laporan lama (US$ juta) | 1,54 | 1,54 | laporan Analisis case (cek konsistensi mesin TEA) | sesuai (<0,1%) |

Catatan Pu dkk. 2018: angka 98,67% di abstraknya adalah kadar Sn residu, bukan recovery. Umpannya crude tin (5% Pb), bukan paduan ~50% Pb, dan uji skala 80 g; kehilangan Sn di sana termasuk penguapan bersama As/Sb/Bi. Model memakai Sn di kondensat dari data industri CN101570827B; dampak rentang lebar ada di tornado §10.

**Ketahanan terhadap angka yang hanya dari cuplikan pencarian** (sumber tidak bisa dibuka)

| Skenario | NPV L2 @7,5 t (US$ juta) | Level terbaik @7,5 t | L3 melampaui L2 (t/bulan) |
|---|---|---|---|
| Base | 0,67 | L2 | 76,8 |
| Energi S2 = 821 kWh/t (paten, terverifikasi) alih-alih 600 (cuplikan) | 0,66 | L2 | 76,7 |
| V_sel 0,30 V, CE 0,92 (OneMine 151 kWh/t) alih-alih GB50919 (cuplikan) | 0,67 | L2 | 76,5 |
| p0 = 60% (asumsi lama) alih-alih 55% (dealer, cuplikan) | 0,35 | L2 | 70,8 |
| p0 = 70% (tanpa bukti dealer, sisi pesimis) | -0,29 | L0 | 60,7 |

Keputusan level tidak bergantung pada angka cuplikan: energi dan elektrolisis menggeser NPV kurang dari US$0,05 juta. p0 menggeser besar NPV tetapi tidak urutan level (lihat §6 dan §8).

## 12. Konteks nyata REMIND dan pasar (riset Des 2026)

| Fakta | Nilai | Implikasi ke model | Sumber |
|---|---|---|---|
| Pendanaan REMIND (23 Mei 2025) | US$1,3 juta (Bali Investment Club, BEENEXT, Spiral Ventures) | CAPEX L2 = 25%, L3 = 48% dari putaran itu | liputan pendanaan Mei 2025 |
| Peta jalan REMIND | refinery hidro-/pirometalurgi dalam 1–3 tahun | unit solder→Sn sejalan peta jalan | pernyataan perusahaan, Mei 2025 |
| E-waste diolah | ~3.500 t (Sep 2023–Mei 2025) ≈ 175 t/bulan; target 6.000 t akhir 2025 | brief 300 t board/bulan ≈ 1,7× laju rata-rata itu | klaim perusahaan |
| Yield solder dari board | 2,5% (brief); literatur 4–6% solder di board, desoldering pulih 32–94% | skala realistis 4,5–12 t solder/bulan (yield 1,5–4%), lihat §7–§8 | komposisi_solder_papan_tv.md |
| Pembeli domestik terdekat | PT Timah Industri, Cilegon (solder 2.100 t/th) | produk L2/L3 ~35–40 t Sn/th ≈ 2% kapasitas solder pabrik itu; volume bukan kendala | remind_dan_biaya_indonesia.md |
| Ekspor | timah batangan wajib lewat bursa; Permendag 5–6/2026 mengubah syarat 'timah industri' | asumsi jual domestik; ekspor = risiko regulasi, bukan upside | harga_payable_pasar.md |
| Harga karbon IDXCarbon 2026 | ~Rp40–42 rb/t CO2e (~US$2,3) | tidak dipakai; proyek tidak mengklaim emisi terhindar (§4) | remind_dan_biaya_indonesia.md |

Sumber lengkap (URL) ada di research_notes/Data nyata pemurnian solder REMIND/ dan reports/Data nyata pemurnian solder REMIND.md.

