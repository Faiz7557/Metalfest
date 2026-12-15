"""Model neraca massa, energi, tekno-ekonomi, dan ketidakpastian Case 02 ECC MetalFest ITB 2027.

Pemurnian Sn dari solder kasar hasil Dismantling Machine Furnace board TV (REMIND).
Rute: S0 liquation -> S1 drossing -> S2 distilasi vakum -> S3 elektrorefining sulfat.
Level produk: L0 solder kasar apa adanya, L1 paduan Sn-Pb bersih (S0-S1),
L2 crude tin ~99% (S0-S2), L3 katoda Sn >=99,9% (S0-S3).

Jalankan:  python case02_model.py
Hasil:     output_case02.md di folder yang sama (siap dikutip ke EA dan lampiran).

Semua angka masukan ada di ASUMSI beserta sumber/statusnya. Ubah di sana, jalankan ulang.
Model memakai pustaka standar Python saja.

Termodinamika S2 (MIVM Pb-Sn) ada di mivm_pbsn.py.
ponytail: Ag dimodelkan sebagai skenario (tidak diukur di brief); Sb/Bi/As hanya dicek
sebagai batas toleransi spesifikasi, belum dilacak di neraca. Lacak bila hasil assay ICP tersedia.
"""
import contextlib
import functools
import math
import random
import statistics
from pathlib import Path

import mivm_pbsn as mivm

# ---------------------------------------------------------------------------
# 1. ASUMSI: (nilai, satuan, sumber/status). "brief" = case brief panitia.
# ---------------------------------------------------------------------------
ASUMSI = {
    # Harga, kurs, keuangan (brief)
    "harga_sn": (40825, "US$/t", "brief, LME cash 24 Nov 2026"),
    "harga_pb": (1786, "US$/t", "brief, LME cash 24 Nov 2026"),
    "kurs": (18275, "Rp/US$", "brief"),
    "tarif_listrik": (1114.74, "Rp/kWh", "brief, golongan I-3/TM"),
    "upah_operator": (5.4e6, "Rp/bulan", "brief; di atas UMK Kab. Tangerang 2026 Rp5.210.377 [@kepgub703]"),
    "bpjs": (0.11, "fraksi gaji", "iuran pemberi kerja JKK 0,24-1,74% + JKM 0,3% + JHT 3,7% + JP 2% [@bpjs] + JKN 4%"),
    "upah_supervisor": (15e6, "Rp/bulan", "asumsi tim"),
    "bulan_gaji": (13, "bulan/tahun", "asumsi tim (12 + THR)"),
    "wacc": (0.12, "-", "brief"),
    "umur": (10, "tahun", "brief"),
    "eskalasi": (0.0, "fraksi/tahun", "0 = harga dan biaya datar (base). WACC brief 12% dibaca nominal, jadi base "
                 "konservatif (setara memakai 12% sebagai tingkat riil); §5c menguji eskalasi = inflasi"),
    "inflasi": (0.025, "fraksi/tahun", "titik tengah sasaran inflasi BI 2,5±1% untuk 2026-2027 (riset putaran4)"),
    "tunda_amdal_bulan": (18, "bulan", "Lampiran L: data Fase 0 bulan 0-6, AMDAL bulan 6-18, konstruksi L1 mulai "
                          "bulan 18; dokumen AMDAL dibayar ~bulan 12"),
    "tunda_uklupl_bulan": (9, "bulan", "Lampiran L: jalur cepat RKL-RPL rinci kawasan industri, G0 di bulan 9"),
    "solder_t_bulan": (7.5, "t/bulan", "brief: 300 t board x yield 2,5%"),
    # Komposisi umpan (brief, Y2 dengan flux, ICP-MS & AAS)
    "x_sn": (0.4339, "fraksi massa", "brief, Y2 dengan flux"),
    "x_pb": (0.4005, "fraksi massa", "brief, Y2 dengan flux"),
    "x_al": (0.0986, "fraksi massa", "brief, Y2 dengan flux"),
    "x_cu": (0.0457, "fraksi massa", "brief, Y2 dengan flux"),
    "x_lain": (0.0214, "fraksi massa", "brief, Zn+Ca+Ni+Fe"),
    "f_zn_lain": (0.40, "fraksi dari x_lain", "inferensi dari perubahan Zn terukur −52,8% dengan flux "
                  "(model/output_rm1.md §3): Zn 28-50% dari Zn+Ca+Ni+Fe, ~0,6-1,1% solder. Zn larut di lelehan "
                  "(eutektik Sn-Zn ~9% Zn), tidak ikut dross padat S1; menguap ke kondensat di S2"),
    "l1_spek": (1, "0/1", "1 = paduan L1 dimurnikan ke spesifikasi solder Sn-Pb (drossing oksidatif Zn + sulfur "
                "Cu) agar payable L1 berlaku; 0 = paduan S1 dijual tanpa langkah ini"),
    "zn_spek_l1": (0.00001, "fraksi massa", "batas Zn ISO 9453:2006 untuk Sn50/Sn60/Sn63 (0,001%; ASTM B32 0,005%) "
                   "(audit/putaran3/riset_spesifikasi_zn_sulfur.md)"),
    "cu_spek_l1": (0.0008, "fraksi massa", "batas Cu ISO 9453:2006 dan ASTM B32 (0,08%); Cu sisa CALPHAD 0,16% = 2x batas"),
    "logam_per_zn": (3.0, "kg Sn+Pb/kg Zn dibuang", "asumsi tim: logam terbawa terak ZnCl2/ZnO (sumber tidak ditemukan; "
                     "Zn teroksidasi sebelum Sn, model/output_rm1.md §1)"),
    "nh4cl_per_zn": (2.5, "kg/kg Zn", "1,5x stoikiometri Zn + 2NH4Cl -> ZnCl2 (1,64 kg/kg); perlakuan SnCl2 atau NaOH "
                     "dilaporkan mencapai Zn 10-15 ppm (ringkasan dokumen pindaian, keyakinan rendah)"),
    "harga_nh4cl": (250, "US$/t", "asumsi tim, harga indikatif"),
    "s_per_cu": (0.33, "kg S/kg Cu dibuang", "~130% stoikiometri Cu2S (0,252) dari ringkasan paten; Cu2S dominan di "
                 "bawah 250 C dan Cu dapat <0,0024% (abstrak JOM 2026) (riset putaran3)"),
    "logam_per_cu_s": (3.0, "kg Sn+Pb/kg Cu dibuang", "asumsi tim: logam terbawa dross Cu2S (sumber tidak ditemukan)"),
    "harga_s": (200, "US$/t", "asumsi tim, harga indikatif sulfur"),
    "s_ke_so2": (0.3, "fraksi S", "asumsi tim: porsi sulfur terbakar menjadi SO2 (sumber tidak ditemukan)"),
    "capex_spek_l1": (10e3, "US$", "asumsi tim: pengaduk + kap isap SO2/fume untuk langkah Zn dan sulfur"),
    "vd2_t": (1322.15, "K", "lintasan kedua distilasi vakum (L3v): 1.049 C, Metallo VD2 [US 2022/0074022 A1 [0219]]"),
    "vd2_p": (0.5, "Pa", "Metallo VD2 [0219]; tungku S2 desain 1,2 Pa, jadi perlu pompa tambahan (capex L3v)"),
    "vd2_pb_produk": (0.0003, "fraksi massa", "target di bawah LME 0,050%; Metallo VD2 bottom 0,0011% (Tabel 7, "
                      "keyakinan sedang); dipakai 0,03% konservatif"),
    "s2_henti": (0.0, "fraksi tahun", "skenario §4d: porsi tahun saat tungku S2 tidak tersedia dan paduan S1 dijual "
                 "seharga produk L1; 0 = base"),
    "vd2_sn_overhead": (0.063, "fraksi Sn crude", "inferensi dari neraca Metallo VD2; overhead didaur ke S2 (energi saja)"),
    "x_sb": (0.00125, "fraksi massa", "tidak diukur brief. Base = satu-satunya data terukur, solder 60/40 bekas 0,125% "
             "(2 lot, bak wave soldering, bukan board TV) [@ferrell1976]; ISO 9453 mengizinkan 0,20% (kelas E 0,05%) "
             "[@iso9453]. Rentang 0-0,20% di Monte Carlo. Sb ikut Sn di S0-S2 (Metallo VD1: residu 1,98% Sb [@us022])"),
    "vd2_sb_buang": (0.83, "fraksi Sb", "inferensi Metallo VD2 Tabel 7 [@us022]: Sb 2,1% -> 0,38% di residu dengan umpan "
                     "Pb tambahan (keyakinan sedang); Bi dan As tidak dikredit"),
    "pay_l3v_offspek": (0.93, "fraksi LME", "bila produk L3v di luar spesifikasi LME (Sb >0,050% atau total pengotor "
                        ">0,15%), dijual setara crude tin (payable L2)"),
    "l1_sn_target": (0.45, "fraksi massa", "paduan L1 diencerkan dengan Pb murni agar masuk S-Pb55Sn45 ISO 9453 (Sn "
                     "44,5-45,5%), syarat standar produk Permen LHK 6/2021 Pasal 109 [@permenlhk6]; 0 = tanpa penyesuaian. "
                     "Biaya bersih = Pb dibeli pada LME, dibayar kembali pada payable Pb L1"),
    "cu_spek_l3v": (0.0003, "fraksi massa", "Cu crude sebelum VD2 (sulfur): Cu tidak menguap, jadi produk <= LME 0,050%"),
    "x_nonlogam": (0.0, "fraksi massa solder kasar", "tidak diberikan brief (komposisi ternormalisasi). Total logam "
                   "terukur naik 15% dengan flux, sama untuk Sn, Pb, Al (model/output_rm1.md §2), jadi sampel memuat "
                   "non-logam. Base 0 = basis logam; 0-20% di §2b. Non-logam keluar ke skim S0; CAPEX dan OPEX "
                   "variabel tetap per t solder kasar"),
    "x_ag": (0.0002, "fraksi massa", "tidak diukur di brief; satu lot solder 60/40 bekas memuat 179 ppm Ag "
             "[@ferrell1976]. Rasio Sn/Pb tidak dipakai sebagai bukti, karena rasio yang sama dapat dijelaskan "
             "kehilangan Sn di hulu. Rentang 0-0,15% di Monte Carlo (setara <=5% massa solder SAC305); campuran SAC "
             "sampai 10% diuji di §7b"),
    "harga_ag": (1607, "US$/kg", "asumsi tim, US$50/oz (kisaran harga Okt 2026)"),
    "pay_ag_slime": (0.70, "fraksi", "asumsi; payable Ag dalam slime S3 dari refiner logam mulia"),
    "w_v1": (0.0, "-", "bobot campuran komposisi V1 (0 = Y2 murni); dipakai Monte Carlo"),
    # S0 liquation/filtrasi 280-350 C
    "s0_al_keluar": (0.95, "fraksi", "asumsi; Al logam padat terbawa (kelarutan rendah)"),
    "s0_cu_keluar": (0.15, "fraksi", "asumsi; intermetalik kasar"),
    "s0_lain_keluar": (0.50, "fraksi", "asumsi"),
    "s0_snpb_ke_skim": (0.06, "fraksi", "asumsi; logam basah terbawa skim, setara 0,45 kg per kg padatan sebelum sweating "
                        "(dross S1 1,5). Rentang 0,03-0,15 di Monte Carlo; diukur di uji lab Fase 0"),
    "s0_sweating": (0.70, "fraksi", "asumsi; logam skim yang dipulihkan lewat sweating"),
    # S1 drossing (pendinginan -> Cu_{6}Sn_{5}, lalu NaOH dan S)
    "s1_cu_ke_cu6sn5": (0.966, "fraksi Cu", "CALPHAD §3c (96,6% Cu mengendap sebagai Cu_{6}Sn_{5}); sisanya ke Cu2S"),
    "s1_terbawa": (1.5, "kg lelehan/kg padatan dross", "median sumber dross Cu industri (rentang 0,8-2,8 di Monte "
                   "Carlo): dross Cu timbal kasar ~50% Pb logam terbawa, Tabel II 47,6% = 0,9-1,0 kg/kg [@us507]; "
                   "Pb yang dibebaskan dari dross Cu 2,0 (Gbr. 1) dan 2,6-2,8 kg/kg (Contoh 1-2), dross solder Cu-Sn "
                   "Pb 45% = >=0,8 kg/kg [@us761]. Analogi: dross sumber berbasis sulfida pada bullion Pb, bukan "
                   "Cu_{6}Sn_{5} di Sn-Pb"),
    "s1_sn_per_lain": (1.0, "kg Sn/kg Zn+Ca+Ni+Fe", "asumsi; Fe dan Ni mengikat Sn sebagai FeSn2 (4,25 kg Sn/kg Fe) dan "
                       "Ni3Sn4 (2,70 kg Sn/kg Ni), Zn dan Ca tidak. Porsi Fe+Ni dalam 'lain' tidak diukur; rentang 0-2"),
    "s1_cu_sisa": (0.0016, "fraksi massa", "CALPHAD [@pycalphad; @nist]: Cu larut di "
                   "lelehan 52Sn-48Pb setimbang dengan Cu_{6}Sn_{5} pada 250 C; 0,38% pada 300 C, 0,86% pada 350 C (§3c). "
                   "Tanpa kredit langkah sulfur; Cu sisa ikut crude tin S2 lalu ke slime S3"),
    "s1_oksida": (0.01, "fraksi Sn/Pb", "asumsi; Sn dan Pb teroksidasi ke dross"),
    "s1_dross_pulih": (0.40, "fraksi", "asumsi tim, hanya untuk skenario tanpa unit pemulihan: logam Sn-Pb di dross "
                       "oksida yang dipulihkan dengan pengepresan; Sn di Cu_{6}Sn_{5} tidak pulih dengan cara ini"),
    "dross_b3": (0, "0/1", "skenario: 1 = dross S1 diserahkan ke pengelola limbah B3 berizin tanpa kompensasi (kredit 0 + "
                 "biaya_b3); 0 = diserahkan ke pemanfaat limbah B3 berizin dengan kompensasi pay_dross_sn (base)"),
    "biaya_amdal": (650e6, "Rp", "asumsi tim: dokumen AMDAL industri kecil Rp0,3–1 miliar (perkiraan, belum ada "
                    "penawaran; diminta di langkah 0e). Dibayar setelah pra-gerbang G0a, ~12 bulan sebelum konstruksi L1"),
    "biaya_uklupl": (150e6, "Rp", "asumsi tim: dokumen RKL-RPL rinci + Persetujuan Teknis; belum ada penawaran (§5c)"),
    "biaya_b3": (4900, "Rp/kg dross", "pengolahan minimal Rp4.000/kg [@kemenlh2026] + angkut ~Rp900/kg (asumsi tim, belum "
                 "terverifikasi); perlu penawaran pengelola berizin. Massa dross = logam saja (reagen tidak "
                 "dihitung), jadi biaya ini batas bawah"),
    "s1_pulih_skenario": (1, "0/1/2", "pemulihan logam dari dross S1: 0 = tanpa unit pemulihan (s1_dross_pulih); "
                          "1 = skenario a, pemisahan solder-dross (rute usulan); 2 = skenario b, perlakuan natrium "
                          "sulfida (Asarco, opsi lanjutan)"),
    "s1_pulih_a": (0.80, "fraksi", "skenario a: 'solder recovery rates of 80-90%' dari campuran solder-dross "
                   "[@us370]; dipakai batas bawah. Berlaku untuk lelehan terbawa dan logam di dross oksida"),
    "capex_pulih_a": (12.5e3, "US$", "skenario a: asumsi tim, ~US$5.000 mesin pemisah dross x 2,5 terpasang (faktor "
                      "sama dengan tungku S2); harga mesin belum terverifikasi ke penawaran"),
    "s1_pulih_b": (0.94, "fraksi", "skenario b: Contoh 1 [@us761], 10.695 lb Pb dibebaskan dari "
                   "11.322 lb Pb di dross Cu (94%), Na2S pada 1.100 F (593 C) dalam kettle besi tuang. Hanya lelehan "
                   "terbawa; oksida tetap pada s1_dross_pulih. Sn terikat Cu_{6}Sn_{5} tidak dikredit (Contoh 3 dross solder "
                   "memindahkan sebagian besar Sn ke logam, tetapi neracanya tidak menutup)"),
    "na2s_per_kg": (0.195, "kg Na2S basah/kg dross", "Contoh 3 [@us761]: 4.000 lb Na2S (40% air) untuk 20.485 lb "
                    "dross solder"),
    "harga_na2s": (518, "US$/t", "asumsi tim, harga indikatif Na2S industri (belum terverifikasi)"),
    "kwh_per_kg_b": (0.25, "kWh/kg dross", "pemanasan dross 25 -> 593 C, cp ~0,4 kJ/kg.K, efisiensi kettle 0,25 "
                     "(sama dengan eta_kettle); perkiraan tim"),
    "capex_pulih_b": (40e3, "US$", "asumsi tim: kettle besi tuang kedua + pembakar + kap isap, ~1/3 CAPEX "
                      "S0-S1; rentang 20-80 rb di tornado"),
    "pay_dross_sn": (0.11, "fraksi LME","dikalibrasi ke harga lapak dross solder US$1,10/lb = US$2,43/kg "
                     "[@rockaway_dross]: pada base, kredit per kg dross S1 = US$2,4. Dross "
                     "diserahkan ke pemanfaat limbah B3 berizin (PP 22/2021 Pasal 297) [@pp22]. Pembanding tidak setara: "
                     "dross lapak berupa oksida, dross S1 kaya Cu_{6}Sn_{5}. Rentang 0-40% di Monte Carlo"),
    # S2 distilasi vakum 950-1.100 C, 1-20 Pa
    "s2_sn_kondensat": (0.0073, "fraksi massa", "industri tahap 1 (20 t, 0,5 Pa, 1.100-1.150 C): 0,61-0,85% Sn di kondensat Pb [@cn827]; "
                        "eksperimen lab 0,085-0,35% pada 1.173-1.273 K dan 20 Pa [@kong2012]. Dipakai sebagai batas bawah "
                        "(percikan); di atas 1.125 C naik sebanding rasio tekanan uap Sn/Pb"),
    "s2_pb_di_crude": (0.01, "fraksi massa", "target; titik industri Metallo [@us938]: crude Sn ~1% Pb pada "
                       "982 C dan 1,2 Pa; rentang paten 0,6-10%. MIVM kesetimbangan memberi 0,65% di titik itu. Bila suhu yang "
                       "dibutuhkan melebihi s2_t_maks, Pb = kesetimbangan MIVM pada (s2_t_maks - s2_dt_industri)"),
    "s2_dt_industri": (29, "K", "titik desain = titik industri Metallo 982 C, 1,2 Pa [@us938], yaitu suhu "
                       "kesetimbangan MIVM untuk 1% Pb (953 C) + 29 K. Koreksi 185-323 K dari paten paduan ber-Sb [@cn827] ("
                       "Sb 6-13%) hanya dipakai sebagai batas atas Monte Carlo (§3b)"),
    "s2_p": (1.2, "Pa", "spesifikasi desain = titik industri Metallo [@us938]; tungku industri Tiongkok 0,1-0,5 Pa "
             "[@cn827; @jia2013]. Tungku penjual 10-30 Pa [@chmm] butuh suhu lebih tinggi untuk Pb 1%: energi dan Sn "
             "di kondensat naik, dibatasi s2_t_maks. Rentang 1-30 Pa (log-seragam) di Monte Carlo"),
    "s2_t_maks": (1473.15, "K", "asumsi konservatif: 1.200 C dari judul listing tungku lab penjual lain [@dming] (atribut "
                  "produknya 1.800 C); suhu maksimum tungku yang dihargai [@alibaba] belum diketahui dan dimintakan "
                  "jaminan vendor di Fase 0"),
    "s2_kopel": (1, "0/1", "1 = suhu S2 dibatasi tungku dan Sn kondensat naik dengan suhu; 0 = perilaku model lama "
                 "(dipakai waterfall dan uji konsistensi)"),
    # S3 elektrorefining sulfat
    "s3_sn_ke_katoda": (0.975, "fraksi", "asumsi setelah anode scrap didaur ulang"),
    # Energi
    "t_leleh": (623, "K", "suhu kettle S0-S1 (350 C, batas atas liquation)"),
    "eta_kettle": (0.25, "fraksi", "asumsi; efisiensi termal kettle terbuka"),
    "eta_vdf": (0.275, "fraksi", "dikalibrasi ke ~600 kWh/t, konsumsi rata-rata tungku vakum Pb-Sn industri >10 t/hari "
                "[@jia2013], pada suhu desain S2; rentang 480-950 kWh/t (batas atas spesifikasi penjual [@chmm]) di "
                "Monte Carlo"),
    "v_sel": (0.35, "V", "0,2-0,4 V, umumnya 0,35 V [@gb50919]"),
    "ce_er": (0.85, "fraksi", "efisiensi arus 80-85% di pabrik Tiongkok [@gb50919]"),
    "eta_rect": (0.95, "fraksi", "asumsi; efisiensi rectifier"),
    "ef_grid": (0.87, "t CO2/MWh", "Banten - Jamali 0,87 kgCO2e/kWh, data Faktor Emisi 2019 KESDM, combined "
                "margin 50% OM + 50% BM [@bi2026]; emisi listrik tambahan terhadap L0 (gate-to-gate)"),
    # Ekonomi lintas level
    "p0": (0.55, "fraksi LME", "asumsi, belum ada kuotasi pembeli untuk REMIND. Lapak skrap AS membayar solder Sn-Pb "
           "bersih ~53-55% nilai Sn terkandung [@rockaway]; umpan REMIND lebih kotor (Al 10%, Cu 4,6%), jadi 55% "
           "cenderung batas atas. Di Monte Carlo p0 dipatok pada nilai ini karena REMIND membacanya dari faktur; "
           "kepekaan 40-70% di Lampiran I (sebaran lama 40-90% hanya untuk pembaca tanpa data faktur)"),
    "d_pay": (0.0, "poin", "geser payable Sn semua level bersama (tornado)"),
    "d_pay_L1": (0.0, "poin", "geser payable Sn L1 saja (Monte Carlo, acak bebas per level)"),
    "d_pay_L2": (0.0, "poin", "geser payable Sn L2 saja (Monte Carlo, acak bebas per level)"),
    "d_pay_L3": (0.0, "poin", "geser payable Sn L3 saja (Monte Carlo, acak bebas per level)"),
    "d_pay_L3v": (0.0, "poin", "geser payable Sn L3v saja (Monte Carlo, acak bebas per level)"),
    "pen_pb": (1.0, "poin payable / 1% Pb", "asumsi; potongan payable Sn crude tin L2 per 1% Pb di atas 1%, tanpa "
               "kuotasi pembeli"),
    "capex_rinci": (1, "0/1", "1 = CAPEX dari daftar alat CAPEX_RINCI + baris K3 dan sewa bangunan di OPEX (§5g); "
                    "0 = angka bulat per level"),
    "sewa_m2": (42500, "Rp/m2/bulan", "iklan sewa pabrik/gudang Cikupa-Balaraja Rp30-55 rb/m2/bulan (riset putaran4, "
                "keyakinan sedang-rendah); kawasan harus berizin untuk peleburan logam dan limbah B3"),
    "kontingensi": (0.20, "fraksi CAPEX", "asumsi tim; 15-25% lazim untuk estimasi Kelas 5. Hanya berlaku untuk CAPEX "
                    "rinci (capex_rinci = 1)"),
    "m_tungku": (1.0, "x", "pengali harga FOB tungku S2 (tornado dan skenario); listing US$50 rb belum dikonfirmasi vendor"),
    "m_capex": (1.0, "x","pengali CAPEX (Monte Carlo/tornado); estimasi kelas rendah, rentang 0,5-2"),
    "eksp_capex": (0.6, "-", "aturan six-tenths untuk CAPEX S0-S1 dan S3 terhadap skala (basis 7,5 t solder/bulan). "
                   "CAPEX tungku S2 tetap: satu tungku baru jenuh jauh di atas skala REMIND (§4b)"),
    "eksp_operator": (0.25, "-", "asumsi; jumlah operator sebanding skala^{0,25} (basis 7,5 t solder/bulan)"),
    "ramp": (1, "0/1", "1 = tahun 1 memakai masa naik produksi per level (LEVEL ramp1), 0 = penuh sejak tahun 1"),
    "m_opex": (1.0, "x", "pengali OPEX tetap (Monte Carlo/tornado)"),
    "rawat": (0.05, "fraksi CAPEX/tahun", "asumsi tim"),
    "pajak": (0.22, "fraksi", "PPh badan [@uu7]"),
    "susut_tahun": (16, "tahun", "garis lurus; harta yang tidak tercantum di lampiran peraturan masuk Kelompok 3 (16 th) "
                    "[@pmk72]; penggolongan per jenis mesin belum diverifikasi, jadi Kelompok 2 (8 th) diuji di tornado"),
    "modal_kerja_bulan": (2.0, "bulan", "asumsi; 1 bulan Sn dalam proses dan lot jual minimum + 1 bulan termin bayar "
                          "pembeli, dinilai pada payable L0"),
    # Operasi kampanye S2 (§4b)
    "s2_kapasitas": (6.0, "t paduan/hari", "listing penjual [@alibaba]; penjual lain menawarkan unit 5-100 kg/batch "
                     "[@dming] dan 5-10 t/hari [@chmm]. Klaim penjual, bukan data operasi. Tabel model di listing yang sama "
                     "mencantumkan 100-130 kg/jam (2,4-3,1 t/hari): pada 2,4 t/hari satu kampanye butuh ~18 jam "
                     "distilasi (dua shift) dan utilisasi 7,4%; NPV base tetap karena kru S2 terpisah, skenario kru "
                     "bersama turun ~US$0,01 juta"),
    "s2_daya_kw": (100, "kW", "spesifikasi penjual unit Pb-Sn 5-10 t/hari [@chmm]"),
    "s2_jam_shift": (8, "jam", "distilasi per kampanye dibatasi satu shift agar dua operator hadir penuh (PP 35/2021 [@pp35]); "
                     "pemanasan 6 jam berjalan otomatis sebelumnya"),
    "s2_jam_panas": (6, "jam", "asumsi; pemanasan dari dingin ke suhu operasi pada daya penuh (rentang 4-10 jam)"),
    "s2_alpha": (0.13, "-", "koefisien penguapan efektif terlumpuk (permukaan + difusi cair + lapisan uap), diturunkan "
                 "dari koefisien perpindahan massa Pb terukur 2,7e-6 sampai 1,9e-5 m/s pada 1.200-1.400 K, 10 Pa "
                 "(Zhao dkk., Vacuum 141 (2017) 10-14, hanya abstrak); rentang 0,05-0,30 (riset putaran4)"),
    "s2_luas": (9.0, "m2", "turunan, bukan data vendor: ~1,5 m2 per t/hari untuk tungku multi-tray (0,65-3,9) x "
                "6 t/hari; luas sebenarnya dimintakan ke vendor (riset putaran4)"),
    "s2_kru_bersama": (0, "0/1","skenario: 1 = S2 dijalankan operator L1 dengan lembur, tanpa 2 operator tetap"),
    "jam_kerja_bulan": (173, "jam", "upah sejam = 1/173 upah sebulan, PP 35/2021 Pasal 32 [@pp35]"),
    "faktor_lembur": (2.0, "x", "jam lembur ke-1 1,5x, berikutnya 2x, PP 35/2021 Pasal 31 [@pp35]"),
}

