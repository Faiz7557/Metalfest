# Output model Case 02 — pemurnian Sn dari solder kasar board TV

> Dihasilkan otomatis oleh `case02_model.py`. Jangan diedit manual; ubah `ASUMSI` lalu jalankan ulang. Semua angka adalah hasil model dengan asumsi di §1, bukan data terukur. L0 = jual solder kasar apa adanya (baseline); seluruh ekonomi bersifat inkremental terhadap L0.

## 1. Tabel asumsi (untuk Lampiran)

Kolom Parameter memakai nama variabel di kode model (`model/case02_model.py`), agar tiap angka dapat ditelusuri; nama yang sama dipakai di tabel sensitivitas Lampiran I.

| Parameter | Nilai | Satuan | Sumber / status |
|---|---|---|---|
| harga_sn | 40.825 | US$/t | brief, LME cash 24 Nov 2026 |
| harga_pb | 1.786 | US$/t | brief, LME cash 24 Nov 2026 |
| kurs | 18.275 | Rp/US$ | brief |
| tarif_listrik | 1.114,74 | Rp/kWh | brief, golongan I-3/TM |
| upah_operator | 5.400.000 | Rp/bulan | brief; di atas UMK Kab. Tangerang 2026 Rp5.210.377 [@kepgub703] |
| bpjs | 0,11 | fraksi gaji | iuran pemberi kerja JKK 0,24-1,74% + JKM 0,3% + JHT 3,7% + JP 2% [@bpjs] + JKN 4% |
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
| x_ag | 0,0002 | fraksi massa | inferensi; tidak diukur di brief. Sn/Pb umpan 1,08 (< Sn63Pb37) = hampir seluruhnya solder Sn-Pb tanpa Ag; satu lot solder 60/40 bekas memuat 179 ppm Ag [@ferrell1976]. Rentang 0-0,15% di Monte Carlo, skenario di §7b |
| harga_ag | 1.607 | US$/kg | asumsi tim, US$50/oz (kisaran harga Okt 2026) |
| pay_ag_slime | 0,7 | fraksi | asumsi; payable Ag dalam slime S3 dari refiner logam mulia |
| w_v1 | 0 | - | bobot campuran komposisi V1 (0 = Y2 murni); dipakai Monte Carlo |
| s0_al_keluar | 0,95 | fraksi | asumsi; Al logam padat terbawa (kelarutan rendah) |
| s0_cu_keluar | 0,15 | fraksi | asumsi; intermetalik kasar |
| s0_lain_keluar | 0,5 | fraksi | asumsi |
| s0_snpb_ke_skim | 0,03 | fraksi | asumsi; logam basah terbawa skim |
| s0_sweating | 0,7 | fraksi | asumsi; logam skim yang dipulihkan lewat sweating |
| s1_cu_ke_cu6sn5 | 0,966 | fraksi Cu | CALPHAD §3c (96,6% Cu mengendap sebagai Cu_{6}Sn_{5}); sisanya ke Cu2S |
| s1_terbawa | 1,5 | kg lelehan/kg padatan dross | median sumber dross Cu industri (rentang 0,8-2,8 di Monte Carlo): dross Cu timbal kasar ~50% Pb logam terbawa, Tabel II 47,6% = 0,9-1,0 kg/kg [@us507]; Pb yang dibebaskan dari dross Cu 2,0 (Gbr. 1) dan 2,6-2,8 kg/kg (Contoh 1-2), dross solder Cu-Sn Pb 45% = >=0,8 kg/kg [@us761]. Analogi: dross sumber berbasis sulfida pada bullion Pb, bukan Cu_{6}Sn_{5} di Sn-Pb |
| s1_sn_per_lain | 1 | kg Sn/kg Zn+Ca+Ni+Fe | asumsi; Fe dan Ni mengikat Sn sebagai FeSn2 (4,25 kg Sn/kg Fe) dan Ni3Sn4 (2,70 kg Sn/kg Ni), Zn dan Ca tidak. Porsi Fe+Ni dalam 'lain' tidak diukur; rentang 0-2 |
| s1_cu_sisa | 0,0016 | fraksi massa | CALPHAD [@pycalphad; @nist]: Cu larut di lelehan 52Sn-48Pb setimbang dengan Cu_{6}Sn_{5} pada 250 C; 0,38% pada 300 C, 0,86% pada 350 C (§3c). Tanpa kredit langkah sulfur; Cu sisa ikut crude tin S2 lalu ke slime S3 |
| s1_oksida | 0,01 | fraksi Sn/Pb | asumsi; Sn dan Pb teroksidasi ke dross |
| s1_dross_pulih | 0,4 | fraksi | asumsi tim, hanya untuk skenario tanpa unit pemulihan: logam Sn-Pb di dross oksida yang dipulihkan dengan pengepresan; Sn di Cu_{6}Sn_{5} tidak pulih dengan cara ini |
| dross_b3 | 0 | 0/1 | skenario: 1 = dross S1 diserahkan ke pengelola limbah B3 berizin tanpa kompensasi (kredit 0 + biaya_b3); 0 = diserahkan ke pemanfaat limbah B3 berizin dengan kompensasi pay_dross_sn (base) |
| biaya_amdal | 650.000.000 | Rp | asumsi tim: dokumen AMDAL industri kecil Rp0,3–1 miliar (perkiraan, belum ada penawaran; diminta di langkah 0e). Dibayar setelah pra-gerbang G0a, ~12 bulan sebelum konstruksi L1 |
| biaya_b3 | 4.900 | Rp/kg dross | pengolahan minimal Rp4.000/kg [@kemenlh2026] + angkut ~Rp900/kg (asumsi tim, belum terverifikasi); perlu penawaran pengelola berizin. Massa dross = logam saja (reagen tidak dihitung), jadi biaya ini batas bawah |
| s1_pulih_skenario | 1 | 0/1/2 | pemulihan logam dari dross S1: 0 = tanpa unit pemulihan (s1_dross_pulih); 1 = skenario a, pemisahan solder-dross (rute usulan); 2 = skenario b, perlakuan natrium sulfida (Asarco, opsi lanjutan) |
| s1_pulih_a | 0,8 | fraksi | skenario a: 'solder recovery rates of 80-90%' dari campuran solder-dross [@us370]; dipakai batas bawah. Berlaku untuk lelehan terbawa dan logam di dross oksida |
| capex_pulih_a | 12.500 | US$ | skenario a: asumsi tim, ~US$5.000 mesin pemisah dross x 2,5 terpasang (faktor sama dengan tungku S2); harga mesin belum terverifikasi ke penawaran |
| s1_pulih_b | 0,94 | fraksi | skenario b: Contoh 1 [@us761], 10.695 lb Pb dibebaskan dari 11.322 lb Pb di dross Cu (94%), Na2S pada 1.100 F (593 C) dalam kettle besi tuang. Hanya lelehan terbawa; oksida tetap pada s1_dross_pulih. Sn terikat Cu_{6}Sn_{5} tidak dikredit (Contoh 3 dross solder memindahkan sebagian besar Sn ke logam, tetapi neracanya tidak menutup) |
| na2s_per_kg | 0,195 | kg Na2S basah/kg dross | Contoh 3 [@us761]: 4.000 lb Na2S (40% air) untuk 20.485 lb dross solder |
| harga_na2s | 518 | US$/t | asumsi tim, harga indikatif Na2S industri (belum terverifikasi) |
| kwh_per_kg_b | 0,25 | kWh/kg dross | pemanasan dross 25 -> 593 C, cp ~0,4 kJ/kg.K, efisiensi kettle 0,25 (sama dengan eta_kettle); perkiraan tim |
| capex_pulih_b | 40.000 | US$ | asumsi tim: kettle besi tuang kedua + pembakar + kap isap, ~1/3 CAPEX S0-S1; rentang 20-80 rb di tornado |
| pay_dross_sn | 0,11 | fraksi LME | dikalibrasi ke harga lapak dross solder US$1,10/lb = US$2,43/kg [@rockaway_dross]: pada base, kredit per kg dross S1 = US$2,4. Dross diserahkan ke pemanfaat limbah B3 berizin (PP 22/2021 Pasal 297) [@pp22]. Pembanding tidak setara: dross lapak berupa oksida, dross S1 kaya Cu_{6}Sn_{5}. Rentang 0-40% di Monte Carlo |
| s2_sn_kondensat | 0,0073 | fraksi massa | industri tahap 1 (20 t, 0,5 Pa, 1.100-1.150 C): 0,61-0,85% Sn di kondensat Pb [@cn827]; eksperimen lab 0,085-0,35% pada 1.173-1.273 K dan 20 Pa [@kong2012]. Dipakai sebagai batas bawah (percikan); di atas 1.125 C naik sebanding rasio tekanan uap Sn/Pb |
| s2_pb_di_crude | 0,01 | fraksi massa | target; titik industri Metallo [@us938]: crude Sn ~1% Pb pada 982 C dan 1,2 Pa; rentang paten 0,6-10%. MIVM kesetimbangan memberi 0,65% di titik itu. Bila suhu yang dibutuhkan melebihi s2_t_maks, Pb = kesetimbangan MIVM pada (s2_t_maks - s2_dt_industri) |
| s2_dt_industri | 29 | K | titik desain = titik industri Metallo 982 C, 1,2 Pa [@us938], yaitu suhu kesetimbangan MIVM untuk 1% Pb (953 C) + 29 K. Koreksi 185-323 K dari paten paduan ber-Sb [@cn827] (Sb 6-13%) hanya dipakai sebagai batas atas Monte Carlo (§3b) |
| s2_p | 1,2 | Pa | spesifikasi desain = titik industri Metallo [@us938]; tungku industri Tiongkok 0,1-0,5 Pa [@cn827; @jia2013]. Tungku penjual 10-30 Pa [@chmm] butuh suhu lebih tinggi untuk Pb 1%: energi dan Sn di kondensat naik, dibatasi s2_t_maks. Rentang 1-30 Pa (log-seragam) di Monte Carlo |
| s2_t_maks | 1.473,15 | K | asumsi konservatif: 1.200 C dari judul listing tungku lab penjual lain [@dming] (atribut produknya 1.800 C); suhu maksimum tungku yang dihargai [@alibaba] belum diketahui dan dimintakan jaminan vendor di Fase 0 |
| s2_kopel | 1 | 0/1 | 1 = suhu S2 dibatasi tungku dan Sn kondensat naik dengan suhu; 0 = perilaku model lama (dipakai waterfall dan uji konsistensi) |
| s3_sn_ke_katoda | 0,975 | fraksi | asumsi setelah anode scrap didaur ulang |
| t_leleh | 623 | K | suhu kettle S0-S1 (350 C, batas atas liquation) |
| eta_kettle | 0,25 | fraksi | asumsi; efisiensi termal kettle terbuka |
| eta_vdf | 0,275 | fraksi | dikalibrasi ke ~600 kWh/t, konsumsi rata-rata tungku vakum Pb-Sn industri >10 t/hari [@jia2013], pada suhu desain S2; rentang 480-950 kWh/t (batas atas spesifikasi penjual [@chmm]) di Monte Carlo |
| v_sel | 0,35 | V | 0,2-0,4 V, umumnya 0,35 V [@gb50919] |
| ce_er | 0,85 | fraksi | efisiensi arus 80-85% di pabrik Tiongkok [@gb50919] |
| eta_rect | 0,95 | fraksi | asumsi; efisiensi rectifier |
| ef_grid | 0,87 | t CO2/MWh | Banten - Jamali 0,87 kgCO2e/kWh, data Faktor Emisi 2019 KESDM, combined margin 50% OM + 50% BM [@bi2026]; emisi listrik tambahan terhadap L0 (gate-to-gate) |
| p0 | 0,55 | fraksi LME | asumsi, belum ada kuotasi pembeli untuk REMIND. Lapak skrap AS membayar solder Sn-Pb bersih ~53-55% nilai Sn terkandung [@rockaway]; umpan REMIND lebih kotor (Al 10%, Cu 4,6%), jadi 55% cenderung batas atas. Di Monte Carlo p0 dipatok pada nilai ini karena REMIND membacanya dari faktur; kepekaan 40-70% di Lampiran I (sebaran lama 40-90% hanya untuk pembaca tanpa data faktur) |
| d_pay | 0 | poin | geser payable Sn semua level bersama (tornado) |
| d_pay_L1 | 0 | poin | geser payable Sn L1 saja (Monte Carlo, acak bebas per level) |
| d_pay_L2 | 0 | poin | geser payable Sn L2 saja (Monte Carlo, acak bebas per level) |
| d_pay_L3 | 0 | poin | geser payable Sn L3 saja (Monte Carlo, acak bebas per level) |
| pen_pb | 1 | poin payable / 1% Pb | asumsi; potongan payable Sn crude tin L2 per 1% Pb di atas 1%, tanpa kuotasi pembeli |
| m_capex | 1 | x | pengali CAPEX (Monte Carlo/tornado); estimasi kelas rendah, rentang 0,5-2 |
| eksp_capex | 0,6 | - | aturan six-tenths untuk CAPEX S0-S1 dan S3 terhadap skala (basis 7,5 t solder/bulan). CAPEX tungku S2 tetap: satu tungku baru jenuh jauh di atas skala REMIND (§4b) |
| eksp_operator | 0,25 | - | asumsi; jumlah operator sebanding skala^{0,25} (basis 7,5 t solder/bulan) |
| ramp | 1 | 0/1 | 1 = tahun 1 memakai masa naik produksi per level (LEVEL ramp1), 0 = penuh sejak tahun 1 |
| m_opex | 1 | x | pengali OPEX tetap (Monte Carlo/tornado) |
| rawat | 0,05 | fraksi CAPEX/tahun | asumsi tim |
| pajak | 0,22 | fraksi | PPh badan [@uu7] |
| susut_tahun | 16 | tahun | garis lurus; harta yang tidak tercantum di lampiran peraturan masuk Kelompok 3 (16 th) [@pmk72]; penggolongan per jenis mesin belum diverifikasi, jadi Kelompok 2 (8 th) diuji di tornado |
| modal_kerja_bulan | 1 | bulan | asumsi; Sn dalam proses ditahan 1 bulan, dinilai pada payable L0 |
| s2_kapasitas | 6 | t paduan/hari | listing penjual [@alibaba]; penjual lain menawarkan unit 5-100 kg/batch [@dming] dan 5-10 t/hari [@chmm]. Klaim penjual, bukan data operasi. Tabel model di listing yang sama mencantumkan 100-130 kg/jam (2,4-3,1 t/hari): pada 2,4 t/hari satu kampanye butuh ~18 jam distilasi (dua shift) dan utilisasi 7,4%; NPV base tetap karena kru S2 terpisah, skenario kru bersama turun ~US$0,01 juta |
| s2_daya_kw | 100 | kW | spesifikasi penjual unit Pb-Sn 5-10 t/hari [@chmm] |
| s2_jam_panas | 6 | jam | asumsi; pemanasan dari dingin ke suhu operasi pada daya penuh (rentang 4-10 jam) |
| s2_kru_bersama | 0 | 0/1 | skenario: 1 = S2 dijalankan operator L1 dengan lembur, tanpa 2 operator tetap |
| jam_kerja_bulan | 173 | jam | upah sejam = 1/173 upah sebulan, PP 35/2021 Pasal 32 [@pp35] |
| faktor_lembur | 2 | x | jam lembur ke-1 1,5x, berikutnya 2x, PP 35/2021 Pasal 31 [@pp35] |

