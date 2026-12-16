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
LEVEL_WARNA = {"L0": "#e6e6e6", "L1": "#84b9f3", "L2": "#338ced", "L3": "#1757ac", "L3v": "#1b8a7a"}  # ordinal, tervalidasi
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


KODE = {"L0": 0, "L1": 1, "L2": 2, "L3": 3, "L3v": 4}


def peta_keputusan(p):
    a, b = math.log10(2), math.log10(200)
    skala = [10 ** (a + i * (b - a) / 59) for i in range(60)]
    p0s = [0.35 + i * 0.55 / 44 for i in range(45)]
    z = [[KODE[m.terbaik(dict(p, p0=q), s)[0]] for s in skala] for q in p0s]
    fig, ax = plt.subplots(figsize=(3.05, 3.1), layout="constrained")
    ax.pcolormesh(skala, [q * 100 for q in p0s], z, cmap=ListedColormap(list(LEVEL_WARNA.values())),
                  vmin=-0.5, vmax=len(KODE) - 0.5, shading="nearest", edgecolors="face")
    ax.set_xscale("log")
    ax.set_xlabel("Skala (t solder kasar/bulan)")
    ax.set_ylabel("p0: payable solder kasar (%)")
    for lv, c in KODE.items():  # label langsung tiap wilayah: identitas tidak hanya lewat warna
        sel = [(math.log10(skala[j]), p0s[i] * 100) for i, r in enumerate(z) for j, v in enumerate(r) if v == c]
        if sel:
            ly = sum(y for _, y in sel) / len(sel) if lv == "L0" else 40
            ax.text(10 ** (sum(x for x, _ in sel) / len(sel)), ly, lv,
                    ha="center", va="center", fontsize=9, weight="bold", color="#ffffff" if c >= 2 else TEKS)
    for sk, lab, dy in ((m.S_REAL, f"historis\n{angka(m.S_REAL, 'g')} t", -9), (7.5, f"brief\n{angka(7.5, 'g')} t", 7)):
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


SKALA_POHON = (m.S_REAL, 7.5, 15, 30)


def _tepi_g0(p, s, pulih):
    """Parameter base, tetapi pemulihan = pulih dan payable paduan tepat di ambang G0 (panel A, p0 base)."""
    return dict(p, s1_pulih_a=pulih, d_pay_L1=m.payable_l1_min(p, s, p["p0"], pulih) - m.pay_sn_mentah(p, "L1"))


def tabel_gerbang(p):
    """Tabel baca cepat gerbang (parameter lain pada base): A = payable paduan L1 minimum menurut p0 x pemulihan
    dross (4,4 t, dross dijual); B = selisih crude tin - paduan minimum (G1, rentang tekanan) dan ambang Ag (G2)."""
    a = {(p0, r): m.payable_l1_min(p, m.S_REAL, p0, r) for p0 in m.P0_GRID for r in m.PULIH_GRID}
    b = {sk: {"g1": [m.selisih_l2_min(p, sk, t) for t in (m.TEKANAN_GRID[0], m.TEKANAN_GRID[-1])],
              "g1_40": m.selisih_l2_min(_tepi_g0(p, sk, 0.4), sk, m.TEKANAN_GRID[0]),
              "ag": m.ambang_ag(p, sk)} for sk in SKALA_POHON}
    return a, b


