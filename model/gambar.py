"""Gambar untuk EA/lampiran: diagram alir bernomor (BFD + tabel aliran) dan peta keputusan level.

Jalankan: python gambar.py  -> ../EA/lampiran/gambar/*.png. Angka diambil langsung dari case02_model.
"""
import math
import statistics
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter
import matplotlib.transforms as mtransforms

import case02_model as m

OUT = pathlib.Path(__file__).resolve().parent.parent / "EA" / "lampiran" / "gambar"
TEKS, TEKS2, GRID = "#191919", "#666666", "#e6e6e6"
LEVEL_WARNA = {"L0": "#e6e6e6", "L1": "#84b9f3", "L2": "#338ced", "L3": "#1757ac"}  # ordinal, tervalidasi
plt.rcParams.update({"font.size": 7.5, "text.color": TEKS, "axes.labelcolor": TEKS,
                     "xtick.color": TEKS2, "ytick.color": TEKS2, "axes.edgecolor": TEKS2})

ALIRAN = [  # (no, kunci neraca, nama, tujuan)
    (1, "umpan", "Solder kasar", "dari pembongkaran board REMIND"),
    (2, "skim_S0", "Skim S0 (Al, Fe)", "jual ke peleburan Al / pengolah B3 berizin"),
    (3, "dross_S1", "Dross S1 (Cu6Sn5 + oksida)", "ke pemanfaat limbah B3 berizin"),
    (4, "paduan_S1", "Paduan Sn-Pb bersih", "produk L1, atau umpan S2"),
    (5, "kondensat_S2", "Kondensat Pb", "jual ke smelter Pb sekunder berizin"),
    (6, "crude_S2", "Crude tin", "produk L2, atau anode S3"),
    (7, "katoda_S3", "Katode Sn", "produk L3 (target ≥99,9% Sn)"),
    (8, "slime_S3", "Slime anode S3 (PbSO4, Ag)", "jual ke refiner logam mulia/Pb"),
]


def angka(x, fmt=",.0f"):
    return format(x, fmt).replace(",", "_").replace(".", ",").replace("_", ".")


def kotak(ax, x, y, w, h, judul, sub):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
                                fc="#ffffff", ec=TEKS, lw=1.0))
    ax.text(x, y + 0.035, judul, ha="center", va="center", fontsize=7.5, weight="bold")
    ax.text(x, y - 0.035, sub, ha="center", va="center", fontsize=7, color=TEKS2)


def panah(ax, a, b, no=None):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=1.0, shrinkA=0, shrinkB=0))
    if no is not None:
        ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, str(no), ha="center", va="center", fontsize=7,
                weight="bold", bbox=dict(boxstyle="circle,pad=0.2", fc="#ffffff", ec=TEKS, lw=0.8))


def diagram_alir(p, s):
    nb = m.neraca(p, s)
    fig = plt.figure(figsize=(6.1, 4.6))
    ax = fig.add_axes([0, 0.45, 1, 0.55])
    ax.set_xlim(0, 1), ax.set_ylim(0, 1), ax.axis("off")
    xs, y, w, h = (0.15, 0.38, 0.61, 0.84), 0.6, 0.18, 0.2
    unit = [("S0 Liquation", "250–350 °C"), ("S1 Drossing", "+ pemisah dross"),
            ("S2 Distilasi vakum", f"~{angka(m.t_operasi(p) - 273)} °C, {angka(p['s2_p'], 'g')} Pa"),
            ("S3 Elektrorefining", f"sulfat, {angka(p['v_sel'], '.2f')} V")]
    for x, (j, sb) in zip(xs, unit):
        kotak(ax, x, y, w, h, j, sb)
    panah(ax, (0.0, y), (xs[0] - w / 2, y), 1)
    panah(ax, (xs[0] + w / 2, y), (xs[1] - w / 2, y))
    panah(ax, (xs[1] + w / 2, y), (xs[2] - w / 2, y), 4)
    panah(ax, (xs[2] + w / 2, y), (xs[3] - w / 2, y), 6)
    panah(ax, (xs[3] + w / 2, y), (1.0, y), 7)
    for x, no in zip(xs, (2, 3, 5, 8)):
        panah(ax, (x, y - h / 2), (x, 0.2), no)
    for x, lv in ((xs[1] + w / 2 + 0.025, "L1"), (xs[2] + w / 2 + 0.025, "L2"), (0.93, "L3")):
        ax.plot([x, x], [y + h / 2 + 0.03, y + h / 2 + 0.11], color=LEVEL_WARNA[lv], lw=3, solid_capstyle="round")
        ax.text(x, y + h / 2 + 0.16, f"produk {lv}", ha="center", fontsize=7, weight="bold")
    ax.text(0.01, 0.99, f"Basis {angka(s, 'g')} t solder kasar/bulan; nomor = aliran di tabel",
            fontsize=7, color=TEKS2, va="top")

    tb = fig.add_axes([0.02, 0.04, 0.96, 0.42])
    tb.axis("off")
    rows = []
    for no, k, nama, tujuan in ALIRAN:
        a = nb[k]
        tot = sum(a.values())
        rows.append([str(no), nama, angka(tot), angka(a["sn"]), angka(a["pb"]), angka(a["sn"] / tot * 100, ".1f"),
                     tujuan])
    t = tb.table(cellText=rows, colLabels=["No", "Aliran", "Total", "Sn", "Pb", "Sn (%)", "Tujuan"],
                 colWidths=[0.04, 0.3, 0.08, 0.07, 0.07, 0.07, 0.37], loc="upper center", cellLoc="left")
    t.auto_set_font_size(False)
    t.set_fontsize(7)
    for (r, c), cell in t.get_celld().items():
        cell.set_edgecolor(GRID)
        cell.set_height(0.1)
        if r == 0:
            cell.set_text_props(weight="bold")
    fig.text(0.02, 0.01, "Satuan kg/bulan, logam saja (reagen dan oksigen tidak dihitung).\nSn katode 100% adalah "
                         "artefak model; target spesifikasi ≥99,9%.", fontsize=7, color=TEKS2)
    fig.savefig(OUT / "diagram_alir_aliran.png", dpi=300)
    plt.close(fig)
    return nb


