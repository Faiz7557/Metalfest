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
| eskalasi | 0 | fraksi/tahun | 0 = harga dan biaya datar (base). WACC brief 12% dibaca nominal, jadi base konservatif (setara memakai 12% sebagai tingkat riil); §5c menguji eskalasi = inflasi |
| inflasi | 0,025 | fraksi/tahun | titik tengah sasaran inflasi BI 2,5±1% untuk 2026-2027 (riset putaran4) |
| tunda_amdal_bulan | 18 | bulan | Lampiran L: data Fase 0 bulan 0-6, AMDAL bulan 6-18, konstruksi L1 mulai bulan 18; dokumen AMDAL dibayar ~bulan 12 |
| tunda_uklupl_bulan | 9 | bulan | Lampiran L: jalur cepat RKL-RPL rinci kawasan industri, G0 di bulan 9 |
| solder_t_bulan | 7,5 | t/bulan | brief: 300 t board x yield 2,5% |
| x_sn | 0,4339 | fraksi massa | brief, Y2 dengan flux |
| x_pb | 0,4005 | fraksi massa | brief, Y2 dengan flux |
| x_al | 0,0986 | fraksi massa | brief, Y2 dengan flux |
| x_cu | 0,0457 | fraksi massa | brief, Y2 dengan flux |
| x_lain | 0,0214 | fraksi massa | brief, Zn+Ca+Ni+Fe |
| f_zn_lain | 0,4 | fraksi dari x_lain | inferensi dari perubahan Zn terukur −52,8% dengan flux (model/output_rm1.md §3): Zn 28-50% dari Zn+Ca+Ni+Fe, ~0,6-1,1% solder. Zn larut di lelehan (eutektik Sn-Zn ~9% Zn), tidak ikut dross padat S1; menguap ke kondensat di S2 |
| l1_spek | 1 | 0/1 | 1 = paduan L1 dimurnikan ke spesifikasi solder Sn-Pb (drossing oksidatif Zn + sulfur Cu) agar payable L1 berlaku; 0 = paduan S1 dijual tanpa langkah ini |
| zn_spek_l1 | 0,00001 | fraksi massa | batas Zn ISO 9453:2006 untuk Sn50/Sn60/Sn63 (0,001%; ASTM B32 0,005%) (audit/putaran3/riset_spesifikasi_zn_sulfur.md) |
| cu_spek_l1 | 0,0008 | fraksi massa | batas Cu ISO 9453:2006 dan ASTM B32 (0,08%); Cu sisa CALPHAD 0,16% = 2x batas |
| logam_per_zn | 3 | kg Sn+Pb/kg Zn dibuang | asumsi tim: logam terbawa terak ZnCl2/ZnO (sumber tidak ditemukan; Zn teroksidasi sebelum Sn, model/output_rm1.md §1) |
| nh4cl_per_zn | 2,5 | kg/kg Zn | 1,5x stoikiometri Zn + 2NH4Cl -> ZnCl2 (1,64 kg/kg); perlakuan SnCl2 atau NaOH dilaporkan mencapai Zn 10-15 ppm (ringkasan dokumen pindaian, keyakinan rendah) |
| harga_nh4cl | 250 | US$/t | asumsi tim, harga indikatif |
| s_per_cu | 0,33 | kg S/kg Cu dibuang | ~130% stoikiometri Cu2S (0,252) dari ringkasan paten; Cu2S dominan di bawah 250 C dan Cu dapat <0,0024% (abstrak JOM 2026) (riset putaran3) |
| logam_per_cu_s | 3 | kg Sn+Pb/kg Cu dibuang | asumsi tim: logam terbawa dross Cu2S (sumber tidak ditemukan) |
| harga_s | 200 | US$/t | asumsi tim, harga indikatif sulfur |
| s_ke_so2 | 0,3 | fraksi S | asumsi tim: porsi sulfur terbakar menjadi SO2 (sumber tidak ditemukan) |
| capex_spek_l1 | 10.000 | US$ | asumsi tim: pengaduk + kap isap SO2/fume untuk langkah Zn dan sulfur |
| vd2_t | 1.322,15 | K | lintasan kedua distilasi vakum (L3v): 1.049 C, Metallo VD2 [US 2022/0074022 A1 [0219]] |
| vd2_p | 0,5 | Pa | Metallo VD2 [0219]; tungku S2 desain 1,2 Pa, jadi perlu pompa tambahan (capex L3v) |
| vd2_pb_produk | 0,0003 | fraksi massa | target di bawah LME 0,050%; Metallo VD2 bottom 0,0011% (Tabel 7, keyakinan sedang); dipakai 0,03% konservatif |
| s2_henti | 0 | fraksi tahun | skenario §4d: porsi tahun saat tungku S2 tidak tersedia dan paduan S1 dijual seharga produk L1; 0 = base |
| vd2_sn_overhead | 0,063 | fraksi Sn crude | inferensi dari neraca Metallo VD2; overhead didaur ke S2 (energi saja) |
| x_sb | 0,00125 | fraksi massa | tidak diukur brief. Base = satu-satunya data terukur, solder 60/40 bekas 0,125% (2 lot, bak wave soldering, bukan board TV) [@ferrell1976]; ISO 9453 mengizinkan 0,20% (kelas E 0,05%) [@iso9453]. Rentang 0-0,20% di Monte Carlo. Sb ikut Sn di S0-S2 (Metallo VD1: residu 1,98% Sb [@us022]) |
| vd2_sb_buang | 0,83 | fraksi Sb | inferensi Metallo VD2 Tabel 7 [@us022]: Sb 2,1% -> 0,38% di residu dengan umpan Pb tambahan (keyakinan sedang); Bi dan As tidak dikredit |
| pay_l3v_offspek | 0,93 | fraksi LME | bila produk L3v di luar spesifikasi LME (Sb >0,050% atau total pengotor >0,15%), dijual setara crude tin (payable L2) |
| l1_sn_target | 0,45 | fraksi massa | paduan L1 diencerkan dengan Pb murni agar masuk S-Pb55Sn45 ISO 9453 (Sn 44,5-45,5%), syarat standar produk Permen LHK 6/2021 Pasal 109 [@permenlhk6]; 0 = tanpa penyesuaian. Biaya bersih = Pb dibeli pada LME, dibayar kembali pada payable Pb L1 |
| cu_spek_l3v | 0,0003 | fraksi massa | Cu crude sebelum VD2 (sulfur): Cu tidak menguap, jadi produk <= LME 0,050% |
| x_nonlogam | 0 | fraksi massa solder kasar | tidak diberikan brief (komposisi ternormalisasi). Total logam terukur naik 15% dengan flux, sama untuk Sn, Pb, Al (model/output_rm1.md §2), jadi sampel memuat non-logam. Base 0 = basis logam; 0-20% di §2b. Non-logam keluar ke skim S0; CAPEX dan OPEX variabel tetap per t solder kasar |
| x_ag | 0,0002 | fraksi massa | tidak diukur di brief; satu lot solder 60/40 bekas memuat 179 ppm Ag [@ferrell1976]. Rasio Sn/Pb tidak dipakai sebagai bukti, karena rasio yang sama dapat dijelaskan kehilangan Sn di hulu. Rentang 0-0,15% di Monte Carlo (setara <=5% massa solder SAC305); campuran SAC sampai 10% diuji di §7b |
| harga_ag | 1.607 | US$/kg | asumsi tim, US$50/oz (kisaran harga Okt 2026) |
| pay_ag_slime | 0,7 | fraksi | asumsi; payable Ag dalam slime S3 dari refiner logam mulia |
| w_v1 | 0 | - | bobot campuran komposisi V1 (0 = Y2 murni); dipakai Monte Carlo |
| s0_al_keluar | 0,95 | fraksi | asumsi; Al logam padat terbawa (kelarutan rendah) |
| s0_cu_keluar | 0,15 | fraksi | asumsi; intermetalik kasar |
| s0_lain_keluar | 0,5 | fraksi | asumsi |
| s0_snpb_ke_skim | 0,06 | fraksi | asumsi; logam basah terbawa skim, setara 0,45 kg per kg padatan sebelum sweating (dross S1 1,5). Rentang 0,03-0,15 di Monte Carlo; diukur di uji lab Fase 0 |
| s0_sweating | 0,7 | fraksi | asumsi; logam skim yang dipulihkan lewat sweating |
| s1_cu_ke_cu6sn5 | 0,966 | fraksi Cu | CALPHAD §3c (96,6% Cu mengendap sebagai Cu_{6}Sn_{5}); sisanya ke Cu2S |
| s1_terbawa | 1,5 | kg lelehan/kg padatan dross | median sumber dross Cu industri (rentang 0,8-2,8 di Monte Carlo): dross Cu timbal kasar ~50% Pb logam terbawa, Tabel II 47,6% = 0,9-1,0 kg/kg [@us507]; Pb yang dibebaskan dari dross Cu 2,0 (Gbr. 1) dan 2,6-2,8 kg/kg (Contoh 1-2), dross solder Cu-Sn Pb 45% = >=0,8 kg/kg [@us761]. Analogi: dross sumber berbasis sulfida pada bullion Pb, bukan Cu_{6}Sn_{5} di Sn-Pb |
| s1_sn_per_lain | 1 | kg Sn/kg Zn+Ca+Ni+Fe | asumsi; Fe dan Ni mengikat Sn sebagai FeSn2 (4,25 kg Sn/kg Fe) dan Ni3Sn4 (2,70 kg Sn/kg Ni), Zn dan Ca tidak. Porsi Fe+Ni dalam 'lain' tidak diukur; rentang 0-2 |
| s1_cu_sisa | 0,0016 | fraksi massa | CALPHAD [@pycalphad; @nist]: Cu larut di lelehan 52Sn-48Pb setimbang dengan Cu_{6}Sn_{5} pada 250 C; 0,38% pada 300 C, 0,86% pada 350 C (§3c). Tanpa kredit langkah sulfur; Cu sisa ikut crude tin S2 lalu ke slime S3 |
| s1_oksida | 0,01 | fraksi Sn/Pb | asumsi; Sn dan Pb teroksidasi ke dross |
| s1_dross_pulih | 0,4 | fraksi | asumsi tim, hanya untuk skenario tanpa unit pemulihan: logam Sn-Pb di dross oksida yang dipulihkan dengan pengepresan; Sn di Cu_{6}Sn_{5} tidak pulih dengan cara ini |
| dross_b3 | 0 | 0/1 | skenario: 1 = dross S1 diserahkan ke pengelola limbah B3 berizin tanpa kompensasi (kredit 0 + biaya_b3); 0 = diserahkan ke pemanfaat limbah B3 berizin dengan kompensasi pay_dross_sn (base) |
| biaya_amdal | 650.000.000 | Rp | asumsi tim: dokumen AMDAL industri kecil Rp0,3–1 miliar (perkiraan, belum ada penawaran; diminta di langkah 0e). Dibayar setelah pra-gerbang G0a, ~12 bulan sebelum konstruksi L1 |
| biaya_uklupl | 150.000.000 | Rp | asumsi tim: dokumen RKL-RPL rinci + Persetujuan Teknis; belum ada penawaran (§5c) |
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
| d_pay_L3v | 0 | poin | geser payable Sn L3v saja (Monte Carlo, acak bebas per level) |
| pen_pb | 1 | poin payable / 1% Pb | asumsi; potongan payable Sn crude tin L2 per 1% Pb di atas 1%, tanpa kuotasi pembeli |
| capex_rinci | 1 | 0/1 | 1 = CAPEX dari daftar alat CAPEX_RINCI + baris K3 dan sewa bangunan di OPEX (§5g); 0 = angka bulat per level |
| sewa_m2 | 42.500 | Rp/m2/bulan | iklan sewa pabrik/gudang Cikupa-Balaraja Rp30-55 rb/m2/bulan (riset putaran4, keyakinan sedang-rendah); kawasan harus berizin untuk peleburan logam dan limbah B3 |
| kontingensi | 0,2 | fraksi CAPEX | asumsi tim; 15-25% lazim untuk estimasi Kelas 5. Hanya berlaku untuk CAPEX rinci (capex_rinci = 1) |
| m_tungku | 1 | x | pengali harga FOB tungku S2 (tornado dan skenario); listing US$50 rb belum dikonfirmasi vendor |
| m_capex | 1 | x | pengali CAPEX (Monte Carlo/tornado); estimasi kelas rendah, rentang 0,5-2 |
| eksp_capex | 0,6 | - | aturan six-tenths untuk CAPEX S0-S1 dan S3 terhadap skala (basis 7,5 t solder/bulan). CAPEX tungku S2 tetap: satu tungku baru jenuh jauh di atas skala REMIND (§4b) |
| eksp_operator | 0,25 | - | asumsi; jumlah operator sebanding skala^{0,25} (basis 7,5 t solder/bulan) |
| ramp | 1 | 0/1 | 1 = tahun 1 memakai masa naik produksi per level (LEVEL ramp1), 0 = penuh sejak tahun 1 |
| m_opex | 1 | x | pengali OPEX tetap (Monte Carlo/tornado) |
| rawat | 0,05 | fraksi CAPEX/tahun | asumsi tim |
| pajak | 0,22 | fraksi | PPh badan [@uu7] |
| susut_tahun | 16 | tahun | garis lurus; harta yang tidak tercantum di lampiran peraturan masuk Kelompok 3 (16 th) [@pmk72]; penggolongan per jenis mesin belum diverifikasi, jadi Kelompok 2 (8 th) diuji di tornado |
| modal_kerja_bulan | 2 | bulan | asumsi; 1 bulan Sn dalam proses dan lot jual minimum + 1 bulan termin bayar pembeli, dinilai pada payable L0 |
| s2_kapasitas | 6 | t paduan/hari | listing penjual [@alibaba]; penjual lain menawarkan unit 5-100 kg/batch [@dming] dan 5-10 t/hari [@chmm]. Klaim penjual, bukan data operasi. Tabel model di listing yang sama mencantumkan 100-130 kg/jam (2,4-3,1 t/hari): pada 2,4 t/hari satu kampanye butuh ~18 jam distilasi (dua shift) dan utilisasi 7,4%; NPV base tetap karena kru S2 terpisah, skenario kru bersama turun ~US$0,01 juta |
| s2_daya_kw | 100 | kW | spesifikasi penjual unit Pb-Sn 5-10 t/hari [@chmm] |
| s2_jam_shift | 8 | jam | distilasi per kampanye dibatasi satu shift agar dua operator hadir penuh (PP 35/2021 [@pp35]); pemanasan 6 jam berjalan otomatis sebelumnya |
| s2_jam_panas | 6 | jam | asumsi; pemanasan dari dingin ke suhu operasi pada daya penuh (rentang 4-10 jam) |
| s2_alpha | 0,13 | - | koefisien penguapan efektif terlumpuk (permukaan + difusi cair + lapisan uap), diturunkan dari koefisien perpindahan massa Pb terukur 2,7e-6 sampai 1,9e-5 m/s pada 1.200-1.400 K, 10 Pa (Zhao dkk., Vacuum 141 (2017) 10-14, hanya abstrak); rentang 0,05-0,30 (riset putaran4) |
| s2_luas | 9 | m2 | turunan, bukan data vendor: ~1,5 m2 per t/hari untuk tungku multi-tray (0,65-3,9) x 6 t/hari; luas sebenarnya dimintakan ke vendor (riset putaran4) |
| s2_kru_bersama | 0 | 0/1 | skenario: 1 = S2 dijalankan operator L1 dengan lembur, tanpa 2 operator tetap |
| jam_kerja_bulan | 173 | jam | upah sejam = 1/173 upah sebulan, PP 35/2021 Pasal 32 [@pp35] |
| faktor_lembur | 2 | x | jam lembur ke-1 1,5x, berikutnya 2x, PP 35/2021 Pasal 31 [@pp35] |