def pohon_keputusan(p):
    """Gambar 3 naskah (satu kolom): Fase 0 lalu gerbang G0-G2 sebagai uji gabungan, dengan tabel baca cepat."""
    tab_a, tab_b = tabel_gerbang(p)
    W, H, BAWAH = 3.05, 5.1, 0.45                                      # BAWAH: ruang baris G1 pemulihan 40%
    fig = plt.figure(figsize=(W, H + BAWAH))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W), ax.set_ylim(-BAWAH, H), ax.axis("off")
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
    f0 = node(W / 2, 4.88, 2.95, ["Fase 0: faktur p0, skala, kuotasi paduan dan crude tin,",
                                  "harga dross, uji lab pemisah, penawaran tungku"], fc="#f2f2f2", ec=ABU2)
    q1 = node(xc, 4.36, wc, ["G0: NPV L1, atau paket L1+L2, ≥ 0", "dengan semua data Fase 0? (panel A)"])
    l1 = daun(xc, 3.90, wc, "L1", "L1: kettle + pemisah dross")
    q2 = node(xc, 3.44, wc, ["G1: crude tin (uji distilasi) − paduan", "≥ panel B pada jaminan tungku?"])
    l2 = daun(xc, 2.98, wc, "L2", "L2: + distilasi vakum S2")
    q3 = node(xc, 2.52, wc, ["G2: Ag ≥ panel B; Sb, Bi, As", "sesuai spesifikasi pembeli?"])
    l3 = daun(xc, 2.06, wc, "L3", "L3: + elektrorefining S3")
    turun(f0, q1, None)
    for a_, b_ in ((q1, l1), (q2, l2), (q3, l3)):
        turun(a_, b_)
    turun(l1, q2, "beroperasi"), turun(l2, q3, "beroperasi")
    ax.text(xc + 0.3, (q1[1] - q1[3] / 2 + l1[1] + l1[3] / 2) / 2, "(paket: S2 dipesan di G0)", ha="left",
            va="center", fontsize=7, color=TEKS2)
    for q, lv, teks in ((q1, "L0", "L0"), (q2, "L1", "tetap L1"), (q3, "L2", "tetap L2")):
        kanan(q, daun(xr, q[1], wr, lv, teks))

    fs, lh8, rh = 8, 0.143, 0.149                                       # panel baca cepat 8 pt

    def tabel(y, judul, kepala, baris, x0, dx, tebal=()):
        for j, t in enumerate(judul):
            ax.text(0.06, y - j * lh8, t, ha="left", va="center", fontsize=fs, weight="bold" if j == 0 else "normal")
        y -= len(judul) * lh8 + 0.03
        for i, (lab, sel) in enumerate([kepala] + baris):
            yy = y - i * rh
            b = "bold" if i == 0 or lab in tebal else "normal"
            ax.text(0.06, yy, lab, ha="left", va="center", fontsize=fs, weight=b)
            for k, t in enumerate(sel):
                ax.text(x0 + dx * k, yy, t, ha="center", va="center", fontsize=fs, weight=b)
        ax.plot([0.06, W - 0.06], [y - rh / 2] * 2, color=ABU2, lw=0.6)
        return y - len(baris) * rh

    pc = lambda v: "–" if v is None else angka(v * 100, ".1f")
    base_p0 = f"p0 {angka(p['p0'] * 100)}%"
    p0_a, pulih_a = (0.50, 0.55, 0.60), (0.4, 0.6, 0.8, 0.9)           # ringkas; tabel penuh di Lampiran G.1
    y = tabel(1.83, [f"Panel A. G0 pada {angka(m.S_REAL, 'g')} t, dross dijual",
                     "payable paduan L1 minimum, % nilai Sn"],
              ("pemulihan", [angka(r * 100) + "%" for r in pulih_a]),
              [(f"p0 {angka(p0 * 100)}%", [pc(tab_a[(p0, r)]) if tab_a[(p0, r)] else ">99,5" for r in pulih_a])
               for p0 in p0_a], 1.15, 0.55, tebal=(base_p0,))
    t1, t2 = m.TEKANAN_GRID[0], m.TEKANAN_GRID[-1]
    naik = math.ceil(max(tab_b[sk]["g1"][1] - tab_b[sk]["g1"][0] for sk in SKALA_POHON) * 1000) / 1000  # bulat ke atas
    tabel(y - 0.17, ["Panel B. G1 dan G2 menurut skala",
                    "G1: selisih neto setelah potongan Pb;",
                    f"basis {angka(t1, 'g')} Pa, paduan {angka(m.pay_sn_mentah(p, 'L1') * 100)}%, pemulihan "
                    f"{angka(p['s1_pulih_a'] * 100)}%;",
                    f"naik ≤{pc(naik)} poin pada {angka(t2, 'g')} Pa"],
          ("skala (t/bulan)", [angka(sk, "g") for sk in SKALA_POHON]),
          [("G1, poin", [pc(tab_b[sk]["g1"][0]) for sk in SKALA_POHON]),
           ("G1 bila pemulihan 40%", [pc(tab_b[sk]["g1_40"]) for sk in SKALA_POHON]),
           ("G2: Ag, %", [angka(tab_b[sk]["ag"] * 100, ".3f") for sk in SKALA_POHON])],
          1.6, 0.4)
    fig.savefig(OUT / "pohon_keputusan.png", dpi=300)
    plt.close(fig)
    return tab_a, tab_b