| Level | Produk | Payable Sn | Payable Pb | CAPEX kumulatif (US$) | Operator | Supervisor | Lab + K3 + B3 (US$/th) | OPEX variabel (US$/t umpan) |
|---|---|---|---|---|---|---|---|---|
| L1 | Paduan Sn-Pb bersih (S0-S1) | 85% | 60% | 120.000 | 4 | 1 | 33.000 | 52 |
| L2 | Crude tin ~99% + kondensat Pb (S0-S2) | 93% | 70% | 320.000 | 6 | 1 | 39.000 | 89 |
| L3 | Katode Sn >=99,9% (S0-S3) | 98% | 70% | 620.000 | 9 | 2 | 51.000 | 165 |

Sumber level: payable Sn: asumsi tim, dari biaya pengolahan konsentrat Sn ~3-4% nilai logam (belum terverifikasi ke sumber primer). Payable Pb kondensat: 70%, di atas harga lapak soft lead 52-65% LME [@metalcharts] karena kondensat ~99% Pb lebih bersih. CAPEX L2: tungku vakum Pb-Sn 6 t/hari US$50 rb FOB [@alibaba] menjadi US$200 rb terpasang (~4x FOB; asumsi tim untuk pompa vakum, kondensor, fondasi, listrik, dan pemasangan) + L1; six-tenths tidak berlaku di bawah ~5 t/hari, jadi tungku dijalankan kampanye. CAPEX L1 dan L3: asumsi tim. CAPEX di tabel ini belum termasuk pemisah dross (capex_pulih_a), yang ditambahkan di Lampiran F. Semua CAPEX adalah estimasi kelas rendah (rentang 0,5-2x).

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