| Level | Produk | Payable Sn | Payable Pb | CAPEX kumulatif (US$) | Operator | Supervisor | Lab + K3 + B3 (US$/th) | OPEX variabel (US$/t umpan) |
|---|---|---|---|---|---|---|---|---|
| L1 | Paduan Sn-Pb bersih (S0-S1) | 85% | 60% | 309.000 | 4 | 1 | 33.000 | 52 |
| L2 | Crude tin ~99% + kondensat Pb (S0-S2) | 93% | 70% | 633.600 | 7 | 1 | 39.000 | 89 |
| L3 | Katode Sn >=99,9% (S0-S3) | 98% | 70% | 913.200 | 10 | 2 | 51.000 | 165 |
| L3v | Sn >=99,85% lewat distilasi vakum dua lintasan (S0-S2 + VD2) | 98% | 70% | 691.020 | 8 | 1 | 45.000 | 95 |

Sumber level: payable Sn: asumsi tim, dari biaya pengolahan konsentrat Sn ~3-4% nilai logam (belum terverifikasi ke sumber primer). Payable Pb kondensat: 70%, di atas harga lapak soft lead 52-65% LME [@metalcharts] karena kondensat ~98% Pb lebih bersih. CAPEX per alat, kontingensi, dan sumbernya di §5g; kelas estimasi AACE Kelas 5 (-50%/+100%).

## 2. Neraca massa per bulan (7,5 t solder; logam saja, kg)

| Aliran | Total | Sn | Pb | Al | Cu | Ca+Ni+Fe | Zn | Ag (skenario) | Kadar Sn |
|---|---|---|---|---|---|---|---|---|---|
| umpan | 7.500 | 3.253 | 3.003 | 739 | 343 | 96 | 64 | 1,5 | 43,38% |
| skim_S0 | 947 | 59 | 54 | 702 | 51 | 48 | 32 | 0,0 | 6,19% |
| dross_S1 | 1.103 | 608 | 126 | 37 | 283 | 48 | 1 | 0,1 | 55,11% |
| paduan_S1 | 5.451 | 2.587 | 2.823 | 0 | 9 | 0 | 31 | 1,4 | 47,46% |
| dross_L1 | 141 | 50 | 55 | 0 | 4 | 0 | 31 | 0,0 | 35,86% |
| paduan_L1 | 5.310 | 2.537 | 2.768 | 0 | 4 | 0 | 0 | 1,4 | 47,77% |
| kondensat_S2 | 2.848 | 21 | 2.797 | 0 | 0 | 0 | 31 | 0,0 | 0,72% |
| crude_S2 | 2.602 | 2.566 | 26 | 0 | 9 | 0 | 0 | 1,4 | 98,62% |
| katoda_S3 | 2.502 | 2.502 | 0 | 0 | 0 | 0 | 0 | 0,0 | 100,00% |
| slime_S3 | 100 | 64 | 26 | 0 | 9 | 0 | 0 | 1,4 | 64,06% |
| dross_L3v | 32 | 23 | 0 | 0 | 8 | 0 | 0 | 0,0 | 74,25% |
| kondensat_L3v | 25 | 0 | 25 | 0 | 0 | 0 | 0 | 0,0 | 0,73% |
| produk_L3v | 2.546 | 2.543 | 1 | 0 | 1 | 0 | 0 | 1,4 | 99,88% |

Cabang L1 (dross_L1, paduan_L1) adalah rute alternatif dari paduan_S1, bukan aliran rute penuh: neraca L1 = skim_S0 + dross_S1 + dross_L1 + paduan_L1.

Penutupan neraca rute penuh: masuk 7.500 kg, keluar 7.500 kg. Slime S3: Pb sebagai PbSO4 ≈ 38 kg + Sn 64 kg (slime + bleed elektrolit). Reagen tidak masuk neraca massa (biaya sulfur dan NH4Cl cabang L1/L3v masuk OPEX, §3d). Pengotor katode tidak dimodelkan (kadar 100% di tabel adalah nilai model, bukan ukuran); targetnya ≥99,9% Sn.

## 2b. Basis massa: fraksi non-logam di solder kasar

Brief memberi komposisi ternormalisasi. Total logam terukur naik 15% dengan flux (Sn, Pb, Al sama; `model/output_rm1.md` §2), jadi solder kasar memuat non-logam (oksida, residu flux) yang besarnya belum diukur. Tabel ini menghitung ulang bila sebagian massa 7,5 t adalah non-logam yang keluar ke skim S0; CAPEX dan OPEX variabel tetap per t solder kasar.

| Non-logam | Sn umpan (kg/bulan, 7,5 t) | NPV L1 pada 4,4 t (US$ juta) | NPV L2 pada 7,5 t (US$ juta) | Terbaik pada 4,4 t | Terbaik pada 7,5 t | Skala min. L1 (t solder kasar/bulan) | Silang L1-L2 (t) |
|---|---|---|---|---|---|---|---|
| 0% | 3.253 | -0,02 | 0,22 | L0 | L1 | 4,6 | 8,0 |
| 10% | 2.928 | -0,07 | 0,09 | L0 | L1 | 5,4 | 9,0 |
| 15% | 2.765 | -0,10 | 0,02 | L0 | L1 | 5,9 | 9,5 |
| 20% | 2.603 | -0,12 | -0,05 | L0 | L1 | 6,4 | 10,1 |

Data yang memutus: total analisis sebelum normalisasi, atau kadar oksigen/LOI solder kasar (Fase 0).

## 3. Recovery dan kemurnian per tahap

| Tahap | Recovery Sn ke produk tahap itu | Produk | Kadar Sn produk |
|---|---|---|---|
| S0 liquation | 98,2% | lelehan bebas Al | – |
| S1 drossing + spesifikasi L1 (cabang) | 78,0% | paduan Sn-Pb lolos ISO 9453 | 47,8% |
| S2 distilasi vakum | 78,9% | crude tin | 98,62% |
| S3 elektrorefining | 76,9% | katode Sn | target ≥99,90 (Pb ≤0,050) |
| S3v sulfur + distilasi kedua (alternatif) | 78,2% | Sn L3v | 99,88% |

Spesifikasi LME (BS EN 610) [@lme]: Sn ≥99,85%, Pb ≤0,050%, Cu ≤0,050%. Crude tin S2 (1,0% Pb) belum memenuhi; L3, dan L3v bila assay lolos, yang menargetkan spesifikasi ini.

Kehilangan Sn terbesar ada di dross S1: tanpa pemulihan dross, Cu_6Sn_5, intermetalik Fe/Ni, oksida, dan lelehan terbawa mengunci 1.153 kg Sn/bulan (35,4% Sn umpan). Tanpa unit pemulihan (pengepresan 40%) sisa 880 kg; dengan pemisahan solder-dross rute usulan (80%) sisa 608 kg.

## 3d. Spesifikasi produk dan cabang pemurnian L1

| Unsur | ISO 9453:2006 Sn50/Sn60/Sn63 maks. [@iso9453] | Paduan S1 (tanpa langkah spesifikasi) | Produk L1 | LME Sn99,85 maks. [@lme] | Crude tin S2 | Produk L3v |
|---|---|---|---|---|---|---|
| Cu | 0,08% | 0,159% | 0,080% | 0,050% | 0,333% | 0,030% |
| Zn | 0,001% | 0,565% | 0,001% | 0,0010% | 0,000% | 0,000% |
| Pb | sisa (Sn50: Sn 49,5–50,5%) | 51,789% | 52,124% | 0,050% | 0,996% | 0,030% |
| Sn | – | 47,461% | 47,768% | ≥99,85% | 98,617% | 99,885% |

Paduan S1 melanggar ISO 9453 pada Cu (CALPHAD 250 °C) dan Zn (larut, tidak ikut dross padat). Cabang L1 membuang Zn lewat drossing klorida (Zn teroksidasi sebelum Sn, `model/output_rm1.md` §1) dan Cu lewat sulfur (0,33 kg S/kg Cu). Dross L1 141 kg/bulan membawa 50 kg Sn; reagen US$3.035/th; SO₂ ~11 kg/th ke kap isap. Paduan 47,8% Sn tidak masuk paduan mana pun di ISO 9453, padahal produk pemanfaatan limbah B3 wajib memenuhi SNI atau standar setara (Permen LHK 6/2021 Pasal 109 [@permenlhk6]). Karena itu paduan diencerkan dengan 327 kg Pb/bulan menjadi S-Pb55Sn45 (Sn 45,0%); biaya bersihnya US$2.801/th dan sudah termasuk di angka reagen. Pb tambahan tidak ditampilkan di neraca §2.

| Skenario | NPV L1 pada 4,4 t (US$ juta) | NPV L1 pada 7,5 t (US$ juta) | Terbaik pada 4,4 t | Skala min. L1 (t/bulan) |
|---|---|---|---|---|
| Dengan langkah spesifikasi (base) | -0,02 | 0,25 | L0 | 4,6 |
| Tanpa langkah spesifikasi | 0,05 | 0,35 | L1 | 3,9 |

Payable L1 85% hanya dapat dipertahankan bila paduan lolos batas ini; tanpa langkah spesifikasi, paduan bersaing dengan solder skrap (~53–55% nilai Sn [@rockaway]).

## 3f. Alternatif L1: kristalisasi ke solder Sn60Pb40

Paduan S1 berada di sisi kaya Pb dari eutektik (61,9% Sn, 183 °C). Pendinginan mengendapkan kristal kaya Pb (≤19% Sn) dan meninggalkan cairan ~62% Sn, yang dapat diencerkan menjadi S-Sn60Pb40. Aturan tuas, 7,5 t solder/bulan; kristal dijual pada p0; CAPEX tambahan US$30 ribu (asumsi tim).

| Cairan terbawa kristal (kg/kg) | Porsi Sn ke cairan | Kadar Sn kristal | Payable Sn60Pb40 agar setara L1 |
|---|---|---|---|
| 0,0 | 87,0% | 19,0% | 90,3% |
| 0,3 | 74,2% | 28,9% | 96,3% |
| 0,6 | 61,5% | 35,1% | 104,9% |
| 1,0 | 44,5% | 40,5% | >120% |

Opsi ini hanya mengungguli L1 bila pembeli membayar Sn di solder jadi jauh di atas payable paduan. Harga beli solder Sn60Pb40 batangan ditanyakan bersama kuotasi paduan di Fase 0.

## 3e. Alternatif tahap akhir ke spesifikasi LME

| Opsi | Prinsip | Pb produk | Kendala | Status di model |
|---|---|---|---|---|
| L3: elektrorefining sulfat | Pb mengendap sebagai PbSO₄ | 99,998% Sn dari anode 2,16% Pb [@ep409] | CAPEX dan operator terbesar; slime PbSO₄ dan air asam | dimodelkan; Ag ke slime (dibayar), Sb/Bi/As ~93% ke slime |
| L3b: crystallizer setelah S2 | kristal kaya-Sn, cairan kaya-Pb didaur | 0,24% dari umpan ~1% Pb (Tabel 5 [@us022]) | melebihi LME 0,050%; unit tipe Yunnan dirancang untuk umpan Pb >15% dan 5–30 t/hari | ditolak |
| L3v: sulfur + distilasi vakum lintasan kedua | Pb menguap lagi pada 1.049 °C, 0,5 Pa | 0,0011% di Metallo VD2 [@us022]; model memakai 0,03% | Cu harus dibuang dahulu (tidak menguap); Sb/Bi/As/Ag tinggal di produk | dimodelkan, bersyarat assay (§7b) |

L3v memakai tungku S2 yang sama (utilisasi ~9%), dengan pompa vakum tambahan untuk 0,5 Pa dan kettle sulfur (CAPEX tambahan US$57.420, asumsi tim). Pada 7,5 t: perolehan Sn 78,2%, NPV US$0,06 juta pada Sb base (luar spesifikasi) dan US$0,30 juta bila Sb umpan 0,03% (lolos); energi lintasan kedua 368 kWh/t produk. Start-up tambahan tidak dihitung karena VD2 dijalankan dalam kampanye S2 yang sama.

**Anggaran pengotor L3v.** LME membatasi total pengotor 0,15% (Sn ≥99,85%) dan Sb 0,050%. L3v tidak punya slime: Ag (0,055%), Cu, Pb, dan Sb sisa VD2 tinggal di produk. Pada base (Sb umpan 0,12%, Ag umpan 0,02%), Sb produk 0,063% dan total pengotor 0,178%: tidak lolos. Bi, As, Fe, Ni tidak dimodelkan dan memakai sisa anggaran 0,000%. Di luar spesifikasi, produk dijual setara crude tin (payable 93%).