SKALA_KURVA = (m.S_REAL, 7.5, 15.0, 30.0)
SKALA_WARNA = ("#b9c4d0", "#7d8da0", "#4a5d73", "#1f2f44")   # ordinal terang -> gelap = skala kecil -> besar


def kurva_kemurnian(p):
    """Gambar 5e: NPV terhadap kadar Sn produk per skala. Sumbu x = pengotor (100 - %Sn), log, dibalik."""
    kk = m.kurva_kemurnian(p, SKALA_KURVA)
    jalur = [r for r in kk if "luar" not in r[0] and r[1] != "L0"]   # titik pada spesifikasi, urut kemurnian
    luar = [r for r in kk if "luar" in r[0]]
    jalur.sort(key=lambda r: r[2])
    fig, ax = plt.subplots(figsize=(3.2, 2.7), layout="constrained")
    ax.axhline(0, color=TEKS2, lw=0.6)
    ax.text(100 - jalur[0][2], -0.12, "L0 = jual solder kasar (NPV 0)", fontsize=6, color=TEKS2, va="top")
    for sk, c in zip(SKALA_KURVA, SKALA_WARNA):
        xs = [100 - r[2] for r in jalur]
        ys = [r[3][sk] / 1e6 for r in jalur]
        ax.plot(xs, ys, "-", color=c, lw=1.1, zorder=1)
        best = max(jalur, key=lambda r: r[3][sk])
        ax.plot(100 - best[2], best[3][sk] / 1e6, "o", ms=7, mfc="none", mec=c, mew=1.2, zorder=3)
        ax.text(xs[-1] * 0.8, ys[-1], f"{angka(sk, 'g')} t", fontsize=6.5, va="center", color=c)
        for r in jalur:
            ax.plot(100 - r[2], r[3][sk] / 1e6, "o", ms=3.2, color=LEVEL_WARNA[r[1]], mec="#ffffff", mew=0.4,
                    zorder=2)
        for r in luar:
            ax.plot(100 - r[2], r[3][sk] / 1e6, "x", ms=3.5, color=c, mew=0.9, zorder=2)
    top = SKALA_KURVA[-1]
    for r in jalur:
        if r[1] != "L2" or "base" in r[0]:
            ax.annotate(r[1], (100 - r[2], r[3][top] / 1e6), xytext=(0, 5), textcoords="offset points",
                        ha="center", fontsize=6.5, weight="bold")
    ax.set_xscale("log")
    ax.invert_xaxis()
    tik = (50, 90, 99, 99.9)
    ax.set_xticks([100 - t for t in tik], [angka(t, "g") for t in tik])
    ax.set_xlabel("Kadar Sn produk (%)")
    ax.set_ylabel("NPV setelah pajak (US$ juta)")
    _gaya(ax, "NPV terhadap kemurnian produk per skala", koma="y")
    fig.savefig(OUT / "kurva_kemurnian.png", dpi=300)
    plt.close(fig)
    return kk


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
    """Gambar 2 naskah (satu kolom): pengaruh pemulihan dross pada recovery Sn L2 dan NPV, dross dijual vs B3."""
    rec = {sk: m.recovery(m.neraca(dict(p, s1_pulih_skenario=sk), 7.5))["L2"][0] for sk, _ in SKENARIO}
    npv = {(sk, s, lv, d): m.tea(dict(p, s1_pulih_skenario=sk, dross_b3=d), lv, s)["npv"] / 1e6
           for sk, _ in SKENARIO for s, lv in ((7.5, "L2"), (m.S_REAL, "L1")) for d in (0, 1)}
    fig = plt.figure(figsize=(3.05, 3.35), layout="constrained")  # tinggi pas celah kolom kanan hal. 2
    a1, a2, a3 = (f.subplots() for f in fig.subfigures(3, 1, height_ratios=[0.66, 1.06, 1.24]))
    ys = [2, 1, 0]
    label = [lab for _, lab in SKENARIO]
    for y, (sk, _) in zip(ys, SKENARIO):
        a1.barh(y, rec[sk] * 100, color=DIJUAL if sk == 1 else ABU2, height=0.62)
        a1.text(rec[sk] * 100 + 1, y, angka(rec[sk] * 100, ".1f") + "%", va="center", fontsize=7)
    a1.set_yticks(ys, ["tanpa pemulihan", "a: pemisahan", "b: natrium sulfida"], fontsize=7)  # satu baris: panel pendek
    a1.set_xlim(0, 100), a1.set_xticks([])          # nilai sudah dianotasi; satuan di judul
    a1.spines["bottom"].set_visible(False)
    _gaya(a1, "(a) Recovery Sn L2, % Sn umpan ke crude tin")
    for ax, (s, lv), judul in ((a2, (7.5, "L2"), f"(b) NPV L2, skala brief {angka(7.5, 'g')} t/bulan"),
                               (a3, (m.S_REAL, "L1"), f"(c) NPV L1, laju historis {angka(m.S_REAL, 'g')} t/bulan")):
        for y, (sk, _) in zip(ys, SKENARIO):
            for d, dy, c in ((0, 0.17, DIJUAL), (1, -0.17, B3)):
                v = npv[(sk, s, lv, d)]
                ax.barh(y + dy, v, color=c, height=0.32, edgecolor="#ffffff", lw=0.5)
                ax.text(v + (0.02 if v >= 0 else -0.02), y + dy, angka(v, ".2f").replace("-", "−"), va="center", fontsize=7,
                        ha="left" if v >= 0 else "right")
        ax.axvline(0, color=TEKS2, lw=0.6)
        ax.set_yticks(ys, label, fontsize=7)
        ax.set_xlim(-0.4, 1.0)
        if ax is a3:                                  # sumbu x sama; label sekali di panel bawah
            ax.set_xlabel("NPV setelah pajak (US$ juta)", fontsize=7)
        ax.grid(axis="x", color=GRID, lw=0.5), ax.set_axisbelow(True)
        _gaya(ax, judul, koma="x")
    a3.legend(handles=[plt.Rectangle((0, 0), 1, 1, fc=DIJUAL), plt.Rectangle((0, 0), 1, 1, fc=B3)],
              labels=["dross dijual", "dross limbah B3"], fontsize=7, frameon=False,
              loc="upper right", handlelength=1)  # di dalam panel (c): sisi kanan kosong, tanpa tambah tinggi
    fig.savefig(OUT / "pemulihan_dross.png", dpi=300)
    plt.close(fig)
    return rec, npv