KODE = {"L0": 0, "L1": 1, "L2": 2, "L3": 3}


def peta_keputusan(p):
    a, b = math.log10(2), math.log10(200)
    skala = [10 ** (a + i * (b - a) / 59) for i in range(60)]
    p0s = [0.35 + i * 0.55 / 44 for i in range(45)]
    z = [[KODE[m.terbaik(dict(p, p0=q), s)[0]] for s in skala] for q in p0s]
    fig, ax = plt.subplots(figsize=(3.05, 2.7), layout="constrained")
    ax.pcolormesh(skala, [q * 100 for q in p0s], z, cmap=ListedColormap(list(LEVEL_WARNA.values())),
                  vmin=-0.5, vmax=3.5, shading="nearest", edgecolors="face")
    ax.set_xscale("log")
    ax.set_xlabel("Skala (t solder kasar/bulan)")
    ax.set_ylabel("p0: payable solder kasar (%)")
    for lv, c in KODE.items():  # label langsung tiap wilayah: identitas tidak hanya lewat warna
        sel = [(math.log10(skala[j]), p0s[i] * 100) for i, r in enumerate(z) for j, v in enumerate(r) if v == c]
        if sel:
            ly = sum(y for _, y in sel) / len(sel) if lv == "L0" else 40
            ax.text(10 ** (sum(x for x, _ in sel) / len(sel)), ly, lv,
                    ha="center", va="center", fontsize=9, weight="bold", color="#ffffff" if c >= 2 else TEKS)
    for sk, lab, dy in ((m.S_REAL, f"realistis\n{angka(m.S_REAL, 'g')} t", -9), (7.5, f"brief\n{angka(7.5, 'g')} t", 7)):
        ax.plot(sk, p["p0"] * 100, "o", ms=5, mfc="#ffffff", mec=TEKS, mew=1.1)
        ax.text(sk, p["p0"] * 100 + dy, lab, ha="center", va="center", fontsize=7, linespacing=1.0,
                bbox=dict(boxstyle="round,pad=0.15", fc="#ffffff", ec="none", alpha=0.85))
    ax.set_xticks([2, 5, 10, 20, 50, 100, 200], ["2", "5", "10", "20", "50", "100", "200"])
    fig.savefig(OUT / "peta_keputusan.png", dpi=300)
    plt.close(fig)
    return z, skala, p0s