Penutupan neraca rute penuh: masuk 7.500 kg, keluar 7.500 kg. Slime S3: Pb sebagai PbSO4 ≈ 38 kg + Sn 64 kg (slime + bleed elektrolit). Reagen (NaOH, S, O) tidak dihitung. Pengotor katode tidak dimodelkan (kadar 100% di tabel adalah nilai model, bukan ukuran); targetnya ≥99,9% Sn.

## 3. Recovery dan kemurnian per tahap

| Tahap | Recovery Sn kumulatif | Produk | Kadar Sn produk |
|---|---|---|---|
| S0 liquation | 99,1% | lelehan bebas Al | – |
| S1 drossing | 79,1% | paduan Sn-Pb bersih | 47,5% |
| S2 distilasi vakum | 78,5% | crude tin | 98,61% |
| S3 elektrorefining | 76,5% | katode Sn | target ≥99,90 (Pb ≤0,050) |

Spesifikasi LME (BS EN 610) [@lme]: Sn ≥99,85%, Pb ≤0,050%, Cu ≤0,050%. Crude tin S2 (1,0% Pb) belum memenuhi; hanya L3 yang menargetkan spesifikasi ini.

Kehilangan Sn terbesar ada di dross S1: tanpa pemulihan dross, Cu_6Sn_5, intermetalik Fe/Ni, oksida, dan lelehan terbawa mengunci 1.239 kg Sn/bulan (38,1% Sn umpan). Tanpa unit pemulihan (pengepresan 40%) sisa 945 kg; dengan pemisahan solder-dross rute usulan (80%) sisa 650 kg.

## 3b. Termodinamika distilasi vakum S2 (MIVM)

Koefisien aktivitas Pb-Sn dari MIVM [@tao2000] dengan parameter Tabel 5 dan tekanan uap Tabel 9 [@gao2018]. Cek implementasi: γ terhitung mereproduksi Tabel 6 sumber yang sama dalam 0,5%.

| Suhu | γ_Pb | γ_Sn | β_Pb (umpan S2) | Pb residu pada 2 Pa | pada 5 Pa | pada 10 Pa |
|---|---|---|---|---|---|---|
| 1.173 K (900 °C) | 1,639 | 1,090 | 4,54e+04 | 3,76% | 9,38% | 18,76% |
| 1.223 K (950 °C) | 1,621 | 1,092 | 2,80e+04 | 1,74% | 4,35% | 8,70% |
| 1.273 K (1000 °C) | 1,604 | 1,094 | 1,78e+04 | 0,85% | 2,14% | 4,29% |
| 1.323 K (1050 °C) | 1,587 | 1,095 | 1,18e+04 | 0,44% | 1,11% | 2,23% |
| 1.373 K (1100 °C) | 1,570 | 1,096 | 7,97e+03 | 0,23% | 0,60% | 1,22% |

β_Pb = γ_Pb·p*_Pb / (γ_Sn·p*_Sn) jauh di atas 1: Pb terkonsentrasi di uap, Sn di residu. Pb residu = komposisi kesetimbangan (garis gelembung) pada suhu dan tekanan itu.

| Tekanan | Pb 5% | Pb 1% | Pb 0,1% | Pb 0,05% (LME) |
|---|---|---|---|---|
| 1,2 Pa | 1.126 K (853 °C) | 1.226 K (953 °C) | 1.394 K (1121 °C) | 1.437 K (1164 °C) |
| 2 Pa | 1.156 K (883 °C) | 1.262 K (989 °C) | 1.436 K (1163 °C) | 1.479 K (1206 °C) |
| 5 Pa | 1.214 K (941 °C) | 1.331 K (1058 °C) | 1.517 K (1244 °C) | 1.555 K (1282 °C) |
| 10 Pa | 1.262 K (989 °C) | 1.390 K (1117 °C) | 1.581 K (1308 °C) | 1.615 K (1342 °C) |

Suhu minimum agar residu mencapai target Pb. Pembanding industri: 982 °C, 1,2 Pa menghasilkan crude Sn 0,6–10% Pb [@us938]. Model memprediksi <1% Pb pada kondisi itu, setara batas bawah rentang paten; residu nyata lebih tinggi karena kesetimbangan tidak tercapai penuh dalam waktu tinggal. Pada 1,2 Pa, Sn murni mendidih pada 1.508 K, sehingga Pb 0,05% hanya tercapai dekat suhu itu (penguapan Sn tinggi). Inilah dasar termodinamika mengapa spesifikasi LME butuh S3 (elektrorefining), bukan distilasi satu tahap.

Batas termodinamika S2: **1,2 Pa, ≥1.226 K (953 °C)** untuk crude Sn 1,0% Pb. Distilasi batch kesetimbangan (Rayleigh) pada suhu ini menahan 99,987% Sn di residu dengan kondensat 0,012% Sn. Catatan: suhu gelembung terhitung 40–175 K di bawah suhu munculnya uap pada eksperimen [@gao2018], jadi suhu di tabel adalah batas bawah.

**Uji MIVM terhadap data industri [@cn827] (umpan 20 t, waktu tinggal 15–20 menit)**

| Tahap | Kondisi pabrik | Pb crude terukur | Pb kesetimbangan MIVM | Suhu lebih yang dibutuhkan pabrik (ΔT) |
|---|---|---|---|---|
| Tahap 1 | 0,5 Pa, 1.100–1.150 °C | 2,940%–3,300% | 0,015%–0,047% | 266–323 K |
| Tahap 2 | 0,1 Pa, 1.200–1.250 °C | 0,028%–0,035% | <0,001% | 185–248 K |

Pabrik pada paten itu menyisakan Pb 10–100× di atas kesetimbangan, tetapi umpannya paduan ber-Sb (Sb 6–13%), sehingga koreksi 185–323 K itu tidak dipakai sebagai titik desain. Titik desain mengikuti titik industri Metallo untuk paduan Sn-Pb (982 °C, 1,2 Pa, crude Sn ~1% Pb [@us938]), yaitu ΔT = 29 K di atas kesetimbangan MIVM; MIVM memberi 0,65% Pb pada titik itu. **Suhu operasi S2 ≈ 982 °C** pada 1,2 Pa dipakai di neraca energi §4; Monte Carlo merentang ΔT 0–323 K (kesetimbangan sampai koreksi paten CN sebagai batas atas). Satu lintasan industri tidak selalu mencapai 1% Pb: uji kontinu pada 950 °C menurunkan Pb 77,99% menjadi 8% [@jia2013]; risiko ini diuji lewat Pb crude 0,6–3% dengan potongan payable (pen_pb). Sn di kondensat memakai data industri tahap 1 (0,73%, rentang 0,61–0,85%), bukan kesetimbangan (0,012%) atau eksperimen lab (0,085–0,35% [@kong2012]), karena percikan dan entrainment pada throughput industri.

**Tekanan tungku.** Model menghitung suhu dari tekanan: suhu = kesetimbangan MIVM untuk Pb 1% + ΔT, dibatasi suhu maksimum tungku 1.200 °C [@dming]. Di atas suhu titik ukur data industri (1.125 °C), Sn di kondensat naik sebanding rasio tekanan uap Sn/Pb. Bila suhu yang dibutuhkan melebihi batas tungku, Pb di crude tin naik ke kesetimbangan pada batas itu dan payable dipotong (pen_pb).

| Tekanan (Pa) | Suhu operasi (°C) | Pb crude tin | Sn kondensat | NPV L1 pada 7,5 t | NPV L2 pada 7,5 t | Terbaik |
|---|---|---|---|---|---|---|
| 1,2 | 982 | 1,00% | 0,73% | 0,61 | 0,67 | L2 |
| 2,0 | 1.017 | 1,00% | 0,73% | 0,61 | 0,67 | L2 |
| 5,0 | 1.087 | 1,00% | 0,73% | 0,61 | 0,67 | L2 |
| 10,0 | 1.146 | 1,00% | 0,84% | 0,61 | 0,66 | L2 |
| 20,0 | 1.200 | 1,11% | 1,21% | 0,61 | 0,64 | L2 |
| 30,0 | 1.200 | 1,67% | 1,21% | 0,61 | 0,61 | L1 |

## 3c. Kelarutan Cu di lelehan S1 (CALPHAD)

