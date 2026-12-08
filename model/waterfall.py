"""Waterfall perubahan model Case 02 (audit langkah 2): satu perubahan per langkah, kumulatif.

Jalankan:  python waterfall.py   ->  ../audit/waterfall.md
Model tidak diubah: perilaku lama dipanggil lewat parameter; base() dan SEBARAN diganti sementara per langkah.
"""
from pathlib import Path

import case02_model as m

BASE_BARU = m.base
SEBARAN_BARU = dict(m.SEBARAN)

# Parameter model lama (commit c14cef4) yang berbeda dari base sekarang.
LAMA = dict(s2_kopel=0, s2_p=2.0, s2_dt_industri=255, eta_vdf=0.29, s1_cu_ke_cu6sn5=0.80, s1_terbawa=0.0,
            s1_sn_per_lain=0.0, ramp=0, eksp_capex=0.0, eksp_operator=0.0, pen_pb=0.0, pay_dross_sn=0.40, s1_pulih_skenario=0)
# Sebaran Monte Carlo lama, urutan kunci sama (menentukan urutan bilangan acak, seed 42).
SEBARAN_LAMA = {
    "harga_sn": (36000, 40825, 49000), "harga_pb": (1600, 1786, 2100), "p0": (0.40, 0.55, 0.77),
    "w_v1": (0.0, 0.0, 1.0), "d_pay": (-0.05, 0.0, 0.03), "m_capex": (0.7, 1.0, 1.6), "m_opex": (0.8, 1.0, 1.3),
    "s1_dross_pulih": (0.2, 0.4, 0.7), "pay_dross_sn": (0.2, 0.4, 0.6), "s2_sn_kondensat": (0.0005, 0.0073, 0.011),
    "s2_dt_industri": (185, 255, 323), "s1_cu_sisa": (0.0005, 0.0016, 0.0086), "s3_sn_ke_katoda": (0.96, 0.975, 0.985),
    "x_ag": (0.0, 0.0002, 0.0015), "eta_vdf": (0.18, 0.29, 0.36), "v_sel": (0.25, 0.35, 0.40),
    "ce_er": (0.80, 0.85, 0.96), "s2_jam_panas": (4, 6, 10), "harga_ag": (1290, 1607, 1960),
    "pay_ag_slime": (0.5, 0.7, 0.9),
}


def ganti(d, **baru):
    """Salin dict dengan sebagian kunci diganti; kunci None dihapus, urutan dipertahankan."""
    out = {}
    for k, v in d.items():
        v = baru.pop(k, v)
        if v is not None:
            out[k] = v
    return out | baru


def sebaran_payable_bebas(seb):
    out = {}
    for k, v in seb.items():
        if k == "d_pay":
            out |= {"d_pay_L1": v, "d_pay_L2": v, "d_pay_L3": v}
        else:
            out[k] = v
    return out


