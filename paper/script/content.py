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
JUDUL = ("Aturan Keputusan Bergerbang untuk Pemurnian Solder Sn-Pb Board TV: "
         "Kapan Membangun dan sampai Kemurnian Berapa")
JUDUL_FILE = JUDUL.replace(":", "")
TIM = "IRIS x GMBB"

# Ganti sebelum submit (tanpa logo kampus).
PENULIS = "Faiz Iqbal I'tishom^{1}, Nathanael Orlando Situmorang^{2}, Khairunnisa Keisha Anjani^{1}"
AFILIASI = ["^{1}Teknologi Sains Data, Fakultas Teknologi Maju dan Multidisiplin, Universitas Airlangga",
            "^{2}Teknik Sipil, Fakultas Teknik, Universitas Gadjah Mada"]

ABSTRAK = (
    "PT Daur Material Indonesia (REMIND) menjual solder kasar Sn-Pb dari *board* TV apa adanya, padahal Sn "
    "menyumbang 96% nilai Sn+Pb-nya. Rute "
    "*liquation* (S0), *drossing* Cu_{6}Sn_{5} dengan pemisah *dross* (S1), distilasi vakum (S2), dan "
    "elektrorefining sulfat (S3) diuji secara termodinamika dan tekno-ekonomi (Monte Carlo). Pada {=skala_real} t solder/bulan, nilai kini bersih (NPV) paduan Sn-Pb (L1) "
    "US${=npv_real_l1} juta, tetapi mediannya US${=mc_real_med_l1} juta karena *payable* paduan, pemulihan *dross*, "
    "dan harga *dross* belum diukur; data uji awal (Fase 0) bernilai ≤US${=nilai_f0_real} ribu. Aturannya “data dahulu, "
    "baru bangun”: bangun L1 (atau L1 dan L2 sekaligus) hanya bila NPV-nya ≥0 dengan semua data Fase 0 (pada "
    "*payable* solder kasar {=p0}, pemulihan {=pulih_a}, dan *dross* dijual, paduan dibayar ≥{=pay_g0_real_80} nilai Sn); tungku *crude tin* "
    "{=sn_crude}% Sn (L2) bila pembeli membayar *crude tin* ≥{=sel_l2_real_12} poin *payable* di atas paduan."
)

KATA_KUNCI = ["aturan keputusan", "*crude tin*", "distilasi vakum", "*dross*", "solder Sn-Pb"]