Cu sisa di lelehan setelah intermetalik Cu-Sn mengendap, komposisi lelehan setelah S0 (Sn 3.224, Pb 2.976, Cu 291 kg/bulan; Cu 4,5% berat). pycalphad 0.12.0 [@pycalphad] + basis data solder NIST [@nist], fasa LIQUID + intermetalik Cu-Sn + BCT_A5; FCC_A1 dikeluarkan karena solver menggabungkan FCC kaya Cu dan kaya Pb menjadi satu komposisi tak fisik (Pb 53% + Cu 10%), sedangkan solder 52Sn-48Pb sudah cair penuh di atas ~215 °C. Semua cek neraca pycalphad lolos.

| Suhu drossing | Fasa padat setimbang | Cu di lelehan (% berat) | Cu sisa (kg/bulan) |
|---|---|---|---|
| 250 °C | Cu_{6}Sn_{5} | 0,16 | 10 |
| 275 °C | Cu_{6}Sn_{5} | 0,25 | 16 |
| 300 °C | Cu_{6}Sn_{5} | 0,38 | 23 |
| 325 °C | Cu_{6}Sn_{5} | 0,55 | 35 |
| 350 °C | Cu3Sn | 0,86 | 54 |
| 400 °C | Cu3Sn | 1,50 | 94 |

Cek konsistensi: biner Cu-Sn dengan database yang sama memberi Cu cair 0,89% pada 227 °C, sesuai eutektik Sn-0,9Cu. Implikasi: drossing Cu_{6}Sn_{5} dijalankan dekat liquidus (~250 °C), bukan pada suhu liquation 350 °C; pada 350 °C Cu sisa 5× lebih besar. Cu sisa tidak menguap di S2, terbawa ke crude tin (0,34% Cu) lalu ke slime S3. Kredit langkah sulfur (Cu2S) untuk menurunkan Cu lebih jauh belum dihitung (rentang 0,05–0,86% di Monte Carlo).

## 4. Energi dan emisi (per tahun)

| Tahap | Basis | Teoretis (kWh/t) | Efisiensi | Model (kWh/t) | Pembanding (kWh/t) | kWh/tahun | Biaya listrik (US$/tahun) |
|---|---|---|---|---|---|---|---|
| S0-S1 pelelehan | t umpan | 34,2 | 25% | 137 | – | 12.316 | 751 |
| S2 distilasi vakum | t paduan S1 | 164,1 | 28% | 597 | ~600 (tungku industri >10 t/hari [@jia2013]); ≤950 (penjual [@chmm]); 792–850 dua tahap [@cn827] | 38.843 | 2.369 |
| S3 elektrorefining | t katode | 158,0 | 81% | 196 | 180–220 DC, elektrolit asam [@mysteel]; 151 [@kim2014] | 5.846 | 357 |

Teoretis: S0-S1 = panas sensibel + lebur umpan 25 → 350 °C; S2 = panas paduan 350 → 982 °C (suhu operasi desain §3b = MIVM + ΔT industri) + penguapan kondensat (ΔH_uap Pb 183,6 kJ/mol dari persamaan tekanan uap); S3 = 451,6 Ah/kg Sn × 0,35 V. Selisih terhadap pembanding: S2 -1% terhadap uji industri 600 (η_vdf dikalibrasi ke sana), S3 -2% terhadap titik tengah 200. Biaya listrik total US$38,6/t umpan (L3) tanpa start-up, atau US$53,3/t umpan bila start-up kampanye S2 (21.600 kWh/th) ikut dihitung; dihitung langsung di OPEX (bukan lagi bagian OPEX variabel tetap), sehingga ketidakpastian η_vdf, V_sel, dan CE ikut ke NPV. Bila lelehan datang panas dari tungku pembongkaran board (ST1), energi S0-S1 (12.316 kWh/th) dapat dihemat sebagian besar.


| Level | Listrik (kWh/th) | Emisi proses tambahan (t CO2/th) | Intensitas (kWh/t Sn jual) | Intensitas (t CO2/t Sn jual) | Sn+Pb umpan ke produk jual |
|---|---|---|---|---|---|
| L1 | 12.316 | 10,7 | 399 | 0,35 | 86,5% |
| L2 | 72.759 | 63,3 | 2.375 | 2,07 | 85,8% |
| L3 | 78.605 | 68,4 | 2.632 | 2,29 | 84,8% |

Emisi dihitung tambahan terhadap L0 dan hanya dari listrik di lokasi (gate-to-gate; faktor emisi Banten - Jamali 0,87 t CO2/MWh, combined margin data KESDM 2019 [@bi2026]). L1 lebih rendah karena pemisahan Pb dipindahkan ke pembeli paduan, di luar batas sistem. Tidak ada klaim emisi Sn primer terhindar: pada L0 solder kasar juga didaur ulang oleh pembelinya, sehingga penggantian Sn primer bukan dampak proyek ini. Kolom terakhir adalah indikator sirkularitas: porsi Sn+Pb umpan yang keluar sebagai produk jual, bukan residu B3. Pos yang tidak dihitung: reagen (sulfur, NaOH, H2SO4), angkutan residu dan produk, serta SO2 proses dari drossing. Listrik L2/L3 sudah termasuk start-up kampanye §4b.

## 4b. Operasi kampanye tungku vakum S2 (7,5 t solder/bulan)

| Besaran | Nilai |
|---|---|
| Paduan S1 ke S2 | 5,42 t/bulan (178 kg/hari) |
| Kapasitas tungku (listing penjual [@alibaba]) | 6 t/hari, 100 kW |
| Utilisasi tungku | 3,0% |
| Kampanye optimum (EOQ) | 3 kali/bulan, tungku dipanaskan dari dingin tiap kampanye |
| Durasi per kampanye | 6 jam pemanasan + 7,2 jam distilasi + pendinginan |
| Energi start-up | 21.600 kWh/th (56% dari energi distilasi) |
| Energi S2 efektif (distilasi + start-up) | 929 kWh/t paduan (pembanding: 792–850 [@cn827], ≤950 [@chmm]) |
| Stok paduan menunggu kampanye | 5,1 hari rata-rata, modal kerja +US$12.175 |
| Biaya kampanye (start-up + modal stok) | US$2.779/th |

Menahan tungku tetap panas di antara kampanye lebih boros: daya tahan ~30% × 100 kW × 720 jam ≈ 21.600 kWh/bulan (12× energi start-up). Biaya per jumlah kampanye per bulan:

| Kampanye/bulan | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Biaya (US$/th) | 4.822 | 3.070 | 2.779 | 2.852 | 3.073 | 3.366 |

Kurva datar di sekitar optimum: 2–4 kampanye/bulan berbeda ≤ US$291/th, jadi jadwal bisa mengikuti shift kerja. Skenario kru bersama: S2 dijalankan operator L1 dengan lembur (2 kampanye/bulan, lembur US$2.762/th) alih-alih 2 operator tetap. NPV L2 US$0,67 → 0,69 juta, L3 US$0,35 → 0,37 juta. Base case tetap memakai 2 operator tetap S2 karena tungku vakum bersuhu ~982 °C dan uap Pb butuh operator terlatih K3. Skenario kru bersama hanya pembanding: satu kampanye ~16,8 jam melampaui batas lembur 4 jam/hari dan 18 jam/minggu (PP 35/2021 Pasal 26 [@pp35]). Pada base case kedua operator S2 hadir bersama selama distilasi, pemanenan, dan pembersihan kondensor; pemanasan berjalan otomatis dengan alarm jarak jauh, dan tidak ada kerja sendirian di tungku (Lampiran K).

| t solder/bulan | Utilisasi tungku | Kampanye/bulan | Jam distilasi/kampanye |
|---|---|---|---|
| 7,5 | 3,0% | 3 | 7,2 |
| 15,0 | 5,9% | 4 | 10,8 |
| 30,0 | 11,9% | 6 | 14,5 |
| 60,0 | 23,8% | 9 | 19,3 |

Tungku 6 t/hari baru jenuh pada ~252 t solder/bulan. Kapasitas menganggur >90% pada skala REMIND adalah peluang: jasa toll refining solder/dross untuk recycler dan pabrik solder lain tanpa CAPEX tambahan untuk S2 (belum dihitung sebagai pendapatan).

## 5. Tekno-ekonomi base case (7,5 t solder/bulan, p0 = 55%)

**Biaya dan pendapatan** (US$ ribu):

| Level | Perolehan Sn | CAPEX | Modal kerja | ΔPendapatan per tahun | OPEX per tahun | ΔEBITDA per tahun |
|---|---|---|---|---|---|---|
| L1 | 79,1% | 132 | 73 | 267 | 74 | 193 |
| L2 | 78,5% | 332 | 85 | 364 | 106 | 258 |
| L3 | 76,5% | 632 | 85 | 415 | 164 | 251 |

**Pendapatan per sumber** (US$ ribu/tahun; L0 = solder kasar dijual pada p0):

