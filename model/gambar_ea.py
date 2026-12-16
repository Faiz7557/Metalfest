"""Gambar kolom Extended Abstract (lebar 7,6 cm), gaya dan angka sama dengan gambar Full Paper.

Jalankan: python model/gambar_ea.py -> EA/lampiran/gambar/ea_*.png. Dipanggil paper/script/build.py.
Gambar disisipkan 1:1 di kolom, jadi ukuran huruf di sini sama dengan ukuran cetak.
"""
import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyBboxPatch

from gambar_fp import A, OK, P, PUTIH, TEKS, TEKS2, GRID, W, ang, m

OUT = Path(__file__).resolve().parent.parent / "EA" / "lampiran" / "gambar"
LEBAR = 7.6 / 2.54
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
                     "axes.labelsize": 7})


def simpan(fig, nama):
    fig.savefig(OUT / f"ea_{nama}.png", dpi=300)
    plt.close(fig)


def _kanvas(tinggi):
    fig = plt.figure(figsize=(LEBAR, tinggi))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, LEBAR), ylim=(0, tinggi))
    ax.axis("off")
    return fig, ax


def _kotak(ax, x, y, w, baris, fc="#ffffff", warna=TEKS, ec=TEKS, putus=False, ukuran=6.5):
    h = 0.1 + 0.13 * len(baris)
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.05", fc=fc,
                                ec=ec, lw=0.8, ls=(0, (3, 2)) if putus else "-"))
    for i, t in enumerate(baris):
        ax.text(x, y + ((len(baris) - 1) / 2 - i) * 0.13, t, ha="center", va="center", fontsize=ukuran, color=warna,
                weight="bold" if i == 0 else "normal")
    return x - w / 2, x + w / 2, y - h / 2, y + h / 2


def _panah(ax, a, b, putus=False):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=TEKS, lw=0.8, shrinkA=0, shrinkB=0,
                                          mutation_scale=7, ls=(0, (3, 2)) if putus else "-"))


def diagram_alir():
    nb = m.neraca(P, 7.5)
    kg = lambda k: ang(sum(nb[k].values()))
    sn_umpan = ang(nb["umpan"]["sn"] / sum(nb["umpan"].values()) * 100, ".1f")
    l1 = sum(nb["paduan_L1"].values()) + m.pb_tambah_l1(P, nb)
    fig, ax = _kanvas(4.0)
    xm, wm, xl, wl, xr = 1.46, 1.16, 0.42, 0.8, 2.6
    kecil = dict(fontsize=6.2, va="top", linespacing=1.15)
    ax.text(xm, 3.93, f"solder kasar {kg('umpan')} kg; {sn_umpan}% Sn", ha="center", va="top", fontsize=6.5)
    _panah(ax, (xm, 3.78), (xm, 3.62))
    s0 = _kotak(ax, xm, 3.45, wm, ["S0 Liquation", "250–350 °C"])
    _panah(ax, (s0[1], 3.45), (2.22, 3.45))
    ax.text(2.25, 3.56, f"skim Al\n{kg('skim_S0')} kg", ha="left", **kecil)
    _panah(ax, (xm, s0[2]), (xm, 2.86))
    s1 = _kotak(ax, xm, 2.69, wm, ["S1 Drossing", "~250 °C, Cu₆Sn₅ + S"])
    pd = _kotak(ax, xr, 2.69, 0.74, ["Pemisah", "dross, pulih 80%"], ukuran=6.2)
    _panah(ax, (s1[1], 2.75), (pd[0], 2.75))
    _panah(ax, (pd[0], 2.63), (s1[1], 2.63))
    _panah(ax, (xr, pd[2]), (xr, 2.3))
    ax.text(2.98, 2.27, f"dross Cu₆Sn₅\n{kg('dross_S1')} kg ({ang(nb['dross_S1']['sn'])} Sn)\nke pemanfaat B3", ha="right",
            **kecil)
    # cabang L1 (kiri)
    sp = _kotak(ax, xl, 2.69, wl - 0.04, ["Spesifikasi", "NH₄Cl, S, +Pb"], putus=True, ukuran=6.2)
    _panah(ax, (s1[0], 2.69), (sp[1], 2.69), True)
    _panah(ax, (xl, sp[2]), (xl, 2.17), True)
    _kotak(ax, xl, 1.98, wl, ["L1 S-Pb55Sn45", f"{ang(l1)} kg; {A['kadar_l1']}%"], W["L1"], ec=W["L1"], ukuran=6.2)
    _panah(ax, (xm, s1[2]), (xm, 2.0))
    ax.text(xm + 0.05, 2.3, f"{kg('paduan_S1')} kg", fontsize=6.2, color=TEKS2, va="center")
    s2 = _kotak(ax, xm, 1.83, wm, ["S2 Distilasi vakum", "982 °C; 1,2 Pa"])
    _panah(ax, (s2[1], 1.83), (2.22, 1.83))
    ax.text(2.98, 1.74, f"kondensat Pb\n{kg('kondensat_S2')} kg\nke smelter Pb", ha="right", **kecil)
    _panah(ax, (xm, s2[2]), (xm, 1.37))
    l2 = _kotak(ax, xm, 1.2, wm + 0.1, ["L2 crude tin", f"{kg('crude_S2')} kg; {A['kadar_l2']}% Sn"], W["L2"], "white",
                W["L2"])
    for x, lv, baris in ((0.72, "L3v", ["L3v: + sulfur, VD2", f"{A['kadar_l3vok']}% bila assay lolos"]),
                         (2.27, "L3", ["L3: + S3 elektrorefining", "≥99,9% bila Ag tinggi"])):
        k = _kotak(ax, x, 0.5, 1.36, baris, W[lv], "white", W[lv], ukuran=6.2)
        _panah(ax, (xm + (x - xm) * 0.25, l2[2]), (x, k[3]), True)
    ax.text(0.02, 0.06, "kg/bulan pada 7,5 t solder kasar; garis putus: cabang bersyarat", fontsize=6, color=TEKS2)
    simpan(fig, "diagram_alir")