def diagram_alir_kolom(p, s, nb):
    """Gambar 1 naskah (satu kolom, 7,6 cm): unit bertumpuk, unit pemisah dross di S1, aliran berlabel massa."""
    W, H = 3.05, 4.5
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W), ax.set_ylim(0, H), ax.axis("off")       # satuan sumbu = inci
    x, w, h = 1.3, 1.3, 0.42
    ys = (3.75, 2.7, 1.65, 0.6)
    unit = [("S0 Liquation", "250–350 °C"), ("S1 Drossing", "~250 °C, Cu₆Sn₅ + S"),
            ("S2 Distilasi vakum", f"~{angka(m.t_operasi(p) - 273.15)} °C, {angka(p['s2_p'], 'g')} Pa"),
            ("S3 Elektrorefining", f"sulfat, {angka(p['v_sel'], '.2f')} V")]
    for y, (j, sb) in zip(ys, unit):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc="#ffffff", ec=TEKS, lw=0.9))
        ax.text(x, y + 0.08, j, ha="center", va="center", fontsize=7.5, weight="bold")
        ax.text(x, y - 0.1, sb, ha="center", va="center", fontsize=7, color=TEKS2)
    kg = lambda k: angka(sum(nb[k].values()))
    sn = lambda k: angka(nb[k]["sn"] / sum(nb[k].values()) * 100, ".1f")

    def ar(a, b, no=None, **kw):
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.9, shrinkA=0, shrinkB=0,
                                                        **kw))
        if no:
            ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, str(no), ha="center", va="center", fontsize=7,
                    weight="bold", bbox=dict(boxstyle="circle,pad=0.15", fc="#ffffff", ec=TEKS, lw=0.7))

    ar((x, H - 0.05), (x, ys[0] + h / 2), 1)
    ax.text(x + 0.12, H - 0.1, f"solder {kg('umpan')} kg/bulan\n{sn('umpan')}% Sn", fontsize=7, va="top",
            linespacing=1.1)
    for (y1, y2), no, k, lv in zip(zip(ys, ys[1:] + (None,)), (None, 4, 6, 7), (None, "paduan_S1", "crude_S2",
                                                                               "katoda_S3"), (None, "L1", "L2", "L3")):
        bawah = y2 + h / 2 if y2 else 0.02
        ar((x, y1 - h / 2), (x, bawah), no)
        if k:
            ym = (y1 - h / 2 + bawah) / 2
            ax.plot([0.06, 0.06], [ym - 0.17, ym + 0.17], color=LEVEL_WARNA[lv], lw=3, solid_capstyle="round")
            mutu = "≥99,9" if lv == "L3" else sn(k)          # kadar katoda 100% = artefak neraca
            ax.text(0.13, ym, f"{lv}\n{kg(k)} kg\n{mutu}% Sn", fontsize=7, va="center", linespacing=1.1)
    # aliran samping S0, S2, S3
    for y, no, k, nama in ((ys[0], 2, "skim_S0", "skim Al"), (ys[2], 5, "kondensat_S2", "kondensat Pb"),
                           (ys[3], 8, "slime_S3", "slime Ag, PbSO₄")):
        ar((x + w / 2, y), (W - 0.03, y), no)
        ax.text(W - 0.03, y - 0.08, f"{nama}\n{kg(k)} kg", fontsize=7, ha="right", va="top", linespacing=1.1)
    # S1: dross mentah -> pemisah dross (skenario a) -> logam pulih kembali ke S1, dross ke pemanfaat
    mentah = m.neraca(dict(p, s1_pulih_a=0.0), s)["dross_S1"]
    pulih = sum(mentah.values()) - sum(nb["dross_S1"].values())
    bx, bw, bh = 2.6, 0.8, 0.42
    ax.add_patch(FancyBboxPatch((bx - bw / 2, ys[1] - bh / 2), bw, bh, boxstyle="round,pad=0,rounding_size=0.05",
                                fc="#ffffff", ec=TEKS, lw=0.9, ls=(0, (3, 1.5))))
    ax.text(bx, ys[1] + 0.08, "Pemisah", ha="center", va="center", fontsize=7.5, weight="bold")
    ax.text(bx, ys[1] - 0.1, "dross", ha="center", va="center", fontsize=7.5, weight="bold")
    ar((x + w / 2, ys[1] - 0.09), (bx - bw / 2, ys[1] - 0.09))
    ar((bx - bw / 2, ys[1] + 0.09), (x + w / 2, ys[1] + 0.09))
    ax.text(bx, ys[1] + bh / 2 + 0.04, f"logam pulih\n{angka(pulih)} kg", fontsize=7,
            ha="center", va="bottom", linespacing=1.1)
    ar((bx, ys[1] - bh / 2), (bx, ys[1] - bh / 2 - 0.3), 3)
    ax.text(W - 0.03, ys[1] - bh / 2 - 0.36, f"dross {kg('dross_S1')} kg\nke pemanfaat", fontsize=7, ha="right",
            va="top", linespacing=1.1)
    fig.savefig(OUT / "diagram_alir_kolom.png", dpi=300)
    plt.close(fig)
    return pulih


def ambang_maks(p, s):
    """Ambang p0 untuk berinvestasi: p0 di bawah ambang level mana pun berarti ada level dengan NPV > 0."""
    return max(m.ambang_p0(p, lv, s) for lv in m.LEVEL)


SKALA_POHON = (2.5, m.S_REAL, 7.5, 15, 30)


def ambang_gerbang(p):
    """Ambang tiap gerbang per skala (parameter lain pada base). Dipakai pohon keputusan dan dicek ke JSON."""
    out = {}
    for sk in SKALA_POHON:
        im = m.selisih_pay_impas(p, sk)
        out[sk] = {"l1": m.ambang_payable_l1(p, sk) - p["p0"], "pulih": m.pulih_min(p, "L1", sk),
                   "l2": im, "ag": m.ambang_ag(p, sk)}
    return out