# Blok: ("h1"|"h2"|"p", teks) | ("fig", nama_file, caption) | ("tab", caption, header, rows, catatan)
ISI = [
    ("h1", "1. PENDAHULUAN"),
    ("p", "REMIND membongkar *board* TV dengan *dismantling machine furnace* dan menjual solder kasar (43,4% Sn; "
          "40,1% Pb; 9,9% Al; 4,6% Cu) tanpa diolah [@brief]. Pada harga London Metal Exchange (LME), Sn bernilai "
          "96% dari Sn+Pb, jadi kemurnian Sn lebih menentukan daripada energi."),
    ("p", "Fluks menaikkan logam per massa sampel ~15% karena melarutkan kulit oksida sehingga tetesan "
          "solder bergabung, tetapi rasio Sn/Pb hampir tetap (1,10 menjadi 1,08): Sn dan Pb larut sempurna dalam satu "
          "fasa cair [@gao2018]. Pemisahan memerlukan fasa kedua: uap, kristal, garam tak larut (PbSO_{4}), atau oksida selektif."),
    ("p", "**Tujuan**: menentukan sampai kemurnian berapa pemurnian layak dan pada skala berapa "
          "jawabannya berubah. Tiga level dibandingkan dengan kondisi sekarang (L0: solder dijual pada p_{0} = "
          "{=p0}): L1 paduan Sn-Pb bersih, L2 *crude tin* ~99% Sn, dan L3 katode ≥99,9% Sn. "
          "**Kontribusi**: pemulihan *dross* sudah dipraktikkan industri [@us507; @us761; @us370]; kajian ini "
          "menyumbang aturan bergerbang per skala, termasuk kapan *tidak* membangun. **Lingkup**: unit pemurnian di lokasi REMIND, {=skala} t solder/bulan, umur 10 tahun, diskonto 12% "
          "[@brief]. **Batasan**: Ag, Sb, Bi, As belum diukur. **Asumsi**: Lampiran A."),

    ("h1", "2. METODOLOGI"),
    ("h2", "2.1 Pemilihan rute"),
    ("tab", "Tabel 1. Pembanding rute pemisahan Pb dari paduan Sn-Pb.",
     ["Rute", "Prinsip", "Kendala"],
     [["Distilasi vakum (dipilih)", "Pb menguap", "suhu ~1.000 °C"],
      ["Kristalisasi", "kristal kaya Pb", "dibatasi eutektik 61,9% Sn"],
      ["Distilasi dua tahap", "Pb <0,05%", "0,1 Pa, 1.250 °C"],
      ["Klorinasi, Harris", "garam selektif", "reagen, residu Pb"],
      ["Elektrorefining langsung", "PbSO_{4} tak larut", "*slime* Pb ~50%"]],
     "Distilasi dipilih: tanpa reagen dan Pb menjadi produk; tahap kedua [@cn827] melampaui batas tungku."),
    ("p", "Pada S0 (Gambar 1), solder dilelehkan pada 250–350 °C dan Al serta Fe padat "
          "diangkat sebagai *skim*. Di S1, lelehan didinginkan ke ~250 °C agar Cu mengkristal sebagai Cu_{6}Sn_{5} yang "
          "mengapung dan diangkat, lalu sulfur mengikat Cu sisa hingga ≤0,5%, batas "
          "umpan distilasi [@us938]. Padatan *dross* membawa lelehan ~1,5 kg/kg, analogi dari *dross* *bullion* Pb [@us507; @us761]. "
          "Pemisah *dross* mengembalikan {=pulih_a} lelehan itu ke S1, sesuai perolehan 80–90% mesin "
          "pemisah solder-*dross* oksida [@us370]; karena *dross* kristal belum diuji di mesin itu, perolehannya diacak "
          "40–90%. Di S2, Pb diuapkan pada "
          "{=t_s2} °C dan {=p_s2} Pa, titik industri yang menghasilkan *crude tin* ber-Pb 1,0% [@us938]. Di S3, Pb "
          "mengendap sebagai PbSO_{4} dalam elektrolit sulfat, dan katode mencapai 99,998% Sn dari anode ber-Pb 2,16% "
          "[@ep409]."),
    ("fig", "diagram_alir_kolom.png",
     "Gambar 1. Diagram alir S0–S3 dengan pemisah *dross* dan neraca massa (kg/bulan) pada {=skala} t solder/bulan."),
    ("h2", "2.2 Model dan data"),
    ("p", "Kelarutan Cu di S1 dihitung dengan CALPHAD (pycalphad [@pycalphad], "
          "basis data solder NIST [@nist]). Kadar Pb di *crude tin* dihitung dengan *molecular interaction volume "
          "model* (MIVM) Pb-Sn [@tao2000; @gao2018], yang memberi {=pb_mivm_metallo}% Pb pada titik industri itu. "
          "*Dross* S1 diserahkan ke "
          "pemanfaat limbah B3 berizin [@pp22] dengan kompensasi US${=kredit_dross_kg}/kg, setara harga lapak *dross* "
          "solder AS [@rockaway_dross]; skenario tanpa kompensasi berbiaya Rp{=biaya_b3}/kg ditampilkan berdampingan. "
          "Kelayakan dihitung inkremental terhadap L0 dengan belanja modal (CAPEX), biaya operasi (OPEX), pajak 22%, "
          "dan masa naik produksi. Sebanyak {=n_param} parameter tak pasti diuji dengan Monte Carlo 10.000 iterasi (Lampiran I)."),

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
          "pada 350 °C, sehingga *drossing* harus dekat *liquidus*. *Crude tin* (Pb {=pb_crude}%, Cu {=cu_crude}%) belum "
          "memenuhi spesifikasi LME. Pemisah *dross* menaikkan NPV setiap level, dan L1 tetap layak pada "
          "{=skala_real} t/bulan walau *dross* berbiaya (Gambar 2; Lampiran B dan F)."),
    ("fig", "pemulihan_dross.png", "Gambar 2. Pengaruh pemulihan *dross* S1 pada perolehan Sn dan NPV."),
    ("h2", "3.2 Kelayakan ekonomi"),
    ("tab", "Tabel 3. Hasil tekno-ekonomi setelah pajak ({=skala} t solder/bulan, p_{0} = {=p0}).",
     ["Indikator", "L1", "L2", "L3"],
     [["CAPEX (US$ ribu)", "{=capex_l1}", "{=capex_l2}", "{=capex_l3}"],
      ["OPEX (US$ ribu/th)", "{=opex_l1}", "{=opex_l2}", "{=opex_l3}"],
      ["NPV (US$ juta)", "{=npv_l1}", "{=npv_l2}", "{=npv_l3}"],
      ["NPV, *dross* B3 (US$ juta)", "{=npv_b3_l1}", "{=npv_b3_l2}", "{=npv_b3_l3}"],
      ["IRR", "{=irr_l1}", "{=irr_l2}", "{=irr_l3}"],
      ["*Payback* (th)", "{=pb_l1}", "{=pb_l2}", "{=pb_l3}"],
      ["Ambang p_{0}", "{=ambang_l1}", "{=ambang_l2}", "{=ambang_l3}"]],
     "Ambang p_{0}: *payable* solder kasar yang membuat NPV = 0."),
    ("p", "Pada asumsi dasar, ketiga level layak pada {=skala} t/bulan (Tabel 3). L2 optimum, tetapi hanya unggul "
          "US${=dnpv_12} juta atas L1, dan tambahan investasi L2 ke L3 merugi. Pembelinya *smelter* timah sekunder, "
          "*smelter* Pb berizin (kondensat), dan produsen solder (L3); bila produk tetap berstatus "
          "limbah B3, hanya pemegang izin yang boleh membeli, sehingga status ditanyakan bersama kuotasi. *Payable* produk 85/93/98% nilai Sn (paduan: Pb dibayar 60% LME) adalah "
          "asumsi; satu-satunya pembanding pasar, lapak skrap AS, membayar solder Sn-Pb bersih ~53–55% "
          "[@rockaway]."),
    ("h2", "3.3 Aturan keputusan"),
    ("p", "Setiap gerbang (Gambar 3) adalah satu uji gabungan: bangun bila NPV ≥ 0 dengan semua data Fase 0 "
          "sekaligus. G0 mendahului L1, G1 mendahului L2, dan G2 mendahului L3; pra-gerbang G0a menyaring data sebelum "
          "AMDAL (Gambar 6). Ambang tunggal tidak boleh digabung: *payable* paduan {=pay_g0_real_80} dan pemulihan "
          "{=pulih_min_l1_real}, masing-masing di ambangnya, bersama memberi NPV L1 "
          "US${=gab_npv_real} juta pada {=skala_real} t/bulan. Laju historis REMIND (~3.500 t limbah elektronik dalam "
          "20 bulan [@remind2025]) setara ~{=skala_real} t solder/bulan bila semuanya *board* TV. Di "
          "bawah {=skala_min_l1} t/bulan tidak ada level yang layak, pada {=skala_real} t/bulan L1 optimum, dan L2 "
          "unggul di atas {=x12} t/bulan (Gambar 4), sehingga pertumbuhan dapat meloloskan G1."),
    ("p", "Batas tungku {=t_s2_maks} °C berasal dari *listing* tungku lab lain [@dming] (asumsi konservatif). Pada "
          "10 Pa suhu harus naik ke {=t_s2_10pa} °C (NPV L2 US${=npv_l2_10pa} juta); pada {=t_s2} °C *crude tin* "
          "membawa lebih banyak Pb (US${=npv_l2_10pa_982} juta). Karena itu, G1 memakai tekanan dan suhu jaminan "
          "vendor."),
    ("fig", "pohon_keputusan.png", "Gambar 3. Aturan keputusan bergerbang (sumber: Lampiran L)."),
    ("fig", "peta_keputusan.png", "Gambar 4. Level dengan NPV tertinggi per skala dan p_{0} (L0: tidak ada level layak)."),
    ("p", "Monte Carlo memakai p_{0} = {=p0} (asumsi; dibaca dari faktur di Fase 0). Pada {=skala} t/bulan, L0–L3 "
          "terpilih pada {=mc_l0}, {=mc_l1}, {=mc_l2}, dan {=mc_l3} iterasi, dan rata-rata NPV L2 tertinggi "
          "(US${=mc_rata_l2} juta); pada {=skala_real} t/bulan, NPV L1 hanya {=mc_real_layak_l1} berpeluang positif, "
          "tetapi pada p_{0} 50% L2 rata-rata positif dan pada 60% peluang L0 {=p0s60_real_l0} (Lampiran I.4). "
          "Nilai data Fase 0, yaitu batas atas biayanya, US${=nilai_f0_real} ribu pada {=skala_real} t/bulan, terbesar dari "
          "*payable* paduan dan CAPEX (Gambar 5). Ag di atas ambang panel B ({=ag_ambang_real} pada {=skala_real} t, {=ag_ambang} pada {=skala} t) "
          "menggeser pilihan ke L3; acuan 0,02% dari satu lot solder elektronik [@ferrell1976]."),
    ("fig", "nilai_data.png", "Gambar 5. Nilai data Fase 0 (Lampiran I.5 dan I.6)."),
    ("h2", "3.4 Energi, lingkungan, dan K3"),
    ("p", "Listrik tambahan L2 {=kwh_t_sn} kWh dan {=tco2_t_sn} t CO_{2} per ton Sn, biayanya "
          "{=listrik_pct} nilai Sn; {=logam_jual} Sn+Pb umpan menjadi produk jual. Unit ini memerlukan perubahan "
          "Persetujuan Lingkungan, kemungkinan besar melalui AMDAL (Lampiran K; Gambar 6), dan Surat Kelayakan Operasional (SLO) instalasi pengendali emisi [@pp22]. "
          "*Baghouse* menargetkan Pb 5 mg/Nm^{3} (acuan tambang [@permenlh4]). Paparan Pb, tertinggi saat pembersihan kondensor, "
          "dipantau terhadap nilai ambang batas 0,05 mg/m^{3} [@permenaker5]. *Dross* ber-Al "
          "yang basah dapat melepaskan arsin dan stibin, sehingga disimpan kering (Lampiran K)."),

    ("fig", "peta_jalan_kolom.png", "Gambar 6. Peta jalan bergerbang (Lampiran L.1; arsir: bersyarat)."),
    ("h1", "4. KESIMPULAN"),
    ("p", "(1) Fluks tidak memisahkan Sn dan Pb yang larut dalam satu fasa cair. (2) Pada asumsi dasar, L2 "
          "optimum pada {=skala} t/bulan (NPV US${=npv_l2} juta, IRR {=irr_l2}), L1 pada {=skala_real} t/bulan, dan L3 "
          "baru unggul pada puluhan t/bulan; L2 menjual {=logam_jual} Sn+Pb umpan, Pb tertangkap sebagai kondensat. (3) Pada laju historis REMIND, peluang NPV L1 negatif lebih dari 50%; "
          "REMIND sebaiknya menjalankan Fase 0 dahulu (Lampiran L.2) "
          "dan membangun hanya bila uji gabungan Gambar 3 lolos."),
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
               "in-sulfuric-acid-solutions (diakses 6 Des. 2026).",
    "ep409": "R. Figueroa Martínez dan X. R. Nóvoa Rodríguez, \"Electrolytic sulphuric acid bath and method for tin "
             "electrorefining,\" European Patent 3 385 409 B1, 27 Nov. 2019.",
    "pycalphad": "R. Otis dan Z.-K. Liu, \"pycalphad: CALPHAD-based computational thermodynamics in Python,\" *J. Open "
                 "Res. Softw.*, vol. 5, no. 1, hlm. 1, 2017, doi: 10.5334/jors.140.",
    "nist": "U. R. Kattner, \"NIST solder database (NIST-solder.tdb),\" National Institute of Standards and Technology, "
            "Gaithersburg, MD, USA, 2017. [Daring]. Tersedia: https://www.metallurgy.nist.gov/phase/solder/ (diakses 6 Des. "
            "2026).",
    "tao2000": "D. P. Tao, \"A new model of thermodynamics of liquid mixtures and its application to liquid alloys,\" "
               "*Thermochim. Acta*, vol. 363, no. 1–2, hlm. 105–113, 2000, doi: 10.1016/S0040-6031(00)00603-1.",
    "pp22": "Pemerintah Republik Indonesia, *Peraturan Pemerintah Nomor 22 Tahun 2021 tentang Penyelenggaraan "
            "Perlindungan dan Pengelolaan Lingkungan Hidup*, Jakarta, 2021.",
    "rockaway_dross": "Rockaway Recycling, \"Solder dross/drippings: current scrap prices,\" Rockaway, NJ, USA. "
                      "[Daring]. Tersedia: https://rockawayrecycling.com/metal/solder-dross/ (diakses 8 Des. 2026).",
    "rockaway": "Rockaway Recycling, \"40–49% Sn solder: current scrap prices,\" Rockaway, NJ, USA. "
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
    # --- sumber yang hanya dipakai di lampiran ---
    # inisial penulis pertama belum dicek ke halaman depan paten
    "us022": "Coletti dkk. (Metallo Belgium), \"Improved method for producing high purity lead,\" U.S. Patent Application "
             "2022/0074022 A1, 10 Mar. 2022.",
    "iso9453": "International Organization for Standardization, *Soft solder alloys: Chemical compositions and forms*, "
               "ISO 9453:2006, Jenewa, Swiss, 2006.",
    "jia2013": "G.-B. Jia, B. Yang, dan D.-C. Liu, \"Deeply removing lead from Pb-Sn alloy with vacuum distillation,\" "
               "*Trans. Nonferrous Met. Soc. China*, vol. 23, no. 6, hlm. 1822–1831, 2013, "
               "doi: 10.1016/S1003-6326(13)62666-7.",
    "kong2012": "L. Kong, B. Yang, Y. Li, B. Xu, D. Liu, dan G. Jia, \"Application of MIVM for Pb-Sn system in vacuum "
                "distillation,\" *Metall. Mater. Trans. B*, vol. 43, no. 6, hlm. 1649–1656, 2012, "
                "doi: 10.1007/s11663-012-9726-3.",
    "pu2018": "Z. Pu, J. Han, Y. Li, Y. Dai, B. Yang, dan A. Wang, \"Removal of arsenic from crude tin by vacuum "
              "distillation,\" *Mater. Trans.*, vol. 59, no. 2, hlm. 311–315, 2018, doi: 10.2320/matertrans.M2017303.",
    "yang2025": "Y. Yang, Z. Wang, X. Wang, W. Xu, H. Yuan, Q. Liu, R. Xu, dan L. Yang, \"Efficient electrolytic refining "
                "of crude solder assisted by additives in a fluosilicic acid system,\" *Materials*, vol. 18, no. 17, "
                "Art. no. 4122, 2025, doi: 10.3390/ma18174122.",
    "mysteel": "Mysteel, \"Xi dianjie jinglian chejian sheji [Desain bengkel elektrorefining timah],\" ensiklopedia daring, 2009. "
               "[Daring]. Tersedia: https://baike.mysteel.com/doc/view/49568.html (diakses 6 Des. 2026).",
    "chmm": "Hunan CHMM Metallurgy Engineering Co., Ltd., \"Lead-tin vacuum distillation unit,\" spesifikasi produk. "
            "[Daring]. Tersedia: https://www.chmme.com/metal-vacuum-distillation-furnace/lead-distillation-furnace/"
            "pb-vacuum-distillation-unit.html (diakses 6 Des. 2026).",
    "alibaba": "Alibaba.com, \"Tin lead vacuum distillation furnace (CHMM, kapasitas 6 t/d),\" listing produk. [Daring]. "
               "Tersedia: https://www.alibaba.com/product-introduction/Tin-Lead-vacuum-distillation-furnace_"
               "1600114642312.html (diakses 6 Des. 2026).",
    "dming": "Henan Dming Technology Co., Ltd., \"1200c vacuum distillation furnace for lead-tin alloy purification,\" "
             "Made-in-China.com. [Daring]. Tersedia: https://dmingfurnace.en.made-in-china.com/product/vdWGFiHArMVz/"
             "China-1200c-Vacuum-Distillation-Furnace-for-Lead-Tin-Alloy-Purification.html (diakses 6 Des. 2026).",
    "metalcharts": "MetalCharts, \"Scrap lead prices per pound,\" 18 Sep. 2026. [Daring]. Tersedia: "
                   "https://metalcharts.org/scrap-lead-prices (diakses 6 Des. 2026).",
    "kemenlh2026": "Kementerian Lingkungan Hidup, \"Soroti potensi pembuangan limbah liar, Menteri LH: Kontrak pengolahan "
                   "B3 wajib ke pengelola, bukan transporter,\" 15 Agu. 2026. [Daring]. Tersedia: "
                   "https://www.kemenlh.go.id/news/detail/soroti-potensi-pembuangan-limbah-liar-menteri-lh-kontrak-"
                   "pengolahan-b3-wajib-ke-pengelola-bukan-transporter (diakses 6 Des. 2026).",
    "bpjs": "BPJS Ketenagakerjaan, \"Berapa besaran iuran JHT, JKK, JKM, JP dan JKP?,\" 17 Des. 2025. [Daring]. "
            "Tersedia: https://www.bpjsketenagakerjaan.go.id/artikel/18913/artikel-berapa-besaran-iuran-jht-jkk-jkm-jp-"
            "dan-jkp (diakses 6 Des. 2026).",
    "kepgub703": "Gubernur Banten, *Keputusan Gubernur Banten Nomor 703 Tahun 2025 tentang Penetapan Upah Minimum "
                 "Kabupaten/Kota di Provinsi Banten Tahun 2026*, Serang, 2025.",
    "hukumonline2026": "Firyalfatin, \"Kemendag terbitkan dua Permendag ekspor, aturan dipangkas untuk komoditas "
                       "strategis,\" *Hukumonline*, 9 Apr. 2026. [Daring]. Tersedia: https://www.hukumonline.com/berita/"
                       "a/kemendag-terbitkan-dua-permendag-ekspor--aturan-dipangkas-untuk-komoditas-strategis-"
                       "lt69d74b8c702e6/ (diakses 6 Des. 2026).",
    "uu7": "Pemerintah Republik Indonesia, *Undang-Undang Nomor 7 Tahun 2021 tentang Harmonisasi Peraturan "
           "Perpajakan*, Jakarta, 2021.",
    "pmk72": "Menteri Keuangan Republik Indonesia, *Peraturan Menteri Keuangan Nomor 72 Tahun 2023 tentang Penyusutan "
             "Harta Berwujud dan/atau Amortisasi Harta Tak Berwujud untuk Keperluan Perpajakan*, Jakarta, 2023.",
    "pp35": "Pemerintah Republik Indonesia, *Peraturan Pemerintah Nomor 35 Tahun 2021 tentang Perjanjian Kerja Waktu "
            "Tertentu, Alih Daya, Waktu Kerja dan Waktu Istirahat, dan Pemutusan Hubungan Kerja*, Lembaran Negara RI "
            "Tahun 2021 Nomor 45.",
    "permenlhk4": "Menteri Lingkungan Hidup dan Kehutanan Republik Indonesia, *Peraturan Menteri LHK Nomor 4 Tahun "
                  "2021 tentang Daftar Usaha dan/atau Kegiatan yang Wajib Memiliki Analisis Mengenai Dampak Lingkungan "
                  "Hidup, Upaya Pengelolaan Lingkungan Hidup dan Upaya Pemantauan Lingkungan Hidup atau Surat Pernyataan "
                  "Kesanggupan Pengelolaan dan Pemantauan Lingkungan Hidup*, Berita Negara RI Tahun 2021 Nomor 267.",
    "bi2026": "Pokja Kalkulator Hijau, *Kalkulator Hijau v2*, Bank Indonesia, Jakarta, Mei 2026, Lampiran 1. [Daring]. "
              "Tersedia: https://www.bi.go.id/id/fungsi-utama/stabilitas-sistem-keuangan/Keuangan-Hijau/Documents/"
              "Materi_Kalkulator_Hijau-2026.pdf (diakses 7 Des. 2026).",
    "osha": "U.S. Occupational Safety and Health Administration, \"Lead,\" 29 CFR 1910.1025. [Daring]. Tersedia: "
            "https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.1025 (diakses 6 Des. 2026).",
    "permenlhk6": "Menteri Lingkungan Hidup dan Kehutanan Republik Indonesia, *Peraturan Menteri LHK Nomor 6 Tahun 2021 "
                  "tentang Tata Cara dan Persyaratan Pengelolaan Limbah Bahan Berbahaya dan Beracun*, Jakarta, 2021.",
    "pp50": "Pemerintah Republik Indonesia, *Peraturan Pemerintah Nomor 50 Tahun 2012 tentang Penerapan Sistem "
            "Manajemen Keselamatan dan Kesehatan Kerja*, Jakarta, 2012.",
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
    ("I", "Analisis Ketidakpastian", ["fig:ketidakpastian.png", "model:9.1", "model:9.2", "model:9.3", "model:9.4", "model:9.5",
                                          "model:9.6", "model:10.1", "model:10.2"]),
    ("J", "Validasi dan Konteks REMIND", ["model:11.", "model:12."]),
    ("K", "K3 dan Lingkungan", ["md:EA/lampiran/Lampiran_K_K3_lingkungan.md"]),
    ("L", "Peta Jalan dan Gerbang Keputusan", ["md:EA/lampiran/Lampiran_L_peta_jalan.md", "fig:peta_jalan.png"]),
]

# kunci angka yang dipakai naskah (dicek ulang terhadap teks PDF di build.py)
KUNCI_NASKAH = sorted(set(PLACEHOLDER.findall(ABSTRAK + repr(ISI))))
ABSTRAK = _isi(ABSTRAK)
ISI = _isi(ISI)