| Level | Sn | Pb | Dross S1 | Ag (slime) | Total | L0 | ΔPendapatan |
|---|---|---|---|---|---|---|---|
| L1 | 1.072 | 37 | 35 | 0 | 1.143 | 877 | 267 |
| L2 | 1.163 | 42 | 35 | 0 | 1.240 | 877 | 364 |
| L3 | 1.195 | 42 | 35 | 19 | 1.291 | 877 | 415 |

**Hasil kelayakan** (NPV dalam US$ ribu, biaya per kg Sn dalam US$):

| Level | NPV₁₀ sebelum pajak | NPV₁₀ setelah pajak | IRR setelah pajak | Payback (th) | OPEX per kg Sn | Biaya terlevelisasi per kg Sn | Biaya penuh per kg Sn | Penerimaan per kg Sn |
|---|---|---|---|---|---|---|---|---|
| L1 | 956 | 614 | 60% | 1,8 | 2,39 | 3,15 | 31,54 | 37,02 |
| L2 | 1.127 | 666 | 39% | 2,7 | 3,44 | 5,36 | 33,98 | 40,49 |
| L3 | 783 | 349 | 21% | 4,2 | 5,50 | 9,25 | 38,60 | 43,24 |

Biaya terlevelisasi = (OPEX + anuitas CAPEX) per kg Sn terjual, **tanpa biaya umpan**. Biaya penuh menambahkan biaya peluang umpan, yaitu nilai solder kasar yang tidak lagi dijual pada p0; penerimaan mencakup Sn, Pb, kredit dross, dan Ag. Harga Sn US$40.825/t, Pb US$1.786/t.


Setelah pajak: PPh 22%, susut garis lurus 16 tahun (nilai buku sisa dibebankan di tahun 10), modal kerja 1 bulan pendapatan L0 (keluar tahun 0, pulih tahun 10). Analisis inkremental: rugi fiskal tahun awal dianggap mengurangi pajak grup REMIND. Semua NPV di §6–§10 adalah NPV setelah pajak.


**Skenario dross S1 sebagai limbah B3** (kredit 0, biaya 4.900 Rp/kg dross, 1.186 kg dross/bulan):

| Level | Kredit dross base (US$/th) | Biaya B3 (US$/th) | NPV base (US$ juta) | NPV dross B3 (US$ juta) | IRR dross B3 | Payback dross B3 (th) |
|---|---|---|---|---|---|---|
| L1 | 35.048 | 3.816 | 0,61 | 0,46 | 49% | 2,2 |
| L2 | 35.048 | 3.816 | 0,67 | 0,51 | 34% | 3,0 |
| L3 | 35.048 | 3.816 | 0,35 | 0,20 | 17% | 4,8 |

Level optimum skenario dross B3: **L2** (NPV US$0,51 juta).


**Skenario pemulihan logam dari dross S1** (praktik industri [@us507; @us761; @us370]; rute usulan = a; tanpa unit pemulihan = pengepresan 40%):

| Skenario | Dross | Rec. Sn L1 | Rec. Sn L2 | NPV L1 | NPV L2 | NPV L3 | Terbaik pada 7,5 t | Ambang p0 L1 | Ambang p0 L2 | Silang L1-L2 (t) | Terbaik pada 4,4 t | Ambang p0 L1 pada 4,4 t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tanpa unit pemulihan | dijual | 70,1% | 69,5% | 0,18 | 0,20 | -0,13 | L2 | 57,8% | 58,2% | 7,0 | L0 | 54,8% |
| Tanpa unit pemulihan | B3 | 70,1% | 69,5% | -0,05 | -0,02 | -0,35 | L0 | 54,3% | 54,7% | 6,8 | L0 | 51,3% |
| a. Pemisahan solder-dross (80%), usulan | dijual | 79,1% | 78,5% | 0,61 | 0,67 | 0,35 | L2 | 64,4% | 65,4% | 6,3 | L1 | 61,4% |
| a. Pemisahan solder-dross (80%), usulan | B3 | 79,1% | 78,5% | 0,46 | 0,51 | 0,20 | L2 | 62,0% | 63,0% | 6,2 | L1 | 59,0% |
| b. Natrium sulfida (94% lelehan terbawa) | dijual | 81,7% | 81,1% | 0,70 | 0,77 | 0,45 | L2 | 65,7% | 67,0% | 6,1 | L1 | 62,6% |
| b. Natrium sulfida (94% lelehan terbawa) | B3 | 81,7% | 81,1% | 0,57 | 0,63 | 0,32 | L2 | 63,6% | 64,9% | 6,0 | L1 | 60,5% |

NPV dalam US$ juta. 4,4 t solder/bulan = laju historis REMIND bila semua limbah elektronik adalah board TV (~175 t/bulan semua jenis [@remind2025], yield 2,5%). CAPEX pemulihan: a US$12.500 (asumsi tim), b US$40.000 (asumsi tim). Skenario b: reagen 0,195 kg Na2S/kg dross pada US$518/t + pemanasan 0,25 kWh/kg. Sn terikat Cu_6Sn_5 tidak dikredit di kedua skenario.


Level optimum base case: **L2** (NPV US$0,67 juta). Nilai 10 poin payable Sn ≈ US$159.378/tahun.

## 5b. Arus kas inkremental per tahun, level L2 (US$, setelah pajak)

| Tahun | CAPEX | Modal kerja | ΔEBITDA | Susut | Pajak | Arus kas | Kumulatif | Nilai kini pada 12% |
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

| Pasangan | Selisih asumsi | Impas pada 5 t | Impas pada 7,5 t | Impas pada 15 t | Impas pada 30 t |
|---|---|---|---|---|---|
| L2 vs L1 | 8,0 poin | 9,6 poin | 7,0 poin | 4,2 poin | 2,8 poin |
| L3 vs L2 | 5,0 poin | tidak tercapai | tidak tercapai | tidak tercapai | tidak tercapai |

Tidak tercapai = L3 butuh payable katode di atas 99,5% nilai Sn. Aturan keputusan: bangun tungku S2 hanya bila kuotasi tertulis pembeli untuk crude tin dan paduan L1 berselisih minimal sebesar angka impas pada skala operasi.

**Gerbang G0 (L1): uji gabungan.** Bangun L1 bila NPV L1 ≥ 0 setelah semua data Fase 0 dimasukkan sekaligus: skala, p0 dari faktur, kuotasi paduan, pemulihan uji lab, harga dross, dan penawaran CAPEX. Ambang yang dihitung satu per satu tidak boleh digabung dengan "dan". Pada 4,4 t, payable paduan 76,8% (ambang bila pemulihan 80%) dan pemulihan 43% (ambang bila payable 85%) bersama-sama memberi NPV L1 US$-0,22 juta. Payable paduan juga tidak sejajar dengan p0: p0 dikalikan seluruh Sn umpan, sedangkan payable paduan hanya Sn yang masuk paduan, sehingga tiap kenaikan p0 1 poin menuntut payable paduan naik 1,28 poin pada pemulihan 80% dan 1,45 poin pada 40%. Pra-gerbang G0a menambahkan biaya dokumen AMDAL yang belum dikeluarkan (asumsi tim Rp0,65 miliar): pada 4,4 t dan pemulihan 80%, payable paduan minimum naik dari 76,8% ke 78,2%.

Tabel baca cepat: payable paduan L1 minimum (% nilai Sn; Pb dibayar 60% LME) menurut p0 dan pemulihan pemisah dross; parameter lain base. "–" = butuh payable di atas 99,5%.

Basis kuotasi: payable paduan = % nilai Sn di paduan, ditambah Pb dibayar 60% LME. Ekuivalen per kg paduan L1 (Sn 47,5%, Pb 52,4%): payable 85% = US$17,03/kg paduan, dan tiap 1 poin payable = US$0,194/kg. Kuotasi per kg paduan tanpa kredit Pb terpisah dikonversi dengan angka ini sebelum dibaca pada tabel.

**4,4 t solder/bulan, dross dijual**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 71,2% | 78,4% | 85,7% | 92,9% | – |
| 50% | 69,2% | 76,2% | 83,3% | 90,3% | 97,3% |
| 60% | 67,4% | 74,2% | 81,0% | 87,8% | 94,6% |
| 70% | 65,7% | 72,3% | 78,9% | 85,5% | 92,1% |
| 80% | 64,0% | 70,4% | 76,8% | 83,3% | 89,7% |
| 90% | 62,5% | 68,7% | 75,0% | 81,2% | 87,4% |

