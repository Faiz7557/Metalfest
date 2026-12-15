"""Gambar Full Paper (satu kolom, lebar 15,5 cm). Angka dihitung dari case02_model atau dibaca dari angka_fp.json.

Jalankan: python model/gambar_fp.py  ->  fullpaper/gambar/*.png. Dipanggil paper/script/build_fp.py.
"""
import json
import math
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyBboxPatch

import analisis_rm1 as rm1
import case02_model as m

OUT = Path(__file__).resolve().parent.parent / "fullpaper" / "gambar"
TEKS, TEKS2, GRID, ABU = "#191919", "#5c5c5c", "#e6e6e6", "#bdbdbd"
W = {"L0": "#dcdcdc", "L1": "#84b9f3", "L2": "#338ced", "L3": "#1757ac", "L3v": "#0f9960"}
PUTIH = ("L2", "L3", "L3v")
LEBAR = 6.1
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"], "font.size": 8.5, "text.color": TEKS, "axes.labelcolor": TEKS,
                     "xtick.color": TEKS2, "ytick.color": TEKS2, "axes.edgecolor": "#9a9a9a", "axes.linewidth": 0.7,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 9, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "savefig.dpi": 300, "xtick.major.size": 3, "ytick.major.size": 3})
P = m.base()
OK = dict(P, x_sb=0.0003)
JS = json.loads(Path(__file__).with_name("angka_fp.json").read_text(encoding="utf-8"))
A = JS["angka"]


def ang(x, f=",.0f"):
    return format(x, f).replace(",", "_").replace(".", ",").replace("_", ".").replace("-", "−")


def simpan(fig, nama):
    fig.savefig(OUT / f"{nama}.png")
    plt.close(fig)


def ellingham():
    fig, ax = plt.subplots(figsize=(LEBAR, 3.1), layout="constrained")
    T = [25, 450]
    warna = {"SnO2": W["L2"], "2PbO": "#191919"}
    for k in rm1.OKSIDA:
        if k == "2SnO":
            continue
        y = [rm1.dg_o2(k, t + 273.15) for t in T]
        ax.plot(T, y, color=warna.get(k, "#8a8a8a"), lw=2 if k in warna else 1.3, solid_capstyle="round")
        lab = {"2PbO": "2PbO", "SnO2": "SnO₂", "2ZnO": "2ZnO", "2Cu2O": "2Cu₂O", "2/3Al2O3": "⅔Al₂O₃"}[k]
        ax.text(456, y[1], lab, va="center", fontsize=8.5, weight="bold" if k in warna else "normal")
    a, b = rm1.dg_o2("SnO2", 623.15), rm1.dg_o2("2PbO", 623.15)
    ax.annotate("", (350, a), (350, b), arrowprops=dict(arrowstyle="<->", color=TEKS, lw=0.9, shrinkA=0, shrinkB=0))
    ax.text(344, (a + b) / 2, f"{ang(b - a)} kJ\nK ≈ 2×10¹¹", ha="right", va="center", fontsize=8.5)
    ax.set(xlim=(25, 450), xlabel="Suhu (°C)", ylabel="ΔG° oksidasi (kJ/mol O₂)")
    ax.yaxis.set_major_formatter(lambda v, _: ang(v))
    ax.grid(axis="y", color=GRID, lw=0.6)
    simpan(fig, "ellingham")