# (label, override parameter kumulatif, sebaran Monte Carlo)
LANGKAH = []
p, seb = dict(LAMA), dict(SEBARAN_LAMA)
LANGKAH.append(("0. Model lama (commit c14cef4)", dict(p), dict(seb)))
p |= dict(s2_p=1.2, s2_dt_industri=29, eta_vdf=0.275)
seb = ganti(seb, s2_dt_industri=(0, 29, 323), eta_vdf=(0.17, 0.275, 0.34))
LANGKAH.append(("1. Titik desain S2 Metallo + kalibrasi η (B1)", dict(p), dict(seb)))
p |= dict(s1_cu_ke_cu6sn5=0.966)
LANGKAH.append(("2. Cu ke Cu6Sn5 96,6% (B3)", dict(p), dict(seb)))
p |= dict(s1_sn_per_lain=1.0)
LANGKAH.append(("3. Sn terikat Fe/Ni 1 kg/kg (B3)", dict(p), dict(seb)))
p |= dict(s1_terbawa=1.5)
LANGKAH.append(("4. Lelehan terbawa dross 1,5 kg/kg, median paten (B3)", dict(p), dict(seb)))
p |= dict(ramp=1)
LANGKAH.append(("5. Masa naik produksi tahun 1 (B11)", dict(p), dict(seb)))
p |= dict(eksp_capex=0.6, eksp_operator=0.25)
LANGKAH.append(("6. CAPEX dan operator ikut skala (A4)", dict(p), dict(seb)))
p |= dict(pen_pb=1.0)
LANGKAH.append(("7. Potongan Pb crude tin (A3)", dict(p), dict(seb)))
p |= dict(pay_dross_sn=0.11)
seb = ganti(seb, pay_dross_sn=(0.0, 0.11, 0.40))
LANGKAH.append(("7b. Kredit dross dikalibrasi ke harga lapak US$2,4/kg (riset)", dict(p), dict(seb)))
seb = sebaran_payable_bebas(seb)
LANGKAH.append(("8. MC: payable acak bebas per level (A3)", dict(p), dict(seb)))
seb = ganti(seb, p0=(0.40, 0.55, 0.90))
LANGKAH.append(("9. MC: p0 40-90% (A5)", dict(p), dict(seb)))
# Sebaran langkah 4 (sebelum juri ronde 2): payable L1 sempit, pemulihan dross dan tekanan S2 tidak diacak.
SEBARAN_L4 = ganti(SEBARAN_BARU, d_pay_L1=(-0.05, 0.0, 0.03), s1_pulih_a=None, capex_pulih_a=None, s2_p=None,
                   s2_sn_kondensat=(0.0005, 0.0073, 0.011))
SEBARAN_L4 = {k: v for k, v in SEBARAN_L4.items()} | {"s1_dross_pulih": (0.2, 0.4, 0.7)}
SEBARAN_L5A = ganti(SEBARAN_BARU, s2_p=None, s2_sn_kondensat=(0.0005, 0.0073, 0.011))
LANGKAH.append(("10. MC: CAPEX 0,5-2x, rentang baru lain (B10, B3); tanpa unit pemulihan dross",
                dict(s1_pulih_skenario=0, s2_kopel=0), SEBARAN_L4))
LANGKAH.append(("11a. Dari 10: pemulihan dross skenario a (pemisahan solder-dross 80%) = rute usulan",
                dict(s2_kopel=0), SEBARAN_L4))
LANGKAH.append(("11b. Alternatif dari 10: pemulihan dross skenario b (natrium sulfida)",
                dict(s1_pulih_skenario=2, s2_kopel=0), SEBARAN_L4))
LANGKAH.append(("12. Dari 11a: MC pemulihan dross 40-90%, CAPEX pemisah, payable L1 55-90% (juri ronde 2)",
                dict(s2_kopel=0), SEBARAN_L5A))
LANGKAH.append(("13. Kopel S2: suhu dari tekanan, batas tungku 1.200 °C, Sn kondensat naik dengan suhu; MC tekanan "
                "1-30 Pa", {}, SEBARAN_BARU))
# Ronde 3: REMIND membaca p0 dari faktur, jadi Monte Carlo dipatok pada p0 base (sebaran degenerate = tetap= di model).
P0_BASE = BASE_BARU()["p0"]
SEBARAN_L6 = ganti(SEBARAN_BARU, p0=(P0_BASE,) * 3)
LANGKAH.append(("14. MC bersyarat p0: p0 dipatok 55% (dari faktur REMIND) = model sekarang", {}, SEBARAN_L6))