**4,4 t solder/bulan, dross limbah B3 berbiaya**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 76,3% | 83,5% | 90,7% | 98,0% | – |
| 50% | 73,8% | 80,8% | 87,8% | 94,8% | – |
| 60% | 71,4% | 78,2% | 85,0% | 91,8% | 98,6% |
| 70% | 69,2% | 75,8% | 82,4% | 89,0% | 95,6% |
| 80% | 67,1% | 73,5% | 79,9% | 86,3% | 92,7% |
| 90% | 65,1% | 71,4% | 77,6% | 83,8% | 90,1% |

**7,5 t solder/bulan, dross dijual**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 66,8% | 74,1% | 81,3% | 88,6% | 95,8% |
| 50% | 65,0% | 72,0% | 79,0% | 86,1% | 93,1% |
| 60% | 63,3% | 70,1% | 76,9% | 83,7% | 90,5% |
| 70% | 61,7% | 68,3% | 74,9% | 81,5% | 88,1% |
| 80% | 60,2% | 66,6% | 73,0% | 79,4% | 85,8% |
| 90% | 58,8% | 65,0% | 71,2% | 77,4% | 83,7% |

**7,5 t solder/bulan, dross limbah B3 berbiaya**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 71,9% | 79,1% | 86,4% | 93,6% | – |
| 50% | 69,5% | 76,6% | 83,6% | 90,6% | 97,6% |
| 60% | 67,3% | 74,1% | 80,9% | 87,7% | 94,5% |
| 70% | 65,2% | 71,8% | 78,4% | 85,0% | 91,6% |
| 80% | 63,3% | 69,7% | 76,1% | 82,5% | 88,9% |
| 90% | 61,4% | 67,6% | 73,9% | 80,1% | 86,3% |

**Menurut skala** (p0 55%, dross dijual)

| Pemulihan dross \ t solder/bulan | 2,5 | 3,0 | 4,4 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|---|---|
| 40% | 93,1% | 90,3% | 85,7% | 81,3% | 77,9% | 75,9% |
| 60% | 88,0% | 85,3% | 81,0% | 76,9% | 73,7% | 71,9% |
| 80% | 83,4% | 80,9% | 76,8% | 73,0% | 70,0% | 68,2% |

Skala minimum pada asumsi dasar (payable paduan 85%, pemulihan 80%): L1 2,3 t solder/bulan, L2 3,3 t.

**Gerbang G1 (L2): uji gabungan.** Bangun tungku S2 bila NPV L2 ≥ NPV L1 dengan kuotasi crude tin, kuotasi paduan, dan tekanan yang dijamin vendor dimasukkan bersama. Tabel: selisih payable crude tin − paduan minimum (poin) menurut tekanan tungku (suhu maksimum 1.200 °C, asumsi) dan skala; parameter lain base.

| Tekanan (Pa) \ t solder/bulan | 4,4 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|
| 1,2 | 10,8 | 7,0 | 4,2 | 2,8 |
| 5,0 | 10,8 | 7,0 | 4,2 | 2,8 |
| 10,0 | 10,9 | 7,1 | 4,3 | 2,9 |
| 20,0 | 11,3 | 7,5 | 4,7 | 3,3 |
| 30,0 | 11,3 | 7,5 | 4,7 | 3,3 |

Selisih dinyatakan setelah potongan Pb crude tin. Tekanan yang lebih buruk dikompensasi suhu sampai batas tungku; di atasnya Pb crude tin naik dan potongan pembeli bertambah. Karena itu kuotasi G1 harus untuk crude tin hasil uji distilasi pada tekanan yang dijamin vendor. Tidak tercapai = L2 butuh payable crude tin di atas 99,5% nilai Sn.

## 7. Titik silang skala (p0 base)

| Kondisi | Skala (t solder/bulan) | Rentang (eksponen CAPEX 0,5–0,7) | Setara board (t/bulan, yield 2,5%) |
|---|---|---|---|
| L2 melampaui L1 | 6,3 | 6,3–6,3 | 251 |
| L3 melampaui L2 | 76,8 | 53,4–140,0 | 3.072 |
| L3 melampaui L1 | 14,4 | 13,7–15,2 | 575 |

CAPEX S0–S1 dan S3 serta jumlah operator ikut skala (§1: eksp_capex, eksp_operator); tungku S2 tidak. Skala 7,5 t adalah skenario brief (300 t board/bulan). REMIND melaporkan ~175 t limbah elektronik/bulan semua jenis (§12), sehingga tonase board TV sebenarnya kemungkinan di bawah 300 t; pada skala di bawah titik silang L1–L2, model memilih L1.


Titik silang L2–L3 bergeser dengan p0 (§8) dan sangat peka terhadap selisih recovery Sn L2 vs L3 (kini 2,0 poin):

- Sn ke katode 98,5%: L3 melampaui L2 di 41,8 t solder/bulan.
- Sn ke katode 97,5%: L3 melampaui L2 di 76,8 t solder/bulan.
- Sn ke katode 96,0%: L3 melampaui L2 di 354,6 t solder/bulan.

## 7b. Unsur minor yang tidak diukur brief (Ag, Sb, Bi, As)

| Ag di umpan | Kredit Ag slime L3 (US$/th) | NPV L3 pada 7,5 t (US$ juta) | Level terbaik pada 7,5 t | L3 melampaui L2 (t solder/bulan) |
|---|---|---|---|---|
| 0,00% | 0 | 0,27 | L2 | 389,9 |
| 0,02% | 19.145 | 0,35 | L2 | 76,8 |
| 0,05% | 47.848 | 0,46 | L2 | 23,1 |
| 0,15% | 143.409 | 0,83 | L3 | 4,4 |
| 0,30% | 286.413 | 1,38 | L3 | 1,6 |

Pada suhu desain, Ag tidak menguap di S2 [@us938] sehingga tetap di crude tin (L2, tidak dibayar) dan baru terpisah ke slime di S3. Harga Ag US$1.607/kg, payable slime 70%. Kadar Ag menggeser titik silang L2–L3, jadi assay Ag adalah informasi yang menentukan keputusan, bukan sekadar pelengkap. Base 0,02% adalah inferensi: Sn/Pb umpan 1,08 (di bawah Sn63Pb37 = 1,70) berarti umpan hampir seluruhnya solder Sn-Pb tanpa Ag; satu lot solder 60/40 bekas mengandung 179 ppm Ag [@ferrell1976], tetapi itu solder bak *wave soldering*, bukan solder board TV. Ag 0,3% butuh ≥10% solder SAC305, tidak konsisten dengan rasio Sn/Pb terukur.

| Skala (t solder/bulan) | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|---|
| Ag minimum agar L3 > L2 | 0,218% | 0,137% | 0,105% | 0,067% | 0,042% |

Aturan keputusan: assay Ag pada solder; bila kadarnya di atas ambang pada skala operasi, bangun S3 (L3); bila di bawah, berhenti di L2. Ambang dihitung pada p0 base.

| Unsur | Batas LME [@lme] | Kadar maks. di umpan solder agar katode L3 lolos | Terukur di solder 60/40 bekas [@ferrell1976] |
|---|---|---|---|
| Sb | 0,050% | 0,25% | 0,125% (2 lot) |
| Bi | 0,030% | 0,15% | <0,002–0,02% |
| As | 0,030% | 0,15% | tidak diukur |

Asumsi konservatif: unsur tidak tersisih di S0–S2 dan 93,3% ke slime di S3 (batas bawah pada elektrorefining fluosilikat [@yang2025]; partisi pada elektrolit sulfat belum terverifikasi). Penguapan parsial Sb/As/Bi di S2 dan drossing S1 akan melonggarkan batas ini. Di atas batas, katode perlu elektrorefining dua tahap atau dijual di bawah spesifikasi LME. Rekomendasi: assay ICP-OES Ag, Sb, Bi, As pada tiga sampel solder.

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

## 9.1 Monte Carlo (7,5 t solder/bulan, p0 55%, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Rata-rata | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|---|
| L1 | -0,48 | 0,13 | 0,62 | 0,10 | 61% | 26% |
| L2 | -0,05 | 0,37 | 0,72 | 0,34 | 88% | 54% |
| L3 | -0,29 | 0,17 | 0,63 | 0,17 | 68% | 13% |

Peluang tidak ada level layak (L0 terbaik): 7%. Keputusan menurut rata-rata NPV: L2. p0 dipatok pada nilai base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 1–30 Pa), saling bebas.

## 9.2 Monte Carlo (4,4 t solder/bulan, p0 55%, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Rata-rata | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|---|
| L1 | -0,41 | -0,05 | 0,24 | -0,07 | 43% | 35% |
| L2 | -0,30 | -0,03 | 0,20 | -0,05 | 43% | 25% |
| L3 | -0,58 | -0,25 | 0,06 | -0,26 | 15% | 2% |

