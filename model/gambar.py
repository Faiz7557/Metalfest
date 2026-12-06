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
plt.rcParams.update({"font.size": 8, "text.color": TEKS, "axes.labelcolor": TEKS,
                     "xtick.color": TEKS2, "ytick.color": TEKS2, "axes.edgecolor": TEKS2})

ALIRAN = [  # (no, kunci neraca, nama, tujuan)
    (1, "umpan", "Solder kasar", "dari pembongkaran board REMIND"),
    (2, "skim_S0", "Skim S0 (Al, Fe)", "jual ke peleburan Al / pengolah B3 berizin"),
    (3, "dross_S1", "Dross S1 (Cu6Sn5 + oksida)", "jual ke smelter Cu/Sn, payable Sn 40%"),
    (4, "paduan_S1", "Paduan Sn-Pb bersih", "produk L1, atau umpan S2"),
    (5, "kondensat_S2", "Kondensat Pb", "jual ke smelter Pb sekunder berizin"),
    (6, "crude_S2", "Crude tin", "produk L2, atau anoda S3"),
    (7, "katoda_S3", "Katoda Sn", "produk L3 (target ≥99,9% Sn)"),
    (8, "slime_S3", "Slime anoda S3 (PbSO4, Ag)", "jual ke refiner logam mulia/Pb"),
]


def angka(x, fmt=",.0f"):
    return format(x, fmt).replace(",", "_").replace(".", ",").replace("_", ".")


def kotak(ax, x, y, w, h, judul, sub):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.02",
                                fc="#ffffff", ec=TEKS, lw=1.0))
    ax.text(x, y + 0.035, judul, ha="center", va="center", fontsize=8, weight="bold")
    ax.text(x, y - 0.035, sub, ha="center", va="center", fontsize=6.5, color=TEKS2)


def panah(ax, a, b, no=None):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=1.0, shrinkA=0, shrinkB=0))
    if no is not None:
        ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, str(no), ha="center", va="center", fontsize=7,
                weight="bold", bbox=dict(boxstyle="circle,pad=0.2", fc="#ffffff", ec=TEKS, lw=0.8))


def diagram_alir(p, s):
    nb = m.neraca(p, s)
    fig = plt.figure(figsize=(7.0, 4.6))
    ax = fig.add_axes([0, 0.45, 1, 0.55])
    ax.set_xlim(0, 1), ax.set_ylim(0, 1), ax.axis("off")
    xs, y, w, h = (0.17, 0.39, 0.61, 0.83), 0.6, 0.16, 0.2
    unit = [("S0 Liquation", "kettle ~250–350 °C"), ("S1 Drossing", "~250 °C, Cu6Sn5 + S"),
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
                 colWidths=[0.04, 0.25, 0.08, 0.07, 0.07, 0.07, 0.42], loc="upper center", cellLoc="left")
    t.auto_set_font_size(False)
    t.set_fontsize(6.5)
    for (r, c), cell in t.get_celld().items():
        cell.set_edgecolor(GRID)
        cell.set_height(0.1)
        if r == 0:
            cell.set_text_props(weight="bold")
    fig.text(0.02, 0.01, "Satuan kg/bulan, logam saja (reagen dan oksigen tidak dihitung). Sn katoda 100% adalah "
                         "artefak model; target spesifikasi ≥99,9%.", fontsize=6, color=TEKS2)
    fig.savefig(OUT / "diagram_alir_aliran.png", dpi=300)
    plt.close(fig)
    return nb


KODE = {"L0": 0, "L1": 1, "L2": 2, "L3": 3}