def rasio_snpb():
    """Titik Sn/Pb: sampel brief terhadap rentang board TV dan solder standar."""
    fig, ax = plt.subplots(figsize=(LEBAR, 1.75), layout="constrained")
    lcd, crt = rm1.BOARD["Residu shredder TV LCD"], rm1.BOARD["PCB TV CRT 1980–2005"]
    ax.axvspan(lcd, crt, ymin=0.40, ymax=0.60, color="#dbe9fb", lw=0)
    ax.axhline(0, color="#9a9a9a", lw=0.7)
    titik = [(lcd, "TV LCD\n0,76", -1, "#8a8a8a"), (rm1.rasio(rm1.V1), "V1\n0,79", 1, W["L3"]), (rm1.rasio(rm1.Y2F), "Y2 + fluks\n1,08", 1, W["L3"]),
             (rm1.rasio(rm1.Y2), "Y2\n1,10", -1, W["L3"]), (crt, "TV CRT\n1,34", -1, "#8a8a8a"), (1.5, "Sn60Pb40\n1,50", -1, "#8a8a8a"),
             (63 / 37, "Sn63Pb37\n1,70", -1, "#8a8a8a")]
    for x, lab, d, c in titik:
        ax.plot(x, 0, "o", ms=9, color=c, mec="white", mew=1.2, zorder=3)
        ax.text(x, 0.42 * d, lab, ha="center", va="bottom" if d > 0 else "top", fontsize=8.5, linespacing=1.15)
    ax.text(0.93, -0.13, "rentang PCB TV utuh", fontsize=8, color=TEKS2, va="center", ha="center")
    ax.set(xlim=(0.65, 1.8), ylim=(-1.35, 1.35), yticks=[], xlabel="Rasio massa Sn/Pb")
    ax.xaxis.set_major_formatter(lambda v, _: ang(v, ".1f"))
    ax.spines["left"].set_visible(False)
    simpan(fig, "rasio_snpb")


def diagram_alir():
    nb = m.neraca(P, 7.5)
    kg = lambda k: ang(sum(nb[k].values()))
    sn = lambda k, d=".1f": ang(nb[k]["sn"] / sum(nb[k].values()) * 100, d)
    fig = plt.figure(figsize=(LEBAR, 3.9))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, LEBAR), ylim=(0, 3.9))
    ax.axis("off")

    def kotak(x, y, judul, sub, w=1.08, h=0.52, putus=False, fc="#ffffff"):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.06", fc=fc, ec=TEKS,
                                    lw=0.9, ls=(0, (3, 2)) if putus else "-"))
        ax.text(x, y + 0.09, judul, ha="center", va="center", fontsize=8.5, weight="bold")
        ax.text(x, y - 0.11, sub, ha="center", va="center", fontsize=7.5, color=TEKS2)

    def ar(a, b, putus=False):
        ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.9, shrinkA=0, shrinkB=0,
                                              ls=(0, (3, 2)) if putus else "-"))

    def produk(x, y, lv, teks, w=1.2):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - 0.24), w, 0.48, boxstyle="round,pad=0,rounding_size=0.06", fc=W[lv], lw=0))
        ax.text(x, y, teks, ha="center", va="center", fontsize=7.8, linespacing=1.2, color="white" if lv in PUTIH else TEKS)

    ym, xs = 2.15, (1.22, 2.72, 4.22)
    ar((0.02, ym), (xs[0] - 0.54, ym))
    ax.text(0.02, ym + 0.36, f"Solder kasar\n{kg('umpan')} kg\n{sn('umpan')}% Sn", fontsize=7.8, va="center", linespacing=1.2)
    kotak(xs[0], ym, "S0 Liquation", "250–350 °C")
    kotak(xs[1], ym, "S1 Drossing", "~250 °C")
    kotak(xs[2], ym, "S2 Distilasi vakum", "982 °C; 1,2 Pa", w=1.16)
    ar((xs[0] + 0.54, ym), (xs[1] - 0.54, ym))
    ar((xs[1] + 0.54, ym), (xs[2] - 0.58, ym))
    ax.text((xs[1] + xs[2]) / 2 - 0.02, ym + 0.1, f"{kg('paduan_S1')}", fontsize=7.5, ha="center", color=TEKS2)
    ar((xs[2] + 0.58, ym), (4.91, ym))
    produk(5.47, ym, "L2", f"L2 crude tin\n{kg('crude_S2')} kg; {A['kadar_l2']}%", w=0.98 + 0.14)
    # residu ke bawah
    ar((xs[0], ym - 0.26), (xs[0], 1.18))
    ax.text(xs[0], 1.13, f"skim Al {kg('skim_S0')} kg", fontsize=7.8, ha="center", va="top")
    kotak(xs[1], 1.38, "Pemisah dross", "pulih 80%", h=0.46)
    ar((xs[1] - 0.18, ym - 0.26), (xs[1] - 0.18, 1.61))
    ar((xs[1] + 0.18, 1.61), (xs[1] + 0.18, ym - 0.26))
    ar((xs[1], 1.15), (xs[1], 0.82))
    ax.text(xs[1], 0.78, f"dross Cu₆Sn₅ {kg('dross_S1')} kg\n({ang(nb['dross_S1']['sn'])} kg Sn) ke pemanfaat B3", fontsize=7.8,
            ha="center", va="top", linespacing=1.2)
    ar((xs[2], ym - 0.26), (xs[2], 1.18))
    ax.text(xs[2], 1.13, f"kondensat Pb {kg('kondensat_S2')} kg\nke smelter Pb", fontsize=7.8, ha="center", va="top", linespacing=1.2)
    # cabang L1
    kotak(xs[1], 3.02, "Spesifikasi L1", "NH₄Cl, S, + Pb", h=0.46, putus=True)
    ar((xs[1], ym + 0.26), (xs[1], 2.79), True)
    ar((xs[1], 3.25), (xs[1], 3.38), True)
    l1 = sum(nb["paduan_L1"].values()) + m.pb_tambah_l1(P, nb)
    produk(xs[1], 3.63, "L1", f"L1 S-Pb55Sn45\n{ang(l1)} kg; 45,0%")
    # tahap akhir bersyarat
    kotak(xs[2], 3.02, "Sulfur + VD2", "1.049 °C; 0,5 Pa", h=0.46, putus=True, w=1.16)
    kotak(5.47, 3.02, "S3 Elektrorefining", "sulfat; 0,35 V", h=0.46, putus=True, w=1.16)
    ar((5.25, ym + 0.24), (4.62, 2.79), True)
    ar((5.55, ym + 0.24), (5.55, 2.79), True)
    ar((xs[2], 3.25), (xs[2], 3.38), True)
    ar((5.47, 3.25), (5.47, 3.38), True)
    produk(xs[2], 3.63, "L3v", f"L3v (assay lolos)\n{kg('produk_L3v')} kg; 99,87%")
    produk(5.47, 3.63, "L3", f"L3 (Ag tinggi)\n{kg('katoda_S3')} kg; ≥99,9%")
    ax.text(0.02, 0.1, "Massa per bulan pada 7,5 t solder kasar. Garis penuh: rute utama. Garis putus: cabang bersyarat.", fontsize=7.8,
            color=TEKS2)
    simpan(fig, "diagram_alir")