| Sb umpan | Ag umpan | Sb produk L3v | Total pengotor | Lolos LME | NPV L3v pada 7,5 t (US$ juta) | Terbaik pada 7,5 t | Terbaik pada 4,4 t |
|---|---|---|---|---|---|---|---|
| 0,030% | 0,02% | 0,015% | 0,130% | ya | 0,30 | L3v | L0 |
| 0,030% | 0,05% | 0,015% | 0,213% | tidak | 0,06 | L1 | L0 |
| 0,060% | 0,02% | 0,030% | 0,145% | ya | 0,30 | L3v | L0 |
| 0,060% | 0,05% | 0,030% | 0,228% | tidak | 0,06 | L1 | L0 |
| 0,100% | 0,02% | 0,050% | 0,165% | tidak | 0,06 | L1 | L0 |
| 0,100% | 0,05% | 0,050% | 0,248% | tidak | 0,06 | L1 | L0 |
| 0,125% | 0,02% | 0,063% | 0,178% | tidak | 0,06 | L1 | L0 |
| 0,125% | 0,05% | 0,063% | 0,261% | tidak | 0,06 | L1 | L0 |
| 0,200% | 0,02% | 0,100% | 0,216% | tidak | 0,06 | L1 | L0 |
| 0,200% | 0,05% | 0,100% | 0,298% | tidak | 0,06 | L1 | L0 |

**Pb produk VD2.** Model memakai 0,03% (konservatif terhadap 0,0011% di satu contoh paten [@us022]). Garis gelembung MIVM pada 1.049 °C dan 0,5 Pa memberi 0,10%, dua kali batas LME. Nilai itu berlaku bila seluruh tekanan ruang adalah uap Pb; kondensor yang dingin menurunkannya. Monte Carlo merentang 0,01–0,10%, jadi sebagian tarikan gagal LME karena Pb.

**Spesifikasi per unsur** (% massa, maksimum):

| Unsur | LME, BS EN 610 [@lme] | Ekspor timah batangan [@permendag6] | Produk L3v (Sb umpan 0,03%) | Produk L3v (Sb umpan 0,125%) |
|---|---|---|---|---|
| Sn (min.) | 99,85 | 99,9 | 99,87 | 99,82 |
| Pb | 0,050 | 0,030 | 0,030 (asumsi) | 0,030 (asumsi) |
| Cu | 0,050 | 0,015 | 0,030 | 0,030 |
| Sb | 0,050 | 0,015 | 0,015 | 0,063 |
| Bi | 0,030 | 0,015 | tidak diukur | tidak diukur |
| As | 0,030 | 0,030 | tidak diukur | tidak diukur |
| Fe | 0,010 | 0,005 | tidak dimodelkan | tidak dimodelkan |
| Zn, Al, Cd (masing-masing) | 0,0010 | 0,0010 | ~0 (Zn menguap di S2) | ~0 |
| Ag | tidak dibatasi | masuk total | 0,055 | 0,055 |
| Total pengotor | 0,150 | 0,1 | 0,130 | 0,178 |

L3v memenuhi kimia Sn99,85 bila Sb, As, dan Ag umpan rendah, tetapi tidak memenuhi kriteria ekspor 99,9% dan tidak bermerek LME. Sebutan yang dipakai: "memenuhi spesifikasi kimia Sn99,85", bukan "kelas LME".


Aturan keputusan: L3v hanya dipilih bila assay Sb dan Ag umpan memberi produk lolos LME; bila tidak, L3 (elektrorefining, Sb ~93% ke slime, Ag dibayar) atau berhenti di L2.

## 3b. Termodinamika distilasi vakum S2 (MIVM)

Koefisien aktivitas Pb-Sn dari MIVM [@tao2000] dengan parameter Tabel 5 dan tekanan uap Tabel 9 [@gao2018]. Cek implementasi: γ terhitung mereproduksi Tabel 6 sumber yang sama dalam 0,5%.

| Suhu | γ_Pb | γ_Sn | β_Pb (umpan S2) | Pb residu pada 2 Pa | pada 5 Pa | pada 10 Pa |
|---|---|---|---|---|---|---|
| 1.173 K (900 °C) | 1,648 | 1,086 | 4,58e+04 | 3,76% | 9,38% | 18,76% |
| 1.223 K (950 °C) | 1,630 | 1,088 | 2,82e+04 | 1,74% | 4,35% | 8,70% |
| 1.273 K (1000 °C) | 1,612 | 1,090 | 1,80e+04 | 0,85% | 2,14% | 4,29% |
| 1.323 K (1050 °C) | 1,595 | 1,092 | 1,19e+04 | 0,44% | 1,11% | 2,23% |
| 1.373 K (1100 °C) | 1,578 | 1,093 | 8,04e+03 | 0,23% | 0,60% | 1,22% |

β_Pb = γ_Pb·p*_Pb / (γ_Sn·p*_Sn) jauh di atas 1: Pb terkonsentrasi di uap, Sn di residu. Pb residu = komposisi kesetimbangan (garis gelembung) pada suhu dan tekanan itu.

| Tekanan | Pb 5% | Pb 1% | Pb 0,1% | Pb 0,05% (LME) |
|---|---|---|---|---|
| 1,2 Pa | 1.126 K (853 °C) | 1.226 K (953 °C) | 1.394 K (1121 °C) | 1.437 K (1164 °C) |
| 2 Pa | 1.156 K (883 °C) | 1.262 K (989 °C) | 1.436 K (1163 °C) | 1.479 K (1206 °C) |
| 5 Pa | 1.214 K (941 °C) | 1.331 K (1058 °C) | 1.517 K (1244 °C) | 1.555 K (1282 °C) |
| 10 Pa | 1.262 K (989 °C) | 1.390 K (1117 °C) | 1.581 K (1308 °C) | 1.615 K (1342 °C) |

Suhu minimum agar residu mencapai target Pb. Pembanding industri: 982 °C, 1,2 Pa menghasilkan crude Sn 0,6–10% Pb [@us938]. Model memprediksi <1% Pb pada kondisi itu, setara ujung terbaik rentang paten; residu nyata lebih tinggi karena kesetimbangan tidak tercapai penuh dalam waktu tinggal. Pada 1,2 Pa, Sn murni mendidih pada 1.508 K. Tabel ini berlaku bila tekanan uap di atas lelehan sama dengan tekanan ruang (garis gelembung). Bila kondensor menahan tekanan parsial Pb jauh di bawah tekanan ruang, Pb terus menguap melewati garis itu dan yang membatasi adalah waktu dan luas (§4c), bukan kesetimbangan.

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
| 1,2 | 982 | 1,00% | 0,73% | 0,25 | 0,22 | L1 |
| 2,0 | 1.017 | 1,00% | 0,73% | 0,25 | 0,22 | L1 |
| 5,0 | 1.087 | 1,00% | 0,73% | 0,25 | 0,22 | L1 |
| 10,0 | 1.146 | 1,00% | 0,84% | 0,25 | 0,21 | L1 |
| 20,0 | 1.200 | 1,11% | 1,21% | 0,25 | 0,19 | L1 |
| 30,0 | 1.200 | 1,67% | 1,21% | 0,25 | 0,16 | L1 |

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

Cek konsistensi: biner Cu-Sn dengan database yang sama memberi Cu cair 0,89% pada 227 °C, sesuai eutektik Sn-0,9Cu. Implikasi: drossing Cu_{6}Sn_{5} dijalankan dekat liquidus (~250 °C), bukan pada suhu liquation 350 °C; pada 350 °C Cu sisa 5× lebih besar. Cu sisa tidak menguap di S2, terbawa ke crude tin (0,33% Cu) lalu ke slime S3. Kredit langkah sulfur (Cu2S) untuk menurunkan Cu lebih jauh belum dihitung (rentang 0,05–0,86% di Monte Carlo).

## 4. Energi dan emisi (per tahun)

| Tahap | Basis | Teoretis (kWh/t) | Efisiensi | Model (kWh/t) | Pembanding (kWh/t) | kWh/tahun | Biaya listrik (US$/tahun) |
|---|---|---|---|---|---|---|---|
| S0-S1 pelelehan | t umpan | 34,1 | 25% | 137 | – | 12.285 | 749 |
| S2 distilasi vakum | t paduan S1 | 162,9 | 28% | 592 | ~600 (tungku industri >10 t/hari [@jia2013]); ≤950 (penjual [@chmm]); 792–850 dua tahap [@cn827] | 38.752 | 2.364 |
| S3 elektrorefining | t katode | 158,0 | 81% | 196 | 180–220 DC, elektrolit asam [@mysteel]; 151 [@kim2014] | 5.877 | 358 |
| S3v distilasi vakum kedua | t produk L3v | 101,2 | 28% | 368 | tidak dilaporkan [@us022]; termasuk daur overhead ke S2 | 11.246 | 686 |

Teoretis: S0-S1 = panas sensibel + lebur umpan 25 → 350 °C; S2 = panas paduan 350 → 982 °C (suhu operasi desain §3b = MIVM + ΔT industri) + penguapan kondensat (ΔH_uap Pb 183,6 kJ/mol dari persamaan tekanan uap); S3 = 451,6 Ah/kg Sn × 0,35 V. Selisih terhadap pembanding: S2 -1% terhadap uji industri 600 (η_vdf dikalibrasi ke sana), S3 -2% terhadap titik tengah 200. Biaya listrik total US$46,2/t umpan (L3) tanpa start-up, atau US$70,6/t umpan bila start-up kampanye S2 (36.000 kWh/th) ikut dihitung; dihitung langsung di OPEX. Untuk S3, kolom Teoretis adalah energi sel pada V_sel (kerugian ohmik dan overpotensial), bukan minimum termodinamika elektrorefining yang mendekati nol, dan kolom Efisiensi adalah efisiensi arus × rectifier. Karena listrik dihitung per tahap, ketidakpastian η_vdf, V_sel, dan CE ikut ke NPV. Bila lelehan datang panas dari tungku pembongkaran board (ST1), energi S0-S1 (12.285 kWh/th) dapat dihemat sebagian besar.


| Level | Listrik (kWh/th) | Emisi proses tambahan (t CO2/th) | Intensitas (kWh/t Sn jual) | Intensitas (t CO2/t Sn jual) | Sn+Pb umpan ke produk jual |
|---|---|---|---|---|---|
| L1 | 12.285 | 10,7 | 404 | 0,35 | 84,8% |
| L2 | 87.038 | 75,7 | 2.826 | 2,46 | 85,7% |
| L3 | 92.915 | 80,8 | 3.094 | 2,69 | 84,7% |
| L3v | 98.284 | 85,5 | 3.221 | 2,80 | 85,8% |

Emisi dihitung tambahan terhadap L0 dan hanya dari listrik di lokasi (gate-to-gate; faktor emisi Banten - Jamali 0,87 t CO2/MWh, combined margin data KESDM 2019 [@bi2026]). L1 lebih rendah karena pemisahan Pb dipindahkan ke pembeli paduan, di luar batas sistem. Tidak ada klaim emisi Sn primer terhindar: pada L0 solder kasar juga didaur ulang oleh pembelinya, sehingga penggantian Sn primer bukan dampak proyek ini. Kolom terakhir adalah indikator sirkularitas: porsi Sn+Pb umpan yang keluar sebagai produk jual, bukan residu B3. Pos yang tidak dihitung: reagen (sulfur, NaOH, H2SO4), angkutan residu dan produk, serta SO2 proses dari drossing. Listrik L2/L3 sudah termasuk start-up kampanye §4b.

## 4b. Operasi kampanye tungku vakum S2 (7,5 t solder/bulan)

| Besaran | Nilai |
|---|---|
| Paduan S1 ke S2 | 5,45 t/bulan (179 kg/hari) |
| Kapasitas tungku (listing penjual [@alibaba]) | 6 t/hari, 100 kW |
| Utilisasi tungku | 8,5% |
| Kampanye (satu shift per kampanye) | 5 kali/bulan, tungku dipanaskan dari dingin tiap kampanye |
| Durasi per kampanye | 6 jam pemanasan + 6,5 jam distilasi + pendinginan |
| Energi start-up | 36.000 kWh/th (93% dari energi distilasi) |
| Energi S2 efektif (distilasi + start-up) | 1.143 kWh/t paduan (pembanding: 792–850 [@cn827], ≤950 [@chmm]) |
| Stok paduan menunggu kampanye | 3,0 hari rata-rata, modal kerja +US$7.305 |
| Biaya kampanye (start-up + modal stok) | US$3.073/th |

Durasi distilasi dibatasi neraca panas: 3.229 kWh/bulan pada 100 kW memerlukan 32,3 jam/bulan, setara kapasitas nyata 4,1 t paduan/hari, di bawah klaim listing. Jumlah kampanye dinaikkan dari optimum EOQ agar distilasi selesai dalam satu shift 8 jam.


Menahan tungku tetap panas di antara kampanye lebih boros: daya tahan ~30 kW (asumsi 30% × 100 kW) × 720 jam ≈ 21.600 kWh/bulan (7× energi start-up). Biaya per jumlah kampanye per bulan:

| Kampanye/bulan | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Biaya (US$/th) | 4.822 | 3.070 | 2.779 | 2.852 | 3.073 | 3.366 |

Kurva datar di sekitar optimum: 4–6 kampanye/bulan berbeda ≤ US$513/th, jadi jadwal bisa mengikuti shift kerja. Skenario kru bersama: S2 dijalankan operator L1 dengan lembur (5 kampanye/bulan, lembur US$5.107/th) alih-alih 2 operator tetap. NPV L2 US$0,22 → 0,23 juta, L3 US$-0,10 → -0,08 juta. Base case tetap memakai 2 operator tetap S2 karena tungku vakum bersuhu ~982 °C dan uap Pb butuh operator terlatih K3. Skenario kru bersama hanya pembanding: satu kampanye ~12,5 jam melampaui batas lembur 4 jam/hari dan 18 jam/minggu (PP 35/2021 Pasal 26 [@pp35]). Pada base case kedua operator S2 hadir bersama selama distilasi, pemanenan, dan pembersihan kondensor; pemanasan berjalan otomatis dengan alarm jarak jauh, dan tidak ada kerja sendirian di tungku (Lampiran K).