_t = next(t for t in m.TORNADO if t[1] == "p0")                    # rentang p0 dari model, bukan ketikan
PENDEK = {"p0": f"p0 solder kasar {angka(_t[2] * 100)}–{angka(_t[3] * 100)}%", "harga_sn": "harga Sn 36–49 rb US$/t",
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
    tetap = {"p0": p["p0"]}                              # p0 dari faktur REMIND (Lampiran I 9.4: kepekaan p0)
    _, best75, _, npv = m.monte_carlo(7.5, tetap=tetap)
    peluang = [best75 if sk == 7.5 else m.monte_carlo(sk, n=2000, tetap=tetap)[1] for sk in skala]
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
    _gaya(a1, f"(a) Peluang tiap level terbaik (Monte Carlo, p0 {angka(p['p0'] * 100)}%)")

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


def peta_jalan_kolom(p):
    """Gambar 6 naskah (satu kolom): Gantt ringkas Gambar L.1 tanpa kotak syarat (syarat gerbang ada di Gambar 3)."""
    cx = {lv: m.capex_level(p, lv, 7.5) for lv in m.LEVEL}
    baris = [("Fase 0: data", 0, 6, None, ABU, None), ("Fase 0: izin (AMDAL)", 6, 18, None, ABU2, None),
             ("L1 kettle", 18, 21, 44, LEVEL_WARNA["L1"], cx["L1"]), ("L2 tungku S2", 26, 32, 44, LEVEL_WARNA["L2"], cx["L2"]),
             ("pilot sel S3", 32, 38, None, ABU2, None), ("L3 sel S3", 38, 44, None, LEVEL_WARNA["L3"], cx["L3"])]
    fig, ax = plt.subplots(figsize=(3.05, 3.4), layout="constrained")
    for i, (lab, a, b, op, c, capex) in enumerate(baris):
        y = len(baris) - 1 - i
        l3 = lab.startswith("L3")
        ax.barh(y, b - a, left=a, height=0.55, color="#ffffff" if l3 else c, edgecolor=c, hatch="////" if l3 else None,
                lw=0.8)
        if op:
            slo = 2 if lab.startswith("L1") else 0          # SLO ~2 bulan sebelum operasi L1
            if slo:
                ax.barh(y, slo, left=b, height=0.22, color="#ffffff", edgecolor=TEKS2, lw=0.5)
                ax.text(b + 1, y + 0.17, "SLO", fontsize=7, color=TEKS2, ha="center", va="bottom")
            ax.barh(y, op - b - slo, left=b + slo, height=0.22, color=c, alpha=0.45, lw=0)
        if capex:
            ax.text(a - 0.5 if l3 else a, y - (0 if l3 else 0.4), f"US${angka(capex / 1e3)} ribu", fontsize=7,
                    ha="right" if l3 else "left", va="center", color=TEKS, zorder=3,
                    bbox=dict(boxstyle="square,pad=0.05", fc="#ffffff", ec="none"))
    ax.text(0.5, 0.6, "batang tebal: bangun" + chr(10) + "batang tipis: operasi" + chr(10) + "label: CAPEX kumulatif",
            fontsize=7, color=TEKS2, va="center", linespacing=1.2, zorder=3,
            bbox=dict(boxstyle="square,pad=0.15", fc="#ffffff", ec="none"))
    for x, g in ((6, "G0a"), (18, "G0"), (26, "G1"), (38, "G2")):
        ax.axvline(x, color=TEKS, lw=0.6, ls=(0, (2, 2)), zorder=0)
        ax.text(x, len(baris) - 0.45, g, ha="center", va="bottom", fontsize=7, weight="bold",
                bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec=TEKS, lw=0.6))
    ax.set_yticks(range(len(baris)), [r[0] for r in reversed(baris)], fontsize=7)
    ax.set_xlim(0, 44), ax.set_ylim(-0.6, len(baris) + 0.15)
    ax.set_xticks([0, 6, 18, 26, 38, 44])
    ax.set_xlabel("Bulan sejak mulai Fase 0", fontsize=7)
    _gaya(ax, " ")
    ax.spines["left"].set_visible(False), ax.tick_params(axis="y", length=0)
    fig.savefig(OUT / "peta_jalan_kolom.png", dpi=300)
    plt.close(fig)


