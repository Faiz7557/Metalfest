# Audit sitasi Extended Abstract Case 02

Status file: SELESAI (enam langkah). Tanggal cek: 6 Des 2026.
Naskah yang diaudit: `paper/script/content.py` (dict PUSTAKA; terhitung 16 entri, brief audit menyebut 17). Tidak ada file project yang diubah selain file ini. Tidak ada yang diperbaiki.

Tingkat temuan: FATAL (bisa dibaca sebagai pemalsuan referensi), BESAR, SEDANG, KECIL.

Hasil pokok:
- Tidak ada referensi fiktif. Ke-16 entri ada; 15 dicek ke sumber primer, 1 (brief panitia) hanya ke salinan lokal.
- FATAL menurut definisi brief (sumber jelas tidak mendukung klaim): B1, bagian "Pb mengendap sebagai PbSO4" pada elektrorefining sulfat. Sumbernya (yang2025) asli, tetapi memakai fluosilikat dan Pb ikut ke katoda. Bagian "Ag dan Cu masuk slime" di kalimat yang sama didukung.
- BESAR: B2, B3, B9, B10, C1. B9 berbatasan dengan FATAL: sumber menulis kebalikan dari kata "mendekati ideal".
- Metadata salah atau tidak lengkap pada 5 entri: lme (judul), us938, us709, yang2025 (nama dipotong), cn827 (tanpa nama).

## A. Ringkasan per entri

| Kunci | Status metadata | Status dukungan klaim | Yang dibuka |
|---|---|---|---|
| brief | tidak bisa dicek ke web (dokumen panitia); isi cocok dengan `KNOWLEDGE_BASE_ECC.md` 199-224 | DIDUKUNG (angka brief) | file lokal saja |
| lme | METADATA SALAH (judul) | DIDUKUNG untuk batas 99,85%; DIDUKUNG SEBAGIAN untuk "≥99,9% sesuai BS EN 610" | PDF LME, teks penuh 2 halaman |
| kong2012 | TERVERIFIKASI (Crossref, Springer) | DIDUKUNG SEBAGIAN: "satu fasa cair" ya, "mendekati ideal" tidak (B9) | abstrak; teks penuh berbayar |
| gao2018 | TERVERIFIKASI (Crossref, PDF) | TIDAK DIDUKUNG untuk "mendekati ideal" (B9, sumber menulis kebalikannya); DIDUKUNG untuk MIVM, ~99% Pb di uap, rasio tekanan uap (B12) | teks penuh 7 hlm |
| us938 | METADATA SALAH (penemu tidak lengkap) | DIDUKUNG SEBAGIAN (batas Cu bukan 0,1%) | Google Patents, 100 rb dari 218 rb karakter |
| cn827 | METADATA TIDAK LENGKAP (tanpa penemu/pemegang) | DIDUKUNG SEBAGIAN (lihat B) | Google Patents, teks penuh terjemahan |
| us709 | METADATA SALAH (penemu tidak lengkap) | DIDUKUNG SEBAGIAN | Google Patents, teks penuh |
| yang2025 | METADATA SALAH (2 penulis hilang) | SUMBER MEMBAHAS SISTEM LAIN (fluosilikat, bukan sulfat) | Crossref + teks penuh Europe PMC |
| pycalphad | TERVERIFIKASI (Crossref) | DIDUKUNG (sitasi perangkat) | metadata saja |
| nist | TERVERIFIKASI, URL mengalihkan ke halaman induk | DIDUKUNG | halaman NIST + header file TDB |
| tao2000 | TERVERIFIKASI, nomor terbitan tidak ditulis | TIDAK BISA DICEK langsung; DIDUKUNG lewat judul dan rujukan Gao [19] (B12) | metadata saja |
| pu2018 | TERVERIFIKASI (Crossref, J-STAGE) | DIDUKUNG SEBAGIAN: angka benar, kondisi tidak cocok dengan S2 (B10) | teks penuh |
| pp22 | TERVERIFIKASI (BPK); nomor Lembaran Negara tidak ditulis | DIDUKUNG secara umum (B14) | halaman metadata BPK saja |
| permenlh4 | TERVERIFIKASI | DIDUKUNG (angka), cakupan peraturan berbeda (B13) | PDF BN, batang tubuh + Lampiran III-V |
| permenaker5 | TERVERIFIKASI | DIDUKUNG (B13) | PDF BN, hlm. 114 dan 122 |
| adie2017 | TERVERIFIKASI (Crossref, PubMed) | TIDAK DIDUKUNG oleh abstrak; teks penuh tidak terakses | abstrak PubMed |

## B. Temuan yang sudah pasti

### B1. [FATAL untuk bagian PbSO4/sulfat; referensinya sendiri asli] yang2025 dipakai untuk sistem elektrolit yang berbeda
- Kalimat naskah (2.1): "Terakhir, S3 melarutkan anoda *crude tin*: Pb mengendap sebagai PbSO4, Ag dan Cu masuk slime, dan Sn terdeposit di katoda [@yang2025]." Abstrak naskah menyebut S3 "elektrorefining sulfat".
- Sumber: Yang dkk. 2025 memakai elektrolit asam fluosilikat (H2SiF6), umpan solder kasar (bukan crude tin), dan Pb ikut terdeposit di katoda: "81.2% of Sn and 75.2% of Pb were deposited on the cathode". Kata "PbSO4" tidak muncul sama sekali di teks penuh; "sulfate" hanya muncul di daftar pustaka artikel itu.
- Yang didukung: ">93.3% of Sb, Bi, Ag, Cu, and As were enriched in the anode slime" (Ag dan Cu ke slime).
- Yang tidak didukung, malah berlawanan: Pb mengendap sebagai PbSO4; produk katoda berupa Sn (di sumber: Sn+Pb).
- Dibuka: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12429588/fullTextXML (teks penuh). Halaman MDPI https://www.mdpi.com/1996-1944/18/17/4122 menolak (403).
- Catatan: `model/output_case02.md` §7b sendiri sudah menulis "partisi sulfat belum terverifikasi". Naskah tidak membawa peringatan itu.