| t solder/bulan | Utilisasi tungku | Kampanye/bulan | Jam distilasi/kampanye |
|---|---|---|---|
| 7,5 | 8,5% | 5 | 6,5 |
| 15,0 | 16,3% | 9 | 7,2 |
| 30,0 | 31,7% | 17 | 7,6 |
| 60,0 | 62,5% | 33 | 7,8 |

Tungku itu baru jenuh pada ~169 t solder/bulan. Kapasitas menganggur >90% pada skala REMIND adalah peluang: jasa toll refining solder/dross untuk recycler dan pabrik solder lain tanpa CAPEX tambahan untuk S2 (belum dihitung sebagai pendapatan).

## 4c. Kinetika penguapan Pb di S2 (Hertz-Knudsen-Langmuir)

Titik akhir S2 di §3b berasal dari kesetimbangan. Waktu untuk mencapainya bergantung pada laju penguapan per luas permukaan lelehan, J = α·γ_Pb·x_Pb·p*_Pb·√(M/2πRT). α = 1 adalah laju Langmuir ke vakum sempurna (batas atas); α efektif lebih kecil karena tumbukan uap dengan gas sisa, difusi Pb di lelehan, dan jarak ke kondensor. Per kampanye (5×/bulan): 517 kg Sn dengan Pb 52% → 1% pada 982 °C; lintasan kedua L3v: 513 kg Sn, Pb 1% → 0,03% pada 1.049 °C.

| α | J awal (52% Pb, kg/m²·jam) | J akhir (1% Pb) | m²·jam per kampanye S2 | Luas minimum agar S2 selesai 6,5 jam (m²) | Jam S2 pada luas 9 m² | Jam VD2 pada 9 m² |
|---|---|---|---|---|---|---|
| 1 | 567 | 11,6 | 2,6 | 0,4 | 0,3 | 0,1 |
| 0,3 | 170 | 3,5 | 8,7 | 1,3 | 1,0 | 0,2 |
| 0,1 | 57 | 1,2 | 26,0 | 4,0 | 2,9 | 0,7 |
| 0,03 | 17 | 0,3 | 86,7 | 13,4 | 9,6 | 2,4 |

Jam distilasi per kampanye di §4b (6,5 jam) berasal dari kapasitas listing penjual, bukan dari laju. Bila luas evaporasi tungku 9 m² dan α 0,13, S2 butuh 2,2 jam dan VD2 0,6 jam per kampanye. Laju turun ~49× dari awal ke akhir, jadi sebagian besar waktu habis untuk persen Pb terakhir. Pada L3v, VD2 ikut memakai tungku dalam kampanye yang sama: utilisasi 8,5% → 10,6%, jam jalan 6,5 → 6,9 jam per kampanye (kapasitas listing).

α 0,13 diturunkan dari koefisien perpindahan massa Pb terukur (Zhao dkk., Vacuum 141 (2017) 10–14), jadi sudah memuat hambatan difusi di lelehan; luas 9 m² adalah turunan (~1,5 m² per t/hari tungku multi-tray), bukan data vendor. Operasi kontinu pada keluaran 1% Pb butuh luas jauh lebih besar daripada batch (laju akhir yang rendah berlaku di seluruh lelehan), karena itu tungku industri memakai tray bertingkat. Dua besaran yang dimintakan ke vendor bersama jaminan tekanan: luas evaporasi dan jam operasi per siklus termal. Semua bukti umur krusibel dan elemen grafit berasal dari operasi kontinu; operasi per kampanye adalah risiko yang belum berbukti.

**Rentang waktu dan batas satu lintasan.** α diturunkan dari abstrak satu makalah dan luas dari korelasi, jadi waktu distilasi adalah rentang, bukan hasil tunggal. Kolom ketiga menjawab apakah satu lintasan batch dapat mencapai Pb 0,05%.

| Kasus | α | Luas (m²) | S2 sampai Pb 1% (jam) | S2 sampai Pb 0,05% satu lintasan (jam) | VD2 1% → 0,03% (jam) |
|---|---|---|---|---|---|
| Pesimis | 0,05 | 4 | 13,0 | 19,7 | 3,3 |
| Dasar | 0,13 | 9 | 2,2 | 3,4 | 0,6 |
| Optimis | 0,3 | 23 | 0,4 | 0,6 | 0,1 |

Secara termodinamika, distilasi batch (Rayleigh) dari 52% ke 0,05% Pb pada 982 °C hanya menguapkan 0,03% Sn, karena β_Pb ~10⁴. Jadi kesetimbangan tidak melarang satu lintasan; yang membatasi adalah laju (sebanding x_Pb), percikan, dan tekanan parsial Pb di atas lelehan. Dua lintasan dipertahankan karena tiga alasan: data industri yang tersedia memakai dua lintasan [@us022], lintasan kedua pada 0,5 Pa menyisihkan Sb, dan Cu dibuang dengan sulfur di antaranya. Uji Fase 0 karena itu mengukur kurva Pb terhadap waktu, bukan hanya satu titik akhir.

## 4d. Ketersediaan tungku S2

| Kasus (paduan S1 dijual sebagai L1 selama berhenti) | Porsi tahun berhenti | NPV L2 pada 7,5 t (US$ juta) | NPV L1 (US$ juta) |
|---|---|---|---|
| Base | 0% | 0,22 | 0,25 |
| Berhenti 6 minggu/tahun | 12% | 0,16 | 0,25 |
| Ketersediaan 80% | 20% | 0,13 | 0,25 |
| Ketersediaan 60% | 40% | 0,03 | 0,25 |

Alternatifnya paduan ditimbun dan dikejar setelah perbaikan. Enam minggu paduan = 7,5 t, yang hanya butuh 1,3 hari tungku karena utilisasi 8,5%; biayanya modal kerja tambahan ~US$101 ribu selama jeda (bunga ~US$700) dan suku cadang. Utilisasi rendah, yang merupakan kelemahan modal, sekaligus menjadi cadangan kapasitas. Risiko sebenarnya adalah waktu tunggu suku cadang dari vendor luar negeri, sehingga satu set krusibel, elemen, dan seal masuk CAPEX awal.

## 5. Tekno-ekonomi base case (7,5 t solder/bulan, p0 = 55%)

**Biaya dan pendapatan** (US$ ribu):

| Level | Perolehan Sn | CAPEX | Modal kerja | ΔPendapatan per tahun | OPEX per tahun | ΔEBITDA per tahun |
|---|---|---|---|---|---|---|
| L1 | 78,0% | 309 | 146 | 251 | 97 | 154 |
| L2 | 78,9% | 634 | 153 | 367 | 142 | 225 |
| L3 | 76,9% | 913 | 153 | 419 | 206 | 213 |
| L3v | 78,2% | 691 | 152 | 358 | 157 | 201 |

**Pendapatan per sumber** (US$ ribu/tahun; L0 = solder kasar dijual pada p0):

| Level | Sn | Pb | Dross S1 | Ag (slime) | Total | L0 | ΔPendapatan |
|---|---|---|---|---|---|---|---|
| L1 | 1.056 | 36 | 35 | 0 | 1.127 | 877 | 251 |
| L2 | 1.169 | 42 | 33 | 0 | 1.244 | 877 | 367 |
| L3 | 1.201 | 42 | 33 | 19 | 1.295 | 877 | 419 |
| L3v | 1.159 | 42 | 34 | 0 | 1.235 | 877 | 358 |

**Hasil kelayakan** (NPV dalam US$ ribu, biaya per kg Sn dalam US$):

| Level | NPV₁₀ sebelum pajak | NPV₁₀ setelah pajak | IRR setelah pajak | Payback (th) | OPEX per kg Sn | Biaya terlevelisasi per kg Sn | Biaya penuh per kg Sn | Penerimaan per kg Sn |
|---|---|---|---|---|---|---|---|---|
| L1 | 560 | 248 | 22% | 4,1 | 3,19 | 4,98 | 33,78 | 37,04 |
| L2 | 638 | 218 | 17% | 4,9 | 4,62 | 8,27 | 36,73 | 40,39 |
| L3 | 289 | -96 | 10% | 6,7 | 6,85 | 12,24 | 41,43 | 43,13 |
| L3v | 445 | 59 | 13% | 5,8 | 5,15 | 9,16 | 37,89 | 40,47 |

Biaya terlevelisasi = (OPEX + anuitas CAPEX) per kg Sn terjual, **tanpa biaya umpan**. Biaya penuh menambahkan biaya peluang umpan, yaitu nilai solder kasar yang tidak lagi dijual pada p0; penerimaan mencakup Sn, Pb, kredit dross, dan Ag. Harga Sn US$40.825/t, Pb US$1.786/t.


Setelah pajak: PPh 22%, susut garis lurus 16 tahun (nilai buku sisa dibebankan di tahun 10), modal kerja 2 bulan pendapatan L0 (keluar tahun 0, pulih tahun 10). Pada base tidak ada rugi fiskal di tahun 1–9 (ΔEBITDA tahun 1 masih di atas susut). Di tahun 10, penghapusan nilai buku dapat melebihi laba L2; manfaat pajaknya kecil karena didiskonto sepuluh tahun. Semua NPV di §6–§10 adalah NPV setelah pajak.


**Skenario dross S1 sebagai limbah B3** (kredit 0, biaya 4.900 Rp/kg dross, 1.103 kg dross/bulan):

| Level | Kredit dross base (US$/th) | Biaya B3 (US$/th) | NPV base (US$ juta) | NPV dross B3 (US$ juta) | IRR dross B3 | Payback dross B3 (th) |
|---|---|---|---|---|---|---|
| L1 | 35.466 | 4.000 | 0,25 | 0,09 | 16% | 5,3 |
| L2 | 32.748 | 3.548 | 0,22 | 0,07 | 14% | 5,7 |
| L3 | 32.748 | 3.548 | -0,10 | -0,24 | 7% | 7,8 |
| L3v | 34.014 | 3.649 | 0,06 | -0,09 | 10% | 6,9 |

Level optimum skenario dross B3: **L1** (NPV US$0,09 juta).


**Skenario pemulihan logam dari dross S1** (praktik industri [@us507; @us761; @us370]; rute usulan = a; tanpa unit pemulihan = pengepresan 40%):

| Skenario | Dross | Rec. Sn L1 | Rec. Sn L2 | NPV L1 | NPV L2 | NPV L3 | NPV L3v | Terbaik pada 7,5 t | Ambang p0 L1 | Ambang p0 L2 | Silang L1-L2 (t) | Terbaik pada 4,4 t | Ambang p0 L1 pada 4,4 t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tanpa unit pemulihan | dijual | 69,7% | 70,6% | -0,14 | -0,21 | -0,53 | -0,36 | L0 | 52,9% | 51,8% | 8,9 | L0 | 48,8% |
| Tanpa unit pemulihan | B3 | 69,7% | 70,6% | -0,37 | -0,42 | -0,74 | -0,57 | L0 | 49,5% | 48,6% | 8,5 | L0 | 45,4% |
| a. Pemisahan solder-dross (80%), usulan | dijual | 78,0% | 78,9% | 0,25 | 0,22 | -0,10 | 0,06 | L1 | 58,7% | 58,4% | 8,0 | L0 | 54,6% |
| a. Pemisahan solder-dross (80%), usulan | B3 | 78,0% | 78,9% | 0,09 | 0,07 | -0,24 | -0,09 | L1 | 56,3% | 56,1% | 7,7 | L0 | 52,2% |
| b. Natrium sulfida (94% lelehan terbawa) | dijual | 80,3% | 81,3% | 0,32 | 0,30 | -0,01 | 0,14 | L1 | 59,8% | 59,6% | 7,8 | L1 | 55,5% |
| b. Natrium sulfida (94% lelehan terbawa) | B3 | 80,3% | 81,3% | 0,18 | 0,18 | -0,13 | 0,01 | L1 | 57,7% | 57,7% | 7,5 | L0 | 53,4% |

NPV dalam US$ juta. 4,4 t solder/bulan = laju historis REMIND bila semua limbah elektronik adalah board TV (~175 t/bulan semua jenis [@remind2025], yield 2,5%). CAPEX pemulihan: a US$12.500 (asumsi tim), b US$40.000 (asumsi tim). Skenario b: reagen 0,195 kg Na2S/kg dross pada US$518/t + pemanasan 0,25 kWh/kg. Sn terikat Cu_6Sn_5 tidak dikredit di kedua skenario.


Level optimum base case: **L1** (NPV US$0,25 juta). Nilai 10 poin payable Sn ≈ US$159.378/tahun.

## 5b. Arus kas inkremental per tahun, level L1 (US$, setelah pajak)

| Tahun | CAPEX | Modal kerja | ΔEBITDA | Susut | Pajak | Arus kas | Kumulatif | Nilai kini pada 12% |
|---|---|---|---|---|---|---|---|---|
| 0 | -309.000 | -146.096 | 0 | 0 | – | -455.096 | -455.096 | -455.096 |
| 1 | – | – | 76.888 | 19.312 | -12.667 | 64.221 | -390.875 | 57.341 |
| 2 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | -266.681 | 99.007 |
| 3 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | -142.487 | 88.399 |
| 4 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | -18.292 | 78.928 |
| 5 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | 105.902 | 70.471 |
| 6 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | 230.096 | 62.921 |
| 7 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | 354.290 | 56.179 |
| 8 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | 478.484 | 50.160 |
| 9 | – | – | 153.776 | 19.312 | -29.582 | 124.194 | 602.678 | 44.786 |
| 10 | – | 146.096 | 153.776 | 135.188 | -4.090 | 295.783 | 898.462 | 95.234 |

