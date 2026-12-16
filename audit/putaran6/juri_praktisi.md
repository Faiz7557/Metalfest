# Penilaian Juri Praktisi, Full Paper Case 02 (IRIS x GMBB)

Sudut pandang: manajer operasi peleburan sekunder. Dasar: PDF naskah (teks, gambar 6.3 dan 7.1 dilihat langsung), brief Case 02, model/output_case02.md.

## 1. Skor

| Kriteria | Bobot | Skor |
|---|---|---|
| Format dan sistematika | 4 | 3,5 |
| Bahasa dan terminologi | 3 | 2,6 |
| Keterbacaan | 3 | 2,5 |
| Identifikasi masalah | 15 | 13,0 |
| Ketepatan teknis | 20 | 16,5 |
| Inovasi | 15 | 12,0 |
| Data, referensi, asumsi | 10 | 7,5 |
| Kelayakan dan implementasi | 15 | 10,5 |
| Keberlanjutan | 10 | 7,5 |
| Koherensi | 5 | 3,5 |
| **Total** | **100** | **79,1** |

Kuat: asumsi jujur diberi label, gerbang dan nilai informasi, Pb dan B3 serius. Lemah: kelayakan dijalankan (staf, jadwal S2, CAPEX tak lengkap, Fase 0 belum utuh).

## 2. Temuan

| ID | Lokasi | Tingkat | Temuan, bukti, perbaikan |
|---|---|---|---|
| PR-01 | Bab 4.4, 4.5; Lamp. A.1, E.2-E.3 | Mayor | Kampanye S2 "sekitar 13 jam, dua shift" (belum termasuk pendinginan sebelum tungku dibuka), tetapi hanya 2 operator S2 tetap (L2: 6 operator, 1 supervisor), tanpa pengganti cuti atau pekerja yang dipindah karena Pb darah ≥30. Lamp. E.2 sendiri: kru bersama 17 jam melanggar PP 35/2021. Kejar 7,6 t "1,3 hari" mengandaikan ±30 jam tungku panas nonstop. Perbaikan: jadwal tiap kampanye per shift, hitung 4 operator S2 plus relief, kejar-ulang ≥3-4 hari kalender. |
| PR-02 | Bab 8.2 poin 3, Lamp. L.1 | Mayor | NPV 0,40 juta dihitung dengan L2 langsung (Lamp. F.2: CAPEX 532 di tahun 0), padahal rute yang direkomendasikan adalah L1, G1, lalu L2 (S2 baru bulan 26-32). NPV jalur bertahap tidak dilaporkan; Monte Carlo 7,5 t memberi L1 rata-rata −0,13. Perbaikan: hitung dan tampilkan NPV jalur G0-G1-G2. |
| PR-03 | Lamp. L.1 (S2 bulan 26-32) | Mayor | Enam bulan untuk memesan, memfabrikasi, mengirim dari luar negeri, memasang, komisioning, dan SLO tungku vakum baru; kettle sederhana L1 saja butuh 5 bulan (18-23). G1 diputuskan dari 3 bulan data L1. Perbaikan: 9-12 bulan, geser G2 dan jendela Mei 2028. |
| PR-04 | Tabel 5.1, Lamp. M.1 | Mayor | CAPEX tak lengkap terhadap syarat naskah sendiri: scrubber alkali (Tabel 7.4, K.2), UPS dan interlock S2, detektor gas, sirkuit air pendingin tungku/pompa, katrol kettle dan kompresor (K.1), alat sweating skim (s0_sweating 70%) tidak ada di M.1. Perbaikan: tambah baris, jangan "dititip" ke kontingensi 20%. |
| PR-05 | Lamp. M.1 | Mayor | Tungku S2 6 t/hari dihargai US$50 rb FOB dari listing (x3,3 = 165 rb). Rentang +100% tidak menutup ekor 3-4x. Tornado: CAPEX x2 membuat NPV L2 −0,18. Perbaikan: sajikan titik impas pengali CAPEX dan syarat penawaran vendor di G1. |
| PR-06 | Rek. 2, Bab 5.7 vs Tabel 6.4, Lamp. L.2 | Mayor | Uji tungku pembongkar 2x2 (nilai US$222 rb, rekomendasi 2) tidak ada di langkah Fase 0 maupun biayanya (produksi terganggu). K.6 menyebut TCLP dan fluks "di 0d", tetapi 0d tidak memuatnya. Sampel B3 ke lab kampus tanpa penerima berizin: Rp5-10 juta hanya "pengiriman". 0b bergantung pada tungku vakum domestik yang belum terbukti ada. "6 bulan, US$3-7 ribu" belum utuh. |
| PR-07 | Bab 1.5 vs 5.1, 7.3, 8.2 poin 4 | Mayor | Batas sistem "di lokasi REMIND", tetapi OPEX memuat sewa bangunan dan jadwal 2028 hanya tercapai di kawasan industri baru. Izin lokasi baru, angkut umpan B3, dan sewa di muka tidak masuk kebutuhan kas US$733 rb. Perbaikan: putuskan lokasi, samakan Bab 1.5, K.1, M.1. |
| PR-08 | Bab 5.4 vs Lamp. J.2, L.1 | Mayor | Teks: "6.000 t per tahun setara 8,9 t solder/bulan". Itu salah: 6.000 t/tahun = 500 t/bulan = 12,5 t. Lamp. J.2: 357 t/bulan adalah laju tambahan (2.500 t dalam 7 bulan) untuk mencapai 6.000 t kumulatif akhir 2025. Laju historis 175 t/bulan (4,4 t) membuat L0 menang 73%. |
| PR-09 | Tabel 5.2, Lamp. F.1, E.3, L.3 | Minor | Modal kerja dipatok 2 bulan pendapatan L0 (US$73 rb/bulan), padahal piutang L2 ±US$105 rb/bulan; kekurangan ±US$30 rb. Timbunan 6 minggu (US$101 rb) dan pilot S3 tidak masuk kas. Perbaikan: modal kerja pada pendapatan level dan tambahkan cadangan kas. |
| PR-10 | Tabel 7.5, K.4 | Minor | Skim S0 890 kg/bulan dan dross L1 diserahkan dengan manifes, tetapi biaya B3 di model hanya dross S1 (kode baris 718). Perbaikan: tambahkan ±US$3 rb/tahun. |
| PR-11 | Gambar 6.3 | Minor | Kotak G0 memuat ambang L2 (p0 <~61%, Sn >27,5 rb) tergabung, padahal G0 = NPV L1 (60,3%; 23,4 rb) dan Bab 6.6 melarang menggabung ambang. G0a tidak digambar. |
| PR-12 | Lamp. L.2 vs A.1, F.1 | Minor | Kredit dross US$2,5/kg (L.2) vs 2,4 (A.1, F.1). Kredit berbasis lapak AS untuk dross oksida. |
| PR-13 | Lamp. A.1 | Minor | Tabel CAPEX L1/L2/L3/L3v 120/320/620/370 rb dan "ditambah di Lamp. F" tidak cocok dengan Tabel 5.1 (261/532/811/615). Perbaikan: ganti dengan nilai rinci. |

