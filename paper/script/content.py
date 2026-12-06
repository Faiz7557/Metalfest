"""Isi Extended Abstract (satu sumber untuk DOCX dan PDF).

Markup inline: **tebal**, *miring*, _{subskrip}, ^{superskrip}, [@kunci] atau [@a; @b] untuk sitasi IEEE
(nomor diberikan otomatis menurut urutan kemunculan pertama). Angka hasil model ditulis {=kunci} dan diisi dari
model/angka_naskah.json (python model/case02_model.py); kunci yang tidak ada membuat build gagal.
"""
import json
import re
from pathlib import Path

_ANGKA = json.loads((Path(__file__).resolve().parents[2] / "model" / "angka_naskah.json").read_text(encoding="utf-8"))
PLACEHOLDER = re.compile(r"\{=(\w+)\}")


def _isi(x):
    """Ganti {=kunci} dengan angka model; tanda minus memakai U+2212."""
    if isinstance(x, str):
        return PLACEHOLDER.sub(lambda m: _ANGKA[m.group(1)].replace("-", "−"), x)
    if isinstance(x, (list, tuple)):
        return type(x)(_isi(v) for v in x)
    return x


# Kapital sesuai kaidah: kata tugas huruf kecil. Nama file tidak boleh memuat titik dua (Windows).
JUDUL = ("Pemurnian Bertahap Solder Sn-Pb Board TV dengan Pemulihan Logam dari Dross: "
         "Batas Kemurnian dan Skala yang Layak")
JUDUL_FILE = JUDUL.replace(":", "")
TIM = "IRIS x GMBB"

# Ganti sebelum submit (tanpa logo kampus).
PENULIS = "Faiz Iqbal I'tishom^{1}, Nathanael Orlando Situmorang^{2}, Khairunnisa Keisha Anjani^{1}"
AFILIASI = ["^{1}Teknologi Sains Data, Fakultas Teknologi Maju dan Multidisiplin, Universitas Airlangga",
            "^{2}Teknik Sipil, Fakultas Teknik, Universitas Gadjah Mada"]

ABSTRAK = (
    "PT Daur Material Indonesia (REMIND) menjual solder kasar Sn-Pb dari *board* TV apa adanya, padahal Sn "
    "menyumbang 96% nilai logamnya. Fluks menaikkan logam terkumpul, tetapi tidak memisahkan Sn dari Pb yang larut "
    "dalam satu fasa cair. Rute usulan: *liquation* (S0), *drossing* Cu_{6}Sn_{5} ~250 °C dengan pemisah *dross* "
    "(S1), distilasi vakum (S2), dan elektrorefining sulfat (S3), diuji dengan neraca massa, termodinamika, "
    "tekno-ekonomi setelah pajak, dan Monte Carlo. Kebaruannya, pemulihan lelehan yang terbawa *dross* menaikkan "
    "perolehan Sn ke *crude tin* dari {=rec_l2_tanpa} menjadi {=rec_l2} dan nilai kini bersih (NPV) dari "
    "US${=npv_tanpa_l2} menjadi US${=npv_l2} juta. Hasilnya aturan keputusan: berinvestasi bila *payable* solder "
    "kasar saat ini (p_{0}) di bawah {=ambang_l2} pada skala brief {=skala} t/bulan atau {=ambang_real_l1} pada "
    "skala realistis {=skala_real} t/bulan (turun {=turun_b3} poin bila *dross* menjadi limbah B3 berbiaya). Paduan Sn-Pb "
    "bersih (L1) optimum di bawah {=x12} t/bulan, *crude tin* {=sn_crude}% Sn (L2) di atasnya, dan katode ≥99,9% Sn "
    "(L3) baru di atas {=x23} t/bulan."
)

KATA_KUNCI = ["aturan keputusan", "*crude tin*", "distilasi vakum", "*dross*", "solder Sn-Pb"]

