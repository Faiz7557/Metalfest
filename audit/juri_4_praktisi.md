# Audit Juri 4: Praktisi (pimpinan operasi case collaborator)

Naskah yang diaudit: `paper/script/content.py` (teks sumber EA), `model/output_case02.md`, `model/case02_model.py`, `EA/lampiran/Lampiran_K_K3_lingkungan.md`, `EA/lampiran/Lampiran_L_peta_jalan.md`, PDF 24 halaman di `paper/output/`.
Pembanding: brief asli Case 02 (hal. 3-4 PDF case), catatan riset tim di `research_notes/` dan `reports/`, serta pengecekan web 6 Des 2026.

Status file: final (semua wilayah serangan terisi; yang tidak bisa dicek ada di bagian F).

Arti status bukti:
- TERVERIFIKASI: saya cek di kode, di keluaran model, di brief, atau di sumber luar (URL dicantumkan).
- PENALARAN SAYA: hitungan atau penilaian saya, belum ada sumber luar.
- TIDAK BISA DICEK: sumber tidak bisa dibuka.

Jenis cacat: SALAH (bertentangan dengan bukti), TIDAK DIDUKUNG (tidak ada dasar), TIDAK JELAS (pembaca tidak bisa tahu maksudnya).

---

## A. Peta rumusan masalah dan butir wajib ke naskah

| Yang diminta brief (kata-kata brief) | Letak di naskah | Penilaian |
|---|---|---|
| RM1: mengapa flux menaikkan logam terkutip tetapi tidak mengubah Sn/Pb; mekanisme; "apa yang bisa dan tidak bisa dilakukan flux" | content.py:41-45, kesimpulan (1) baris 132 | Terjawab. Jenis flux diasumsikan (P-19). |
| RM2: rute untuk kadar setinggi mungkin; urutan, kondisi operasi, alasan pemilihan, di tahap mana tiap pengotor keluar | content.py:54-61, Gambar 1, Tabel 1 | Urutan dan pengotor: ada. Kondisi operasi S3: hanya "sulfat, 0,35 V" di gambar. Alasan pemilihan: tanpa pembanding alternatif (P-11). |
| RM3: neraca massa tertutup; recovery Sn tiap tahap; komposisi tiap aliran keluar; kadar produk akhir vs spesifikasi LME | Tabel 1 (baris 77-83), Gambar 1, Lampiran B | Recovery disajikan kumulatif. Komposisi aliran hanya di lampiran. Kadar produk akhir adalah target, bukan hasil hitung (P-12). |
| RM4: CAPEX, OPEX tetap dan variabel, pendapatan Sn dan Pb, NPV, IRR, payback; sampai kemurnian berapa layak; pada skala berapa kesimpulan berubah; "angka yang jelas" | Tabel 2 (baris 101-111), 3.4, kesimpulan (3)-(4) | Angka ada. Arti "layak" tidak konsisten (P-02). Jawaban skala berasal dari model yang biaya tetapnya tidak berubah dengan skala (P-03). OPEX tetap/variabel tidak dipisah di naskah utama (P-13). |
| Wajib teknis: diagram alir, kondisi operasi, neraca massa dan energi, recovery per tahap | Gambar 1, 3.1, 3.2 | Ada. Energi hanya S2 di teks. |
| Wajib ekonomi: CAPEX, OPEX tetap dan variabel, biaya per kg Sn, NPV, IRR, payback, sensitivitas harga dan skala, titik impas | Tabel 2, Gambar 3-4 | Biaya per kg Sn hanya di Lampiran F. Sensitivitas harga hanya satu batang di Gambar 4c. Titik impas hanya dalam bentuk ambang p0 (P-13). |
| Wajib lingkungan dan K3: timbal dan residu B3, fume, energi, keselamatan, kepatuhan regulasi | 3.2, Lampiran K | Ada. Izin utama tidak disebut dan satu istilah izin sudah tidak berlaku (P-09). |
| Keluaran: "rekomendasi yang tegas" | kesimpulan (3)-(4) | Tegas dalam angka, tetapi bersyarat pada tiga hal yang belum diketahui (p0, skala, Ag). Langkah pertama tidak dinyatakan di naskah utama (P-10). |

---

## B. Temuan

### P-01. Tangga harga 85/93/98% adalah inti jawaban, tetapi tidak punya dasar pembeli, dan Monte Carlo tidak mengujinya
- **Tingkat:** FATAL (meruntuhkan tesis utama "L2 terbaik").
- **Klaim yang diserang:** "L2 memberi NPV tertinggi (Tabel 2)" (content.py:112); "L2 terbaik pada 81% iterasi Monte Carlo di 7,5 t" (content.py:121-122); abstrak baris 23-24.
- **Pertanyaan juri:** Siapa yang menulis kepada Anda bahwa paduan 49% Sn dibayar 85% dan crude tin 98,6% dibayar 93%? Kalau pembeli saya membayar paduan bersih 88%, apakah saya masih perlu membeli tungku vakum?
- **Mengapa cacat (TIDAK DIDUKUNG):**
  - Payable Sn tiap level adalah "inferensi tangga harga SMM" dan "asumsi tim" (model/output_case02.md baris 68-74; case02_model.py:111-122). Tidak ada satu pun penawaran pembeli.
  - Selisih NPV L2 terhadap L1 hanya US$148,6 ribu (1.530.342 dikurangi 1.381.734). Satu poin payable Sn bernilai sekitar US$61 ribu NPV (34 t Sn/tahun x US$40.825 x 1% x (1 - 22%) x faktor anuitas 5,65). Jadi urutan terbalik bila selisih payable L2-L1 menyempit 2,4 poin: L1 dibayar 87,4% atau L2 dibayar 90,6%.
  - Rentang bukti tim sendiri mencakup pembalikan itu: L1 0,70-0,85 dan L2 0,90-0,95 (reports/Data nyata pemurnian solder REMIND.md baris 12 dan 14). Pada L2 = 0,90 dan L1 = 0,85, L1 menang.
  - Monte Carlo menggeser payable semua level dengan satu angka yang sama (`d_pay`, case02_model.py:315 dan :396). Pengali CAPEX dan OPEX juga satu angka untuk semua level (:322, :280). Selisih antar-level tidak pernah diacak. Angka 81% karena itu tidak mengukur keyakinan atas pilihan L2.
  - Harga tidak terhubung ke kadar. Tornado: "Pb di crude tin S2 0,03 .. 0,005" memberi rentang NPV 0,00 (output_case02.md baris 367). Model memberi jawaban yang sama untuk crude tin 96% dan 99,5%. Laporan riset tim sendiri menyebut ini "celah struktural" (reports/Data nyata... baris 54) dan mencatat data industri satu tahap menghasilkan Pb sekitar 3%, bukan 1%.