ΔEBITDA = ΔPendapatan − OPEX = US$250.752 − US$96.976 per tahun (harga dan volume datar, tanpa eskalasi). Tahun 1 hanya 50% karena masa naik produksi (L1 50%, L2 35%, L3 25%; peta jalan Lampiran L). Pajak bertanda negatif = arus kas keluar; pajak tahun 10 lebih kecil karena nilai buku sisa dibebankan. Jumlah nilai kini = NPV US$248.328.

| Level (US$ rb) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| L1 | -455 | 64 | 124 | 124 | 124 | 124 | 124 | 124 | 124 | 124 | 296 |
| L2 | -787 | 70 | 184 | 184 | 184 | 184 | 184 | 184 | 184 | 184 | 390 |
| L3 | -1.067 | 54 | 178 | 178 | 178 | 178 | 178 | 178 | 178 | 178 | 407 |
| L3v | -843 | 49 | 166 | 166 | 166 | 166 | 166 | 166 | 166 | 166 | 376 |

## 5c. Basis finansial: riil, nominal, dan jadwal perizinan

| Basis | NPV L1 pada 4,4 t | NPV L2 pada 4,4 t | NPV L3v pada 4,4 t | Terbaik pada 4,4 t | NPV L1 pada 7,5 t | NPV L2 pada 7,5 t | NPV L3v pada 7,5 t | Terbaik pada 7,5 t |
|---|---|---|---|---|---|---|---|---|
| Base: harga datar, WACC 12%, NPV pada awal konstruksi L1 | -0,02 | -0,22 | -0,35 | L0 | 0,25 | 0,22 | 0,06 | L1 |
| Riil konsisten: harga datar, WACC riil 9,3% (Fisher, inflasi 2,5%) | 0,03 | -0,15 | -0,29 | L1 | 0,35 | 0,36 | 0,19 | L2 |
| Nominal konsisten: harga dan biaya naik 2,5%/th, WACC 12% | 0,01 | -0,18 | -0,32 | L1 | 0,32 | 0,33 | 0,15 | L2 |
| Base dilihat dari bulan 0, jalur AMDAL (18 bulan, Rp0,65 miliar) | -0,04 | -0,21 | -0,32 | L0 | 0,18 | 0,15 | 0,02 | L1 |
| Base dilihat dari bulan 0, jalur cepat (RKL-RPL rinci kawasan industri; 9 bulan, Rp0,15 miliar) | -0,02 | -0,21 | -0,33 | L0 | 0,22 | 0,19 | 0,05 | L1 |

NPV dalam US$ juta. Brief memberi WACC 12% tanpa menyebut riil atau nominal; suku bunga pasar Indonesia bersifat nominal, jadi 12% dibaca nominal. Base memakai harga dan biaya datar dengan WACC nominal, sehingga NPV-nya konservatif. Dua basis konsisten (riil dengan WACC riil, atau nominal dengan eskalasi) memberi NPV lebih tinggi; selisih keduanya berasal dari perisai pajak susut yang tidak ikut inflasi. Basis perizinan menunda semua arus kas dan menambah biaya dokumen yang sama untuk semua level, jadi urutan level tidak berubah, tetapi ambang kelayakan naik. Naskah memakai base dan menyatakan pilihan itu.

## 5d. Harga Sn impas

| Skala (t/bulan) | NPV L1 = 0 | NPV L2 = 0 | NPV L3v = 0 (Sb base, luar spesifikasi) | NPV L3 = 0 | L2 = L1 | L3v = L2 | L3 = L2 |
|---|---|---|---|---|---|---|---|
| 4,4 | 42.228 | 53.568 | 62.317 | 68.035 | 75.223 | – | – |
| 7,5 | 27.731 | 33.297 | 38.688 | 43.868 | 43.838 | – | – |

Harga Sn LME (US$/t) di mana NPV atau selisih NPV menjadi nol; parameter lain base (p0 55%, harga Pb tetap). Base memakai US$40.825/t. Karena L0 juga dibayar per nilai Sn, harga Sn menskalakan pendapatan semua level bersama; level yang lebih murni hanya unggul di atas harga silangnya.

## 5e. Sampai kemurnian berapa: NPV terhadap kadar Sn produk

| Produk | Level | Kadar Sn (%) | NPV pada 4,4 t (US$ juta) | NPV pada 7,5 t (US$ juta) | NPV pada 15,0 t (US$ juta) | NPV pada 30,0 t (US$ juta) |
|---|---|---|---|---|---|---|
| L0 solder kasar | L0 | 43,38 | 0,00 | 0,00 | 0,00 | 0,00 |
| L1 paduan ISO 9453 | L1 | 45,00 | -0,02 | 0,25 | 0,94 | 2,43 |
| L2 crude 3% Pb | L2 | 96,29 | -0,28 | 0,12 | 1,13 | 3,25 |
| L2 crude 2% Pb | L2 | 97,28 | -0,25 | 0,17 | 1,23 | 3,45 |
| L2 crude 1% Pb (base) | L2 | 98,26 | -0,22 | 0,22 | 1,33 | 3,66 |
| L2 crude 0,6% Pb | L2 | 98,66 | -0,22 | 0,22 | 1,33 | 3,66 |
| L3v Sb umpan 0,125% (base, luar spesifikasi) | L3v | 99,82 | -0,35 | 0,06 | 1,10 | 3,29 |
| L3v lolos LME (Sb umpan 0,03%) | L3v | 99,87 | -0,20 | 0,30 | 1,59 | 4,26 |
| L3 elektrorefining | L3 | 99,95 | -0,50 | -0,10 | 1,00 | 3,37 |

Titik optimum per skala: 4,4 t: L0 solder kasar (43,38% Sn, US$0,00 juta); 7,5 t: L3v lolos LME (Sb umpan 0,03%) (99,87% Sn, US$0,30 juta); 15,0 t: L3v lolos LME (Sb umpan 0,03%) (99,87% Sn, US$1,59 juta); 30,0 t: L3v lolos LME (Sb umpan 0,03%) (99,87% Sn, US$4,26 juta). Kadar L3 adalah target katode (99,95%; pengotor katode tidak dimodelkan). Kadar L1 sengaja di bawah Sn50: paduan dijual ke produsen solder sebagai bahan baku. Payable crude tin dipotong 1 poin per 1% Pb di atas 1% (pen_pb) dan tidak naik di bawah 1% Pb, karena belum ada kuotasi; karena itu titik 0,6% Pb hanya menanggung suhu dan Sn kondensat lebih tinggi. Titik L3v luar spesifikasi menunjukkan bahwa kemurnian tanpa lolos spesifikasi LME tidak dibayar: kadarnya naik, payable turun ke crude tin.

## 5f. Opsi untuk dross Cu₆Sn₅ S1 (pohon opsi)

| Opsi | Sn di dross S1 pada 7,5 t (kg/bulan) | NPV L1 pada 4,4 t | NPV L2 pada 7,5 t | Terbaik pada 7,5 t | ΔNPV L2 vs base (US$ rb) | Dasar |
|---|---|---|---|---|---|---|
| Tanpa unit pemulihan (pengepresan 40%) | 880 | -0,24 | -0,21 | L0 0,00 | -427 | asumsi tim |
| a. Pemisah solder-dross 80% (base) | 608 | -0,02 | 0,22 | L1 0,25 | 0 | [@us370] |
| a + pemisahan kristal lebih baik: terbawa 1,0 kg/kg | 564 | 0,02 | 0,29 | L1 0,31 | 71 | asumsi uji; angka sentrifugal/filtrasi tidak ditemukan |
| a + pemisahan kristal lebih baik: terbawa 0,5 kg/kg | 521 | 0,06 | 0,36 | L1 0,38 | 141 | asumsi uji; analog super-gravity Pb-Sn dari partikel Cu 96% skala 10 g (Metals 12 (2022) 1533) |
| b. Natrium sulfida (94% lelehan terbawa) | 529 | 0,02 | 0,30 | L1 0,32 | 82 | [@us761] |
| Dross ke smelter Sn, payable 25% Sn terkandung | 608 | 0,09 | 0,38 | L1 0,43 | 165 | asumsi uji; PT Timah mendaur dross ke peleburan, payable tidak publik |
| Dross ke smelter Sn, payable 40% Sn terkandung | 608 | 0,21 | 0,56 | L1 0,63 | 341 | asumsi uji |
| Dross ke pengelola B3 (kredit 0 + biaya) | 608 | -0,11 | 0,07 | L1 0,09 | -144 | [@kemenlh2026] |
| Hulu: Cu umpan −25% (suhu tungku pembongkar lebih rendah) | 470 | 0,10 | 0,44 | L1 0,45 | 223 | arah pasti (kelarutan dan laju pelarutan Cu naik dengan suhu), besarnya belum terukur |
| Hulu: Cu umpan −50% | 332 | 0,22 | 0,66 | L2 0,66 | 446 | idem |

NPV dalam US$ juta. ΔNPV L2 adalah batas atas CAPEX tambahan yang masih dibenarkan oleh opsi itu (opsi tanpa CAPEX baru di tabel ini). Opsi hulu tidak memakai CAPEX, tetapi besarnya hanya bisa dipastikan dengan assay Cu solder pada dua suhu tungku pembongkar (Fase 0). Kredit dross di smelter Sn adalah tuas terbesar kedua setelah pemisah dross dan hanya bisa dipastikan dengan kuotasi tertulis.

## 5g. CAPEX per alat dan OPEX bangunan (AACE Kelas 5)

| Blok | Alat | Harga dasar (US$) | Pengali | Terpasang (US$) | Sumber / status |
|---|---|---|---|---|---|
| S0-S1 | Kettle besi tuang ~3 t + pemanas, berisolasi | 15.000 | 2,80 | 42.000 | listing kettle Pb India US$5-15 rb (keyakinan rendah); 1,12 x 2,5 |
| S0-S1 | Pengaduk kettle | 6.000 | 2,80 | 16.800 | asumsi (harga tidak ditemukan); 1,12 x 2,5 |
| S0-S1 | Pompa ingot dan cetakan | 4.000 | 2,80 | 11.200 | asumsi (harga tidak ditemukan); 1,12 x 2,5 |
| S0-S1 | Katrol kettle, kompresor, alat sweating skim | 10.000 | 1,00 | 10.000 | asumsi |
| S0-S1 | Komisioning dan pelatihan operator kettle | 5.000 | 1,00 | 5.000 | asumsi |
| S2 | Tungku distilasi vakum Pb-Sn 6 t/hari, 100 kW | 50.000 | 3,30 | 165.000 | [@alibaba]; listing 5-10 t/hari lain US$40 rb; 1,10 x 3,0 |
| S2 | Pompa Roots untuk <=1,2 Pa (tungku listing dispesifikasikan 10-30 Pa) | 20.000 | 1,65 | 33.000 | asumsi dari paket vendor US$23,6-63,7 rb, diskon pemasok Tiongkok; 1,10 x 1,5 |
| S2 | Sirkuit air pendingin, UPS kontrol dan pendingin, interlock pintu | 12.000 | 1,00 | 12.000 | asumsi |
| S2 | Uji terima di pabrik vendor, komisioning, pelatihan | 15.000 | 1,00 | 15.000 | asumsi; 2 teknisi vendor ~3 minggu |
| S2 | Suku cadang awal (krusibel, elemen pemanas, seal, oli pompa) | 5.000 | 1,10 | 5.500 | asumsi, 10% harga alat |
| S2 | Tambah daya listrik dan panel ~150 kVA | 10.000 | 1,00 | 10.000 | asumsi; perlu penawaran PLN |
| L3v (VD2) | Pompa tambahan dari 1,2 ke 0,5 Pa | 12.000 | 1,65 | 19.800 | vendor AS US$23,6-63,7 rb per paket, diskon pemasok Tiongkok 40-60% (asumsi); tambahan pada tungku S2, 1,10 x 1,5 |
| L3v (VD2) | Kettle sulfur crude tin | 12.000 | 1,65 | 19.800 | listing kettle India; 1,10 x 1,5 |
| L3v (VD2) | Perpipaan vakum, cold trap | 5.000 | 1,65 | 8.250 | asumsi |
| S3 | 10 sel elektrorefining FRP | 30.000 | 3,30 | 99.000 | listing US$3 rb/set (keyakinan rendah); 1,10 x 3,0 (tank house tahan asam) |
| S3 | Rectifier 3.000 A (arus perlu ~2,2 kA) | 7.000 | 3,30 | 23.100 | daftar harga vendor US$6,4 rb |
| S3 | Pengecoran anode, sirkulasi dan filter elektrolit, busbar, rangka | 23.000 | 3,30 | 75.900 | asumsi |
| S3 | Komisioning sel dan pelatihan | 10.000 | 1,00 | 10.000 | asumsi |
| K3 dasar | LEV + baghouse kettle S0-S1, ~5.000 cfm | 70.000 | 1,00 | 70.000 | US$21-36/cfm terpasang (vendor AS), fabrikasi lokal ~50% (asumsi); hood 3.660 cfm (contoh OSHA) |
| K3 dasar | Ruang ganti dan cuci (higiene Pb) | 20.000 | 1,00 | 20.000 | asumsi |
| K3 dasar | Scrubber alkali SO2, HCl, NH3 untuk drossing | 25.000 | 1,00 | 25.000 | vendor AS US$24 rb per 4.500 cfm, tanpa instalasi |
| K3 dasar | Detektor gas gudang residu, eyewash, safety shower | 5.000 | 1,00 | 5.000 | asumsi |
| K3 dasar | XRF genggam untuk sortir lot dan cek produk | 30.000 | 1,00 | 30.000 | Niton/Evident US$25-46 rb |
| K3 S2 | Perluasan LEV/baghouse untuk tungku S2 dan pemanenan kondensat Pb | 40.000 | 1,00 | 40.000 | asumsi, ~2.000 cfm |
| K3 S3 | Scrubber kabut asam tank house | 25.000 | 1,00 | 25.000 | vendor AS US$24 rb per 4.500 cfm, tanpa instalasi |

