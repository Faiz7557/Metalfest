"""Isi Extended Abstract (satu sumber untuk DOCX dan PDF).

Markup inline: **tebal**, *miring*, _{subskrip}, ^{superskrip}, [@kunci] atau [@a; @b] untuk sitasi IEEE
(nomor diberikan otomatis menurut urutan kemunculan pertama). Angka hasil model ditulis {=kunci} dan diisi dari
model/angka_naskah.json, lalu model/angka_fp.json (angka Full Paper, sama-sama dari case02_model.py). Kunci yang
bentrok nilainya diambil dari angka_naskah.json; versi Full Paper-nya tersedia dengan awalan fp_. Kunci yang tidak
ada membuat build gagal.
"""
import json
import re
import sys
from pathlib import Path

_MODEL = Path(__file__).resolve().parents[2] / "model"
_NASKAH = json.loads((_MODEL / "angka_naskah.json").read_text(encoding="utf-8"))
_FP = json.loads((_MODEL / "angka_fp.json").read_text(encoding="utf-8"))["angka"]
_ANGKA = {**{"fp_" + k: v for k, v in _FP.items()}, **_FP, **_NASKAH}
PLACEHOLDER = re.compile(r"\{=(\w+)\}")


def _isi(x):
    """Ganti {=kunci} dengan angka model; tanda minus memakai U+2212 dan ditulis di depan lambang mata uang."""
    if isinstance(x, str):
        return PLACEHOLDER.sub(lambda m: _ANGKA[m.group(1)].replace("-", "−"), x).replace("US$−", "−US$")
    if isinstance(x, (list, tuple)):
        return type(x)(_isi(v) for v in x)
    return x


# Kapital tiap awal kata sesuai kaidah (kata tugas "dari", "melalui" huruf kecil); istilah asing miring.
# Nama file memakai judul polos tanpa markup dan tanpa titik dua (Windows).
JUDUL = ("Optimasi Tingkat Kemurnian Timah dari Solder *Board* TV melalui Distilasi Vakum Bertahap "
         "Berbasis Kelayakan Tekno-Ekonomi")
JUDUL_FILE = JUDUL.replace("*", "").replace(":", "")
TIM = "IRIS x GMBB"

# Ganti sebelum submit (tanpa logo kampus).
PENULIS = "Faiz Iqbal I'tishom^{1}, Nathanael Orlando Situmorang^{2}, Khairunnisa Keisha Anjani^{1}"
AFILIASI = ["^{1}Teknologi Sains Data, Fakultas Teknologi Maju dan Multidisiplin, Universitas Airlangga",
            "^{2}Teknik Sipil, Fakultas Teknik, Universitas Gadjah Mada"]

ABSTRAK = (
    "PT Daur Material Indonesia (REMIND) menjual solder kasar Sn-Pb dari *board* TV apa adanya, padahal Sn menyumbang "
    "96% nilai Sn+Pb-nya. Fluks tidak memisahkan keduanya karena Sn dan Pb larut sempurna dalam satu fasa cair. Rute "
    "bertahap yang diusulkan ialah *liquation* (S0), *drossing* Cu_{6}Sn_{5} dengan pemisah *dross* (S1), dan distilasi "
    "vakum pada {=t_s2} °C dan {=p_s2} Pa (S2), dinilai secara termodinamika dan tekno-ekonomi. S2 menghasilkan *crude tin* {=kadar_l2}% Sn (L2) dengan perolehan Sn {=rec_l2}. Pada skala brief "
    "({=skala} t solder/bulan), L2 dan paduan Sn-Pb (L1) hampir setara, dengan nilai kini bersih (NPV) US${=npv_l2} "
    "juta dan US${=npv_l1} juta; L2 baru unggul mulai {=x12} t/bulan. Pada batas atas laju historis REMIND "
    "(~{=skala_real} t/bulan), tidak ada level yang layak: NPV L1 US${=npv_real_l1} juta, rata-rata Monte Carlo "
    "US${=mc_real_rata_l1} juta, dan median US${=mc_real_med_l1} juta. Rata-rata NPV L2 pada {=skala} t pun negatif "
    "(US${=mc_rata_l2} juta). Karena itu, *crude tin* adalah target kemurnian, tetapi REMIND perlu menjalankan Fase 0 "
    "(US${=f0_biaya_lo}–{=f0_biaya_hi} ribu) sebelum membangun; aturan bergerbangnya menurunkan peluang rugi dari "
    "{=rugi_sekarang} menjadi {=f0_rugi_total}."
)