def peta_keputusan(p):
    a, b = math.log10(2), math.log10(200)
    skala = [10 ** (a + i * (b - a) / 59) for i in range(60)]
    p0s = [0.35 + i * 0.55 / 44 for i in range(45)]
    z = [[KODE[m.terbaik(dict(p, p0=q), s)[0]] for s in skala] for q in p0s]
    fig, ax = plt.subplots(figsize=(3.5, 2.9), layout="constrained")
    ax.pcolormesh(skala, [q * 100 for q in p0s], z, cmap=ListedColormap(list(LEVEL_WARNA.values())),
                  vmin=-0.5, vmax=3.5, shading="nearest", edgecolors="face")
    ax.set_xscale("log")
    ax.set_xlabel("Skala (t solder kasar/bulan)")
    ax.set_ylabel("p0: payable solder kasar saat ini (%)")
    for lv, c in KODE.items():  # label langsung tiap wilayah: identitas tidak hanya lewat warna
        sel = [(math.log10(skala[j]), p0s[i] * 100) for i, r in enumerate(z) for j, v in enumerate(r) if v == c]
        if sel:
            ly = sum(y for _, y in sel) / len(sel) if lv == "L0" else 40
            ax.text(10 ** (sum(x for x, _ in sel) / len(sel)), ly, lv,
                    ha="center", va="center", fontsize=9, weight="bold", color="#ffffff" if c >= 2 else TEKS)
    ax.plot(7.5, p["p0"] * 100, "o", ms=6, mfc="#ffffff", mec=TEKS, mew=1.2)
    ax.annotate("base REMIND\n7,5 t; p0 55%", (7.5, p["p0"] * 100), xytext=(5.3, 63), fontsize=6.5, color="#ffffff",
                arrowprops=dict(arrowstyle="-", color="#ffffff", lw=0.7))
    ax.set_xticks([2, 5, 10, 20, 50, 100, 200], ["2", "5", "10", "20", "50", "100", "200"])
    fig.savefig(OUT / "peta_keputusan.png", dpi=300)
    plt.close(fig)
    return z, skala, p0s


def diagram_alir_kolom(p, s, nb):
    """Versi satu kolom (lebar 7,7 cm) untuk naskah inti: unit bertumpuk, aliran samping berlabel massa."""
    fig = plt.figure(figsize=(3.05, 4.3))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1), ax.set_ylim(0, 1), ax.axis("off")
    x, w, h = 0.36, 0.5, 0.1
    ys = (0.85, 0.63, 0.41, 0.19)
    unit = [("S0 Liquation", "250–350 °C"), ("S1 Drossing", "~250 °C, Cu₆Sn₅ + S"),
            ("S2 Distilasi vakum", f"~{angka(m.t_operasi(p) - 273)} °C, {angka(p['s2_p'], 'g')} Pa"),
            ("S3 Elektrorefining", f"sulfat, {angka(p['v_sel'], '.2f')} V")]
    for y, (j, sb) in zip(ys, unit):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.005,rounding_size=0.02",
                                    fc="#ffffff", ec=TEKS, lw=0.9))
        ax.text(x, y + 0.018, j, ha="center", va="center", fontsize=7, weight="bold")
        ax.text(x, y - 0.025, sb, ha="center", va="center", fontsize=5.8, color=TEKS2)
    kg = lambda k: angka(sum(nb[k].values()))
    sn = lambda k: angka(nb[k]["sn"] / sum(nb[k].values()) * 100, ".1f")

    def ar(a, b, no):
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.9, shrinkA=0, shrinkB=0))
        if no:
            ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, str(no), ha="center", va="center", fontsize=6,
                    weight="bold", bbox=dict(boxstyle="circle,pad=0.15", fc="#ffffff", ec=TEKS, lw=0.7))

    ar((x, 0.99), (x, ys[0] + h / 2), 1)
    ax.text(x + 0.04, 0.965, f"solder {kg('umpan')} kg; {sn('umpan')}% Sn", fontsize=5.8, va="center")
    for (y1, y2), no, k, lv in zip(zip(ys, ys[1:] + (0.0,)), (None, 4, 6, 7), (None, "paduan_S1", "crude_S2", "katoda_S3"),
                                   (None, "L1", "L2", "L3")):
        ar((x, y1 - h / 2), (x, (y2 + h / 2) if y2 else 0.03), no)
        if k:
            ym = (y1 - h / 2 + ((y2 + h / 2) if y2 else 0.03)) / 2
            ax.plot([0.04, 0.04], [ym - 0.03, ym + 0.03], color=LEVEL_WARNA[lv], lw=3, solid_capstyle="round")
            mutu = "target ≥99,9" if lv == "L3" else sn(k)  # kadar katoda 100% = artefak neraca
            ax.text(0.07, ym, f"{lv}\n{kg(k)} kg\n{mutu}% Sn", fontsize=5.6, va="center", linespacing=1.1)
    for y, no, k, nama in zip(ys, (2, 3, 5, 8), ("skim_S0", "dross_S1", "kondensat_S2", "slime_S3"),
                              ("skim Al", "dross Cu₆Sn₅", "kondensat Pb", "slime (Ag, PbSO₄)")):
        ar((x + w / 2, y), (0.97, y), no)
        ax.text(0.97, y - 0.045, f"{nama}\n{kg(k)} kg", fontsize=5.6, ha="right", va="center", linespacing=1.1)
    fig.savefig(OUT / "diagram_alir_kolom.png", dpi=300)
    plt.close(fig)