TEMUAN = """
## Temuan

1. **Lelehan terbawa dross (langkah 4) adalah penurun terbesar.** NPV L2 turun US$0,51 juta, recovery Sn L2 turun 12,9 poin, dan peluang L2 terbaik turun 25 poin. Nilainya 1,5 kg lelehan per kg padatan, median dari paten dross Cu industri (rentang 0,8-2,8). Sumber itu analogi (dross sulfida pada bullion Pb), bukan pengukuran dross Cu6Sn5 di Sn-Pb. Paten Asarco membebaskan lelehan terbawa itu lewat perlakuan natrium sulfida, jadi pemulihan dross (s1_dross_pulih, 40%) adalah tuas perbaikan yang belum dimodelkan.
2. **Masa naik produksi (langkah 5) paling menggeser pilihan L1 lawan L2.** Peluang L2 terbaik turun 23 poin walaupun NPV L2 hanya turun US$0,12 juta. Penyebabnya, L2 diberi porsi tahun 1 yang lebih kecil (35%) daripada L1 (50%). Kedua porsi itu diturunkan dari jadwal peta jalan Lampiran L, bukan dari data, dan jadwal itu sendiri masih dikritik di butir B11.
3. **Titik desain Metallo (langkah 1) tidak mengubah NPV.** Efisiensi tungku dikalibrasi ulang ke 600 kWh/t, dan biaya listrik memang kurang dari 1% nilai Sn. Koreksi suhu penting untuk kebenaran termodinamika, tidak untuk keputusan level.
3b. **Kalibrasi kredit dross ke harga lapak (langkah 7b) adalah penurun terbesar kedua.** Dari 40% ke 11% nilai Sn dross (US$8,8 menjadi US$2,4 per kg dross), NPV L2 turun US$0,53 juta ke US$0,20 juta, dan ambang p0 L2 turun dari 66,5% ke 58,2%. Base p0 55% kini hanya 3 poin di bawah ambang, jadi kelayakan sangat peka terhadap p0 dan harga dross. Pembanding lapak adalah dross oksida di AS, bukan dross Cu6Sn5 di Indonesia.
4. **Skala dan potongan Pb (langkah 6-7) tidak mengubah apa pun pada 7,5 t,** karena keduanya bernilai netral di basis. Skala hanya menggeser titik silang L2-L3 menjauh. Pada varian apa pun titik silang itu ≥28 t solder/bulan, jauh di atas skala brief, sehingga L3 tidak relevan untuk REMIND sekarang.
5. **Perubahan sebaran Monte Carlo (langkah 9-10) menaikkan peluang L0 dari 37% ke 59%.** Kenaikan ini datang dari batas atas p0 90% dan CAPEX 2× yang dipilih tim. Angka 59% mencerminkan pilihan sebaran, bukan temuan tentang proses.
6. **Pemulihan logam dari dross (11a, 11b) memulihkan sebagian besar kelayakan.** Pemisahan solder-dross 80% (US 6.666.370) menaikkan NPV L2 ke US$0,67 juta. Perlakuan natrium sulfida (US 4.033.761) menaikkan ke US$0,77 juta. Pada skala realistis 4,4 t, L1 kembali layak dengan ambang p0 61-63%, bahkan bila dross akhirnya diperlakukan sebagai limbah B3 (59-61%). CAPEX skenario b masih asumsi tim.
8. **Mengacak asumsi kebaruan (langkah 12) menggeser peluang dari L1 ke L2 dan L0.** Payable paduan L1 kini 55-90% (batas bawah = harga lapak solder bersih), pemulihan pemisah dross 40-90%, dan CAPEX pemisah 0,5-2x. Peluang L1 terbaik turun dari 33% ke 12%, L2 naik dari 23% ke 37%, L0 naik dari 37% ke 44%. Base case tidak berubah; yang berubah adalah seberapa yakin rekomendasinya.
9. **Kopel S2 (langkah 13) hampir tidak mengubah keputusan.** Tungku 10 Pa mencapai Pb 1% bila suhu dinaikkan ke ~1.146 °C (masih di bawah batas tungku 1.200 °C); biayanya energi dan sedikit Sn tambahan di kondensat. NPV L2 baru turun di bawah L1 di atas ~27 Pa. Bila tungku 10 Pa dijalankan pada 982 °C tanpa menaikkan suhu, Pb crude 5,5% dan L2 kalah dari L1: suhu operasi, bukan tekanan semata, yang menentukan.
10. **Memakai p0 dari faktur (langkah 14) membalik pesan Monte Carlo pada 7,5 t.** Dengan p0 dipatok 55%, peluang L0 turun dari 46% ke 7% dan L2 terbaik naik dari 31% ke 54%; rata-rata NPV L2 menjadi positif (Lampiran I). Peluang L0 46% sebelumnya terutama berasal dari sebaran p0 40-90% yang dipilih tim, padahal REMIND mengetahui p0-nya sendiri. Pada skala realistis 4,4 t gambarnya lain: walau p0 55%, median NPV L1 sedikit negatif, karena payable paduan dan pemulihan dross condong ke bawah. Di sana alasan "data dulu" adalah payable paduan dan pemisah dross, bukan p0.
7. **Implementasi cocok dengan hitungan juri.** Payable acak bebas memberi 62% (juri 62%). Eksponen CAPEX 0,6 memberi silang L2-L3 36,2 t (juri 36-38 t).
"""