def kurva_kemurnian():
    skala = (30.0, 15.0, 7.5, 4.4)
    warna = ("#1f2f44", "#4a5d73", W["L2"], "#9aa7b5")
    fig, ax = plt.subplots(figsize=(LEBAR, 3.3), layout="constrained")
    kat = ["L0\n43,4", "L1\n45,0", f"L2\n{A['kadar_l2']}", f"L3v di luar\nspesifikasi {A['kadar_l3v']}", f"L3v assay\nlolos {A['kadar_l3vok']}", "L3\n≥99,9"]
    kasus = [None, (P, "L1"), (P, "L2"), (P, "L3v"), (OK, "L3v"), (P, "L3")]
    for s, c in zip(skala, warna):
        y = [0 if k is None else m.tea(k[0], k[1], s)["npv"] / 1e6 for k in kasus]
        ax.plot(range(6), y, "-o", color=c, lw=2 if s == 7.5 else 1.3, ms=6, mec="white", mew=1)
        j = max(range(6), key=y.__getitem__)
        ax.plot(j, y[j], "o", ms=11, mfc="none", mec=c, mew=1.4)
        ax.text(5.1, y[-1], f"{ang(s, 'g')} t/bulan", va="center", fontsize=8.5, weight="bold" if s == 7.5 else "normal",
                color=TEKS if s >= 7.5 else TEKS2)
    ax.axhline(0, color="#9a9a9a", lw=0.7)
    ax.set_xticks(range(6), kat)
    ax.set(xlim=(-0.2, 5.95), ylabel="NPV setelah pajak (US$ juta)", xlabel="Level dan kadar Sn produk (%)")
    ax.yaxis.set_major_formatter(lambda v, _: ang(v, "g"))
    ax.grid(axis="y", color=GRID, lw=0.6)
    simpan(fig, "kurva_kemurnian")


