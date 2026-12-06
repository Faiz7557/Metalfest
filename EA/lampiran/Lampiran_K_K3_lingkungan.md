# Lampiran K. Keselamatan, Kesehatan Kerja (K3) dan Lingkungan

Basis: rute S0–S3, 7,5 t solder kasar/bulan. Nomor aliran (①–⑧) mengikuti diagram alir lengkap di Lampiran B. Semua angka massa berasal dari neraca massa Lampiran B.

## K.1 Dasar regulasi

| Aspek | Regulasi | Ketentuan yang dipakai | Status cek |
|---|---|---|---|
| Paparan kimia di tempat kerja | Permenaker 5/2018, Lampiran III (NAB Faktor Kimia) | "Timbal hitam dan persenyawaan": NAB 0,05 mg/m³, notasi A3 (karsinogen pada hewan). Efek kritis: gangguan saraf pusat dan tepi, efek hematologi | dibaca langsung dari lampiran (Berita Negara 2018 No. 567, hlm. 114) |
| Pemantauan biologis | Permenaker 5/2018, Lampiran IV (Indeks Pajanan Biologi) | Lead (CAS 7439-92-1) dalam darah, sampel kapan saja: 30 µg/100 ml | dibaca langsung (hlm. 122) |
| Pembanding internasional | OSHA 29 CFR 1910.1025 | PEL 50 µg/m³ (TWA 8 jam). Action level 30 µg/m³. Pekerja dipindahkan bila Pb darah ≥60 µg/100 g, atau rata-rata ≥50 µg/100 g. Kembali bekerja setelah dua uji berturut-turut <40 µg/100 g | terverifikasi |
| Baku mutu emisi (pembanding terketat) | Permen LH 4/2014, Lampiran III-B (peleburan timah, kegiatan baru) | Partikulat 150; SO₂ 800; NOₓ 750; NH₃ 0,5; HCl 5; Sn 5; Pb 5; TVOC 5 mg/Nm³; opasitas 20%. Kondisi 25 °C, 1 atm, dikoreksi O₂ 10% | dibaca langsung |
| Baku mutu emisi (mineral lain) | Permen LH 4/2014, Lampiran V | Pb 12; Sb 8; As 8; Cd 8; partikel 350 mg/m³ | dibaca langsung |
| Pengelolaan limbah B3 | PP 22/2021 (Lampiran IX) dan Permen LHK 6/2021 | Solder dari papan sirkuit berasal dari limbah elektronik (kode B107d). Penyimpanan di TPS LB3, pengangkutan dengan manifest elektronik, penyerahan hanya ke pihak berizin | kode dari literatur; perlu dikonfirmasi saat persetujuan teknis |
| Sistem manajemen K3 | PP 50/2012 (SMK3) | Kebijakan K3, identifikasi bahaya, pemantauan, audit | – |

**Catatan cakupan.**
- Permen LH 4/2014 berlaku untuk pengolahan bijih tambang, bukan untuk pemurnian logam sekunder.
- Untuk "jenis kegiatan lain", Pasal 26 peraturan itu merujuk Kepmen LH 13/1995 Lampiran V-B. Lampiran tersebut tidak berhasil kami unduh.
- Karena itu desain memakai angka terketat yang sudah terverifikasi: **Pb 5 mg/Nm³ dan partikulat 150 mg/Nm³** (peleburan timah, kegiatan baru).
- Baku mutu final ditetapkan dalam persetujuan teknis emisi.

## K.2 Register bahaya per unit

Pengendalian mengikuti hierarki berikut:
- E = eliminasi/substitusi
- R = rekayasa
- A = administratif
- P = alat pelindung diri (APD)