def kurva_kemurnian():
    skala = (30.0, 15.0, 7.5, 4.4)
    warna = ("#1f2f44", "#4a5d73", W["L2"], "#9aa7b5")
    fig, ax = plt.subplots(figsize=(LEBAR, 2.3), layout="constrained")
    kat = ["L0\n43,4", "L1\n45,0", f"L2\n{A['kadar_l2']}", f"L3v-a\n{A['kadar_l3v']}", f"L3v-b\n{A['kadar_l3vok']}", "L3\n≥99,9"]
    kasus = [None, (P, "L1"), (P, "L2"), (P, "L3v"), (OK, "L3v"), (P, "L3")]
    for s, c in zip(skala, warna):
        y = [0 if k is None else m.tea(k[0], k[1], s)["npv"] / 1e6 for k in kasus]
        ax.plot(range(6), y, "-o", color=c, lw=1.6 if s == 7.5 else 1.0, ms=3.5, mec="white", mew=0.6)
        j = max(range(6), key=y.__getitem__)
        ax.plot(j, y[j], "o", ms=7, mfc="none", mec=c, mew=1.0)
        ax.text(5.15, y[-1], f"{ang(s, 'g')} t", va="center", fontsize=6.5, weight="bold" if s == 7.5 else "normal",
                color=TEKS if s >= 7.5 else TEKS2)
    ax.axhline(0, color="#9a9a9a", lw=0.6)
    ax.text(-0.15, 4.35, "a: Sb umpan 0,125% (luar spesifikasi)\nb: assay lolos", fontsize=6, color=TEKS2, va="top")
    ax.set_xticks(range(6), kat, fontsize=6)
    ax.set(xlim=(-0.25, 5.7), ylabel="NPV setelah pajak (US$ juta)", xlabel="Level dan kadar Sn produk (%)")
    ax.yaxis.set_major_formatter(lambda v, _: ang(v, "g"))
    ax.grid(axis="y", color=GRID, lw=0.5)
    simpan(fig, "kurva_kemurnian")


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
    fig, ax = plt.subplots(figsize=(LEBAR, 2.25), layout="constrained")
    ax.pcolormesh(skala, [q * 100 for q in p0s], z, cmap=ListedColormap([W[k] for k in kode]), vmin=-0.5, vmax=3.5,
                  shading="nearest", edgecolors="face")
    ax.set_xscale("log")
    for lv, (x, y) in {"L0": (5.5, 72), "L1": (3.0, 42), "L2": (19, 47), "L3": (76, 58)}.items():
        ax.text(x, y, {"L0": "L0 jual solder kasar", "L1": "L1\npaduan", "L2": "L2\ncrude tin", "L3": "L3\nkatode"}[lv],
                ha="center", va="center", fontsize=6.5, weight="bold", color="white" if lv in PUTIH else TEKS,
                linespacing=1.1)
    for s, lab in ((m.S_REAL, "4,4 t"), (7.5, "7,5 t")):
        ax.plot(s, 55, "o", ms=5, mfc="white", mec=TEKS, mew=1.0)
        ax.text(s, 58.2, lab, ha="center", va="bottom", fontsize=6,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))
    ax.set_xticks([2, 5, 10, 20, 50, 100], ["2", "5", "10", "20", "50", "100"])
    ax.minorticks_off()
    ax.set(xlabel="Skala (t solder kasar/bulan)", ylabel="p₀ (% nilai Sn)")
    simpan(fig, "peta_keputusan")


