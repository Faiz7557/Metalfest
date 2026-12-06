"""Isi Extended Abstract (satu sumber untuk DOCX dan PDF).

Markup inline: **tebal**, *miring*, _{subskrip}, ^{superskrip}, [@kunci] atau [@a; @b] untuk sitasi IEEE
(nomor diberikan otomatis menurut urutan kemunculan pertama). Angka berasal dari model/output_case02.md.
"""

# Aturan lomba: kapital tiap awal kata.
JUDUL = "Distilasi Vakum Bertahap Untuk Memisahkan Timah Dari Timbal Pada Solder Board TV: Penentuan Kemurnian Dan Skala Yang Layak"
JUDUL_FILE = "Distilasi Vakum Bertahap Pemisahan Timah Dari Timbal Solder Board TV"
TIM = "IRIS x GMBB"

# Ganti sebelum submit (tanpa logo kampus).
PENULIS = "Faiz Iqbal I'tishom^{1}, Nathanael Orlando Situmorang^{2}, Khairunnisa Keisha Anjani^{1}"
AFILIASI = ["^{1}Teknologi Sains Data, Fakultas Teknologi Maju dan Multidisiplin, Universitas Airlangga",
            "^{2}Teknik Sipil, Fakultas Teknik, Universitas Gadjah Mada"]

ABSTRAK = (
    "REMIND menjual solder kasar Sn-Pb dari pembongkaran board TV dengan potongan besar, padahal Sn menyumbang "
    "96% nilai logamnya. Flux menaikkan logam terkutip, tetapi rasio Sn/Pb tetap (1,10 menjadi 1,08) karena Sn dan Pb "
    "membentuk satu fasa cair. Rute usulan: *liquation* untuk membuang Al (S0), *drossing* "
    "Cu_{6}Sn_{5} pada ~250 °C (S1), distilasi vakum Pb (S2), dan elektrorefining sulfat (S3). Rute dievaluasi dengan "
    "neraca massa, model MIVM yang dikoreksi data pabrik, CALPHAD, tekno-ekonomi setelah pajak, dan Monte Carlo "
    "10.000 iterasi. Pada 7,5 t solder/bulan, *crude tin* 98,6% Sn (L2) memberi NPV US$1,53 juta, IRR 83%, *payback* "
    "1,2 tahun, dan recovery Sn 87,1%. Katoda ≥99,9% Sn (L3) baru unggul di atas 17,6 t "
    "solder/bulan atau bila Ag umpan melebihi 0,085%. Bila *payable* solder kasar saat ini sudah di atas 76,5%, tidak "
    "ada level yang layak."
)

KATA_KUNCI = ["*crude tin*", "distilasi vakum", "*drossing*", "kelayakan tekno-ekonomi", "solder Sn-Pb"]