ABU, ABU2 = "#9a9a9a", "#cfcfcf"


def _gaya(ax, judul, koma=""):
    """Judul panel rata kiri figure (bukan sumbu, agar tidak terpotong); koma: sumbu yang memakai desimal koma."""
    ax.set_title(" ", fontsize=7, pad=3)   # sisakan ruang judul di layout
    tr = mtransforms.offset_copy(mtransforms.blended_transform_factory(ax.figure.transSubfigure, ax.transAxes),
                                 fig=ax.figure, y=3, units="points")
    ax.text(0.015, 1.0, judul, transform=tr, fontsize=7, weight="bold", va="bottom")
    for k in ("top", "right"):
        ax.spines[k].set_visible(False)
    ax.tick_params(labelsize=6, length=2)
    fmt = FuncFormatter(lambda v, _: angka(v, "g"))
    for a in koma:
        (ax.xaxis if a == "x" else ax.yaxis).set_major_formatter(fmt)


def kinerja_level(p, s, nb):
    """Gambar 3 naskah (satu kolom): (a) nasib Sn umpan, (b) arus kas kumulatif, (c) waterfall arus kas L2 tahun 1."""
    fig = plt.figure(figsize=(3.05, 6.3), layout="constrained")
    a1, a2, a3 = (f.subplots() for f in fig.subfigures(3, 1, height_ratios=[0.9, 1.2, 1.3]))
    # (a) ke mana Sn umpan pergi
    sn0 = nb["umpan"]["sn"]
    rute = {"L1": ("paduan_S1", ["skim_S0"]), "L2": ("crude_S2", ["skim_S0", "kondensat_S2"]),
            "L3": ("katoda_S3", ["skim_S0", "kondensat_S2", "slime_S3"])}
    segs = {}
    for y, (lv, (prod, lain)) in zip((2, 1, 0), rute.items()):
        seg = [nb[prod]["sn"] / sn0, nb["dross_S1"]["sn"] / sn0, sum(nb[k]["sn"] for k in lain) / sn0]
        assert abs(sum(seg) - 1) < 1e-9, lv          # neraca Sn tertutup per level
        segs[lv] = seg
        kiri = 0
        for v, c in zip(seg, (LEVEL_WARNA[lv], ABU, ABU2)):
            a1.barh(y, v * 100, left=kiri, color=c, height=0.62, edgecolor="#ffffff", lw=0.8)
            kiri += v * 100
        a1.text(seg[0] * 50, y, f"{angka(seg[0] * 100, '.1f')}%", ha="center", va="center", fontsize=6.5,
                weight="bold", color="#ffffff" if lv != "L1" else TEKS)
        a1.text(seg[0] * 100 + seg[1] * 50, y, angka(seg[1] * 100, ".1f"), ha="center", va="center", fontsize=5.5,
                color="#ffffff")
        a1.text(101.5, y, f"{angka(seg[2] * 100, '.1f')}%", ha="left", va="center", fontsize=5.5, color=TEKS2)
    a1.set_yticks([2, 1, 0], ["L1 paduan", "L2 crude tin", "L3 katoda"])
    a1.set_xlim(0, 112), a1.set_xticks([0, 25, 50, 75, 100])
    a1.legend(handles=[plt.Rectangle((0, 0), 1, 1, fc=ABU), plt.Rectangle((0, 0), 1, 1, fc=ABU2)],
              labels=["dross S1 (Cu₆Sn₅, dijual)", "skim, kondensat, slime"], fontsize=5.5, ncol=2,
              frameon=False, loc="upper center", bbox_to_anchor=(0.45, -0.18), handlelength=1, columnspacing=0.8)
    _gaya(a1, "(a) Distribusi Sn umpan (% Sn umpan)")

    # (b) arus kas kumulatif setelah pajak
    hasil = {lv: m.tea(p, lv, s) for lv in ("L1", "L2", "L3")}
    ujung = {}
    for lv, t in hasil.items():
        kum, c = [], 0.0
        for x in t["cf"]:
            c += x
            kum.append(c / 1e6)
        pb = t["payback"]
        assert kum[math.floor(pb)] < 0 <= kum[math.ceil(pb)], (lv, pb)   # payback = titik balik kumulatif
        a2.plot(range(len(kum)), kum, color=LEVEL_WARNA[lv], lw=1.6, solid_capstyle="round")
        a2.plot(pb, 0, "o", ms=3.5, mfc="#ffffff", mec=LEVEL_WARNA[lv], mew=1.1, zorder=5)
        ujung[lv] = kum[-1]
    a2.axhline(0, color=TEKS2, lw=0.6)
    ys = sorted(ujung, key=ujung.get)
    pos = {}
    for i, lv in enumerate(ys):                                   # label ujung tanpa tumpang tindih
        pos[lv] = max(ujung[lv], pos[ys[i - 1]] + 0.28) if i else ujung[lv]
    for lv, y in pos.items():
        a2.text(10.25, y, f"{lv}  {angka(ujung[lv], '.2f')}", fontsize=6, va="center", color=TEKS)
    a2.text(0.3, max(ujung.values()) * 0.93, "payback (○): " + "; ".join(
        f"{lv} {angka(t['payback'], '.1f')}" for lv, t in hasil.items()) + " th", fontsize=5.8, color=TEKS2)
    a2.set_xlim(0, 12.2), a2.set_xticks(range(0, 11, 2))
    a2.set_xlabel("Tahun", fontsize=6), a2.set_ylabel("US$ juta", fontsize=6)
    a2.grid(axis="y", color=GRID, lw=0.5)
    _gaya(a2, "(b) Arus kas kumulatif setelah pajak", koma="y")

    # (c) waterfall arus kas L2 tahun 1 (US$ ribu)
    t = hasil["L2"]
    r = t["pend_rinci"]
    langkah = [("Sn\n(vs L0)", r["sn"] - t["pend_0"]), ("kondensat\nPb", r["pb"]), ("kredit\ndross", r["dross"]),
               ("OPEX", -t["opex"]), ("pajak", -(t["dcf"] - t["cf"][1]))]
    assert r["ag"] == 0 and abs(sum(v for _, v in langkah) - t["cf"][1]) < 1e-6   # waterfall menutup ke cf[1]
    c = 0.0
    for i, (nama, v) in enumerate(langkah):
        a3.bar(i, v / 1e3, bottom=c / 1e3, color=LEVEL_WARNA["L2"] if v > 0 else ABU, width=0.66,
               edgecolor="#ffffff", lw=0.6)
        a3.text(i, (c + max(v, 0)) / 1e3 + 12, f"{'+' if v > 0 else '−'}{angka(abs(v) / 1e3)}", ha="center",
                fontsize=6, color=TEKS)
        a3.plot([i + 0.33, i + 0.67], [(c + v) / 1e3] * 2, color=TEKS2, lw=0.5)
        c += v
    a3.bar(len(langkah), c / 1e3, color=TEKS, width=0.66)
    a3.text(len(langkah), c / 1e3 + 12, angka(c / 1e3), ha="center", fontsize=6, weight="bold")
    a3.set_xticks(range(len(langkah) + 1), [n for n, _ in langkah] + ["arus kas\nbersih"], fontsize=5.6)
    a3.set_ylabel("US$ ribu/tahun", fontsize=6)
    a3.set_ylim(0, max((sum(v for _, v in langkah[:k + 1]) for k in range(len(langkah)))) / 1e3 * 1.15)
    a3.grid(axis="y", color=GRID, lw=0.5), a3.set_axisbelow(True)
    _gaya(a3, "(c) Arus kas L2 tahun pertama")
    fig.savefig(OUT / "kinerja_level.png", dpi=300)
    plt.close(fig)
    return segs, c