HARGA_TAHUNAN = {2016: 17934, 2017: 20061, 2018: 20145, 2019: 18661, 2020: 17125, 2021: 32387, 2022: 31383, 2023: 25912,
                 2024: 30059, 2025: 34058, 2026: 51365}     # IMF/FRED (audit/putaran4/riset_dross_harga.md); 2026 = Jan-Okt


def harga_impas():
    fig, ax = plt.subplots(figsize=(LEBAR, 3.1), layout="constrained")
    x, y = list(HARGA_TAHUNAN), [v / 1e3 for v in HARGA_TAHUNAN.values()]
    ax.bar(x, y, width=0.62, color=[ABU] * 10 + ["#8a8a8a"], lw=0)
    for a, b in zip(x, y):
        ax.text(a, 1.2, ang(b, ".0f"), ha="center", fontsize=8.5, color=TEKS if a < 2026 else "white")
    garis = [(m.harga_impas(P, 7.5, "L1"), "L1 = 0", W["L1"]), (m.harga_impas(P, 7.5, "L2"), "L2 = 0", W["L2"]),
             (m.harga_impas(P, 7.5, "L2", "L1"), "L2 = L1", W["L3"])]
    for h, lab, c in garis:
        ax.plot([2015.5, 2026.5], [h / 1e3] * 2, color=c, lw=2)
        ax.text(2026.6, h / 1e3, f"{lab}: {ang(h / 1e3, '.1f')}", va="center", fontsize=8.5)
    ax.plot([2025.9, 2026.5], [40.825] * 2, color=TEKS, lw=1, ls=(0, (3, 2)))
    ax.text(2026.6, 41.4, "brief: 40,8", va="center", fontsize=8.5)
    ax.set_xticks(x, [*map(str, x[:-1]), "2026\nJan–Okt"])
    ax.set(xlim=(2015.4, 2028.0), ylabel="Harga Sn (ribu US$/t)")
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    simpan(fig, "harga_impas")