# Blok: ("h1"|"h2"|"p", teks) | ("fig", nama_file, caption) | ("tab", caption, header, rows, catatan)
ISI = [
    ("h1", "1. PENDAHULUAN"),
    ("p", "REMIND membongkar *board* TV dengan *dismantling machine furnace* dan menjual solder kasar (43,4% Sn; "
          "40,1% Pb; 9,9% Al; 4,6% Cu) tanpa diolah [@brief]. Pada harga London Metal Exchange (LME), Sn bernilai "
          "96% dari Sn+Pb, sehingga kemurnian Sn yang dijual jauh lebih menentukan daripada biaya energi."),
    ("p", "Dengan fluks, kadar Sn dan Pb terukur naik 26,1% dan 28,3%, tetapi pada basis ternormalisasi Sn hanya "
          "naik dari 39,6% ke 43,4%. Jadi logam per massa sampel naik ~15%: fluks melarutkan kulit oksida sehingga "
          "tetesan solder bergabung. Zn, Al, Ni, dan Cu turun (−52,8% sampai −6,4%) karena oksidanya ikut terak, "
          "sedangkan kenaikan Fe dan Ca tidak dapat dijelaskan dari satu sampel. Rasio Sn/Pb hampir tetap (1,10 "
          "menjadi 1,08) karena Sn dan Pb larut sempurna dalam satu fasa cair [@gao2018]. Pergeseran Sn/Pb antara "
          "umpan V1 (0,79) dan Y2 (1,10) menunjukkan bahwa di bawah liquidus cairan yang menetes lebih kaya Sn. "
          "Pemisahan memerlukan fasa kedua: uap, kristal, garam tak larut (PbSO_{4}), atau oksida selektif. Al diduga "
          "partikel padat; dugaan ini perlu diuji dengan penyaringan lelehan."),
    ("p", "**Tujuan** kajian ini adalah menentukan sampai kemurnian berapa pemurnian layak dan pada skala berapa "
          "jawabannya berubah. Tiga level dibandingkan dengan kondisi sekarang (L0: solder dijual pada p_{0} = "
          "{=p0}): L1 paduan Sn-Pb bersih, L2 *crude tin* ~99% Sn beserta kondensat Pb, dan L3 katode ≥99,9% Sn. "
          "**Lingkup**: unit pemurnian di lokasi REMIND, {=skala} t solder/bulan, umur 10 tahun, diskonto 12% "
          "[@brief]. **Batasan**: Ag, Sb, Bi, As belum diukur. **Asumsi** dan sumbernya: Lampiran A."),

    ("h1", "2. METODOLOGI"),
    ("h2", "2.1 Pemilihan rute"),
    ("tab", "Tabel 1. Pembanding rute pemisahan Pb dari paduan Sn-Pb.",
     ["Rute", "Prinsip", "Kendala"],
     [["Distilasi vakum (dipilih)", "Pb menguap", "suhu ~1.000 °C"],
      ["Kristalisasi", "Sn padat", "perlu banyak tahap"],
      ["Klorinasi, Harris", "garam selektif", "reagen, residu Pb"],
      ["Elektrorefining langsung", "PbSO_{4} tak larut", "slime Pb ~50%"]],
     "Distilasi dipilih karena tanpa reagen dan Pb keluar sebagai produk."),
    ("p", "Pada S0 (Gambar 1), solder dilelehkan pada 250–350 °C dan Al serta Fe padat diangkat sebagai skim. Di "
          "S1, lelehan didinginkan ke ~250 °C agar Cu mengendap sebagai Cu_{6}Sn_{5}, lalu sulfur mengikat Cu sisa; "
          "distilasi menuntut Ni, Fe, Zn, Al ≤0,1% dan Cu ≤0,5% [@us938]. Padatan *dross* membawa lelehan ~1,5 kg/kg "
          "[@us507; @us761]. Pemisah *dross* (skenario a) mengembalikan {=pulih_a} lelehan itu ke S1, sesuai "
          "perolehan 80–90% mesin pemisah solder-*dross* [@us370]; perlakuan natrium sulfida (skenario b) [@us761] "
          "menjadi opsi lanjutan karena biaya modalnya belum bersumber. Di S2, Pb diuapkan pada {=t_s2} °C dan "
          "{=p_s2} Pa, titik industri yang menghasilkan *crude tin* ber-Pb 1,0% [@us938]. Di S3, anode *crude tin* "
          "larut dalam elektrolit sulfat, Pb tertahan sebagai PbSO_{4} di lumpur anode [@gb50919], dan Sn >99,9% "
          "terdeposit di katode [@kim2014]."),
    ("fig", "diagram_alir_kolom.png",
     "Gambar 1. Diagram alir S0–S3 dengan pemisah *dross* dan neraca massa (kg/bulan) pada {=skala} t solder/bulan."),
    ("h2", "2.2 Model dan data"),
    ("p", "Neraca massa disusun per unsur. Kelarutan Cu di S1 dihitung dengan CALPHAD (pycalphad [@pycalphad], "
          "basis data solder NIST [@nist]). Kadar Pb di *crude tin* dihitung dengan *molecular interaction volume "
          "model* (MIVM) Pb-Sn [@tao2000; @gao2018], yang memberi {=pb_mivm_metallo}% Pb pada titik industri itu; "
          "koreksi suhu dari paten paduan ber-Sb [@cn827] hanya dipakai sebagai batas atas. *Dross* S1 diserahkan ke "
          "pemanfaat limbah B3 berizin [@pp22] dengan kompensasi US${=kredit_dross_kg}/kg, setara harga lapak *dross* "
          "solder [@rockaway]; skenario tanpa kompensasi berbiaya Rp{=biaya_b3}/kg ditampilkan berdampingan. "
          "Kelayakan dihitung inkremental terhadap L0 dengan belanja modal (CAPEX), biaya operasi (OPEX), pajak 22%, "
          "dan masa naik produksi. Sebanyak {=n_param} parameter tak pasti diuji dengan Monte Carlo 10.000 iterasi "
          "(Lampiran I)."),

    ("h1", "3. HASIL DAN PEMBAHASAN"),
    ("h2", "3.1 Kemurnian dan perolehan"),
    ("tab", "Tabel 2. Kemurnian dan perolehan Sn kumulatif per tahap ({=skala} t solder/bulan).",
     ["Tahap", "Produk", "Sn (%)", "Perolehan", "Pengotor"],
     [["S0", "lelehan", "–", "{=rec_s0}", "Al, Fe"],
      ["S1", "L1 paduan", "{=sn_l1}", "{=rec_l1}", "Cu"],
      ["S2", "L2 *crude tin*", "{=sn_crude}", "{=rec_l2}", "Pb"],
      ["S3", "L3 katode", "≥99,9*", "{=rec_l3}", "Pb, Ag"]],
     "*Target; spesifikasi LME: Sn ≥99,85%, Pb dan Cu ≤0,050% [@lme]."),
    ("p", "Kehilangan Sn terbesar terjadi di S1 (Tabel 2). Tanpa pemisah, *dross* membawa {=dross_sn_kg_tanpa} kg "
          "Sn/bulan; dengan pemisah tinggal {=dross_sn_kg} kg ({=dross_sn_pct} Sn umpan), sebagian besar terikat "
          "Cu_{6}Sn_{5}. CALPHAD menunjukkan Cu sisa naik dari {=cu_sisa_250}% pada 250 °C menjadi {=cu_sisa_350}% "
          "pada 350 °C, sehingga *drossing* harus dekat liquidus. *Crude tin* (Pb {=pb_crude}%, Cu {=cu_crude}%) belum "
          "memenuhi spesifikasi LME. Pemisah *dross* menaikkan NPV setiap level, dan L1 tetap layak pada skala "
          "realistis walau *dross* berbiaya (Gambar 2)."),
    ("fig", "pemulihan_dross.png", "Gambar 2. Pengaruh pemulihan *dross* S1 pada perolehan Sn dan NPV."),
    ("h2", "3.2 Kelayakan ekonomi"),
    ("tab", "Tabel 3. Hasil tekno-ekonomi setelah pajak ({=skala} t solder/bulan, p_{0} = {=p0}).",
     ["Indikator", "L1", "L2", "L3"],
     [["CAPEX (US$ rb)", "{=capex_l1}", "{=capex_l2}", "{=capex_l3}"],
      ["OPEX tetap (US$ rb/th)", "{=opex_tetap_l1}", "{=opex_tetap_l2}", "{=opex_tetap_l3}"],
      ["OPEX variabel (US$ rb/th)", "{=opex_var_l1}", "{=opex_var_l2}", "{=opex_var_l3}"],
      ["Biaya per kg Sn (US$)", "{=lev_l1}", "{=lev_l2}", "{=lev_l3}"],
      ["NPV (US$ jt)", "{=npv_l1}", "{=npv_l2}", "{=npv_l3}"],
      ["NPV, *dross* B3 (US$ jt)", "{=npv_b3_l1}", "{=npv_b3_l2}", "{=npv_b3_l3}"],
      ["ΔNPV antarlevel (US$ jt)", "{=npv_l1}", "{=dnpv_12}", "{=dnpv_23}"],
      ["IRR", "{=irr_l1}", "{=irr_l2}", "{=irr_l3}"],
      ["*Payback* (th)", "{=pb_l1}", "{=pb_l2}", "{=pb_l3}"],
      ["Ambang p_{0}", "{=ambang_l1}", "{=ambang_l2}", "{=ambang_l3}"]],
     "Biaya per kg Sn termasuk anuitas CAPEX. Ambang p_{0}: *payable* solder kasar yang membuat NPV = 0."),
    ("p", "Ketiga level layak pada {=skala} t/bulan (Tabel 3). L2 optimum, tetapi hanya unggul US${=dnpv_12} juta "
          "atas L1, dan tambahan investasi L2 ke L3 merugi. Pembelinya smelter timah sekunder domestik (paduan, "
          "*crude tin*), smelter Pb sekunder berizin (kondensat), dan produsen solder domestik (L3), karena merek LME "
          "menuntut kapasitas jauh lebih besar."),
    ("h2", "3.3 Aturan keputusan"),
    ("fig", "pohon_keputusan.png", "Gambar 3. Aturan keputusan investasi; semua ambang dihitung model."),
    ("p", "Gambar 3 merangkum keputusan. Lapak skrap membayar solder Sn-Pb bersih ~53–55% nilai Sn [@rockaway]; "
          "solder REMIND lebih kotor, sehingga p_{0} kemungkinan di bawah ambang. REMIND mengolah ~3.500 t limbah "
          "elektronik semua jenis dalam 20 bulan [@remind2025], jadi solder realistis ≤{=skala_real} t/bulan. Di "
          "sana L1 optimum (NPV US${=npv_real_l1} juta); L2 baru unggul di atas {=x12} t/bulan (Gambar 4) dan hanya "
          "bila *payable*-nya ≥{=impas_pay} poin di atas L1. Monte Carlo pada {=skala} t/bulan memilih L0, L1, L2, "
          "dan L3 pada {=mc_l0}, {=mc_l1}, {=mc_l2}, dan {=mc_l3} iterasi, terutama karena p_{0}. Ag di atas "
          "{=ag_ambang} menggeser pilihan ke L3; acuan 0,02% berasal dari satu lot solder elektronik [@ferrell1976]. "
          "Umpan yang bergeser ke solder bebas timbal menuntut keputusan ditinjau tiap tahun."),
    ("fig", "peta_keputusan.png", "Gambar 4. Level dengan NPV tertinggi per skala dan p_{0} (L0: tidak ada level layak)."),
    ("h2", "3.4 Energi, lingkungan, dan K3"),
    ("p", "Intensitas rute L2 {=kwh_t_sn} kWh dan {=tco2_t_sn} t CO_{2} per ton Sn, dengan biaya listrik hanya "
          "{=listrik_pct} nilai Sn; {=logam_jual} logam umpan menjadi produk jual. Unit ini memerlukan perubahan "
          "Persetujuan Lingkungan dan Sertifikat Laik Operasi emisi [@pp22]. *Baghouse* menargetkan Pb 5 mg/Nm^{3}, "
          "mengacu baku mutu sektor tambang [@permenlh4]. Paparan Pb tertinggi terjadi saat pengumpanan dan "
          "pembersihan kondensor, dan dipantau terhadap nilai ambang batas 0,05 mg/m^{3} [@permenaker5]. *Dross* ber-Al "
          "yang basah dapat melepaskan arsin dan stibin, sehingga disimpan kering (Lampiran K)."),

    ("h1", "4. KESIMPULAN"),
    ("p", "(1) Fluks menaikkan logam terkumpul dengan melarutkan oksida, tetapi tidak dapat memisahkan Sn dan Pb yang "
          "larut dalam satu fasa cair. (2) Rute S0–S3 dengan pemisah *dross* memberi perolehan Sn {=rec_l1}, "
          "{=rec_l2}, dan {=rec_l3} untuk L1, L2, dan L3. (3) Pada {=skala} t/bulan, L2 optimum (NPV US${=npv_l2} "
          "juta, IRR {=irr_l2}), tetapi pada skala realistis {=skala_real} t/bulan pilihan terbaik adalah L1. (4) Semua "
          "level hanya layak bila p_{0} di bawah {=ambang_real_l1}–{=ambang_l2}; L3 baru unggul di atas {=x23} "
          "t/bulan. Rute ini menjual {=logam_jual} logam umpan sebagai produk. Data pertama yang perlu diambil: "
          "penawaran harga solder kasar dan assay Ag, Sb, Bi, As."),
]