def peta_jalan(p):
    """Gambar L.1: Gantt implementasi bertahap + gerbang keputusan (sumber: Lampiran L, tabel L.1 dan L.3)."""
    g1 = {sk: m.selisih_l2_min(p, sk, p["s2_p"]) for sk in (m.S_REAL, 7.5)}
    ag, ag_real = m.ambang_ag(p, 7.5), m.ambang_ag(p, m.S_REAL)
    gerbang = [(6, "G0a", "pra-gerbang: uji gabungan dengan data 0a–0e; konsultan AMDAL dikontrak hanya bila lolos"),
               (18, "G0", "NPV L1 atau paket L1+L2 ≥ 0, semua data Fase 0 (panel A Gambar 3); "
                          "Persetujuan Lingkungan dan Teknis terbit"),
               (26, "G1", f"crude tin (uji distilasi) − paduan ≥{angka(g1[m.S_REAL] * 100, '.1f')} poin pada "
                          f"{angka(m.S_REAL, 'g')} t ({angka(g1[7.5] * 100, '.1f')} pada 7,5 t), pada jaminan vendor tungku"),
               (38, "G2", f"Ag ≥{angka(ag_real * 100, '.3f')}% pada {angka(m.S_REAL, 'g')} t ({angka(ag * 100, '.3f')}% "
                          "pada 7,5 t; panel B Gambar 3); Sb, Bi, As sesuai spesifikasi pembeli")]
    cx = {lv: m.capex_level(p, lv, 7.5) for lv in m.LEVEL}
    # (label, mulai, selesai bangun, akhir operasi, warna, CAPEX kumulatif, posisi label CAPEX (x, dy, ha))
    # Jadwal = Lampiran L.1: data 0-6, AMDAL 6-18, L1 bangun 18-21 + SLO ~2 bulan, G1 26, L2 26-32, pilot S3 32-38, G2 38
    baris = [("Fase 0: data 0a–0e", 0, 6, None, ABU, None, None),
             ("Fase 0: izin", 6, 18, None, ABU2, None, None),
             ("L1 kettle + pemisah", 18, 21, 44, LEVEL_WARNA["L1"], cx["L1"], (21.3, -0.33, "left")),
             ("L2 tungku S2", 26, 32, 44, LEVEL_WARNA["L2"], cx["L2"], (32.3, -0.33, "left")),
             ("Pilot sel S3", 32, 38, None, ABU2, None, None),
             ("L3 sel S3", 38, 44, None, LEVEL_WARNA["L3"], cx["L3"], (37.6, 0, "right"))]
    fig, ax = plt.subplots(figsize=(6.1, 3.4), layout="constrained")
    for i, (lab, a, b, op, c, capex, pos) in enumerate(baris):
        y = len(baris) - 1 - i
        bersyarat = lab.startswith("L3")
        ax.barh(y, b - a, left=a, height=0.55, color="#ffffff" if bersyarat else c, edgecolor=c,
                hatch="////" if bersyarat else None, lw=0.8)
        if op:
            slo = 2 if lab.startswith("L1") else 0          # SLO ~2 bulan sebelum operasi L1 (Lampiran L.1)
            if slo:
                ax.barh(y, slo, left=b, height=0.22, color="#ffffff", edgecolor=TEKS2, lw=0.5)
                ax.text(b + 1, y + 0.17, "SLO", fontsize=7, color=TEKS2, ha="center", va="bottom")
            ax.barh(y, op - b - slo, left=b + slo, height=0.22, color=c, alpha=0.45, lw=0)
            ax.text(op, y + 0.17, "operasi", fontsize=7, color=TEKS2, ha="right", va="bottom")
        if capex:
            ax.text(pos[0], y + pos[1], f"CAPEX US${angka(capex / 1e3)} rb", fontsize=7, color=TEKS,
                    va="center", ha=pos[2])
    ax.text(12, len(baris) - 2, "AMDAL 12 bulan" + chr(10) + "(UKL-UPL: 3 bulan)", ha="center", va="center",
            fontsize=7, color=TEKS, linespacing=1.0)
    for x, g, _ in gerbang:
        ax.axvline(x, color=TEKS, lw=0.6, ls=(0, (2, 2)), zorder=0)
        ax.text(x, len(baris) - 0.45, g, ha="center", va="bottom", fontsize=7, weight="bold",
                bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec=TEKS, lw=0.6))
    kotak_g = ax.text(-0.2, -1.3, chr(10).join(f"{g}: {syarat}" for _, g, syarat in gerbang), fontsize=7, color=TEKS,
                      va="center", linespacing=1.25, zorder=3, transform=mtransforms.blended_transform_factory(
                          ax.transAxes, ax.transData), bbox=dict(boxstyle="round,pad=0.3", fc="#ffffff", ec=ABU2, lw=0.6))
    kotak_g.set_in_layout(False)                      # kotak syarat boleh melebar ke bawah label sumbu y
    ax.set_yticks(range(len(baris)), [r[0] for r in reversed(baris)], fontsize=7)
    ax.set_xlim(0, 44), ax.set_ylim(-2.1, len(baris) + 0.05)
    ax.set_xticks([0, 6, 9, 18, 21, 26, 32, 38, 44])
    ax.set_xlabel("Bulan sejak keputusan memulai Fase 0", fontsize=7)
    _gaya(ax, "Peta jalan bertahap dan gerbang keputusan")
    ax.spines["left"].set_visible(False), ax.tick_params(axis="y", length=0)
    fig.savefig(OUT / "peta_jalan.png", dpi=300)
    plt.close(fig)
    assert [g[0] for g in gerbang] == sorted(g[0] for g in gerbang)
    return g1, ag