def peta_keputusan():
    a, b = math.log10(2), math.log10(100)
    skala = [10 ** (a + i * (b - a) / 79) for i in range(80)]
    p0s = [0.38 + i * 0.42 / 59 for i in range(60)]
    kode = {"L0": 0, "L1": 1, "L2": 2, "L3": 3}
    z = []
    for q in p0s:
        z.append([])
        for s in skala:
            npv = {lv: m.tea(dict(P, p0=q), lv, s)["npv"] for lv in ("L1", "L2", "L3")}
            lv = max(npv, key=npv.get)
            z[-1].append(kode[lv if npv[lv] > 0 else "L0"])
    fig, ax = plt.subplots(figsize=(LEBAR, 3.3), layout="constrained")
    ax.pcolormesh(skala, [q * 100 for q in p0s], z, cmap=ListedColormap([W[k] for k in kode]), vmin=-0.5, vmax=3.5,
                  shading="nearest", edgecolors="face")
    ax.set_xscale("log")
    for lv, (x, y) in {"L0": (3.2, 70), "L1": (3.1, 42), "L2": (18, 48), "L3": (79, 62)}.items():
        ax.text(x, y, {"L0": "L0\njual solder kasar", "L1": "L1\npaduan", "L2": "L2\ncrude tin", "L3": "L3\nkatode"}[lv], ha="center",
                va="center", fontsize=9, weight="bold", color="white" if lv in PUTIH else TEKS, linespacing=1.2)
    for s, lab, dx in ((m.S_REAL, "laju historis\n4,4 t", 0.82), (7.5, "brief\n7,5 t", 1.16)):
        ax.plot(s, 55, "o", ms=8, mfc="white", mec=TEKS, mew=1.3)
        ax.text(s * dx, 58.5, lab, ha="right" if dx < 1 else "left", va="center", fontsize=8, linespacing=1.1,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
    ax.set_xticks([2, 5, 10, 20, 50, 100], ["2", "5", "10", "20", "50", "100"])
    ax.minorticks_off()
    ax.set(xlabel="Skala (t solder kasar/bulan)", ylabel="p0: nilai Sn yang dibayar\nuntuk solder kasar sekarang (%)")
    simpan(fig, "peta_keputusan")


def ketidakpastian():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(LEBAR, 3.2), layout="constrained", width_ratios=[1.05, 1])
    skala = [2, 3, 4.4, 6, 7.5, 10, 15, 20, 30, 50]
    urut = ("L0", "L1", "L2", "L3v", "L3")
    npv75 = None
    hasil = []
    for s in skala:
        _, b, _, npv = m.monte_carlo(s, n=10000 if s == 7.5 else 2000, tetap={"p0": P["p0"]})
        hasil.append(b)
        npv75 = npv if s == 7.5 else npv75
    ys = [[b[lv] * 100 for b in hasil] for lv in urut]
    a1.stackplot(skala, ys, colors=[W[lv] for lv in urut], edgecolor="white", lw=1)
    for lv, (x, y) in {"L0": (2.75, 45), "L1": (7.0, 58), "L2": (14, 33), "L3": (34, 75)}.items():
        a1.text(x, y, lv, ha="center", va="center", fontsize=9, weight="bold", color="white" if lv in PUTIH else TEKS)
    a1.annotate("L3v", (25, sum(v[7] for v in ys[:3]) + 3), (14, 96), fontsize=8.5, weight="bold", color="white",
                arrowprops=dict(arrowstyle="-", color="white", lw=0.8))
    for s in (4.4, 7.5):
        a1.axvline(s, color=TEKS, lw=0.8, ls=(0, (3, 2)))
    a1.set_xscale("log")
    a1.set_xticks([2, 4.4, 7.5, 15, 30, 50], ["2", "4,4", "7,5", "15", "30", "50"])
    a1.minorticks_off()
    a1.set(xlim=(2, 50), ylim=(0, 100), xlabel="Skala (t solder kasar/bulan)", ylabel="Peluang jadi level terbaik (%)", title="(a) Pilihan per skala")
    for i, lv in enumerate(("L3", "L3v", "L2", "L1")):
        v = sorted(x / 1e6 for x in npv75[lv])
        q = lambda f: v[int(f * len(v))]
        a2.plot([q(0.1), q(0.9)], [i, i], color=W[lv], lw=7, solid_capstyle="butt")
        a2.plot(statistics.fmean(v), i, "o", ms=7, color="white", mec=TEKS, mew=1.2, zorder=3)
        a2.plot(m.tea(P, lv, 7.5)["npv"] / 1e6, i, "D", ms=5, color=TEKS, zorder=3)
        a2.text(0.88, i, f"{ang(sum(x > 0 for x in v) / len(v) * 100)}%", va="center", ha="center", fontsize=8.5)
    a2.text(0.88, 3.62, "NPV > 0", ha="center", fontsize=8, color=TEKS2)
    a2.axvline(0, color="#9a9a9a", lw=0.8)
    a2.set_yticks(range(4), ("L3", "L3v", "L2", "L1"))
    a2.set(xlim=(-1.05, 1.05), ylim=(-1.15, 3.95), xlabel="NPV setelah pajak (US$ juta)", title="(b) Sebaran NPV pada 7,5 t")
    a2.plot(-0.95, -0.8, "o", ms=7, color="white", mec=TEKS, mew=1.2), a2.text(-0.87, -0.8, "rata-rata", va="center", fontsize=8)
    a2.plot(-0.3, -0.8, "D", ms=5, color=TEKS), a2.text(-0.23, -0.8, "kasus dasar; batang = P10–P90", va="center", fontsize=8)
    a2.xaxis.set_major_formatter(lambda v, _: ang(v, "g"))
    simpan(fig, "ketidakpastian")