## 3. Penelusuran angka (14 butir)

Cocok:
1. 3.253 kg Sn, 39,0 t, US$1,59 juta (Bab 1).
2. Perolehan 79,8% = 2.596/3.253 (Tabel 4.1).
3. 94% Pb = 2.824/3.003.
4. CAPEX L2 532 = 283+160+89 (Tabel 5.1 sama dengan Lamp. M.1).
5. NPV 0,40, IRR 23%, payback 4,1 sama dengan arus kas F.2.
6. Listrik 73.016 kWh = 12.285+39.130+21.600, US$4.454 (E.1).
7. Kas 733 = 7+36+532+158 (N.4).
8. Nilai Fase 0 98 = 253−155; peluang rugi 28% = 100−72 (I.6, Tabel 6.1).
9. Fase 0 Rp58-131 juta = US$3,2-7,2 rb.
10. EVPPI Tabel 6.3 sama dengan I.5.

Tidak cocok:
11. 8,9 t/bulan (PR-08).
12. Harga impas L3v 27.651 / 45.164 (Tabel 5.5) vs 33.428 / 54.600 (F.4, tanpa label kasus).
13. EVPI 7,5 t: 124 (Bab 6.4, I.5) vs 118 (I.4, I.7).
14. L3v 99,87 (Tabel 4.2, 4.3) vs 99,88 (Tabel 4.1, B.1, B.3); L3 "≥99,9" vs 99,95 (N.1). N.1 juga menyebut L3v optimum di 7,5 t, bertentangan dengan rekomendasi berhenti di L2.

## 4. Tiga pertanyaan tersulit

1. Pemisah dross (aset US$12,5 rb, asumsi) menentukan kelayakan (tanpa itu NPV −0,03). Dasarnya paten 2003 untuk dross oksida; Cu6Sn5 pada 250 °C berupa bubur. Bukti apa yang ada bahwa 80% tercapai, dan apa rencananya bila hanya 40%?
2. Tungku tray 6 t/hari dijalankan batch 1,8 t, 36 siklus panas-dingin per tahun, 3% utilisasi, dengan harga listing. Siapa vendor yang menjamin tekanan, suhu, luas, dan umur elemen pada pola ini, dan berapa NPV bila CAPEX 3x?
3. Pembeli crude tin berstatus B3, hanya domestik: bukti apa untuk payable 93%, padahal NPV nol pada 85%? Bagaimana G0 diputuskan tanpa satu kuotasi pun?