def nilai_data(js):
    """Gambar 5 naskah (satu kolom): (a) EVPPI per data Fase 0 pada laju historis vs biaya data; (b) harapan NPV
    menurut aturan keputusan (Lampiran I.5 dan I.6). Angka dibaca dari angka_naskah.json agar sama dengan naskah."""
    f = lambda k: float(js[k].replace(".", "").replace(",", "."))
    data = [("payable paduan L1", "d_pay_l1"), ("CAPEX", "m_capex"), ("harga dross", "pay_dross_sn"),
            ("pemulihan pemisah", "s1_pulih_a"), ("selisih crude tin", "d_pay_l2"), ("lelehan terbawa", "s1_terbawa")]
    nilai = sorted(((lab, f("evppi_real_" + k)) for lab, k in data), key=lambda x: x[1])
    fig = plt.figure(figsize=(3.05, 5.0), layout="constrained")
    a1, a2 = (f_.subplots() for f_ in fig.subfigures(2, 1, height_ratios=[1.15, 1.0]))
    y = range(len(nilai))
    a1.axvspan(3, 7, color=GRID, zorder=0)
    a1.barh(y, [v for _, v in nilai], color=LEVEL_WARNA["L2"], height=0.6)
    for i, (_, v) in enumerate(nilai):
        a1.text(v + 1, i, angka(v, "g"), va="center", fontsize=7)
    a1.set_yticks(y, [lab for lab, _ in nilai], fontsize=7)
    a1.set_xlim(0, max(v for _, v in nilai) * 1.2)
    a1.set_xlabel("US$ ribu (abu-abu: biaya data)", fontsize=7)
    _gaya(a1, f"(a) Nilai tiap data Fase 0, {angka(m.S_REAL, 'g')} t/bulan", koma="x")
    aturan = [("bangun sekarang", "f0_sekarang", ABU), ("data Fase 0 dahulu", "f0_aturan", LEVEL_WARNA["L2"]),
              ("informasi sempurna", "f0_sempurna", ABU2)]
    for j, (sk, suf) in enumerate(((m.S_REAL, "_real"), (7.5, ""))):
        for k, (lab, kunci, c) in enumerate(aturan):
            v = f(kunci + suf)
            a2.bar(j + (k - 1) * 0.27, v, width=0.25, color=c, label=lab if j == 0 else None)
            a2.text(j + (k - 1) * 0.27, v + 8, angka(v, "g"), ha="center", va="bottom", fontsize=7)
    a2.set_xticks([0, 1], [f"{angka(m.S_REAL, 'g')} t/bulan", "7,5 t/bulan"], fontsize=7)
    a2.set_ylabel("US$ ribu", fontsize=7)
    a2.set_ylim(0, f("f0_sempurna") * 1.35)
    a2.legend(fontsize=7, frameon=False, loc="upper left", handlelength=1)
    _gaya(a2, "(b) Harapan NPV menurut aturan keputusan", koma="y")
    fig.savefig(OUT / "nilai_data.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    import json
    OUT.mkdir(parents=True, exist_ok=True)
    js = json.loads(pathlib.Path(__file__).with_name("angka_naskah.json").read_text(encoding="utf-8"))
    p = m.base()
    nb = diagram_alir(p, 7.5)
    diagram_alir_kolom(p, 7.5, nb)
    # angka di gambar = angka naskah (angka_naskah.json), dengan pembulatan yang sama
    tab_a, tab_b = pohon_keputusan(p)
    assert angka(tab_a[(p["p0"], 0.4)] * 100, ".1f") + "%" == js["pay_g0_real_40"]
    assert angka(tab_a[(p["p0"], 0.8)] * 100, ".1f") + "%" == js["pay_g0_real_80"]
    assert angka(tab_b[m.S_REAL]["g1"][0] * 100, ".1f") == js["sel_l2_real_12"]
    assert angka(tab_b[7.5]["g1"][0] * 100, ".1f") == js["impas_pay"]
    assert angka(tab_b[7.5]["g1"][1] * 100, ".1f") == js["sel_l2_30"]
    assert angka(tab_b[7.5]["ag"] * 100, ".3f") + "%" == js["ag_ambang"]
    rec, npv = pemulihan_dross(p)
    assert angka(rec[1] * 100, ".1f") + "%" == js["rec_l2"] and angka(rec[0] * 100, ".1f") + "%" == js["rec_l2_tanpa"]
    assert angka(rec[2] * 100, ".1f") + "%" == js["rec_l2_b"]
    assert angka(npv[(1, 7.5, "L2", 0)], ".2f") == js["npv_l2"] and angka(npv[(0, 7.5, "L2", 0)], ".2f") == js["npv_tanpa_l2"]
    assert angka(npv[(1, 7.5, "L2", 1)], ".2f") == js["npv_b3_l2"]
    assert angka(npv[(1, m.S_REAL, "L1", 0)], ".2f") == js["npv_real_l1"]
    best75 = ketidakpastian(p)
    assert all(angka(v * 100) + "%" == js["mc_" + k.lower()] for k, v in best75.items())
    g1, ag = peta_jalan(p)
    peta_jalan_kolom(p)
    assert angka(g1[m.S_REAL] * 100, ".1f") == js["sel_l2_real_12"] and angka(g1[7.5] * 100, ".1f") == js["impas_pay"]
    assert angka(ag * 100, ".3f") + "%" == js["ag_ambang"]
    nilai_data(js)
    z, skala, p0s = peta_keputusan(p)
    kk = kurva_kemurnian(p)
    assert all(abs(r[3][7.5] - m.tea(dict(p, **d), r[1], 7.5)["npv"]) < 1e-6
               for r, (_, _, d) in zip(kk[1:], m.TITIK_KEMURNIAN))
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