def nilai_data():
    f = lambda k: float(A[k].replace(".", "").replace(",", ".").replace("−", "-"))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(LEBAR, 2.9), layout="constrained", width_ratios=[1.25, 1])
    rows = [(r[0].replace("*", ""), float(r[1].replace(",", "."))) for r in JS["tabel"]["evppi"][1]]
    rows = sorted(rows + [("Bayaran sekarang, p0", f("evppi_p0"))], key=lambda r: r[1])
    rows = [r for r in rows if r[1] >= 0.5]
    a1.barh(range(len(rows)), [v for _, v in rows], color=W["L2"], height=0.6)
    for i, (_, v) in enumerate(rows):
        a1.text(v + 0.6, i, ang(v, ".0f"), va="center", fontsize=8.5)
    a1.set_yticks(range(len(rows)), [k for k, _ in rows])
    a1.set(xlim=(0, max(v for _, v in rows) * 1.15), xlabel="EVPPI (ribu US$)", title="(a) Nilai tiap data, 7,5 t")
    a1.tick_params(axis="y", length=0)
    lab = ("biaya\nFase 0", "nilai\npada 4,4 t", "nilai\npada 7,5 t")
    v = (f("f0_biaya_hi"), f("f0_nilai_real"), f("f0_nilai"))
    a2.bar(range(3), v, color=["#8a8a8a", W["L2"], W["L2"]], width=0.55)
    for i, x in enumerate(v):
        a2.text(i, x + 2, ("≤" if i == 0 else "") + ang(x), ha="center", fontsize=9, weight="bold")
    a2.set_xticks(range(3), lab)
    a2.set(ylim=(0, f("f0_nilai") * 1.15), ylabel="ribu US$", title="(b) Biaya dan nilai Fase 0")
    simpan(fig, "nilai_data")


def pohon_keputusan():
    fig = plt.figure(figsize=(LEBAR, 4.3))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, LEBAR), ylim=(0, 4.3))
    ax.axis("off")

    def node(x, y, w, baris, fc="#ffffff", warna=TEKS, ec=TEKS):
        h = 0.14 + 0.16 * len(baris)
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.06", fc=fc, ec=ec, lw=0.9))
        for i, t in enumerate(baris):
            ax.text(x, y + ((len(baris) - 1) / 2 - i) * 0.16, t, ha="center", va="center", fontsize=8, color=warna,
                    weight="bold" if i == 0 else "normal")
        return y - h / 2, y + h / 2

    def ar(a, b, t=None, dx=0.06, ha="left"):
        ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.9, shrinkA=0, shrinkB=0))
        if t:
            ax.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + (0.07 if a[1] == b[1] else 0), t, fontsize=8, ha=ha,
                    va="bottom" if a[1] == b[1] else "center", color=TEKS2)
    xc, wc = 2.12, 4.06
    gerbang = [
        (3.98, [f"Fase 0 (6 bulan, US${A['f0_biaya_lo']}–{A['f0_biaya_hi']} ribu)", "faktur p0, tonase, assay, uji pemisah, uji distilasi, kuotasi untuk dua status produk"], "#f1f1f1"),
        (3.16, ["G0s. Status dan pasar", "standar produk diterima KLH? pembeli berizin menyatakan minat tertulis?"], "#ffffff"),
        (2.34, ["G0. NPV L1 ≥ 0, atau paket L1+L2 ≥ 0", "semua data Fase 0 sekaligus: p0, skala, harga Sn, kuotasi, CAPEX, pemulihan"], "#ffffff"),
        (1.52, ["G1. NPV L2 ≥ NPV L1 (paket: diputus di G0)", f"selisih payable ≥ {A['selisih']} poin; jaminan tekanan, suhu, dan luas tungku"], "#ffffff"),
        (0.70, ["G2. Assay umpan", f"Sb ≤ {A['sb_maks']}, As ≤ {A['as_maks']}, Ag ≤ {A['ag_maks']}: VD2 (L3v).  Ag ≥ {A['ag']}: S3 (L3)"], "#ffffff")]
    tepi = [node(xc, y, wc, b, fc) for y, b, fc in gerbang]
    for (bawah, _), (_, atas), t in zip(tepi, tepi[1:], (None, "ya", "ya", "bangun S2, operasi")):
        ar((xc, bawah), (xc, atas), t)
    for y, lv, b in ((3.16, "L0", ["L0", "tetap jual solder kasar"]), (2.34, "L0", ["L0", "ulang kuotasi tiap tahun"]),
                     (1.52, "L1", ["L1", "kettle + pemisah dross"]), (0.70, "L2", ["L2", "berhenti di crude tin"])):
        node(5.33, y, 1.42, b, W[lv], "white" if lv in PUTIH else TEKS, W[lv])
        ar((xc + wc / 2, y), (5.33 - 0.71, y), "tidak", dx=-0.02, ha="center")
    ax.text(0.1, 0.16, "Setiap gerbang memasukkan semua data sekaligus ke model. Angka pada 7,5 t solder kasar/bulan.", fontsize=8, color=TEKS2)
    simpan(fig, "pohon_keputusan")