# Parameter per level produk. Semua asumsi tim kecuali disebut lain.
# pay_sn/pay_pb = fraksi LME yang dibayar pembeli; capex US$ kumulatif;
# lab/k3/b3 US$/tahun; var US$/t umpan (reagen, disposal B3) TANPA listrik: listrik dihitung dari energi().
# var = 60/120/200 lama dikurangi biaya listrik pada parameter energi lama (8/31/35 US$/t).
# capex = kumulatif pada 7,5 t solder/bulan = capex_s01 + capex_s2 + capex_s3 (US$ 120/200/300 rb).
# ramp1 = porsi ΔEBITDA setahun penuh yang tercapai di tahun 1, dari peta jalan Lampiran L: L1 beroperasi bulan
# ke-6 (0,5); jalur L2/L3 di tahun 1 hanya punya L1 bulan 6-12, setara ~37%/~38% ΔEBITDA L2/L3 (dibulatkan 0,35/0,25
# agar konservatif). Tungku S2 baru beroperasi bulan ke-15, jadi tahun 2 L2 sedikit di bawah penuh (tidak dimodelkan).
LEVEL = {
    "L1": dict(produk="Paduan Sn-Pb bersih (S0-S1)", pay_sn=0.85, pay_pb=0.60, capex=120e3,
               capex_s01=120e3, capex_s2=0.0, capex_s3=0.0, ramp1=0.5,
               operator=4, supervisor=1, lab=18e3, k3=6e3, b3=9e3, var=52),
    "L2": dict(produk="Crude tin ~99% + kondensat Pb (S0-S2)", pay_sn=0.93, pay_pb=0.70, capex=320e3,
               capex_s01=120e3, capex_s2=200e3, capex_s3=0.0, ramp1=0.35,
               operator=7, supervisor=1, lab=24e3, k3=6e3, b3=9e3, var=89),
    "L3": dict(produk="Katode Sn >=99,9% (S0-S3)", pay_sn=0.98, pay_pb=0.70, capex=620e3,
               capex_s01=120e3, capex_s2=200e3, capex_s3=300e3, ramp1=0.25,
               operator=10, supervisor=2, lab=30e3, k3=9e3, b3=12e3, var=165),
    # L3v: sulfur pada crude tin + lintasan kedua di tungku S2 yang sama (utilisasi ~3%). capex_s3 = pompa vakum
    # tambahan untuk 0,5 Pa + kettle sulfur (asumsi tim). Payable 98% hanya bila Sb/Bi/As umpan di bawah batas §7b.
    "L3v": dict(produk="Sn >=99,85% lewat distilasi vakum dua lintasan (S0-S2 + VD2)", pay_sn=0.98, pay_pb=0.70,
                capex=370e3, capex_s01=120e3, capex_s2=200e3, capex_s3=50e3, ramp1=0.25,
                operator=8, supervisor=1, lab=30e3, k3=6e3, b3=9e3, var=95),
}
# Daftar alat (§5g), basis 7,5 t solder/bulan: (blok, alat, harga dasar US$, pengali terpasang, sumber/status).
# Terpasang = FOB x landed (freight, asuransi, bea masuk ~5% belum terverifikasi; PPN impor dikreditkan) x faktor
# instalasi tanpa bangunan (bangunan disewa, OPEX). Baris K3 sudah harga terpasang (pengali 1). Semua dari
# audit/putaran4/riset_capex_opex.md; estimasi AACE Kelas 5 (-50%/+100%), sama dengan rentang m_capex.
CAPEX_RINCI = (
    ("S01", "Kettle besi tuang ~3 t + pemanas, berisolasi", 15e3, 2.8,
     "listing kettle Pb India US$5-15 rb (keyakinan rendah); 1,12 x 2,5"),
    ("S01", "Pengaduk kettle", 6e3, 2.8, "asumsi (harga tidak ditemukan); 1,12 x 2,5"),
    ("S01", "Pompa ingot dan cetakan", 4e3, 2.8, "asumsi (harga tidak ditemukan); 1,12 x 2,5"),
    ("S01", "Katrol kettle, kompresor, alat sweating skim", 10e3, 1.0, "asumsi"),
    ("S01", "Komisioning dan pelatihan operator kettle", 5e3, 1.0, "asumsi"),
    ("S2", "Tungku distilasi vakum Pb-Sn 6 t/hari, 100 kW", 50e3, 3.3,
     "[@alibaba]; listing 5-10 t/hari lain US$40 rb; 1,10 x 3,0"),
    ("S2", "Pompa Roots untuk <=1,2 Pa (tungku listing dispesifikasikan 10-30 Pa)", 20e3, 1.65,
     "asumsi dari paket vendor US$23,6-63,7 rb, diskon pemasok Tiongkok; 1,10 x 1,5"),
    ("S2", "Sirkuit air pendingin, UPS kontrol dan pendingin, interlock pintu", 12e3, 1.0, "asumsi"),
    ("S2", "Uji terima di pabrik vendor, komisioning, pelatihan", 15e3, 1.0, "asumsi; 2 teknisi vendor ~3 minggu"),
    ("S2", "Suku cadang awal (krusibel, elemen pemanas, seal, oli pompa)", 5e3, 1.1, "asumsi, 10% harga alat"),
    ("S2", "Tambah daya listrik dan panel ~150 kVA", 10e3, 1.0, "asumsi; perlu penawaran PLN"),
    ("S3v", "Pompa tambahan dari 1,2 ke 0,5 Pa", 12e3, 1.65,
     "vendor AS US$23,6-63,7 rb per paket, diskon pemasok Tiongkok 40-60% (asumsi); tambahan pada tungku S2, 1,10 x 1,5"),
    ("S3v", "Kettle sulfur crude tin", 12e3, 1.65, "listing kettle India; 1,10 x 1,5"),
    ("S3v", "Perpipaan vakum, cold trap", 5e3, 1.65, "asumsi"),
    ("S3", "10 sel elektrorefining FRP", 30e3, 3.3, "listing US$3 rb/set (keyakinan rendah); 1,10 x 3,0 (tank house tahan asam)"),
    ("S3", "Rectifier 3.000 A (arus perlu ~2,2 kA)", 7e3, 3.3, "daftar harga vendor US$6,4 rb"),
    ("S3", "Pengecoran anode, sirkulasi dan filter elektrolit, busbar, rangka", 23e3, 3.3, "asumsi"),
    ("S3", "Komisioning sel dan pelatihan", 10e3, 1.0, "asumsi"),
    ("K3", "LEV + baghouse kettle S0-S1, ~5.000 cfm", 70e3, 1.0,
     "US$21-36/cfm terpasang (vendor AS), fabrikasi lokal ~50% (asumsi); hood 3.660 cfm (contoh OSHA)"),
    ("K3", "Ruang ganti dan cuci (higiene Pb)", 20e3, 1.0, "asumsi"),
    ("K3", "Scrubber alkali SO2, HCl, NH3 untuk drossing", 25e3, 1.0, "vendor AS US$24 rb per 4.500 cfm, tanpa instalasi"),
    ("K3", "Detektor gas gudang residu, eyewash, safety shower", 5e3, 1.0, "asumsi"),
    ("K3", "XRF genggam untuk sortir lot dan cek produk", 30e3, 1.0, "Niton/Evident US$25-46 rb"),
    ("K3S2", "Perluasan LEV/baghouse untuk tungku S2 dan pemanenan kondensat Pb", 40e3, 1.0, "asumsi, ~2.000 cfm"),
    ("K3S3", "Scrubber kabut asam tank house", 25e3, 1.0, "vendor AS US$24 rb per 4.500 cfm, tanpa instalasi"),
)
BLOK_LEVEL = {"L1": ("S01", "K3"), "L2": ("S01", "K3", "S2", "K3S2"),
              "L3": ("S01", "K3", "S2", "K3S2", "S3", "K3S3"), "L3v": ("S01", "K3", "S2", "K3S2", "S3v")}
BLOK_TETAP = ("S2", "K3S2", "S3v")      # tidak ikut six-tenths (satu tungku jenuh jauh di atas skala REMIND)
LUAS_M2 = {"L1": 400, "L2": 600, "L3": 800, "L3v": 600}   # asumsi riset putaran4 (500-800 m2), perlu layout


def capex_blok(b):
    return sum(fob * f for k, _, fob, f, _ in CAPEX_RINCI if k == b)


TAHAP = {"L1": ("S0-S1 pelelehan",), "L2": ("S0-S1 pelelehan", "S2 distilasi vakum"),
         "L3": ("S0-S1 pelelehan", "S2 distilasi vakum", "S3 elektrorefining"),
         "L3v": ("S0-S1 pelelehan", "S2 distilasi vakum", "S3v distilasi vakum kedua")}


def capex_level(p, lv, s):
    """CAPEX kumulatif pada skala s (t solder/bulan). S0-S1 dan S3 mengikuti six-tenths, tungku S2 tetap."""
    L, f = LEVEL[lv], (s / 7.5) ** p["eksp_capex"]
    pulih = {0: 0.0, 1: p["capex_pulih_a"], 2: p["capex_pulih_b"]}[int(p["s1_pulih_skenario"])]
    spek = p["capex_spek_l1"] if lv == "L1" and p["l1_spek"] else 0.0
    if p["capex_rinci"]:
        bl = BLOK_LEVEL[lv]
        ikut = sum(capex_blok(b) for b in bl if b not in BLOK_TETAP)
        tetap = sum(capex_blok(b) for b in bl if b in BLOK_TETAP)
        if "S2" in bl:
            tetap += (p["m_tungku"] - 1) * next(fob * f_ for _, a, fob, f_, _ in CAPEX_RINCI if a.startswith("Tungku distilasi"))
        return ((ikut + pulih + spek) * f + tetap) * (1 + p["kontingensi"]) * p["m_capex"]
    return ((L["capex_s01"] + pulih + spek) * f + L["capex_s2"] + L["capex_s3"] * f) * p["m_capex"]


def operator_level(p, lv, s):
    return LEVEL[lv]["operator"] * (s / 7.5) ** p["eksp_operator"]
SUMBER_LEVEL = ("payable Sn: asumsi tim, dari biaya pengolahan konsentrat Sn ~3-4% nilai logam (belum terverifikasi "
                "ke sumber primer). Payable Pb kondensat: 70%, di atas harga lapak soft lead 52-65% LME [@metalcharts] "
                "karena kondensat ~98% Pb lebih bersih. CAPEX per alat, kontingensi, dan sumbernya di §5g; "
                "kelas estimasi AACE Kelas 5 (-50%/+100%)")

# Komposisi V1 (PR-04 base, brief) untuk variasi umpan antar-batch
V1 = {"sn": 0.3617, "pb": 0.4587, "al": 0.1103, "cu": 0.0462, "lain": 0.0231}
EL = ("sn", "pb", "al", "cu", "lain", "zn", "ag")   # "lain" = Ca+Ni+Fe; Zn dipisah dari x_lain (f_zn_lain)
SN_PER_CU = 5 * 118.71 / (6 * 63.546)   # kg Sn per kg Cu dalam Cu_{6}Sn_{5} = 1,557
PB_PER_PBSO4 = 303.26 / 207.2            # kg PbSO4 per kg Pb
LME_SPEC = {"sn_min": 99.85, "pb_maks": 0.050, "cu_maks": 0.050, "sb_maks": 0.050}


def base():
    return {k: v[0] for k, v in ASUMSI.items()}


def anuitas(r, n):
    return (1 - (1 + r) ** -n) / r


# ---------------------------------------------------------------------------
# 2. NERACA MASSA (kg per bulan, logam saja; reagen NaOH/S/O tidak dihitung)
# ---------------------------------------------------------------------------
def neraca(p, solder_t_bulan):
    kg = solder_t_bulan * 1000 * (1 - p["x_nonlogam"])   # logam saja; non-logam langsung ke skim S0
    w = p["w_v1"]
    x = {e: (1 - w) * p["x_" + e] + w * V1.get(e, p["x_" + e]) for e in EL if e != "zn"}
    x["zn"] = x["lain"] * p["f_zn_lain"]
    x["lain"] -= x["zn"]
    tot = sum(x.values())  # brief berjumlah 100,01% (+ Ag skenario); dinormalisasi
    umpan = {e: kg * x[e] / tot for e in EL}

    # Ag larut di lelehan Sn: ikut logam (skim, oksida dross), tidak menguap di S2, ke slime di S3.
    # Zn: sebagian sudah teroksidasi/padat dan keluar ke skim (sama dengan "lain"); sisanya larut di lelehan.
    lolos = p["s0_snpb_ke_skim"] * (1 - p["s0_sweating"])
    skim = {"sn": umpan["sn"] * lolos, "pb": umpan["pb"] * lolos, "al": umpan["al"] * p["s0_al_keluar"],
            "cu": umpan["cu"] * p["s0_cu_keluar"], "lain": umpan["lain"] * p["s0_lain_keluar"],
            "zn": umpan["zn"] * p["s0_lain_keluar"], "ag": umpan["ag"] * lolos}
    s0 = {e: umpan[e] - skim[e] for e in EL}

    # S1: semua sisa Al, Cu, lain keluar ke dross. Sn terkunci di Cu_{6}Sn_{5} (intermetalik, tidak pulih lewat
    # pressing/sweating) + logam terjebak di dross oksida (sebagian dipulihkan, s1_dross_pulih).
    # Cu sisa = kelarutan Cu di lelehan pada suhu drossing (CALPHAD); hanya sisanya yang jadi dross.
    # Lelehan terbawa padatan dross (sebanding massa padatan) ikut hilang kecuali bagian yang dipulihkan.
    sk = int(p["s1_pulih_skenario"])
    pulih_ter, pulih_oks = {0: (p["s1_dross_pulih"],) * 2, 1: (p["s1_pulih_a"],) * 2,
                            2: (p["s1_pulih_b"], p["s1_dross_pulih"])}[sk]
    hilang, hilang_oks = 1 - pulih_ter, 1 - pulih_oks
    oks = {e: s0[e] * p["s1_oksida"] * hilang_oks for e in ("sn", "pb", "ag")}
    w = p["s1_cu_sisa"]
    cu_d = max(0.0, s0["cu"] - w / (1 - w) * (s0["sn"] + s0["pb"]))
    sn_imc = cu_d * p["s1_cu_ke_cu6sn5"] * SN_PER_CU + s0["lain"] * p["s1_sn_per_lain"]
    padat = cu_d + sn_imc + s0["al"] + s0["lain"]
    lelehan = s0["sn"] + s0["pb"] + s0["ag"] + s0["zn"]
    ter = {e: padat * p["s1_terbawa"] * hilang * s0[e] / lelehan for e in ("sn", "pb", "ag", "zn")}
    dross = {"sn": min(s0["sn"], sn_imc + oks["sn"] + ter["sn"]), "pb": oks["pb"] + ter["pb"],
             "al": s0["al"], "lain": s0["lain"], "zn": ter["zn"], "ag": oks["ag"] + ter["ag"]}
    # Cu di dross = Cu_{6}Sn_{5}/Cu2S + Cu terlarut di lelehan yang terbawa; paduan menyimpan Cu sebesar kelarutannya.
    dross["cu"] = s0["cu"] - w / (1 - w) * (s0["sn"] - dross["sn"] + s0["pb"] - dross["pb"]) if cu_d else 0.0
    paduan = {e: s0[e] - dross[e] for e in EL}
    produk_l1, dross_l1 = murni_l1(p, paduan)

    # S2: Pb menguap ke kondensat berkadar Sn tertentu; sisanya crude tin dengan Pb = target.
    # Diselesaikan tertutup: Sn_k = w_k/(1-w_k) * Pb_k, Pb_crude = w_c/(1-w_c) * Sn_crude.
    _, wc, wk = s2_kondisi(p)
    rk, rc = wk / (1 - wk), wc / (1 - wc)
    pb_k = (paduan["pb"] - rc * paduan["sn"]) / (1 - rc * rk)
    kondensat = dict.fromkeys(EL, 0.0) | {"sn": rk * pb_k, "pb": pb_k, "zn": paduan["zn"]}  # Zn jauh lebih volatil
    crude = {e: paduan[e] - kondensat[e] for e in EL}
    produk_v, dross_v, kond_v = murni_l3v(p, crude, rk)

    # S3: Pb ke slime PbSO4, Ag ke slime; Sn yang tidak ke katoda masuk slime + bleed elektrolit
    katoda = dict.fromkeys(EL, 0.0) | {"sn": crude["sn"] * p["s3_sn_ke_katoda"]}
    slime = {e: crude[e] - katoda[e] for e in EL}

    return {"umpan": umpan, "skim_S0": skim, "dross_S1": dross, "paduan_S1": paduan,
            "dross_L1": dross_l1, "paduan_L1": produk_l1,
            "kondensat_S2": kondensat, "crude_S2": crude, "katoda_S3": katoda, "slime_S3": slime,
            "dross_L3v": dross_v, "kondensat_L3v": kond_v, "produk_L3v": produk_v}


def murni_l3v(p, crude, rk):
    """Cabang L3v: crude tin -> sulfur (Cu ke Cu2S) -> lintasan kedua distilasi vakum (VD2).

    Overhead VD2 (Sn vd2_sn_overhead + Pb) didaur ke umpan S2; pada keadaan tunak Sn-nya kembali ke crude, Pb-nya
    keluar sebagai kondensat dengan Sn sebesar rk per kg Pb. Ag tidak menguap: tinggal di produk (tidak dibayar).
    Mengembalikan (produk, dross sulfur, kondensat tambahan).
    """
    dross, kond = dict.fromkeys(EL, 0.0), dict.fromkeys(EL, 0.0)
    m = sum(crude.values())
    for _ in range(20):                 # batas berlaku pada massa produk
        dross["cu"] = max(0.0, crude["cu"] - p["cu_spek_l3v"] * m)
        logam = dross["cu"] * p["logam_per_cu_s"]
        for e in ("sn", "pb"):
            dross[e] = logam * crude[e] / (crude["sn"] + crude["pb"])
        kond["pb"] = max(0.0, crude["pb"] - dross["pb"] - p["vd2_pb_produk"] * m)
        kond["sn"] = rk * kond["pb"]
        m = sum(crude.values()) - sum(dross.values()) - sum(kond.values())
    return {e: crude[e] - dross[e] - kond[e] for e in EL}, dross, kond


def murni_l1(p, paduan):
    """Cabang L1: paduan S1 -> spesifikasi solder. Zn dibuang lewat drossing oksidatif (Zn teroksidasi sebelum Sn,
    model/output_rm1.md §1), Cu sisa lewat sulfur (Cu2S). Dross membawa logam Sn-Pb sebanding komposisi lelehan.
    Mengembalikan (produk L1, dross L1). l1_spek = 0: produk = paduan S1, dross kosong.
    """
    dross = dict.fromkeys(EL, 0.0)
    if not p["l1_spek"]:
        return dict(paduan), dross
    m = sum(paduan.values())
    snpb = paduan["sn"] + paduan["pb"]
    for _ in range(20):                 # batas spesifikasi berlaku pada massa produk
        dross["zn"] = max(0.0, paduan["zn"] - p["zn_spek_l1"] * m)
        dross["cu"] = max(0.0, paduan["cu"] - p["cu_spek_l1"] * m)
        logam = dross["zn"] * p["logam_per_zn"] + dross["cu"] * p["logam_per_cu_s"]
        for e in ("sn", "pb"):
            dross[e] = logam * paduan[e] / snpb
        m = sum(paduan.values()) - sum(dross.values())
    return {e: paduan[e] - dross[e] for e in EL}, dross


def pb_tambah_l1(p, nb):
    """kg Pb/bulan yang ditambahkan agar paduan L1 turun ke l1_sn_target (S-Pb55Sn45). 0 bila tidak perlu."""
    d, t = nb["paduan_L1"], p["l1_sn_target"]
    return max(0.0, d["sn"] / t - sum(d.values())) if t and p["l1_spek"] else 0.0


def reagen_l1(p, nb):
    """(US$/tahun reagen + biaya bersih Pb penyesuai kadar, kg SO2/tahun) cabang L1."""
    d = nb["dross_L1"]
    s_kg = d["cu"] * p["s_per_cu"] * 12
    biaya = s_kg * p["harga_s"] / 1000 + d["zn"] * 12 * p["nh4cl_per_zn"] * p["harga_nh4cl"] / 1000
    biaya += pb_tambah_l1(p, nb) * 12 / 1000 * p["harga_pb"] * (1 - LEVEL["L1"]["pay_pb"])
    return biaya, s_kg * p["s_ke_so2"] * 2.0


DROSS_CABANG = {"L1": "dross_L1", "L3v": "dross_L3v"}


def reagen_l3v(p, nb):
    """(US$/tahun sulfur, kg SO2/tahun) cabang L3v."""
    s_kg = nb["dross_L3v"]["cu"] * p["s_per_cu"] * 12
    return s_kg * p["harga_s"] / 1000, s_kg * p["s_ke_so2"] * 2.0


def recovery(nb):
    """Recovery Sn dan Pb ke produk jual tiap level."""
    sn0, pb0 = nb["umpan"]["sn"], nb["umpan"]["pb"]
    return {"L1": (nb["paduan_L1"]["sn"] / sn0, nb["paduan_L1"]["pb"] / pb0),
            "L2": (nb["crude_S2"]["sn"] / sn0, nb["kondensat_S2"]["pb"] / pb0),
            "L3": (nb["katoda_S3"]["sn"] / sn0, nb["kondensat_S2"]["pb"] / pb0),
            "L3v": (nb["produk_L3v"]["sn"] / sn0, (nb["kondensat_S2"]["pb"] + nb["kondensat_L3v"]["pb"]) / pb0)}


# ---------------------------------------------------------------------------
# 3. ENERGI & EMISI (per tahun)
# ---------------------------------------------------------------------------
# cp padat, cp cair (kJ/kg.K), panas lebur (kJ/kg), T lebur (K). Sn, Pb dari cp molar 27/29,5 dan 26,8/29 J/mol.K
# dan dH_fus 7,1 dan 4,77 kJ/mol (CRC); Al, Cu, lain tetap padat di bawah 650 K.
TERMO = {"sn": (0.227, 0.249, 59.8, 505.1), "pb": (0.129, 0.140, 23.0, 600.6), "al": (0.90, 0.90, 0.0, 933.5),
         "cu": (0.385, 0.385, 0.0, 1357.8), "lain": (0.5, 0.5, 0.0, float("inf")),
         "zn": (0.39, 0.39, 0.0, float("inf")),   # larut di lelehan; panas lebur tidak dihitung
         "ag": (0.235, 0.235, 0.0, 1234.9)}
AH_PER_KG_SN = 2 * 96485 / 0.11871 / 3600   # Sn2+ + 2e -> Sn: 451,6 Ah/kg


def panas(e, t1, t2):
    """kJ/kg untuk memanaskan unsur e dari t1 ke t2 (K), termasuk peleburan bila T lebur dilewati."""
    cs, cl, hf, tm = TERMO[e]
    if t1 >= tm:
        return cl * (t2 - t1)
    if t2 <= tm:
        return cs * (t2 - t1)
    return cs * (tm - t1) + hf + cl * (t2 - tm)


T_REF_KONDENSAT = 1398.15   # K, titik ukur s2_sn_kondensat (1.100-1.150 C) [@cn827]


def _rasio_uap(T):
    return mivm.p_sat("sn", T) / mivm.p_sat("pb", T)


@functools.lru_cache(maxsize=4096)
def _s2(pb_target, p_pa, dt, t_maks, sn_ref, kopel):
    t = mivm.t_untuk_target(pb_target, p_pa) + dt
    if not kopel:
        return t, pb_target, sn_ref
    pb = pb_target
    if t > t_maks:                       # tungku tidak sanggup: Pb crude = kesetimbangan pada suhu maksimum
        t = t_maks
        pb = max(pb_target, mivm.w_residu(t - dt, p_pa))
    sn_k = min(0.5, sn_ref * max(1.0, _rasio_uap(t) / _rasio_uap(T_REF_KONDENSAT)))
    return t, pb, sn_k


def s2_kondisi(p):
    """(suhu operasi K, Pb di crude tin, Sn di kondensat) pada tekanan s2_p.

    Suhu = kesetimbangan MIVM untuk target Pb + ΔT industri, dibatasi suhu maksimum tungku. Sn di kondensat:
    data industri sebagai batas bawah (percikan), naik sebanding rasio tekanan uap Sn/Pb di atas suhu titik ukurnya.
    """
    return _s2(p["s2_pb_di_crude"], p["s2_p"], p["s2_dt_industri"], p["s2_t_maks"], p["s2_sn_kondensat"],
               int(p["s2_kopel"]))


def t_operasi(p):
    """Suhu operasi S2 realistis (K) = batas kesetimbangan MIVM + koreksi empiris, dibatasi suhu tungku."""
    return s2_kondisi(p)[0]


def energi(p, nb, teori=False):
    """kWh/tahun per tahap = kebutuhan teoretis / efisiensi. teori=True: tanpa efisiensi.

    S0-S1: umpan 298 K -> t_leleh. S2: paduan t_leleh -> suhu operasi MIVM + penguapan kondensat.
    S3: muatan listrik Sn2+ x tegangan sel. Pelelehan ulang anoda S3 tidak dihitung (crude dicetak panas).
    """
    kj = lambda d, t1, t2: sum(d[e] * panas(e, t1, t2) for e in EL) * 12 / 3600
    t_op = t_operasi(p)
    k = nb["kondensat_S2"]
    uap = (k["sn"] / mivm.M_SN * mivm.dh_uap("sn", t_op) + k["pb"] / mivm.M_PB * mivm.dh_uap("pb", t_op)) * 1000
    eta = (1, 1, 1, 1) if teori else (p["eta_kettle"], p["eta_vdf"], p["ce_er"] * p["eta_rect"], 1)
    v = p["v_sel"]
    return {"S0-S1 pelelehan": kj(nb["umpan"], 298.15, p["t_leleh"]) / eta[0],
            "S2 distilasi vakum": (kj(nb["paduan_S1"], p["t_leleh"], t_op) + uap * 12 / 3600) / eta[1],
            "S3 elektrorefining": nb["katoda_S3"]["sn"] * 12 * AH_PER_KG_SN * v / 1000 / eta[2],
            "S3v distilasi vakum kedua": energi_vd2(p, nb, t_op) / eta[1]}


def energi_vd2(p, nb, t_op):
    """kWh/tahun teoretis L3v: panaskan crude t_leleh -> vd2_t, uapkan overhead (Sn daur + Pb), lalu overhead daur
    dipanaskan lagi di S2 dan Pb-nya diuapkan lagi. Start-up tidak ditambah: VD2 jalan di kampanye S2 yang sama."""
    c, k = nb["crude_S2"], nb["kondensat_L3v"]
    sn_oh = c["sn"] * p["vd2_sn_overhead"]
    uap = lambda sn, pb, T: (sn / mivm.M_SN * mivm.dh_uap("sn", T) + pb / mivm.M_PB * mivm.dh_uap("pb", T)) * 1000
    panas_c = sum(c[e] * panas(e, p["t_leleh"], p["vd2_t"]) for e in EL)
    daur = sn_oh * panas("sn", p["t_leleh"], t_op) + k["pb"] * panas("pb", p["t_leleh"], t_op)
    return (panas_c + uap(sn_oh, k["pb"], p["vd2_t"]) + daur + uap(0.0, k["pb"], t_op)) * 12 / 3600


R_GAS = 8.314


def fluks_pb(w_pb, T, alpha=1.0):
    """Fluks penguapan Pb (kg/m2.s) dari lelehan Pb-Sn ke vakum, Hertz-Knudsen-Langmuir:
    J = alpha * gamma_Pb * x_Pb * p*_Pb * sqrt(M / (2 pi R T)). alpha = 1 adalah batas atas (laju Langmuir)."""
    x = mivm.x_dari_w(w_pb)
    return (alpha * mivm.gamma(x, T)[0] * x * mivm.p_sat("pb", T)
            * math.sqrt(mivm.M_PB / 1000 / (2 * math.pi * R_GAS * T)))


def jam_distilasi(m_sn, w0, w1, T, alpha=1.0, luas=1.0, n=400):
    """Jam untuk menurunkan Pb lelehan batch dari w0 ke w1 (fraksi massa) pada luas evaporasi `luas` m2.
    Sn dianggap tidak menguap (beta_Pb ~1e4); integrasi dm_Pb / (luas * J) pada grid log Pb."""
    m0, m1 = m_sn * w0 / (1 - w0), m_sn * w1 / (1 - w1)
    lg0, lg1 = math.log(m0), math.log(m1)
    t = 0.0
    for i in range(n):
        a, b = math.exp(lg0 + (lg1 - lg0) * i / n), math.exp(lg0 + (lg1 - lg0) * (i + 1) / n)
        m = math.sqrt(a * b)
        t += (a - b) / (luas * fluks_pb(m / (m + m_sn), T, alpha))
    return t / 3600


def emisi(p, nb, lv):
    """Listrik dan emisi proses tambahan terhadap L0, intensitas per t Sn jual, dan logam ke produk jual.

    Tidak ada klaim emisi Sn primer terhindar: pada L0 solder kasar juga didaur ulang oleh pembelinya.
    """
    en = energi(p, nb)
    kwh = sum(en[k] for k in TAHAP[lv]) + (kampanye(p, nb)["kwh_mulai"] if lv != "L1" else 0)
    rec_sn, rec_pb = recovery(nb)[lv]
    sn_t = nb["umpan"]["sn"] * 12 / 1000 * rec_sn
    proses = kwh / 1000 * p["ef_grid"]
    u = nb["umpan"]
    logam = (u["sn"] * rec_sn + u["pb"] * rec_pb) / (u["sn"] + u["pb"])
    return {"kwh": kwh, "proses_tco2": proses, "kwh_per_t_sn": kwh / sn_t, "tco2_per_t_sn": proses / sn_t,
            "logam_jual": logam}


# ---------------------------------------------------------------------------
# 4. TEKNO-EKONOMI (inkremental terhadap L0 = jual solder kasar)
# ---------------------------------------------------------------------------
def kampanye(p, nb, n=None, lv=None):
    """Jadwal S2: tungku 6 t/hari dipanaskan dari dingin n kali per bulan untuk ~0,2 t paduan/hari.

    n optimum meminimalkan biaya start-up (listrik pemanasan + lembur bila kru bersama) + biaya modal stok
    paduan yang menunggu kampanye (rumus EOQ: n = sqrt(wacc * nilai_bulan / (24 c))). Mengembalikan per tahun.
    lv = "L3v": lintasan kedua (crude + overhead daur) ikut memakai jam tungku dalam kampanye yang sama.
    """
    m = sum(nb["paduan_S1"].values()) / 1000                       # t paduan/bulan
    if lv == "L3v":
        c = nb["crude_S2"]
        m += (sum(c.values()) + c["sn"] * p["vd2_sn_overhead"] + nb["kondensat_L3v"]["pb"]) / 1000
    # Jam tungku = terbesar dari kapasitas listing dan neraca panas (energi distilasi / daya terpasang)
    en_ = energi(p, nb)
    kwh_bulan = (en_["S2 distilasi vakum"] + (en_["S3v distilasi vakum kedua"] if lv == "L3v" else 0.0)) / 12
    jam_jalan_bulan = max(m / p["s2_kapasitas"] * 24, kwh_bulan / p["s2_daya_kw"])
    lembur_jam = 2 * p["faktor_lembur"] * p["upah_operator"] / p["jam_kerja_bulan"] / p["kurs"]  # 2 operator
    kru = bool(p["s2_kru_bersama"])
    c = p["s2_daya_kw"] * p["s2_jam_panas"] * p["tarif_listrik"] / p["kurs"] + kru * p["s2_jam_panas"] * lembur_jam
    nilai_bulan = nb["umpan"]["sn"] / 1000 * p["p0"] * p["harga_sn"]  # Sn yang tertahan, dinilai pada L0
    if c <= 0:                                                      # tanpa biaya start-up: ideal kontinu
        return {"n": 0, "t_bulan": m, "jam_jalan": 0.0, "utilisasi": jam_jalan_bulan / 729.6,
                "kwh_mulai": 0.0, "stok_bulan": 0.0, "lembur": 0.0, "biaya": 0.0}
    n = n or max(1, round(math.sqrt(p["wacc"] * nilai_bulan / (24 * c))), math.ceil(jam_jalan_bulan / p["s2_jam_shift"]))
    lembur = kru * 12 * (n * p["s2_jam_panas"] + jam_jalan_bulan) * lembur_jam
    stok = 1 / (2 * n)                                              # stok rata-rata, bulan produksi
    return {"n": n, "t_bulan": m, "jam_jalan": jam_jalan_bulan / n, "utilisasi": (jam_jalan_bulan + n * p["s2_jam_panas"]) / 729.6,
            "kwh_mulai": 12 * n * p["s2_daya_kw"] * p["s2_jam_panas"], "stok_bulan": stok, "lembur": lembur,
            "biaya": 12 * n * c + p["wacc"] * stok * nilai_bulan}


def opex_tetap(p, lv, s):
    L = LEVEL[lv]
    op = operator_level(p, lv, s) - (2 if p["s2_kru_bersama"] and lv != "L1" else 0)
    gaji = ((op * p["upah_operator"] + L["supervisor"] * p["upah_supervisor"]) * p["bulan_gaji"]
            * (1 + p["bpjs"]) / p["kurs"])
    sewa = LUAS_M2[lv] * p["sewa_m2"] * 12 / p["kurs"] if p["capex_rinci"] else 0.0
    return (gaji + L["lab"] + L["k3"] + L["b3"] + sewa) * p["m_opex"] + p["rawat"] * capex_level(p, lv, s)


def spek_l3v(p, nb=None):
    """(Sb produk, total pengotor produk, lolos LME?) untuk L3v. Komposisi tidak bergantung skala."""
    nb = nb or neraca(p, 1.0)
    d = nb["produk_L3v"]
    m = sum(d.values())
    # Sb per kg logam umpan; seluruhnya ikut Sn sampai VD2, lalu vd2_sb_buang ke overhead
    sb = sum(nb["umpan"].values()) * p["x_sb"] * (1 - p["vd2_sb_buang"])
    sb /= m
    total = (m - d["sn"]) / m + sb
    return sb, total, (sb <= LME_SPEC["sb_maks"] / 100 and d["pb"] / m <= LME_SPEC["pb_maks"] / 100
                       and total <= (100 - LME_SPEC["sn_min"]) / 100)