### B2. [BESAR] adie2017 tidak menyatakan klaim yang ditempelkan
- Kalimat naskah (3.4): "Base case memakai Ag 0,02% karena pada PCB TV Ag sebagian besar ada di komponen, bukan di solder [@adie2017]."
- Abstrak Adie dkk.: Ag 0,0215 ± 0,0068% adalah kadar pada PCB TV CRT utuh (10 sampel komposit, 1980-2005). Soal letak Ag, abstrak hanya menulis "The decreases in Ag and Cu compositions could possibly be associated with thinner layers of these metals in newer model products". Tidak ada pernyataan "sebagian besar di komponen, bukan di solder".
- Di catatan riset (`komposisi_solder_papan_tv.md` §2) pernyataan "Ag terkonsentrasi di komponen" berasal dari cuplikan pencarian artikel lain yang atribusinya ditandai belum terverifikasi. Angka 0,02% untuk solder berasal dari USBM RI 8169 (179 ppm), yang tidak masuk PUSTAKA.
- Risiko: pembaca yang membuka Adie akan menemukan 0,0215% untuk papan utuh, lalu membaca "0,02%" naskah sebagai salah pindah basis.
- Dibuka: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=27673726&rettype=abstract&retmode=text (abstrak saja). Teks penuh Taylor & Francis berbayar, tidak terbaca.

### B3. [BESAR] "Pb dari 51% ke ~1% dalam satu langkah" tidak ada di kedua paten yang disitasi
- Kalimat naskah (2.1): "Distilasi vakum dipilih karena menurunkan Pb dari 51% ke ~1% dalam satu langkah tanpa reagen, berlangsung tertutup, dan sudah dipakai industri untuk paduan Sn-Pb [@cn827; @us709]."
- CN101570827B: satu tahap (0,5 Pa, 1.100-1.150 °C, 20 menit) memberi crude tin Pb 2,94% dan 3,3% dari umpan Pb 65-67%. Pb 0,028-0,035% baru tercapai setelah tungku kedua (0,1 Pa, 1.200-1.250 °C).
- US 9.540.709: Contoh 2 (umpan 70% Sn) memberi timah dengan Pb 5-7%; Contoh 3 (umpan 95% Sn) memberi Pb ≤0,001%. Tidak ada contoh ~50% Pb menjadi ~1% dalam satu lintasan. Paten ini juga tidak menyebut suhu proses.
- Angka ~1% satu langkah adalah hasil model tim (MIVM + koreksi ΔT), bukan data sumber. Bagian "tanpa reagen, tertutup" didukung. "Sudah dipakai industri" hanya tersirat (kapasitas 20-30 t/hari; CN827 menulis rute "in suitability for industrialized production").
- Dibuka: https://patents.google.com/patent/CN101570827B/en dan https://patents.google.com/patent/US9540709B2/en (teks penuh).
- Pembanding dari luar PUSTAKA (uraian D1): Jia, Yang, Liu 2013 melaporkan uji industri satu lintasan 77,99% Pb menjadi 8% Pb; ~1,3% Pb hanya tercapai pada uji skala kecil. Jadi "~1% dalam satu langkah" pada skala industri tidak didukung sumber mana pun yang saya buka.

### B4. [SEDANG] us938: batas Cu bukan 0,1%
- Kalimat naskah (2.1): "Cu, Ni, Fe, Zn, dan Al harus ≤0,1% sebelum distilasi karena intermetaliknya menyumbat tungku vakum [@us938]."
- Paten: Ni, Fe, Zn, Al masing-masing "at most 0.10% wt". Cu: abstrak "from 1-5000 ppm of copper", deskripsi "at most 4500 ppm wt of copper" (0,45-0,5%), dengan batas pilihan yang lebih rendah. Alasan intermetalik dan penyumbatan didukung ("may adhere to the distillation equipment", "blocking the equipment").
- Tidak konsisten di dalam naskah: Tabel 1 menulis Cu sisa S1 0,16% dan teks 3.1 menulis crude tin Cu 0,35%. Keduanya di atas 0,1% yang diklaim wajib, tetapi di bawah 0,45% yang sebenarnya tertulis di paten.
- Dibuka: https://patents.google.com/patent/US11839938B2/en (100 rb karakter pertama dari 218 rb; klaim tidak terbaca lengkap).

### B5. [SEDANG] Penulis/penemu dipotong tanpa "dkk."
- yang2025: Crossref dan Europe PMC mencatat 8 penulis: Y. Yang, Z. Wang, X. Wang, W. Xu, H. Yuan, Q. Liu, R. Xu, L. Yang. PUSTAKA menulis 6 nama dengan "dan" sebelum nama terakhir, seolah lengkap.
- us938: 7 penemu (K. Govaerts, P. Lemmens, K. Mannaerts, J. D. A. Goris, Y. De Visscher, C. Geenen, B. Coletti). PUSTAKA menulis 4.
- us709: 8 penemu (B. Yang, B. Su, J. Pan, W. Tang, W. Chen, Z. Fan, W. Li, M. Li). PUSTAKA menulis 4.
- cn827: 8 penemu (Dai Weiping, Su Bin, Cao Jinsong, Yang Bin, Liu Dachun, Ma Wenhui, Chen Wei, Li Gui; pemegang awal Kunming Dingbang Technology Co., Ltd., kini Kunming Diboo Technology). PUSTAKA tidak menulis penemu maupun pemegang.