PENDEK = {"p0": "p0 solder kasar 40–77%", "harga_sn": "harga Sn 36–49 rb US$/t",
          "d_pay": "payable produk −5/+3 poin", "s1_dross_pulih": "logam dross pulih 20–70%",
          "pay_dross_sn": "kredit Sn dross 0–60%", "w_v1": "komposisi umpan Y2/V1",
          "m_capex": "CAPEX ×0,7–1,6", "m_opex": "OPEX tetap ×0,8–1,3"}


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
    a1.text(7.9, 4, f"REMIND 7,5 t:\nL2 {angka(best75['L2'] * 100)}%", fontsize=5.8, color="#ffffff", va="bottom")
    a1.set_xscale("log"), a1.set_xlim(2, 100), a1.set_ylim(0, 100)
    a1.set_xticks([2, 5, 10, 20, 50, 100], ["2", "5", "10", "20", "50", "100"])
    a1.set_xlabel("Skala (t solder kasar/bulan)", fontsize=6), a1.set_ylabel("% iterasi", fontsize=6)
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
        a2.text(hi + 0.05, i + 0.3, f"{lv}  P50 {angka(med, '.2f')}\nterbaik {angka(best75[lv] * 100)}%",
                fontsize=5.6, va="center", linespacing=1.1)
    a2.axvline(0, color=TEKS2, lw=0.6, ls=(0, (3, 2)))
    a2.set_yticks([]), a2.spines["left"].set_visible(False)
    a2.set_xlim(lo, hi + 1.15), a2.set_ylim(-0.05, 3)
    a2.set_xlabel("NPV setelah pajak (US$ juta), 7,5 t/bulan", fontsize=6)
    _gaya(a2, "(b) Sebaran NPV Monte Carlo (garis = median)", koma="x")

    # (c) tornado NPV L2: 6 parameter teratas
    kunci = {lab: k for lab, k, *_ in m.TORNADO}
    rows = m.tornado("L2", 7.5)[:6]
    base = m.tea(p, "L2", 7.5)["npv"] / 1e6
    for i, (lab, _, _, a, b) in enumerate(reversed(rows)):
        mn, mx = sorted((a / 1e6, b / 1e6))
        a3.barh(i, base - mn, left=mn, color=ABU, height=0.6, edgecolor="#ffffff", lw=0.6)
        a3.barh(i, mx - base, left=base, color=LEVEL_WARNA["L2"], height=0.6, edgecolor="#ffffff", lw=0.6)
        a3.text(mx + 0.04, i, angka(mx - mn, ".2f"), va="center", fontsize=5.6, color=TEKS2)
    a3.axvline(base, color=TEKS, lw=0.7)
    a3.set_yticks(range(len(rows)), [PENDEK.get(kunci[r[0]], r[0]) for r in reversed(rows)], fontsize=5.6)
    a3.set_xlabel(f"NPV L2 (US$ juta); garis = base {angka(base, '.2f')}", fontsize=6)
    _gaya(a3, "(c) Tornado NPV L2 (angka = rentang, US$ juta)", koma="x")
    fig.savefig(OUT / "ketidakpastian.png", dpi=300)
    plt.close(fig)
    return best75