def pohon_keputusan(p):
    """Gambar 3 naskah (satu kolom): Fase 0 lalu gerbang G0-G2, dengan tabel ambang per skala."""
    amb = ambang_gerbang(p)
    smin, pmaks = m.skala_min(p, "L1"), m.tekanan_maks(p, 7.5)
    W, H = 3.05, 5.1
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W), ax.set_ylim(0, H), ax.axis("off")
    lh = 0.125                                                         # tinggi baris 7 pt, inci

    def node(x, y, w, baris, fc="#ffffff", ec=TEKS, warna=TEKS, tebal=False):
        h = 0.1 + lh * len(baris)
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc=fc, ec=ec, lw=0.9))
        for i, t in enumerate(baris):
            ax.text(x, y + ((len(baris) - 1) / 2 - i) * lh, t, ha="center", va="center", fontsize=7,
                    color=warna, weight="bold" if tebal else "normal")
        return (x, y, w, h)

    def daun(x, y, w, lv, teks):
        return node(x, y, w, [teks], fc=LEVEL_WARNA[lv], ec=LEVEL_WARNA[lv],
                    warna="#ffffff" if lv in ("L2", "L3") else TEKS, tebal=True)

    def turun(a, b, label="ya"):
        (xa, ya, _, ha), (_, yb, _, hb) = a, b
        ax.annotate("", xy=(xa, yb + hb / 2), xytext=(xa, ya - ha / 2),
                    arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.8, shrinkA=0, shrinkB=0))
        if label:
            ax.text(xa + 0.05, (ya - ha / 2 + yb + hb / 2) / 2, label, ha="left", va="center", fontsize=7)

    def kanan(a, b):
        (xa, ya, wa, _), (xb, _, wb, _) = a, b
        ax.annotate("", xy=(xb - wb / 2, ya), xytext=(xa + wa / 2, ya),
                    arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.8, shrinkA=0, shrinkB=0))
        ax.text((xa + wa / 2 + xb - wb / 2) / 2, ya + 0.03, "tidak", ha="center", va="bottom", fontsize=7)

    xc, wc, xr, wr = 1.04, 2.0, 2.72, 0.6
    pc = lambda v: angka(v * 100, ".1f")
    f0 = node(W / 2, 4.9, 2.95, ["Fase 0: ukur skala, minta kuotasi pembeli,", "uji lab pemisah dross"],
              fc="#f2f2f2", ec=ABU2)
    q1 = node(xc, 4.35, wc, [f"Skala ≥{angka(smin, '.1f')} t solder/bulan?"])
    q2 = node(xc, 3.77, wc, ["G0: payable paduan L1 − p0 dan", "pemulihan dross ≥ tabel?"])
    l1 = daun(xc, 3.21, wc, "L1", "L1: kettle + pemisah dross")
    q3 = node(xc, 2.65, wc, ["G1: crude tin − paduan L1 ≥ tabel,",
                            f"tungku ≤{angka(pmaks, '.1f')} Pa pada ≤{angka(p['s2_t_maks'] - 273.15)} °C?"])
    l2 = daun(xc, 2.09, wc, "L2", "L2: + distilasi vakum S2")
    q4 = node(xc, 1.53, wc, ["G2: Ag ≥ tabel; Sb, Bi, As", "di bawah batas LME?"])
    l3 = daun(xc, 1.01, wc, "L3", "L3: + elektrorefining S3")
    for a_, b_ in ((f0, q1),):
        turun(a_, b_, None)
    for a_, b_ in ((q1, q2), (q2, l1), (q3, l2), (q4, l3)):
        turun(a_, b_)
    turun(l1, q3, "beroperasi"), turun(l2, q4, "beroperasi")
    for q, lv, teks in ((q1, "L0", "L0"), (q2, "L0", "L0"), (q3, "L1", "tetap L1"), (q4, "L2", "tetap L2")):
        kanan(q, daun(xr, q[1], wr, lv, teks))

    # tabel ambang per skala (parameter lain pada base)
    kol = [1.27 + 0.355 * i for i in range(len(SKALA_POHON))]
    baris = [("Skala (t/bulan)", [angka(sk, "g") for sk in SKALA_POHON]),
             ("G0: L1 − p0 (poin)", [pc(amb[sk]["l1"]) for sk in SKALA_POHON]),
             ("G0: pemulihan dross", [angka(amb[sk]["pulih"] * 100) + "%" if amb[sk]["pulih"] is not None else "–"
                                      for sk in SKALA_POHON]),
             ("G1: crude − L1 (poin)", [pc(amb[sk]["l2"]) if amb[sk]["l2"] is not None else "–"
                                       for sk in SKALA_POHON]),
             ("G2: Ag (%)", [angka(amb[sk]["ag"] * 100, ".2f") if amb[sk]["ag"] is not None else "–"
                             for sk in SKALA_POHON])]
    y0 = 0.66
    for i, (lab, sel) in enumerate(baris):
        y = y0 - i * 0.135
        ax.text(0.06, y, lab, ha="left", va="center", fontsize=7, weight="bold" if i == 0 else "normal")
        for x, t in zip(kol, sel):
            ax.text(x, y, t, ha="center", va="center", fontsize=7, weight="bold" if i == 0 else "normal")
    ax.plot([0.06, W - 0.06], [y0 - 0.068] * 2, color=ABU2, lw=0.6)
    fig.savefig(OUT / "pohon_keputusan.png", dpi=300)
    plt.close(fig)
    return amb, smin, pmaks