Peluang tidak ada level layak (L0 terbaik): 38%. Keputusan menurut rata-rata NPV: L0 (tidak ada level dengan rata-rata positif). p0 dipatok pada nilai base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 1–30 Pa), saling bebas.

## 9.3 Monte Carlo (30,0 t solder/bulan, p0 55%, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Rata-rata | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|---|
| L1 | -0,87 | 1,55 | 3,49 | 1,43 | 79% | 2% |
| L2 | 1,91 | 3,45 | 4,75 | 3,35 | 99% | 37% |
| L3 | 2,17 | 3,71 | 5,23 | 3,70 | 100% | 60% |

Peluang tidak ada level layak (L0 terbaik): 0%. Keputusan menurut rata-rata NPV: L3. p0 dipatok pada nilai base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 1–30 Pa), saling bebas.

## 9.4 Kepekaan terhadap p0 (4.000 iterasi per baris)

| p0 | Keputusan rata-rata pada 4,4 t (US$ juta) | Peluang L0 pada 4,4 t | EVPI pada 4,4 t (US$ rb) | Keputusan rata-rata pada 7,5 t (US$ juta) | Peluang L0 pada 7,5 t | EVPI pada 7,5 t (US$ rb) |
|---|---|---|---|---|---|---|
| 40% | L2 0,50 | 0% | 100 | L2 1,28 | 0% | 90 |
| 45% | L2 0,32 | 2% | 99 | L2 0,97 | 0% | 89 |
| 50% | L2 0,14 | 11% | 107 | L2 0,66 | 1% | 88 |
| 55% | L0 | 38% | 101 | L2 0,34 | 7% | 95 |
| 60% | L0 | 77% | 22 | L2 0,03 | 33% | 147 |
| 65% | L0 | 98% | 1 | L0 | 76% | 36 |
| 70% | L0 | 100% | 0 | L0 | 98% | 2 |
| acak 40–90% (tanpa faktur) | L0 | 65% | 87 | L0 | 47% | 297 |

Baris terakhir memakai sebaran p0 segitiga 40–55–90% seperti versi sebelumnya. Hasilnya mencerminkan pilihan sebaran itu, bukan ketidakpastian yang dihadapi REMIND, dan sebagian iterasinya membayar solder kasar lebih tinggi daripada paduan bersih.

## 9.5 Sensitivitas global (Sobol) dan nilai informasi (EVPI/EVPPI)

| Parameter | Sobol NPV L1 pada 4,4 t | EVPPI pada 4,4 t (US$) | Sobol NPV L2 pada 7,5 t | EVPPI pada 7,5 t (US$) | Sobol ΔNPV L3−L2 pada 30 t | EVPPI pada 30 t (US$) |
|---|---|---|---|---|---|---|
| d_pay_L1 | 0,75 | 57.951 | 0,00 | 43.973 | 0,00 | 0 |
| m_capex | 0,02 | 19.906 | 0,12 | 0 | 0,05 | 4.404 |
| pay_dross_sn | 0,09 | 11.624 | 0,13 | 0 | 0,00 | 0 |
| s1_pulih_a | 0,06 | 9.789 | 0,13 | 0 | 0,00 | 0 |
| d_pay_L2 | 0,00 | 2.841 | 0,06 | 0 | 0,09 | 17.033 |
| harga_sn | 0,01 | 2.812 | 0,04 | 0 | 0,00 | 0 |
| s1_terbawa | 0,02 | 2.785 | 0,05 | 0 | 0,00 | 0 |
| s1_sn_per_lain | 0,02 | 2.297 | 0,04 | 0 | 0,00 | 0 |
| w_v1 | 0,01 | 1.809 | 0,05 | 0 | 0,00 | 0 |
| m_opex | 0,01 | 440 | 0,01 | 0 | 0,00 | 0 |
| s2_p | 0,00 | 367 | 0,07 | 1.336 | 0,08 | 0 |
| s2_dt_industri | 0,00 | 329 | 0,13 | 11.076 | 0,18 | 0 |
| harga_pb | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| d_pay_L3 | 0,00 | 0 | 0,00 | 0 | 0,08 | 20.281 |
| capex_pulih_a | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s2_sn_kondensat | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s2_pb_di_crude | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |
| s1_cu_sisa | 0,00 | 0 | 0,01 | 0 | 0,00 | 0 |
| s3_sn_ke_katoda | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |
| x_ag | 0,00 | 0 | 0,00 | 6.780 | 0,25 | 57.354 |
| eta_vdf | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| v_sel | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| ce_er | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s2_jam_panas | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| harga_ag | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |
| pay_ag_slime | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |

Sobol = indeks Sobol orde-1 (S₁), porsi varians output yang dijelaskan parameter itu sendiri. EVPPI = kenaikan harapan NPV bila nilai parameter itu diketahui pasti sebelum memilih level (L0–L3). EVPI semua parameter: US$100.138 pada 4,4 t, US$94.609 pada 7,5 t, US$192.513 pada 30 t. EVPPI tidak aditif: jumlahnya dapat melebihi EVPI. Estimasi binning 20 bin dari sampel §9.1, §9.2, dan §9.3; parameter acak (dummy) memberi EVPPI 0, jadi nilai > 0 bukan noise. Bila EVPPI kecil sementara indeks Sobol besar, parameter itu menentukan besar NPV tetapi tidak mengubah keputusan level.

## 9.6 Nilai data Fase 0 (aturan gabungan)

| Skala (t/bulan) | Bangun sekarang (US$ rb) | Data Fase 0 lalu uji gabungan (US$ rb) | Informasi sempurna (US$ rb) | Nilai data Fase 0 (US$ rb) | Peluang membangun | Peluang rugi bila membangun | Peluang jalur paket | Peluang rugi jalur paket |
|---|---|---|---|---|---|---|---|---|
| 4,4 | 0 | 89 | 100 | 89 | 61% | 10% | 21% | 20% |
| 7,5 | 343 | 412 | 437 | 70 | 95% | 5% | 36% | 9% |

Harapan NPV pada p0 base. Bangun sekarang = level dengan rata-rata NPV tertinggi (L0 bila semua negatif). Uji gabungan: besaran yang diukur di Fase 0 (payable paduan, payable crude tin, payable katode, pemulihan pemisah dross, lelehan terbawa, harga dross, CAPEX, CAPEX pemisah dross, tekanan tungku, kadar Ag, variasi umpan) diketahui, parameter lain base, lalu dipilih level dengan NPV tertinggi bila positif. Peluang rugi sisa berasal dari besaran yang tidak diukur (harga Sn, OPEX, Sn di kondensat, dan lainnya). Nilai data Fase 0 adalah batas atas biaya Fase 0 yang masih menguntungkan. Jalur paket = NPV L1 < 0 tetapi level lain positif, sehingga L1 dan L2 (atau L3) diajukan sekaligus (Gambar 3, Lampiran L.1). Nilai data adalah batas atas, karena Fase 0 dianggap mengukur tanpa galat: pemulihan dari uji lab 50–100 kg disamakan dengan skala penuh, dan penawaran CAPEX dengan biaya akhir. Karena itu peluang rugi sisa adalah batas bawah.

## 10.1 Tornado NPV L2 (7,5 t solder/bulan)

| Parameter | Rendah | Tinggi | NPV rendah (US$ juta) | NPV tinggi (US$ juta) | Rentang |
|---|---|---|---|---|---|
| Payable solder kasar saat ini p0 | 0,4 | 0,7 | 1,63 | -0,29 | 1,92 |
| Pemulihan pemisah dross | 0,4 | 0,9 | 0,19 | 0,79 | 0,60 |
| Pengali CAPEX | 0,5 | 2 | 0,85 | 0,30 | 0,55 |
| Kredit Sn dross Cu_{6}Sn_{5} (fraksi LME) | 0 | 0,4 | 0,53 | 1,03 | 0,50 |
| Geser payable produk (fraksi LME) | -0,05 | 0,03 | 0,42 | 0,81 | 0,40 |
| Harga Sn (US$/t) | 36.000 | 49.000 | 0,52 | 0,91 | 0,39 |
| Variasi umpan (0=Y2, 1=V1) | 1 | 0 | 0,32 | 0,67 | 0,35 |
| Lelehan terbawa dross (kg/kg padatan) | 2,8 | 0,8 | 0,47 | 0,77 | 0,31 |
| Sn terikat Fe/Ni (kg/kg lain) | 2 | 0 | 0,52 | 0,81 | 0,30 |
| Pengali OPEX tetap | 0,8 | 1,3 | 0,73 | 0,58 | 0,15 |
| ΔT S2 di atas kesetimbangan MIVM (K) | 323 | 0 | 0,53 | 0,67 | 0,14 |
| Pb di crude tin S2 (fraksi massa) | 0,03 | 0,005 | 0,56 | 0,67 | 0,10 |
| Tekanan S2 (Pa) | 30 | 1 | 0,61 | 0,67 | 0,06 |
| Sn di kondensat S2 (fraksi massa) | 0,011 | 0,0005 | 0,65 | 0,70 | 0,05 |
| CAPEX pemisah dross (US$) | 25.000 | 6.250 | 0,65 | 0,67 | 0,02 |
| Masa susut pajak (tahun) | 16 | 8 | 0,67 | 0,68 | 0,01 |
| Efisiensi termal VDF (950 .. 480 kWh/t) | 0,17 | 0,34 | 0,66 | 0,67 | 0,01 |
| Jam pemanasan tungku per kampanye | 10 | 4 | 0,66 | 0,67 | 0,01 |