# Blok: ("h1"|"h2"|"p", teks) | ("fig", nama_file, caption) | ("tab", caption, header, rows, catatan)
ISI = [
    ("h1", "1. PENDAHULUAN"),
    ("p", "REMIND membongkar board TV dengan *dismantling machine furnace* lalu menjual solder kasar (43,4% Sn; 40,1% Pb) "
          "apa adanya [@brief]. Pada harga LME Sn US$40.825/t dan Pb US$1.786/t, Sn mencakup 96,1% nilai Sn+Pb dari "
          "7,5 t solder/bulan, dan setiap 10 poin *payable* Sn bernilai sekitar US$159 ribu/tahun. Kemurnian Sn yang dijual jauh lebih menentukan daripada biaya energi."),
    ("p", "Al 9,9% di brief hampir pasti logam padat yang terbawa (sirip *heat sink*), karena kelarutannya dalam Sn-Pb "
          "cair sangat rendah; pada basis logam solder, kadar Sn sebenarnya 52%. Cu 4,6% mengikat Sn sebagai "
          "Cu_{6}Sn_{5} (1,56 kg Sn per kg Cu) dan dapat mengunci hingga 12% Sn umpan. Ag, Sb, Bi, dan As tidak diukur, "
          "padahal tiga unsur terakhir dibatasi spesifikasi LME [@lme]."),
    ("p", "Flux menaikkan Sn (+26,1%) dan Pb (+28,3%) hampir setara karena flux hanya melarutkan kulit oksida, sehingga "
          "tetesan solder berkoalesensi dan lebih banyak logam terkutip. Sn dan Pb tetap tercampur karena keduanya "
          "saling larut penuh dalam satu fasa cair [@kong2012; @gao2018]. Zn (−52,8%) dan Al (−24,7%) turun "
          "karena oksida dan kloridanya masuk ke slag. Pemisahan Sn-Pb baru mungkin lewat perbedaan tekanan uap atau "
          "potensial elektrokimia."),
    ("p", "Kajian ini menentukan sampai kemurnian berapa pemurnian layak dan pada skala berapa kesimpulan itu berubah. "
          "Tiga level produk dibandingkan dengan kondisi saat ini (L0: solder dijual pada *payable* p0 = 55%): L1 paduan "
          "Sn-Pb bersih, L2 *crude tin* ~99% beserta kondensat Pb, dan L3 katoda ≥99,9% Sn yang memenuhi grade 99,85 BS EN 610 [@lme]. "
          "Lingkupnya unit pemurnian di lokasi REMIND dengan basis 7,5 t solder/bulan, umur proyek 10 tahun, dan WACC "
          "12% [@brief]; seluruh asumsi dan sumbernya ada di Lampiran A."),

    ("h1", "2. METODOLOGI"),
    ("h2", "2.1 Rute proses"),
    ("p", "Pada S0 (Gambar 1), solder dilelehkan "
          "pada 250–350 °C; Al, Fe, dan sebagian Cu tetap padat dan diangkat sebagai skim. Lelehan lalu didinginkan ke "
          "~250 °C (S1) agar Cu mengendap sebagai Cu_{6}Sn_{5}, kemudian sulfur dan NaOH mengikat Cu dan Zn sisa. Ni, Fe, Zn, dan Al harus ≤0,1% dan Cu ≤0,45% sebelum distilasi karena intermetaliknya menyumbat tungku vakum "
          "[@us938]. Di S2, Pb diuapkan pada 2 Pa. Tekanan uap Pb ~2.000 kali Sn pada suhu operasi, sehingga Pb "
          "terkumpul sebagai kondensat ~99% Pb dan Sn tertahan sebagai *crude tin* [@gao2018; @cn827]. Distilasi vakum "
          "dipilih karena menurunkan Pb dari 51% ke ~1% dalam satu langkah tanpa reagen, berlangsung tertutup, dan sudah "
          "dipakai industri untuk paduan Sn-Pb [@cn827; @us709]. Terakhir, S3 melarutkan anoda *crude tin* dalam elektrolit "
          "sulfat; Pb dan Ag tertahan di lumpur anoda [@gb50919], dan Sn >99,9% terdeposit di katoda [@kim2014]."),
    ("fig", "diagram_alir_kolom.png",
     "Gambar 1. Diagram alir S0–S3 dan neraca massa (kg/bulan) pada 7,5 t solder/bulan; batas produk L1–L3 di kiri."),
    ("h2", "2.2 Model dan data"),
    ("p", "Neraca massa per unsur ditutup untuk seluruh rute. Kelarutan Cu di lelehan S1 "
          "dihitung dengan CALPHAD (pycalphad [@pycalphad], database solder NIST [@nist]) dan divalidasi pada eutektik "
          "Sn-0,9Cu (0,89% Cu pada 227 °C). Suhu S2 dihitung dengan *molecular interaction volume model* (MIVM) Pb-Sn "
          "[@tao2000; @gao2018] ditambah koreksi empiris 255 K (185–323 K) dari data pabrik dua tahap [@cn827]. Tungku terkecil berkapasitas 6 t/hari, jadi S2 dijalankan per "
          "kampanye; jumlah optimumnya (3 kali/bulan) diperoleh dengan EOQ, termasuk energi *start-up*."),
    ("p", "Kelayakan dihitung inkremental terhadap L0 (CAPEX, OPEX tetap dan variabel, listrik Rp1.114,74/kWh, PPh 22%, "
          "susut 16 tahun, modal kerja) dalam bentuk NPV, IRR, dan *payback*. Ketidakpastian 20 parameter diuji dengan "
          "Monte Carlo, indeks Sobol, dan EVPI/EVPPI. Validasi model terhadap data industri ada di "
          "Lampiran J."),

    ("h1", "3. HASIL DAN PEMBAHASAN"),
    ("h2", "3.1 Neraca massa, kemurnian, dan recovery"),
    ("tab", "Tabel 1. Kemurnian dan recovery Sn kumulatif per tahap (7,5 t solder/bulan).",
     ["Tahap", "Produk", "Sn (%)", "Rec. Sn", "Pengotor keluar"],
     [["S0", "lelehan", "–", "99,1%", "Al 95%, Fe"],
      ["S1", "L1 paduan", "49,0", "87,7%", "Cu sisa 0,16%"],
      ["S2", "L2 *crude tin*", "98,6", "87,1%", "Pb ke kondensat"],
      ["S3", "L3 katoda", "≥99,9*", "84,9%", "Pb, Ag, Cu ke slime"]],
     "*target; spesifikasi LME: Sn ≥99,85%, Pb ≤0,050%, Cu ≤0,050% [@lme]."),
    ("p", "Kehilangan Sn terbesar terjadi di S1 (370 kg/bulan, 11,4% Sn umpan; Gambar 2a) karena Sn terikat sebagai Cu_{6}Sn_{5}; "
          "dross ini dijual ke smelter dengan kredit 40% nilai Sn. Menurut CALPHAD, Cu sisa naik dari 0,16% pada 250 °C "
          "menjadi 0,86% pada 350 °C, sehingga *drossing* perlu dilakukan dekat liquidus. MIVM memprediksi Pb 1% di "
          "*crude tin* tercapai pada 989 °C (2 Pa); setelah koreksi data pabrik, suhu operasi realistis ~1.244 °C. Kadar "
          "Sn kondensat 0,73% diambil dari data industri [@cn827], dan *direct yield* Sn 99,4–99,99% pada 900 °C "
          "[@pu2018] konsisten dengan recovery S2. *Crude tin* (Pb 1,0%; Cu 0,35%) belum memenuhi spesifikasi LME, "
          "sehingga hanya L3 yang menyasar pasar itu."),
    ("h2", "3.2 Energi, emisi, dan K3"),
    ("p", "Energi S2 efektif 906 kWh/t paduan, termasuk *start-up* kampanye, "
          "sebanding dengan rentang paten 792–850 kWh/t [@cn827]. Biaya listrik ~US$41/t umpan, kurang dari 1% nilai Sn. "
          "Emisi proses 66 t CO_{2}/tahun; karena Sn sekunder menggantikan Sn primer, emisi bersih yang terhindar "
          "~73 t CO_{2}e/tahun (indikatif). Sebanyak 97,5% dari 3.003 kg Pb/bulan keluar sebagai kondensat yang dijual, "
          "dan sisanya (skim, dross, slime) diserahkan ke pengelola limbah B3 berizin [@pp22]. Distilasi berlangsung "
          "dalam ruang vakum tertutup tanpa fume Pb terbuka. Area kettle memakai kap hisap lokal dan *baghouse* dengan "
          "target emisi Pb 5 mg/Nm^{3} [@permenlh4], dan paparan pekerja dipantau terhadap NAB Pb 0,05 mg/m^{3} serta Pb "
          "darah 30 µg/100 ml [@permenaker5] (Lampiran K)."),
    ("h2", "3.3 Kelayakan ekonomi"),
    ("tab", "Tabel 2. Hasil tekno-ekonomi setelah pajak (7,5 t solder/bulan, p0 = 55%).",
     ["Indikator", "L1", "L2", "L3"],
     [["CAPEX (US$ rb)", "120", "320", "620"],
      ["ΔPendapatan (US$ rb/th)", "422", "530", "586"],
      ["OPEX (US$ rb/th)", "73", "105", "164"],
      ["NPV (US$ jt)", "1,38", "1,53", "1,25"],
      ["IRR", "142%", "83%", "47%"],
      ["*Payback* (th)", "0,7", "1,2", "2,1"],
      ["Ambang p0", "74,4%", "76,5%", "72,5%"]],
     "ΔPendapatan: tambahan pendapatan Sn dan Pb terhadap L0. Ambang p0: *payable* solder kasar saat ini yang "
     "membuat NPV = 0."),
    ("p", "L2 memberi NPV tertinggi (Tabel 2). Tambahan pendapatan "
          "Sn terhadap L0 (US$414 ribu/tahun) jauh melampaui OPEX L2 (US$105 ribu/tahun; Gambar 2c), dan arus kas "
          "kumulatif L2 melampaui L1 sejak tahun ke-4 (Gambar 2b). Parameter p0 paling menentukan besar NPV (indeks "
          "Sobol 0,86; Gambar 4c), tetapi tidak mengubah level terbaik karena p0 mengurangi pendapatan ketiga level "
          "sama besar."),
    ("fig", "kinerja_level.png", "Gambar 2. Kinerja L1–L3 pada 7,5 t solder/bulan."),
    ("h2", "3.4 Peta keputusan dan implementasi"),
    ("fig", "peta_keputusan.png",
     "Gambar 3. Level dengan NPV tertinggi per skala dan p0 (L0: tidak ada level layak)."),
    ("p", "L2 melampaui L1 pada 5,0 t solder/bulan, dan L3 melampaui L2 pada 17,6 t solder/bulan atau ~700 t board/bulan (Gambar 3). Titik silang L2–L3 tidak bergantung pada p0, tetapi bergeser ke 13,7–30,5 t bila Sn ke katoda "
          "98,5–96,0%. L2 terbaik pada 81% iterasi Monte Carlo di 7,5 t, L3 pada 97% di 30 t (Gambar 4a–b). EVPPI tertinggi "
          "ada pada kadar Ag umpan (US$12 ribu): Ag ikut *crude tin* L2 tanpa dibayar dan baru terpisah ke slime S3, "
          "sehingga Ag ≥0,085% membuat L3 unggul pada skala sekarang. Base case memakai Ag 0,02% dari satu lot solder "
          "elektronik bekas [@ferrell1976], yang belum tentu mewakili solder board TV. Assay ICP-OES Ag, Sb, Bi, dan As menjadi data pertama yang diambil."),
    ("fig", "ketidakpastian.png", "Gambar 4. Ketidakpastian keputusan (Monte Carlo, 20 parameter)."),
    ("p", "Implementasi dibuat bertahap; tiap investasi menunggu gerbang keputusan (Gambar 5, Lampiran L). Utilisasi "
          "tungku S2 hanya 3,2%, sehingga kapasitas sisanya dapat dijual sebagai jasa *toll refining*."),
    ("fig", "peta_jalan.png", "Gambar 5. Peta jalan implementasi dan gerbang keputusan (arsir: bersyarat)."),

    ("h1", "4. KESIMPULAN"),
    ("p", "(1) Flux menaikkan logam terkutip dengan memecah oksida, tetapi tidak memisahkan Sn dan Pb yang membentuk satu "
          "fasa cair. (2) Rute S0–S3 memisahkan Al, Cu, Pb, lalu sisa pengotor secara berurutan, dengan recovery Sn 87,7%, 87,1%, dan 84,9% untuk L1, "
          "L2, dan L3. (3) Pada 7,5 t solder/bulan, investasi layak sampai *crude tin* 98,6% Sn (L2): NPV US$1,53 juta, "
          "IRR 83%, *payback* 1,2 tahun. (4) Katoda ≥99,9% Sn unggul bila skala ≥17,6 t solder/bulan atau Ag "
          "≥0,085%, dan tidak ada level yang layak bila *payable* solder kasar saat ini ≥76,5%."),
]