ABU, ABU2 = "#9a9a9a", "#cfcfcf"


def _gaya(ax, judul, koma=""):
    """Judul panel rata kiri figure (bukan sumbu, agar tidak terpotong); koma: sumbu yang memakai desimal koma."""
    ax.set_title(" ", fontsize=7, pad=3)   # sisakan ruang judul di layout
    tr = mtransforms.offset_copy(mtransforms.blended_transform_factory(ax.figure.transSubfigure, ax.transAxes),
                                 fig=ax.figure, y=3, units="points")
    ax.text(0.015, 1.0, judul, transform=tr, fontsize=7, weight="bold", va="bottom")
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    ax.tick_params(labelsize=7, length=2)
    fmt = FuncFormatter(lambda v, _: angka(v, "g").replace("-", "−"))
    for a in koma:
        (ax.xaxis if a == "x" else ax.yaxis).set_major_formatter(fmt)


SKENARIO = ((0, "tanpa pemulihan"), (1, "a: pemisahan\nsolder–dross"), (2, "b: natrium\nsulfida"))
DIJUAL, B3 = LEVEL_WARNA["L2"], ABU


def pemulihan_dross(p):
    """Gambar 3 naskah (satu kolom): pengaruh pemulihan dross pada recovery Sn L2 dan NPV, dross dijual vs B3."""
    rec = {sk: m.recovery(m.neraca(dict(p, s1_pulih_skenario=sk), 7.5))["L2"][0] for sk, _ in SKENARIO}
    npv = {(sk, s, lv, d): m.tea(dict(p, s1_pulih_skenario=sk, dross_b3=d), lv, s)["npv"] / 1e6
           for sk, _ in SKENARIO for s, lv in ((7.5, "L2"), (m.S_REAL, "L1")) for d in (0, 1)}
    fig = plt.figure(figsize=(3.05, 4.6), layout="constrained")
    a1, a2, a3 = (f.subplots() for f in fig.subfigures(3, 1, height_ratios=[0.8, 1.1, 1.1]))
    ys = [2, 1, 0]
    label = [lab for _, lab in SKENARIO]
    for y, (sk, _) in zip(ys, SKENARIO):
        a1.barh(y, rec[sk] * 100, color=DIJUAL if sk == 1 else ABU2, height=0.62)
        a1.text(rec[sk] * 100 + 1, y, angka(rec[sk] * 100, ".1f") + "%", va="center", fontsize=7)
    a1.set_yticks(ys, label, fontsize=7)
    a1.set_xlim(0, 100), a1.set_xticks([0, 25, 50, 75, 100])
    a1.set_xlabel("% Sn umpan ke crude tin", fontsize=7)
    _gaya(a1, "(a) Recovery Sn L2")
    for ax, (s, lv), judul in ((a2, (7.5, "L2"), f"(b) NPV L2, skala brief {angka(7.5, 'g')} t/bulan"),
                               (a3, (m.S_REAL, "L1"), f"(c) NPV L1, skala realistis {angka(m.S_REAL, 'g')} t/bulan")):
        for y, (sk, _) in zip(ys, SKENARIO):
            for d, dy, c in ((0, 0.17, DIJUAL), (1, -0.17, B3)):
                v = npv[(sk, s, lv, d)]
                ax.barh(y + dy, v, color=c, height=0.32, edgecolor="#ffffff", lw=0.5)
                ax.text(v + (0.02 if v >= 0 else -0.02), y + dy, angka(v, ".2f").replace("-", "−"), va="center", fontsize=7,
                        ha="left" if v >= 0 else "right")
        ax.axvline(0, color=TEKS2, lw=0.6)
        ax.set_yticks(ys, label, fontsize=7)
        ax.set_xlim(-0.4, 1.0)
        ax.set_xlabel("NPV setelah pajak (US$ juta)", fontsize=7)
        ax.grid(axis="x", color=GRID, lw=0.5), ax.set_axisbelow(True)
        _gaya(ax, judul, koma="x")
    a3.legend(handles=[plt.Rectangle((0, 0), 1, 1, fc=DIJUAL), plt.Rectangle((0, 0), 1, 1, fc=B3)],
              labels=["dross dijual ke pemanfaat", "dross limbah B3"], fontsize=7, frameon=False, ncol=2,
              loc="upper center", bbox_to_anchor=(0.35, -0.3), handlelength=1, columnspacing=0.8)
    fig.savefig(OUT / "pemulihan_dross.png", dpi=300)
    plt.close(fig)
    return rec, npv