KATA_KUNCI = ["*crude tin*", "distilasi vakum", "kelayakan tekno-ekonomi", "nilai informasi", "solder Sn-Pb"]

# Blok: ("h1"|"h2"|"p", teks) | ("fig", nama_file, caption) | ("tab", caption, header, rows, catatan)
ISI = [
    ("h1", "1. PENDAHULUAN"),
    ("p", "REMIND membongkar *board* TV dengan *dismantling machine furnace* dan menjual solder kasar (43,4% Sn; "
          "40,1% Pb; 9,9% Al; 4,6% Cu) tanpa diolah [@brief]. Pada {=skala} t/bulan dan harga London Metal Exchange "
          "(LME), solder itu memuat {=sn_umpan_th} t Sn/tahun senilai US${=nilai_sn_th} juta. Bila REMIND kini menerima "
          "55% nilai Sn (p_{0}; asumsi, mendekati bayaran lapak skrap AS [@rockaway]), ~US${=nilai_tertinggal} "
          "juta/tahun tertinggal di pembeli."),
    ("p", "Fluks menaikkan logam terukur ~15% dengan melarutkan kulit oksida, tetapi rasio Sn/Pb tetap ~1,1, dalam "
          "rentang papan sirkuit cetak (PCB) TV (Gambar 1a). Sn dan Pb larut sempurna dalam satu fasa cair [@gao2018], "
          "dan oksidasi selektif mengikis Sn lebih dulu (Gambar 1b), sehingga pemisahan memerlukan fasa uap. Cu dari PCB "
          "juga larut dan mengikat Sn sebagai Cu_{6}Sn_{5}; tanpa pemisah, {=dross_pct_mentah} Sn umpan tertahan di "
          "*dross*."),
    ("fig", "ea_masalah.png", "Gambar 1. (a) Rasio Sn/Pb [@adie2017; @jsdewes]; (b) Ellingham [@janaf]."),
    ("p", "**Tujuan**: menentukan sampai kemurnian berapa pemurnian layak dan pada skala berapa jawabannya berubah. "
          "Empat level dibandingkan dengan kondisi sekarang (L0, menjual solder kasar): L1 paduan S-Pb55Sn45 "
          "[@iso9453], L2 *crude tin* ~98% Sn, L3v Sn ≥99,85% lewat lintasan vakum kedua (VD2), dan L3 katode ≥99,9% "
          "Sn. **Kontribusi**: unit prosesnya sudah dikenal industri [@us938; @ep409]; kajian ini menyumbang kurva NPV "
          "terhadap kemurnian per skala dan aturan bergerbang berbasis nilai informasi. **Lingkup**: {=skala} t "
          "solder/bulan ({=skala_real} t, batas atas laju historis [@remind2025], sebagai uji bawah), umur 10 tahun, "
          "dan diskonto 12% [@brief]. **Batasan**: p_{0}, *payable*, Ag, Sb, Bi, dan As belum terukur (asumsi: "
          "Lampiran A)."),

    ("h1", "2. METODOLOGI"),
    ("h2", "2.1 Pemilihan rute"),
    ("tab", "Tabel 1. Pembanding rute pemisahan Pb dari paduan Sn-Pb.",
     ["Rute", "Prinsip", "Kendala"],
     [["Distilasi vakum (dipilih)", "Pb menguap, β_{Pb} ~10^{4}", "~1.000 °C, tungku vakum"],
      ["Kristalisasi", "kristal kaya Pb", "dibatasi eutektik 61,9% Sn"],
      ["Proses Harris", "oksidasi basa selektif", "Sn ikut terbuang sebagai stanat"],
      ["Elektrorefining sulfat", "PbSO_{4} tak larut", "anode separuh Pb, *slime* besar"],
      ["Elektrorefining fluosilikat", "Sn dan Pb mengendap", "tidak memisahkan [@yang2025]"]],
     "Distilasi tanpa reagen, dan Pb menjadi produk jual."),
    ("p", "Pada S0 (Gambar 2), solder dilelehkan pada 250–350 °C, lalu Al dan Fe padat diangkat sebagai *skim*. Di S1, "
          "lelehan didinginkan ke ~250 °C agar Cu mengapung sebagai Cu_{6}Sn_{5}, lalu sulfur mengikat Cu sisa "
          "[@us938]. *Dross* membawa lelehan ~1,5 kg/kg [@us507; @us761]; pemisah *dross* mengembalikan {=pulih_a} "
          "lelehan itu [@us370]. Cabang L1 menyesuaikan paduan ke S-Pb55Sn45. S2 menguapkan Pb pada {=t_s2} °C dan "
          "{=p_s2} Pa, titik industri dengan Pb sisa 1,0% [@us938]. VD2 (L3v) [@us022] dan elektrorefining sulfat (L3) "
          "[@ep409] hanya dibuka bila uji kadar (*assay*) umpan mendukung."),
    ("h2", "2.2 Model dan data"),
    ("p", "Faktor pemisahan β_{Pb} = γ_{Pb}p°_{Pb}/(γ_{Sn}p°_{Sn}) dihitung dengan *molecular interaction volume "
          "model* (MIVM) [@tao2000; @gao2018] dan kelarutan Cu di S1 dengan CALPHAD [@pycalphad; @nist]. Kelayakan "
          "dihitung inkremental terhadap L0 sebagai NPV = Σ_{t=1}^{10} ΔFCF_{t}/1,12^{t} − CAPEX, dengan ΔFCF arus kas "
          "bebas tambahan dan belanja modal (CAPEX) setara AACE Kelas 5 [@aacere], termasuk pengendalian Pb, *payable* "
          "Sn 85/93/98% (L1/L2/L3 dan L3v), pajak 22% [@uu7], dan susut 16 tahun [@pmk72]. Sebanyak {=n_param} masukan "
          "diacak 10.000 kali (Monte Carlo, p_{0} tetap), dan nilai informasi parsial (EVPPI) menunjukkan data yang "
          "dapat mengubah keputusan (Lampiran I)."),

    ("fig", "ea_diagram_alir.png", "Gambar 2. Diagram alir dan neraca massa (kg/bulan)."),
    ("h1", "3. HASIL DAN PEMBAHASAN"),
    ("h2", "3.1 Neraca massa dan kemurnian"),
    ("tab", "Tabel 2. Kemurnian dan perolehan Sn per level ({=skala} t solder/bulan).",
     ["Level", "Produk", "Sn (%)", "Perolehan Sn"],
     [["L1", "paduan S-Pb55Sn45", "{=kadar_l1}", "{=rec_l1}"],
      ["L2", "*crude tin*", "{=kadar_l2}", "{=rec_l2}"],
      ["L3v", "Sn99,85 bila *assay* lolos", "{=kadar_l3vok}", "{=rec_l3v}"],
      ["L3", "katode", "≥99,9*", "{=rec_l3}"]],
     "*Target. Spesifikasi LME: Sn ≥99,85%, Pb ≤0,050% [@lme]."),
    ("fig", "ea_jendela_operasi.png", "Gambar 3. Jendela operasi S1 dan S2."),
    ("p", "Kehilangan Sn terbesar terjadi di S1. Dengan pemisah, *dross* masih menahan {=dross_sn_kg} kg Sn/bulan "
          "({=dross_sn_pct} Sn umpan); tanpa pemisah, NPV L2 menjadi US${=npv_l2_tanpa} juta. Menurut CALPHAD, Cu sisa "
          "naik dari {=cu_sisa_250}% pada 250 °C ke {=cu_sisa_350}% pada 350 °C (Gambar 3a), sehingga *drossing* harus "
          "dekat *liquidus*. Pada titik desain S2, MIVM memberi Pb kesetimbangan {=pb_mivm_metallo}% (Gambar 3b). "
          "*Crude tin* (Pb {=pb_crude}%, Cu {=cu_crude}%, Sb {=sb_crude}%) belum memenuhi spesifikasi LME (Tabel 2). "
          "L3v hanya lolos bila Sb umpan ≤{=sb_maks}, padahal acuan Sb 0,125% [@ferrell1976]; dalam Monte Carlo, L3v "
          "lolos pada {=p_lolos} iterasi."),
    ("h2", "3.2 Kemurnian optimum per skala"),
    ("tab", "Tabel 3. Hasil tekno-ekonomi setelah pajak ({=skala} t solder/bulan, p_{0} = {=p0}).",
     ["Indikator", "L1", "L2", "L3v", "L3"],
     [["CAPEX (US$ ribu)", "{=capex_l1}", "{=capex_l2}", "{=capex_l3v}", "{=capex_l3}"],
      ["NPV kasus dasar (US$ juta)", "{=npv_l1}", "{=npv_l2}", "{=npv_l3v}", "{=npv_l3}"],
      ["IRR", "{=irr_l1}", "{=irr_l2}", "{=irr_l3v}", "{=irr_l3}"],
      ["Rata-rata NPV Monte Carlo", "{=mc_rata_l1}", "{=mc_rata_l2}", "{=mc_rata_l3v}", "{=mc_rata_l3}"],
      ["Peluang NPV > 0", "{=mcp_l1}", "{=mcp_l2}", "{=mcp_l3v}", "{=mcp_l3}"],
      ["NPV pada {=skala_real} t", "{=npv_real_l1}", "{=npv_real_l2}", "{=npv_real_l3v}", "{=npv_real_l3}"],
      ["Rata-rata pada {=skala_real} t", "{=mc_real_rata_l1}", "{=mc_l2_real}", "{=mc_l3v_real}", "{=mc_l3_real}"]],
     "L3v pada Sb umpan 0,125%; bila *assay* lolos, NPV US${=npv_l3vok} juta."),
    ("p", "L1 dan L2 hampir setara pada {=skala} t/bulan (Tabel 3), karena CAPEX tungku menghabiskan selisih harga "
          "*crude tin*. Gambar 4 menunjukkan bahwa nilai terbesar berasal dari pengeluaran Pb bila skalanya cukup, "
          "sedangkan kemurnian yang tidak lolos spesifikasi tidak dibayar (L3v-a). L1 layak mulai {=x_l1} t/bulan, L2 "
          "unggul mulai {=x12} t/bulan, dan L3 di atas {=x23} t/bulan (Gambar 5). Nilai p_{0}, CAPEX, dan harga tungku "
          "paling menggerakkan NPV L2 (Gambar 6a). L2 impas pada harga Sn US${=h_l2} ribu/t, yang hanya dilampaui "
          "rata-rata tahunan 2025 selama 2016–2025 (Gambar 6b)."),
    ("fig", "ea_kurva_kemurnian.png", "Gambar 4. NPV terhadap kadar Sn per skala."),
    ("fig", "ea_peta_keputusan.png", "Gambar 5. Level terbaik menurut skala dan p_{0}."),
    ("fig", "ea_kepekaan.png", "Gambar 6. Kepekaan NPV L2 dan harga Sn [@imffred]."),
    ("h2", "3.3 Ketidakpastian dan aturan keputusan"),
    ("p", "Kasus dasar bukan nilai harapan. Pada {=skala} t/bulan, rata-rata Monte Carlo semua level negatif (L2 "
          "tertinggi), dan L0 terbaik pada {=mc_l0} iterasi (Gambar 7a); rata-rata L2 baru positif mulai ~{=x_mc_l2} "
          "t/bulan. Nilai p_{0} membalik jawaban: bila p_{0} = 50%, pilihan pada {=skala} t menjadi {=p50_pilih}, "
          "sedangkan pada 60%, L0 terbaik pada {=p60_l0} iterasi. Data paling bernilai ialah p_{0} (EVPPI "
          "US${=evppi_p0} ribu), lalu kuotasi paduan dan penawaran CAPEX (Gambar 7b)."),
    ("fig", "ea_ketidakpastian.png", "Gambar 7. Monte Carlo dan nilai data Fase 0."),
    ("p", "Fase 0 selama 6 bulan (US${=f0_biaya_lo}–{=f0_biaya_hi} ribu) mengukur data itu beserta tonase, *assay*, "
          "uji pemisah, dan uji distilasi, serta menanyakan status produk ke Kementerian Lingkungan Hidup (KLH). "
          "Membangun L2 sekarang merugi pada {=rugi_sekarang} kasus. Dengan aturan bergerbang (Gambar 8), REMIND "
          "membangun pada {=f0_bangun} kasus, peluang rugi turun ke {=f0_rugi_total}, dan harapan NPV naik ke "
          "US${=f0_aturan} ribu. Pada {=skala_real} t, cukup langkah tanpa biaya: faktur, tonase, dan minat "
          "pembeli. L1 beroperasi sekitar bulan 23 dan L2 bulan 36 (Gambar 9)."),
    ("fig", "ea_pohon_keputusan.png", "Gambar 8. Aturan bergerbang (panah kanan: gagal)."),
    ("fig", "ea_peta_jalan.png", "Gambar 9. Peta jalan bergerbang (jalur AMDAL)."),
    ("h2", "3.4 Pasar, perizinan, energi, dan K3"),
    ("p", "Permendag 6/2026 melarang ekspor paduan timah, skrap timah, dan timah batangan <99,9% Sn [@permendag6], "
          "sehingga L1, L2, dan kondensat harus dijual ke pembeli domestik berizin. *Crude tin* belum memiliki standar "
          "produk dan berisiko tetap berstatus limbah B3 [@permenlhk6]. Peleburan timah hitam wajib AMDAL pada semua "
          "besaran [@permenlhk4]. L2 menjual {=rec_l2} Sn umpan sebagai *crude tin* dan {=pb_kondensat_pct} Pb sebagai "
          "kondensat (Gambar 10a), dengan listrik {=kwh_t_sn} kWh dan {=tco2_t_sn} t CO_{2} per ton Sn (Gambar 10b). "
          "*Baghouse* menargetkan Pb 5 mg/Nm^{3} [@permenlh4], paparan Pb dipantau terhadap nilai ambang batas "
          "0,05 mg/m^{3} [@permenaker5], dan *dross* ber-Al disimpan kering untuk mencegah pelepasan arsin dan stibin "
          "(Lampiran K)."),
    ("fig", "ea_aliran_energi.png", "Gambar 10. Tujuan logam dan listrik per t Sn."),

    ("h1", "4. KESIMPULAN"),
    ("p", "(1) Fluks tidak memisahkan Sn dan Pb; pemisahannya memerlukan distilasi vakum. (2) Kemurnian yang dituju "
          "ialah *crude tin* {=kadar_l2}% Sn, yang unggul atas paduan mulai {=x12} t/bulan pada kasus dasar dan positif "
          "menurut rata-rata Monte Carlo mulai ~{=x_mc_l2} t/bulan. (3) Pada {=skala} t/bulan, NPV L2 US${=npv_l2} juta "
          "setara L1, tetapi rata-ratanya US${=mc_rata_l2} juta; pada ~{=skala_real} t/bulan tidak ada level yang "
          "layak. (4) REMIND sebaiknya menjalankan Fase 0, dimulai dari faktur p_{0} dan minat pembeli domestik "
          "berizin, dan membangun hanya bila uji gabungan Gambar 8 lolos. Elektrorefining ditunda sampai Ag umpan "
          "≥{=ag} atau skala ≥{=x23} t/bulan."),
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

# Pustaka Full Paper ikut dimuat: lampiran yang sama dengan Full Paper menyitasinya. Hanya yang disitasi yang dicetak.
sys.path.insert(0, str(Path(__file__).parent))
from pustaka_fp import PUSTAKA as _PUSTAKA_FP  # noqa: E402

PUSTAKA.update(_PUSTAKA_FP)

# Lampiran: (kode, judul, sumber), sama dengan Full Paper (build_fp.py). "model:<awalan judul §>" dari
# model/output_case02.md; "md:<path>" dari file markdown; "fig:<path relatif root>" menyisipkan gambar.
LAMPIRAN = [
    ("A", "Tabel Asumsi dan Sumber", ["model:1."]),
    ("B", "Neraca Massa, Perolehan, dan Spesifikasi", ["fig:fullpaper/gambar/diagram_alir.png", "model:2.", "model:2b.",
                                                       "model:3.", "model:3d."]),
    ("C", "Termodinamika dan Kinetika Distilasi Vakum", ["model:3b.", "model:4c."]),
    ("D", "Kelarutan Cu di Lelehan S1 (CALPHAD)", ["model:3c."]),
    ("E", "Energi, Emisi, Operasi Kampanye, dan Ketersediaan Tungku", ["model:4.", "model:4b.", "model:4d."]),
    ("F", "Tekno-ekonomi, Arus Kas, dan Basis Finansial", ["model:5.", "model:5b.", "model:5c.", "model:5d."]),
    ("G", "Ambang p0, Titik Silang Skala, dan Peta Keputusan", ["model:6.", "model:7.", "model:8."]),
    ("H", "Tahap Akhir dan Unsur Minor", ["model:3e.", "model:3f.", "model:7b."]),
    ("I", "Analisis Ketidakpastian", ["fig:fullpaper/gambar/ketidakpastian.png"] +
     [f"model:{k}" for k in ("9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7", "9.8", "10.1", "10.2")]),
    ("J", "Perbandingan dengan Data Luar dan Konteks REMIND", ["model:11.", "model:12."]),
    ("K", "K3 dan Lingkungan", ["md:EA/lampiran/Lampiran_K_K3_lingkungan.md"]),
    ("L", "Peta Jalan dan Gerbang Keputusan", ["md:EA/lampiran/Lampiran_L_peta_jalan.md"]),
    ("M", "CAPEX per Alat", ["model:5g."]),
    ("N", "Kurva Kemurnian, Opsi Dross, Payable, dan Kebutuhan Kas", ["model:5e.", "model:5f.", "model:5h.", "model:5i."]),
]

# Lampiran K dan L dipakai bersama Full Paper; rujukan bab/gambar Full Paper di dalamnya diganti untuk naskah ini.
RUJUKAN_EA = {"Gambar 6.3": "Gambar 8", "Gambar 7.1": "Gambar 9", "Bab 6.6": "Bab 3.3", "Tabel 6.3": "Lampiran I.5"}

# kunci angka yang dipakai naskah (dicek ulang terhadap teks PDF di build.py)
KUNCI_NASKAH = sorted(set(PLACEHOLDER.findall(ABSTRAK + repr(ISI))))
ABSTRAK = _isi(ABSTRAK)
ISI = _isi(ISI)