def peta_jalan():
    cx = {lv: m.capex_level(P, lv, 7.5) for lv in ("L1", "L2", "L3v")}
    baris = [("Fase 0: data dan uji lab", 0, 6, None, "#8a8a8a", ""), ("Izin: AMDAL dan persetujuan teknis", 6, 18, None, ABU, ""),
             ("L1: kettle dan pemisah dross", 18, 21, 48, W["L1"], f"US${ang(cx['L1'] / 1e3)} ribu"),
             ("L2: tungku vakum S2", 26, 34, 48, W["L2"], f"kumulatif US${ang(cx['L2'] / 1e3)} ribu"),
             ("VD2 bila assay lolos", 42, 45, 48, W["L3v"], "")]
    fig, ax = plt.subplots(figsize=(LEBAR, 2.7), layout="constrained")
    for i, (lab, a, b, op, c, t) in enumerate(baris):
        y = len(baris) - 1 - i
        ax.barh(y, b - a, left=a, height=0.5, color=c)
        if op:
            slo = 2 if lab.startswith(("L1", "L2")) else 0
            if slo:
                ax.barh(y, slo, left=b, height=0.5, color="white", edgecolor=c, hatch="////", lw=0.8)
            ax.barh(y, op - b - slo, left=b + slo, height=0.18, color=c, alpha=0.55)
        if t:
            ax.text(a - 0.4 if lab.startswith("L2") else b + 2.4, y + (0 if lab.startswith("L2") else 0.34), t, fontsize=8, va="center", ha="right" if lab.startswith("L2") else "left", bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none"))
    for x, g in ((6, "G0a"), (18, "G0"), (26, "G1"), (42, "G2")):
        ax.plot([x, x], [-0.5, len(baris) - 0.42], color=TEKS, lw=0.8, ls=(0, (3, 2)), zorder=0)
        ax.text(x, len(baris) - 0.38, g, ha="center", va="bottom", fontsize=8.5, weight="bold")
    ax.set_yticks(range(len(baris)), [r[0] for r in reversed(baris)])
    ax.tick_params(axis="y", length=0)
    ax.set(xlim=(0, 48), ylim=(-0.5, len(baris) - 0.05), xlabel="Bulan sejak mulai Fase 0 (arsir: SLO; batang tipis: operasi)")
    ax.set_xticks([0, 6, 18, 26, 36, 42, 48])
    ax.spines["left"].set_visible(False)
    simpan(fig, "peta_jalan")


SEMUA = (ellingham, rasio_snpb, diagram_alir, kurva_kemurnian, harga_impas, peta_keputusan, ketidakpastian, nilai_data,
         pohon_keputusan, peta_jalan)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    assert A["npv_l2"] == m.n(m.tea(P, "L2", 7.5)["npv"] / 1e6, 2), "angka_fp.json lebih tua dari model"
    for f in SEMUA:
        f()
    print("OK:", *sorted(x.name for x in OUT.glob("*.png")))