PENDEK = {"p0": "p0 solder kasar 40–77%", "harga_sn": "harga Sn 36–49 rb US$/t",
          "d_pay": "payable produk −5/+3 poin", "m_capex": "CAPEX ×0,5–2", "m_opex": "OPEX tetap ×0,8–1,3",
          "s1_dross_pulih": "oksida dross pulih 20–70%", "s1_terbawa": "lelehan terbawa 0,8–2,8",
          "s1_sn_per_lain": "Sn terikat Fe/Ni 0–2", "pay_dross_sn": "kredit Sn dross 0–40%",
          "s2_dt_industri": "ΔT S2 0–323 K", "w_v1": "komposisi umpan Y2/V1",
          "s1_pulih_a": "pemulihan dross 40–90%", "capex_pulih_a": "CAPEX pemisah ×0,5–2",
          "s2_p": "tekanan S2 1–30 Pa", "d_pay_L1": "payable L1 −30/+5 poin"}


def ketidakpastian(p):
    """Gambar 4 naskah: (a) peluang level terbaik vs skala, (b) sebaran NPV 7,5 t, (c) tornado NPV L2."""
    fig = plt.figure(figsize=(3.05, 6.5), layout="constrained")
    a1, a2, a3 = (f.subplots() for f in fig.subfigures(3, 1, height_ratios=[1.15, 1.1, 1.15]))
    # (a) peluang tiap level terbaik (Monte Carlo)
    skala = [2, 3, 5, 7.5, 10, 15, 20, 30, 50, 100]
    _, best75, _, npv = m.monte_carlo(7.5)
    peluang = [best75 if sk == 7.5 else m.monte_carlo(sk, n=2000)[1] for sk in skala]
    lv_urut = ("L0", "L1", "L2", "L3")
    ys = [[b[lv] * 100 for b in peluang] for lv in lv_urut]
    assert all(abs(sum(b.values()) - 1) < 1e-9 for b in peluang)
    a1.stackplot(skala, ys, colors=[LEVEL_WARNA[lv] for lv in lv_urut], edgecolor="#ffffff", lw=0.6)
    bawah = [0.0] * len(skala)
    for lv, y in zip(lv_urut, ys):
        j = max(range(1, len(skala) - 1), key=lambda k: y[k])   # bukan titik tepi: label tidak terpotong
        if y[j] > 15:
            a1.text(skala[j], bawah[j] + y[j] / 2, lv, ha="center", va="center", fontsize=7, weight="bold",
                    color="#ffffff" if lv in ("L2", "L3") else TEKS)
        bawah = [b + v for b, v in zip(bawah, y)]
    a1.axvline(7.5, color=TEKS, lw=0.7, ls=(0, (3, 2)))
    pel = [f"{lv} {angka(v * 100)}%" for lv, v in best75.items()]
    a1.text(7.9, 96, f"brief 7,5 t:\n{pel[0]}, {pel[1]},\n{pel[2]}, {pel[3]}",
            fontsize=7, color=TEKS, va="top", bbox=dict(boxstyle="round,pad=0.15", fc="#ffffff", ec="none"))
    a1.set_xscale("log"), a1.set_xlim(2, 100), a1.set_ylim(0, 100)
    a1.set_xticks([2, 5, 10, 20, 50, 100], ["2", "5", "10", "20", "50", "100"])
    a1.set_xlabel("Skala (t solder kasar/bulan)", fontsize=7), a1.set_ylabel("% iterasi", fontsize=7)
    _gaya(a1, "(a) Peluang tiap level menjadi terbaik (Monte Carlo)")

    # (b) sebaran NPV pada 7,5 t
    semua = sorted(v / 1e6 for lv in ("L1", "L2", "L3") for v in npv[lv])
    lo, hi = semua[int(0.002 * len(semua))], semua[int(0.998 * len(semua)) - 1]
    nbin = 45
    lebar = (hi - lo) / nbin
    for i, lv in enumerate(("L3", "L2", "L1")):
        hit = [0] * nbin
        for v in npv[lv]:
            k = int((v / 1e6 - lo) / lebar)
            if 0 <= k < nbin:
                hit[k] += 1
        h = [x / max(hit) * 0.85 for x in hit]
        xs = [lo + (k + 0.5) * lebar for k in range(nbin)]
        a2.fill_between(xs, i, [i + v for v in h], color=LEVEL_WARNA[lv], lw=0)
        med = statistics.median(npv[lv]) / 1e6
        a2.plot([med, med], [i, i + 0.85], color="#ffffff" if lv != "L1" else TEKS, lw=0.9)
        a2.text(hi + 0.05, i + 0.3, f"{lv}  P50 {angka(med, '.2f').replace('-', '−')}\nterbaik {angka(best75[lv] * 100)}%",
                fontsize=7, va="center", linespacing=1.1)
    a2.axvline(0, color=TEKS2, lw=0.6, ls=(0, (3, 2)))
    a2.set_yticks([]), a2.spines["left"].set_visible(False)
    a2.set_xlim(lo, hi + 1.15), a2.set_ylim(-0.05, 3)
    a2.set_xlabel("NPV setelah pajak (US$ juta), 7,5 t/bulan", fontsize=7)
    _gaya(a2, "(b) Sebaran NPV Monte Carlo (garis = median)", koma="x")

    # (c) tornado NPV L2: 6 parameter teratas
    kunci = {lab: k for lab, k, *_ in m.TORNADO}
    rows = m.tornado("L2", 7.5)[:6]
    base = m.tea(p, "L2", 7.5)["npv"] / 1e6
    for i, (lab, _, _, a, b) in enumerate(reversed(rows)):
        mn, mx = sorted((a / 1e6, b / 1e6))
        a3.barh(i, base - mn, left=mn, color=ABU, height=0.6, edgecolor="#ffffff", lw=0.6)
        a3.barh(i, mx - base, left=base, color=LEVEL_WARNA["L2"], height=0.6, edgecolor="#ffffff", lw=0.6)
        a3.text(mx + 0.04, i, angka(mx - mn, ".2f"), va="center", fontsize=7, color=TEKS2)
    a3.axvline(base, color=TEKS, lw=0.7)
    a3.set_yticks(range(len(rows)), [PENDEK.get(kunci[r[0]], r[0]) for r in reversed(rows)], fontsize=7)
    a3.set_xlabel(f"NPV L2 (US$ juta); garis = base {angka(base, '.2f')}", fontsize=7)
    _gaya(a3, "(c) Tornado NPV L2 (angka = rentang, US$ juta)", koma="x")
    fig.savefig(OUT / "ketidakpastian.png", dpi=300)
    plt.close(fig)
    return best75