# Daftar pustaka IEEE (hanya yang disitasi yang dicetak). Metadata jurnal dicek ke Crossref, paten ke Google
# Patents (3 dan 6 Des 2026).
PUSTAKA = {
    "brief": "Panitia ECC MetalFest ITB 2027 dan PT Daur Material Indonesia (REMIND), \"Case 02: Memisahkan timah dari "
             "timbal, meningkatkan kemurnian Sn hasil recovery board TV,\" *Case Brief Engineering Case Competition "
             "MetalFest ITB 2027*, Bandung, Indonesia, 2026.",
    "lme": "London Metal Exchange, \"Special contract rules for tin,\" London, UK. [Daring]. Tersedia: "
           "https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf "
           "(diakses 6 Des. 2026).",
    "gao2018": "J. Gao, J. Xu, B. Yang, L. Kong, B. Xu, dan Y. You, \"Isobaric (vapour + liquid) equilibria of binary "
               "Pb-Sn and Sb-Sn system at 2 Pa,\" *J. Min. Metall. Sect. B: Metall.*, vol. 54, no. 2, hlm. 243–249, "
               "2018, doi: 10.2298/JMMB180322012G.",
    "us938": "K. Govaerts dkk., \"Solder and method for producing high purity "
             "lead,\" U.S. Patent 11 839 938 B2, 12 Des. 2023.",
    "us507": "R. G. Hollis, \"Treatment of dross,\" U.S. Patent 4 678 507, 7 Jul. 1987.",
    "us761": "C. R. DiMartini, W. L. Scott, dan L. J. Bulvanoski, \"Process for the separation of copper sulfide from "
             "metallic lead entrained in a dross,\" U.S. Patent 4 033 761, 5 Jul. 1977.",
    "us370": "D. M. McDonald, \"Solder-dross mixture separation method and apparatus,\" U.S. Patent 6 666 370 B2, "
             "23 Des. 2003.",
    "cn827": "W. Dai dkk., \"Method for distilling and purifying crude tin alloy in vacuum,\" CN Patent 101570827B, 1 Sep. 2010.",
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
    "pp22": "Pemerintah Republik Indonesia, *Peraturan Pemerintah Nomor 22 Tahun 2021 tentang Penyelenggaraan "
            "Perlindungan dan Pengelolaan Lingkungan Hidup*, Jakarta, 2021.",
    "rockaway": "Rockaway Recycling, \"Scrap metal prices: 40–49% Sn solder; solder dross,\" Rockaway, NJ, USA. "
                "[Daring]. Tersedia: https://rockawayrecycling.com/metal/40-49-sn-solder/ (diakses 6 Des. 2026).",
    "remind2025": "REMIND, \"REMIND secures US$1.3 million to revolutionize e-waste recycling,\" remind.co.id, "
                  "23 Mei 2025. [Daring]. Tersedia: https://remind.co.id/news/remind-secures-us1-3-million-to-"
                  "revolutionize-e-waste-recycling/ (diakses 6 Des. 2026).",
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
    ("B", "Neraca Massa dan Perolehan", ["fig:diagram_alir_aliran.png", "model:2.", "model:3."]),
    ("C", "Termodinamika Distilasi Vakum (MIVM)", ["model:3b."]),
    ("D", "Kelarutan Cu di Lelehan S1 (CALPHAD)", ["model:3c."]),
    ("E", "Energi, Emisi, dan Operasi Kampanye", ["model:4.", "model:4b."]),
    ("F", "Tekno-ekonomi, Arus Kas, dan Skenario Dross", ["model:5.", "model:5b."]),
    ("G", "Ambang p0, Titik Silang Skala, dan Peta Keputusan", ["model:6.", "model:7.", "model:8."]),
    ("H", "Unsur Minor (Ag, Sb, Bi, As)", ["model:7b."]),
    ("I", "Analisis Ketidakpastian", ["fig:ketidakpastian.png", "model:9.1", "model:9.2", "model:9.3", "model:10."]),
    ("J", "Validasi dan Konteks REMIND", ["model:11.", "model:12."]),
    ("K", "K3 dan Lingkungan", ["md:EA/lampiran/Lampiran_K_K3_lingkungan.md"]),
    ("L", "Peta Jalan dan Gerbang Keputusan", ["fig:peta_jalan.png", "md:EA/lampiran/Lampiran_L_peta_jalan.md"]),
]

ABSTRAK = _isi(ABSTRAK)
ISI = _isi(ISI)