- **Status bukti:** TERVERIFIKASI (kode dan keluaran model); angka 2,4 poin adalah PENALARAN SAYA dari angka model.
- **Jawaban yang memuaskan:** (a) acak payable tiap level secara terpisah di Monte Carlo dan laporkan ulang peluang L2 terbaik; (b) tulis di naskah utama selisih payable minimum yang membuat L2 mengalahkan L1 (2,4 poin) sebagai ambang keputusan, setara dengan ambang p0; (c) masukkan "penawaran tertulis untuk paduan L1 dan crude tin L2" ke gerbang G0 atau G1, bukan hanya penawaran p0.
- **Usaha perbaikan:** sedang (ubah sampling, jalankan ulang, satu kalimat di 3.3 dan satu baris di Lampiran L).

### P-02. Arti "layak" berubah di tengah naskah; L3 sebenarnya layak menurut Tabel 2
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "investasi layak sampai *crude tin* 98,6% Sn (L2)" (content.py:134); "tidak ada level yang layak bila *payable* ... >=76,5%" (content.py:136).
- **Pertanyaan juri:** Tabel 2 Anda menulis L3 punya NPV US$1,25 juta dan IRR 47% pada WACC 12%. Mengapa Anda bilang investasi hanya layak sampai L2?
- **Mengapa cacat (TIDAK JELAS):** brief bertanya "sampai tingkat kemurnian berapa investasi masih layak". Dengan kriteria NPV > 0 (yang dipakai naskah untuk ambang 76,5%), ketiga level layak. Kesimpulan (3) diam-diam memakai kriteria lain, yaitu NPV tertinggi. Dasar yang benar adalah analisis inkremental S3: tambahan CAPEX US$300 ribu memberi tambahan EBITDA negatif (421.846 dikurangi 425.389 = -US$3,5 ribu/tahun; output_case02.md baris 208-209), sehingga NPV inkremental S3 sekitar -US$0,28 juta. Angka ini tidak ditulis di mana pun.
- **Status bukti:** TERVERIFIKASI (Tabel 2 dan §5 keluaran model).
- **Jawaban yang memuaskan:** satu kalimat di 3.3 atau kesimpulan: "L3 tetap ber-NPV positif, tetapi tambahan US$300 ribu untuk S3 menurunkan NPV US$0,28 juta; karena itu investasi berhenti di L2." Pakai satu definisi layak di seluruh naskah.
- **Usaha perbaikan:** kecil.

### P-03. Jawaban "pada skala berapa" berasal dari model yang CAPEX dan tenaga kerjanya tidak berubah dari 2,5 sampai 150 t/bulan
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "L3 melampaui L2 pada 17,6 t solder/bulan" (content.py:121); peta keputusan Gambar 3 sampai 150 t.
- **Pertanyaan juri:** Sel elektrolisis yang sama, sembilan operator yang sama, dan US$620 ribu yang sama untuk 2,8 t katoda/bulan dan untuk 55 t katoda/bulan?
- **Mengapa cacat (TIDAK DIDUKUNG):**
  - `capex = L["capex"] * p["m_capex"]` (case02_model.py:322) dan `opex_tetap` (:275-280) tidak punya suku skala. Hanya OPEX variabel dan listrik yang ikut tonase.
  - Untuk tungku S2 ini bisa dibela (kapasitas 6 t/hari). Untuk S3 tidak: luas katoda sebanding lurus dengan tonase pada rapat arus tetap (catatan riset tim: 100-110 A/m2). Kapasitas S3 yang dibeli dengan US$300 ribu tidak dinyatakan.
  - Akibatnya keunggulan L3 tumbuh lurus dengan tonase sementara biayanya diam. Titik silang 17,6 t bias ke bawah; sel NPV US$47,8 juta pada 150 t tidak bermakna.
  - Modal kerja L3 sama dengan L2 (US$85.223; output_case02.md baris 208-209). Timah yang tertahan di anoda, katoda, dan elektrolit tidak dihitung. Pada harga US$40,8/kg, tiap ton Sn yang tertahan mengikat US$41 ribu.
- **Status bukti:** TERVERIFIKASI (kode); besar bias adalah PENALARAN SAYA.
- **Jawaban yang memuaskan:** nyatakan kapasitas rancang S0-S1 dan S3; beri CAPEX S3 suku skala (misalnya pangkat 0,6-1,0 di atas kapasitas rancang) dan tambah operator per kelipatan kapasitas; tambah modal kerja Sn di S3; hitung ulang titik silang dan batasi peta keputusan sampai skala yang masih masuk akal.
- **Usaha perbaikan:** sedang.