def peta_jalan(p):
    """Gambar L.1: Gantt implementasi bertahap + gerbang keputusan (sumber: Lampiran L, tabel L.1 dan L.3)."""
    sel = m.ambang_payable_l1(p, m.S_REAL) - p["p0"]
    pulih = m.pulih_min(p, "L1", m.S_REAL)
    impas, pmaks = m.selisih_pay_impas(p, 7.5), m.tekanan_maks(p, 7.5)
    gerbang = [(3, "G0", f"skala ≥{angka(m.skala_min(p, 'L1'), '.1f')} t; L1 − p0 ≥{angka(sel * 100, '.1f')} "
                         f"poin; pemulihan dross ≥{angka(pulih * 100)}% ({angka(m.S_REAL, 'g')} t); izin terbit"),
               (9, "G1", f"crude tin − L1 ≥{angka(impas * 100, '.1f')} poin (7,5 t); "
                         f"tungku ≤{angka(pmaks, '.1f')} Pa pada ≤{angka(p['s2_t_maks'] - 273.15)} °C"),
               (21, "G2", f"Ag ≥{angka(m.ambang_ag(p, 7.5) * 100, '.3f')}% (pada 7,5 t); Sb, Bi, As di bawah batas")]
    cx = {lv: m.capex_level(p, lv, 7.5) for lv in m.LEVEL}
    # (label, mulai bangun, selesai bangun, akhir operasi, warna, CAPEX kumulatif, posisi label CAPEX (x, dy, ha))
    baris = [("Assay, izin", 0, 3, None, ABU, None, None),
             ("L1 kettle + pemisah", 3, 6, 27, LEVEL_WARNA["L1"], cx["L1"], (6.3, -0.33, "left")),
             ("L2 tungku S2", 9, 15, 27, LEVEL_WARNA["L2"], cx["L2"], (15.3, -0.33, "left")),
             ("Pilot sel S3", 15, 21, None, ABU2, None, None),
             ("L3 sel S3", 21, 27, None, LEVEL_WARNA["L3"], cx["L3"], (20.6, 0, "right"))]
    fig, ax = plt.subplots(figsize=(6.1, 3.0), layout="constrained")
    for i, (lab, a, b, op, c, capex, pos) in enumerate(baris):
        y = len(baris) - 1 - i
        bersyarat = lab.startswith("L3")
        ax.barh(y, b - a, left=a, height=0.55, color="#ffffff" if bersyarat else c, edgecolor=c,
                hatch="////" if bersyarat else None, lw=0.8)
        if op:
            ax.barh(y, op - b, left=b, height=0.22, color=c, alpha=0.45, lw=0)
            ax.text(op, y + 0.17, "operasi", fontsize=7, color=TEKS2, ha="right", va="bottom")
        if capex:
            ax.text(pos[0], y + pos[1], f"CAPEX US${angka(capex / 1e3)} rb", fontsize=7, color=TEKS,
                    va="center", ha=pos[2])
    for x, g, _ in gerbang:
        ax.axvline(x, color=TEKS, lw=0.6, ls=(0, (2, 2)), zorder=0)
        ax.text(x, len(baris) - 0.45, g, ha="center", va="bottom", fontsize=7, weight="bold",
                bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec=TEKS, lw=0.6))
    ax.text(0.4, -1.1, chr(10).join(f"{g}: {syarat}" for _, g, syarat in gerbang), fontsize=7, color=TEKS,
            va="center", linespacing=1.25, zorder=3,
            bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=ABU2, lw=0.6))
    ax.set_yticks(range(len(baris)), [r[0] for r in reversed(baris)], fontsize=7)
    ax.set_xlim(0, 27), ax.set_ylim(-1.75, len(baris) + 0.05)
    ax.set_xticks([0, 3, 6, 9, 15, 21, 27])
    ax.set_xlabel("Bulan sejak keputusan memulai Fase 0", fontsize=7)
    _gaya(ax, "Peta jalan bertahap dan gerbang keputusan")
    ax.spines["left"].set_visible(False), ax.tick_params(axis="y", length=0)
    fig.savefig(OUT / "peta_jalan.png", dpi=300)
    plt.close(fig)
    assert [g[0] for g in gerbang] == sorted(g[0] for g in gerbang)
    return sel, pulih