# Daftar pustaka IEEE (hanya yang disitasi yang dicetak). Metadata jurnal dicek ke Crossref/PubMed, paten ke
# Google Patents (3 Des 2026).
PUSTAKA = {
    "brief": "Panitia ECC MetalFest ITB 2027 dan PT Daur Material Indonesia (REMIND), \"Case 02: Memisahkan timah dari "
             "timbal, meningkatkan kemurnian Sn hasil recovery board TV,\" *Case Brief Engineering Case Competition "
             "MetalFest ITB 2027*, Bandung, Indonesia, 2026.",
    "lme": "London Metal Exchange, \"Special contract rules for tin,\" London, UK. [Daring]. Tersedia: "
           "https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf "
           "(diakses 6 Des. 2026).",
    "kong2012": "L. Kong, B. Yang, Y. Li, B. Xu, D. Liu, dan G. Jia, \"Application of MIVM for Pb-Sn system in vacuum "
                "distillation,\" *Metall. Mater. Trans. B*, vol. 43, no. 6, hlm. 1649–1656, 2012, "
                "doi: 10.1007/s11663-012-9726-3.",
    "gao2018": "J. Gao, J. Xu, B. Yang, L. Kong, B. Xu, dan Y. You, \"Isobaric (vapour + liquid) equilibria of binary "
               "Pb-Sn and Sb-Sn system at 2 Pa,\" *J. Min. Metall. Sect. B: Metall.*, vol. 54, no. 2, hlm. 243–249, "
               "2018, doi: 10.2298/JMMB180322012G.",
    "us938": "K. Govaerts dkk., \"Solder and method for producing high purity "
             "lead,\" U.S. Patent 11 839 938 B2, 12 Des. 2023.",
    "cn827": "W. Dai dkk., \"Method for distilling and purifying crude tin alloy in vacuum,\" CN Patent 101570827B, 1 Sep. 2010.",
    "us709": "B. Yang dkk., \"Vacuum refining furnace,\" U.S. Patent 9 540 709 B2, 10 Jan. 2017.",
    "gb50919": "*Code for Design of Energy Conservation of Non-ferrous Metals Smelter* (dalam bahasa Mandarin), "
               "GB 50919-2013, pasal 3.6, 2013.",
    "kim2014": "M. S. Kim, B. S. Kim, dan B. D. Pandey, \"Recovery of tin from used lead-free solder by electro-refining "
               "in sulfuric acid solutions,\" Canadian Institute of Mining, Metallurgy and Petroleum, 2014. [Daring]. "
               "Tersedia: https://onemine.org/documents/recovery-of-tin-from-used-lead-free-solder-by-electro-refining-"
               "in-sulfuric-acid-solutions",
    "pycalphad": "R. Otis dan Z.-K. Liu, \"pycalphad: CALPHAD-based computational thermodynamics in Python,\" *J. Open "
                 "Res. Softw.*, vol. 5, no. 1, hlm. 1, 2017, doi: 10.5334/jors.140.",
    "nist": "U. R. Kattner, \"NIST solder database (NIST-solder.tdb),\" National Institute of Standards and Technology, "
            "Gaithersburg, MD, USA, 2017. [Daring]. Tersedia: https://www.metallurgy.nist.gov/phase/solder/",
    "tao2000": "D. P. Tao, \"A new model of thermodynamics of liquid mixtures and its application to liquid alloys,\" "
               "*Thermochim. Acta*, vol. 363, hlm. 105–113, 2000, doi: 10.1016/S0040-6031(00)00603-1.",
    "pu2018": "Z. Pu, J. Han, Y. Li, Y. Dai, B. Yang, dan A. Wang, \"Removal of arsenic from crude tin by vacuum "
              "distillation,\" *Mater. Trans.*, vol. 59, no. 2, hlm. 311–315, 2018, doi: 10.2320/matertrans.M2017303.",
    "pp22": "Pemerintah Republik Indonesia, *Peraturan Pemerintah Nomor 22 Tahun 2021 tentang Penyelenggaraan "
            "Perlindungan dan Pengelolaan Lingkungan Hidup*, Jakarta, 2021.",
    "permenlh4": "Menteri Lingkungan Hidup Republik Indonesia, *Peraturan Menteri Lingkungan Hidup Nomor 4 Tahun 2014 "
                 "tentang Baku Mutu Emisi Sumber Tidak Bergerak bagi Usaha dan/atau Kegiatan Pertambangan*, Berita "
                 "Negara RI Tahun 2014 Nomor 1535.",
    "permenaker5": "Menteri Ketenagakerjaan Republik Indonesia, *Peraturan Menteri Ketenagakerjaan Nomor 5 Tahun 2018 "
                   "tentang Keselamatan dan Kesehatan Kerja Lingkungan Kerja*, Berita Negara RI Tahun 2018 Nomor 567.",
    "ferrell1976": "E. F. Ferrell, \"Recovering gold from scrap electronic solders by drossing,\" U.S. Bureau of Mines, "
                   "Report of Investigations 8169, 1976.",
}