| Unit | Bahaya utama | Akibat | Pengendalian |
|---|---|---|---|
| Penerimaan dan penyimpanan solder ① | Debu Pb dan oksida Pb di permukaan solder | Paparan Pb lewat tangan ke mulut dan lewat inhalasi | R: lantai kedap dan dibersihkan basah; gudang tertutup. A: larangan makan, minum, dan merokok di area produksi; ruang ganti bersih dan kotor dipisah. P: sarung tangan; respirator P100 saat menangani curah |
| S0 liquation (~250–350 °C) ② | Fume Pb/Sn; percikan logam cair | Inhalasi fume; luka bakar | R: kap hisap lokal (LEV) di atas kettle, disalurkan ke baghouse. A: logam cair hanya dipindahkan dengan ladel yang sudah dikeringkan dan dipanaskan dahulu. P: pakaian aluminized, pelindung wajah, sepatu metatarsal |
| S1 drossing (~250 °C, Cu₆Sn₅ lalu NaOH + S) ③ | Fume Pb; SO₂/H₂S dari penambahan sulfur; NaOH kaustik; dross panas | Iritasi saluran napas; luka bakar kimia | R: LEV + baghouse; sulfur ditambahkan bertahap di bawah kap; dross didinginkan di wadah logam tertutup. A: SOP dosis reagen; eyewash dan safety shower di area kettle. P: goggle kimia, sarung tangan tahan basa |
| S2 tungku vakum (~1.244 °C, 2 Pa) ⑤ | Uap Pb di dalam sistem tertutup; suhu sangat tinggi; implosi vakum; listrik padam saat proses | Paparan Pb saat membuka tungku dan memanen kondensat; luka bakar; kerusakan alat | E: distilasi berlangsung dalam ruang vakum tertutup, jadi tidak ada fume Pb terbuka. R: kondensor menangkap uap Pb; filter di buangan pompa vakum; interlock pintu (tidak bisa dibuka di atas ~200 °C); UPS untuk kontrol dan pendingin. A: tungku dibuka hanya setelah dingin, mengikuti jadwal kampanye (Lampiran E, 3 kampanye/bulan); dua operator tetap terlatih untuk S2. P: respirator P100 saat memanen kondensat |
| S3 elektrorefining (sulfat, 0,35 V) ⑦⑧ | Elektrolit H₂SO₄; kabut asam; arus DC besar; slime mengandung PbSO₄ | Luka bakar kimia; iritasi; sengatan listrik; paparan Pb dari slime | R: sel tertutup dengan penghisap kabut asam; busbar berpelindung; tanggul penahan tumpahan 110% volume elektrolit. A: LOTO saat mengangkat katoda; slime ditangani dalam keadaan basah. P: apron dan sarung tangan tahan asam, pelindung wajah |
| Semua unit | Air bertemu logam cair | Ledakan uap | A: semua alat, ladel, dan cetakan dikeringkan dan dipanaskan dahulu. R: atap di atas area logam cair kedap bocor; tidak ada saluran air di bawah kettle |

## K.3 Pemantauan paparan Pb

| Pemantauan | Batas | Tindakan internal yang diusulkan |
|---|---|---|
| Udara zona napas (sampling personal 8 jam) | NAB 0,05 mg/m³ (Permenaker 5/2018) | Pada ≥50% NAB, setara action level OSHA 30 µg/m³: perbaiki LEV dan wajibkan respirator. Di atas NAB: hentikan unit sampai LEV diperbaiki |
| Pb darah | IPB 30 µg/100 ml (Permenaker 5/2018) | Uji baseline sebelum mulai bekerja, lalu uji berkala. Pekerja dengan Pb darah ≥30 µg/100 ml dipindahkan dari area Pb. Batas ini lebih ketat dari batas pemindahan OSHA (≥60, atau rata-rata ≥50) |
| Emisi cerobong baghouse | Pb 5 mg/Nm³; partikulat 150 mg/Nm³ | Uji isokinetik saat commissioning, lalu berkala sesuai persetujuan teknis |

Anggaran K3 dan B3 sudah masuk OPEX tetap model (Lampiran F):

| Level | K3 (US$/tahun) | B3 (US$/tahun) |
|---|---|---|
| L1 | 6 rb | 9 rb |
| L2 | 6 rb | 9 rb |
| L3 | 9 rb | 12 rb |

- Anggaran K3 mencakup uji Pb darah, sampling udara, dan APD.
- Menurut tornado Lampiran I, mengubah pengali OPEX tetap dari 0,8 ke 1,3 hanya menggeser NPV L2 antara US$1,43 dan 1,60 juta.
- Jadi, menggandakan anggaran K3 tidak mengubah keputusan level.