| Level | CAPEX total (US$ rb) | di antaranya K3 | Kontingensi (sudah termasuk) | Sewa bangunan (US$ rb/th) | NPV pada 7,5 t | NPV pada 4,4 t |
|---|---|---|---|---|---|---|
| L1 | 309 | 150 | 20% | 11,2 | 0,25 | -0,02 |
| L2 | 634 | 190 | 20% | 16,7 | 0,22 | -0,22 |
| L3 | 913 | 215 | 20% | 22,3 | -0,10 | -0,50 |
| L3v | 691 | 190 | 20% | 16,7 | 0,06 | -0,35 |

CAPEX termasuk pemisah dross (US$12.500) dan, untuk L1, langkah spesifikasi (US$10.000). Pengali alat = landed 1,10–1,12 × instalasi 2,5–3,0 tanpa bangunan, karena bangunan disewa (OPEX). Harga alat dari listing dan katalog, bukan kuotasi: AACE Kelas 5 (−50%/+100% terhadap estimasi yang sudah memuat kontingensi). Kelas 4 baru sah setelah kuotasi vendor dan layout. OPEX yang belum punya harga (krusibel tungku, oli pompa vakum ber-Pb sebagai limbah B3, APD, uji emisi) dianggap tercakup biaya rawat 5% CAPEX/tahun dan anggaran K3 per level. Pemantauan Pb darah ~Rp100 rb/sampel, kecil terhadap anggaran K3.

## 5h. Uji payable produk, status limbah B3, dan pasar domestik

Ekspor paduan timah, skrap timah, dan timah batangan di bawah 99,9% Sn dilarang [@permendag6], jadi L1, L2, dan L3v hanya dapat dijual di dalam negeri. Produk yang tetap berstatus limbah B3 hanya boleh dibeli pemegang izin, sehingga payable turun. Tabel pertama memberi payable Sn minimum agar NPV = 0; tabel kedua menguji payable yang lebih rendah dari asumsi.

| Level | Asumsi | Payable minimum pada 7,5 t | Ruang turun (poin) | Payable minimum pada 4,4 t |
|---|---|---|---|---|
| L1 | 85% | 80,1% | 4,9 | 85,5% |
| L2 | 93% | 88,6% | 4,4 | tidak tercapai |
| L3 | 98% | 100,0% | -2,0 | tidak tercapai |
| L3v (lolos spesifikasi) | 98% | 91,8% | 6,2 | tidak tercapai |

| Level | Asumsi | Uji 1 | Uji 2 | Uji 3 |
|---|---|---|---|---|
| L1 | 85%: 0,25 | 80%: -0,00 | 75%: -0,26 | 65%: -0,76 |
| L2 | 93%: 0,22 | 90%: 0,07 | 88%: -0,03 | 85%: -0,18 |
| L3v | 98%: 0,30 | 96%: 0,20 | 95%: 0,16 | 93%: 0,06 |
| L3 | 98%: -0,10 | 96%: -0,19 | 95%: -0,24 | 93%: -0,33 |

Isi sel kedua: payable Sn dan NPV pada 7,5 t (US$ juta). L2 kehilangan kelayakannya hanya dengan beberapa poin penurunan, jadi kuotasi tertulis untuk kedua status (produk dan limbah B3) adalah gerbang pertama, bukan formalitas.

## 5i. Pengaruh pos konservatif, tingkat diskonto, dan kebutuhan kas

| Langkah | NPV L1 | NPV L2 | NPV L3 | NPV L3v |
|---|---|---|---|---|
| Tanpa pos pendamping, Sb umpan 0,03% | 0,42 | 0,51 | 0,26 | 0,61 |
| + pos pendamping (pompa, utilitas, komisioning, scrubber) | 0,37 | 0,38 | 0,12 | 0,48 |
| + kontingensi 20% | 0,31 | 0,27 | -0,05 | 0,35 |
| + modal kerja 2 bulan | 0,26 | 0,22 | -0,10 | 0,30 |
| + L1 diencerkan ke S-Pb55Sn45 | 0,25 | 0,22 | -0,10 | 0,30 |
| + Sb umpan 0,125% (base sekarang) | 0,25 | 0,22 | -0,10 | 0,06 |

NPV dalam US$ juta pada 7,5 t.

**Tingkat diskonto.** Brief menetapkan 12%; perusahaan rintisan biasanya memakai tingkat lebih tinggi.

| Tingkat diskonto | NPV L1 pada 7,5 t | NPV L2 pada 7,5 t | NPV L3 pada 7,5 t | NPV L3v pada 7,5 t | NPV L1 pada 4,4 t |
|---|---|---|---|---|---|
| 12% | 0,25 | 0,22 | -0,10 | 0,06 | -0,02 |
| 15% | 0,16 | 0,09 | -0,22 | -0,06 | -0,05 |
| 20% | 0,04 | -0,08 | -0,39 | -0,21 | -0,10 |

**Urutan pembangunan** (perhitungan bulanan dari awal konstruksi L1):

| Jalur | NPV pada 7,5 t (US$ juta) | NPV pada 15 t (US$ juta) |
|---|---|---|
| Paket: L1 dan tungku S2 dipesan bersama | 0,28 | 1,49 |
| Bertahap: S2 dipesan bulan ke-8 | 0,27 | 1,43 |
| Bertahap: S2 dipesan bulan ke-20 | 0,26 | 1,35 |

Tungku S2 beroperasi 10 bulan setelah dipesan (fabrikasi, pengiriman, pemasangan, komisioning, SLO; asumsi).


**Kebutuhan kas sampai operasi** (US$ ribu):

| Level | Fase 0 (batas atas Lampiran L.2) | Dokumen AMDAL | CAPEX | Modal kerja | Total | Terhadap pendanaan US$1,3 juta |
|---|---|---|---|---|---|---|
| L1 | 9 | 36 | 309 | 146 | 499 | 38% |
| L2 | 9 | 36 | 634 | 153 | 831 | 64% |

Pendanaan Mei 2025 dialokasikan untuk pemisahan fisik [@remind2025], jadi kebutuhan ini adalah pendanaan baru. Tahapan L1 lalu L2 membagi kebutuhan itu, dan Fase 0 hanya memakai sebagian kecilnya.

## 6. Ambang p0: payable solder kasar saat ini di mana NPV = 0 (7,5 t/bulan)

| Level | Ambang p0 (dross dijual) | Ambang p0 (dross B3) |
|---|---|---|
| L1 | 58,7% | 56,3% |
| L2 | 58,4% | 56,1% |
| L3 | 53,5% | 51,3% |
| L3v | 55,9% | 53,6% |

Bila REMIND saat ini sudah menerima payable di atas ambang, level itu tidak layak pada skala ini.

**Selisih payable impas antarlevel.** Payable Sn 85/93/98% adalah asumsi tanpa kuotasi pembeli. Keunggulan satu level atas level lain hanya bertahan bila selisih payable-nya minimal sebesar ini:

| Pasangan | Selisih asumsi | Impas pada 5 t | Impas pada 7,5 t | Impas pada 15 t | Impas pada 30 t |
|---|---|---|---|---|---|
| L2 vs L1 | 8,0 poin | 13,1 poin | 8,6 poin | 4,1 poin | 1,8 poin |
| L3 vs L2 | 5,0 poin | tidak tercapai | tidak tercapai | tidak tercapai | tidak tercapai |
| L3v vs L2 | 5,0 poin | 4,2 poin | 3,3 poin | 2,4 poin | 1,9 poin |

Tidak tercapai = L3 butuh payable katode di atas 99,5% nilai Sn. Aturan keputusan: bangun tungku S2 hanya bila kuotasi tertulis pembeli untuk crude tin dan paduan L1 berselisih minimal sebesar angka impas pada skala operasi.

**Gerbang G0 (L1): uji gabungan.** Bangun L1 bila NPV L1 ≥ 0 setelah semua data Fase 0 dimasukkan sekaligus: skala, p0 dari faktur, kuotasi paduan, pemulihan uji lab, harga dross, dan penawaran CAPEX. Ambang yang dihitung satu per satu tidak boleh digabung dengan "dan". Pada 4,4 t, payable paduan 85,5% (ambang bila pemulihan 80%) dan pemulihan 83% (ambang bila payable 85%) bersama-sama memberi NPV L1 US$0,02 juta. Payable paduan juga tidak sejajar dengan p0: p0 dikalikan seluruh Sn umpan, sedangkan payable paduan hanya Sn yang masuk paduan, sehingga tiap kenaikan p0 1 poin menuntut payable paduan naik 1,32 poin pada pemulihan 80% dan 1,47 poin pada 40%. Pra-gerbang G0a menambahkan biaya dokumen AMDAL yang belum dikeluarkan (asumsi tim Rp0,65 miliar): pada 4,4 t dan pemulihan 80%, payable paduan minimum naik dari 85,5% ke 86,9%.

Tabel baca cepat: payable paduan L1 minimum (% nilai Sn; Pb dibayar 60% LME) menurut p0 dan pemulihan pemisah dross; parameter lain base. "–" = butuh payable di atas 99,5%.

Basis kuotasi: payable paduan = % nilai Sn di paduan, ditambah Pb dibayar 60% LME. Ekuivalen per kg paduan L1 (Sn 47,5%, Pb 51,8%): payable 85% = US$17,02/kg paduan, dan tiap 1 poin payable = US$0,194/kg. Kuotasi per kg paduan tanpa kredit Pb terpisah dikonversi dengan angka ini sebelum dibaca pada tabel.

**4,4 t solder/bulan, dross dijual**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 79,8% | 87,2% | 94,6% | – | – |
| 50% | 77,8% | 84,9% | 92,1% | 99,3% | – |
| 60% | 75,9% | 82,8% | 89,8% | 96,7% | – |
| 70% | 74,1% | 80,8% | 87,6% | 94,4% | – |
| 80% | 72,3% | 78,9% | 85,5% | 92,1% | 98,7% |
| 90% | 70,7% | 77,1% | 83,6% | 90,0% | 96,4% |

**4,4 t solder/bulan, dross limbah B3 berbiaya**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 84,8% | 92,2% | – | – | – |
| 50% | 82,3% | 89,4% | 96,6% | – | – |
| 60% | 79,9% | 86,9% | 93,8% | – | – |
| 70% | 77,7% | 84,4% | 91,2% | 98,0% | – |
| 80% | 75,5% | 82,1% | 88,7% | 95,3% | – |
| 90% | 73,5% | 79,9% | 86,3% | 92,8% | 99,2% |

**7,5 t solder/bulan, dross dijual**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 73,7% | 81,1% | 88,5% | 95,8% | – |
| 50% | 71,9% | 79,0% | 86,2% | 93,3% | – |
| 60% | 70,1% | 77,1% | 84,0% | 91,0% | 98,0% |
| 70% | 68,5% | 75,2% | 82,0% | 88,8% | 95,5% |
| 80% | 66,9% | 73,5% | 80,1% | 86,7% | 93,3% |
| 90% | 65,4% | 71,8% | 78,3% | 84,7% | 91,1% |

**7,5 t solder/bulan, dross limbah B3 berbiaya**

| Pemulihan dross \ p0 | 45% | 50% | 55% | 60% | 65% |
|---|---|---|---|---|---|
| 40% | 78,7% | 86,1% | 93,5% | – | – |
| 50% | 76,4% | 83,5% | 90,7% | 97,8% | – |
| 60% | 74,2% | 81,1% | 88,1% | 95,0% | – |
| 70% | 72,1% | 78,8% | 85,6% | 92,4% | 99,1% |
| 80% | 70,1% | 76,7% | 83,3% | 89,8% | 96,4% |
| 90% | 68,2% | 74,6% | 81,0% | 87,5% | 93,9% |

**Menurut skala** (p0 55%, dross dijual)

| Pemulihan dross \ t solder/bulan | 2,5 | 3,0 | 4,4 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|---|---|
| 40% | – | – | 94,6% | 88,5% | 83,5% | 80,5% |
| 60% | 99,3% | 95,7% | 89,8% | 84,0% | 79,3% | 76,5% |
| 80% | 94,6% | 91,2% | 85,5% | 80,1% | 75,6% | 72,9% |

Skala minimum pada asumsi dasar (payable paduan 85%, pemulihan 80%): L1 4,6 t solder/bulan, L2 6,0 t.

**Gerbang G1 (L2): uji gabungan.** Bangun tungku S2 bila NPV L2 ≥ NPV L1 dengan kuotasi crude tin, kuotasi paduan, dan tekanan yang dijamin vendor dimasukkan bersama. Tabel: selisih payable crude tin − paduan minimum (poin) menurut tekanan tungku (suhu maksimum 1.200 °C, asumsi) dan skala; parameter lain base.

| Tekanan (Pa) \ t solder/bulan | 4,4 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|
| 1,2 | tidak tercapai | 8,6 | 4,1 | 1,8 |
| 5,0 | tidak tercapai | 8,6 | 4,1 | 1,9 |
| 10,0 | tidak tercapai | 8,7 | 4,2 | 2,0 |
| 20,0 | tidak tercapai | 9,1 | 4,6 | 2,3 |
| 30,0 | tidak tercapai | 9,1 | 4,6 | 2,3 |

Selisih dinyatakan setelah potongan Pb crude tin. Tekanan yang lebih buruk dikompensasi suhu sampai batas tungku; di atasnya Pb crude tin naik dan potongan pembeli bertambah. Karena itu kuotasi G1 harus untuk crude tin hasil uji distilasi pada tekanan yang dijamin vendor. Tidak tercapai = L2 butuh payable crude tin di atas 99,5% nilai Sn.

## 7. Titik silang skala (p0 base)

| Kondisi | Skala (t solder/bulan) | Rentang (eksponen CAPEX 0,5–0,7) | Setara board (t/bulan, yield 2,5%) |
|---|---|---|---|
| L2 melampaui L1 | 8,0 | 8,0–8,0 | 322 |
| L3 melampaui L2 | 69,0 | 49,7–117,9 | 2.760 |
| L3 melampaui L1 | 14,0 | 13,6–14,6 | 562 |
| L3v melampaui L2 | tidak dalam 0,5–500 | ––– | – |
| L3 melampaui L3v | 24,5 | 20,2–33,1 | 979 |