### P-04. "Skala REMIND saat ini 7,5 t" tidak berdasar; pada skala yang didukung data tim sendiri, model memilih L1
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "Ag >=0,085% membuat L3 unggul pada skala sekarang" (content.py:124); "Pada skala REMIND saat ini (7,5 t solder/bulan, p0 55%)" (Lampiran_L_peta_jalan.md:3).
- **Pertanyaan juri:** Dari mana Anda tahu saya menerima 300 ton board TV per bulan? Brief menulisnya sebagai asumsi kerja.
- **Mengapa cacat (TIDAK DIDUKUNG, sebagian SALAH):**
  - Brief: "Asumsi kerja berikut boleh disesuaikan: umpan 300 ton board per bulan, yield solder 2,5%" (brief hal. 4). Itu bukan data operasi.
  - Lampiran J naskah sendiri mencatat sekitar 3.500 t e-waste semua jenis dalam Sep 2023-Mei 2025, atau sekitar 175 t/bulan (output_case02.md baris 406). Saya cek ke sumber perusahaan: angka 3.500 t dan mulai operasi September 2023 benar (https://remind.co.id/news/remind-secures-us1-3-million-to-revolutionize-e-waste-recycling/).
  - Titik L2 melampaui L1 ada di 5,0 t solder/bulan = 199 t board/bulan (baris 254). Itu sudah di atas rata-rata seluruh e-waste yang pernah diklaim. Di bawah 5 t, peta keputusan naskah sendiri memilih L1.
  - Titik L3 di 17,6 t = 702 t board TV/bulan. Dengan board sekitar 1 kg per TV (perkiraan saya), 300 t/bulan saja sudah setara 3,6 juta TV/tahun; satu estimasi pasar menyebut pengiriman smart TV Indonesia 2025 sekitar 6,45 juta unit (Ken Research, lewat hasil pencarian: https://www.kenresearch.com/industry-reports/indonesia-smart-tv-market.md). Titik silang L3 tidak terjangkau dari umpan sendiri.
- **Status bukti:** TERVERIFIKASI untuk brief dan angka 175 t; hitungan jumlah TV adalah PENALARAN SAYA.
- **Jawaban yang memuaskan:** ganti "skala sekarang" dengan "skala asumsi brief"; tambahkan satu kalimat di 3.4: "data publik menunjukkan throughput nyata bisa di bawah 5 t solder/bulan; pada kondisi itu rekomendasi menjadi L1"; nyatakan bahwa L3 menuntut solder dari pihak lain.
- **Usaha perbaikan:** kecil.

### P-05. Umpan dianggap sama selama 10 tahun, padahal solder bertimbal adalah umpan warisan
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "umur proyek 10 tahun" (content.py:49); arus kas "harga dan volume datar, tanpa eskalasi dan tanpa masa ramp-up" (output_case02.md baris 232).
- **Pertanyaan juri:** Board yang masuk ke saya lima tahun lagi masih bersolder timbal? Kalau Pb turun dan Ag naik, tungku yang Anda minta saya beli masih terpakai?
- **Mengapa cacat (TIDAK DIDUKUNG):** rasio Sn/Pb 1,08 menandakan solder bertimbal dari board generasi lama. Board TV yang lebih baru memakai solder bebas timbal (Sn-Ag-Cu). Seiring waktu Pb di umpan turun, Ag naik, dan nilai S2 (membuang Pb) berkurang sementara nilai S3 (memisahkan Ag) naik. Naskah sudah menunjukkan bahwa Ag menentukan pilihan L2/L3, tetapi tidak menghubungkannya dengan arah perubahan umpan. Variasi umpan di model hanya campuran dua sampel brief (`w_v1`). Satu-satunya rujukan komposisi board di naskah, Adie dkk. 2017, hanya mencakup board TV tabung (CRT) buatan 1980-2005; di rentang itu Sn dan Pb memang stabil, tetapi rujukan itu tidak berkata apa pun tentang board setelah 2005, yaitu yang akan masuk selama umur proyek.
- **Status bukti:** PENALARAN SAYA untuk arah pergeseran umpan; cakupan Adie 2017 (CRT 1980-2005, Sn 4,21%, Pb 3,15%) dari ringkasan abstrak lewat hasil pencarian (https://katalog.dhi-paris.fr/vufind/Record/NLM264749561), halaman aslinya tidak saya buka.
- **Jawaban yang memuaskan:** satu skenario di Lampiran G: porsi solder bebas timbal naik (misalnya 0 ke 30% dalam 10 tahun), lihat apakah urutan L2/L3 berubah; satu kalimat di 3.4 bahwa assay Ag diulang tiap tahun karena umpan bergeser. Ini juga bisa menjadi pembeda (lihat P-18).
- **Usaha perbaikan:** sedang.

### P-06. Tidak ada pembeli yang teridentifikasi untuk satu pun produk
- **Tingkat:** BESAR.
- **Klaim yang diserang:** Tabel 2 "ΔPendapatan" (content.py:104); "dross ini dijual ke smelter dengan kredit 40% nilai Sn" (content.py:85); "kondensat yang dijual" (content.py:95); Lampiran J "Pembeli domestik terdekat: PT Timah Industri ... volume bukan kendala" (output_case02.md baris 408).
- **Pertanyaan juri:** Sebutkan satu perusahaan di Indonesia yang hari ini membeli crude tin 98,6% Sn ber-Pb 1% asal e-waste, dan dengan syarat apa.
- **Mengapa cacat (TIDAK DIDUKUNG):**
  - Naskah utama tidak menyebut pembeli sama sekali. Lampiran J menyebut satu nama sebagai "terdekat", bukan sebagai pembeli yang sudah dikonfirmasi. Laporan riset tim sendiri: "Pembeli domestik yang nyata juga belum teridentifikasi" (reports/Data nyata... baris 3) dan "Tidak ada yang mempublikasikan kebijakan pembelian timah sekunder" (baris 76).
  - PT Timah Industri adalah anak usaha produsen timah primer; direktur utamanya menyatakan "Kebutuhan pasar tin chemical dan tin solder dalam negeri masih sangat kecil" dan perusahaan mengejar ekspor (https://industri.kontan.co.id/news/pasar-tin-chemical-dan-tin-solder-domestik-masih-kecil-timah-industri-genjot-ekspor). Kapasitas soldernya sekitar 2.000 t (sumber yang sama); angka 2.100 t di naskah seorde. Tidak ada bukti perusahaan ini membeli timah sekunder dari luar grup.
  - Dross Cu6Sn5 (786 kg/bulan, kredit US$72,5 ribu/tahun), kondensat Pb (payable 70%), dan slime ber-Ag (payable 70%) semuanya tanpa nama pembeli. Ambang Ag 0,085% bergantung pada adanya refiner yang mau membayar 1,5 kg Ag/bulan di dalam 111 kg slime PbSO4.
  - Semua aliran antara berstatus limbah B3, sehingga pembelinya harus pemegang izin pemanfaatan.
- **Status bukti:** TERVERIFIKASI (naskah, laporan tim, Kontan).
- **Jawaban yang memuaskan:** tabel kecil di Lampiran J: produk, calon pembeli bernama (pabrik solder bertimbal, peleburan Pb sekunder, peleburan Cu), syarat kadar, status ("belum dihubungi"). Naskah utama cukup satu kalimat yang jujur: "pembeli belum dikonfirmasi; penawaran tertulis adalah syarat G0".
- **Usaha perbaikan:** kecil sampai sedang.

### P-07. Tata niaga timah dan "pasar LME" digambarkan keliru
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "*Crude tin* ... belum memenuhi spesifikasi LME, sehingga hanya L3 yang menyasar pasar itu" (content.py:89-90); Lampiran J "Ekspor: timah batangan wajib lewat bursa ... asumsi jual domestik; ekspor = risiko regulasi" (output_case02.md baris 409).
- **Pertanyaan juri:** Katoda 33 ton setahun dari e-waste mau dijual di pasar LME lewat jalur apa?
- **Mengapa cacat (SALAH untuk LME; TIDAK DIDUKUNG untuk jalur domestik):**
  - Pasar LME hanya menerima merek terdaftar. Panduan pendaftaran merek timah LME mensyaratkan pabrik berkapasitas "a minimum of 1,000mt per annum of tin", sudah berproduksi minimal enam bulan, kekayaan bersih produsen minimal US$2 juta, dan biaya pendaftaran US$65.000 (saya baca langsung dari PDF: https://www.lme.com/-/media/Files/Physical-services/Brands/Listing-process/Tin-guidance-notes.pdf). L3 menghasilkan sekitar 33 t/tahun. Spesifikasi LME di sini hanya patokan mutu, bukan pasar yang bisa dimasuki.
  - Bentuk produk LME adalah ingot. Katoda harus dilebur dan dicetak; tahap ini tidak ada di diagram alir, CAPEX, maupun neraca Sn.
  - Lampiran J membatasi kewajiban bursa pada ekspor. Sumber yang dipakai tim sendiri menulis timah batangan "diperdagangkan lewat bursa baik untuk kegiatan ekspor maupun perdagangan di dalam negeri" (Permendag 33/2015; https://industri.kontan.co.id/news/jual-beli-timah-batangan-wajib-lewat-bursa). Bila masih berlaku, ingot L3 untuk pasar domestik pun terkena. Status aturan itu pada 2026 dan berlakunya untuk timah sekunder belum saya pastikan.
- **Status bukti:** TERVERIFIKASI untuk syarat merek LME dan isi artikel Kontan; status aturan bursa terkini TIDAK BISA DICEK.
- **Jawaban yang memuaskan:** ubah kalimat menjadi "hanya L3 yang menyasar mutu setara LME"; sebut bahwa penjualan ingot dalam negeri mungkin wajib lewat bursa dan ini dicek di Fase 0; tambah peleburan dan pencetakan ingot di S3.
- **Usaha perbaikan:** kecil.

### P-08. Tungku yang dipakai untuk menaksir CAPEX tidak cocok dengan kondisi rancang
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "Di S2, Pb diuapkan pada 2 Pa" (content.py:57); "suhu operasi realistis ~1.244 °C" (content.py:87); "Tungku terkecil berkapasitas 6 t/hari, jadi S2 dijalankan per kampanye" (content.py:68-69); CAPEX L2 US$320 ribu (Tabel 2).
- **Pertanyaan juri:** Pemasok mana yang menjamin tungku US$50 ribu itu mencapai 2 Pa pada 1.244 °C dan boleh dinyalakan dari dingin 36 kali setahun?
- **Mengapa cacat (TIDAK DIDUKUNG):**
  - Spesifikasi vendor yang menjadi jangkar: kapasitas 5-10 t/hari, vakum 10-30 Pa, 100 kW, <=950 kWh/t; suhu operasi, batch atau kontinu, harga, dan waktu pengadaan tidak dicantumkan. Saya cek langsung: https://www.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/pb-vacuum-distillation-unit.html. Catatan riset tim menulis hal yang sama (research_notes/Data nyata.../capex_opex_peralatan.md baris 15 dan 33).
  - Pada 10 Pa, tabel MIVM naskah sendiri memberi 1.117 °C untuk Pb 1% (output_case02.md baris 123). Dengan koreksi pabrik 255 K yang dipakai naskah, suhu operasi menjadi sekitar 1.372 °C, bukan 1.244 °C. Rancangan 2 Pa tidak didukung alat yang dihargai.
  - Harga US$50 ribu adalah harga tawar di lapak daring, dikali 2,5 "asumsi tim". Waktu tunggu 3 bulan juga "asumsi tim" (Lampiran_L_peta_jalan.md:26).
  - Operasi kampanye (3 kali/bulan, 6 jam pemanasan, 7,8 jam distilasi) adalah gagasan tim. Tidak ada bukti tungku jenis ini dirancang untuk siklus dingin berulang; umur elemen grafit dan kebocoran vakum akibat siklus termal tidak dibahas dan tidak masuk biaya rawat (5% CAPEX).
  - Utilisasi 3,2% berarti alat 30 kali terlalu besar. Naskah menyatakan itu "tungku terkecil", padahal catatan tim mencatat unit 5-100 kg/batch seharga US$20-60 ribu dan menolaknya sebagai "hanya untuk lab" tanpa hitungan. Kebutuhan pada skala brief hanya 192 kg paduan/hari (output_case02.md baris 176).
- **Status bukti:** TERVERIFIKASI (halaman vendor, catatan tim, tabel MIVM); penilaian soal siklus termal PENALARAN SAYA.
- **Jawaban yang memuaskan:** tulis terus terang di 2.2 bahwa spesifikasi vendor 10-30 Pa dan rancangan 2 Pa adalah celah yang ditutup dengan permintaan penawaran (RFQ); beri skenario 10 Pa (suhu, energi, Pb sisa); bandingkan satu baris dengan dua unit batch kecil; masukkan RFQ ke pemasok tungku vakum sebagai kegiatan Fase 0.
- **Usaha perbaikan:** sedang.

### P-09. Perizinan: izin utama tidak disebut, satu izin sudah tidak ada, dan tiga bulan tidak berdasar
- **Tingkat:** BESAR.
- **Klaim yang diserang:** Fase 0, bulan 0-3: "persetujuan teknis emisi; izin TPS LB3", CAPEX "~0 (biaya analisis)", gerbang G0 "izin terbit" (Lampiran_L_peta_jalan.md:17); "Kettle tidak boleh beroperasi sebelum persetujuan teknis emisi dan izin TPS LB3 terbit" (Lampiran_K_K3_lingkungan.md:93).
- **Pertanyaan juri:** Kegiatan saya berubah dari pembongkaran menjadi peleburan dan pemurnian logam ber-Pb. Izin apa yang sebenarnya saya urus, berapa lama, dan berapa biayanya?
- **Mengapa cacat (SALAH untuk istilah; TIDAK DIDUKUNG untuk durasi dan biaya):**
  - "Izin TPS LB3" sudah dihapus. Sejak PP 22/2021 penyimpanan limbah B3 memakai standar atau rincian teknis yang diintegrasikan ke Persetujuan Lingkungan (tanya-jawab DLHK Banten: https://dlhk.bantenprov.go.id/storage/dlhk/upload/article/2021/Perubahan_Mekanisme_Pengelolaan_Limbah_B3.pdf; https://www.hukumonline.com/berita/a/mengenal-aturan-dan-proses-pengelolaan-limbah-b3-era-uu-cipta-kerja-lt614190b13b43b/).
  - Solder dari e-waste berkode B107d menurut Lampiran K sendiri. Memurnikannya adalah pemanfaatan limbah B3, yang menuntut Persetujuan Teknis pemanfaatan dan Surat Kelayakan Operasional, lewat perubahan Persetujuan Lingkungan. Kedua hal ini tidak ada di Fase 0. Lampiran L hanya menyebut izin pihak ketiga untuk toll refining (baris 127).
  - Durasi 3 bulan dan biaya "~0" tidak bersumber. Saya tidak menemukan jangka waktu resmi dalam pencarian; menurut pengalaman, perubahan Persetujuan Lingkungan ditambah persetujuan teknis dan uji kelayakan operasi memakan lebih dari satu triwulan dan memerlukan konsultan.
  - Baku mutu emisi yang dikutip di naskah utama, Permen LH 4/2014, menurut Lampiran K sendiri "berlaku untuk pengolahan bijih tambang, bukan untuk pemurnian logam sekunder" (Lampiran_K:18). Naskah utama mengutipnya tanpa catatan itu (content.py:98).
- **Status bukti:** TERVERIFIKASI untuk penghapusan izin TPS; durasi nyata PENALARAN SAYA.
- **Jawaban yang memuaskan:** ganti "izin TPS LB3" dengan "rincian teknis penyimpanan LB3 dalam Persetujuan Lingkungan"; tambahkan "Persetujuan Teknis pemanfaatan LB3 dan SLO"; jadikan perizinan lintasan tersendiri yang berjalan sejajar (misalnya bulan 0-9) dan nyatakan bahwa jadwal alat mengikuti izin; beri anggaran perizinan.
- **Usaha perbaikan:** kecil (teks dan satu baris jadwal).

### P-10. Gerbang keputusan tidak mengunci uang, dan langkah pertama salah urut
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "tiap investasi menunggu gerbang keputusan" (content.py:127); "Assay ICP-OES Ag, Sb, Bi, dan As menjadi data pertama yang diambil" (content.py:125).
- **Pertanyaan juri:** Hari Senin saya mengerjakan apa, dan uang mana yang benar-benar tertahan sampai data masuk?
- **Mengapa cacat (TIDAK JELAS, sebagian saling bertentangan):**
  - Tungku S2 "dipesan pada bulan ke-3" (Lampiran_L:18), sedangkan G1 (skala rata-rata 3 bulan >=5,0 t) baru bisa dinilai setelah kettle beroperasi, paling cepat bulan ke-6. Kalimat "Keduanya terukur sebelum US$200 rb untuk S2 dikeluarkan" (Lampiran_L:27) bertentangan dengan jadwal itu.
  - Tabel L.3 menandai konstruksi kettle pada kolom bulan 0-3 (Lampiran_L:107), sebelum G0 dan sebelum izin.
  - G1 mengukur skala. Yield solder dan tonase bisa diukur hari ini di lini pembongkaran tanpa membeli kettle; Lampiran L sendiri mencantumkannya di rencana validasi (baris 87). G1 seharusnya bagian dari G0.
  - G0 menunggu 3 bulan untuk p0. Perusahaan sudah tahu harga jual soldernya hari ini.
  - Assay Ag disebut data pertama karena EVPPI tertinggi (US$12 ribu). Tetapi Ag hanya memilih antara L2 dan L3, keputusan yang baru diambil di bulan ke-15. Yang menentukan jadi atau tidaknya proyek adalah p0, skala, dan harga produk L1/L2 (P-01). Urutan prioritas terbalik terhadap urutan keputusan.
  - Naskah utama tidak menyatakan langkah pertama. Pembaca harus membuka Lampiran L.
- **Status bukti:** TERVERIFIKASI (Lampiran L).
- **Jawaban yang memuaskan:** satu kalimat di 3.4: "Minggu pertama: hitung p0 dari faktur penjualan terakhir, timbang solder satu bulan, kirim tiga sampel untuk assay, minta penawaran harga L1/L2 dan RFQ tungku." Pindahkan pemesanan S2 ke setelah G1, atau akui terus terang bahwa G1 hanya menentukan cara mengisi tungku, bukan pembeliannya. Rapikan Tabel L.3.
- **Usaha perbaikan:** kecil.

### P-11. Pilihan yang lebih sederhana tidak dibandingkan
- **Tingkat:** BESAR.
- **Klaim yang diserang:** "Distilasi vakum dipilih karena menurunkan Pb dari 51% ke ~1% dalam satu langkah tanpa reagen, berlangsung tertutup, dan sudah dipakai industri" (content.py:58-60).
- **Pertanyaan juri:** Sebelum saya membeli tiga unit proses, apa yang bisa saya perbaiki di tungku pembongkar yang sudah ada? Dan mengapa tidak menjual paduan bersih sebagai solder?
- **Mengapa cacat (TIDAK DIDUKUNG):** brief meminta "alasan pemilihannya". Naskah memberi alasan untuk pilihannya, tanpa satu pun pembanding. Yang tidak dibahas:
  1. **Perbaikan di hulu.** Naskah sendiri menyebut Al 9,9% "hampir pasti logam padat yang terbawa" (content.py:37) dan Cu mengunci 11,4% Sn, kehilangan terbesar di seluruh rute (content.py:84). Menyaring lelehan di titik kutip dan membatasi suhu serta waktu kontak di tungku pembongkar menyerang dua pengotor itu tanpa unit baru. Laporan tim menyebut pencegahan masuknya Cu "lebih bernilai daripada menyempurnakan kondisi vakum" (reports/Data nyata... baris 95). Gagasan ini tidak sampai ke naskah.
  1b. **Menaikkan perolehan solder dari board.** Rujukan naskah sendiri (Adie dkk. 2017) memberi Sn 4,21% dan Pb 3,15% dari berat board TV, total 7,4%. Yield brief 2,5% solder dengan Sn+Pb 83,4% berarti hanya sekitar 2,1% berat board yang terkutip sebagai Sn+Pb, atau kira-kira 28% dari yang ada. Flux saja menaikkan logam terkutip 26-28%. Menaikkan perolehan di tungku pembongkar adalah tuas yang lebih besar daripada memilih L2 atau L3, dan sekaligus satu-satunya cara menaikkan skala tanpa menambah board (lihat P-04). Naskah memperlakukan yield sebagai angka tetap. (Hitungan saya; komposisi board REMIND bisa berbeda dari sampel Adie.)
  2. **L1 sebagai produk solder.** Paduan L1 berkadar 49% Sn, sangat dekat dengan solder Sn50Pb50, dan bisa dinaikkan ke Sn60Pb40 dengan menambah timah. Bagi pabrik solder bertimbal, Pb bukan pengotor. Naskah memberi L1 payable Pb hanya 60% dan Sn 85% tanpa memeriksa jalur ini (lihat P-01).
  3. **Toll refining di pihak lain** (mengirim solder untuk dimurnikan dengan ongkos jasa) sebagai pembanding CAPEX nol.
  4. **Elektrorefining langsung dari paduan bersih.** Rujukan yang dikutip naskah untuk S3 (Yang dkk. 2025) justru tentang elektrorefining langsung solder kasar.
  5. **Tungku batch kecil** (P-08).
- **Status bukti:** PENALARAN SAYA; butir 1 dan 4 TERVERIFIKASI dari naskah dan laporan tim.
- **Jawaban yang memuaskan:** tabel pembanding lima baris di Lampiran (opsi, CAPEX kasar, kelemahan, alasan gugur) dan satu kalimat di 2.1. Butir 1 layak masuk naskah utama sebagai rekomendasi tanpa biaya.
- **Usaha perbaikan:** sedang.

### P-12. Kadar produk akhir dibandingkan dengan LME memakai target, bukan hasil neraca
- **Tingkat:** SEDANG.
- **Klaim yang diserang:** Tabel 1 baris S3: "L3 katoda, >=99,9*", catatan "*target; spesifikasi LME: Sn >=99,85%, Pb <=0,050%, Cu <=0,050%" (content.py:82-83); kesimpulan (2).
- **Pertanyaan juri:** Brief menyebut batas Fe 0,010% serta Al dan Zn 0,0010%. Berapa Al, Zn, dan Fe di katoda Anda?
- **Mengapa cacat (TIDAK DIDUKUNG):** keluaran model menulis "Pengotor katoda tidak dimodelkan (kadar 100% di tabel hanya artefak)" (output_case02.md baris 89). Neraca menaruh Al, Zn, Fe sisa di paduan S1 tepat nol (baris 83), sebuah asumsi, padahal umpan ber-Al 9,9% dan batas LME 10 ppm. RM3 meminta "kadar produk akhir dibandingkan dengan spesifikasi LME"; yang disajikan adalah perbandingan target dengan spesifikasi untuk tiga unsur saja. Recovery juga disajikan kumulatif, padahal brief meminta "recovery Sn di setiap tahap".
- **Status bukti:** TERVERIFIKASI.
- **Jawaban yang memuaskan:** tambah kolom recovery per tahap (99,1; 88,5; 99,3; 97,5%); tulis jujur di 3.1 bahwa kadar katoda adalah target yang diuji di pilot, dan sebut unsur LME yang belum dihitung (Al, Zn, Fe, Sb, Bi, As).
- **Usaha perbaikan:** kecil.

### P-13. Empat butir "wajib dibahas" hanya ada di lampiran atau tersirat
- **Tingkat:** SEDANG.
- **Klaim yang diserang:** Tabel 2 (content.py:101-111) dan 3.3.
- **Pertanyaan juri:** Berapa biaya saya per kilogram timah, dan pada harga timah berapa proyek ini impas?
- **Mengapa cacat (TIDAK JELAS):**
  - Biaya per kg Sn: hanya di Lampiran F (OPEX US$3,09/kg; terlevelisasi US$4,76/kg untuk L2; output_case02.md baris 208). Angka ini kuat (sekitar 12% harga Sn) dan tidak dipakai di naskah utama.
  - OPEX tetap dan variabel: Tabel 2 hanya memuat total.
  - Titik impas: hanya ambang p0. Tidak ada harga Sn impas atau skala impas.
  - Sensitivitas harga: satu batang di Gambar 4c dengan rentang US$36-49 ribu/t, hanya -12% dari harga acuan. Harga acuan sendiri sedang tinggi.
  - Teks merujuk "indeks Sobol 0,86; Gambar 4c" (content.py:114-115), tetapi Gambar 4c adalah tornado, bukan indeks Sobol.
- **Status bukti:** TERVERIFIKASI.
- **Jawaban yang memuaskan:** tambah dua baris di Tabel 2 (biaya terlevelisasi per kg Sn; OPEX tetap/variabel) dan satu kalimat harga Sn impas. Betulkan rujukan Gambar 4c.
- **Usaha perbaikan:** kecil.

### P-14. Naskah melanggar syaratnya sendiri dan salah merujuk di tiga tempat
- **Tingkat:** SEDANG.
- **Klaim yang diserang:** "Cu, Ni, Fe, Zn, dan Al harus <=0,1% sebelum distilasi" (content.py:56) terhadap Tabel 1 "Cu sisa 0,16%" (baris 80) dan "*Crude tin* (Pb 1,0%; Cu 0,35%)" (baris 89); "elektrorefining sulfat (S3)" yang dirujuk ke [@yang2025] (content.py:60-61); judul "Distilasi Vakum Bertahap" (content.py:8).
- **Pertanyaan juri:** Anda bilang Cu harus di bawah 0,1% agar tungku tidak tersumbat, lalu mengumpankan 0,16%. Yang mana yang benar?
- **Mengapa cacat (SALAH secara internal):**
  - Langkah sulfur dan NaOH disebut di rute, tetapi neraca "tanpa kredit langkah sulfur" (output_case02.md baris 35). Neraca dan rute tidak menceritakan proses yang sama.
  - Rujukan untuk elektrorefining sulfat berjudul "... in a fluosilicic acid system" (content.py:157-158). Elektrolitnya berbeda. Laporan tim sendiri mencatat partisi di sistem sulfat "belum terverifikasi" dan anoda kaya Pb berisiko pasif.
  - "Bertahap" di judul: distilasi vakum di rute ini satu tahap. Paten dua tahap justru hanya dipakai sebagai pembanding. Pembaca tidak tahu apakah yang bertahap itu distilasinya, rutenya, atau investasinya.
- **Status bukti:** TERVERIFIKASI.
- **Jawaban yang memuaskan:** pilih satu: kreditkan langkah sulfur sehingga Cu <0,1%, atau ubah syarat menjadi sasaran; ganti rujukan S3 atau ubah elektrolitnya; ubah judul menjadi "Pemurnian Bertahap ... dengan Distilasi Vakum".
- **Usaha perbaikan:** kecil.

### P-15. p0 tidak bisa dipakai oleh orang yang paling tahu angkanya
- **Tingkat:** SEDANG.
- **Klaim yang diserang:** "L0: solder dijual pada *payable* p0 = 55%" (content.py:47); "tidak ada level yang layak bila *payable* solder kasar saat ini >=76,5%" (content.py:136).
- **Pertanyaan juri:** Saya menjual solder dalam rupiah per kilogram. Ambang Anda itu berapa rupiah?
- **Mengapa cacat (TIDAK JELAS):** p0 didefinisikan di kode sebagai seluruh pendapatan L0 dibagi nilai Sn terkandung saja (case02_model.py:316). Definisi ini tidak ada di naskah utama. Konversinya sederhana dan tidak diberikan: nilai Sn terkandung = 0,4339 x US$40,825 = US$17,71 per kg solder. p0 55% = US$9,74/kg atau sekitar Rp178 ribu/kg; ambang 76,5% = US$13,55/kg atau sekitar Rp248 ribu/kg.
- **Status bukti:** TERVERIFIKASI (kode); konversi PENALARAN SAYA.
- **Jawaban yang memuaskan:** satu kalimat di 3.3: "Ambang 76,5% setara harga jual solder kasar sekitar Rp248 ribu/kg pada harga dan kurs brief; di atas itu jangan membangun."
- **Usaha perbaikan:** kecil. Ini juga pembeda yang kuat (lihat P-18).

### P-16. Sumber daya untuk menjalankan: orang, alat ukur, lahan, daya, dan dana tidak dibahas
- **Tingkat:** SEDANG.
- **Klaim yang diserang:** "Lingkupnya unit pemurnian di lokasi REMIND" (content.py:49); CAPEX Tabel 2; Lampiran J "CAPEX L2 = 25%, L3 = 48% dari putaran itu" (output_case02.md baris 404).
- **Pertanyaan juri:** Siapa di pabrik saya yang bisa menjalankan tungku vakum 1.244 °C dan sel elektrolisis, dan uangnya dari mana?
- **Mengapa cacat (TIDAK DIDUKUNG):**
  - Tenaga: 6 operator pada upah Rp5,4 juta (setara upah minimum) dan satu supervisor Rp15 juta untuk L2. Tidak ada metalurgis proses, teknisi vakum, atau analis. Pelatihan dan commissioning oleh vendor tidak dianggarkan.
  - Alat ukur: menjual pada 93-98% payable menuntut assay tiap lot. Spektrometer atau biaya lab luar per lot tidak terlihat di CAPEX; anggaran lab US$24 ribu/tahun adalah "asumsi tim".
  - CAPEX L1 (US$120 ribu) dan tambahan L3 (US$300 ribu) adalah "asumsi tim" (output_case02.md baris 74). Lahan, bangunan, sambungan tegangan menengah, bea masuk, dan kontingensi tidak dirinci; catatan tim sendiri mengakui sambungan PLN dan bea masuk "belum tercakup" (reports/Data nyata... baris 68).
  - Dana: putaran US$1,3 juta (Mei 2025) dialokasikan untuk separasi fisik, dan perusahaan menyatakan berencana "secure additional funding" untuk tahap pemurnian (https://remind.co.id/news/remind-secures-us1-3-million-to-revolutionize-e-waste-recycling/). Membandingkan CAPEX dengan putaran itu memberi kesan dana tersedia.
  - Arus kas tanpa masa ramp-up: tahun pertama langsung 100% (output_case02.md baris 232), padahal peta jalan sendiri baru beroperasi penuh di bulan ke-9.
- **Status bukti:** TERVERIFIKASI untuk kutipan; penilaian kecukupan PENALARAN SAYA.
- **Jawaban yang memuaskan:** tabel rincian CAPEX per level (alat utama, pengendali emisi, listrik, instalasi, perizinan, kontingensi) dengan label sumber; tambah satu metalurgis; geser arus kas tahun pertama sesuai peta jalan. NPV kemungkinan tetap positif (tornado CAPEX 0,7-1,6 hanya menggeser US$0,32 juta), jadi ini soal kepercayaan, bukan hasil.
- **Usaha perbaikan:** sedang.

### P-17. Toll refining dijual sebagai nilai tambah tanpa pasar, izin, atau angka
- **Tingkat:** SEDANG.
- **Klaim yang diserang:** "Utilisasi tungku S2 hanya 3,2%, sehingga kapasitas sisanya dapat dijual sebagai jasa *toll refining*" (content.py:127-128).
- **Pertanyaan juri:** Solder siapa, berapa ton, dengan izin apa?
- **Mengapa cacat (TIDAK DIDUKUNG):** tidak ada taksiran pasokan solder atau dross pihak ketiga, tidak ada tarif, tidak ada pendapatan (diakui "belum dihitung"). Syarat izin mengolah limbah B3 pihak ketiga hanya disebut di Lampiran L (baris 127). Kalimat di naskah utama mengubah kelemahan (alat 30 kali terlalu besar) menjadi keunggulan tanpa bukti. Padahal P-04 menunjukkan gagasan pengumpulan dari pihak lain adalah satu-satunya jalan menuju skala L3.
- **Status bukti:** TERVERIFIKASI.
- **Jawaban yang memuaskan:** tulis sebagai opsi bersyarat dengan satu angka: berapa ton solder pihak ketiga yang dibutuhkan untuk mencapai 17,6 t/bulan (sekitar 10 t/bulan) dan izin yang diperlukan.
- **Usaha perbaikan:** kecil.

### P-18. Inovasi: rutenya baku, pembeda yang ada tidak ditonjolkan
- **Tingkat:** BESAR (untuk kriteria inovasi 15%).
- **Klaim yang diserang:** judul (content.py:8) dan abstrak (baris 20-21) yang membuka dengan rute S0-S3.
- **Pertanyaan juri:** Dua puluh tim akan mengusulkan drossing, distilasi vakum, lalu elektrorefining. Apa yang hanya ada di naskah Anda?
- **Mengapa cacat (TIDAK JELAS):** rute ini jawaban baku. Catatan awal tim sendiri sudah menuliskannya sebagai titik berangkat sebelum riset (KNOWLEDGE_BASE_ECC.md baris 385). Naskah tidak punya satu kalimat pun yang menyatakan "kebaruan kami adalah ...". Pembeda yang sebenarnya ada:
  1. Aturan berhenti: jangan kejar mutu LME; berhenti di crude tin, kecuali tiga syarat terukur terpenuhi.
  2. Ambang "jangan bangun": payable 76,5% (setara sekitar Rp248 ribu/kg, P-15). Sedikit tim yang berani menulis kapan usulannya tidak layak.
  3. Peta keputusan skala terhadap p0 (Gambar 3).
  4. Nilai informasi yang mengurutkan data mana diambil dulu.
  5. Temuan CALPHAD: drossing di 250 °C, bukan 350 °C, menurunkan Cu sisa lima kali.
  6. Koreksi 255 K dari data pabrik atas suhu kesetimbangan.
  Yang belum ada tetapi tersedia di bahan tim: perbaikan hulu (P-11 butir 1), arah perubahan umpan ke bebas timbal (P-05), dan kemungkinan bahwa menjual solder kasar apa adanya bukan pilihan yang sah menurut aturan B3 (reports/Data nyata... baris 95).
- **Status bukti:** PENALARAN SAYA.
- **Jawaban yang memuaskan:** satu kalimat kebaruan di akhir Pendahuluan dan di abstrak; judul yang menonjolkan keputusan, bukan alatnya.
- **Usaha perbaikan:** kecil.

### P-19. Jenis flux diasumsikan, dan satu sampel per kondisi tidak disebut
- **Tingkat:** KECIL.
- **Klaim yang diserang:** "Zn (-52,8%) dan Al (-24,7%) turun karena oksida dan kloridanya masuk ke slag" (content.py:43-44).
- **Pertanyaan juri:** Flux saya jenis apa menurut Anda?
- **Mengapa cacat (TIDAK DIDUKUNG):** brief tidak menyebut jenis flux. "Kloridanya" mengandaikan flux klorida. Brief juga mencatat "setiap kondisi hanya diwakili satu sampel tanpa replikasi"; naskah utama menyebut unsur yang tidak diuji tetapi tidak menyebut keterbatasan ini saat menarik mekanisme dari selisih 26,1% dan 28,3%.
- **Status bukti:** TERVERIFIKASI (brief hal. 3-4).
- **Jawaban yang memuaskan:** "bila flux berbasis klorida" dan satu anak kalimat tentang satu sampel.
- **Usaha perbaikan:** kecil.

### P-20. Angka dan penamaan kecil yang berbeda dari brief tanpa penjelasan
- **Tingkat:** KECIL.
- **Klaim yang diserang:** "Sn menyumbang 96% nilai logamnya" (content.py:18-19); "REMIND membongkar board TV" (content.py:34).
- **Pertanyaan juri:** Brief menulis 95%. Mengapa Anda 96%?
- **Mengapa cacat (TIDAK JELAS):** 96,1% benar untuk komposisi Y2 dengan flux (saya hitung ulang), brief membulatkan dari rasio harga. Tanpa keterangan, pembaca mengira salah kutip. Teks brief Case 02 juga tidak menyebut nama perusahaan ("Sebuah fasilitas daur ulang elektronik di Indonesia"); naskah menyebut REMIND dan merujuk brief.
- **Status bukti:** TERVERIFIKASI.
- **Jawaban yang memuaskan:** "(brief: sekitar 95%)" dalam kurung.
- **Usaha perbaikan:** kecil.

---

## C. Sudah diperiksa, kokoh

- Keempat rumusan masalah punya jawaban bernomor di Kesimpulan (1)-(4). Strukturnya mengikuti brief.
- "Setiap 10 poin payable Sn bernilai sekitar US$159 ribu/tahun": 3,253 t x 12 x 40.825 x 0,10 = US$159,4 ribu. Benar.
- Porsi nilai Sn 96,1%: benar untuk komposisi Y2 dengan flux.
- "Cu dapat mengunci hingga 12% Sn umpan": konsisten dengan 80% Cu sisa S0 menjadi Cu6Sn5.
- Menyajikan ambang p0 alih-alih berpura-pura tahu harga jual perusahaan adalah pendekatan yang tepat untuk data yang hanya dimiliki perusahaan.
- Kelayakan L2 tahan terhadap harga timah rendah: hitungan kasar saya pada Sn US$25.000/t masih memberi NPV sekitar US$0,7 juta.
- CAPEX bukan penentu: pengali 0,7-1,6 hanya menggeser NPV L2 antara US$1,64 dan 1,32 juta. Kelemahan sumber CAPEX (P-08, P-16) merusak kepercayaan, bukan kesimpulan layak.
- Fakta perusahaan di Lampiran J (sekitar 3.500 t sejak September 2023, pendanaan US$1,3 juta, rencana pemurnian 1-3 tahun) cocok dengan laman perusahaan.
- Unit vakum 5-10 t/hari memang ukuran kecil yang lazim ditawarkan (dua lapak vendor yang saya lihat). Yang tidak didukung adalah "terkecil" dan kecocokan spesifikasinya (P-08).
- Upah, iuran BPJS 11%, gaji ke-13, dan tarif listrik brief sudah masuk model.
- Batas LME di Lampiran H (Sb 0,050%; Bi 0,030%; As 0,030%) dan di Tabel 1 (Sn 99,85%; Pb 0,050%; Cu 0,050%) cocok dengan tabel komposisi LME yang saya baca langsung (https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf). Tabel itu juga memuat Cd 0,0010% dan total pengotor 0,150%, yang tidak disebut naskah.
- Lampiran K memuat register bahaya per unit, pemantauan Pb darah, dan tujuan tiap residu. Untuk ukuran extended abstract ini cukup.

---

## D. Skor per kriteria (wilayah saya)

| Kriteria | Bobot | Skor | Alasan |
|---|---|---|---|
| Identifikasi masalah dan relevansi | 15% | 72 | Keempat rumusan dijawab dan akar masalah (Sn-Pb satu fasa cair; nilai ada di payable, bukan energi) tepat. Nilai turun karena skala asumsi brief diperlakukan sebagai kondisi perusahaan, umpan dianggap tetap 10 tahun, dan sumber pengotor di hulu tidak disentuh. |
| Inovasi dan orisinalitas | 15% | 62 | Rute prosesnya baku dan akan sama dengan sebagian besar tim. Pembeda nyata (ambang jangan-bangun, peta keputusan, nilai informasi) ada tetapi tidak pernah dinyatakan sebagai kebaruan, dan tiga pembeda lain tertinggal di catatan riset. |
| Kelayakan dan implementasi | 15% | 58 | Ekonomi dihitung lengkap dan K3 rapi. Tetapi tidak ada pembeli, tangga harga adalah asumsi, tungku yang dihargai tidak cocok dengan rancangan, izin utama tidak disebut, dan gerbang peta jalan tidak menahan uang. |
| Koherensi argumentasi | 5% | 68 | Alur masalah ke kesimpulan terbaca dan angka antarbagian konsisten. Putus di empat titik: arti "layak", syarat Cu 0,1% terhadap neraca 0,16%, rujukan elektrolit, dan judul "bertahap". |

---

## E. Tiga pertanyaan paling mematikan

1. **Tunjukkan satu penawaran tertulis untuk paduan L1 dan untuk crude tin L2.** Selisih payable 2,4 poin sudah membalik pilihan Anda dari L2 ke L1, dan Monte Carlo Anda tidak pernah mengacak selisih itu. Atas dasar apa saya membeli tungku vakum? (P-01, P-06)
2. **Tungku yang Anda hargai US$50 ribu bekerja pada 10-30 Pa menurut penjualnya; rancangan Anda 2 Pa dan 1.244 °C, dinyalakan dari dingin tiga kali sebulan.** Pemasok mana yang menjamin itu, berapa lama pengadaannya, dan siapa di pabrik saya yang menjalankannya? (P-08, P-16)
3. **Angka 7,5 t solder/bulan itu asumsi brief, bukan operasi saya; data yang Anda kutip sendiri menunjuk sekitar 175 t e-waste per bulan untuk semua jenis.** Di bawah 5 t model Anda memilih L1, dan umpan bertimbal menyusut selama 10 tahun. Jadi rekomendasi Anda untuk perusahaan saya yang sebenarnya apa? (P-04, P-05, P-03)

---

## F. Yang tidak sempat atau tidak bisa diperiksa

- Status terkini kewajiban bursa untuk timah batangan dalam negeri (Permendag 33/2015 dan perubahan 2026) serta berlakunya untuk timah sekunder.
- Jangka waktu resmi persetujuan teknis pemanfaatan LB3 dan SLO; baku mutu emisi yang benar-benar berlaku untuk pemanfaatan LB3 secara termal.
- Isi lengkap Adie dkk. 2017; saya hanya punya ringkasan abstrak dari hasil pencarian.
- Keberadaan pembeli nyata (pabrik solder bertimbal, peleburan Pb sekunder) dan syarat belinya; saya tidak menghubungi siapa pun.
- Ukuran dan waktu pengadaan tungku dari pemasok selain satu vendor yang dipakai tim.
- Halaman PDF 5-24 hanya saya baca lewat teks sumber dan keluaran model; tata letak dan gambar lampiran tidak saya periksa satu per satu. Gambar 3 saya nilai dari tabel sumbernya, bukan dari gambarnya.
- Kebenaran termodinamika, sitasi, dan K3 rinci adalah wilayah juri lain; saya hanya menyentuhnya bila memengaruhi keputusan investasi.