## K.4 Aliran residu dan tujuannya (7,5 t solder/bulan)

Setiap aliran keluar dirancang menjadi produk atau umpan smelter lain, bukan limbah yang ditimbun.

| No | Aliran | kg/bulan | Pb (kg/bulan) | Karakter | Tujuan | Status |
|---|---|---|---|---|---|---|
| ② | Skim S0 (Al, Fe, sebagian Sn-Pb) | 890 | 27 | padat, mengandung Pb | Peleburan Al sekunder atau pengolah B3 berizin | B3, dengan manifest |
| ③ | Dross S1 (Cu₆Sn₅ + oksida) | 786 | 18 | padat, Sn 47% | Smelter Cu/Sn; di model dihitung kredit Sn 40% | B3, sebagai bahan baku smelter |
| ⑤ | Kondensat Pb (~99% Pb) | 2.951 | 2.929 | logam | Smelter Pb sekunder atau pabrik aki berizin | produk (payable 70%) |
| ⑧ | Slime anoda S3 (PbSO₄, Ag, Sn) | 111 | 29 (≈42 kg PbSO₄) | padat basah | Refiner logam mulia/Pb | B3, dengan manifest |
| – | Debu baghouse (oksida Pb/Sn) | tidak dimodelkan | – | serbuk halus, mengandung Pb | Dikembalikan ke kettle S0 | daur ulang internal |
| – | Bleed elektrolit S3 | kecil | – | larutan asam mengandung Sn/Pb | Dinetralkan. Endapan dikirim bersama slime ⑧, filtrat ke IPAL | air limbah; baku mutu ditetapkan di persetujuan teknis |
| – | Kantong filter bekas, APD terkontaminasi, majun | kecil | – | padat terkontaminasi Pb | Pengolah B3 berizin | B3 |

Neraca Pb:
- Pb masuk lewat solder ①: 3.003 kg/bulan.
- Pb keluar sebagai kondensat ⑤ yang dijual: 2.929 kg/bulan (97,5%).
- Sisanya, 74 kg/bulan, keluar lewat aliran ②, ③, dan ⑧. Semuanya diserahkan ke pihak berizin.
- Tidak ada Pb yang dibuang ke tanah atau air.

## K.5 Keadaan darurat

| Skenario | Respons |
|---|---|
| Tumpahan logam cair | Kosongkan area. Biarkan logam membeku, lalu angkat setelah dingin. Gunakan pasir kering, jangan air |
| Kebakaran di area kettle | Pakai APAR kelas D atau serbuk kering. Jangan mengarahkan hidran air ke logam cair |
| Listrik padam saat distilasi S2 | Katup vakum menutup otomatis (fail-safe). Tungku mendingin dalam keadaan tertutup, lalu kampanye diulang. Uap Pb tidak terlepas ke udara |
| Tumpahan elektrolit H₂SO₄ | Tanggul 110% menahan tumpahan. Netralkan dengan kapur. Endapan diserahkan sebagai B3 |
| Pekerja terpapar (Pb darah ≥30 µg/100 ml) | Pindahkan pekerja dari area Pb. Audit LEV dan praktik higiene. Uji ulang sesuai jadwal dokter perusahaan |

## K.6 Implikasi ke keputusan

1. **S2 vakum menurunkan paparan Pb.** Di S2, Pb dipisahkan di dalam sistem tertutup. Alternatifnya, misalnya fluxing atau oksidasi Pb di udara terbuka, menghasilkan fume dan slag Pb jauh lebih banyak. Jadi K3 menjadi alasan tambahan memilih L2, di luar alasan ekonomi.
2. **Perizinan ada di jalur kritis.** Kettle tidak boleh beroperasi sebelum persetujuan teknis emisi dan izin TPS LB3 terbit. Karena itu perizinan dijadwalkan di Fase 0 Lampiran L.
3. **Data yang belum ada.** Debit gas dan kadar Pb di inlet baghouse belum diketahui. Keduanya diukur saat commissioning L1, lalu dipakai untuk menentukan ukuran baghouse bersama S0–S1 sebelum S2 dibangun.