CAPEX S0–S1 dan S3 serta jumlah operator ikut skala (§1: eksp_capex, eksp_operator); tungku S2 tidak. Skala 7,5 t adalah skenario brief (300 t board/bulan). REMIND melaporkan ~175 t limbah elektronik/bulan semua jenis (§12), sehingga tonase board TV sebenarnya kemungkinan di bawah 300 t; pada skala di bawah titik silang L1–L2, model memilih L1.


Titik silang L2–L3 bergeser dengan p0 (§8) dan sangat peka terhadap selisih recovery Sn L2 vs L3 (kini 2,0 poin):

- Sn ke katode 98,5%: L3 melampaui L2 di 38,2 t solder/bulan.
- Sn ke katode 97,5%: L3 melampaui L2 di 69,0 t solder/bulan.
- Sn ke katode 96,0%: L3 melampaui L2 di 310,4 t solder/bulan.

## 7b. Unsur minor yang tidak diukur brief (Ag, Sb, Bi, As)

| Ag di umpan | Kredit Ag slime L3 (US$/th) | NPV L3 pada 7,5 t (US$ juta) | Level terbaik pada 7,5 t | L3 melampaui L2 (t solder/bulan) |
|---|---|---|---|---|
| 0,00% | 0 | -0,17 | L1 | 332,0 |
| 0,02% | 19.029 | -0,10 | L1 | 69,0 |
| 0,05% | 47.559 | 0,01 | L1 | 21,8 |
| 0,15% | 142.543 | 0,38 | L3 | 4,5 |
| 0,30% | 284.681 | 0,93 | L3 | 1,7 |

Pada suhu desain, Ag tidak menguap di S2 [@us938] sehingga tetap di crude tin (L2, tidak dibayar) dan baru terpisah ke slime di S3. Harga Ag US$1.607/kg, payable slime 70%. Kadar Ag menggeser titik silang L2–L3, jadi assay Ag adalah informasi yang menentukan keputusan, bukan sekadar pelengkap. Base 0,02% berasal dari satu lot solder 60/40 bekas (179 ppm Ag [@ferrell1976]), yaitu solder bak *wave soldering*, bukan solder board TV. Rasio Sn/Pb umpan tidak dapat menyingkirkan solder bebas timbal, karena kehilangan Sn di hulu menurunkan rasio itu juga. Board TV setelah 2006 lazim memakai SAC305 (3% Ag), jadi campuran kecil saja mengubah keputusan:

| Porsi SAC305 di solder umpan | Ag umpan | NPV L2 pada 7,5 t | NPV L3 pada 7,5 t | Terbaik | NPV L1 pada 4,4 t | NPV L3 pada 4,4 t | Terbaik | L3v lolos LME (Sb 0,03%) |
|---|---|---|---|---|---|---|---|---|
| 0% | 0,02% | 0,22 | -0,10 | L1 | -0,02 | -0,50 | L0 | ya |
| 2% | 0,07% | 0,22 | 0,09 | L1 | -0,02 | -0,39 | L0 | tidak |
| 5% | 0,14% | 0,22 | 0,36 | L3 | -0,02 | -0,23 | L0 | tidak |
| 10% | 0,27% | 0,22 | 0,82 | L3 | -0,02 | 0,03 | L3 | tidak |

Data pembeda yang murah: assay Ag pada tiga sampel, dan pemilahan board menurut tahun produksi (sebelum atau sesudah 2006).

| Skala (t solder/bulan) | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 |
|---|---|---|---|---|---|
| Ag minimum agar L3 > L2 | 0,226% | 0,139% | 0,105% | 0,065% | 0,040% |

Aturan keputusan: assay Ag pada solder; bila kadarnya di atas ambang pada skala operasi, bangun S3 (L3); bila di bawah, berhenti di L2. Ambang dihitung pada p0 base.

| Unsur | Batas LME [@lme] | Kadar maks. di umpan solder agar katode L3 lolos | Kadar maks. agar produk L3v lolos (Sb: 83% ke overhead VD2; Bi, As: tanpa penyisihan di VD2) | Tinggal di crude tin S2 (batas atas) | Terukur di solder 60/40 bekas [@ferrell1976] |
|---|---|---|---|---|---|
| Sb | 0,050% | 0,25% | 0,100% | 100% | 0,125% (2 lot) |
| Bi | 0,030% | 2,99% | 0,204% | 5% | <0,002–0,02% |
| As | 0,030% | 0,25% | 0,017% | 60% | tidak diukur |

Bi ikut Pb ke kondensat (β tinggi), jadi hanya ~1–5% Bi umpan yang tersisa di crude tin; As 20–60% (turunan tabel Metallo VD1, neraca paten tidak menutup, orde besar saja). Sb dipatok tinggal penuh seperti neraca. Akibatnya Bi bukan kendala L3v; Sb dan As tetap butuh assay.

L3v tidak punya slime: Sb, Bi, As, dan Ag yang tidak menguap di S2/VD2 tinggal di produk. Di Metallo, Sb ikut Sn di VD1 (residu 1,98% Sb) [@us022]. Jadi L3v hanya berlaku bila assay umpan di bawah kolom ini; bila di atas, L3 (elektrorefining) yang dipakai.


Asumsi konservatif: unsur tidak tersisih di S0–S2 dan 93,3% ke slime di S3 (batas bawah pada elektrorefining fluosilikat [@yang2025]; partisi pada elektrolit sulfat belum terverifikasi). Penguapan parsial Sb/As/Bi di S2 dan drossing S1 akan melonggarkan batas ini. Di atas batas, katode perlu elektrorefining dua tahap atau dijual di bawah spesifikasi LME. Rekomendasi: assay ICP-OES Ag, Sb, Bi, As pada tiga sampel solder.

## 8. Peta keputusan: level optimum per skala × p0

**Dross S1 dijual (base)**

| p0 \ t solder/bulan | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 | 60,0 | 150,0 |
|---|---|---|---|---|---|---|---|
| 40% | L1 (0,2) | L1 (0,7) | L1 (1,2) | L2 (3,3) | L2 (7,5) | L2 (16,2) | L3 (43,2) |
| 50% | L0 | L1 (0,3) | L1 (0,6) | L2 (2,0) | L2 (5,0) | L2 (11,0) | L3 (30,5) |
| 55% | L0 | L1 (0,0) | L1 (0,2) | L2 (1,3) | L2 (3,7) | L2 (8,5) | L3 (24,1) |
| 65% | L0 | L0 | L0 | L2 (0,0) | L2 (1,1) | L3 (3,3) | L3 (11,3) |
| 75% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |
| 85% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |

**Dross S1 sebagai limbah B3**

| p0 \ t solder/bulan | 2,5 | 5,0 | 7,5 | 15,0 | 30,0 | 60,0 | 150,0 |
|---|---|---|---|---|---|---|---|
| 40% | L1 (0,1) | L1 (0,6) | L1 (1,1) | L2 (3,0) | L2 (7,0) | L2 (15,1) | L3 (40,4) |
| 50% | L0 | L1 (0,1) | L1 (0,4) | L2 (1,7) | L2 (4,4) | L2 (9,9) | L3 (27,6) |
| 55% | L0 | L0 | L1 (0,1) | L2 (1,0) | L2 (3,1) | L2 (7,3) | L3 (21,3) |
| 65% | L0 | L0 | L0 | L0 | L2 (0,5) | L3 (2,1) | L3 (8,5) |
| 75% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |
| 85% | L0 | L0 | L0 | L0 | L0 | L0 | L0 |

Isi sel: level dengan NPV tertinggi (NPV US$ juta). L0 = tidak ada level pemurnian yang layak.

## 9.1 Monte Carlo (7,5 t solder/bulan, p0 55%, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Rata-rata | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|---|
| L1 | -0,85 | -0,24 | 0,26 | -0,27 | 29% | 20% |
| L2 | -0,67 | -0,18 | 0,28 | -0,19 | 32% | 18% |
| L3 | -0,90 | -0,29 | 0,23 | -0,32 | 25% | 10% |
| L3v | -0,77 | -0,28 | 0,15 | -0,30 | 21% | 3% |

Peluang tidak ada level layak (L0 terbaik): 50%. Keputusan menurut rata-rata NPV: L0 (tidak ada level dengan rata-rata positif). p0 dipatok pada nilai base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 0,5–10 Pa), saling bebas.

## 9.2 Monte Carlo (4,4 t solder/bulan, p0 55%, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Rata-rata | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|---|
| L1 | -0,67 | -0,31 | -0,01 | -0,33 | 9% | 9% |
| L2 | -0,83 | -0,46 | -0,14 | -0,47 | 3% | 1% |
| L3 | -1,10 | -0,62 | -0,25 | -0,65 | 1% | 0% |
| L3v | -0,94 | -0,55 | -0,24 | -0,57 | 1% | 0% |

Peluang tidak ada level layak (L0 terbaik): 89%. Keputusan menurut rata-rata NPV: L0 (tidak ada level dengan rata-rata positif). p0 dipatok pada nilai base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 0,5–10 Pa), saling bebas.

## 9.3 Monte Carlo (30,0 t solder/bulan, p0 55%, 10.000 iterasi)

| Level | NPV P10 (US$ juta) | P50 | P90 | Rata-rata | Peluang NPV > 0 | Peluang jadi level terbaik |
|---|---|---|---|---|---|---|
| L1 | -1,83 | 0,56 | 2,51 | 0,43 | 62% | 3% |
| L2 | 0,59 | 2,18 | 3,68 | 2,16 | 96% | 27% |
| L3 | 1,07 | 2,68 | 4,27 | 2,67 | 98% | 58% |
| L3v | 0,69 | 2,05 | 3,33 | 2,03 | 97% | 12% |

Peluang tidak ada level layak (L0 terbaik): 1%. Keputusan menurut rata-rata NPV: L3. p0 dipatok pada nilai base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 0,5–10 Pa), saling bebas.

## 9.4 Kepekaan terhadap p0 (4.000 iterasi per baris)

| p0 | Keputusan rata-rata pada 4,4 t (US$ juta) | Peluang L0 pada 4,4 t | EVPI pada 4,4 t (US$ rb) | Keputusan rata-rata pada 7,5 t (US$ juta) | Peluang L0 pada 7,5 t | EVPI pada 7,5 t (US$ rb) |
|---|---|---|---|---|---|---|
| 40% | L1 0,24 | 11% | 72 | L2 0,76 | 1% | 179 |
| 45% | L1 0,05 | 31% | 111 | L2 0,44 | 4% | 183 |
| 50% | L0 | 62% | 54 | L2 0,13 | 19% | 212 |
| 55% | L0 | 89% | 9 | L0 | 49% | 124 |
| 60% | L0 | 99% | 0 | L0 | 85% | 20 |
| 65% | L0 | 100% | 0 | L0 | 99% | 1 |
| 70% | L0 | 100% | 0 | L0 | 100% | 0 |
| acak 40–90% (tanpa faktur) | L0 | 87% | 23 | L0 | 68% | 127 |

Baris terakhir memakai sebaran p0 segitiga 40–55–90%. Hasilnya mencerminkan pilihan sebaran itu, bukan ketidakpastian yang dihadapi REMIND, dan sebagian iterasinya membayar solder kasar lebih tinggi daripada paduan bersih.

## 9.5 Sensitivitas global (Sobol) dan nilai informasi (EVPI/EVPPI)

| Parameter | Sobol NPV L1 pada 4,4 t | EVPPI pada 4,4 t (US$) | Sobol NPV L1 pada 7,5 t | EVPPI pada 7,5 t (US$) | Sobol ΔNPV L3−L2 pada 30 t | EVPPI pada 30 t (US$) |
|---|---|---|---|---|---|---|
| harga_sn | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| harga_pb | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| w_v1 | 0,01 | 0 | 0,01 | 0 | 0,00 | 0 |
| d_pay_L1 | 0,69 | 0 | 0,72 | 37.343 | 0,00 | 0 |
| d_pay_L2 | 0,00 | 0 | 0,00 | 10.175 | 0,47 | 78.931 |
| d_pay_L3 | 0,00 | 0 | 0,00 | 0 | 0,18 | 39.413 |
| d_pay_L3v | 0,00 | 0 | 0,00 | 0 | 0,00 | 1.126 |
| m_capex | 0,10 | 0 | 0,06 | 20.965 | 0,04 | 0 |
| m_opex | 0,02 | 0 | 0,01 | 0 | 0,00 | 0 |
| s1_pulih_a | 0,06 | 0 | 0,06 | 0 | 0,00 | 0 |
| capex_pulih_a | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s1_terbawa | 0,02 | 0 | 0,02 | 0 | 0,00 | 0 |
| s1_sn_per_lain | 0,01 | 0 | 0,01 | 0 | 0,00 | 0 |
| s0_snpb_ke_skim | 0,01 | 0 | 0,01 | 0 | 0,00 | 0 |
| pay_dross_sn | 0,09 | 0 | 0,09 | 3.971 | 0,00 | 0 |
| s2_sn_kondensat | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s2_p | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s2_dt_industri | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |
| s2_pb_di_crude | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |
| s1_cu_sisa | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s3_sn_ke_katoda | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |
| f_zn_lain | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| x_sb | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| vd2_pb_produk | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| x_ag | 0,00 | 0 | 0,00 | 0 | 0,21 | 19.118 |
| eta_vdf | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| v_sel | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| ce_er | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| s2_jam_panas | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| harga_ag | 0,00 | 0 | 0,00 | 0 | 0,00 | 0 |
| pay_ag_slime | 0,00 | 0 | 0,00 | 0 | 0,01 | 0 |

Sobol = indeks Sobol orde-1 (S₁), porsi varians output yang dijelaskan parameter itu sendiri. EVPPI = kenaikan harapan NPV bila nilai parameter itu diketahui pasti sebelum memilih level (L0–L3). EVPI semua parameter: US$9.214 pada 4,4 t, US$124.949 pada 7,5 t, US$258.977 pada 30 t. EVPPI tidak aditif: jumlahnya dapat melebihi EVPI. Estimasi binning 20 bin dari sampel §9.1, §9.2, dan §9.3; parameter acak (dummy) memberi EVPPI 0, jadi nilai > 0 bukan noise. Bila EVPPI kecil sementara indeks Sobol besar, parameter itu menentukan besar NPV tetapi tidak mengubah keputusan level.