if __name__ == "__main__":
    import json
    OUT.mkdir(parents=True, exist_ok=True)
    js = json.loads(pathlib.Path(__file__).with_name("angka_naskah.json").read_text(encoding="utf-8"))
    p = m.base()
    nb = diagram_alir(p, 7.5)
    diagram_alir_kolom(p, 7.5, nb)
    # angka di gambar = angka naskah (angka_naskah.json), dengan pembulatan yang sama
    amb, smin, pmaks = pohon_keputusan(p)
    assert angka(smin, ".1f") == js["skala_min_l1"] and angka(pmaks, ".1f") == js["p_maks"]
    assert angka(amb[7.5]["l1"] * 100, ".1f") == js["sel_l1_min"]
    assert angka(amb[m.S_REAL]["l1"] * 100, ".1f") == js["sel_l1_min_real"]
    assert angka(amb[m.S_REAL]["pulih"] * 100) + "%" == js["pulih_min_l1_real"]
    assert angka(amb[7.5]["pulih"] * 100) + "%" == js["pulih_min_l1"]
    assert angka(amb[7.5]["l2"] * 100, ".1f") == js["impas_pay"]
    assert angka(amb[7.5]["ag"] * 100, ".3f") + "%" == js["ag_ambang"]
    rec, npv = pemulihan_dross(p)
    assert angka(rec[1] * 100, ".1f") + "%" == js["rec_l2"] and angka(rec[0] * 100, ".1f") + "%" == js["rec_l2_tanpa"]
    assert angka(rec[2] * 100, ".1f") + "%" == js["rec_l2_b"]
    assert angka(npv[(1, 7.5, "L2", 0)], ".2f") == js["npv_l2"] and angka(npv[(0, 7.5, "L2", 0)], ".2f") == js["npv_tanpa_l2"]
    assert angka(npv[(1, 7.5, "L2", 1)], ".2f") == js["npv_b3_l2"]
    assert angka(npv[(1, m.S_REAL, "L1", 0)], ".2f") == js["npv_real_l1"]
    best75 = ketidakpastian(p)
    assert all(angka(v * 100) + "%" == js["mc_" + k.lower()] for k, v in best75.items())
    sel, pulih = peta_jalan(p)
    assert angka(sel * 100, ".1f") == js["sel_l1_min_real"] and angka(pulih * 100) + "%" == js["pulih_min_l1_real"]
    z, skala, p0s = peta_keputusan(p)
    # self-check: neraca tertutup; sel peta di dekat base sama dengan terbaik() langsung
    keluar = sum(sum(nb[k].values()) for k in ("skim_S0", "dross_S1", "kondensat_S2", "katoda_S3", "slime_S3"))
    assert abs(keluar - sum(nb["umpan"].values())) < 1e-6
    j = min(range(len(skala)), key=lambda k: abs(skala[k] - 7.5))
    i = min(range(len(p0s)), key=lambda k: abs(p0s[k] - p["p0"]))
    assert z[i][j] == KODE[m.terbaik(dict(p, p0=p0s[i]), skala[j])[0]]
    assert m.terbaik(p, 7.5)[0] == js["terbaik"] and m.terbaik(p, m.S_REAL)[0] == js["terbaik_real"]
    for f in OUT.glob("kinerja_level.png"):
        f.unlink()                                   # digantikan pemulihan_dross.png
    print("OK:", *sorted(f.name for f in OUT.glob("*.png")))