def peta_jalan(p):
    """Gambar 5 naskah: Gantt implementasi bertahap + gerbang keputusan (sumber: Lampiran L, tabel L.1 dan L.3)."""
    ambang = m.ambang_p0(p, "L2", 7.5)
    s23 = m.silang_skala(p, "L2", "L3")
    gerbang = [(3, "G0", f"p0 <{angka(ambang * 100, '.1f')}% dan izin terbit"), (6, "G1", "skala ≥5,0 t/bulan"),
               (15, "G2", f"skala ≥{angka(s23, '.1f')} t atau Ag ≥0,085%")]
    # (label, mulai bangun, selesai bangun, akhir operasi, warna, CAPEX kumulatif, posisi label CAPEX)
    baris = [("Assay, izin", 0, 3, None, ABU, None, None),
             ("L1 kettle S0–S1", 0, 6, 21, LEVEL_WARNA["L1"], m.LEVEL["L1"]["capex"], (6.3, -0.33)),
             ("L2 tungku S2", 3, 9, 21, LEVEL_WARNA["L2"], m.LEVEL["L2"]["capex"], (9.3, -0.33)),
             ("Pilot sel S3", 9, 15, None, ABU2, None, None),
             ("L3 sel S3", 15, 21, None, LEVEL_WARNA["L3"], m.LEVEL["L3"]["capex"], (15.2, 0.33))]
    fig, ax = plt.subplots(figsize=(3.05, 3.6), layout="constrained")
    for i, (lab, a, b, op, c, capex, pos) in enumerate(baris):
        y = len(baris) - 1 - i
        bersyarat = lab.startswith("L3")
        ax.barh(y, b - a, left=a, height=0.55, color="#ffffff" if bersyarat else c, edgecolor=c,
                hatch="////" if bersyarat else None, lw=0.8)
        if op:
            ax.barh(y, op - b, left=b, height=0.22, color=c, alpha=0.45, lw=0)
            ax.text(op, y + 0.17, "operasi", fontsize=5, color=TEKS2, ha="right", va="bottom")
        if capex:
            ax.text(pos[0], y + pos[1], f"CAPEX US${angka(capex / 1e3)} rb", fontsize=5.3, color=TEKS,
                    va="bottom" if pos[1] > 0 else "center")
    for x, g, _ in gerbang:
        ax.axvline(x, color=TEKS, lw=0.6, ls=(0, (2, 2)), zorder=0)
        ax.text(x, len(baris) - 0.45, g, ha="center", va="bottom", fontsize=6, weight="bold",
                bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec=TEKS, lw=0.6))
    ax.text(0.2, -0.05, chr(10).join(f"{g}: {syarat}" for _, g, syarat in gerbang), fontsize=5.3, color=TEKS,
            va="center", linespacing=1.25, zorder=3,
            bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=ABU2, lw=0.6))
    ax.set_yticks(range(len(baris)), [r[0] for r in reversed(baris)], fontsize=5.8)
    ax.set_xlim(0, 21), ax.set_ylim(-0.6, len(baris) + 0.05)
    ax.set_xticks([0, 3, 6, 9, 12, 15, 18, 21])
    ax.set_xlabel("Bulan sejak keputusan investasi", fontsize=6)
    _gaya(ax, "Peta jalan bertahap dan gerbang keputusan")
    ax.spines["left"].set_visible(False), ax.tick_params(axis="y", length=0)
    fig.savefig(OUT / "peta_jalan.png", dpi=300)
    plt.close(fig)
    assert [g[0] for g in gerbang] == sorted(g[0] for g in gerbang)
    return ambang, s23


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    p = m.base()
    nb = diagram_alir(p, 7.5)
    diagram_alir_kolom(p, 7.5, nb)
    segs, cf1 = kinerja_level(p, 7.5, nb)
    assert abs(segs["L2"][0] - m.recovery(nb)["L2"][0]) < 1e-9    # sama dengan recovery model
    best75 = ketidakpastian(p)
    ambang, s23 = peta_jalan(p)
    assert round(ambang * 100, 1) == 76.5 and round(s23, 1) == 17.6   # sama dengan teks naskah
    assert max(best75, key=best75.get) == "L2"
    z, skala, p0s = peta_keputusan(p)
    # self-check: neraca tertutup; sel peta di dekat base sama dengan terbaik() langsung
    keluar = sum(sum(nb[k].values()) for k in ("skim_S0", "dross_S1", "kondensat_S2", "katoda_S3", "slime_S3"))
    assert abs(keluar - sum(nb["umpan"].values())) < 1e-6
    j = min(range(len(skala)), key=lambda k: abs(skala[k] - 7.5))
    i = min(range(len(p0s)), key=lambda k: abs(p0s[k] - p["p0"]))
    assert z[i][j] == KODE[m.terbaik(dict(p, p0=p0s[i]), skala[j])[0]]
    assert m.terbaik(p, 7.5)[0] == "L2"
    print("OK:", *sorted(f.name for f in OUT.glob("*.png")))