def pasang(over, seb):
    m.base = lambda: dict(BASE_BARU(), **over)
    m.SEBARAN = seb


def ukur(over, seb, s=7.5):
    pasang(over, seb)
    p = m.base()
    npv = {lv: m.tea(p, lv, s)["npv"] for lv in m.LEVEL}
    _, best, _, _ = m.monte_carlo(s)
    return {"rec": m.recovery(m.neraca(p, s))["L2"][0], "npv": npv, "terbaik": m.terbaik(p, s)[0],
            "ambang": m.ambang_p0(p, "L2", s), "x12": m.silang_skala(p, "L1", "L2"),
            "x23": m.silang_skala(p, "L2", "L3"), "best": best}


def f(x, d=2):
    return "–" if x is None else m.n(x, d)


def main():
    hasil = [(lab, ukur(over, seb)) for lab, over, seb in LANGKAH]
    h0 = hasil[0][1]
    # Uji: langkah 0 mereproduksi model lama (output_case02.md di commit c14cef4)
    lama = {"L1": 1.381734e6, "L2": 1.530342e6, "L3": 1.246001e6}
    for lv, v in lama.items():
        assert abs(h0["npv"][lv] - v) / v < 0.005, (lv, h0["npv"][lv])
    assert abs(h0["best"]["L2"] - 0.81) < 0.01 and abs(h0["x12"] - 5.0) < 0.1 and abs(h0["x23"] - 17.6) < 0.1, h0
    i10 = next(i for i, (lab, _) in enumerate(hasil) if lab.startswith("10."))
    akhir = hasil[i10][1]
    assert abs(hasil[i10 + 1][1]["npv"]["L2"] - m.tea(BASE_BARU(), "L2", 7.5)["npv"]) < 1, hasil[i10 + 1]
    assert hasil[i10 - 1][1]["npv"] == akhir["npv"], "langkah 9 dan 10 harus berbeda hanya di sebaran MC"
    assert hasil[-1][1]["npv"] == hasil[i10 + 1][1]["npv"], "langkah 12-14 hanya mengubah sebaran MC dan kopel S2"
    pasang({}, SEBARAN_BARU)
    assert hasil[-1][1]["best"] == m.monte_carlo(7.5, tetap={"p0": P0_BASE})[1], "langkah 14 harus = MC model sekarang"

    # Cek silang angka juri, keduanya terhadap model lama
    j1 = ukur(LAMA, sebaran_payable_bebas(SEBARAN_LAMA))["best"]
    pasang(dict(LAMA, eksp_capex=0.6), SEBARAN_LAMA)
    simpan = {lv: dict(m.LEVEL[lv]) for lv in m.LEVEL}
    for lv in m.LEVEL:   # juri: hanya S3 yang ikut skala; S0-S1 dipindah ke bagian tetap
        m.LEVEL[lv]["capex_s2"] += m.LEVEL[lv]["capex_s01"]
        m.LEVEL[lv]["capex_s01"] = 0.0
    x23_juri = m.silang_skala(m.base(), "L2", "L3")
    m.LEVEL.update(simpan)
    x23_kedua = m.silang_skala(m.base(), "L2", "L3")
    pasang({}, SEBARAN_BARU)

    L = ["# Waterfall perubahan model Case 02 (7,5 t solder/bulan)\n",
         "> Dihasilkan `model/waterfall.py`. Perubahan diterapkan kumulatif, satu per langkah. Langkah 0 "
         "mereproduksi model lama (commit c14cef4), langkah 14 sama dengan `output_case02.md` sekarang (keduanya "
         "dijaga assert). Langkah 1-7 mengubah base case; langkah 8-14 hanya sebaran Monte Carlo dan kopel S2 "
         "(base case tetap). "
         "NPV setelah pajak, US$ juta; MC = Monte Carlo 10.000 iterasi, seed 42.\n",
         "| Langkah | Rec. Sn L2 | NPV L1 | NPV L2 | NPV L3 | Terbaik | Ambang p0 L2 | Silang L1-L2 (t) | "
         "Silang L2-L3 (t) | MC: L1 terbaik | MC: L2 terbaik | MC: L3 terbaik | MC: L0 |",
         "|" + "---|" * 13]
    sebelum = None
    for lab, h in hasil:
        L.append("| " + " | ".join([lab, m.pct(h["rec"]), *[f(h["npv"][lv] / 1e6) for lv in m.LEVEL],
                                    h["terbaik"], m.pct(h["ambang"]), f(h["x12"], 1), f(h["x23"], 1),
                                    *[m.pct(h["best"][k], 0) for k in ("L1", "L2", "L3", "L0")]]) + " |")
    L.append("\n## Kontribusi tiap langkah terhadap NPV L2\n")
    L.append("| Langkah | ΔNPV L2 (US$ juta) | Δ MC L2 terbaik (poin) | Δ MC L0 (poin) |\n|---|---|---|---|")
    for (lab, h), (_, g) in zip(hasil[1:], hasil):
        if lab.startswith("11"):   # alternatif: dibandingkan dengan langkah 10, bukan baris sebelumnya
            g = akhir
        if lab.startswith("12"):   # lanjut dari 11a, bukan dari alternatif 11b
            g = hasil[i10 + 1][1]
        L.append(f"| {lab} | {f((h['npv']['L2'] - g['npv']['L2']) / 1e6)} | "
                 f"{f((h['best']['L2'] - g['best']['L2']) * 100, 0)} | {f((h['best']['L0'] - g['best']['L0']) * 100, 0)} |")
    L.append("\n## Cek silang terhadap hitungan juri (model lama)\n")
    L.append("| Uji | Juri | Model |\n|---|---|---|")
    L.append(f"| Payable acak bebas per level: peluang L2 terbaik @7,5 t (E-02) | 62% | {m.pct(j1['L2'], 0)} "
             f"(L1 {m.pct(j1['L1'], 0)}, L3 {m.pct(j1['L3'], 0)}, L0 {m.pct(j1['L0'], 0)}) |")
    L.append(f"| CAPEX S3 ikut skala (eksponen 0,6): silang L2-L3 (E-01) | 36-38 t | {f(x23_juri, 1)} t "
             f"(bila S0-S1 juga ikut skala: {f(x23_kedua, 1)} t) |")
    L.append("\n## Interaksi masa naik produksi dan skala (model sekarang)\n")
    L.append("| Varian | Silang L1-L2 (t) | Silang L2-L3 (t) | NPV L1 | NPV L2 |\n|---|---|---|---|---|")
    p = m.base()
    for lab, d in (("Model sekarang", {}), ("Operator tetap (eksp_operator 0)", dict(eksp_operator=0)),
                   ("Tanpa masa naik produksi", dict(ramp=0)),
                   ("Tanpa masa naik produksi, operator tetap", dict(ramp=0, eksp_operator=0))):
        q = dict(p, **d)
        L.append(f"| {lab} | {f(m.silang_skala(q, 'L1', 'L2'), 1)} | {f(m.silang_skala(q, 'L2', 'L3'), 1)} | "
                 f"{f(m.tea(q, 'L1', 7.5)['npv'] / 1e6)} | {f(m.tea(q, 'L2', 7.5)['npv'] / 1e6)} |")
    L.append(TEMUAN)
    out = Path(__file__).resolve().parent.parent / "audit" / "waterfall.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"OK: {out}")


if __name__ == "__main__":
    main()