### B6. [SEDANG] cn827: "data pabrik" / "data industri", "kondensat ~99% Pb"
- Naskah menyebut contoh paten sebagai "data pabrik dua tahap" (2.2) dan "data industri" (3.1). Sumbernya contoh perwujudan paten dengan umpan 20 t; paten menyebut rute "cocok untuk produksi industri", bukan laporan operasi pabrik.
- "Pb terkumpul sebagai kondensat ~99% Pb ... [@gao2018; @cn827]": di CN827 timbal kasar tahap 1 berisi Sn 0,85% + Sb 7,81% (Contoh 1) dan Sn 0,61% + Sb 17,2% (Contoh 2), jadi Pb sekitar 82-91%. Angka ~99% didukung Gao 2018 untuk biner Pb-Sn (B12), tidak oleh CN827; ia hanya berlaku bila umpan bebas Sb, dan Sb tidak diukur di brief.
- Yang didukung: Sn di timbal kasar 0,85% dan 0,61% (rata-rata 0,73%); kondisi 0,5 Pa/1.100-1.150 °C dan 0,1 Pa/1.200-1.250 °C; "Average current drain is 792KWh/t" dan "850KWh/t". Paten tidak menyebut basis per ton umpan atau produk, dan angka itu untuk dua tungku berurutan, sedangkan naskah membandingkannya dengan S2 satu tahap (906 kWh/t, di luar rentang 792-850).

### B7. [KECIL-SEDANG] lme
- Judul dokumen yang sebenarnya: "Special Contract Rules for Tin" ("Quality: Tin and Tin Alloys – Ingot Tin, BS EN 610:1996 (Grade Designation 99.85)"). Judul di PUSTAKA ("Tin: chemical composition (BS EN 610)") tidak ada di dokumen. Tanpa tahun, tanpa tanggal akses.
- Batas terbaca: Sn 99,85 min; Pb 0,050; Cu 0,050; Sb 0,050; As 0,030; Bi 0,030; Fe 0,010; Al, Cd, Zn 0,0010; total 0,150. Klaim Tabel 1 dan "Sb, Bi, As dibatasi" DIDUKUNG.
- "L3 katoda ≥99,9% Sn sesuai BS EN 610 [@lme]": dokumen LME hanya memuat grade 99,85. Grade 99,90 tidak ada di sumber ini.
- URL hidup (HTTP 200, PDF 2 halaman): https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf

### B8. [KECIL] nist, tao2000
- nist: `NIST-solder.tdb` ada; header: "Compiled by Ursula R. Kattner, NIST ... Last update: 04-Aug-2017". Cocok. URL di PUSTAKA (https://www.metallurgy.nist.gov/phase/solder/) berisi meta-refresh ke halaman induk /phase/; halaman yang benar https://www.metallurgy.nist.gov/phase/solder/solder.html. Tanpa tanggal akses.
- Validasi "eutektik Sn-0,9Cu (0,89% Cu pada 227 °C)": halaman NIST Cu-Sn menulis L -> Cu6Sn5 + (Sn) pada 226,8 °C, cairan 0,89% Cu. Cocok, tetapi ini database yang sama dengan yang dipakai, jadi cek konsistensi, bukan validasi independen.
- tao2000: Crossref vol. 363, no. 1-2, hlm. 105-113, Nov 2000. PUSTAKA tidak menulis "no. 1-2".

### B9. [BESAR] "larutan cair satu fasa yang mendekati ideal" berlawanan dengan gao2018
- Kalimat naskah (1): "Sn dan Pb tetap tercampur karena keduanya membentuk larutan cair satu fasa yang mendekati ideal [@kong2012; @gao2018]."
- Gao dkk. 2018, hlm. 246: "As the liquid phase is not an ideal solution, in order to make the VLE calculation method suitable for the non-ideal solution, the γ was introduced". Tabel 5: koefisien aktivitas pengenceran tak hingga Pb-Sn pada 1.050 K = 2,195 dan 6,816. Tabel 6: γ_Pb 2,04 pada x_Pb 0,1; γ_Sn 3,46 pada x_Sn 0,1. Itu deviasi positif yang jelas, bukan "mendekati ideal".
- Kong dkk. 2012 (abstrak): hanya menyebut koefisien aktivitas dihitung dengan MIVM dan hasil distilasi; tidak ada pernyataan soal keidealan.
- Yang didukung: satu fasa cair yang tercampur penuh (diagram VLE Gambar 3a Gao; seluruh rentang komposisi dimodelkan sebagai satu cairan). Yang tidak: kata "mendekati ideal". Catatan riset tim (`case02_rute_pemurnian.md` §1) menandai pernyataan ini "[textbook, no URL]", bukan dari kedua sumber.
- Dibuka: PDF Gao 2018 teks penuh 7 halaman (https://scindeks-clanci.ceon.rs/data/pdf/1450-5339/2018/1450-53391802243G.pdf; doiserbia.nb.rs menolak koneksi); abstrak Kong di https://link.springer.com/article/10.1007/s11663-012-9726-3 (teks penuh berbayar).

### B10. [BESAR] pu2018 dikutip pada suhu yang bukan suhu operasi S2
- Kalimat naskah (3.1): "... suhu operasi realistis ~1.244 °C. ... *direct yield* Sn 99,4–99,99% pada 900 °C [@pu2018] konsisten dengan recovery S2."
- Angka benar: Pu dkk. menulis "When the temperature is 1173 K, the direct yields of tin are 99.41%(A) and 99.99%(B)" (5 Pa, 15 menit, 80 g).
- Tetapi sumber yang sama menulis yield turun dengan suhu: 97,92% dan 98,29% pada 1.473 K (15 menit), 97,60% dan 97,80% pada 1.473 K (35 menit), 93,82% dan 95,02% pada 1.573 K, karena "the volatile tin can no longer be ignored". Suhu operasi S2 naskah (1.244 °C = 1.517 K) berada di antara 1.473 dan 1.573 K. Pada rentang itu Pu memberi sekitar 94-98%, di bawah retensi model 99,25% (`output_case02.md` §11 sendiri mencatat interpolasi 97,3%).
- Umpan Pu: crude tin 92-93% Sn, Pb 5,2-5,3% (Tabel 1), skala 80 g. Bukan paduan ~50% Pb.
- Jadi angka dikutip tepat, tetapi dipilih pada kondisi yang menguntungkan dan tidak sama dengan kondisi yang diklaim. Pembaca yang membuka sumber akan melihat angka pada suhu operasi lebih rendah.
- Dibuka: https://www.jstage.jst.go.jp/article/matertrans/59/2/59_M2017303/_html/-char/en (teks penuh).

### B11. [SEDANG] Kong 2012 salah dibaca di tabel asumsi dan validasi (Lampiran A, C, J)
- `output_case02.md` §1, §3b, §11 menulis "Kong 2012 (lab): 0,052–0,085% Sn di kondensat".
- Abstrak Kong: 0,052% adalah prediksi model pada 1.273 K; 0,085% adalah hasil eksperimen pada 1.173 K. Hasil eksperimen sebenarnya 0,085% (1.173 K), 0,18% (1.223 K), 0,35% (1.273 K), pada 20 Pa dan 20 menit. Prediksi model 0,008%, 0,022%, 0,052%.
- Rentang "0,052–0,085% (lab)" mencampur satu angka model dengan satu angka eksperimen. Rentang eksperimen yang benar 0,085–0,35%. Dampak ke hasil kecil (nilai dipakai 0,73% dari CN827), tetapi angka itu tercetak di lampiran dengan atribusi yang keliru.

### B12. Hasil cek isi yang bersih
- gao2018: Tabel 5 (parameter B, Z), Tabel 6 (γ_Pb 1,514; γ_Sn 1,178 pada x 0,5) dan Tabel 9 (konstanta tekanan uap, dikutip Gao dari Dai & Yang 2000) cocok dengan yang dipakai model. Data VLE diukur pada 2 Pa, 1.057-1.227 K; fasa uap 99,5-99,7% mol Pb, jadi "kondensat ~99% Pb" DIDUKUNG oleh Gao. Rasio tekanan uap Pb/Sn dari konstanta Tabel 9 pada 1.517 K ≈ 2.940/1,37 ≈ 2.100 (hitungan saya), jadi "~2.000 kali pada suhu operasi" DIDUKUNG sebagai hitungan turunan. Pada 989 °C rasionya sekitar 13.000.
- tao2000: judul sesuai; Gao 2018 merujuknya (ref. [19]) sebagai sumber MIVM. Abstrak dan teks Tao tidak terbaca (ScienceDirect 403, OpenAlex/Semantic Scholar tanpa abstrak). Status klaim "MIVM": DIDUKUNG lewat judul dan rujukan Gao, bukan dari pembacaan langsung.
- pu2018: lihat B10.

### B13. permenaker5 dan permenlh4: TERVERIFIKASI, angka cocok
- permenaker5: Berita Negara 2018 No. 567, "Peraturan Menteri Ketenagakerjaan Nomor 5 Tahun 2018 tentang Keselamatan dan Kesehatan Kerja Lingkungan Kerja". Judul dan nomor BN cocok. Hlm. 114 (hasil pindai, saya baca sebagai gambar): "Timbal hitam dan persenyawaan ... 0,05; A3 ... Gangguan syaraf pusat dan tepi, Efek hematologi". Hlm. 122: "24. Lead, 7439-92-1, Lead, Darah, kapan saja, 30 µg/100 ml". Klaim NAB 0,05 mg/m³ dan Pb darah 30 µg/100 ml DIDUKUNG.
- permenlh4: Berita Negara 2014 No. 1535, "Peraturan Menteri Lingkungan Hidup Republik Indonesia Nomor 4 Tahun 2014 tentang Baku Mutu Emisi Sumber Tidak Bergerak bagi Usaha dan/atau Kegiatan Pertambangan". Cocok. Lampiran III-B (peleburan timah): Partikulat 150; SO2 800; NOx 750; NH3 0,5; HCl 5; Sn 5; Pb 5; TVOC 5 mg/Nm³; opasitas 20%. Lampiran III-A: Pb 5, partikulat 250. Lampiran V: Pb 12, Sb 8, As 8, Cd 8, partikel 350. Semua angka Lampiran K cocok.
- [KECIL-SEDANG] Cakupan: peraturan ini untuk "pengolahan bijih timah" dalam kegiatan pertambangan (Pasal 4 dan 6), bukan pemurnian logam sekunder. Lampiran K sudah menulis catatan itu; kalimat di naskah utama ("target emisi Pb 5 mg/Nm³ [@permenlh4]") tidak. Kata "target" menolong, tetapi pembaca bisa mengira angka itu baku mutu yang berlaku bagi unit ini.
- Dibuka: https://peraturan.go.id/files/bn567-2018.pdf (260 hlm; batang tubuh teks, lampiran pindai; hlm. 114 dan 122 dibaca) dan https://peraturan.go.id/files/bn1535-2014.pdf (34 hlm; batang tubuh teks + gambar Lampiran III, IV, V dibaca).

### B14. pp22: TERVERIFIKASI
- "Peraturan Pemerintah Nomor 22 Tahun 2021 tentang Penyelenggaraan Perlindungan dan Pengelolaan Lingkungan Hidup", ditetapkan dan diundangkan 2 Feb 2021, LN 2021 No. 32, TLN No. 6634, status berlaku. Judul di PUSTAKA cocok.
- Klaim naskah (3.5): dross, slag, dan debu "diserahkan ke pengelola limbah B3 berizin [@pp22]". PP ini memuat pengelolaan limbah B3 (Bab VII) termasuk kewajiban penyerahan ke pengelola berizin. DIDUKUNG secara umum; pasal dan kode limbah tidak saya baca (Lampiran K menulis kode B107d "dari literatur", bukan dari pembacaan Lampiran IX PP).
- [KECIL] PUSTAKA tidak menulis nomor Lembaran Negara, sedangkan dua Permen menulis nomor Berita Negara.
- Dibuka: https://peraturan.bpk.go.id/Details/161852/pp-no-22-tahun-2021 (halaman metadata saja; batang tubuh dan lampiran tidak dibuka).

## C. Langkah 3: klaim faktual atau angka di 4 halaman isi yang tidak bersitasi

Hanya klaim yang bukan hasil model dan bukan dari brief. Kutipan dari `paper/script/content.py`.

| No | Kalimat naskah | Asal angka sebenarnya | Tingkat |
|---|---|---|---|
| C1 | (3.2) "Emisi proses 66 t CO2/tahun; karena Sn sekunder menggantikan Sn primer, emisi bersih yang terhindar ~73 t CO2e/tahun (indikatif)." | Tiga faktor emisi luar: jaringan 0,87 t CO2/MWh, Sn primer 6,632, Sn sekunder 2,559 t CO2e/t. Tak satu pun di PUSTAKA. Lihat D7-D9: 0,87 tidak terverifikasi ke sumber resmi; 6,632 sudah diganti ITA (5.918 kg CO2e/t, tahun acuan 2024). Dengan 5,918 hasil bersih L2 menjadi sekitar 48 t, bukan 73 t (hitungan saya: 34,0 t Sn × (5,918 − 2,559) − 65,8). | BESAR |
| C2 | (2.2) "Tungku terkecil berkapasitas 6 t/hari, jadi S2 dijalankan per kampanye" | Judul satu listing Alibaba (CHMM). Dinyatakan sebagai fakta umum tanpa sumber. Sumber lain di catatan tim sendiri membantah kata "terkecil": Henan Dming menjual unit 5-100 kg; situs CHMM menulis 5~10 t/hari. Lihat D5. | SEDANG |
| C3 | (1) "flux hanya melarutkan kulit oksida, sehingga tetesan solder berkoalesensi"; "Zn (−52,8%) dan Al (−24,7%) turun karena oksida dan kloridanya masuk ke slag" | Penjelasan mekanisme (jawaban rumusan masalah 1) tanpa sumber. Angka persennya dari brief; mekanismenya bukan. Brief tidak memberi jenis flux, jadi "klorida" adalah dugaan. | SEDANG |
| C4 | (1, 3.3) "L0: solder dijual pada payable p0 = 55%"; (3.1) "dross ini dijual ke smelter dengan kredit 40% nilai Sn" | Asumsi dari kuotasi dealer (blog dagang). Di tempat itu naskah tidak menulis kata "asumsi". p0 adalah parameter paling menentukan NPV (Sobol 0,86). Lihat D10. | SEDANG |
| C5 | (1) "Al 9,9% ... hampir pasti logam padat yang terbawa ..., karena kelarutannya dalam Sn-Pb cair sangat rendah" | Tanpa sumber. Benar secara arah (eutektik Al-Sn sekitar 228 °C pada kira-kira 0,5-0,6% massa Al), tetapi itu ingatan saya, bukan sumber yang saya buka. Database NIST solder yang disitasi tidak memuat Al. | SEDANG |
| C6 | (Tabel 2) CAPEX 120/320/620 ribu US$ | L2 dibangun dari listing CHMM US$50 ribu FOB × ~2,5 (Lampiran A). Sumber dagang, tidak di PUSTAKA. Lihat D5. | SEDANG |
| C7 | (2.2) "PPh 22%, susut 16 tahun" | UU 7/2021 dan PMK 72/2023. Tidak disitasi di naskah utama; ada di Lampiran A. Lihat D14. | KECIL |
| C8 | (2.2) "divalidasi pada eutektik Sn-0,9Cu (0,89% Cu pada 227 °C)" | Angka pembanding dari halaman NIST yang sama dengan database yang dipakai (B8). Kata "divalidasi" berlebihan untuk cek konsistensi. | KECIL |
| C9 | (3.4) "Ag ikut crude tin L2 tanpa dibayar dan baru terpisah ke slime S3" | Perilaku Ag di distilasi vakum tanpa sumber. Bagian slime didukung Yang 2025 (sistem fluosilikat) dan Kim dkk. 2014 (sulfat, lihat F). | KECIL |
| C10 | (2.1) "sulfur dan NaOH mengikat Cu dan Zn sisa"; "Al, Fe, dan sebagian Cu tetap padat" | Deskripsi proses; sitasi [@us938] baru muncul di kalimat berikutnya. Paten memang membahas pra-perlakuan sebelum distilasi. | KECIL |
| C11 | (3.4) "Assay ICP-OES" | Brief menyebut ICP-MS dan AAS. Bukan soal sitasi, hanya beda dengan brief. | KECIL |

Aman (tidak perlu sitasi): harga LME, kurs, tarif listrik Rp1.114,74/kWh, WACC 12%, 10 tahun (brief); "1,56 kg Sn per kg Cu" (stoikiometri Cu6Sn5, hitungan saya 1,557); semua angka NPV, IRR, recovery, titik silang (model).

## D. Langkah 4: angka model yang sumbernya cuplikan, sumber lemah, atau tidak masuk PUSTAKA

Semua dibuka ulang 6 Des 2026. Tidak satu pun sumber di tabel ini masuk PUSTAKA; angkanya tercetak di Lampiran A, E, J.

| No | Parameter (nilai) | Label sumber di Lampiran A | Hasil buka ulang | Tingkat |
|---|---|---|---|---|
| D1 | eta_vdf 0,29, dikalibrasi ke "~600 kWh/t, ~1.200 °C, 8 t/hari" | "Chin. J. Nonferrous Met. 2013, cuplikan" | Lihat uraian D1 di bawah tabel. | lihat bawah |
| D2 | v_sel 0,35 V; ce_er 0,85 | "GB50919-2013 ... cuplikan" | TERBACA (teks pasal 3.6 berikut penjelasan pasal, lewat situs cermin jianbiaoku, bukan penerbit resmi): tegangan sel "0.2V～0.4V，常用0.35V"; efisiensi arus desain "不低于85％", pabrik Tiongkok 80-85%, luar negeri 85-90%. COCOK. | KECIL (situs cermin) |
| D3 | ce_er: "desain Mysteel 96%"; energi S3 180-220 kWh/t | Mysteel baike | TERBACA (entri ensiklopedia situs dagang, pembaruan terakhir 2009). Tabel 2, kolom elektrolit asam: recovery 95-99,5%; efisiensi arus 75-94%; listrik DC 180-220 kWh/t. Angka "约96" adalah recovery timah elektrolit BASA, bukan efisiensi arus. 180-220 COCOK; "96%" SALAH BACA. | SEDANG |
| D4 | pembanding energi S3 151 kWh/t | "OneMine" | TERBACA (abstrak): M. S. Kim, B. S. Kim, B. D. Pandey (2014), "Recovery of Tin from Used Lead-Free Solder by Electro-Refining in Sulfuric Acid Solutions": 0,151 kWh/kg Sn, efisiensi arus 84,3% (anoda 1,6 kg), Ag hampir 100% ke slime, Sn >99,9%. COCOK. Umpannya solder bebas timbal, jadi tidak membuktikan perilaku Pb. "OneMine" adalah nama repositori, bukan sumber. | KECIL |
| D5 | s2_kapasitas 6 t/hari; CAPEX tungku US$50 ribu; rentang energi 480-950 kWh/t | "listing CHMM", "vendor" | TERBACA. Alibaba: judul "6t/d capacity", harga "$50,000", tetapi badan halaman memuat tabel 100/115/130 kg/jam (sekitar 2,4-3,1 t/hari); listing itu tidak konsisten di dalam dirinya. Situs CHMM: kapasitas "5~10t/d", 100 kW, "≤950 kWh/t", 10-30 Pa, recovery Sn 99%. Dming (made-in-china): 5-100 kg. Semua klaim penjual. | SEDANG |
| D6 | uji industri crude tin: yield 92,72% (multi-tahap) | "Vacuum 2025 (... abstrak)" | TIDAK BISA DICEK isi (ScienceDirect 403). Crossref: Chen, Wang, Jing, Yang, Kong, Yang, "A clean and efficient method of crude tin refining: vacuum distillation harmless treatment of lead, antimony and arsenic," Vacuum, vol. 246, Art. no. 115051, Mar 2026, doi 10.1016/j.vacuum.2025.115051. Label "2025" tidak sama dengan tahun volume. | KECIL |
| D7 | ef_grid 0,87 t CO2/MWh | "Kepmen ESDM 163.K/2021, sekunder" | TIDAK TERVERIFIKASI. Sumber yang dipegang tim adalah situs textileschool.com. Pencarian saya ke gatrik.esdm.go.id dan esdm.go.id tidak menemukan dokumen resmi yang memuat 0,87 atau nomor Kepmen itu. | SEDANG |
| D8 | ef_sn_primer 6,632 t CO2e/t | "rata-rata global ITA 2020" | USANG. Dokumen Aurubis di URL yang dicatat tim sekarang berstatus 10/2026 dan menulis rata-rata global ITA 5.918 kg CO2e/t (tahun acuan 2024). Halaman ITA menyatakan LCA kedua (acuan 2024) menggantikan baseline 2018/2019. Angka 6.632 hanya saya lihat di cuplikan pencarian factsheet Aurubis lama ("data reference 2020", metode CML). | SEDANG |
| D9 | ef_sn_sekunder 2,559 t CO2e/t | "Aurubis EFD Tin 2025" | TERBACA (teks penuh 4 hlm): 2.559 adalah rata-rata Aurubis 2024; angka terbaru 2.534 (2025); 2.790 (2022). Unit deklarasi 1 t timah >99,95% di Beerse. COCOK sebagai angka 2024. Produk L2 naskah 98,6% Sn, bukan >99,95%. | KECIL |
| D10 | p0 0,55 (rentang 0,40-0,77); pay_dross_sn 0,4 | "dealer Tiongkok/India ... 41-77% nilai Sn" | SEBAGIAN. yjrhx.com (blog perusahaan solder Shenzhen) TERBACA: harga = harga timah × kadar Sn × rendemen; contoh dross 85% Sn dibayar 80% nilai Sn terkandung; susut lebur 15-20%. Batas bawah 41% tidak saya temukan di halaman itu. csjcs.com dan zhihu menolak (403). | SEDANG |
| D11 | payable Pb kondensat 0,70 | "lapak AS soft lead 52-65% LME, metalcharts" | TERBACA: "Soft lead ... 52% to 65% of LME lead" (per 5 Des 2026). COCOK. Situs harga lapak skrap AS; 70% adalah asumsi di atas rentang itu. | KECIL |
| D12 | x_ag 0,0002 | "USBM RI 8169: 179 ppm di solder 60/40 bekas" | TERBACA (teks penuh 9 hlm): E. F. Ferrell, RI 8169, 1976. Tabel 1: Lot 2 Ag 179 ppm, Cu 1.350 ppm, Sb 1.250 ppm, Au 2.361 ppm; Ag Lot 1 tidak ditentukan. COCOK. Sampelnya solder bak wave soldering yang terkontaminasi emas (AS, 1976), satu lot, bukan solder hasil pembongkaran board TV. | SEDANG (lihat B2) |
| D13 | upah: UMK Kab. Tangerang 2026 Rp5.210.377 | Kepgub Banten 703/2025 | TERBACA (PDF resmi PPID Banten): "Kabupaten Tangerang Rp5.210.377,00". COCOK. | bersih |
| D14 | susut 16 tahun; PPh 22% | PMK 72/2023; UU 7/2021 | PMK 72/2023: hanya ringkasan hasil pencarian (Kelompok 3 = 16 tahun; harta bukan bangunan yang tidak tercantum di Lampiran memakai Kelompok 3); PDF tidak saya buka. UU 7/2021 tidak saya buka. | KECIL |
| D15 | harga_ag US$50/oz | "Fortune 30 Okt 2026" | TIDAK BISA DICEK: URL tidak tercatat di project. | KECIL |
| D16 | energi unit kontinu 280-500 kWh/t | "TNMSC 2015, cuplikan" | TIDAK DITEMUKAN: URL tnmsc.csu.edu.cn mengembalikan halaman 404. Angka ini tidak dipakai sebagai nilai dasar. | KECIL |
| D17 | payable Sn 85/93/98% | "inferensi tangga harga SMM; TC konsentrat Sn" | Tidak dibuka ulang. Lampiran A sendiri menyebutnya inferensi. | SEDANG |

Uraian D1 (energi S2, ~600 kWh/t). TERBACA teks penuh 10 hlm: G. Jia, B. Yang, D. Liu, "Deeply removing lead from Pb-Sn alloy with vacuum distillation," Trans. Nonferrous Met. Soc. China, vol. 23, no. 6, hlm. 1822–1831, 2013, doi 10.1016/S1003-6326(13)62666-7 (http://www.ysxbcn.com/down/2013/06_en/41-p1821.pdf; unduhan lambat, harus disambung per rentang byte).
- Angka 600 COCOK: "Daily treatment capacity is above 10 t and the average electricity consumption is 600 kW·h/t. Vacuum degree in the furnace keeps at about 0.5 Pa."
- [SEDANG] Label jurnal di Lampiran A salah: tertulis "Chin. J. Nonferrous Met.", yang benar Trans. Nonferrous Met. Soc. China. Kondisi juga tercampur: 600 kWh/t adalah angka umum tungku industri (>10 t/hari); "8 t/hari" dan "1.200 °C" adalah distilasi kedua crude tin (umpan ~350 kg/jam), bukan kondisi angka 600 itu. Sumber tidak menyebut basis per ton umpan atau produk.
- Isi lain yang menyangkut naskah: uji industri kontinu pada 950 °C menurunkan Pb 77,99% menjadi 8% dalam satu lintasan (uap >99,5% Pb, Sn 0,05%); skala kecil: residu 6,37% Pb pada 900 °C dan 1,29% Pb pada 950 °C setelah 60 menit; crude tin 12,21% Pb "cannot be removed ... to 0.01% directly by only once distillation", perlu dua kali (1.100 °C lalu 1.200 °C). Pada 1.200 °C uapnya 70% Pb + 30% Sn.

Temuan sampingan dari GB 50919-2013 (penjelasan pasal 3.6) yang menyangkut klaim naskah:
- Mendukung: crude tin yang kaya Bi, Pb, Sb, In, Au, Ag "宜采用硫酸盐电解精炼工艺", dan Bi, Pb, Au, Ag diambil kembali dari lumpur anoda. Ini mendukung "Pb dan Ag ke slime pada elektrolit sulfat" jauh lebih baik daripada yang2025.
- Mendukung: paduan Pb-Sn dipisahkan di tungku distilasi vakum menjadi crude tin (praktik industri).
- Berlawanan dengan C2: syarat masuk industri timah Tiongkok (NDRC 2006 No. 94, dikutip di penjelasan pasal) meminta tungku distilasi vakum berkapasitas lebih dari 10 t/hari per unit. Jadi "6 t/hari" bukan ukuran baku terkecil, hanya ukuran satu penjual.

## E. Langkah 5: format IEEE per entri

PUSTAKA berisi 16 kunci, bukan 17 seperti di brief audit (brief, lme, kong2012, gao2018, us938, cn827, us709, yang2025, pycalphad, nist, tao2000, pu2018, pp22, permenlh4, permenaker5, adie2017). Semuanya disitasi; `build.py` menomori menurut kemunculan pertama, sesuai IEEE.

| Kunci | Masalah format | Tingkat |
|---|---|---|
| brief | Dokumen tidak terbit: tanpa keterangan "tidak dipublikasikan", tanpa tanggal atau nomor dokumen. | KECIL |
| lme | Judul tidak sama dengan dokumen (B7); tanpa tahun; tanpa "Diakses: tanggal" yang diminta IEEE untuk sumber daring. | SEDANG |
| kong2012 | Lengkap. | bersih |
| gao2018 | Lengkap. Singkatan resmi jurnal "J. Min. Metall. Sect. B-Metall."; beda tanda baca saja. | bersih |
| us938 | 4 dari 7 penemu, ditulis seolah lengkap (B5). | SEDANG |
| cn827 | Tanpa penemu dan tanpa pemegang paten. Satu-satunya entri tanpa nama. | SEDANG |
| us709 | 4 dari 8 penemu, ditulis seolah lengkap (B5). | SEDANG |
| yang2025 | 6 dari 8 penulis dengan "dan" sebelum nama keenam. Aturan IEEE: lebih dari 6 penulis ditulis penulis pertama + "et al." (dkk.). | SEDANG |
| pycalphad | "hlm. 1" padahal nomor artikel; lebih tepat "Art. no. 1". | KECIL |
| nist | URL mengalihkan ke halaman induk (B8); tanpa tanggal akses. | KECIL |
| tao2000 | Tanpa "no. 1–2". Semua entri jurnal lain memakai nomor terbitan. | KECIL |
| pu2018 | Lengkap. | bersih |
| pp22 | Tanpa nomor Lembaran Negara (LN 2021 No. 32), sedangkan dua Permen memakai nomor Berita Negara; hanya entri ini yang memakai "Jakarta, 2021". | KECIL |
| permenlh4 | Lengkap; tanpa kota, beda pola dengan pp22. | KECIL |
| permenaker5 | Lengkap; tanpa kota, beda pola dengan pp22. | KECIL |
| adie2017 | Lengkap. | bersih |

Konsistensi umum: pola "[Daring]. Tersedia:" seragam; tidak ada satu pun sumber daring yang bertanggal akses; penulisan "hlm.", "vol.", "no.", "doi:" seragam; nama bulan paten seragam.

## F. Langkah 6: referensi yang lebih kuat untuk klaim lemah

Hanya sumber yang benar-benar saya buka 6 Des 2026. Saya tidak memeriksa apakah sumber ini lolos aturan lomba soal jenis referensi.

| Klaim lemah | Sumber yang dibuka | Yang terbaca | Catatan |
|---|---|---|---|
| Pb dan Ag masuk slime pada elektrorefining sulfat (B1) | GB 50919-2013, "有色金属冶炼厂节能设计规范", pasal 3.6 dan penjelasannya. http://m.jianbiaoku.com/webarbs/book/72725/1635997.shtml | teks pasal 3.6 | Standar nasional Tiongkok; yang dibuka situs cermin. Menyebut Pb dan Ag diambil dari lumpur anoda; tidak menulis "PbSO4" secara harfiah. |
| Elektrorefining Sn dalam asam sulfat: Ag ke slime, Sn >99,9%, energi (B1, C9) | M. S. Kim, B. S. Kim, B. D. Pandey, "Recovery of Tin from Used Lead-Free Solder by Electro-Refining in Sulfuric Acid Solutions," 2014. https://onemine.org/documents/recovery-of-tin-from-used-lead-free-solder-by-electro-refining-in-sulfuric-acid-solutions | abstrak | Solder bebas timbal: tidak membuktikan nasib Pb. Nama prosiding, halaman, dan DOI tidak terbaca di halaman itu; lengkapi dari dokumen asli sebelum dipakai. |
| Ag 0,02% di solder bekas (B2) | E. F. Ferrell, "Recovering Gold From Scrap Electronic Solders by Drossing," U.S. Bureau of Mines, Report of Investigations 8169, 1976. https://www.911metallurgist.com/wp-content/uploads/2015/02/Recovering-Gold-From-Scrap-Electronic-Solders.pdf | teks penuh 9 hlm | Tabel 1: Ag 179 ppm (satu lot). Ini sumber asli angka 0,02%. Keterbatasan: solder bak wave soldering AS 1976, bukan solder dari board TV. |
| Sifat larutan Pb-Sn cair, rasio tekanan uap, uap ~99% Pb (B9) | Sudah di PUSTAKA: Gao dkk. 2018, hlm. 246 dan Tabel 5, 6, 9. | teks penuh | Tidak perlu sumber baru. Sumber yang ada mendukung "satu fasa cair, deviasi positif", bukan "mendekati ideal". |
| Faktor emisi Sn sekunder dan rata-rata global (C1) | Aurubis, "Environmental Footprint Declaration: Aurubis Tin," status 10/2026. https://www.aurubis.com/dam/jcr:9b7e309e-b876-4ff4-b6a2-8d382132b629/Aurubis_EFD_Tin_2025.pdf | teks penuh 4 hlm | Memuat 2.534 (2025), 2.559 (2024), dan rata-rata global ITA 5.918 kg CO2e/t (acuan 2024). Deklarasi perusahaan, ditinjau TÜV NORD, tanpa PCR. |
| Rata-rata global Sn (C1) | International Tin Association, "Life Cycle Assessment of Refined Tin". https://www.internationaltin.org/life-cycle-assessment/ | halaman web | Mengonfirmasi LCA acuan 2024 (51% produksi dunia, 1 t timah 99,95%). Angka GWP tidak tertulis di halaman; ada di laporan unduhan yang tidak saya buka. |
| Tegangan sel dan efisiensi arus S3 (D2) | GB 50919-2013, pasal 3.6 (URL di atas) | teks pasal | 0,2-0,4 V, biasa 0,35 V; efisiensi arus ≥85%. |
| UMK (D13) | Keputusan Gubernur Banten No. 703 Tahun 2025. https://ppid.bantenprov.go.id/storage/document/kepgub-banten-upah-minimum-kabupaten-dan-kota-tahun-2026-202512241557.pdf | teks penuh | Rp5.210.377,00. |
| URL database NIST (B8) | https://www.metallurgy.nist.gov/phase/solder/solder.html | halaman web + header TDB | Halaman yang benar; URL di PUSTAKA mengalihkan. |

Tambahan untuk B3, B6, D1 (distilasi vakum Pb-Sn satu lintasan, uap >99,5% Pb, 600 kWh/t, praktik industri): G. Jia, B. Yang, D. Liu, "Deeply removing lead from Pb-Sn alloy with vacuum distillation," Trans. Nonferrous Met. Soc. China, vol. 23, no. 6, hlm. 1822–1831, 2013, doi 10.1016/S1003-6326(13)62666-7. Teks penuh terbaca. Ini sumber primer terkuat yang saya temukan untuk S2: artikel jurnal dengan uji industri kontinu 10 t/hari. Batasnya harus ikut dikutip: satu lintasan industri memberi 8% Pb (bukan ~1%); 1,29% Pb hanya pada uji skala kecil 950 °C, 60 menit.

Klaim lemah yang TIDAK saya temukan sumber primernya: "Pb mengendap sebagai PbSO4" secara harfiah pada sel timah sulfat; faktor emisi jaringan 0,87; "kelarutan Al dalam Sn-Pb cair sangat rendah"; mekanisme flux; "Ag PCB TV sebagian besar di komponen".

## G. Tidak bisa diakses

- kong2012: teks penuh (Springer berbayar). Abstrak terbaca.
- tao2000: abstrak dan teks (ScienceDirect 403; OpenAlex dan Semantic Scholar tanpa abstrak).
- adie2017: teks penuh (Taylor & Francis berbayar). Abstrak PubMed terbaca.
- us938: 118 ribu karakter terakhir halaman Google Patents (bagian klaim) tidak terbaca.
- yang2025: halaman MDPI (403). Teks penuh terbaca lewat Europe PMC.
- gao2018: doiserbia.nb.rs menolak koneksi. PDF terbaca dari scindeks.
- brief panitia: dokumen internal; hanya dicocokkan dengan `KNOWLEDGE_BASE_ECC.md`.
- pp22: batang tubuh dan Lampiran IX (kode limbah) tidak dibuka.
- Vacuum 246 (2026) 115051: ScienceDirect 403; hanya metadata Crossref.
- csjcs.com, zhuanlan.zhihu.com (kuotasi dealer): 403.
- tnmsc.csu.edu.cn (2015): 404.
- Kepmen ESDM 163.K/2021: tidak ditemukan.
- Laporan LCA ITA (unduhan) dan PMK 72/2023, UU 7/2021: tidak dibuka.
- Fortune (harga Ag): URL tidak tercatat.