## 10.2 Tornado NPV L1 (4,4 t solder/bulan)

| Parameter | Rendah | Tinggi | NPV rendah (US$ juta) | NPV tinggi (US$ juta) | Rentang |
|---|---|---|---|---|---|
| Payable solder kasar saat ini p0 | 0,4 | 0,7 | 0,82 | -0,33 | 1,15 |
| Geser payable paduan L1 (fraksi LME) | -0,3 | 0,05 | -0,66 | 0,39 | 1,05 |
| Pemulihan pemisah dross | 0,4 | 0,9 | -0,02 | 0,31 | 0,33 |
| Kredit Sn dross Cu_{6}Sn_{5} (fraksi LME) | 0 | 0,4 | 0,16 | 0,46 | 0,30 |
| Geser payable produk (fraksi LME) | -0,05 | 0,03 | 0,09 | 0,33 | 0,24 |
| Lelehan terbawa dross (kg/kg padatan) | 2,8 | 0,8 | 0,14 | 0,30 | 0,17 |
| Harga Sn (US$/t) | 36.000 | 49.000 | 0,18 | 0,35 | 0,17 |
| Sn terikat Fe/Ni (kg/kg lain) | 2 | 0 | 0,16 | 0,33 | 0,16 |
| Variasi umpan (0=Y2, 1=V1) | 1 | 0 | 0,08 | 0,24 | 0,16 |
| Pengali CAPEX | 0,5 | 2 | 0,30 | 0,14 | 0,16 |
| Pengali OPEX tetap | 0,8 | 1,3 | 0,29 | 0,17 | 0,12 |
| CAPEX pemisah dross (US$) | 25.000 | 6.250 | 0,23 | 0,25 | 0,01 |

Baris dengan rentang < US$0,01 juta tidak ditampilkan.


## 11. Validasi terhadap data independen

| Besaran | Model | Pembanding | Sumber | Status |
|---|---|---|---|---|
| γ_Pb, γ_Sn (x_Pb 0,5; 1.050 K) | 1,514; 1,178 | 1,514; 1,178 | Tabel 6 [@gao2018] (sumber parameter, bukan uji independen) | sesuai (<0,1%); sesuai (<0,1%) |
| Pb residu, 982 °C & 1,2 Pa | 0,65% | 0,6–10% | [@us938] | dalam rentang (model = kesetimbangan, batas bawah) |
| Sn di kondensat Pb, skala lab | 0,012% (Rayleigh); 0,730% (dipakai) | 0,085–0,35% (1.173–1.273 K, 20 Pa) | [@kong2012] | batas bawah Monte Carlo 0,05%; nilai dipakai = data industri |
| Sn di kondensat Pb, skala industri | 0,730% | 0,61–0,85% | [@cn827] tahap 1, 20 t, 0,5 Pa, 1.100–1.150 °C (umpan Pb 65–67%, Sb 6–13%) | dalam rentang; Sb ikut menguap, batas atas Monte Carlo 1,1% mencakupnya |
| Sn tertahan di residu S2 (direct yield) | 99,20% pada 1.255 K | 99,41–99,99% pada 1.173 K; 97,60–97,80% pada 1.473 K; interpolasi 98,9% pada 1.255 K | [@pu2018] (crude tin 5% Pb, 80 g, 5 Pa) | dalam rentang interpolasi (konservatif: umpan uji ber-As/Sb/Bi) |
| Direct yield Sn S2, skala industri | 99,20% | 98,8–99,6% (tahap 1) | [@cn827] | dalam rentang |
| Energi S2 (kWh/t paduan) | 597 | ~600; 480–950 | [@jia2013] (η_vdf dikalibrasi ke sini, bukan uji independen); [@chmm] | selisih -0,5% |
| Energi S2 efektif dengan kampanye (kWh/t paduan) | 929 | 792–850; ≤950 | [@cn827]; [@chmm] (jam pemanasan = asumsi) | dalam rentang |
| Energi S3 (kWh/t katode) | 196 | 180–220 DC | [@mysteel] (elektrolit asam); V_sel dan CE dari [@gb50919], bukan dari pembanding ini | dalam rentang |

Catatan [@pu2018]: angka 98,67% di abstraknya adalah kadar Sn residu, bukan recovery. Umpannya crude tin (5% Pb), bukan paduan ~50% Pb, dan uji skala 80 g; kehilangan Sn di sana termasuk penguapan bersama As/Sb/Bi. Model memakai Sn di kondensat dari data industri [@cn827]; dampak rentang lebar ada di tornado §10.

**Kepekaan terhadap angka pembanding lain**

| Skenario | NPV L2 pada 7,5 t (US$ juta) | Level terbaik pada 7,5 t | L3 melampaui L2 (t/bulan) |
|---|---|---|---|
| Base | 0,67 | L2 | 76,8 |
| Energi S2 = 821 kWh/t (titik tengah paten dua tahap) alih-alih 600 | 0,66 | L2 | 76,7 |
| V_sel 0,30 V, CE 0,92 (151 kWh/t) alih-alih 0,35 V, 0,85 | 0,67 | L2 | 76,5 |
| p0 = 60% | 0,35 | L2 | 70,8 |
| p0 = 70% | -0,29 | L0 | 60,7 |
| Tungku penjual 10 Pa (suhu dinaikkan untuk Pb 1%) | 0,66 | L2 | 76,8 |
| Tungku penjual 30 Pa (suhu dibatasi 1.200 °C) | 0,61 | L1 | 49,5 |
| Tungku 10 Pa tanpa menaikkan suhu (982 °C) | 0,30 | L1 | 6,4 |

Energi dan parameter elektrolisis menggeser NPV kurang dari US$0,05 juta dan tidak mengubah level terbaik. p0 menentukan apakah ada level yang layak (lihat §6 dan §8).

## 12. Konteks REMIND dan pasar

| Fakta | Nilai | Implikasi ke model | Sumber |
|---|---|---|---|
| Pendanaan REMIND (Mei 2025) | US$1,3 juta | CAPEX L2 = 25%, L3 = 48% dari putaran itu | [@remind2025] |
| Rencana REMIND | fasilitas pemurnian hidro- dan pirometalurgi dalam 1–3 tahun | dana itu untuk pemisahan fisik; CAPEX L2–L3 butuh pendanaan tambahan yang memang direncanakan REMIND. Jendela 1–3 tahun dihitung sejak Mei 2025 (berakhir ~Mei 2028): pada jalur AMDAL, L1 beroperasi ~akhir 2028, di luar jendela; hanya jalur UKL-UPL yang masuk (Lampiran L.3) | [@remind2025] |
| Limbah elektronik diolah | ~3.500 t (Sep 2023–Mei 2025) ≈ 175 t/bulan, semua jenis; target 6.000 t pada akhir 2025 (≈357 t/bulan) | laju historis ≈ 4,4 t solder/bulan bila semua board TV (porsi board menarik ke bawah); target 6.000 t setara ≈ 8,9 t solder/bulan, di atas titik silang L1–L2 (§7) | [@remind2025] |
| Yield solder dari board | 2,5%, belum diukur di REMIND | skala di §7–§8 dihitung untuk rentang lebar | [@brief] |
| Pembeli domestik | belum ada kuotasi tertulis | p0 dan payable L1–L3 tetap asumsi; kuotasi adalah data pertama yang dicari | asumsi tim |
| Ekspor | Permendag 5 dan 6/2026 mengubah syarat ekspor komoditas strategis | asumsi jual domestik; ekspor = risiko regulasi | [@hukumonline2026] |