## 9.6 Nilai data Fase 0 (aturan gabungan)

| Skala (t/bulan) | Bangun sekarang (US$ rb) | Data Fase 0 lalu uji gabungan (US$ rb) | Informasi sempurna (US$ rb) | Nilai data Fase 0 (US$ rb) | Peluang membangun | Peluang rugi bila membangun | Peluang jalur paket | Peluang rugi jalur paket |
|---|---|---|---|---|---|---|---|---|
| 4,4 | 0 | 8 | 9 | 8 | 9% | 13% | 1% | 30% |
| 7,5 | 0 | 116 | 125 | 116 | 48% | 8% | 21% | 12% |

Harapan NPV pada p0 base. Bangun sekarang = level dengan rata-rata NPV tertinggi (L0 bila semua negatif). Uji gabungan: besaran yang diukur di Fase 0 (payable paduan, payable crude tin, payable katode, payable Sn L3v, logam terbawa skim S0, pemulihan pemisah dross, lelehan terbawa, harga dross, CAPEX, CAPEX pemisah dross, tekanan tungku, kadar Ag, kadar Sb, variasi umpan) diketahui, parameter lain base, lalu dipilih level dengan NPV tertinggi bila positif. Peluang rugi sisa berasal dari besaran yang tidak diukur (harga Sn, OPEX, Sn di kondensat, dan lainnya). Nilai data Fase 0 adalah batas atas biaya Fase 0 yang masih menguntungkan. Jalur paket = NPV L1 < 0 tetapi level lain positif, sehingga L1 dan L2 (atau L3) diajukan sekaligus (Gambar 6.3, Lampiran L.1). Nilai data adalah batas atas, karena Fase 0 dianggap mengukur tanpa galat: pemulihan dari uji lab 50–100 kg disamakan dengan skala penuh, dan penawaran CAPEX dengan biaya akhir. Karena itu peluang rugi sisa adalah batas bawah.

## 9.7 Payable berkorelasi (4.000 iterasi per baris)

| ρ payable | Keputusan rata-rata (US$ juta) pada 4,4 t | Peluang jadi terbaik pada 4,4 t | EVPI (US$ rb) pada 4,4 t | Keputusan rata-rata (US$ juta) pada 7,5 t | Peluang jadi terbaik pada 7,5 t | EVPI (US$ rb) pada 7,5 t |
|---|---|---|---|---|---|---|
| 0,0 | L0 | L0 89% / L1 9% / L2 1% / L3 0% / L3v 0% | 9 | L0 | L0 49% / L1 20% / L2 18% / L3 9% / L3v 4% | 124 |
| 0,5 | L0 | L0 89% / L1 9% / L2 1% / L3 0% / L3v 0% | 9 | L0 | L0 51% / L1 19% / L2 17% / L3 9% / L3v 3% | 119 |
| 0,9 | L0 | L0 89% / L1 10% / L2 1% / L3 0% / L3v 0% | 8 | L0 | L0 56% / L1 17% / L2 15% / L3 9% / L3v 2% | 105 |

Geser payable L1, L2, L3, dan L3v ditarik dengan kopula Gauss satu faktor pasar bersama (ρ = korelasi antar-level); sebaran marginal tetap sama dengan §9.1. ρ = 0 mereproduksi Monte Carlo §9.1–§9.2 (n berbeda). Korelasi tinggi meniru pasar yang melebarkan diskon semua produk bersama.

## 9.8 Harga Sn jangka panjang (4.000 iterasi per baris)

| Sebaran harga Sn | Min / modus / maks (US$/t) | Keputusan rata-rata (US$ juta) pada 4,4 t | Peluang jadi terbaik pada 4,4 t | Keputusan rata-rata (US$ juta) pada 7,5 t | Peluang jadi terbaik pada 7,5 t |
|---|---|---|---|---|---|
| Jangka pendek (base, brief + SMM/proyeksi Q1 2027) | 36.000 / 40.825 / 49.000 | L0 | L0 89% / L1 9% / L2 1% / L3 0% / L3v 0% | L0 | L0 49% / L1 20% / L2 18% / L3 9% / L3v 4% |
| Historis 10 tahun 2016-2025 (P10, P50, P90) | 17.853 / 23.029 / 32.554 | L0 | L0 100% / L1 0% / L2 0% / L3 0% / L3v 0% | L0 | L0 92% / L1 6% / L2 1% / L3 1% / L3v 0% |
| Rezim 2021-2026 (min tahunan, median 2021-2025, maks bulanan) | 25.912 / 31.383 / 55.360 | L0 | L0 92% / L1 6% / L2 1% / L3 0% / L3v 0% | L0 | L0 60% / L1 17% / L2 13% / L3 7% / L3v 3% |

Rata-rata tahunan Sn (IMF/FRED, cocok dengan World Bank Pink Sheet): 2016–2025 P10/P50/P90 = 17.853/23.029/32.554 US$/t; 2021–2025 25.912–34.058; rata-rata Jan–Okt 2026 ~51 rb (bulanan maks. 55.360, Agu 2026) (audit/putaran4/riset_dross_harga.md). Harga brief US$40.825/t berada di antara rezim 2021–2025 dan 2026. Proyeksi World Bank meleset jauh (CMO Apr 2026: 2026 US$41 rb, realisasi ~51 rb), jadi tidak dipakai sebagai pusat sebaran. Harga impas per level ada di §5d.

## 10.1 Tornado NPV L1 (7,5 t solder/bulan)

| Parameter | Rendah | Tinggi | NPV rendah (US$ juta) | NPV tinggi (US$ juta) | Rentang |
|---|---|---|---|---|---|
| Payable solder kasar saat ini p0 | 0,4 | 0,7 | 1,25 | -0,75 | 1,99 |
| Geser payable paduan L1 (fraksi LME) | -0,3 | 0,05 | -1,26 | 0,50 | 1,77 |
| Kredit Sn dross Cu_{6}Sn_{5} (fraksi LME) | 0 | 0,4 | 0,10 | 0,63 | 0,52 |
| Pengali CAPEX | 0,5 | 2 | 0,42 | -0,09 | 0,51 |
| Pemulihan pemisah dross | 0,4 | 0,9 | -0,16 | 0,35 | 0,51 |
| Geser payable produk (fraksi LME) | -0,05 | 0,03 | -0,00 | 0,40 | 0,40 |
| WACC | 0,2 | 0,1 | 0,04 | 0,32 | 0,28 |
| Lelehan terbawa dross (kg/kg padatan) | 2,8 | 0,8 | 0,08 | 0,34 | 0,26 |
| Harga Sn (US$/t) | 36.000 | 49.000 | 0,16 | 0,40 | 0,25 |
| Variasi umpan (0=Y2, 1=V1) | 1 | 0 | 0,01 | 0,25 | 0,23 |
| Logam terbawa skim S0 (fraksi) | 0,15 | 0,03 | 0,10 | 0,30 | 0,20 |
| Sn terikat Fe/Ni (kg/kg lain) | 2 | 0 | 0,17 | 0,33 | 0,16 |
| Pengali OPEX tetap | 0,8 | 1,3 | 0,31 | 0,16 | 0,15 |
| Modal kerja (bulan) | 3 | 1 | 0,20 | 0,30 | 0,10 |
| Kontingensi CAPEX | 0,3 | 0,1 | 0,22 | 0,28 | 0,06 |
| CAPEX pemisah dross (US$) | 25.000 | 6.250 | 0,23 | 0,26 | 0,02 |
| Masa susut pajak (tahun) | 16 | 8 | 0,25 | 0,26 | 0,01 |

## 10.2 Tornado NPV L1 (4,4 t solder/bulan)

| Parameter | Rendah | Tinggi | NPV rendah (US$ juta) | NPV tinggi (US$ juta) | Rentang |
|---|---|---|---|---|---|
| Payable solder kasar saat ini p0 | 0,4 | 0,7 | 0,57 | -0,60 | 1,17 |
| Geser payable paduan L1 (fraksi LME) | -0,3 | 0,05 | -0,90 | 0,13 | 1,04 |
| Pengali CAPEX | 0,5 | 2 | 0,11 | -0,26 | 0,37 |
| Kredit Sn dross Cu_{6}Sn_{5} (fraksi LME) | 0 | 0,4 | -0,10 | 0,21 | 0,31 |
| Pemulihan pemisah dross | 0,4 | 0,9 | -0,25 | 0,04 | 0,30 |
| Geser payable produk (fraksi LME) | -0,05 | 0,03 | -0,16 | 0,07 | 0,24 |
| Lelehan terbawa dross (kg/kg padatan) | 2,8 | 0,8 | -0,11 | 0,04 | 0,15 |
| Harga Sn (US$/t) | 36.000 | 49.000 | -0,07 | 0,08 | 0,14 |
| Pengali OPEX tetap | 0,8 | 1,3 | 0,04 | -0,10 | 0,14 |
| Variasi umpan (0=Y2, 1=V1) | 1 | 0 | -0,15 | -0,02 | 0,14 |
| WACC | 0,2 | 0,1 | -0,10 | 0,02 | 0,12 |
| Logam terbawa skim S0 (fraksi) | 0,15 | 0,03 | -0,10 | 0,01 | 0,12 |
| Sn terikat Fe/Ni (kg/kg lain) | 2 | 0 | -0,06 | 0,03 | 0,09 |
| Modal kerja (bulan) | 3 | 1 | -0,04 | 0,01 | 0,06 |
| Kontingensi CAPEX | 0,3 | 0,1 | -0,04 | 0,00 | 0,04 |
| CAPEX pemisah dross (US$) | 25.000 | 6.250 | -0,03 | -0,01 | 0,02 |
| Masa susut pajak (tahun) | 16 | 8 | -0,02 | -0,01 | 0,01 |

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
| Energi S2 (kWh/t paduan) | 592 | ~600; 480–950 | [@jia2013] (η_vdf dikalibrasi ke sini, bukan uji independen); [@chmm] | selisih -1,3% |
| Energi S2 efektif dengan kampanye (kWh/t paduan) | 1.143 | 792–850; ≤950 | [@cn827]; [@chmm] (jam pemanasan = asumsi) | di atas rentang |
| Energi S3 (kWh/t katode) | 196 | 180–220 DC | [@mysteel] (elektrolit asam); V_sel dan CE dari [@gb50919], bukan dari pembanding ini | dalam rentang |

Catatan [@pu2018]: angka 98,67% di abstraknya adalah kadar Sn residu, bukan recovery. Umpannya crude tin (5% Pb), bukan paduan ~50% Pb, dan uji skala 80 g; kehilangan Sn di sana termasuk penguapan bersama As/Sb/Bi. Model memakai Sn di kondensat dari data industri [@cn827]; dampak rentang lebar ada di tornado §10.

**Kepekaan terhadap angka pembanding lain**

| Skenario | NPV L2 pada 7,5 t (US$ juta) | Level terbaik pada 7,5 t | L3 melampaui L2 (t/bulan) |
|---|---|---|---|
| Base | 0,22 | L1 | 69,0 |
| Energi S2 = 821 kWh/t (titik tengah paten dua tahap) alih-alih 600 | 0,21 | L1 | 68,9 |
| V_sel 0,30 V, CE 0,92 (151 kWh/t) alih-alih 0,35 V, 0,85 | 0,22 | L1 | 68,7 |
| p0 = 60% | -0,11 | L0 | 63,7 |
| p0 = 70% | -0,76 | L0 | 54,9 |
| Tungku penjual 10 Pa (suhu dinaikkan untuk Pb 1%) | 0,21 | L1 | 69,0 |
| Tungku penjual 30 Pa (suhu dibatasi 1.200 °C) | 0,16 | L1 | 45,0 |
| Tungku 10 Pa tanpa menaikkan suhu (982 °C) | -0,15 | L1 | 6,3 |

Energi dan parameter elektrolisis menggeser NPV kurang dari US$0,05 juta dan tidak mengubah level terbaik. p0 menentukan apakah ada level yang layak (lihat §6 dan §8).

## 12. Konteks REMIND dan pasar

| Fakta | Nilai | Implikasi ke model | Sumber |
|---|---|---|---|
| Pendanaan REMIND (Mei 2025) | US$1,3 juta | CAPEX L2 = 49%, L3 = 70% dari putaran itu | [@remind2025] |
| Rencana REMIND | fasilitas pemurnian hidro- dan pirometalurgi dalam 1–3 tahun | dana itu untuk pemisahan fisik; CAPEX L2–L3 butuh pendanaan tambahan yang memang direncanakan REMIND. Jendela 1–3 tahun dihitung sejak Mei 2025 (berakhir ~Mei 2028): pada jalur AMDAL, L1 beroperasi ~akhir 2028, di luar jendela; hanya jalur cepat (RKL-RPL rinci kawasan industri) yang masuk (Lampiran L.3) | [@remind2025] |
| Limbah elektronik diolah | ~3.500 t (Sep 2023–Mei 2025) ≈ 175 t/bulan, semua jenis; target 6.000 t pada akhir 2025 (≈357 t/bulan) | laju historis ≈ 4,4 t solder/bulan bila semua board TV (porsi board menarik ke bawah); target 6.000 t setara ≈ 8,9 t solder/bulan, di atas titik silang L1–L2 (§7) | [@remind2025] |
| Yield solder dari board | 2,5%, belum diukur di REMIND | skala di §7–§8 dihitung untuk rentang lebar | [@brief] |
| Pembeli domestik | kandidat: Stania (Batam), PT Timah Industri (Cilegon), PT Timah; Pb: PT Non Ferindo Utama (Tangerang); belum ada kuotasi tertulis | p0 dan payable L1–L3 tetap asumsi; kuotasi adalah data pertama yang dicari | asumsi tim |
| Ekspor | Permendag 6/2026 melarang ekspor paduan timah, skrap timah, dan timah batangan <99,9% Sn | L1, L2, dan L3v hanya pasar domestik; solder ekspor wajib berbahan timah batangan ber-BPTB atau impor | [@permendag6; @permendag5] |