def pay_sn_level(p, lv):
    """Payable Sn level: nilai dasar + geser bersama + geser level sendiri − potongan Pb crude tin (L2)."""
    return min(pay_sn_mentah(p, lv), 0.995)


def pay_sn_mentah(p, lv):
    """Payable Sn sebelum batas 99,5% (untuk menandai impas yang butuh payable mustahil)."""
    pot = p["pen_pb"] * max(0.0, s2_kondisi(p)[1] * 100 - 1) / 100 if lv == "L2" else 0.0
    dasar = LEVEL[lv]["pay_sn"]
    if lv == "L3v" and not spek_l3v(p)[2]:
        dasar = p["pay_l3v_offspek"]
    return dasar + p["d_pay"] + p["d_pay_" + lv] - pot


def nilai_kini(cf, r):
    return sum(c / (1 + r) ** t for t, c in enumerate(cf))


def irr(cf):
    """IRR arus kas konvensional (satu kali ganti tanda); None bila NPV(0) <= 0."""
    if nilai_kini(cf, 0) <= 0:
        return None
    lo, hi = 0.0, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if nilai_kini(cf, mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def payback(cf):
    """Payback sederhana (tahun) dari arus kas tak terdiskonto."""
    kum = cf[0]
    for t, c in enumerate(cf[1:], 1):
        if kum + c >= 0:
            return t - 1 - kum / c
        kum += c
    return None


def tea(p, lv, solder_t_bulan, rec=None):
    """rec=(rec_sn, rec_pb) mengganti recovery hasil neraca (dipakai untuk uji ulang laporan)."""
    L = LEVEL[lv]
    nb = neraca(p, solder_t_bulan)
    rec_sn, rec_pb = rec or recovery(nb)[lv]
    sn_t = nb["umpan"]["sn"] * 12 / 1000
    pb_t = nb["umpan"]["pb"] * 12 / 1000
    pay_sn = pay_sn_level(p, lv)
    pend_0 = sn_t * p["p0"] * p["harga_sn"]
    rinci = {"sn": sn_t * rec_sn * pay_sn * p["harga_sn"], "pb": pb_t * rec_pb * L["pay_pb"] * p["harga_pb"],
             # dross S1 dijual ke smelter (base) atau diserahkan ke pengelola B3 tanpa kredit (dross_b3 = 1)
             # dross L1 (ZnO, Cu2S + logam terbawa) diperlakukan sama dengan dross S1
             "dross": 0.0 if p["dross_b3"] else (nb["dross_S1"]["sn"] + nb[DROSS_CABANG[lv]]["sn"] if lv in DROSS_CABANG
                                                 else nb["dross_S1"]["sn"])
                      * 12 / 1000 * p["pay_dross_sn"] * p["harga_sn"],
             # Ag hanya terpisah (ke slime) di S3; di L1/L2 Ag ikut produk Sn tanpa dibayar
             "ag": nb["slime_S3"]["ag"] * 12 * p["pay_ag_slime"] * p["harga_ag"] if lv == "L3" else 0.0}
    pend = sum(rinci.values())
    if p["s2_henti"] and lv != "L1":       # paduan S1 dijual lewat cabang L1 selama tungku berhenti
        q1 = tea(dict(p, s2_henti=0.0), "L1", solder_t_bulan)
        pend = (1 - p["s2_henti"]) * pend + p["s2_henti"] * q1["pend"]
    capex = capex_level(p, lv, solder_t_bulan)
    kp = kampanye(p, nb, lv=lv) if lv != "L1" else kampanye(dict(p, s2_jam_panas=0, s2_kru_bersama=0), nb)
    en = energi(p, nb)
    listrik = (sum(en[k] for k in TAHAP[lv]) + kp["kwh_mulai"]) * p["tarif_listrik"] / p["kurs"]
    m_dross = sum(nb["dross_S1"].values()) + (sum(nb[DROSS_CABANG[lv]].values()) if lv in DROSS_CABANG else 0.0)
    b3 = p["dross_b3"] * m_dross * 12 * p["biaya_b3"] / p["kurs"]
    # Skenario b: reagen Na2S + pemanasan per kg dross mentah (massa dross sebelum logam dibebaskan)
    reagen = reagen_l1(p, nb)[0] if lv == "L1" else (reagen_l3v(p, nb)[0] if lv == "L3v" else 0.0)
    if int(p["s1_pulih_skenario"]) == 2:
        mentah = sum(neraca(dict(p, s1_pulih_skenario=0), solder_t_bulan)["dross_S1"].values()) * 12
        reagen += mentah * (p["na2s_per_kg"] * p["harga_na2s"] / 1000 + p["kwh_per_kg_b"] * p["tarif_listrik"] / p["kurs"])
    opex = (opex_tetap(p, lv, solder_t_bulan) + L["var"] * solder_t_bulan * 12 + listrik + kp["lembur"] + b3
            + reagen)
    dcf = pend - pend_0 - opex              # delta EBITDA, sebelum pajak
    a = anuitas(p["wacc"], p["umur"])
    # Setelah pajak: susut garis lurus; rugi fiskal inkremental mengurangi pajak grup REMIND (NPV tetap linear
    # terhadap p0). Modal kerja = Sn dalam proses dinilai pada pendapatan L0, keluar tahun 0, pulih tahun akhir.
    wc = (p["modal_kerja_bulan"] + kp["stok_bulan"]) / 12 * pend_0   # + stok paduan menunggu kampanye S2
    # Nilai buku sisa (bila masa susut > umur proyek) dibebankan di tahun akhir sebagai rugi pelepasan aset.
    umur = int(p["umur"])
    dep = [capex / p["susut_tahun"] if t <= p["susut_tahun"] else 0.0 for t in range(1, umur + 1)]
    dep[-1] += capex - sum(dep)
    # Masa naik produksi: tahun 1 hanya mencapai ramp1 dari ΔEBITDA setahun penuh (peta jalan Lampiran L).
    # Eskalasi (§5c): ΔEBITDA dan modal kerja naik (1+g)^t (arus kas nominal); susut tetap nominal historis.
    g = p["eskalasi"]
    ebitda = [dcf * (1 + g) ** t * (L["ramp1"] if p["ramp"] and t == 1 else 1.0) for t in range(1, umur + 1)]
    cf = [-capex - wc] + [e - p["pajak"] * (e - d) - wc * ((1 + g) ** t - (1 + g) ** (t - 1)) * (t < umur)
                          for t, (e, d) in enumerate(zip(ebitda, dep), 1)]
    cf[-1] += wc * (1 + g) ** (umur - 1)
    sn_jual_kg = sn_t * rec_sn * 1000
    return {"pend": pend, "pend_rinci": rinci, "pend_0": pend_0, "opex": opex, "capex": capex, "dcf": dcf, "wc": wc,
            "cf": cf, "dep": dep, "ebitda": ebitda,
            "npv": nilai_kini(cf, p["wacc"]), "npv_sebelum_pajak": -capex + dcf * a, "payback": payback(cf),
            "opex_per_kg": opex / sn_jual_kg, "biaya_level_per_kg": (opex + capex / a) / sn_jual_kg,
            "rec_sn": rec_sn}


def npv_bertahap(p, s, jeda=8, pesan=10):
    """NPV jalur L1 dahulu lalu L2, dihitung bulanan dari awal konstruksi L1. L1 beroperasi bulan 5 (3 bangun + 2 SLO);
    tungku S2 dipesan bulan `jeda` (gerbang G1) dan beroperasi `pesan` bulan kemudian. jeda = 0: paket L1+L2 dipesan bersama."""
    a, b = tea(p, "L1", s), tea(p, "L2", s)
    r, t2, N = (1 + p["wacc"]) ** (1 / 12) - 1, jeda + pesan, int(p["umur"]) * 12
    pj, w = p["pajak"], a["wc"]
    cf = [0.0] * (N + 1)
    cf[0] -= a["capex"] + w
    cf[jeda] -= b["capex"] - a["capex"]
    cf[t2] -= b["wc"] - w
    for t in range(1, N + 1):
        e = (b["dcf"] if t > t2 else a["dcf"] if t > 5 else 0.0) / 12
        d = (a["capex"] + (b["capex"] - a["capex"]) * (t > t2)) / p["susut_tahun"] / 12
        cf[t] += e - pj * (e - d)
    buku = a["capex"] * (1 - N / 12 / p["susut_tahun"]) + (b["capex"] - a["capex"]) * (1 - (N - t2) / 12 / p["susut_tahun"])
    cf[N] += b["wc"] + pj * buku
    return sum(c / (1 + r) ** t for t, c in enumerate(cf))


def ambang_p0(p, lv, s, rec=None):
    """p0 di mana NPV level = 0 (NPV linear terhadap p0)."""
    a = tea(dict(p, p0=0.0), lv, s, rec)["npv"]
    b = tea(dict(p, p0=1.0), lv, s, rec)["npv"]
    return a / (a - b)


def payable_impas(p, lv, s):
    """Payable Sn level (fraksi LME) di mana NPV = 0 (linear). Bisa >0,995 = tidak tercapai."""
    k = "d_pay_" + lv
    f = lambda d: tea(dict(p, **{k: d}), lv, s)["npv"]
    a, b = f(-0.02), f(-0.03)                # di bawah batas 99,5%, jadi linear
    return pay_sn_mentah(p, lv) - 0.02 - a / (a - b) * 0.01


AG_SAC, SNPB_UMPAN = 0.030, 0.834            # SAC305: 3,0% Ag; porsi Sn+Pb di umpan (brief)


def ag_sac(f, ag_dasar=0.0002):
    """Kadar Ag umpan bila fraksi f massa solder umpan berasal dari SAC305."""
    return ag_dasar * (1 - f) + AG_SAC * SNPB_UMPAN * f


W_EUT, W_ALFA = 0.619, 0.19                  # Sn eutektik dan Sn maksimum di Pb padat pada 183 C (diagram fase Sn-Pb)


def kristalisasi_l1(p, s, terbawa):
    """Alternatif L1e: paduan L1 (sebelum diencerkan) didinginkan ke sedikit di atas 183 C; kristal kaya Pb dipisahkan,
    cairan ~61,9% Sn diencerkan ke S-Sn60Pb40. terbawa = kg cairan per kg kristal.

    Mengembalikan (porsi Sn ke cairan, kadar Sn kristal, payable Sn60 agar pendapatan = L1 setelah CAPEX tambahan).
    Kristal dijual pada p0 (Sn) dan payable Pb L1. CAPEX tambahan US$30 rb (asumsi) + kontingensi."""
    d = neraca(p, s)["paduan_L1"]
    sn, pb = d["sn"], d["pb"]
    w = sn / (sn + pb)
    fs = (W_EUT - w) / (W_EUT - W_ALFA)
    kue = fs * (1 + terbawa)
    sn_kue = (fs * W_ALFA + fs * terbawa * W_EUT) * (sn + pb)
    sn_cair = sn - sn_kue
    L = LEVEL["L1"]
    tambahan = 30e3 * (1 + p["kontingensi"]) * (1 / anuitas(p["wacc"], p["umur"]) + p["rawat"]) / 12   # US$/bulan
    target = sn * L["pay_sn"] * p["harga_sn"] / 1000 + tambahan
    x = (target - sn_kue * p["p0"] * p["harga_sn"] / 1000) / (sn_cair * p["harga_sn"] / 1000)
    return sn_cair / sn, sn_kue / (kue * (sn + pb)), x


def selisih_pay_impas(p, s, lv_a="L1", lv_b="L2"):
    """Selisih payable Sn (poin, lv_b − lv_a) di mana NPV lv_b = NPV lv_a. NPV linear terhadap payable."""
    k = "d_pay_" + lv_b
    f = lambda d: tea(dict(p, **{k: d}), lv_b, s)["npv"] - tea(p, lv_a, s)["npv"]
    a, b = f(0.0), f(0.01)
    d = -a / (b - a) * 0.01
    if pay_sn_mentah(dict(p, **{k: d}), lv_b) > 0.995:
        return None                      # butuh payable di atas 99,5%: tidak tercapai
    return pay_sn_level(dict(p, **{k: d}), lv_b) - pay_sn_level(p, lv_a)


def _bisek(f, lo, hi, n=60):
    """Akar f pada [lo, hi]; f(lo) dan f(hi) berlawanan tanda."""
    for _ in range(n):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def ambang_payable_l1(p, s):
    """Payable Sn paduan L1 (fraksi LME) di mana NPV L1 = 0. NPV linear terhadap payable."""
    f = lambda d: tea(dict(p, d_pay_L1=d), "L1", s)["npv"]
    a, b = f(0.0), f(0.01)
    return pay_sn_mentah(p, "L1") - a / (b - a) * 0.01


def pulih_min(p, lv, s):
    """Pemulihan pemisah dross minimum agar NPV level >= 0. 0 bila layak tanpa pemulihan; None bila tidak pernah."""
    f = lambda r: tea(dict(p, s1_pulih_a=r), lv, s)["npv"]
    if f(0.0) >= 0:
        return 0.0
    if f(1.0) < 0:
        return None
    return _bisek(f, 0.0, 1.0)


def tekanan_maks(p, s, hi=100.0):
    """Tekanan S2 tertinggi (Pa) di mana NPV L2 masih >= NPV L1. None bila L2 sudah kalah pada 1 Pa; hi bila tidak pernah."""
    f = lambda lp: tea(dict(p, s2_p=10 ** lp), "L2", s)["npv"] - tea(dict(p, s2_p=10 ** lp), "L1", s)["npv"]
    if f(0.0) < 0:
        return None
    if f(math.log10(hi)) >= 0:
        return hi
    return 10 ** _bisek(f, 0.0, math.log10(hi))


def skala_min(p, lv, lo=0.3, hi=60.0):
    """Skala (t solder/bulan) terkecil di mana NPV level >= 0. None bila tidak ada di [lo, hi]."""
    f = lambda x: tea(p, lv, x)["npv"]
    if f(lo) >= 0:
        return lo
    if f(hi) < 0:
        return None
    return _bisek(f, lo, hi)


P0_GRID = (0.45, 0.50, 0.55, 0.60, 0.65)
PULIH_GRID = (0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
TEKANAN_GRID = (1.2, 5.0, 10.0, 20.0, 30.0)


def payable_l1_min(p, s, p0, pulih, b3=0):
    """Gerbang G0 gabungan: payable Sn paduan L1 minimum (Pb dibayar menurut LEVEL L1) agar NPV L1 >= 0 bila p0,
    pemulihan pemisah dross, dan status dross diketahui bersama. None bila butuh payable di atas 99,5%."""
    x = ambang_payable_l1(dict(p, p0=p0, s1_pulih_a=pulih, dross_b3=b3), s)
    return x if x <= 0.995 else None


def biaya_amdal_usd(p):
    """Biaya dokumen AMDAL (US$) dinilai pada saat konstruksi L1: dibayar ~12 bulan sebelumnya (bulan 6-18)."""
    return p["biaya_amdal"] / p["kurs"] * (1 + p["wacc"])


def payable_g0a_min(p, s, pulih):
    """Pra-gerbang G0a: payable paduan L1 minimum agar NPV L1 juga menutup biaya AMDAL yang belum dikeluarkan."""
    q = dict(p, s1_pulih_a=pulih)
    f = lambda d: tea(dict(q, d_pay_L1=d), "L1", s)["npv"] - biaya_amdal_usd(p)
    a, b = f(0.0), f(0.01)
    return pay_sn_mentah(q, "L1") - a / (b - a) * 0.01


def npv_bulan0(p, lv, s, biaya=None, jalur="amdal"):
    """NPV dilihat dari bulan 0 (keputusan memulai Fase 0), termasuk dokumen lingkungan.

    amdal: arus kas mulai bulan tunda_amdal_bulan (18), dokumen dibayar ~6 bulan sebelumnya.
    uklupl: mulai bulan tunda_uklupl_bulan (9), dokumen biaya_uklupl dibayar ~3 bulan sebelumnya."""
    tunda, b0, maju = ((p["tunda_amdal_bulan"], p["biaya_amdal"], 6) if jalur == "amdal"
                       else (p["tunda_uklupl_bulan"], p["biaya_uklupl"], 3))
    b = b0 if biaya is None else biaya
    return (tea(p, lv, s)["npv"] / (1 + p["wacc"]) ** (tunda / 12)
            - b / p["kurs"] / (1 + p["wacc"]) ** ((tunda - maju) / 12))


def selisih_l2_min(p, s, tekanan):
    """Gerbang G1 gabungan: selisih payable crude tin − paduan minimum agar NPV L2 >= NPV L1 pada tekanan tungku
    yang dijamin vendor (suhu maksimum s2_t_maks). None bila tidak tercapai."""
    return selisih_pay_impas(dict(p, s2_p=tekanan), s)


def silang_skala(p, lv_a, lv_b, lo=0.5, hi=500.0):
    """Skala (t solder/bulan) di mana NPV lv_b mulai melampaui lv_a. None bila tidak ada di [lo, hi]."""
    f = lambda s: tea(p, lv_b, s)["npv"] - tea(p, lv_a, s)["npv"]
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def ambang_ag(p, s, hi=0.05):
    """Kadar Ag umpan di mana NPV L3 = NPV L2 pada skala s. 0 bila L3 sudah unggul tanpa Ag; None bila > hi."""
    f = lambda x: tea(dict(p, x_ag=x), "L3", s)["npv"] - tea(dict(p, x_ag=x), "L2", s)["npv"]
    if f(0.0) >= 0:
        return 0.0
    if f(hi) < 0:
        return None
    lo = 0.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def harga_impas(p, s, lv_b, lv_a=None, lo=5000.0, hi=150000.0):
    """Harga Sn (US$/t) di mana NPV lv_b = NPV lv_a (lv_a None: NPV lv_b = 0). None bila tidak ada di [lo, hi]."""
    f = lambda h: tea(dict(p, harga_sn=h), lv_b, s)["npv"] - (tea(dict(p, harga_sn=h), lv_a, s)["npv"] if lv_a else 0)
    if f(lo) * f(hi) > 0:
        return None
    return _bisek(f, lo, hi)


KADAR_L3 = 99.95   # % Sn katode untuk sumbu kemurnian: target ≥99,9; EP409 99,998 (pengotor katode tidak dimodelkan)
TITIK_KEMURNIAN = (  # (label, level, geser parameter): titik produk untuk kurva NPV vs kadar Sn (§5e)
    ("L1 paduan ISO 9453", "L1", {}),
    ("L2 crude 3% Pb", "L2", {"s2_pb_di_crude": 0.03}),
    ("L2 crude 2% Pb", "L2", {"s2_pb_di_crude": 0.02}),
    ("L2 crude 1% Pb (base)", "L2", {}),
    ("L2 crude 0,6% Pb", "L2", {"s2_pb_di_crude": 0.006}),
    ("L3v Sb umpan 0,125% (base, luar spesifikasi)", "L3v", {}),
    ("L3v lolos LME (Sb umpan 0,03%)", "L3v", {"x_sb": 0.0003}),
    ("L3 elektrorefining", "L3", {}),
)


def kadar_produk(p, lv):
    """% Sn produk jual tiap level (komposisi tidak bergantung skala)."""
    nb = neraca(p, 1.0)
    d = {"L1": nb["paduan_L1"], "L2": nb["crude_S2"], "L3v": nb["produk_L3v"]}.get(lv)
    if d is None:
        return KADAR_L3
    tot = sum(d.values()) + (pb_tambah_l1(p, nb) if lv == "L1" else 0.0)
    if lv == "L2":                                       # Sb umpan seluruhnya ikut crude tin; dilacak di luar neraca
        return d["sn"] / (tot + sum(nb["umpan"].values()) * p["x_sb"]) * 100
    sb = spek_l3v(p, nb)[0] if lv == "L3v" else 0.0
    return (d["sn"] / tot - sb) * 100


def kurva_kemurnian(p, skala):
    """[(label, level, kadar Sn %, {skala: NPV})] untuk titik TITIK_KEMURNIAN, ditambah L0 (solder kasar)."""
    nb = neraca(p, 1.0)
    out = [("L0 solder kasar", "L0", nb["umpan"]["sn"] / sum(nb["umpan"].values()) * 100, dict.fromkeys(skala, 0.0))]
    for lab, lv, d in TITIK_KEMURNIAN:
        q = dict(p, **d)
        out.append((lab, lv, kadar_produk(q, lv), {sk: tea(q, lv, sk)["npv"] for sk in skala}))
    return out


def terbaik(p, s):
    npv = {lv: tea(p, lv, s)["npv"] for lv in LEVEL}
    lv = max(npv, key=npv.get)
    return (lv, npv[lv]) if npv[lv] > 0 else ("L0", 0.0)


# ---------------------------------------------------------------------------
# 5. MONTE CARLO & TORNADO
# ---------------------------------------------------------------------------
# (min, modus, maks) distribusi segitiga; semuanya asumsi tim kecuali disebut.
# (suhu C, fasa padat, fraksi massa Cu di LIQUID): model/calphad/ (pycalphad 0.12.0, NIST-solder.tdb)
CALPHAD_S1 = [(250, "Cu_{6}Sn_{5}", 0.00160), (275, "Cu_{6}Sn_{5}", 0.00250), (300, "Cu_{6}Sn_{5}", 0.00377),
              (325, "Cu_{6}Sn_{5}", 0.00554), (350, "Cu3Sn", 0.00863), (400, "Cu3Sn", 0.01501)]

SEBARAN = {
    "harga_sn": (36000, 40825, 49000),      # SMM Nov 2026 43-48 rb; proyeksi Q1 2027 40-49 rb
    "harga_pb": (1600, 1786, 2100),
    "p0": (0.40, 0.55, 0.90),               # tanpa kuotasi; batas atas di atas semua ambang kelayakan (§6)
    "w_v1": (0.0, 0.0, 1.0),                 # variasi umpan V1 vs Y2
    "d_pay_L1": (-0.30, 0.0, 0.05),          # payable L1 55-90%: mencakup harga lapak solder bersih [@rockaway]
    "d_pay_L2": (-0.15, 0.0, 0.03),          # 78-96%: ujung bawah = crude tin tetap berstatus limbah B3
    "d_pay_L3": (-0.10, 0.0, 0.015),         # 88-99,5%: pasar domestik, tanpa merek LME
    "d_pay_L3v": (-0.10, 0.0, 0.015),
    # AACE 18R-97: rentang Kelas 5 berlaku terhadap estimasi SETELAH kontingensi pada keyakinan ~50%. Modus 0,667
    # dipilih agar median segitiga (0,5; modus; 2,0) tepat 1,0 = estimasi base (yang sudah memuat kontingensi 20%).
    "m_capex": (0.5, 2 / 3, 2.0),
    "m_opex": (0.8, 1.0, 1.3),
    "s1_pulih_a": (0.4, 0.8, 0.9),           # pemisah dross: angka 80-90% dari dross oksida [@us370], belum diuji
    "capex_pulih_a": (6250, 12500, 25000),   # asumsi tim, -50%/+100%
    "s1_terbawa": (0.8, 1.5, 2.8),           # dross Cu industri: US 4.678.507, US 4.033.761
    "s1_sn_per_lain": (0.0, 1.0, 2.0),
    "s0_snpb_ke_skim": (0.03, 0.06, 0.12),
    "pay_dross_sn": (0.0, 0.11, 0.40),       # 0 = tanpa kredit; 0,11 = harga lapak; 0,40 = asumsi lama
    "s2_sn_kondensat": (0.004, 0.0073, 0.011),   # pada titik ukur 1.125 C; naik otomatis bila suhu lebih tinggi
    "s2_p": (0.5, None, 10.0),                   # log-seragam: CAPEX memuat pompa untuk 1,2 Pa; ujung atas = spesifikasi penjual [@chmm]
    "s2_dt_industri": (0, 29, 323),              # kesetimbangan .. titik Metallo .. koreksi paten CN (§3b)
    "s2_pb_di_crude": (0.006, 0.01, 0.03),       # rentang Metallo 0,6-10%, dipotong 3% (potongan pen_pb)
    "s1_cu_sisa": (0.0005, 0.0016, 0.0086),      # dengan sulfur .. CALPHAD 250 C .. drossing 350 C (§3c)
    "s3_sn_ke_katoda": (0.96, 0.975, 0.985),
    "f_zn_lain": (0.28, 0.40, 0.50),
    "x_sb": (0.0, 0.00125, 0.0020),          # modus = solder 60/40 bekas [@ferrell1976]; maks = batas ISO 9453 [@iso9453]
    "vd2_pb_produk": (0.0001, 0.0003, 0.00104),  # Metallo VD2 0,0011% .. model .. garis gelembung MIVM 1.049 C, 0,5 Pa
    "x_ag": (0.0, 0.0002, 0.0015),           # tidak diukur; 0,15% setara ~5% massa solder SAC305
    "eta_vdf": (0.17, 0.275, 0.34),          # setara ~950 (spes. CHMM) .. 600 (Jia 2013) .. 480 kWh/t (vendor)
    "v_sel": (0.25, 0.35, 0.40),             # GB50919-2013: 0,2-0,4 V
    "ce_er": (0.80, 0.85, 0.96),
    "s2_jam_panas": (4, 6, 10),              # pemanasan tungku per kampanye (asumsi)             # GB50919 80-85%; desain Mysteel 96%
    "harga_ag": (1290, 1607, 1960),          # US$40-61/oz
    "pay_ag_slime": (0.5, 0.7, 0.9),
}


def _tri(u, low, high, mode):
    """Sebaran segitiga dari satu bilangan seragam u; rumus sama dengan random.triangular (CPython)."""
    try:
        c = (mode - low) / (high - low)
    except ZeroDivisionError:
        return low
    if u > c:
        u, c, low, high = 1.0 - u, 1.0 - c, high, low
    return low + (high - low) * math.sqrt(u * c)


PAY_KORELASI = ("d_pay_L1", "d_pay_L2", "d_pay_L3", "d_pay_L3v")
_N01 = statistics.NormalDist()


HARGA_SN_SKENARIO = (  # (nama, (min, modus, maks) US$/t) untuk §9.8; data tahunan riset putaran4
    ("Jangka pendek (base, brief + SMM/proyeksi Q1 2027)", (36000, 40825, 49000)),
    ("Historis 10 tahun 2016-2025 (P10, P50, P90)", (17853, 23029, 32554)),
    ("Rezim 2021-2026 (min tahunan, median 2021-2025, maks bulanan)", (25912, 31383, 55360)),
)


def monte_carlo(s, n=10000, seed=42, tetap=None, rho=0.0, seb_ganti=None):
    """Kembalikan (ringkasan per level, peluang jadi terbaik, sampel input {k: [..]}, sampel NPV {lv: [..]}).

    tetap = {kunci: nilai} dipatok; tetap menarik satu bilangan acak per kunci agar aliran acak tidak bergeser.
    rho = korelasi (kopula Gauss) antar-geser payable PAY_KORELASI lewat satu faktor pasar bersama; faktor itu
    ditarik dari aliran acak terpisah, jadi rho = 0 memberi sampel yang sama persis dengan versi tanpa korelasi.
    seb_ganti = {kunci: (min, modus, maks)} mengganti SEBARAN (mis. harga Sn jangka panjang, §9.8).
    """
    rng, rng_c = random.Random(seed), random.Random(seed + 1)
    seb = dict(SEBARAN, **(seb_ganti or {}))
    seb = {k: ((tetap[k],) * 3 if tetap and k in tetap else v) for k, v in seb.items()}
    xs = {k: [] for k in seb}
    npv = {lv: [] for lv in LEVEL}
    best = {lv: 0 for lv in ("L0", *LEVEL)}
    akar = math.sqrt(1 - rho ** 2)
    for _ in range(n):
        p = base()
        z0 = _N01.inv_cdf(min(max(rng_c.random(), 1e-12), 1 - 1e-12)) if rho else 0.0
        for k, (a, m, b) in seb.items():
            u = rng.random()
            if rho and k in PAY_KORELASI:
                u = _N01.cdf(rho * z0 + akar * _N01.inv_cdf(min(max(u, 1e-12), 1 - 1e-12)))
            p[k] = a * (b / a) ** u if m is None else _tri(u, a, b, m)
            xs[k].append(p[k])
        hasil = {lv: tea(p, lv, s)["npv"] for lv in LEVEL}
        for lv, v in hasil.items():
            npv[lv].append(v)
        lv_best = max(hasil, key=hasil.get)
        best[lv_best if hasil[lv_best] > 0 else "L0"] += 1
    out = {}
    for lv, ys in npv.items():
        q = statistics.quantiles(ys, n=10)
        out[lv] = {"p10": q[0], "p50": statistics.median(ys), "p90": q[-1], "rata": statistics.fmean(ys),
                   "p_layak": sum(y > 0 for y in ys) / n}
    return out, {k: v / n for k, v in best.items()}, xs, npv


# Sensitivitas global & nilai informasi dari sampel Monte Carlo, estimator binning (bin berisi sama banyak).
# ponytail: bias positif kecil dari noise rata-rata bin; pakai Saltelli/regresi bila butuh presisi lebih.
def _rata_bin(x, ys, bins=20):
    idx = sorted(range(len(x)), key=x.__getitem__)
    m = len(idx) // bins
    return [[statistics.fmean(y[i] for i in idx[b * m:(b + 1) * m]) for y in ys] for b in range(bins)]


def sobol1(x, y, bins=20):
    """Indeks Sobol orde-1: Var(E[Y|X]) / Var(Y)."""
    return statistics.pvariance([b[0] for b in _rata_bin(x, [y], bins)]) / statistics.pvariance(y)


def _nilai_sekarang(ys):
    return max(0.0, *(statistics.fmean(y) for y in ys))   # pilih level terbaik rata-rata; L0 = 0


def evpi(ys):
    """Nilai harapan informasi sempurna: semua ketidakpastian terungkap sebelum memilih level."""
    return statistics.fmean(max(0.0, *v) for v in zip(*ys)) - _nilai_sekarang(ys)


def evppi(x, ys, bins=20):
    """EVPPI satu parameter: level dipilih per bin nilai parameter itu."""
    return max(0.0, statistics.fmean(max(0.0, *b) for b in _rata_bin(x, ys, bins)) - _nilai_sekarang(ys))


# Besaran yang diukur di Fase 0 (Lampiran L): kuotasi payable, uji lab pemisah dan lelehan terbawa, kuotasi dross,
# penawaran CAPEX, jaminan tekanan tungku, assay. Sisanya tetap tak pasti saat keputusan.
FASE0 = ("d_pay_L1", "d_pay_L2", "d_pay_L3", "d_pay_L3v", "s0_snpb_ke_skim", "s1_pulih_a", "s1_terbawa", "pay_dross_sn", "m_capex", "capex_pulih_a",
         "s2_p", "x_ag", "x_sb", "w_v1")
LABEL_FASE0 = {"d_pay_L1": "payable paduan", "d_pay_L2": "payable crude tin", "d_pay_L3": "payable katode", "d_pay_L3v": "payable Sn L3v",
               "s0_snpb_ke_skim": "logam terbawa skim S0", "s1_pulih_a": "pemulihan pemisah dross", "s1_terbawa": "lelehan terbawa", "pay_dross_sn": "harga dross",
               "m_capex": "CAPEX", "capex_pulih_a": "CAPEX pemisah dross", "s2_p": "tekanan tungku",
               "x_ag": "kadar Ag", "x_sb": "kadar Sb", "w_v1": "variasi umpan"}


def nilai_fase0(s, xs, npv, tetap=None):
    """Aturan gabungan: level dipilih dari NPV model dengan besaran FASE0 diketahui (lainnya base), lalu dibandingkan
    dengan membangun sekarang (level terbaik rata-rata, L0 bila semua negatif) dan dengan informasi sempurna."""
    lvs = list(LEVEL)
    dasar = dict(base(), **(tetap or {}))
    hasil, bangun, rugi, paket, rugi_paket = [], 0, 0, 0, 0
    for i in range(len(npv[lvs[0]])):
        q = dict(dasar, **{k: xs[k][i] for k in FASE0})
        est = {lv: tea(q, lv, s)["npv"] for lv in lvs}
        lv = max(est, key=est.get)
        v = npv[lv][i] if est[lv] > 0 else 0.0
        if est[lv] > 0:
            bangun += 1
            rugi += v < 0
            if est["L1"] <= 0:                     # jalur paket: L1 saja rugi, L1+L2(+L3) diajukan sekaligus
                paket += 1
                rugi_paket += v < 0
        hasil.append(v)
    ys = [npv[lv] for lv in lvs]
    sekarang, aturan = _nilai_sekarang(ys), statistics.fmean(hasil)
    return {"sekarang": sekarang, "aturan": aturan, "sempurna": sekarang + evpi(ys), "nilai": aturan - sekarang,
            "p_bangun": bangun / len(hasil), "p_rugi": rugi / bangun if bangun else 0.0,
            "p_paket": paket / len(hasil), "p_rugi_paket": rugi_paket / paket if paket else 0.0}


TORNADO = [  # (label, kunci, rendah, tinggi)
    ("Payable solder kasar saat ini p0", "p0", 0.40, 0.70),
    ("Harga Sn (US$/t)", "harga_sn", 36000, 49000),
    ("Geser payable produk (fraksi LME)", "d_pay", -0.05, 0.03),
    ("Pengali CAPEX", "m_capex", 0.5, 2.0),
    ("Pengali OPEX tetap", "m_opex", 0.8, 1.3),
    ("Pemulihan pemisah dross", "s1_pulih_a", 0.4, 0.9),
    ("CAPEX pemisah dross (US$)", "capex_pulih_a", 25000, 6250),
    ("Tekanan S2 (Pa)", "s2_p", 30.0, 1.0),
    ("Geser payable paduan L1 (fraksi LME)", "d_pay_L1", -0.30, 0.05),
    ("Lelehan terbawa dross (kg/kg padatan)", "s1_terbawa", 2.8, 0.8),
    ("Logam terbawa skim S0 (fraksi)", "s0_snpb_ke_skim", 0.15, 0.03),
    ("Harga FOB tungku S2 (pengali)", "m_tungku", 4.0, 1.0),
    ("Sn terikat Fe/Ni (kg/kg lain)", "s1_sn_per_lain", 2.0, 0.0),
    ("Kredit Sn dross Cu_{6}Sn_{5} (fraksi LME)", "pay_dross_sn", 0.0, 0.40),
    ("ΔT S2 di atas kesetimbangan MIVM (K)", "s2_dt_industri", 323, 0),
    ("Variasi umpan (0=Y2, 1=V1)", "w_v1", 1.0, 0.0),
    ("Sn di kondensat S2 (fraksi massa)", "s2_sn_kondensat", 0.011, 0.0005),
    ("Masa susut pajak (tahun)", "susut_tahun", 16, 8),
    ("Pb di crude tin S2 (fraksi massa)", "s2_pb_di_crude", 0.03, 0.005),
    ("Ag di umpan (fraksi massa)", "x_ag", 0.0, 0.0015),
    ("Sb di umpan (fraksi massa)", "x_sb", 0.0020, 0.0003),
    ("Kontingensi CAPEX", "kontingensi", 0.30, 0.10),
    ("Modal kerja (bulan)", "modal_kerja_bulan", 3, 1),
    ("WACC", "wacc", 0.20, 0.10),
    ("Efisiensi termal VDF (950 .. 480 kWh/t)", "eta_vdf", 0.17, 0.34),
    ("Tegangan sel S3 (V)", "v_sel", 0.40, 0.25),
    ("Jam pemanasan tungku per kampanye", "s2_jam_panas", 10, 4),
]


def tornado(lv, s):
    p = base()
    rows = []
    for label, k, lo, hi in TORNADO:
        a = tea(dict(p, **{k: lo}), lv, s)["npv"]
        b = tea(dict(p, **{k: hi}), lv, s)["npv"]
        rows.append((label, lo, hi, a, b))
    return sorted(rows, key=lambda r: -abs(r[4] - r[3]))


# ---------------------------------------------------------------------------
# 6. SELF-CHECK
# ---------------------------------------------------------------------------
@contextlib.contextmanager
def asumsi_lama(p):
    """Parameter laporan 'Analisis case' (sebelum pajak, tanpa modal kerja, p0 60%, payable Pb L2/L3 85%,
    energi lama) untuk cek konsistensi mesin TEA. Mengembalikan dict p; LEVEL dipulihkan setelah blok."""
    simpan = {lv: (LEVEL[lv]["pay_pb"], LEVEL[lv]["operator"]) for lv in ("L2", "L3")}
    try:
        for lv in simpan:
            LEVEL[lv].update(pay_pb=0.85, operator=LEVEL[lv]["operator"] - 1)   # sebelum operator pengganti S2
        yield dict(p, pajak=0.0, modal_kerja_bulan=0.0, x_ag=0.0, p0=0.60, bpjs=0.0, pay_dross_sn=0.0,
                   s2_jam_panas=0, s2_kru_bersama=0, ramp=0, s2_dt_industri=255, s2_p=2.0, s2_kopel=0,
                   eta_vdf=0.33, v_sel=0.30, ce_er=0.92, s1_pulih_skenario=0, eksp_capex=0.0, eksp_operator=0.0)
    finally:
        for lv, v in simpan.items():
            LEVEL[lv].update(pay_pb=v[0], operator=v[1])


def cek():
    mivm.cek()
    # Rute usulan memakai pemulihan dross skenario a; uji (a)-(m) ditulis untuk rute tanpa pemulihan (0).
    assert base()["s1_pulih_skenario"] == 1
    # (s) Cabang L1 ke spesifikasi solder: neraca L1 menutup, Zn dan Cu produk <= batas, l1_spek = 0 = paduan S1
    q = base()
    nq = neraca(q, 7.5)
    for e in EL:
        assert abs(sum(nq[k][e] for k in ("skim_S0", "dross_S1", "dross_L1", "paduan_L1")) - nq["umpan"][e]) < 1e-6, e
    m1 = sum(nq["paduan_L1"].values())
    assert nq["paduan_L1"]["zn"] / m1 <= q["zn_spek_l1"] + 1e-9 and nq["paduan_L1"]["cu"] / m1 <= q["cu_spek_l1"] + 1e-9
    assert neraca(dict(q, l1_spek=0), 7.5)["paduan_L1"] == nq["paduan_S1"]
    assert nq["kondensat_S2"]["zn"] == nq["paduan_S1"]["zn"] > 0 and nq["crude_S2"]["zn"] == 0
    # (t) Cabang L3v: neraca menutup; Pb dan Cu produk <= batas LME
    for e in EL:
        assert abs(sum(nq[k][e] for k in ("skim_S0", "dross_S1", "kondensat_S2", "dross_L3v", "kondensat_L3v",
                                            "produk_L3v")) - nq["umpan"][e]) < 1e-6, e
    mv = sum(nq["produk_L3v"].values())
    assert pay_sn_level(q, "L3v") == q["pay_l3v_offspek"] and spek_l3v(dict(q, x_sb=0.0003))[2]
    assert not spek_l3v(dict(q, x_sb=0.0003, vd2_pb_produk=0.0010))[2]
    # L1 diencerkan ke S-Pb55Sn45: kadar Sn tepat target; tanpa target = kadar paduan
    assert abs(kadar_produk(q, "L1") - 45) < 1e-6 and kadar_produk(dict(q, l1_sn_target=0), "L1") > 47
    for lv in ("L1", "L2", "L3"):
        x = payable_impas(q, lv, 7.5)
        if x <= 0.995:
            assert abs(tea(dict(q, **{"d_pay_" + lv: x - pay_sn_mentah(q, lv)}), lv, 7.5)["npv"]) < 1, lv
    assert abs(ag_sac(0.10) - 0.00268) < 5e-5
    f0, w0_, x0_ = kristalisasi_l1(q, 7.5, 0.0)      # aturan tuas tanpa cairan terbawa
    assert abs(w0_ - W_ALFA) < 1e-9 and 0.8 < f0 < 0.95 and x0_ > LEVEL["L1"]["pay_sn"]
    # Jalur bertahap: menunda S2 mengubah NPV, dan jeda 0 dekat dengan NPV L2 tahunan
    assert abs(npv_bertahap(q, 7.5, 0) - tea(q, "L2", 7.5)["npv"]) < 0.15e6
    # Tungku berhenti: NPV L2 turun monoton; L1 tidak terpengaruh
    assert tea(dict(q, s2_henti=0.2), "L2", 7.5)["npv"] < tea(dict(q, s2_henti=0.1), "L2", 7.5)["npv"] < tea(q, "L2", 7.5)["npv"]
    assert tea(dict(q, s2_henti=0.2), "L1", 7.5)["npv"] == tea(q, "L1", 7.5)["npv"]
    # Tidak ada rugi fiskal tahun 1-9 pada base; hanya penghapusan nilai buku tahun 10 yang dapat melebihi laba
    assert all(min(e - d for e, d in zip(t["ebitda"][:-1], t["dep"])) > 0 for t in (tea(q, lv, 7.5) for lv in ("L1", "L2")))
    assert nq["produk_L3v"]["pb"] / mv <= LME_SPEC["pb_maks"] / 100 and nq["produk_L3v"]["cu"] / mv <= LME_SPEC["cu_maks"] / 100
    # (u) Gelombang 2: CAPEX rinci, eskalasi, kopula payable, harga impas, kinetika S2
    c2 = capex_blok("S01") + capex_blok("K3") + capex_blok("S2") + capex_blok("K3S2") + q["capex_pulih_a"]
    assert abs(capex_level(q, "L2", 7.5) - c2 * 1.2) < 1e-6
    q0 = dict(q, l1_spek=0)
    assert abs(capex_level(q0, "L2", 30) - capex_level(q0, "L1", 30) - (capex_blok("S2") + capex_blok("K3S2")) * 1.2) < 1e-6
    assert tea(dict(q, eskalasi=0.0), "L2", 7.5)["cf"] == tea(q, "L2", 7.5)["cf"]
    assert tea(dict(q, eskalasi=0.025), "L2", 7.5)["npv"] > tea(q, "L2", 7.5)["npv"]
    assert all(random.Random(k).triangular(1, 5, 2) == _tri(random.Random(k).random(), 1, 5, 2) for k in range(5))
    _, _, x0, _ = monte_carlo(7.5, n=300, tetap={"p0": 0.55})
    _, _, x9, _ = monte_carlo(7.5, n=300, tetap={"p0": 0.55}, rho=0.9)
    assert x0["harga_sn"] == x9["harga_sn"] and statistics.correlation(x9["d_pay_L1"], x9["d_pay_L2"]) > 0.6
    assert abs(statistics.correlation(x0["d_pay_L1"], x0["d_pay_L2"])) < 0.2
    h = harga_impas(q, 7.5, "L2", "L1")
    assert abs(tea(dict(q, harga_sn=h), "L2", 7.5)["npv"] - tea(dict(q, harga_sn=h), "L1", 7.5)["npv"]) < 1
    # HKL: J(48% Pb, 1.255 K) = gamma x p* sqrt(M/2piRT) dihitung tangan ~0,11 kg/m2.s; waktu ~ 1/luas, ~ 1/alpha
    assert 0.08 < fluks_pb(0.48, 1255) < 0.20
    t1 = jam_distilasi(800, 0.5, 0.01, 1255)
    assert abs(jam_distilasi(800, 0.5, 0.01, 1255, 0.5, 2.0) - t1) < 1e-9 * t1
    assert kampanye(q, nq, lv="L3v")["jam_jalan"] > kampanye(q, nq)["jam_jalan"]
    # Uji (a)-(r) ditulis untuk struktur versi EA: tanpa cabang spesifikasi L1, CAPEX angka bulat.
    p = dict(base(), s1_pulih_skenario=0, l1_spek=0, capex_rinci=0)
    # (a) Neraca menutup per unsur untuk rute penuh S0-S3
    nb = neraca(p, 7.5)
    keluar = ("skim_S0", "dross_S1", "kondensat_S2", "katoda_S3", "slime_S3")
    for e in EL:
        assert abs(sum(nb[k][e] for k in keluar) - nb["umpan"][e]) < 1e-6, e
    # (a2) Non-logam x: neraca logam = neraca pada skala (1 - x)
    nbx, nb9 = neraca(dict(p, x_nonlogam=0.1), 7.5), neraca(p, 6.75)
    assert all(abs(nbx[k][e] - nb9[k][e]) < 1e-6 for k in nb for e in EL)
    # (b) Mesin TEA mereproduksi angka laporan "Analisis case" bila recovery laporan dipakai
    #     (laporan itu sebelum pajak dan tanpa modal kerja; listrik lama + var baru = var lama 60/120/200)
    rec_lap = {"L1": (0.92, 0.95), "L2": (0.90, 0.93), "L3": (0.885, 0.90)}
    with asumsi_lama(p) as pl:
        for lv, target in {"L1": 1.33, "L2": 1.54, "L3": 1.19}.items():
            npv = tea(pl, lv, 7.5, rec_lap[lv])["npv"] / 1e6
            assert abs(npv - target) < 0.02, (lv, npv)
        for lv, target in {"L1": 0.748, "L2": 0.771, "L3": 0.732}.items():
            x = ambang_p0(pl, lv, 7.5, rec_lap[lv])
            assert abs(x - target) < 0.003, (lv, x)
    assert LEVEL["L2"]["pay_pb"] == 0.70
    assert abs(irr([-100, 60, 60]) - 0.1307) < 1e-3 and abs(payback([-100, 60, 60]) - 1 - 40 / 60) < 1e-9
    # (d) Energi: S0-S1 teoretis ~34 kWh/t umpan; S3 = 451,6 Ah/kg x 0,35 V / 0,85 / 0,95 = 196 kWh/t
    #     (dalam rentang desain 180-220 kWh/t DC, Mysteel); S2 ~600 kWh/t paduan (uji industri 2013)
    et = energi(p, nb, teori=True)
    assert 30 < et["S0-S1 pelelehan"] / (sum(nb["umpan"].values()) * 12 / 1000) < 38
    e3 = energi(p, nb)["S3 elektrorefining"] / (nb["katoda_S3"]["sn"] * 12 / 1000)
    assert abs(e3 - 196) < 1, e3
    e2 = energi(p, nb)["S2 distilasi vakum"] / (sum(nb["paduan_S1"].values()) * 12 / 1000)
    assert 570 < e2 < 630, e2
    # (f) Kampanye S2: n hasil EOQ minimum lokal terhadap n +- 1; jam jalan x n = kebutuhan bulanan
    kp = kampanye(p, nb)
    ke = kampanye(dict(p, s2_jam_shift=1e9), nb)         # tanpa batas shift: minimum EOQ
    assert all(ke["biaya"] <= kampanye(p, nb, k)["biaya"] for k in (max(1, ke["n"] - 1), ke["n"] + 1)), ke
    assert kp["n"] >= ke["n"] and kp["jam_jalan"] <= p["s2_jam_shift"]
    # Jam distilasi memenuhi neraca panas: energi S2 per bulan <= daya x jam
    assert energi(p, nb)["S2 distilasi vakum"] / 12 <= p["s2_daya_kw"] * kp["jam_jalan"] * kp["n"] + 1e-6
    # (e) Sobol/EVPI: Y = X memberi S1 ~1; dua level identik tanpa ketidakpastian memberi EVPI 0
    xx = [i / 999 for i in range(1000)]
    assert sobol1(xx, xx) > 0.99 and abs(evpi([[1.0] * 10, [1.0] * 10])) < 1e-12
    # (c) Tanpa pemulihan dross, Cu_{6}Sn_{5} + oksida mengunci 395 kg Sn/bulan (12% Sn umpan)
    nb0 = neraca(dict(p, s1_dross_pulih=0.0, s1_cu_sisa=0.0, s1_cu_ke_cu6sn5=0.80, s1_terbawa=0.0,
                      s1_sn_per_lain=0.0), 7.5)
    assert abs(nb0["dross_S1"]["sn"] - 395) < 2, nb0["dross_S1"]["sn"]
    # (h) Skala: pada 7,5 t CAPEX dan operator = nilai LEVEL; tungku S2 tidak ikut skala
    assert all(abs(capex_level(p, lv, 7.5) - LEVEL[lv]["capex"]) < 1e-6 for lv in LEVEL)
    assert abs(capex_level(p, "L2", 30) - capex_level(p, "L1", 30) - 200e3) < 1e-6
    # (i) Potongan Pb hanya untuk L2 dan hanya di atas 1% Pb; selisih payable impas memberi NPV L1 = L2
    assert abs(pay_sn_level(dict(p, s2_pb_di_crude=0.03), "L2") - (LEVEL["L2"]["pay_sn"] - 0.02)) < 1e-9
    assert pay_sn_level(dict(p, s2_pb_di_crude=0.03), "L1") == LEVEL["L1"]["pay_sn"]
    d = selisih_pay_impas(p, 7.5)
    pi = dict(p, d_pay_L2=LEVEL["L1"]["pay_sn"] + d - LEVEL["L2"]["pay_sn"])
    assert abs(tea(pi, "L2", 7.5)["npv"] - tea(p, "L1", 7.5)["npv"]) < 1
    # (k) Skenario dross B3: kredit dross nol dan OPEX naik sebesar massa dross x tarif
    rb, rj = tea(dict(p, dross_b3=1), "L2", 7.5), tea(p, "L2", 7.5)
    biaya = sum(nb["dross_S1"].values()) * 12 * p["biaya_b3"] / p["kurs"]
    assert rb["pend_rinci"]["dross"] == 0 and abs(rb["opex"] - rj["opex"] - biaya) < 1e-6
    # (l) Skenario pemulihan dross: 0 = base tidak berubah; a menaikkan fraksi pulih lelehan + oksida;
    #     b membebaskan lelehan terbawa saja (oksida tetap pada fraksi base)
    nb_a, nb_b = neraca(dict(p, s1_pulih_skenario=1), 7.5), neraca(dict(p, s1_pulih_skenario=2), 7.5)
    assert neraca(dict(p, s1_pulih_skenario=0), 7.5) == nb
    assert nb_a["paduan_S1"]["sn"] > nb["paduan_S1"]["sn"] and nb_b["paduan_S1"]["sn"] > nb_a["paduan_S1"]["sn"]
    tanpa_ter = dict(p, s1_terbawa=0.0)
    assert neraca(dict(tanpa_ter, s1_pulih_skenario=2), 7.5) == neraca(tanpa_ter, 7.5)
    for nbx in (nb_a, nb_b):
        for e in EL:
            assert abs(sum(nbx[k][e] for k in keluar) - nbx["umpan"][e]) < 1e-6, e
    # (m) CAPEX pemulihan masuk ke semua level (S1 dipakai bersama); skenario b menambah OPEX reagen + pemanasan
    for sk, kunci in ((1, "capex_pulih_a"), (2, "capex_pulih_b")):
        assert all(abs(capex_level(dict(p, s1_pulih_skenario=sk), lv, 7.5) - LEVEL[lv]["capex"] - p[kunci]) < 1e-6
                   for lv in LEVEL)
    mentah = sum(nb["dross_S1"].values()) * 12
    ob = tea(dict(p, s1_pulih_skenario=2), "L1", 7.5)["opex"] - tea(dict(p, s1_pulih_skenario=1), "L1", 7.5)["opex"]
    biaya_b = mentah * (p["na2s_per_kg"] * p["harga_na2s"] / 1000 + p["kwh_per_kg_b"] * p["tarif_listrik"] / p["kurs"])
    rawat = p["rawat"] * (p["capex_pulih_b"] - p["capex_pulih_a"])
    assert abs(ob - biaya_b - rawat) < 1e-6, (ob, biaya_b, rawat)
    # (j) Masa naik produksi hanya menurunkan ΔEBITDA tahun 1
    r0, r1 = tea(dict(p, ramp=0), "L2", 7.5), tea(p, "L2", 7.5)
    assert r1["cf"][2:] == r0["cf"][2:] and r1["cf"][1] < r0["cf"][1]
    # (g) Cu sisa di paduan S1 = kelarutan CALPHAD (basis Sn+Pb), lalu seluruhnya ke slime S3
    pad = nb["paduan_S1"]
    assert abs(pad["cu"] / (pad["sn"] + pad["pb"] + pad["cu"]) - p["s1_cu_sisa"]) < 2e-4
    assert abs(nb["slime_S3"]["cu"] - pad["cu"]) < 1e-9 and nb["kondensat_S2"]["cu"] == 0
    # (n) Kopel S2: titik desain = Metallo 982 C, Pb 1%, Sn kondensat = nilai industri; tekanan lebih tinggi
    #     menaikkan suhu dan Sn kondensat; di atas suhu maksimum tungku Pb crude naik
    t0, pb0, sk0 = s2_kondisi(base())
    assert abs(t0 - 1255.15) < 1.5 and pb0 == base()["s2_pb_di_crude"] and sk0 == base()["s2_sn_kondensat"]
    t10, pb10, sk10 = s2_kondisi(dict(base(), s2_p=10))
    assert t10 > t0 and pb10 == pb0 and sk10 > sk0
    assert s2_kondisi(dict(base(), s2_p=30))[1] > pb0 and s2_kondisi(dict(base(), s2_p=30))[0] == base()["s2_t_maks"]
    # (o) Gerbang baru memberi NPV = 0 atau NPV L2 = L1 tepat di ambangnya
    q = base()
    for sk in (4.4, 7.5):
        x = ambang_payable_l1(q, sk)
        assert abs(tea(dict(q, d_pay_L1=x - LEVEL["L1"]["pay_sn"]), "L1", sk)["npv"]) < 1, sk
        r = pulih_min(q, "L1", sk)
        assert r is None or r == 0 or abs(tea(dict(q, s1_pulih_a=r), "L1", sk)["npv"]) < 1
    pm = tekanan_maks(q, 7.5)
    if pm and pm < 100:
        qq = dict(q, s2_p=pm)
        assert abs(tea(qq, "L2", 7.5)["npv"] - tea(qq, "L1", 7.5)["npv"]) < 1
    # (q) Gerbang gabungan: titik tabel G0/G1 memberi NPV L1 = 0 / NPV L2 = NPV L1 bila semua besaran dimasukkan
    #     bersama. Ambang satu per satu yang digabung "dan" bukan syarat cukup (alasan uji gabungan).
    for sk in (4.4, 7.5):
        for p0, r, b3 in ((0.50, 0.5, 0), (0.60, 0.8, 1), (0.55, 0.4, 0)):
            x = payable_l1_min(q, sk, p0, r, b3)
            qq = dict(q, p0=p0, s1_pulih_a=r, dross_b3=b3, d_pay_L1=x - LEVEL["L1"]["pay_sn"])
            assert abs(tea(qq, "L1", sk)["npv"]) < 1, (sk, p0, r, b3)
        x, r = ambang_payable_l1(q, sk), pulih_min(q, "L1", sk)
        if tea(q, "L1", sk)["npv"] > 3e4:     # bila base sendiri ~0, kedua ambang berimpit dengan base
            assert tea(dict(q, d_pay_L1=x - LEVEL["L1"]["pay_sn"], s1_pulih_a=r), "L1", sk)["npv"] < -1e4
    for tk in (5.0, 20.0):
        d = selisih_l2_min(q, 7.5, tk)
        if d is not None:
            qt = dict(q, s2_p=tk)
            qq = dict(qt, d_pay_L2=pay_sn_level(q, "L1") + d - pay_sn_level(qt, "L2"))
            assert abs(tea(qq, "L2", 7.5)["npv"] - tea(qq, "L1", 7.5)["npv"]) < 1, tk
    # (r) MC bersyarat: kunci yang dipatok konstan dan aliran acak kunci lain tidak bergeser
    _, _, xa, _ = monte_carlo(7.5, n=50, tetap={"p0": 0.55})
    _, _, xb, _ = monte_carlo(7.5, n=50)
    assert set(xa["p0"]) == {0.55} and xa["harga_sn"] == xb["harga_sn"]
    # (p) Impas L3 vs L2 yang butuh payable >99,5% dilaporkan tidak tercapai, bukan angka terpotong
    d23 = selisih_pay_impas(q, 7.5, "L2", "L3")
    assert d23 is None or pay_sn_level(q, "L2") + d23 <= 0.995


# ---------------------------------------------------------------------------
# 7. LAPORAN MARKDOWN
# ---------------------------------------------------------------------------
def n(x, d=0):
    """Format angka gaya Indonesia: titik ribuan, koma desimal."""
    if x is None:
        return "–"
    s = f"{x:,.{d}f}"
    return s.replace(",", "#").replace(".", ",").replace("#", ".")


def pct(x, d=1):
    return "–" if x is None else n(x * 100, d) + "%"


def tabel(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def nilai_asumsi(v):
    """Nilai asumsi dengan digit secukupnya (bilangan kecil tidak dibulatkan menjadi 0)."""
    if abs(v) >= 1000 or v == int(v):
        return n(v, 0 if v == int(v) else 2)
    return f"{v:.6f}".rstrip("0").rstrip(".").replace(".", ",")


def laporan():
    p = base()
    s = p["solder_t_bulan"]
    nb = neraca(p, s)
    rec = recovery(nb)
    L = ["# Output model Case 02 — pemurnian Sn dari solder kasar board TV\n",
         "> Dihasilkan otomatis oleh `case02_model.py`. Jangan diedit manual; ubah `ASUMSI` lalu jalankan ulang. "
         "Semua angka adalah hasil model dengan asumsi di §1, bukan data terukur. "
         "L0 = jual solder kasar apa adanya (baseline); seluruh ekonomi bersifat inkremental terhadap L0.\n"]

    L.append("## 1. Tabel asumsi (untuk Lampiran)\n")
    L.append("Kolom Parameter memakai nama variabel di kode model (`model/case02_model.py`), agar tiap angka dapat "
             "ditelusuri; nama yang sama dipakai di tabel sensitivitas Lampiran I.\n")
    L.append(tabel(["Parameter", "Nilai", "Satuan", "Sumber / status"],
                   [(k, nilai_asumsi(v[0]), v[1], v[2]) for k, v in ASUMSI.items()]))
    L.append("\n" + tabel(["Level", "Produk", "Payable Sn", "Payable Pb", "CAPEX kumulatif (US$)", "Operator",
                           "Supervisor", "Lab + K3 + B3 (US$/th)", "OPEX variabel (US$/t umpan)"],
                          [(lv, d["produk"], pct(d["pay_sn"], 0), pct(d["pay_pb"], 0), n(capex_level(p, lv, s)), d["operator"],
                            d["supervisor"], n(d["lab"] + d["k3"] + d["b3"]), n(d["var"])) for lv, d in LEVEL.items()]))
    L.append(f"\nSumber level: {SUMBER_LEVEL}.\n")

    L.append(f"## 2. Neraca massa per bulan ({n(s, 1)} t solder; logam saja, kg)\n")
    rows = []
    for k, d in nb.items():
        tot = sum(d.values())
        rows.append((k, n(tot), *[n(d[e], 1 if e == "ag" else 0) for e in EL], pct(d["sn"] / tot, 2) if tot else "–"))
    L.append(tabel(["Aliran", "Total", "Sn", "Pb", "Al", "Cu", "Ca+Ni+Fe", "Zn", "Ag (skenario)", "Kadar Sn"], rows))
    L.append("\nCabang L1 (dross_L1, paduan_L1) adalah rute alternatif dari paduan_S1, bukan aliran rute penuh: "
             "neraca L1 = skim_S0 + dross_S1 + dross_L1 + paduan_L1.")
    keluar = ("skim_S0", "dross_S1", "kondensat_S2", "katoda_S3", "slime_S3")
    L.append(f"\nPenutupan neraca rute penuh: masuk {n(sum(nb['umpan'].values()))} kg, "
             f"keluar {n(sum(sum(nb[k].values()) for k in keluar))} kg. "
             f"Slime S3: Pb sebagai PbSO4 ≈ {n(nb['slime_S3']['pb'] * PB_PER_PBSO4)} kg + Sn {n(nb['slime_S3']['sn'])} kg "
             f"(slime + bleed elektrolit). Reagen tidak masuk neraca massa (biaya sulfur dan NH4Cl cabang L1/L3v masuk OPEX, §3d). Pengotor katode tidak dimodelkan "
             f"(kadar 100% di tabel adalah nilai model, bukan ukuran); targetnya ≥99,9% Sn.\n")

    L.append("## 2b. Basis massa: fraksi non-logam di solder kasar\n")
    L.append("Brief memberi komposisi ternormalisasi. Total logam terukur naik 15% dengan flux (Sn, Pb, Al sama; "
             "`model/output_rm1.md` §2), jadi solder kasar memuat non-logam (oksida, residu flux) yang besarnya belum "
             "diukur. Tabel ini menghitung ulang bila sebagian massa 7,5 t adalah non-logam yang keluar ke skim S0; "
             "CAPEX dan OPEX variabel tetap per t solder kasar.\n")
    rows = []
    for xn in (0.0, 0.10, 0.15, 0.20):
        q = dict(p, x_nonlogam=xn)
        rows.append((pct(xn, 0), n(neraca(q, s)["umpan"]["sn"]), n(tea(q, "L1", S_REAL)["npv"] / 1e6, 2),
                     n(tea(q, "L2", s)["npv"] / 1e6, 2), terbaik(q, S_REAL)[0], terbaik(q, s)[0],
                     n(skala_min(q, "L1"), 1), n(silang_skala(q, "L1", "L2"), 1)))
    L.append(tabel(["Non-logam", "Sn umpan (kg/bulan, 7,5 t)", f"NPV L1 pada {n(S_REAL, 1)} t (US$ juta)",
                    f"NPV L2 pada {n(s, 1)} t (US$ juta)", f"Terbaik pada {n(S_REAL, 1)} t", f"Terbaik pada {n(s, 1)} t",
                    "Skala min. L1 (t solder kasar/bulan)", "Silang L1-L2 (t)"], rows))
    L.append("\nData yang memutus: total analisis sebelum normalisasi, atau kadar oksigen/LOI solder kasar (Fase 0).\n")

    L.append("## 3. Recovery dan kemurnian per tahap\n")
    sn0 = nb["umpan"]["sn"]
    crude = nb["crude_S2"]
    L.append(tabel(["Tahap", "Recovery Sn ke produk tahap itu", "Produk", "Kadar Sn produk"], [
        ("S0 liquation", pct((sn0 - nb["skim_S0"]["sn"]) / sn0), "lelehan bebas Al", "–"),
        ("S1 drossing + spesifikasi L1 (cabang)", pct(rec["L1"][0]), "paduan Sn-Pb lolos ISO 9453",
         pct(nb["paduan_L1"]["sn"] / sum(nb["paduan_L1"].values()))),
        ("S2 distilasi vakum", pct(rec["L2"][0]), "crude tin", pct(crude["sn"] / sum(crude.values()), 2)),
        ("S3 elektrorefining", pct(rec["L3"][0]), "katode Sn", "target ≥99,90 (Pb ≤0,050)"),
        ("S3v sulfur + distilasi kedua (alternatif)", pct(rec["L3v"][0]), "Sn L3v",
         pct(nb["produk_L3v"]["sn"] / sum(nb["produk_L3v"].values()), 2))]))
    nb0 = neraca(dict(p, s1_dross_pulih=0.0, s1_pulih_skenario=0), s)
    L.append(f"\nSpesifikasi LME (BS EN 610) [@lme]: Sn ≥{n(LME_SPEC['sn_min'], 2)}%, Pb ≤{n(LME_SPEC['pb_maks'], 3)}%, "
             f"Cu ≤{n(LME_SPEC['cu_maks'], 3)}%. Crude tin S2 ({pct(crude['pb'] / sum(crude.values()), 1)} Pb) "
             f"belum memenuhi; L3, dan L3v bila assay lolos, yang menargetkan spesifikasi ini.\n\n"
             f"Kehilangan Sn terbesar ada di dross S1: tanpa pemulihan dross, Cu_{6}Sn_{5}, intermetalik Fe/Ni, oksida, dan "
             f"lelehan terbawa mengunci "
             f"{n(nb0['dross_S1']['sn'])} kg Sn/bulan ({pct(nb0['dross_S1']['sn'] / sn0)} Sn umpan). "
             f"Tanpa unit pemulihan (pengepresan {pct(p['s1_dross_pulih'], 0)}) sisa "
             f"{n(neraca(dict(p, s1_pulih_skenario=0), s)['dross_S1']['sn'])} kg; dengan pemisahan solder-dross "
             f"rute usulan ({pct(p['s1_pulih_a'], 0)}) sisa {n(nb['dross_S1']['sn'])} kg.\n")

    L.append("## 3d. Spesifikasi produk dan cabang pemurnian L1\n")
    pad, pl1, cr, pv = nb["paduan_S1"], nb["paduan_L1"], nb["crude_S2"], nb["produk_L3v"]
    kad = lambda d, e: pct(d[e] / sum(d.values()), 3)
    L.append(tabel(["Unsur", "ISO 9453:2006 Sn50/Sn60/Sn63 maks. [@iso9453]", "Paduan S1 (tanpa langkah spesifikasi)",
                    "Produk L1", "LME Sn99,85 maks. [@lme]", "Crude tin S2", "Produk L3v"],
                   [("Cu", "0,08%", kad(pad, "cu"), kad(pl1, "cu"), "0,050%", kad(cr, "cu"), kad(pv, "cu")),
                    ("Zn", "0,001%", kad(pad, "zn"), kad(pl1, "zn"), "0,0010%", kad(cr, "zn"), kad(pv, "zn")),
                    ("Pb", "sisa (Sn50: Sn 49,5–50,5%)", kad(pad, "pb"), kad(pl1, "pb"), "0,050%", kad(cr, "pb"),
                     kad(pv, "pb")),
                    ("Sn", "–", kad(pad, "sn"), kad(pl1, "sn"), "≥99,85%", kad(cr, "sn"), kad(pv, "sn"))]))
    biaya_r, so2 = reagen_l1(p, nb)
    q0 = dict(p, l1_spek=0)
    L.append(f"\nPaduan S1 melanggar ISO 9453 pada Cu (CALPHAD 250 °C) dan Zn (larut, tidak ikut dross padat). Cabang "
             f"L1 membuang Zn lewat drossing klorida (Zn teroksidasi sebelum Sn, `model/output_rm1.md` §1) dan Cu lewat "
             f"sulfur ({nilai_asumsi(p['s_per_cu'])} kg S/kg Cu). Dross L1 {n(sum(nb['dross_L1'].values()))} kg/bulan "
             f"membawa {n(nb['dross_L1']['sn'])} kg Sn; reagen US${n(biaya_r)}/th; SO₂ ~{n(so2)} kg/th ke kap isap. "
             f"Paduan 47,8% Sn tidak masuk paduan mana pun di ISO 9453, padahal produk pemanfaatan limbah B3 wajib memenuhi "
             f"SNI atau standar setara (Permen LHK 6/2021 Pasal 109 [@permenlhk6]). Karena itu paduan diencerkan dengan "
             f"{n(pb_tambah_l1(p, nb))} kg Pb/bulan menjadi S-Pb55Sn45 (Sn {n(kadar_produk(p, 'L1'), 1)}%); biaya bersihnya "
             f"US${n(pb_tambah_l1(p, nb) * 12 / 1000 * p['harga_pb'] * (1 - LEVEL['L1']['pay_pb']))}/th dan sudah termasuk "
             f"di angka reagen. Pb tambahan tidak ditampilkan di neraca §2.\n")
    L.append(tabel(["Skenario", f"NPV L1 pada {n(S_REAL, 1)} t (US$ juta)", f"NPV L1 pada {n(s, 1)} t (US$ juta)",
                    f"Terbaik pada {n(S_REAL, 1)} t", "Skala min. L1 (t/bulan)"],
                   [(nama, n(tea(q, "L1", S_REAL)["npv"] / 1e6, 2), n(tea(q, "L1", s)["npv"] / 1e6, 2),
                     terbaik(q, S_REAL)[0], n(skala_min(q, "L1"), 1))
                    for nama, q in (("Dengan langkah spesifikasi (base)", p), ("Tanpa langkah spesifikasi", q0))]))
    L.append("\nPayable L1 85% hanya dapat dipertahankan bila paduan lolos batas ini; tanpa langkah spesifikasi, "
             "paduan bersaing dengan solder skrap (~53–55% nilai Sn [@rockaway]).\n")

    L.append("## 3f. Alternatif L1: kristalisasi ke solder Sn60Pb40\n")
    L.append("Paduan S1 berada di sisi kaya Pb dari eutektik (61,9% Sn, 183 °C). Pendinginan mengendapkan kristal kaya "
             "Pb (≤19% Sn) dan meninggalkan cairan ~62% Sn, yang dapat diencerkan menjadi S-Sn60Pb40. Aturan tuas, 7,5 t "
             "solder/bulan; kristal dijual pada p0; CAPEX tambahan US$30 ribu (asumsi tim).\n")
    L.append(tabel(["Cairan terbawa kristal (kg/kg)", "Porsi Sn ke cairan", "Kadar Sn kristal",
                    "Payable Sn60Pb40 agar setara L1"],
                   [(n(t_, 1), pct(a_), pct(b_), pct(c_) if c_ <= 1.2 else ">120%")
                    for t_, (a_, b_, c_) in ((t_, kristalisasi_l1(p, s, t_)) for t_ in (0.0, 0.3, 0.6, 1.0))]))
    L.append("\nOpsi ini hanya mengungguli L1 bila pembeli membayar Sn di solder jadi jauh di atas payable paduan. "
             "Harga beli solder Sn60Pb40 batangan ditanyakan bersama kuotasi paduan di Fase 0.\n")

    L.append("## 3e. Alternatif tahap akhir ke spesifikasi LME\n")
    tv = tea(p, "L3v", s)
    L.append(tabel(["Opsi", "Prinsip", "Pb produk", "Kendala", "Status di model"], [
        ("L3: elektrorefining sulfat", "Pb mengendap sebagai PbSO₄", "99,998% Sn dari anode 2,16% Pb [@ep409]",
         "CAPEX dan operator terbesar; slime PbSO₄ dan air asam", "dimodelkan; Ag ke slime (dibayar), Sb/Bi/As ~93% ke slime"),
        ("L3b: crystallizer setelah S2", "kristal kaya-Sn, cairan kaya-Pb didaur",
         "0,24% dari umpan ~1% Pb (Tabel 5 [@us022])",
         "melebihi LME 0,050%; unit tipe Yunnan dirancang untuk umpan Pb >15% dan 5–30 t/hari", "ditolak"),
        ("L3v: sulfur + distilasi vakum lintasan kedua", "Pb menguap lagi pada 1.049 °C, 0,5 Pa",
         f"0,0011% di Metallo VD2 [@us022]; model memakai {pct(p['vd2_pb_produk'], 2)}",
         "Cu harus dibuang dahulu (tidak menguap); Sb/Bi/As/Ag tinggal di produk", "dimodelkan, bersyarat assay (§7b)")]))
    L.append(f"\nL3v memakai tungku S2 yang sama (utilisasi ~{pct(kampanye(p, nb)['utilisasi'], 0)}), dengan pompa vakum "
             f"tambahan untuk 0,5 Pa dan kettle sulfur (CAPEX tambahan US${n(capex_level(p, 'L3v', s) - capex_level(p, 'L2', s))}, asumsi tim). Pada "
             f"{n(s, 1)} t: perolehan Sn {pct(rec['L3v'][0])}, NPV US${n(tv['npv'] / 1e6, 2)} juta pada Sb base (luar "
             f"spesifikasi) dan US${n(tea(dict(p, x_sb=0.0003), 'L3v', s)['npv'] / 1e6, 2)} juta bila Sb umpan 0,03% (lolos); energi lintasan kedua "
             f"{n(energi(p, nb)['S3v distilasi vakum kedua'] / (sum(pv.values()) * 12 / 1000))} kWh/t produk. Start-up "
             "tambahan tidak dihitung karena VD2 dijalankan dalam kampanye S2 yang sama.\n")
    sb, tot, ok = spek_l3v(p, nb)
    L.append(f"**Anggaran pengotor L3v.** LME membatasi total pengotor 0,15% (Sn ≥99,85%) dan Sb 0,050%. L3v tidak "
             f"punya slime: Ag ({pct(pv['ag'] / sum(pv.values()), 3)}), Cu, Pb, dan Sb sisa VD2 tinggal di produk. Pada base "
             f"(Sb umpan {pct(p['x_sb'], 2)}, Ag umpan {pct(p['x_ag'], 2)}), Sb produk {pct(sb, 3)} dan total pengotor "
             f"{pct(tot, 3)}: {'lolos' if ok else 'tidak lolos'}. Bi, As, Fe, Ni tidak dimodelkan dan memakai sisa "
             f"anggaran {pct(max(0.0, 0.0015 - tot), 3)}. Di luar spesifikasi, produk dijual setara crude tin "
             f"(payable {pct(p['pay_l3v_offspek'], 0)}).\n")
    rows = []
    for xs in (0.0003, 0.0006, 0.0010, 0.00125, 0.0020):
        for xa in (0.0002, 0.0005):
            q = dict(p, x_sb=xs, x_ag=xa)
            sbq, totq, okq = spek_l3v(q)
            rows.append((pct(xs, 3), pct(xa, 2), pct(sbq, 3), pct(totq, 3), "ya" if okq else "tidak",
                         n(tea(q, "L3v", s)["npv"] / 1e6, 2), terbaik(q, s)[0], terbaik(q, S_REAL)[0]))
    L.append(tabel(["Sb umpan", "Ag umpan", "Sb produk L3v", "Total pengotor", "Lolos LME",
                    f"NPV L3v pada {n(s, 1)} t (US$ juta)", f"Terbaik pada {n(s, 1)} t", f"Terbaik pada {n(S_REAL, 1)} t"],
                   rows))
    Tv, Pv = p["vd2_t"], p["vd2_p"]
    L.append(f"\n**Pb produk VD2.** Model memakai {pct(p['vd2_pb_produk'], 2)} (konservatif terhadap 0,0011% di satu contoh "
             f"paten [@us022]). Garis gelembung MIVM pada {n(Tv - 273.15)} °C dan {n(Pv, 1)} Pa memberi "
             f"{pct(mivm.w_residu(Tv, Pv), 2)}, dua kali batas LME. Nilai itu berlaku bila seluruh tekanan ruang adalah uap "
             f"Pb; kondensor yang dingin menurunkannya. Monte Carlo merentang 0,01–0,10%, jadi sebagian tarikan gagal LME "
             f"karena Pb.\n")
    L.append("**Spesifikasi per unsur** (% massa, maksimum):\n")
    L.append(tabel(["Unsur", "LME, BS EN 610 [@lme]", "Ekspor timah batangan [@permendag6]", "Produk L3v (Sb umpan 0,03%)",
                    "Produk L3v (Sb umpan 0,125%)"],
                   [("Sn (min.)", "99,85", "99,9", n(kadar_produk(dict(p, x_sb=0.0003), "L3v"), 2), n(kadar_produk(p, "L3v"), 2)),
                    ("Pb", "0,050", "0,030", "0,030 (asumsi)", "0,030 (asumsi)"), ("Cu", "0,050", "0,015", "0,030", "0,030"),
                    ("Sb", "0,050", "0,015", n(spek_l3v(dict(p, x_sb=0.0003))[0] * 100, 3), n(spek_l3v(p)[0] * 100, 3)),
                    ("Bi", "0,030", "0,015", "tidak diukur", "tidak diukur"), ("As", "0,030", "0,030", "tidak diukur", "tidak diukur"),
                    ("Fe", "0,010", "0,005", "tidak dimodelkan", "tidak dimodelkan"),
                    ("Zn, Al, Cd (masing-masing)", "0,0010", "0,0010", "~0 (Zn menguap di S2)", "~0"),
                    ("Ag", "tidak dibatasi", "masuk total", n(pv["ag"] / sum(pv.values()) * 100, 3), n(pv["ag"] / sum(pv.values()) * 100, 3)),
                    ("Total pengotor", "0,150", "0,1", n(spek_l3v(dict(p, x_sb=0.0003))[1] * 100, 3), n(spek_l3v(p)[1] * 100, 3))]))
    L.append("\nL3v memenuhi kimia Sn99,85 bila Sb, As, dan Ag umpan rendah, tetapi tidak memenuhi kriteria ekspor 99,9% dan "
             "tidak bermerek LME. Sebutan yang dipakai: \"memenuhi spesifikasi kimia Sn99,85\", bukan \"kelas LME\".\n")
    L.append("\nAturan keputusan: L3v hanya dipilih bila assay Sb dan Ag umpan memberi produk lolos LME; bila tidak, L3 "
             "(elektrorefining, Sb ~93% ke slime, Ag dibayar) atau berhenti di L2.\n")

    L.append("## 3b. Termodinamika distilasi vakum S2 (MIVM)\n")
    L.append("Koefisien aktivitas Pb-Sn dari MIVM [@tao2000] dengan parameter Tabel 5 dan tekanan uap Tabel 9 "
             "[@gao2018]. Cek implementasi: γ terhitung mereproduksi Tabel 6 sumber yang sama dalam 0,5%.\n")
    x_pad = mivm.x_dari_w(nb["paduan_S1"]["pb"] / sum(nb["paduan_S1"].values()))
    rows = []
    for T in (1173, 1223, 1273, 1323, 1373):
        gp, gs = mivm.gamma(x_pad, T)
        rows.append((f"{n(T)} K ({T - 273} °C)", n(gp, 3), n(gs, 3), f"{mivm.beta_pb(x_pad, T):.2e}".replace(".", ","),
                     *[pct(mivm.w_residu(T, pp), 2) for pp in (2, 5, 10)]))
    L.append(tabel(["Suhu", "γ_Pb", "γ_Sn", "β_Pb (umpan S2)", "Pb residu pada 2 Pa", "pada 5 Pa", "pada 10 Pa"], rows))
    L.append("\nβ_Pb = γ_Pb·p*_Pb / (γ_Sn·p*_Sn) jauh di atas 1: Pb terkonsentrasi di uap, Sn di residu. "
             "Pb residu = komposisi kesetimbangan (garis gelembung) pada suhu dan tekanan itu.\n")
    rows = [(f"{nilai_asumsi(pp)} Pa", *[f"{n(round(mivm.t_untuk_target(w, pp)))} K ({round(mivm.t_untuk_target(w, pp)) - 273} °C)"
                          for w in (0.05, 0.01, 0.001, 0.0005)]) for pp in (1.2, 2, 5, 10)]
    L.append(tabel(["Tekanan", "Pb 5%", "Pb 1%", "Pb 0,1%", "Pb 0,05% (LME)"], rows))
    tb_sn = mivm.t_didih(1e-12, p["s2_p"])
    t_op = mivm.t_untuk_target(p["s2_pb_di_crude"], p["s2_p"])
    ret, w_k = mivm.rayleigh(mivm.w_dari_x(x_pad), p["s2_pb_di_crude"], t_op)
    L.append(f"\nSuhu minimum agar residu mencapai target Pb. Pembanding industri: 982 °C, 1,2 Pa menghasilkan crude Sn "
             f"0,6–10% Pb [@us938]. Model memprediksi <1% Pb pada kondisi itu, setara ujung terbaik rentang paten; "
             f"residu nyata lebih tinggi karena kesetimbangan tidak tercapai penuh dalam waktu tinggal. Pada {n(p['s2_p'], 1)} Pa, Sn murni "
             f"mendidih pada {n(round(tb_sn))} K. Tabel ini berlaku bila tekanan uap di atas lelehan sama dengan tekanan ruang "
             f"(garis gelembung). Bila kondensor menahan tekanan parsial Pb jauh di bawah tekanan ruang, Pb terus menguap "
             f"melewati garis itu dan yang membatasi adalah waktu dan luas (§4c), bukan kesetimbangan.\n\n"
             f"Batas termodinamika S2: **{n(p['s2_p'], 1)} Pa, ≥{n(round(t_op))} K ({round(t_op) - 273} °C)** untuk "
             f"crude Sn {pct(p['s2_pb_di_crude'], 1)} Pb. Distilasi batch kesetimbangan (Rayleigh) pada suhu ini menahan "
             f"{pct(ret, 3)} Sn di residu dengan kondensat {pct(w_k, 3)} Sn. Catatan: suhu gelembung terhitung 40–175 K "
             f"di bawah suhu munculnya uap pada eksperimen [@gao2018], jadi suhu di tabel adalah batas bawah.\n")
    L.append("**Uji MIVM terhadap data industri [@cn827] (umpan 20 t, waktu tinggal 15–20 menit)**\n")
    rows = []
    for tahap, pp, t_lo, t_hi, w_lo, w_hi in (("Tahap 1", 0.5, 1373, 1423, 0.0294, 0.033),
                                              ("Tahap 2", 0.1, 1473, 1523, 0.00028, 0.00035)):
        dt = [t - mivm.t_untuk_target(w, pp) for t in (t_lo, t_hi) for w in (w_lo, w_hi)]
        kes = [mivm.w_residu(t, pp) for t in (t_hi, t_lo)]
        rows.append((tahap, f"{nilai_asumsi(pp)} Pa, {n(t_lo - 273)}–{n(t_hi - 273)} °C", f"{pct(w_lo, 3)}–{pct(w_hi, 3)}",
                     "–".join(dict.fromkeys(pct(w, 3) if w >= 1e-5 else "<0,001%" for w in kes)),
                     f"{round(min(dt))}–{n(round(max(dt)))} K"))
    L.append(tabel(["Tahap", "Kondisi pabrik", "Pb crude terukur", "Pb kesetimbangan MIVM",
                    "Suhu lebih yang dibutuhkan pabrik (ΔT)"], rows))
    t_ind = t_operasi(p)
    L.append(f"\nPabrik pada paten itu menyisakan Pb 10–100× di atas kesetimbangan, tetapi umpannya paduan ber-Sb "
             f"(Sb 6–13%), sehingga koreksi 185–323 K itu tidak dipakai sebagai titik desain. Titik desain mengikuti "
             f"titik industri Metallo untuk paduan Sn-Pb (982 °C, 1,2 Pa, crude Sn ~1% Pb [@us938]), yaitu "
             f"ΔT = {n(round(p['s2_dt_industri']))} K di atas kesetimbangan MIVM; MIVM memberi "
             f"{pct(mivm.w_residu(1255.15, 1.2), 2)} Pb pada titik itu. **Suhu operasi S2 ≈ {n(t_ind - 273)} °C** pada "
             f"{n(p['s2_p'], 1)} Pa dipakai di neraca energi §4; Monte Carlo merentang ΔT 0–323 K (kesetimbangan sampai "
             f"koreksi paten CN sebagai batas atas). Satu lintasan industri tidak selalu mencapai 1% Pb: uji kontinu "
             f"pada 950 °C menurunkan Pb 77,99% menjadi 8% [@jia2013]; risiko ini diuji lewat Pb crude 0,6–3% "
             f"dengan potongan payable (pen_pb). Sn di kondensat memakai data industri tahap 1 "
             f"({pct(p['s2_sn_kondensat'], 2)}, rentang 0,61–0,85%), bukan kesetimbangan ({pct(w_k, 3)}) atau eksperimen lab "
             f"(0,085–0,35% [@kong2012]), karena percikan dan entrainment pada throughput industri.\n")
    L.append("**Tekanan tungku.** Model menghitung suhu dari tekanan: suhu = kesetimbangan MIVM untuk Pb "
             f"{pct(p['s2_pb_di_crude'], 0)} + ΔT, dibatasi suhu maksimum tungku {n(p['s2_t_maks'] - 273.15)} °C "
             "[@dming]. Di atas suhu titik ukur data industri (1.125 °C), Sn di kondensat naik sebanding rasio tekanan "
             "uap Sn/Pb. Bila suhu yang dibutuhkan melebihi batas tungku, Pb di crude tin naik ke kesetimbangan pada "
             "batas itu dan payable dipotong (pen_pb).\n")
    rows = []
    for pa in (1.2, 2, 5, 10, 20, 30):
        tk, pbk, snk = s2_kondisi(dict(p, s2_p=pa))
        pp = dict(p, s2_p=pa)
        rows.append((n(pa, 1), n(tk - 273.15), pct(pbk, 2), pct(snk, 2), n(tea(pp, "L1", s)["npv"] / 1e6, 2),
                     n(tea(pp, "L2", s)["npv"] / 1e6, 2), terbaik(pp, s)[0]))
    L.append(tabel(["Tekanan (Pa)", "Suhu operasi (°C)", "Pb crude tin", "Sn kondensat", f"NPV L1 pada {n(s, 1)} t",
                    f"NPV L2 pada {n(s, 1)} t", "Terbaik"], rows))
    L.append("")

    L.append("## 3c. Kelarutan Cu di lelehan S1 (CALPHAD)\n")
    L.append("Cu sisa di lelehan setelah intermetalik Cu-Sn mengendap, komposisi lelehan setelah S0 "
             "(Sn 3.224, Pb 2.976, Cu 291 kg/bulan; Cu 4,5% berat). pycalphad 0.12.0 [@pycalphad] + basis "
             "data solder NIST [@nist], fasa LIQUID + intermetalik Cu-Sn + BCT_A5; FCC_A1 dikeluarkan karena solver "
             "menggabungkan FCC kaya Cu dan kaya Pb menjadi satu komposisi tak fisik (Pb 53% + Cu 10%), "
             "sedangkan solder 52Sn-48Pb sudah cair penuh di atas ~215 °C. Semua cek neraca pycalphad lolos.\n")
    L.append(tabel(["Suhu drossing", "Fasa padat setimbang", "Cu di lelehan (% berat)", "Cu sisa (kg/bulan)"],
                   [(f"{t} °C", f, n(w * 100, 2), n(w / (1 - w) * 6200)) for t, f, w in CALPHAD_S1]))
    L.append("\nCek konsistensi: biner Cu-Sn dengan database yang sama memberi Cu cair 0,89% pada 227 °C, sesuai eutektik "
             "Sn-0,9Cu. Implikasi: drossing Cu_{6}Sn_{5} dijalankan dekat liquidus (~250 °C), bukan pada suhu liquation "
             "350 °C; pada 350 °C Cu sisa 5× lebih besar. Cu sisa tidak menguap di S2, terbawa ke crude tin "
             f"({pct(nb['crude_S2']['cu'] / sum(nb['crude_S2'].values()), 2)} Cu) lalu ke slime S3. Kredit langkah "
             "sulfur (Cu2S) untuk menurunkan Cu lebih jauh belum dihitung (rentang 0,05–0,86% di Monte Carlo).\n")

    L.append("## 4. Energi dan emisi (per tahun)\n")
    en, et = energi(p, nb), energi(p, nb, teori=True)
    t_th = lambda d: sum(d.values()) * 12 / 1000
    basis = {"S0-S1 pelelehan": ("t umpan", t_th(nb["umpan"]), "–"),
             "S2 distilasi vakum": ("t paduan S1", t_th(nb["paduan_S1"]),
                                    "~600 (tungku industri >10 t/hari [@jia2013]); ≤950 (penjual [@chmm]); "
                                    "792–850 dua tahap [@cn827]"),
             "S3 elektrorefining": ("t katode", nb["katoda_S3"]["sn"] * 12 / 1000,
                                    "180–220 DC, elektrolit asam [@mysteel]; 151 [@kim2014]"),
             "S3v distilasi vakum kedua": ("t produk L3v", t_th(nb["produk_L3v"]),
                                           "tidak dilaporkan [@us022]; termasuk daur overhead ke S2")}
    rp = p["tarif_listrik"] / p["kurs"]
    beda = lambda x: "≈0%" if abs(x) < 0.005 else pct(x, 0)
    L.append(tabel(["Tahap", "Basis", "Teoretis (kWh/t)", "Efisiensi", "Model (kWh/t)", "Pembanding (kWh/t)",
                    "kWh/tahun", "Biaya listrik (US$/tahun)"],
                   [(k, b, n(et[k] / t, 1), pct(et[k] / en[k], 0), n(en[k] / t), cmp, n(en[k]), n(en[k] * rp))
                    for k, (b, t, cmp) in basis.items()]))
    t_op = t_operasi(p)
    L.append(f"\nTeoretis: S0-S1 = panas sensibel + lebur umpan 25 → {round(p['t_leleh']) - 273} °C; S2 = panas paduan "
             f"{round(p['t_leleh']) - 273} → {round(t_op) - 273} °C (suhu operasi desain §3b = MIVM + ΔT industri) + penguapan kondensat "
             f"(ΔH_uap Pb {n(mivm.dh_uap('pb', t_op), 1)} kJ/mol dari persamaan tekanan uap); S3 = 451,6 Ah/kg Sn × "
             f"{n(p['v_sel'], 2)} V. Selisih terhadap pembanding: S2 "
             f"{beda(en['S2 distilasi vakum'] / basis['S2 distilasi vakum'][1] / 600 - 1)} terhadap uji industri 600 "
             f"(η_vdf dikalibrasi ke sana), S3 "
             f"{beda(en['S3 elektrorefining'] / basis['S3 elektrorefining'][1] / 200 - 1)} terhadap titik tengah 200. "
             f"Biaya listrik total US${n(sum(en.values()) * rp / t_th(nb['umpan']), 1)}/t umpan (L3) tanpa start-up, atau "
             f"US${n((sum(en.values()) + kampanye(p, nb)['kwh_mulai']) * rp / t_th(nb['umpan']), 1)}/t umpan bila "
             f"start-up kampanye S2 ({n(kampanye(p, nb)['kwh_mulai'])} kWh/th) ikut dihitung; dihitung langsung "
             f"di OPEX. Untuk S3, kolom Teoretis adalah energi sel pada V_sel (kerugian ohmik dan overpotensial), bukan "
             f"minimum termodinamika elektrorefining yang mendekati nol, dan kolom Efisiensi adalah efisiensi arus × "
             f"rectifier. Karena listrik dihitung per tahap, ketidakpastian η_vdf, V_sel, dan CE ikut ke NPV. "
             f"Bila lelehan datang panas dari "
             f"tungku pembongkaran board (ST1), energi S0-S1 ({n(en['S0-S1 pelelehan'])} kWh/th) dapat dihemat sebagian "
             f"besar.\n")
    rows = []
    for lv in LEVEL:
        e = emisi(p, nb, lv)
        rows.append((lv, n(e["kwh"]), n(e["proses_tco2"], 1), n(e["kwh_per_t_sn"]), n(e["tco2_per_t_sn"], 2),
                     pct(e["logam_jual"])))
    L.append("\n" + tabel(["Level", "Listrik (kWh/th)", "Emisi proses tambahan (t CO2/th)", "Intensitas (kWh/t Sn jual)",
                           "Intensitas (t CO2/t Sn jual)", "Sn+Pb umpan ke produk jual"], rows))
    L.append("\nEmisi dihitung tambahan terhadap L0 dan hanya dari listrik di lokasi (gate-to-gate; faktor emisi "
             "Banten - Jamali 0,87 t CO2/MWh, combined margin data KESDM 2019 [@bi2026]). L1 lebih rendah karena "
             "pemisahan Pb dipindahkan ke pembeli paduan, di luar batas sistem. Tidak ada klaim emisi Sn primer terhindar: pada L0 solder kasar juga "
             "didaur ulang oleh pembelinya, sehingga penggantian Sn primer bukan dampak proyek ini. Kolom terakhir adalah "
             "indikator sirkularitas: porsi Sn+Pb umpan yang keluar sebagai produk jual, bukan residu B3. Pos yang tidak "
             "dihitung: reagen (sulfur, NaOH, H2SO4), angkutan residu dan produk, serta SO2 proses dari drossing. "
             "Listrik L2/L3 sudah termasuk start-up kampanye §4b.\n")

    L.append(f"## 4b. Operasi kampanye tungku vakum S2 ({n(s, 1)} t solder/bulan)\n")
    kp = kampanye(p, nb)
    t_th2 = kp["t_bulan"] * 12
    e_kont = en["S2 distilasi vakum"]
    nilai_bulan = nb["umpan"]["sn"] / 1000 * p["p0"] * p["harga_sn"]
    jenuh = s * 729.6 / (kp["jam_jalan"] * kp["n"])          # operasi kontinu, tanpa pemanasan ulang
    L.append(tabel(["Besaran", "Nilai"], [
        ("Paduan S1 ke S2", f"{n(kp['t_bulan'], 2)} t/bulan ({n(kp['t_bulan'] / 30.4 * 1000)} kg/hari)"),
        ("Kapasitas tungku (listing penjual [@alibaba])", f"{n(p['s2_kapasitas'], 0)} t/hari, {n(p['s2_daya_kw'])} kW"),
        ("Utilisasi tungku", pct(kp["utilisasi"], 1)),
        ("Kampanye (satu shift per kampanye)", f"{kp['n']} kali/bulan, tungku dipanaskan dari dingin tiap kampanye"),
        ("Durasi per kampanye", f"{n(p['s2_jam_panas'])} jam pemanasan + {n(kp['jam_jalan'], 1)} jam distilasi + pendinginan"),
        ("Energi start-up", f"{n(kp['kwh_mulai'])} kWh/th ({pct(kp['kwh_mulai'] / e_kont, 0)} dari energi distilasi)"),
        ("Energi S2 efektif (distilasi + start-up)", f"{n((e_kont + kp['kwh_mulai']) / t_th2)} kWh/t paduan "
                                                     f"(pembanding: 792–850 [@cn827], ≤950 [@chmm])"),
        ("Stok paduan menunggu kampanye", f"{n(kp['stok_bulan'] * 30.4, 1)} hari rata-rata, modal kerja "
                                          f"+US${n(kp['stok_bulan'] * nilai_bulan)}"),
        ("Biaya kampanye (start-up + modal stok)", f"US${n(kp['biaya'])}/th"),
    ]))
    L.append(f"\nDurasi distilasi dibatasi neraca panas: {n(energi(p, nb)['S2 distilasi vakum'] / 12)} kWh/bulan pada "
             f"{n(p['s2_daya_kw'])} kW memerlukan {n(kp['jam_jalan'] * kp['n'], 1)} jam/bulan, setara kapasitas nyata "
             f"{n(kp['t_bulan'] / (kp['jam_jalan'] * kp['n']) * 24, 1)} t paduan/hari, di bawah klaim listing. Jumlah kampanye dinaikkan "
             f"dari optimum EOQ agar distilasi selesai dalam satu shift {n(p['s2_jam_shift'])} jam.\n")
    tahan = 0.3 * p["s2_daya_kw"] * 720
    L.append(f"\nMenahan tungku tetap panas di antara kampanye lebih boros: daya tahan ~{n(0.3 * p['s2_daya_kw'])} kW (asumsi 30% × {n(p['s2_daya_kw'])} kW) "
             f"× 720 jam ≈ {n(tahan)} kWh/bulan ({n(tahan * 12 / kp['kwh_mulai'], 0)}× energi start-up). "
             "Biaya per jumlah kampanye per bulan:\n")
    L.append(tabel(["Kampanye/bulan", *[str(k) for k in range(1, 7)]],
                   [("Biaya (US$/th)", *[n(kampanye(p, nb, k)["biaya"]) for k in range(1, 7)])]))
    pk = dict(p, s2_kru_bersama=1)
    kk = kampanye(pk, nb)
    dekat = [kampanye(p, nb, k)["biaya"] for k in range(max(1, kp["n"] - 1), kp["n"] + 2)]
    L.append(f"\nKurva datar di sekitar optimum: {max(1, kp['n'] - 1)}–{kp['n'] + 1} kampanye/bulan berbeda "
             f"≤ US${n(max(dekat) - min(dekat))}/th, jadi jadwal bisa mengikuti "
             f"shift kerja. Skenario kru bersama: S2 dijalankan operator L1 dengan lembur ({kk['n']} kampanye/bulan, "
             f"lembur US${n(kk['lembur'])}/th) alih-alih 2 operator tetap. NPV L2 "
             f"US${n(tea(p, 'L2', s)['npv'] / 1e6, 2)} → {n(tea(pk, 'L2', s)['npv'] / 1e6, 2)} juta, L3 "
             f"US${n(tea(p, 'L3', s)['npv'] / 1e6, 2)} → {n(tea(pk, 'L3', s)['npv'] / 1e6, 2)} juta. Base case tetap "
             f"memakai 2 operator tetap S2 karena tungku vakum bersuhu ~{n(t_operasi(p) - 273.15)} °C dan uap Pb butuh operator terlatih K3. "
             f"Skenario kru bersama hanya pembanding: satu kampanye ~{n(p['s2_jam_panas'] + kk['jam_jalan'], 1)} jam "
             "melampaui batas lembur 4 jam/hari dan 18 jam/minggu (PP 35/2021 Pasal 26 [@pp35]). Pada base case "
             "kedua operator S2 hadir bersama selama distilasi, pemanenan, dan pembersihan kondensor; pemanasan "
             "berjalan otomatis dengan alarm jarak jauh, dan tidak ada kerja sendirian di tungku (Lampiran K).\n")
    rows = []
    for sk in (7.5, 15, 30, 60):
        k2 = kampanye(p, neraca(p, sk))
        rows.append((n(sk, 1), pct(k2["utilisasi"], 1), k2["n"], n(k2["jam_jalan"], 1)))
    L.append(tabel(["t solder/bulan", "Utilisasi tungku", "Kampanye/bulan", "Jam distilasi/kampanye"], rows))
    L.append(f"\nTungku itu baru jenuh pada ~{n(jenuh)} t solder/bulan. Kapasitas menganggur >90% pada skala "
             f"REMIND adalah peluang: jasa toll refining solder/dross untuk recycler dan pabrik solder lain tanpa "
             f"CAPEX tambahan untuk S2 (belum dihitung sebagai pendapatan).\n")

    L.append("## 4c. Kinetika penguapan Pb di S2 (Hertz-Knudsen-Langmuir)\n")
    T2, kp = t_operasi(p), kampanye(p, nb)
    pad = nb["paduan_S1"]
    msn, w0 = pad["sn"] / kp["n"], pad["pb"] / (pad["pb"] + pad["sn"])
    cr = nb["crude_S2"]
    msn2, w2 = cr["sn"] / kp["n"], p["s2_pb_di_crude"]
    kv = kampanye(p, nb, lv="L3v")
    L.append(f"Titik akhir S2 di §3b berasal dari kesetimbangan. Waktu untuk mencapainya bergantung pada laju penguapan "
             f"per luas permukaan lelehan, J = α·γ_Pb·x_Pb·p*_Pb·√(M/2πRT). α = 1 adalah laju Langmuir ke vakum sempurna "
             f"(batas atas); α efektif lebih kecil karena tumbukan uap dengan gas sisa, difusi Pb di lelehan, dan jarak "
             f"ke kondensor. Per kampanye ({kp['n']}×/bulan): {n(msn)} kg Sn dengan Pb {pct(w0, 0)} → "
             f"{pct(w2, 0)} pada {n(T2 - 273.15)} °C; lintasan kedua L3v: {n(msn2)} kg Sn, Pb {pct(w2, 0)} → "
             f"{pct(p['vd2_pb_produk'], 2)} pada {n(p['vd2_t'] - 273.15)} °C.\n")
    rows = []
    for a in (1.0, 0.3, 0.1, 0.03):
        h1 = jam_distilasi(msn, w0, w2, T2, a)
        h2 = jam_distilasi(msn2, w2, p["vd2_pb_produk"], p["vd2_t"], a)
        rows.append((nilai_asumsi(a), n(fluks_pb(w0, T2, a) * 3600), n(fluks_pb(w2, T2, a) * 3600, 1), n(h1, 1),
                     n(h1 / kp["jam_jalan"], 1), n(h1 / p["s2_luas"], 1), n(h2 / p["s2_luas"], 1)))
    L.append(tabel(["α", f"J awal ({pct(w0, 0)} Pb, kg/m²·jam)", f"J akhir ({pct(w2, 0)} Pb)", "m²·jam per kampanye S2",
                    f"Luas minimum agar S2 selesai {n(kp['jam_jalan'], 1)} jam (m²)",
                    f"Jam S2 pada luas {nilai_asumsi(p['s2_luas'])} m²", f"Jam VD2 pada {nilai_asumsi(p['s2_luas'])} m²"],
                   rows))
    L.append(f"\nJam distilasi per kampanye di §4b ({n(kp['jam_jalan'], 1)} jam) berasal dari kapasitas listing penjual, "
             f"bukan dari laju. Bila luas evaporasi tungku {nilai_asumsi(p['s2_luas'])} m² dan α "
             f"{nilai_asumsi(p['s2_alpha'])}, S2 butuh "
             f"{n(jam_distilasi(msn, w0, w2, T2, p['s2_alpha'], p['s2_luas']), 1)} jam dan VD2 "
             f"{n(jam_distilasi(msn2, w2, p['vd2_pb_produk'], p['vd2_t'], p['s2_alpha'], p['s2_luas']), 1)} jam per "
             f"kampanye. Laju turun ~{n(fluks_pb(w0, T2) / fluks_pb(w2, T2))}× dari awal ke akhir, jadi sebagian besar "
             f"waktu habis untuk persen Pb terakhir. Pada L3v, VD2 ikut memakai tungku dalam kampanye yang sama: "
             f"utilisasi {pct(kp['utilisasi'], 1)} → {pct(kv['utilisasi'], 1)}, jam jalan "
             f"{n(kp['jam_jalan'], 1)} → {n(kv['jam_jalan'], 1)} jam per kampanye (kapasitas listing).\n\n"
             f"α {nilai_asumsi(p['s2_alpha'])} diturunkan dari koefisien perpindahan massa Pb terukur (Zhao dkk., "
             "Vacuum 141 (2017) 10–14), jadi sudah memuat hambatan difusi di lelehan; luas "
             f"{nilai_asumsi(p['s2_luas'])} m² adalah turunan (~1,5 m² per t/hari tungku multi-tray), bukan data vendor. "
             "Operasi kontinu pada keluaran 1% Pb butuh luas jauh lebih besar daripada batch (laju akhir yang rendah "
             "berlaku di seluruh lelehan), karena itu tungku industri memakai tray bertingkat. Dua besaran yang "
             "dimintakan ke vendor bersama jaminan tekanan: luas evaporasi dan jam operasi per siklus termal. Semua "
             "bukti umur krusibel dan elemen grafit berasal dari operasi kontinu; operasi per kampanye adalah risiko "
             "yang belum berbukti.\n")
    L.append("**Rentang waktu dan batas satu lintasan.** α diturunkan dari abstrak satu makalah dan luas dari korelasi, jadi "
             "waktu distilasi adalah rentang, bukan hasil tunggal. Kolom ketiga menjawab apakah satu lintasan batch dapat "
             "mencapai Pb 0,05%.\n")
    rows = []
    for nama, a_, A_ in (("Pesimis", 0.05, 4.0), ("Dasar", p["s2_alpha"], p["s2_luas"]), ("Optimis", 0.30, 23.0)):
        rows.append((nama, nilai_asumsi(a_), nilai_asumsi(A_), n(jam_distilasi(msn, w0, w2, T2, a_, A_), 1),
                     n(jam_distilasi(msn, w0, 0.0005, T2, a_, A_), 1),
                     n(jam_distilasi(msn2, w2, p["vd2_pb_produk"], p["vd2_t"], a_, A_), 1)))
    L.append(tabel(["Kasus", "α", "Luas (m²)", "S2 sampai Pb 1% (jam)", "S2 sampai Pb 0,05% satu lintasan (jam)",
                    "VD2 1% → 0,03% (jam)"], rows))
    ry = mivm.rayleigh(w0, 0.0005, T2)
    L.append(f"\nSecara termodinamika, distilasi batch (Rayleigh) dari {pct(w0, 0)} ke 0,05% Pb pada {n(T2 - 273.15)} °C hanya "
             f"menguapkan {pct(1 - ry[0], 2)} Sn, karena β_Pb ~10⁴. Jadi kesetimbangan tidak melarang satu lintasan; yang "
             f"membatasi adalah laju (sebanding x_Pb), percikan, dan tekanan parsial Pb di atas lelehan. Dua lintasan "
             f"dipertahankan karena tiga alasan: data industri yang tersedia memakai dua lintasan [@us022], lintasan kedua pada "
             f"0,5 Pa menyisihkan Sb, dan Cu dibuang dengan sulfur di antaranya. Uji Fase 0 karena itu mengukur kurva Pb "
             f"terhadap waktu, bukan hanya satu titik akhir.\n")

    L.append("## 4d. Ketersediaan tungku S2\n")
    rows = []
    for nama, h_ in (("Base", 0.0), ("Berhenti 6 minggu/tahun", 6 / 52), ("Ketersediaan 80%", 0.20), ("Ketersediaan 60%", 0.40)):
        q = dict(p, s2_henti=h_)
        rows.append((nama, pct(h_, 0), n(tea(q, "L2", s)["npv"] / 1e6, 2), n(tea(p, "L1", s)["npv"] / 1e6, 2)))
    L.append(tabel(["Kasus (paduan S1 dijual sebagai L1 selama berhenti)", "Porsi tahun berhenti",
                    f"NPV L2 pada {n(s, 1)} t (US$ juta)", "NPV L1 (US$ juta)"], rows))
    t6 = kp["t_bulan"] * 12 / 52 * 6
    nilai6 = nilai_bulan * 12 / 52 * 6
    L.append(f"\nAlternatifnya paduan ditimbun dan dikejar setelah perbaikan. Enam minggu paduan = {n(t6, 1)} t, yang hanya butuh "
             f"{n(t6 / p['s2_kapasitas'], 1)} hari tungku karena utilisasi {pct(kp['utilisasi'], 1)}; biayanya modal kerja "
             f"tambahan ~US${n(nilai6 / 1e3)} ribu selama jeda (bunga ~US${n(nilai6 * p['wacc'] * 6 / 52 / 2)}) dan suku cadang. "
             "Utilisasi rendah, yang merupakan kelemahan modal, sekaligus menjadi cadangan kapasitas. Risiko sebenarnya adalah "
             "waktu tunggu suku cadang dari vendor luar negeri, sehingga satu set krusibel, elemen, dan seal masuk CAPEX awal.\n")

    L.append(f"## 5. Tekno-ekonomi base case ({n(s, 1)} t solder/bulan, p0 = {pct(p['p0'], 0)})\n")
    biaya, hasil, pend = [], [], []
    rb = lambda x: n(x / 1e3)
    for lv in LEVEL:
        r = tea(p, lv, s)
        biaya.append((lv, pct(r["rec_sn"]), rb(r["capex"]), rb(r["wc"]), rb(r["pend"] - r["pend_0"]), rb(r["opex"]),
                      rb(r["dcf"])))
        sn_kg = r["opex"] / r["opex_per_kg"]          # kg Sn terjual per tahun
        hasil.append((lv, rb(r["npv_sebelum_pajak"]), rb(r["npv"]), pct(irr(r["cf"]), 0), n(r["payback"], 1),
                      n(r["opex_per_kg"], 2), n(r["biaya_level_per_kg"], 2),
                      n(r["biaya_level_per_kg"] + r["pend_0"] / sn_kg, 2), n(r["pend"] / sn_kg, 2)))
        pend.append((lv, rb(r["pend_rinci"]["sn"]), rb(r["pend_rinci"]["pb"]), rb(r["pend_rinci"]["dross"]),
                     rb(r["pend_rinci"]["ag"]), rb(r["pend"]), rb(r["pend_0"]), rb(r["pend"] - r["pend_0"])))
    L.append("**Biaya dan pendapatan** (US$ ribu):\n")
    L.append(tabel(["Level", "Perolehan Sn", "CAPEX", "Modal kerja", "ΔPendapatan per tahun", "OPEX per tahun",
                    "ΔEBITDA per tahun"], biaya))
    L.append("\n**Pendapatan per sumber** (US$ ribu/tahun; L0 = solder kasar dijual pada p0):\n")
    L.append(tabel(["Level", "Sn", "Pb", "Dross S1", "Ag (slime)", "Total", "L0", "ΔPendapatan"], pend))
    L.append("\n**Hasil kelayakan** (NPV dalam US$ ribu, biaya per kg Sn dalam US$):\n")
    L.append(tabel(["Level", "NPV₁₀ sebelum pajak", "NPV₁₀ setelah pajak", "IRR setelah pajak", "Payback (th)",
                    "OPEX per kg Sn", "Biaya terlevelisasi per kg Sn", "Biaya penuh per kg Sn",
                    "Penerimaan per kg Sn"], hasil))
    L.append(f"\nBiaya terlevelisasi = (OPEX + anuitas CAPEX) per kg Sn terjual, **tanpa biaya umpan**. Biaya penuh "
             f"menambahkan biaya peluang umpan, yaitu nilai solder kasar yang tidak lagi dijual pada p0; penerimaan "
             f"mencakup Sn, Pb, kredit dross, dan Ag. Harga Sn US${n(p['harga_sn'])}/t, Pb US${n(p['harga_pb'])}/t.\n")
    L.append(f"\nSetelah pajak: PPh {pct(p['pajak'], 0)}, susut garis lurus {p['susut_tahun']} tahun (nilai buku sisa "
             f"dibebankan di tahun {p['umur']}), modal kerja "
             f"{n(p['modal_kerja_bulan'], 0)} bulan pendapatan L0 (keluar tahun 0, pulih tahun {p['umur']}). "
             "Pada base tidak ada rugi fiskal di tahun 1–9 (ΔEBITDA tahun 1 masih di atas susut). Di tahun 10, penghapusan "
             "nilai buku dapat melebihi laba L2; manfaat pajaknya kecil karena didiskonto sepuluh tahun. "
             "Semua NPV di §6–§10 adalah NPV setelah pajak.\n")
    pb3 = dict(p, dross_b3=1)
    rows = []
    for lv in LEVEL:
        a, b = tea(p, lv, s), tea(pb3, lv, s)
        rows.append((lv, n(a["pend_rinci"]["dross"]), n(b["opex"] - a["opex"]), n(a["npv"] / 1e6, 2),
                     n(b["npv"] / 1e6, 2), pct(irr(b["cf"]), 0), n(b["payback"], 1)))
    L.append(f"\n**Skenario dross S1 sebagai limbah B3** (kredit 0, biaya {n(p['biaya_b3'])} Rp/kg dross, "
             f"{n(sum(nb['dross_S1'].values()))} kg dross/bulan):\n")
    L.append(tabel(["Level", "Kredit dross base (US$/th)", "Biaya B3 (US$/th)", "NPV base (US$ juta)",
                    "NPV dross B3 (US$ juta)", "IRR dross B3", "Payback dross B3 (th)"], rows))
    lv_k, v_k = terbaik(pb3, s)
    L.append(f"\nLevel optimum skenario dross B3: **{lv_k}**" + (f" (NPV US${n(v_k / 1e6, 2)} juta)." if lv_k != "L0"
                                                                 else " (tidak ada level layak).") + "\n")
    L.append("\n**Skenario pemulihan logam dari dross S1** (praktik industri [@us507; @us761; @us370]; rute usulan = a; tanpa unit pemulihan = "
             f"pengepresan {pct(p['s1_dross_pulih'], 0)}):\n")
    rows = []
    nama = {0: "Tanpa unit pemulihan", 1: f"a. Pemisahan solder-dross ({pct(p['s1_pulih_a'], 0)}), usulan",
            2: f"b. Natrium sulfida ({pct(p['s1_pulih_b'], 0)} lelehan terbawa)"}
    for sk in (0, 1, 2):
        for b3 in (0, 1):
            q = dict(p, s1_pulih_skenario=sk, dross_b3=b3)
            r = recovery(neraca(q, s))
            x12 = silang_skala(q, "L1", "L2")
            rows.append((nama[sk], "B3" if b3 else "dijual", pct(r["L1"][0]), pct(r["L2"][0]),
                         *[n(tea(q, lv, s)["npv"] / 1e6, 2) for lv in LEVEL], terbaik(q, s)[0],
                         pct(ambang_p0(q, "L1", s)), pct(ambang_p0(q, "L2", s)), n(x12, 1) if x12 else "–",
                         terbaik(q, 4.4)[0], pct(ambang_p0(q, "L1", 4.4))))
    L.append(tabel(["Skenario", "Dross", "Rec. Sn L1", "Rec. Sn L2", *[f"NPV {lv}" for lv in LEVEL],
                    f"Terbaik pada {n(s, 1)} t", "Ambang p0 L1", "Ambang p0 L2", "Silang L1-L2 (t)",
                    "Terbaik pada 4,4 t", "Ambang p0 L1 pada 4,4 t"], rows))
    L.append(f"\nNPV dalam US$ juta. 4,4 t solder/bulan = laju historis REMIND bila semua limbah elektronik adalah "
             f"board TV (~175 t/bulan semua jenis [@remind2025], yield 2,5%). CAPEX pemulihan: a US${n(p['capex_pulih_a'])} (asumsi tim), b US${n(p['capex_pulih_b'])} "
             f"(asumsi tim). Skenario b: reagen {n(p['na2s_per_kg'], 3)} kg Na2S/kg dross pada US${n(p['harga_na2s'])}/t "
             f"+ pemanasan {n(p['kwh_per_kg_b'], 2)} kWh/kg. Sn terikat Cu_{6}Sn_{5} tidak dikredit di kedua skenario.\n")
    lv_b, v_b = terbaik(p, s)
    L.append(f"\nLevel optimum base case: **{lv_b}** (NPV US${n(v_b / 1e6, 2)} juta). "
             f"Nilai 10 poin payable Sn ≈ US${n(sn0 * 12 / 1000 * p['harga_sn'] * 0.1)}/tahun.\n")

    L.append(f"## 5b. Arus kas inkremental per tahun, level {lv_b} (US$, setelah pajak)\n")
    r = tea(p, lv_b, s)
    rows, kum = [], 0.0
    for t, c in enumerate(r["cf"]):
        kum += c
        d = r["dep"][t - 1] if t else 0.0
        ebitda = r["ebitda"][t - 1] if t else 0.0
        rows.append((t, n(-r["capex"]) if t == 0 else "–",
                     n(-r["wc"]) if t == 0 else (n(r["wc"]) if t == len(r["cf"]) - 1 else "–"),
                     n(ebitda), n(d), n(-p["pajak"] * (ebitda - d)) if t else "–", n(c), n(kum),
                     n(c / (1 + p["wacc"]) ** t)))
    L.append(tabel(["Tahun", "CAPEX", "Modal kerja", "ΔEBITDA", "Susut", "Pajak", "Arus kas", "Kumulatif",
                    f"Nilai kini pada {pct(p['wacc'], 0)}"], rows))
    L.append(f"\nΔEBITDA = ΔPendapatan − OPEX = US${n(r['pend'] - r['pend_0'])} − US${n(r['opex'])} per tahun "
             f"(harga dan volume datar, tanpa eskalasi). Tahun 1 hanya {pct(LEVEL[lv_b]['ramp1'], 0)} karena masa naik "
             f"produksi (L1 {pct(LEVEL['L1']['ramp1'], 0)}, L2 {pct(LEVEL['L2']['ramp1'], 0)}, L3 "
             f"{pct(LEVEL['L3']['ramp1'], 0)}; peta jalan Lampiran L). Pajak bertanda negatif = arus kas "
             f"keluar; pajak tahun 10 lebih kecil karena nilai buku sisa dibebankan. "
             f"Jumlah nilai kini = NPV US${n(r['npv'])}.\n")
    rows = []
    for lv in LEVEL:
        cf = tea(p, lv, s)["cf"]
        rows.append((lv, *[n(c / 1e3) for c in cf]))
    L.append(tabel(["Level (US$ rb)", *[str(t) for t in range(len(rows[0]) - 1)]], rows))
    L.append("")

    L.append("## 5c. Basis finansial: riil, nominal, dan jadwal perizinan\n")
    wr = (1 + p["wacc"]) / (1 + p["inflasi"]) - 1
    sken = [("Base: harga datar, WACC 12%, NPV pada awal konstruksi L1", p, None),
            (f"Riil konsisten: harga datar, WACC riil {pct(wr, 1)} (Fisher, inflasi {pct(p['inflasi'], 1)})",
             dict(p, wacc=wr), None),
            (f"Nominal konsisten: harga dan biaya naik {pct(p['inflasi'], 1)}/th, WACC 12%",
             dict(p, eskalasi=p["inflasi"]), None),
            (f"Base dilihat dari bulan 0, jalur AMDAL ({p['tunda_amdal_bulan']} bulan, "
             f"Rp{n(p['biaya_amdal'] / 1e9, 2)} miliar)", p, "amdal"),
            (f"Base dilihat dari bulan 0, jalur cepat (RKL-RPL rinci kawasan industri; {p['tunda_uklupl_bulan']} bulan, "
             f"Rp{n(p['biaya_uklupl'] / 1e9, 2)} miliar)", p, "uklupl")]
    rows = []
    for nama, q, j in sken:
        isi = []
        for sk in (S_REAL, s):
            v = {lv: (tea(q, lv, sk)["npv"] if j is None else npv_bulan0(q, lv, sk, jalur=j)) for lv in LEVEL}
            lv_b = max(v, key=v.get)
            isi += [n(v["L1"] / 1e6, 2), n(v["L2"] / 1e6, 2), n(v["L3v"] / 1e6, 2), lv_b if v[lv_b] > 0 else "L0"]
        rows.append((nama, *isi))
    L.append(tabel(["Basis", *[f"{c} pada {n(sk, 1)} t" for sk in (S_REAL, s)
                               for c in ("NPV L1", "NPV L2", "NPV L3v", "Terbaik")]], rows))
    L.append("\nNPV dalam US$ juta. Brief memberi WACC 12% tanpa menyebut riil atau nominal; suku bunga pasar "
             "Indonesia bersifat nominal, jadi 12% dibaca nominal. Base memakai harga dan biaya datar dengan WACC "
             "nominal, sehingga NPV-nya konservatif. Dua basis konsisten (riil dengan WACC riil, atau nominal dengan "
             "eskalasi) memberi NPV lebih tinggi; selisih keduanya berasal dari perisai pajak susut yang tidak ikut "
             "inflasi. Basis perizinan menunda semua arus kas dan menambah biaya dokumen yang sama untuk semua level, "
             "jadi urutan level tidak berubah, tetapi ambang kelayakan naik. Naskah memakai base dan menyatakan "
             "pilihan itu.\n")

    L.append("## 5d. Harga Sn impas\n")
    rows = []
    for sk in (S_REAL, s):
        rows.append((n(sk, 1), *[n(harga_impas(p, sk, b, a)) if harga_impas(p, sk, b, a) else "–"
                                 for b, a in (("L1", None), ("L2", None), ("L3v", None), ("L3", None),
                                              ("L2", "L1"), ("L3v", "L2"), ("L3", "L2"))]))
    L.append(tabel(["Skala (t/bulan)", "NPV L1 = 0", "NPV L2 = 0", "NPV L3v = 0 (Sb base, luar spesifikasi)", "NPV L3 = 0", "L2 = L1",
                    "L3v = L2", "L3 = L2"], rows))
    L.append(f"\nHarga Sn LME (US$/t) di mana NPV atau selisih NPV menjadi nol; parameter lain base (p0 "
             f"{pct(p['p0'], 0)}, harga Pb tetap). Base memakai US${n(p['harga_sn'])}/t. Karena L0 juga dibayar "
             "per nilai Sn, harga Sn menskalakan pendapatan semua level bersama; level yang lebih murni hanya unggul "
             "di atas harga silangnya.\n")

    L.append("## 5e. Sampai kemurnian berapa: NPV terhadap kadar Sn produk\n")
    skala_k = (S_REAL, s, 15.0, 30.0)
    kk = kurva_kemurnian(p, skala_k)
    L.append(tabel(["Produk", "Level", "Kadar Sn (%)", *[f"NPV pada {n(sk, 1)} t (US$ juta)" for sk in skala_k]],
                   [(lab, lv, n(x, 2), *[n(v[sk] / 1e6, 2) for sk in skala_k]) for lab, lv, x, v in kk]))
    garis = []
    for sk in skala_k:
        lab, lv, x, v = max(kk, key=lambda r: r[3][sk])
        garis.append(f"{n(sk, 1)} t: {lab} ({n(x, 2)}% Sn, US${n(v[sk] / 1e6, 2)} juta)")
    L.append(f"\nTitik optimum per skala: {'; '.join(garis)}. Kadar L3 adalah target katode ({n(KADAR_L3, 2)}%; "
             "pengotor katode tidak dimodelkan). Kadar L1 sengaja di bawah Sn50: paduan dijual ke produsen solder "
             "sebagai bahan baku. Payable crude tin dipotong 1 poin per 1% Pb di atas 1% (pen_pb) dan tidak naik di "
             "bawah 1% Pb, karena belum ada kuotasi; karena itu titik 0,6% Pb hanya menanggung suhu dan Sn kondensat "
             "lebih tinggi. Titik L3v luar spesifikasi menunjukkan bahwa kemurnian tanpa lolos spesifikasi LME tidak "
             "dibayar: kadarnya naik, payable turun ke crude tin.\n")

    L.append("## 5f. Opsi untuk dross Cu₆Sn₅ S1 (pohon opsi)\n")
    tot_x = sum(p["x_" + e] for e in EL if e != "zn")

    def hulu(f):   # Cu umpan turun f; massa solder turun sebesar Cu yang tidak larut, Sn dan Pb umpan tetap
        return dict(p, x_cu=p["x_cu"] * (1 - f)), (tot_x - p["x_cu"] * f) / tot_x
    opsi = [("Tanpa unit pemulihan (pengepresan 40%)", dict(p, s1_pulih_skenario=0), 1.0, "asumsi tim"),
            ("a. Pemisah solder-dross 80% (base)", p, 1.0, "[@us370]"),
            ("a + pemisahan kristal lebih baik: terbawa 1,0 kg/kg", dict(p, s1_terbawa=1.0), 1.0,
             "asumsi uji; angka sentrifugal/filtrasi tidak ditemukan"),
            ("a + pemisahan kristal lebih baik: terbawa 0,5 kg/kg", dict(p, s1_terbawa=0.5), 1.0,
             "asumsi uji; analog super-gravity Pb-Sn dari partikel Cu 96% skala 10 g (Metals 12 (2022) 1533)"),
            ("b. Natrium sulfida (94% lelehan terbawa)", dict(p, s1_pulih_skenario=2), 1.0, "[@us761]"),
            ("Dross ke smelter Sn, payable 25% Sn terkandung", dict(p, pay_dross_sn=0.25), 1.0,
             "asumsi uji; PT Timah mendaur dross ke peleburan, payable tidak publik"),
            ("Dross ke smelter Sn, payable 40% Sn terkandung", dict(p, pay_dross_sn=0.40), 1.0, "asumsi uji"),
            ("Dross ke pengelola B3 (kredit 0 + biaya)", dict(p, dross_b3=1), 1.0, "[@kemenlh2026]"),
            ("Hulu: Cu umpan −25% (suhu tungku pembongkar lebih rendah)", *hulu(0.25),
             "arah pasti (kelarutan dan laju pelarutan Cu naik dengan suhu), besarnya belum terukur"),
            ("Hulu: Cu umpan −50%", *hulu(0.50), "idem")]
    base7 = tea(p, "L2", s)["npv"]
    rows = []
    for nama, q, f, sumber in opsi:
        nq = neraca(q, s * f)
        lv_b, v_b = terbaik(q, s * f)
        rows.append((nama, n(nq["dross_S1"]["sn"]), n(tea(q, "L1", S_REAL * f)["npv"] / 1e6, 2),
                     n(tea(q, "L2", s * f)["npv"] / 1e6, 2), f"{lv_b} {n(v_b / 1e6, 2)}",
                     n((tea(q, "L2", s * f)["npv"] - base7) / 1e3), sumber))
    L.append(tabel(["Opsi", f"Sn di dross S1 pada {n(s, 1)} t (kg/bulan)", f"NPV L1 pada {n(S_REAL, 1)} t",
                    f"NPV L2 pada {n(s, 1)} t", f"Terbaik pada {n(s, 1)} t", "ΔNPV L2 vs base (US$ rb)", "Dasar"],
                   rows))
    L.append("\nNPV dalam US$ juta. ΔNPV L2 adalah batas atas CAPEX tambahan yang masih dibenarkan oleh opsi itu "
             "(opsi tanpa CAPEX baru di tabel ini). Opsi hulu tidak memakai CAPEX, tetapi besarnya hanya bisa "
             "dipastikan dengan assay Cu solder pada dua suhu tungku pembongkar (Fase 0). Kredit dross di smelter Sn "
             "adalah tuas terbesar kedua setelah pemisah dross dan hanya bisa dipastikan dengan kuotasi tertulis.\n")

    L.append("## 5g. CAPEX per alat dan OPEX bangunan (AACE Kelas 5)\n")
    nama_blok = {"S01": "S0-S1", "K3": "K3 dasar", "S2": "S2", "K3S2": "K3 S2", "S3v": "L3v (VD2)", "S3": "S3",
                 "K3S3": "K3 S3"}
    L.append(tabel(["Blok", "Alat", "Harga dasar (US$)", "Pengali", "Terpasang (US$)", "Sumber / status"],
                   [(nama_blok[b], a, n(fob), n(f, 2), n(fob * f), sb) for b, a, fob, f, sb in CAPEX_RINCI]))
    rows = []
    for lv in LEVEL:
        k3 = sum(capex_blok(b) for b in BLOK_LEVEL[lv] if b.startswith("K3"))
        rows.append((lv, n(capex_level(p, lv, s) / 1e3), n(k3 / 1e3), pct(p["kontingensi"], 0),
                     n(LUAS_M2[lv] * p["sewa_m2"] * 12 / p["kurs"] / 1e3, 1), n(tea(p, lv, s)["npv"] / 1e6, 2),
                     n(tea(p, lv, S_REAL)["npv"] / 1e6, 2)))
    L.append("\n" + tabel(["Level", "CAPEX total (US$ rb)", "di antaranya K3", "Kontingensi (sudah termasuk)",
                           "Sewa bangunan (US$ rb/th)", f"NPV pada {n(s, 1)} t", f"NPV pada {n(S_REAL, 1)} t"], rows))
    L.append(f"\nCAPEX termasuk pemisah dross (US${n(p['capex_pulih_a'])}) dan, untuk L1, langkah spesifikasi "
             f"(US${n(p['capex_spek_l1'])}). Pengali alat = landed 1,10–1,12 × instalasi 2,5–3,0 tanpa bangunan, "
             "karena bangunan disewa (OPEX). Harga alat dari listing dan katalog, bukan kuotasi: AACE Kelas 5 "
             "(−50%/+100% terhadap estimasi yang sudah memuat kontingensi). Kelas 4 baru sah setelah kuotasi vendor dan layout. "
             f"OPEX yang belum punya harga (krusibel tungku, oli pompa vakum ber-Pb sebagai limbah B3, APD, uji "
             f"emisi) dianggap tercakup biaya rawat {pct(p['rawat'], 0)} CAPEX/tahun dan anggaran K3 per level. "
             "Pemantauan Pb darah ~Rp100 rb/sampel, kecil terhadap anggaran K3.\n")

    L.append("## 5h. Uji payable produk, status limbah B3, dan pasar domestik\n")
    L.append("Ekspor paduan timah, skrap timah, dan timah batangan di bawah 99,9% Sn dilarang [@permendag6], jadi L1, L2, dan L3v "
             "hanya dapat dijual di dalam negeri. Produk yang tetap berstatus limbah B3 hanya boleh dibeli pemegang izin, "
             "sehingga payable turun. Tabel pertama memberi payable Sn minimum agar NPV = 0; tabel kedua menguji payable yang "
             "lebih rendah dari asumsi.\n")
    rows = []
    for lv in LEVEL:
        q = dict(p, x_sb=0.0003) if lv == "L3v" else p
        x_, y_ = payable_impas(q, lv, s), payable_impas(q, lv, S_REAL)
        rows.append((lv + (" (lolos spesifikasi)" if lv == "L3v" else ""), pct(LEVEL[lv]["pay_sn"], 0), pct(x_),
                     n((LEVEL[lv]["pay_sn"] - x_) * 100, 1), pct(y_) if y_ <= 0.995 else "tidak tercapai"))
    L.append(tabel(["Level", "Asumsi", f"Payable minimum pada {n(s, 1)} t", "Ruang turun (poin)",
                    f"Payable minimum pada {n(S_REAL, 1)} t"], rows))
    rows = []
    for lv, daftar in (("L1", (0.85, 0.80, 0.75, 0.65)), ("L2", (0.93, 0.90, 0.88, 0.85)), ("L3v", (0.98, 0.96, 0.95, 0.93)),
                       ("L3", (0.98, 0.96, 0.95, 0.93))):
        q = dict(p, x_sb=0.0003) if lv == "L3v" else p
        rows.append((lv, *[f"{pct(v, 0)}: {n(tea(dict(q, **{'d_pay_' + lv: v - LEVEL[lv]['pay_sn']}), lv, s)['npv'] / 1e6, 2)}"
                           for v in daftar]))
    L.append("\n" + tabel(["Level", "Asumsi", "Uji 1", "Uji 2", "Uji 3"], rows))
    L.append(f"\nIsi sel kedua: payable Sn dan NPV pada {n(s, 1)} t (US$ juta). L2 kehilangan kelayakannya hanya dengan "
             "beberapa poin penurunan, jadi kuotasi tertulis untuk kedua status (produk dan limbah B3) adalah gerbang "
             "pertama, bukan formalitas.\n")

    L.append("## 5i. Pengaruh pos konservatif, tingkat diskonto, dan kebutuhan kas\n")
    baru = {"S01": 15e3, "S2": 75.5e3, "S3": 10e3, "K3": 30e3}   # pos pendamping: pompa, utilitas, komisioning, scrubber
    lama = {lv: 1 - sum(v for b, v in baru.items() if b in BLOK_LEVEL[lv])
            / (capex_level(dict(p, kontingensi=0.0), lv, s)) for lv in LEVEL}
    langkah = [("Tanpa pos pendamping, Sb umpan 0,03%", lambda lv: dict(p, kontingensi=0.0, modal_kerja_bulan=1.0, l1_sn_target=0,
                                                            x_sb=0.0003, m_capex=lama[lv])),
               ("+ pos pendamping (pompa, utilitas, komisioning, scrubber)", lambda lv: dict(p, kontingensi=0.0, modal_kerja_bulan=1.0,
                                                                          l1_sn_target=0, x_sb=0.0003)),
               ("+ kontingensi 20%", lambda lv: dict(p, modal_kerja_bulan=1.0, l1_sn_target=0, x_sb=0.0003)),
               ("+ modal kerja 2 bulan", lambda lv: dict(p, l1_sn_target=0, x_sb=0.0003)),
               ("+ L1 diencerkan ke S-Pb55Sn45", lambda lv: dict(p, x_sb=0.0003)),
               ("+ Sb umpan 0,125% (base sekarang)", lambda lv: p)]
    L.append(tabel(["Langkah", *[f"NPV {lv}" for lv in LEVEL]],
                   [(nama, *[n(tea(g_(lv), lv, s)["npv"] / 1e6, 2) for lv in LEVEL]) for nama, g_ in langkah]))
    L.append(f"\nNPV dalam US$ juta pada {n(s, 1)} t.\n")
    L.append("**Tingkat diskonto.** Brief menetapkan 12%; perusahaan rintisan biasanya memakai tingkat lebih tinggi.\n")
    L.append(tabel(["Tingkat diskonto", *[f"NPV {lv} pada {n(s, 1)} t" for lv in LEVEL], f"NPV L1 pada {n(S_REAL, 1)} t"],
                   [(pct(w_, 0), *[n(tea(dict(p, wacc=w_), lv, s)["npv"] / 1e6, 2) for lv in LEVEL],
                     n(tea(dict(p, wacc=w_), "L1", S_REAL)["npv"] / 1e6, 2)) for w_ in (0.12, 0.15, 0.20)]))
    L.append("\n**Urutan pembangunan** (perhitungan bulanan dari awal konstruksi L1):\n")
    L.append(tabel(["Jalur", f"NPV pada {n(s, 1)} t (US$ juta)", "NPV pada 15 t (US$ juta)"],
                   [(nama, n(npv_bertahap(p, s, j_) / 1e6, 2), n(npv_bertahap(p, 15.0, j_) / 1e6, 2)) for nama, j_ in
                    (("Paket: L1 dan tungku S2 dipesan bersama", 0), ("Bertahap: S2 dipesan bulan ke-8", 8),
                     ("Bertahap: S2 dipesan bulan ke-20", 20))]))
    L.append("\nTungku S2 beroperasi 10 bulan setelah dipesan (fabrikasi, pengiriman, pemasangan, komisioning, SLO; asumsi).\n")
    L.append("\n**Kebutuhan kas sampai operasi** (US$ ribu):\n")
    f0, amd = 161e6 / p["kurs"], p["biaya_amdal"] / p["kurs"]
    rows = []
    for lv in ("L1", "L2"):
        r_ = tea(p, lv, s)
        tot_ = r_["capex"] + r_["wc"] + f0 + amd
        rows.append((lv, rb(f0), rb(amd), rb(r_["capex"]), rb(r_["wc"]), rb(tot_), pct(tot_ / 1.3e6, 0)))
    L.append(tabel(["Level", "Fase 0 (batas atas Lampiran L.2)", "Dokumen AMDAL", "CAPEX", "Modal kerja", "Total",
                    "Terhadap pendanaan US$1,3 juta"], rows))
    L.append("\nPendanaan Mei 2025 dialokasikan untuk pemisahan fisik [@remind2025], jadi kebutuhan ini adalah pendanaan baru. "
             "Tahapan L1 lalu L2 membagi kebutuhan itu, dan Fase 0 hanya memakai sebagian kecilnya.\n")

    L.append(f"## 6. Ambang p0: payable solder kasar saat ini di mana NPV = 0 ({n(s, 1)} t/bulan)\n")
    L.append(tabel(["Level", "Ambang p0 (dross dijual)", "Ambang p0 (dross B3)"],
                   [(lv, pct(ambang_p0(p, lv, s)), pct(ambang_p0(dict(p, dross_b3=1), lv, s))) for lv in LEVEL]))
    L.append("\nBila REMIND saat ini sudah menerima payable di atas ambang, level itu tidak layak pada skala ini.\n")
    L.append("**Selisih payable impas antarlevel.** Payable Sn 85/93/98% adalah asumsi tanpa kuotasi pembeli. "
             "Keunggulan satu level atas level lain hanya bertahan bila selisih payable-nya minimal sebesar ini:\n")
    rows = []
    for a, b in (("L1", "L2"), ("L2", "L3"), ("L2", "L3v")):
        rows.append((f"{b} vs {a}", f"{n((LEVEL[b]['pay_sn'] - LEVEL[a]['pay_sn']) * 100, 1)} poin",
                     *[f"{n(x * 100, 1)} poin" if x is not None else "tidak tercapai"
                       for x in (selisih_pay_impas(p, sk, a, b) for sk in (5, s, 15, 30))]))
    L.append(tabel(["Pasangan", "Selisih asumsi", "Impas pada 5 t", f"Impas pada {n(s, 1)} t", "Impas pada 15 t", "Impas pada 30 t"], rows))
    L.append("\nTidak tercapai = L3 butuh payable katode di atas 99,5% nilai Sn. Aturan keputusan: bangun tungku S2 "
             "hanya bila kuotasi tertulis pembeli untuk crude tin dan paduan L1 berselisih minimal sebesar angka impas "
             "pada skala operasi.\n")
    a1, r1 = ambang_payable_l1(p, S_REAL), pulih_min(p, "L1", S_REAL)
    gab = tea(dict(p, d_pay_L1=a1 - LEVEL["L1"]["pay_sn"], s1_pulih_a=r1), "L1", S_REAL)["npv"]
    kemiringan = {r: (ambang_payable_l1(dict(p, p0=0.65, s1_pulih_a=r), S_REAL) -
                      ambang_payable_l1(dict(p, p0=0.45, s1_pulih_a=r), S_REAL)) / 0.2 for r in (0.4, 0.8)}
    sel = lambda x: "–" if x is None else pct(x)
    L.append("**Gerbang G0 (L1): uji gabungan.** Bangun L1 bila NPV L1 ≥ 0 setelah semua data Fase 0 dimasukkan "
             "sekaligus: skala, p0 dari faktur, kuotasi paduan, pemulihan uji lab, harga dross, dan penawaran CAPEX. "
             f"Ambang yang dihitung satu per satu tidak boleh digabung dengan \"dan\". Pada {n(S_REAL, 1)} t, payable "
             f"paduan {pct(a1)} (ambang bila pemulihan {pct(p['s1_pulih_a'], 0)}) dan pemulihan {pct(r1, 0)} (ambang bila "
             f"payable {pct(LEVEL['L1']['pay_sn'], 0)}) bersama-sama memberi NPV L1 US${n(gab / 1e6, 2)} juta. Payable "
             "paduan juga tidak sejajar dengan p0: p0 dikalikan seluruh Sn umpan, sedangkan payable paduan hanya Sn yang "
             f"masuk paduan, sehingga tiap kenaikan p0 1 poin menuntut payable paduan naik {n(kemiringan[0.8], 2)} poin "
             f"pada pemulihan 80% dan {n(kemiringan[0.4], 2)} poin pada 40%. Pra-gerbang G0a menambahkan biaya dokumen "
             f"AMDAL yang belum dikeluarkan (asumsi tim Rp{n(p['biaya_amdal'] / 1e9, 2)} miliar): pada {n(S_REAL, 1)} t "
             f"dan pemulihan 80%, payable paduan minimum naik dari {pct(payable_l1_min(p, S_REAL, p['p0'], 0.8))} ke "
             f"{pct(payable_g0a_min(p, S_REAL, 0.8))}.\n")
    L.append(f"Tabel baca cepat: payable paduan L1 minimum (% nilai Sn; Pb dibayar {pct(LEVEL['L1']['pay_pb'], 0)} "
             "LME) menurut p0 dan pemulihan pemisah dross; parameter lain base. \"–\" = butuh payable di atas 99,5%.\n")
    pd_ = neraca(p, s)["paduan_S1"]
    fsn, fpb = pd_["sn"] / sum(pd_.values()), pd_["pb"] / sum(pd_.values())
    nilai_kg = lambda x: fsn * x * p["harga_sn"] / 1000 + fpb * LEVEL["L1"]["pay_pb"] * p["harga_pb"] / 1000
    L.append(f"Basis kuotasi: payable paduan = % nilai Sn di paduan, ditambah Pb dibayar "
             f"{pct(LEVEL['L1']['pay_pb'], 0)} LME. Ekuivalen per kg paduan L1 (Sn {pct(fsn)}, Pb {pct(fpb)}): payable "
             f"{pct(LEVEL['L1']['pay_sn'], 0)} = US${n(nilai_kg(LEVEL['L1']['pay_sn']), 2)}/kg paduan, dan tiap 1 poin "
             f"payable = US${n(fsn * 0.01 * p['harga_sn'] / 1000, 3)}/kg. Kuotasi per kg paduan tanpa kredit Pb "
             "terpisah dikonversi dengan angka ini sebelum dibaca pada tabel.\n")
    for sk in (S_REAL, s):
        for b3, lab in ((0, "dross dijual"), (1, "dross limbah B3 berbiaya")):
            L.append(f"**{n(sk, 1)} t solder/bulan, {lab}**\n")
            L.append(tabel(["Pemulihan dross \\ p0", *[pct(x, 0) for x in P0_GRID]],
                           [(pct(r, 0), *[sel(payable_l1_min(p, sk, x, r, b3)) for x in P0_GRID]) for r in PULIH_GRID]))
            L.append("")
    skala_g = (2.5, 3.0, S_REAL, 7.5, 15, 30)
    L.append(f"**Menurut skala** (p0 {pct(p['p0'], 0)}, dross dijual)\n")
    L.append(tabel(["Pemulihan dross \\ t solder/bulan", *[n(x, 1) for x in skala_g]],
                   [(pct(r, 0), *[sel(payable_l1_min(p, sk, p["p0"], r)) for sk in skala_g]) for r in (0.4, 0.6, 0.8)]))
    L.append(f"\nSkala minimum pada asumsi dasar (payable paduan {pct(LEVEL['L1']['pay_sn'], 0)}, pemulihan "
             f"{pct(p['s1_pulih_a'], 0)}): L1 {n(skala_min(p, 'L1'), 1)} t solder/bulan, L2 {n(skala_min(p, 'L2'), 1)} t.\n")
    L.append("**Gerbang G1 (L2): uji gabungan.** Bangun tungku S2 bila NPV L2 ≥ NPV L1 dengan kuotasi crude tin, "
             "kuotasi paduan, dan tekanan yang dijamin vendor dimasukkan bersama. Tabel: selisih payable crude tin − "
             f"paduan minimum (poin) menurut tekanan tungku (suhu maksimum {n(p['s2_t_maks'] - 273.15)} °C, asumsi) "
             "dan skala; parameter lain base.\n")
    skala_t = (S_REAL, 7.5, 15, 30)
    L.append(tabel(["Tekanan (Pa) \\ t solder/bulan", *[n(x, 1) for x in skala_t]],
                   [(n(tk, 1), *[(lambda d: "tidak tercapai" if d is None else n(d * 100, 1))(selisih_l2_min(p, sk, tk))
                                 for sk in skala_t]) for tk in TEKANAN_GRID]))
    L.append("\nSelisih dinyatakan setelah potongan Pb crude tin. Tekanan yang lebih buruk dikompensasi suhu sampai "
             "batas tungku; di atasnya Pb crude tin naik dan potongan pembeli bertambah. Karena itu kuotasi G1 harus untuk "
             "crude tin hasil uji distilasi pada tekanan yang dijamin vendor. Tidak tercapai = L2 butuh payable crude tin "
             "di atas 99,5% nilai Sn.\n")

    L.append("## 7. Titik silang skala (p0 base)\n")
    rows = []
    fmt = lambda x: n(x, 1) if x else "–"
    for a, b in (("L1", "L2"), ("L2", "L3"), ("L1", "L3"), ("L2", "L3v"), ("L3v", "L3")):
        x = silang_skala(p, a, b)
        rg = [silang_skala(dict(p, eksp_capex=e), a, b) for e in (0.5, 0.7)]
        rows.append((f"{b} melampaui {a}", n(x, 1) if x else "tidak dalam 0,5–500",
                     f"{fmt(rg[0])}–{fmt(rg[1])}", n(x * 40) if x else "–"))
    L.append(tabel(["Kondisi", "Skala (t solder/bulan)", "Rentang (eksponen CAPEX 0,5–0,7)",
                    "Setara board (t/bulan, yield 2,5%)"], rows))
    L.append("\nCAPEX S0–S1 dan S3 serta jumlah operator ikut skala (§1: eksp_capex, eksp_operator); tungku S2 "
             "tidak. Skala 7,5 t adalah skenario brief (300 t board/bulan). REMIND melaporkan ~175 t limbah "
             "elektronik/bulan semua jenis (§12), sehingga tonase board TV sebenarnya kemungkinan di bawah 300 t; pada skala di bawah "
             "titik silang L1–L2, model memilih L1.\n")
    gap = rec["L2"][0] - rec["L3"][0]
    L.append(f"\nTitik silang L2–L3 bergeser dengan p0 (§8) dan sangat peka terhadap "
             f"selisih recovery Sn L2 vs L3 (kini {n(gap * 100, 1)} poin):\n")
    for s3 in (0.985, 0.975, 0.96):
        x = silang_skala(dict(p, s3_sn_ke_katoda=s3), "L2", "L3")
        L.append(f"- Sn ke katode {pct(s3)}: L3 melampaui L2 di {n(x, 1) if x else '>500'} t solder/bulan.")
    L.append("")

    L.append("## 7b. Unsur minor yang tidak diukur brief (Ag, Sb, Bi, As)\n")
    rows = []
    for xa in (0.0, 0.0002, 0.0005, 0.0015, 0.003):
        pa = dict(p, x_ag=xa)
        kredit = neraca(pa, s)["slime_S3"]["ag"] * 12 * p["pay_ag_slime"] * p["harga_ag"]
        x = silang_skala(pa, "L2", "L3")
        rows.append((pct(xa, 2), n(kredit), n(tea(pa, "L3", s)["npv"] / 1e6, 2), terbaik(pa, s)[0],
                     n(x, 1) if x else "<0,5"))
    L.append(tabel(["Ag di umpan", "Kredit Ag slime L3 (US$/th)", f"NPV L3 pada {n(s, 1)} t (US$ juta)",
                     f"Level terbaik pada {n(s, 1)} t", "L3 melampaui L2 (t solder/bulan)"], rows))
    L.append(f"\nPada suhu desain, Ag tidak menguap di S2 [@us938] sehingga tetap di crude tin (L2, tidak dibayar) dan baru terpisah ke slime di S3. "
             f"Harga Ag US${n(p['harga_ag'])}/kg, payable slime {pct(p['pay_ag_slime'], 0)}. Kadar Ag menggeser titik "
             f"silang L2–L3, jadi assay Ag adalah informasi yang menentukan keputusan, bukan sekadar pelengkap. "
             f"Base {pct(p['x_ag'], 2)} berasal dari satu lot solder 60/40 bekas (179 ppm Ag [@ferrell1976]), yaitu solder bak "
             f"*wave soldering*, bukan solder board TV. Rasio Sn/Pb umpan tidak dapat menyingkirkan solder bebas timbal, karena "
             f"kehilangan Sn di hulu menurunkan rasio itu juga. Board TV setelah 2006 lazim memakai SAC305 (3% Ag), jadi "
             f"campuran kecil saja mengubah keputusan:\n")
    rows = []
    for fs_ in (0.0, 0.02, 0.05, 0.10):
        q = dict(p, x_ag=ag_sac(fs_))
        rows.append((pct(fs_, 0), pct(q["x_ag"], 2), *[n(tea(q, lv, s)["npv"] / 1e6, 2) for lv in ("L2", "L3")], terbaik(q, s)[0],
                     *[n(tea(q, lv, S_REAL)["npv"] / 1e6, 2) for lv in ("L1", "L3")], terbaik(q, S_REAL)[0],
                     "ya" if spek_l3v(dict(q, x_sb=0.0003))[2] else "tidak"))
    L.append(tabel(["Porsi SAC305 di solder umpan", "Ag umpan", f"NPV L2 pada {n(s, 1)} t", f"NPV L3 pada {n(s, 1)} t", "Terbaik",
                    f"NPV L1 pada {n(S_REAL, 1)} t", f"NPV L3 pada {n(S_REAL, 1)} t", "Terbaik",
                    "L3v lolos LME (Sb 0,03%)"], rows))
    L.append("\nData pembeda yang murah: assay Ag pada tiga sampel, dan pemilahan board menurut tahun produksi (sebelum atau "
             "sesudah 2006).\n")
    skala_ag = (2.5, 5, 7.5, 15, 30)
    L.append(tabel(["Skala (t solder/bulan)", *[n(sk, 1) for sk in skala_ag]],
                   [("Ag minimum agar L3 > L2", *[pct(a, 3) if a is not None else ">5%"
                                                   for a in (ambang_ag(p, sk) for sk in skala_ag)])]))
    L.append("\nAturan keputusan: assay Ag pada solder; bila kadarnya di atas ambang pada skala operasi, bangun S3 (L3); "
             "bila di bawah, berhenti di L2. Ambang dihitung pada p0 base.\n")
    kat, ump = nb["katoda_S3"]["sn"], sum(nb["umpan"].values())
    lolos_slime = 0.933
    ukur = {"Sb": "0,125% (2 lot)", "Bi": "<0,002–0,02%", "As": "tidak diukur"}
    prod_v = sum(nb["produk_L3v"].values())
    buang = {"Sb": p["vd2_sb_buang"], "Bi": 0.0, "As": 0.0}     # penyisihan di VD2 (Sb dari Metallo, lain tanpa kredit)
    # Fraksi yang tinggal di crude tin S2: Sb dipatok 1 (konservatif, sama dengan neraca); Bi dan As batas atas dari
    # turunan tabel Metallo VD1 (Bi 1-5%, As 20-60%; neraca paten tidak menutup) (riset putaran4)
    tinggal = {"Sb": 1.0, "Bi": 0.05, "As": 0.60}
    rows = [(u, pct(b, 3), pct(b * kat / (1 - lolos_slime) / tinggal[u] / ump, 2),
             pct(b * prod_v / ump / (1 - buang[u]) / tinggal[u], 3), pct(tinggal[u], 0), ukur[u])
            for u, b in (("Sb", 0.0005), ("Bi", 0.0003), ("As", 0.0003))]
    L.append(tabel(["Unsur", "Batas LME [@lme]", "Kadar maks. di umpan solder agar katode L3 lolos",
                    "Kadar maks. agar produk L3v lolos (Sb: 83% ke overhead VD2; Bi, As: tanpa penyisihan di VD2)",
                    "Tinggal di crude tin S2 (batas atas)", "Terukur di solder 60/40 bekas [@ferrell1976]"], rows))
    L.append("\nBi ikut Pb ke kondensat (β tinggi), jadi hanya ~1–5% Bi umpan yang tersisa di crude tin; As 20–60% "
             "(turunan tabel Metallo VD1, neraca paten tidak menutup, orde besar saja). Sb dipatok tinggal penuh "
             "seperti neraca. Akibatnya Bi bukan kendala L3v; Sb dan As tetap butuh assay.")
    L.append("\nL3v tidak punya slime: Sb, Bi, As, dan Ag yang tidak menguap di S2/VD2 tinggal di produk. Di Metallo, Sb "
             "ikut Sn di VD1 (residu 1,98% Sb) [@us022]. Jadi L3v hanya berlaku bila assay umpan di bawah kolom ini; "
             "bila di atas, L3 (elektrorefining) yang dipakai.\n")
    L.append(f"\nAsumsi konservatif: unsur tidak tersisih di S0–S2 dan {pct(lolos_slime, 1)} ke slime di S3 (batas bawah "
             "pada elektrorefining fluosilikat [@yang2025]; partisi pada elektrolit sulfat belum terverifikasi). Penguapan parsial Sb/As/Bi di "
             "S2 dan drossing S1 akan melonggarkan batas ini. Di atas batas, katode perlu elektrorefining dua tahap atau "
             "dijual di bawah spesifikasi LME. Rekomendasi: assay ICP-OES Ag, Sb, Bi, As pada tiga sampel solder.\n")

    L.append("## 8. Peta keputusan: level optimum per skala × p0\n")
    skala = (2.5, 5, 7.5, 15, 30, 60, 150)
    for judul, pp in (("Dross S1 dijual (base)", p), ("Dross S1 sebagai limbah B3", dict(p, dross_b3=1))):
        rows = []
        for x0 in (0.40, 0.50, 0.55, 0.65, 0.75, 0.85):
            row = [pct(x0, 0)]
            for sk in skala:
                lv, v = terbaik(dict(pp, p0=x0), sk)
                row.append(f"{lv} ({n(v / 1e6, 1)})" if lv != "L0" else "L0")
            rows.append(row)
        L.append(f"**{judul}**\n")
        L.append(tabel(["p0 \\ t solder/bulan", *[n(sk, 1) for sk in skala]], rows))
        L.append("")
    L.append("Isi sel: level dengan NPV tertinggi (NPV US$ juta). L0 = tidak ada level pemurnian yang layak.\n")

    lv_t = terbaik(p, s)[0]
    tetap = {"p0": p["p0"]}
    sampel = {}
    for i, sk in enumerate((s, S_REAL, 30.0)):
        mc, best, xs, ys = monte_carlo(sk, tetap=tetap)
        sampel[sk] = (xs, ys)
        rata = {lv: v["rata"] for lv, v in mc.items()}
        lv_r = max(rata, key=rata.get)
        L.append(f"## 9.{i + 1} Monte Carlo ({n(sk, 1)} t solder/bulan, p0 {pct(p['p0'], 0)}, 10.000 iterasi)\n")
        L.append(tabel(["Level", "NPV P10 (US$ juta)", "P50", "P90", "Rata-rata", "Peluang NPV > 0",
                        "Peluang jadi level terbaik"],
                       [(lv, n(m["p10"] / 1e6, 2), n(m["p50"] / 1e6, 2), n(m["p90"] / 1e6, 2), n(m["rata"] / 1e6, 2),
                         pct(m["p_layak"], 0), pct(best[lv], 0)) for lv, m in mc.items()]))
        L.append(f"\nPeluang tidak ada level layak (L0 terbaik): {pct(best['L0'], 0)}. Keputusan menurut rata-rata NPV: "
                 f"{lv_r if rata[lv_r] > 0 else 'L0 (tidak ada level dengan rata-rata positif)'}. p0 dipatok pada nilai "
                 "base karena REMIND membacanya dari faktur (kepekaan di §9.4); payable paduan 55–90%, jadi tidak pernah "
                 "di bawah p0. Sebaran input lain: segitiga, kecuali tekanan S2 (log-seragam 0,5–10 Pa), saling bebas.\n")

    L.append("## 9.4 Kepekaan terhadap p0 (4.000 iterasi per baris)\n")
    rows = []
    for lab, tt in [(pct(x, 0), {"p0": x}) for x in (0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70)] + \
            [("acak 40–90% (tanpa faktur)", None)]:
        isi = []
        for sk in (S_REAL, s):
            mc, best, _, ys = monte_carlo(sk, n=4000, tetap=tt)
            rata = {lv: v["rata"] for lv, v in mc.items()}
            lv_r = max(rata, key=rata.get)
            isi += [f"{lv_r} {n(rata[lv_r] / 1e6, 2)}" if rata[lv_r] > 0 else "L0", pct(best["L0"], 0),
                    n(evpi(list(ys.values())) / 1e3)]
        rows.append((lab, *isi))
    L.append(tabel(["p0", f"Keputusan rata-rata pada {n(S_REAL, 1)} t (US$ juta)", f"Peluang L0 pada {n(S_REAL, 1)} t",
                    f"EVPI pada {n(S_REAL, 1)} t (US$ rb)", f"Keputusan rata-rata pada {n(s, 1)} t (US$ juta)",
                    f"Peluang L0 pada {n(s, 1)} t", f"EVPI pada {n(s, 1)} t (US$ rb)"], rows))
    L.append("\nBaris terakhir memakai sebaran p0 segitiga 40–55–90%. Hasilnya mencerminkan "
             "pilihan sebaran itu, bukan ketidakpastian yang dihadapi REMIND, dan sebagian iterasinya membayar solder "
             "kasar lebih tinggi daripada paduan bersih.\n")

    (xa, ya), (xr, yr), (xb, yb) = sampel[s], sampel[S_REAL], sampel[30.0]
    beda = [b3 - b2 for b2, b3 in zip(yb["L2"], yb["L3"])]
    va, vr, vb = list(ya.values()), list(yr.values()), list(yb.values())
    L.append("## 9.5 Sensitivitas global (Sobol) dan nilai informasi (EVPI/EVPPI)\n")
    rows = sorted(((k, sobol1(xr[k], yr["L1"]), evppi(xr[k], vr), sobol1(xa[k], ya[lv_t]), evppi(xa[k], va),
                    sobol1(xb[k], beda), evppi(xb[k], vb)) for k in SEBARAN if k not in tetap), key=lambda r: -r[2])
    L.append(tabel(["Parameter", f"Sobol NPV L1 pada {n(S_REAL, 1)} t", f"EVPPI pada {n(S_REAL, 1)} t (US$)",
                    f"Sobol NPV {lv_t} pada {n(s, 1)} t", f"EVPPI pada {n(s, 1)} t (US$)", "Sobol ΔNPV L3−L2 pada 30 t",
                    "EVPPI pada 30 t (US$)"],
                   [(k, n(a_, 2), n(b_), n(c_, 2), n(d_), n(e_, 2), n(f_)) for k, a_, b_, c_, d_, e_, f_ in rows]))
    L.append(f"\nSobol = indeks Sobol orde-1 (S₁), porsi varians output yang dijelaskan parameter itu sendiri. EVPPI = kenaikan "
             f"harapan NPV bila nilai parameter itu diketahui pasti sebelum memilih level (L0–L3). EVPI semua parameter: "
             f"US${n(evpi(vr))} pada {n(S_REAL, 1)} t, US${n(evpi(va))} pada {n(s, 1)} t, US${n(evpi(vb))} pada 30 t. EVPPI tidak "
             f"aditif: jumlahnya dapat melebihi EVPI. Estimasi binning 20 bin dari sampel §9.1, §9.2, dan §9.3; parameter acak (dummy) "
             f"memberi EVPPI 0, jadi nilai > 0 bukan noise. Bila EVPPI kecil sementara indeks Sobol besar, parameter itu menentukan "
             f"besar NPV tetapi tidak mengubah keputusan level.\n")

    L.append("## 9.6 Nilai data Fase 0 (aturan gabungan)\n")
    rows = []
    for sk in (S_REAL, s):
        v = nilai_fase0(sk, *sampel[sk], tetap)
        rows.append((n(sk, 1), n(v["sekarang"] / 1e3), n(v["aturan"] / 1e3), n(v["sempurna"] / 1e3),
                     n(v["nilai"] / 1e3), pct(v["p_bangun"], 0), pct(v["p_rugi"], 0), pct(v["p_paket"], 0),
                     pct(v["p_rugi_paket"], 0)))
    L.append(tabel(["Skala (t/bulan)", "Bangun sekarang (US$ rb)", "Data Fase 0 lalu uji gabungan (US$ rb)",
                    "Informasi sempurna (US$ rb)", "Nilai data Fase 0 (US$ rb)", "Peluang membangun",
                    "Peluang rugi bila membangun", "Peluang jalur paket", "Peluang rugi jalur paket"], rows))
    L.append("\nHarapan NPV pada p0 base. Bangun sekarang = level dengan rata-rata NPV tertinggi (L0 bila semua negatif). "
             "Uji gabungan: besaran yang diukur di Fase 0 (" + ", ".join(LABEL_FASE0[k] for k in FASE0) + ") diketahui, parameter lain base, lalu "
             "dipilih level dengan NPV tertinggi bila positif. Peluang rugi sisa berasal dari besaran yang tidak diukur "
             "(harga Sn, OPEX, Sn di kondensat, dan lainnya). Nilai data Fase 0 adalah batas atas biaya Fase 0 yang masih "
             "menguntungkan. Jalur paket = NPV L1 < 0 tetapi level lain positif, sehingga L1 dan L2 (atau L3) "
             "diajukan sekaligus (Gambar 6.3, Lampiran L.1). Nilai data adalah batas atas, karena Fase 0 dianggap mengukur "
             "tanpa galat: pemulihan dari uji lab 50–100 kg disamakan dengan skala penuh, dan penawaran CAPEX dengan biaya "
             "akhir. Karena itu peluang rugi sisa adalah batas bawah.\n")

    L.append("## 9.7 Payable berkorelasi (4.000 iterasi per baris)\n")
    rows = []
    for rho in (0.0, 0.5, 0.9):
        isi = []
        for sk in (S_REAL, s):
            mc, best, _, ys = monte_carlo(sk, n=4000, tetap=tetap, rho=rho)
            rata = {lv: v["rata"] for lv, v in mc.items()}
            lv_r = max(rata, key=rata.get)
            isi += [f"{lv_r} {n(rata[lv_r] / 1e6, 2)}" if rata[lv_r] > 0 else "L0",
                    " / ".join(f"{lv} {pct(best[lv], 0)}" for lv in ("L0", *LEVEL)), n(evpi(list(ys.values())) / 1e3)]
        rows.append((n(rho, 1), *isi))
    L.append(tabel(["ρ payable", *[f"{c} pada {n(sk, 1)} t" for sk in (S_REAL, s)
                                   for c in ("Keputusan rata-rata (US$ juta)", "Peluang jadi terbaik", "EVPI (US$ rb)")]],
                   rows))
    L.append("\nGeser payable L1, L2, L3, dan L3v ditarik dengan kopula Gauss satu faktor pasar bersama (ρ = korelasi "
             "antar-level); sebaran marginal tetap sama dengan §9.1. ρ = 0 mereproduksi Monte Carlo §9.1–§9.2 "
             "(n berbeda). Korelasi tinggi meniru pasar yang melebarkan diskon semua produk bersama.\n")

    L.append("## 9.8 Harga Sn jangka panjang (4.000 iterasi per baris)\n")
    rows = []
    for nama, sb in HARGA_SN_SKENARIO:
        isi = []
        for sk in (S_REAL, s):
            mc, best, _, _ = monte_carlo(sk, n=4000, tetap=tetap, seb_ganti={"harga_sn": sb})
            rata = {lv: v["rata"] for lv, v in mc.items()}
            lv_r = max(rata, key=rata.get)
            isi += [f"{lv_r} {n(rata[lv_r] / 1e6, 2)}" if rata[lv_r] > 0 else "L0",
                    " / ".join(f"{lv} {pct(best[lv], 0)}" for lv in ("L0", *LEVEL))]
        rows.append((nama, f"{n(sb[0])} / {n(sb[1])} / {n(sb[2])}", *isi))
    L.append(tabel(["Sebaran harga Sn", "Min / modus / maks (US$/t)",
                    *[f"{c} pada {n(sk, 1)} t" for sk in (S_REAL, s)
                      for c in ("Keputusan rata-rata (US$ juta)", "Peluang jadi terbaik")]], rows))
    L.append("\nRata-rata tahunan Sn (IMF/FRED, cocok dengan World Bank Pink Sheet): 2016–2025 P10/P50/P90 = "
             "17.853/23.029/32.554 US$/t; 2021–2025 25.912–34.058; rata-rata Jan–Okt 2026 ~51 rb (bulanan "
             "maks. 55.360, Agu 2026) (audit/putaran4/riset_dross_harga.md). Harga brief US$40.825/t berada di "
             "antara rezim 2021–2025 dan 2026. Proyeksi World Bank meleset jauh (CMO Apr 2026: 2026 US$41 rb, "
             "realisasi ~51 rb), jadi tidak dipakai sebagai pusat sebaran. Harga impas per level ada di §5d.\n")

    for i, (lv_x, sk) in enumerate(((lv_t, s), ("L1", S_REAL))):
        L.append(f"## 10.{i + 1} Tornado NPV {lv_x} ({n(sk, 1)} t solder/bulan)\n")
        L.append(tabel(["Parameter", "Rendah", "Tinggi", "NPV rendah (US$ juta)", "NPV tinggi (US$ juta)", "Rentang"],
                       [(lab, nilai_asumsi(lo), nilai_asumsi(hi), n(a / 1e6, 2), n(b / 1e6, 2), n(abs(b - a) / 1e6, 2))
                        for lab, lo, hi, a, b in tornado(lv_x, sk) if abs(b - a) >= 5e3]))
        L.append("")
    L.append("Baris dengan rentang < US$0,01 juta tidak ditampilkan.\n")

    L.append("\n## 11. Validasi terhadap data independen\n")
    g = mivm.gamma(0.5, mivm.T0)
    e_s2 = en["S2 distilasi vakum"] / basis["S2 distilasi vakum"][1]
    e_s3 = en["S3 elektrorefining"] / basis["S3 elektrorefining"][1]
    e_s2k = e_s2 + kampanye(p, nb)["kwh_mulai"] / basis["S2 distilasi vakum"][1]
    tahan = nb["crude_S2"]["sn"] / nb["paduan_S1"]["sn"]
    yi = 0.9941 + (0.9760 - 0.9941) * (t_op - 1173) / 300   # direct yield terburuk (umpan A), linear terhadap T
    def status(x, lo, hi):
        return "dalam rentang" if lo <= x <= hi else f"{'di bawah' if x < lo else 'di atas'} rentang"

    def selisih(x, ref):
        return "sesuai (<0,1%)" if abs(x / ref - 1) < 0.001 else f"selisih {pct(x / ref - 1, 1)}"

    rows = [
        ("γ_Pb, γ_Sn (x_Pb 0,5; 1.050 K)", f"{n(g[0], 3)}; {n(g[1], 3)}", "1,514; 1,178",
         "Tabel 6 [@gao2018] (sumber parameter, bukan uji independen)", selisih(g[0], 1.514) + "; " + selisih(g[1], 1.178)),
        ("Pb residu, 982 °C & 1,2 Pa", pct(mivm.w_residu(1255.15, 1.2), 2), "0,6–10%", "[@us938]",
         status(mivm.w_residu(1255.15, 1.2), 0.006, 0.10) + " (model = kesetimbangan, batas bawah)"),
        ("Sn di kondensat Pb, skala lab", f"{pct(w_k, 3)} (Rayleigh); {pct(p['s2_sn_kondensat'], 3)} (dipakai)",
         "0,085–0,35% (1.173–1.273 K, 20 Pa)", "[@kong2012]",
         "batas bawah Monte Carlo 0,05%; nilai dipakai = data industri"),
        ("Sn di kondensat Pb, skala industri", pct(p["s2_sn_kondensat"], 3), "0,61–0,85%",
         "[@cn827] tahap 1, 20 t, 0,5 Pa, 1.100–1.150 °C (umpan Pb 65–67%, Sb 6–13%)",
         status(p["s2_sn_kondensat"], 0.0061, 0.0085) + "; Sb ikut menguap, batas atas Monte Carlo 1,1% mencakupnya"),
        ("Sn tertahan di residu S2 (direct yield)", f"{pct(tahan, 2)} pada {n(round(t_op))} K",
         f"99,41–99,99% pada 1.173 K; 97,60–97,80% pada 1.473 K; interpolasi {pct(yi, 1)} pada {n(round(t_op))} K",
         "[@pu2018] (crude tin 5% Pb, 80 g, 5 Pa)",
         f"{status(tahan, yi, 1.0)} {'ekstrapolasi' if t_op > 1473 else 'interpolasi'} (konservatif: umpan uji ber-As/Sb/Bi)"),
        ("Direct yield Sn S2, skala industri", pct(tahan, 2), "98,8–99,6% (tahap 1)",
         "[@cn827]", status(tahan, 0.988, 0.996)),
        ("Energi S2 (kWh/t paduan)", n(e_s2), "~600; 480–950",
         "[@jia2013] (η_vdf dikalibrasi ke sini, bukan uji independen); [@chmm]", selisih(e_s2, 600)),
        ("Energi S2 efektif dengan kampanye (kWh/t paduan)", n(e_s2k), "792–850; ≤950",
         "[@cn827]; [@chmm] (jam pemanasan = asumsi)", status(e_s2k, 792, 950)),
        ("Energi S3 (kWh/t katode)", n(e_s3), "180–220 DC",
         "[@mysteel] (elektrolit asam); V_sel dan CE dari [@gb50919], bukan dari pembanding ini",
         status(e_s3, 180, 220)),
    ]
    L.append(tabel(["Besaran", "Model", "Pembanding", "Sumber", "Status"], rows))
    L.append("\nCatatan [@pu2018]: angka 98,67% di abstraknya adalah kadar Sn residu, bukan recovery. Umpannya crude tin "
             "(5% Pb), bukan paduan ~50% Pb, dan uji skala 80 g; kehilangan Sn di sana termasuk penguapan bersama As/Sb/Bi. "
             "Model memakai Sn di kondensat dari data industri [@cn827]; dampak rentang lebar ada di tornado §10.\n")

    L.append("**Kepekaan terhadap angka pembanding lain**\n")
    e2_ref = e_s2 * p["eta_vdf"]   # kWh/t pada η = 1 untuk menghitung η setara
    skenario = [
        ("Base", {}),
        ("Energi S2 = 821 kWh/t (titik tengah paten dua tahap) alih-alih 600", {"eta_vdf": e2_ref / 821}),
        ("V_sel 0,30 V, CE 0,92 (151 kWh/t) alih-alih 0,35 V, 0,85", {"v_sel": 0.30, "ce_er": 0.92}),
        ("p0 = 60%", {"p0": 0.60}),
        ("p0 = 70%", {"p0": 0.70}),
        ("Tungku penjual 10 Pa (suhu dinaikkan untuk Pb 1%)", {"s2_p": 10.0}),
        ("Tungku penjual 30 Pa (suhu dibatasi 1.200 °C)", {"s2_p": 30.0}),
        ("Tungku 10 Pa tanpa menaikkan suhu (982 °C)", {"s2_p": 10.0, "s2_t_maks": 1255.15}),
    ]
    rows = []
    for lab, d in skenario:
        pp = dict(p, **d)
        x = silang_skala(pp, "L2", "L3")
        rows.append((lab, n(tea(pp, "L2", s)["npv"] / 1e6, 2), terbaik(pp, s)[0], n(x, 1) if x else "–"))
    L.append(tabel(["Skenario", f"NPV L2 pada {n(s, 1)} t (US$ juta)", f"Level terbaik pada {n(s, 1)} t",
                    "L3 melampaui L2 (t/bulan)"], rows))
    L.append("\nEnergi dan parameter elektrolisis menggeser NPV kurang dari US$0,05 juta dan tidak mengubah level "
             "terbaik. p0 menentukan apakah ada level yang layak (lihat §6 dan §8).\n")

    L.append("## 12. Konteks REMIND dan pasar\n")
    capex = {lv: capex_level(p, lv, s) for lv in LEVEL}
    L.append(tabel(["Fakta", "Nilai", "Implikasi ke model", "Sumber"], [
        ("Pendanaan REMIND (Mei 2025)", "US$1,3 juta",
         f"CAPEX L2 = {pct(capex['L2'] / 1.3e6, 0)}, L3 = {pct(capex['L3'] / 1.3e6, 0)} dari putaran itu",
         "[@remind2025]"),
        ("Rencana REMIND", "fasilitas pemurnian hidro- dan pirometalurgi dalam 1–3 tahun",
         "dana itu untuk pemisahan fisik; CAPEX L2–L3 butuh pendanaan tambahan yang memang direncanakan REMIND. "
         "Jendela 1–3 tahun dihitung sejak Mei 2025 (berakhir ~Mei 2028): pada jalur AMDAL, L1 beroperasi ~akhir 2028, "
         "di luar jendela; hanya jalur cepat (RKL-RPL rinci kawasan industri) yang masuk (Lampiran L.3)", "[@remind2025]"),
        ("Limbah elektronik diolah", "~3.500 t (Sep 2023–Mei 2025) ≈ 175 t/bulan, semua jenis; target 6.000 t pada "
         "akhir 2025 (≈357 t/bulan)",
         "laju historis ≈ 4,4 t solder/bulan bila semua board TV (porsi board menarik ke bawah); target 6.000 t setara "
         "≈ 8,9 t solder/bulan, di atas titik silang L1–L2 (§7)", "[@remind2025]"),
        ("Yield solder dari board", "2,5%, belum diukur di REMIND", "skala di §7–§8 dihitung untuk rentang lebar",
         "[@brief]"),
        ("Pembeli domestik", "kandidat: Stania (Batam), PT Timah Industri (Cilegon), PT Timah; Pb: PT Non Ferindo Utama (Tangerang); "
         "belum ada kuotasi tertulis",
         "p0 dan payable L1–L3 tetap asumsi; kuotasi adalah data pertama yang dicari", "asumsi tim"),
        ("Ekspor", "Permendag 6/2026 melarang ekspor paduan timah, skrap timah, dan timah batangan <99,9% Sn",
         "L1, L2, dan L3v hanya pasar domestik; solder ekspor wajib berbahan timah batangan ber-BPTB atau impor", "[@permendag6; @permendag5]"),
    ]))
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------------------
# 8. ANGKA NASKAH (dibaca paper/script/content.py; naskah tidak mengetik angka model dengan tangan)
# ---------------------------------------------------------------------------
S_REAL = 4.4   # t solder/bulan: ~175 t e-waste/bulan REMIND (semua jenis) x yield 2,5%, batas atas


def angka_naskah(mc=True):
    """Angka yang dikutip naskah, sudah diformat gaya Indonesia. Kunci = nama placeholder di content.py."""
    p = base()
    s = p["solder_t_bulan"]
    nb = neraca(p, s)
    rec = recovery(nb)
    sn0 = nb["umpan"]["sn"]
    crude = nb["crude_S2"]
    t = {lv: tea(p, lv, s) for lv in LEVEL}
    p0s, pb3 = dict(p, s1_pulih_skenario=0), dict(p, dross_b3=1)
    kp = kampanye(p, nb)
    en = energi(p, nb)
    e2 = (en["S2 distilasi vakum"] + kp["kwh_mulai"]) / (sum(nb["paduan_S1"].values()) * 12 / 1000)
    em = emisi(p, nb, "L2")
    a = {
        "skala": n(s, 1), "skala_real": n(S_REAL, 1),
        "rec_s0": pct((sn0 - nb["skim_S0"]["sn"]) / sn0), "rec_l1": pct(rec["L1"][0]), "rec_l2": pct(rec["L2"][0]),
        "rec_l3": pct(rec["L3"][0]), "rec_l2_tanpa": pct(recovery(neraca(p0s, s))["L2"][0]),
        "rec_l2_b": pct(recovery(neraca(dict(p, s1_pulih_skenario=2), s))["L2"][0]),
        "sn_l1": n(nb["paduan_S1"]["sn"] / sum(nb["paduan_S1"].values()) * 100, 1),
        "sn_crude": n(crude["sn"] / sum(crude.values()) * 100, 1),
        "pb_crude": n(crude["pb"] / sum(crude.values()) * 100, 1),
        "cu_crude": n(crude["cu"] / sum(crude.values()) * 100, 2),
        "cu_sisa_250": n(p["s1_cu_sisa"] * 100, 2), "cu_sisa_350": n(CALPHAD_S1[4][2] * 100, 2),
        "dross_sn_kg": n(nb["dross_S1"]["sn"]), "dross_sn_pct": pct(nb["dross_S1"]["sn"] / sn0),
        "dross_sn_kg_tanpa": n(neraca(p0s, s)["dross_S1"]["sn"]),
        "pulih_a": pct(p["s1_pulih_a"], 0), "pulih_base": pct(p["s1_dross_pulih"], 0),
        "t_s2": n(t_operasi(p) - 273.15), "p_s2": n(p["s2_p"], 1),
        "pb_mivm_metallo": n(mivm.w_residu(1255.15, 1.2) * 100, 2),
        "e_s2": n(e2), "kwh_t_sn": n(em["kwh_per_t_sn"]), "tco2_t_sn": n(em["tco2_per_t_sn"], 2),
        "logam_jual": pct(em["logam_jual"], 0),
        "listrik_pct": pct(em["kwh"] * p["tarif_listrik"] / p["kurs"] / (sn0 * 12 / 1000 * p["harga_sn"]), 1),
        "kredit_dross_kg": n(t["L2"]["pend_rinci"]["dross"] / 12 / sum(nb["dross_S1"].values()), 1),
        "pay_l1": pct(LEVEL["L1"]["pay_sn"], 0), "pay_l2": pct(LEVEL["L2"]["pay_sn"], 0),
        "pay_l3": pct(LEVEL["L3"]["pay_sn"], 0), "p0": pct(p["p0"], 0),
        "impas_pay": n(selisih_pay_impas(p, s) * 100, 1),
        "x12": n(silang_skala(p, "L1", "L2"), 1), "x23": n(silang_skala(p, "L2", "L3"), 0),
        "n_param": str(len(SEBARAN) - 1), "biaya_b3": n(p["biaya_b3"]),   # p0 dipatok di Monte Carlo
        "turun_b3": n((ambang_p0(p, "L2", s) - ambang_p0(pb3, "L2", s)) * 100, 1),
        "ag_ambang": pct(ambang_ag(p, s) or 0, 3),
        "ag_ambang_real": pct(ambang_ag(p, S_REAL) or 0, 3),
        "pay_g0a_real_80": pct(payable_g0a_min(p, S_REAL, 0.8)),          # Lampiran L.1 (G0a)
        "npv0_real_l1_lo": n(npv_bulan0(p, "L1", S_REAL, 1e9) / 1e6, 2),
        "npv0_real_l1_hi": n(npv_bulan0(p, "L1", S_REAL, 0.3e9) / 1e6, 2),
        "pay_l1_min": pct(ambang_payable_l1(p, s)), "pay_l1_min_real": pct(ambang_payable_l1(p, S_REAL)),
        "sel_l1_min": n((ambang_payable_l1(p, s) - p["p0"]) * 100, 1),
        "sel_l1_min_real": n((ambang_payable_l1(p, S_REAL) - p["p0"]) * 100, 1),
        "pulih_min_l1_real": pct(pulih_min(p, "L1", S_REAL) or 0, 0),
        "pulih_min_l1": pct(pulih_min(p, "L1", s) or 0, 0),
        "skala_min_l1": n(skala_min(p, "L1"), 1),
        "sn_kondensat": pct(s2_kondisi(p)[2], 2), "t_s2_maks": n(p["s2_t_maks"] - 273.15),
        "t_s2_10pa": n(s2_kondisi(dict(p, s2_p=10))[0] - 273.15),
        "npv_l2_10pa": n(tea(dict(p, s2_p=10), "L2", s)["npv"] / 1e6, 2),
        "npv_l2_10pa_982": n(tea(dict(p, s2_p=10, s2_t_maks=1255.15), "L2", s)["npv"] / 1e6, 2),
    }
    r1 = pulih_min(p, "L1", S_REAL)
    a |= {"pay_g0_real_40": pct(payable_l1_min(p, S_REAL, p["p0"], 0.4)),
          "pay_g0_real_80": pct(payable_l1_min(p, S_REAL, p["p0"], 0.8)),
          "pay_g0_real_b3_80": pct(payable_l1_min(p, S_REAL, p["p0"], 0.8, 1)),
          "gab_npv_real": n(tea(dict(p, d_pay_L1=ambang_payable_l1(p, S_REAL) - LEVEL["L1"]["pay_sn"], s1_pulih_a=r1),
                                "L1", S_REAL)["npv"] / 1e6, 2)}
    for sk, tk, k in ((S_REAL, 1.2, "sel_l2_real_12"), (s, 10.0, "sel_l2_10"), (s, 30.0, "sel_l2_30")):
        d = selisih_l2_min(p, sk, tk)
        a[k] = "tidak tercapai" if d is None else n(d * 100, 1)
    pm = tekanan_maks(p, s)
    a["p_maks"] = "–" if pm is None else (">100" if pm >= 100 else n(pm, 1))
    for lv in LEVEL:
        r, k = t[lv], lv.lower()
        a |= {f"capex_{k}": n(r["capex"] / 1e3), f"npv_{k}": n(r["npv"] / 1e6, 2), f"irr_{k}": pct(irr(r["cf"]), 0),
              f"pb_{k}": n(r["payback"], 1) if r["payback"] else "–", f"dpend_{k}": n((r["pend"] - r["pend_0"]) / 1e3),
              f"opex_{k}": n(r["opex"] / 1e3), f"opex_tetap_{k}": n(opex_tetap(p, lv, s) / 1e3),
              f"opex_var_{k}": n((r["opex"] - opex_tetap(p, lv, s)) / 1e3),
              f"kg_{k}": n(r["opex_per_kg"], 2), f"lev_{k}": n(r["biaya_level_per_kg"], 2),
              f"ambang_{k}": pct(ambang_p0(p, lv, s)), f"ambang_b3_{k}": pct(ambang_p0(pb3, lv, s)),
              f"npv_b3_{k}": n(tea(pb3, lv, s)["npv"] / 1e6, 2),
              f"npv_tanpa_{k}": n(tea(p0s, lv, s)["npv"] / 1e6, 2),
              f"npv_real_{k}": n(tea(p, lv, S_REAL)["npv"] / 1e6, 2),
              f"ambang_real_{k}": pct(ambang_p0(p, lv, S_REAL)),
              f"ambang_real_b3_{k}": pct(ambang_p0(pb3, lv, S_REAL))}
    a["dnpv_12"] = n((t["L2"]["npv"] - t["L1"]["npv"]) / 1e6, 2)
    a["dnpv_23"] = n((t["L3"]["npv"] - t["L2"]["npv"]) / 1e6, 2)
    a["terbaik"], a["terbaik_real"] = terbaik(p, s)[0], terbaik(p, S_REAL)[0]
    # neraca residu (Lampiran K) dan jadwal masa naik produksi (Lampiran L)
    for k in ("umpan", "skim_S0", "dross_S1", "kondensat_S2", "slime_S3"):
        a[f"m_{k.lower()}"], a[f"pbm_{k.lower()}"] = n(sum(nb[k].values())), n(nb[k]["pb"])
    a["pb_ke_kondensat"] = pct(nb["kondensat_S2"]["pb"] / nb["umpan"]["pb"])
    a["pb_sisa"] = n(nb["umpan"]["pb"] - nb["kondensat_S2"]["pb"])
    a |= {f"ramp_{lv.lower()}": pct(LEVEL[lv]["ramp1"], 0) for lv in LEVEL}
    a["utilisasi"] = pct(kp["utilisasi"], 1)
    if mc:
        tetap = {"p0": p["p0"]}
        _, best, xs, npv = monte_carlo(s, tetap=tetap)
        a |= {f"mc_{k.lower()}": pct(v, 0) for k, v in best.items()}
        rata = {lv: statistics.fmean(npv[lv]) for lv in LEVEL}
        a |= {f"mc_rata_{lv.lower()}": n(v / 1e6, 2) for lv, v in rata.items()}
        a["mc_terbaik_rata"] = max(rata, key=rata.get) if max(rata.values()) > 0 else "L0"
        ys = [npv[lv] for lv in LEVEL]
        a["evpi"] = n(evpi(ys) / 1e3)
        v = nilai_fase0(s, xs, npv, tetap)
        a |= {"nilai_f0": n(v["nilai"] / 1e3), "p_rugi_f0": pct(v["p_rugi"], 0),
              "f0_sekarang": n(v["sekarang"] / 1e3), "f0_aturan": n(v["aturan"] / 1e3),
              "f0_sempurna": n(v["sempurna"] / 1e3)}         # Gambar 5b
        mr, br, xr, nr = monte_carlo(S_REAL, tetap=tetap)
        a |= {"mc_real_l0": pct(br["L0"], 0), "mc_real_rata_l1": n(mr["L1"]["rata"] / 1e6, 2),
              "mc_real_med_l1": n(mr["L1"]["p50"] / 1e6, 2), "mc_real_layak_l1": pct(mr["L1"]["p_layak"], 0),
              "evpi_real": n(evpi([nr[lv] for lv in LEVEL]) / 1e3)}
        # EVPPI pada skala historis, untuk urutan data Fase 0 (Lampiran L.2)
        a |= {f"evppi_real_{k.lower()}": n(evppi(xr[k], [nr[lv] for lv in LEVEL]) / 1e3)
              for k in ("d_pay_L1", "m_capex", "pay_dross_sn", "s1_pulih_a", "d_pay_L2", "s1_terbawa")}
        v = nilai_fase0(S_REAL, xr, nr, tetap)
        a |= {"f0_sekarang_real": n(v["sekarang"] / 1e3), "f0_aturan_real": n(v["aturan"] / 1e3),
              "f0_sempurna_real": n(v["sempurna"] / 1e3)}
        a |= {"nilai_f0_real": n(v["nilai"] / 1e3), "p_rugi_f0_real": pct(v["p_rugi"], 0),
              "p_paket_f0_real": pct(v["p_paket"], 0), "p_rugi_paket_f0_real": pct(v["p_rugi_paket"], 0)}
        # kepekaan p0 pada skala historis (sama dengan Lampiran I.4: 4.000 iterasi per baris)
        for x in (0.50, 0.60):
            mc_x, best_x, _, _ = monte_carlo(S_REAL, n=4000, tetap={"p0": x})
            rata_x = {lv: v["rata"] for lv, v in mc_x.items()}
            lv_x = max(rata_x, key=rata_x.get)
            a[f"p0s{round(x * 100)}_real_kep"] = f"{lv_x} US${n(rata_x[lv_x] / 1e6, 2)} juta" if rata_x[lv_x] > 0 else "L0"
            a[f"p0s{round(x * 100)}_real_l0"] = pct(best_x["L0"], 0)
    return a


if __name__ == "__main__":
    cek()
    out = Path(__file__).with_name("output_case02.md")
    out.write_text(laporan(), encoding="utf-8")
    import json
    a = angka_naskah()
    # Uji: angka JSON = fungsi model (sampel kunci penentu keputusan)
    p, s = base(), base()["solder_t_bulan"]
    assert a["npv_l2"] == n(tea(p, "L2", s)["npv"] / 1e6, 2) and a["ambang_l2"] == pct(ambang_p0(p, "L2", s))
    assert a["x12"] == n(silang_skala(p, "L1", "L2"), 1) and a["rec_l2"] == pct(recovery(neraca(p, s))["L2"][0])
    out.with_name("angka_naskah.json").write_text(json.dumps(a, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"OK: self-check lolos, hasil ditulis ke {out}")