# Lampiran: (kode, judul, sumber). "model:<awalan judul §>" dari model/output_case02.md;
# "md:<path relatif root proyek>" dari file markdown; "fig:<file>" menyisipkan gambar dari EA/lampiran/gambar.
LAMPIRAN = [
    ("A", "Tabel Asumsi dan Sumber", ["model:1."]),
    ("B", "Neraca Massa dan Recovery", ["fig:diagram_alir_aliran.png", "model:2.", "model:3."]),
    ("C", "Termodinamika Distilasi Vakum (MIVM)", ["model:3b."]),
    ("D", "Kelarutan Cu di Lelehan S1 (CALPHAD)", ["model:3c."]),
    ("E", "Energi, Emisi, dan Operasi Kampanye", ["model:4.", "model:4b."]),
    ("F", "Tekno-ekonomi dan Arus Kas", ["model:5.", "model:5b."]),
    ("G", "Ambang p0, Titik Silang Skala, dan Peta Keputusan", ["model:6.", "model:7.", "fig:peta_keputusan.png", "model:8."]),
    ("H", "Unsur Minor (Ag, Sb, Bi, As)", ["model:7b."]),
    ("I", "Analisis Ketidakpastian", ["model:9.1", "model:9.2", "model:9.3", "model:10."]),
    ("J", "Validasi dan Konteks REMIND", ["model:11.", "model:12."]),
    ("K", "K3 dan Lingkungan", ["md:EA/lampiran/Lampiran_K_K3_lingkungan.md"]),
    ("L", "Peta Jalan dan Gerbang Keputusan", ["md:EA/lampiran/Lampiran_L_peta_jalan.md"]),
]