def pohon_keputusan():
    fig, ax = _kanvas(3.55)
    xc, wc, xo, wo = 1.03, 1.96, 2.56, 0.84
    gerbang = [
        (3.27, [f"Fase 0 (6 bulan, US${A['f0_biaya_lo']}–{A['f0_biaya_hi']} ribu)", "faktur p₀, tonase, assay, uji pemisah,",
                "uji distilasi, kuotasi dua status produk"], "#f1f1f1"),
        (2.62, ["G0s. Status dan pasar", "standar produk diterima KLH? pembeli", "berizin menyatakan minat tertulis?"], "#ffffff"),
        (1.97, ["G0. NPV L1 ≥ 0, atau paket L1+L2 ≥ 0", "semua data Fase 0 dimasukkan sekaligus"], "#ffffff"),
        (1.34, ["G1. NPV L2 ≥ NPV L1", f"selisih payable ≥{A['selisih']} poin; jaminan", "tekanan, suhu, dan luas tungku"], "#ffffff"),
        (0.68, ["G2. Assay umpan", f"Sb ≤{A['sb_maks']}, As ≤{A['as_maks']}, Ag ≤{A['ag_maks']}: VD2",
                f"Ag ≥{A['ag']}: S3"], "#ffffff")]
    tepi = [_kotak(ax, xc, y, wc, b, fc, ukuran=6.2) for y, b, fc in gerbang]
    for (_, _, bawah, _), (_, _, _, atas), t in zip(tepi, tepi[1:], (None, "ya", "ya", "ya: bangun S2")):
        _panah(ax, (xc, bawah), (xc, atas))
        if t:
            ax.text(xc + 0.05, (bawah + atas) / 2, t, fontsize=6, color=TEKS2, va="center")
    hasil = ((2.62, "L0", ["L0", "jual solder kasar"]), (1.97, "L0", ["L0", "ulang kuotasi"]),
             (1.34, "L1", ["L1", "kettle + pemisah"]), (0.68, "L2", ["L2", "crude tin"]))
    for y, lv, b in hasil:
        _kotak(ax, xo, y, wo, b, W[lv], "white" if lv in PUTIH else TEKS, W[lv], ukuran=6.2)
        _panah(ax, (xc + wc / 2, y), (xo - wo / 2, y))
    ax.text(xc + wc / 2 + 0.02, 2.62 + 0.05, "tidak", fontsize=5.6, color=TEKS2, va="bottom")
    ax.text(0.03, 0.12, "Setiap gerbang = satu uji gabungan dengan semua data; angka pada 7,5 t", fontsize=6, color=TEKS2)
    simpan(fig, "pohon_keputusan")


def ketidakpastian():
    """Peluang tiap level menjadi yang terbaik menurut skala (sampel sama dengan Gambar 6.1a Full Paper)."""
    skala = [2, 3, 4.4, 6, 7.5, 10, 15, 20, 30, 50]
    urut = ("L0", "L1", "L2", "L3v", "L3")
    hasil = [m.monte_carlo(s, n=10000 if s == 7.5 else 2000, tetap={"p0": P["p0"]})[1] for s in skala]
    ys = [[b[lv] * 100 for b in hasil] for lv in urut]
    fig, ax = plt.subplots(figsize=(LEBAR, 2.0), layout="constrained")
    ax.stackplot(skala, ys, colors=[W[lv] for lv in urut], edgecolor="white", lw=0.8)
    for lv, (x, y) in {"L0": (2.75, 45), "L1": (6.2, 74), "L2": (14, 33), "L3": (34, 75)}.items():
        ax.text(x, y, lv, ha="center", va="center", fontsize=7, weight="bold", color="white" if lv in PUTIH else TEKS)
    ax.annotate("L3v", (25, sum(v[7] for v in ys[:3]) + 3), (14, 94), fontsize=6.5, weight="bold", color="white",
                arrowprops=dict(arrowstyle="-", color="white", lw=0.7))
    for s in (4.4, 7.5):
        ax.axvline(s, color=TEKS, lw=0.7, ls=(0, (3, 2)))
    ax.set_xscale("log")
    ax.set_xticks([2, 4.4, 7.5, 15, 30, 50], ["2", "4,4", "7,5", "15", "30", "50"])
    ax.minorticks_off()
    ax.set(xlim=(2, 50), ylim=(0, 100), xlabel="Skala (t solder kasar/bulan)", ylabel="Peluang terbaik (%)")
    simpan(fig, "ketidakpastian")


SEMUA = (diagram_alir, kurva_kemurnian, peta_keputusan, ketidakpastian, pohon_keputusan)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    assert A["npv_l2"] == m.n(m.tea(P, "L2", 7.5)["npv"] / 1e6, 2), "angka_fp.json lebih tua dari model"
    for f in SEMUA:
        f()
    print("OK:", *sorted(x.name for x in OUT.glob("ea_*.png")))
