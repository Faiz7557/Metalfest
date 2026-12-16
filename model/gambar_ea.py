"""Gambar kolom Extended Abstract (lebar 7,6 cm), gaya dan angka sama dengan gambar Full Paper.

Jalankan: python model/gambar_ea.py -> EA/lampiran/gambar/ea_*.png. Dipanggil paper/script/build.py.
Gambar disisipkan 1:1 di kolom, jadi ukuran huruf di sini sama dengan ukuran cetak.
"""
import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import FancyBboxPatch

import analisis_rm1 as rm1
import mivm_pbsn as mv
from gambar_fp import A, ABU, HARGA_TAHUNAN, JS, OK, P, PUTIH, TEKS, TEKS2, GRID, W, ang, m

OUT = Path(__file__).resolve().parent.parent / "EA" / "lampiran" / "gambar"
LEBAR = 7.6 / 2.54
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
                     "axes.labelsize": 7})


def simpan(fig, nama):
    fig.savefig(OUT / f"ea_{nama}.png", dpi=300)
    plt.close(fig)


def _kanvas(tinggi, cetak=None):
    """Kanvas diagram dalam inci; cetak < tinggi memampatkan arah vertikal (ukuran huruf tetap)."""
    fig = plt.figure(figsize=(LEBAR, cetak or tinggi))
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
    fig, ax = _kanvas(4.0, 3.15)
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
    fig, ax = plt.subplots(figsize=(LEBAR, 2.85), layout="constrained")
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
    ax.text(5.65, 4.35, "○ = NPV tertinggi", fontsize=6, color=TEKS2, va="top", ha="right")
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
    fig, ax = plt.subplots(figsize=(LEBAR, 1.8), layout="constrained")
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
    fig, ax = _kanvas(3.55, 3.1)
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


def _f(k):
    """Angka angka_fp.json ("1.143", "−0,19") -> float."""
    return float(A[k].replace(".", "").replace(",", ".").replace("−", "-"))


def _judul(ax, t):
    ax.set_title(t, loc="left", fontsize=7, weight="bold", pad=3)


def masalah():
    """(a) Rasio Sn/Pb sampel brief terhadap PCB TV dan solder standar; (b) Ellingham: SnO2 lebih stabil dari PbO."""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(LEBAR, 2.25), layout="constrained", height_ratios=[0.8, 1.3])
    lcd, crt = rm1.BOARD["Residu shredder TV LCD"], rm1.BOARD["PCB TV CRT 1980–2005"]
    a1.axvspan(lcd, crt, ymin=0.38, ymax=0.62, color="#dbe9fb", lw=0)
    a1.axhline(0, color="#9a9a9a", lw=0.6)
    titik = [(lcd, "TV LCD\n0,76", -1, "#8a8a8a"), (rm1.rasio(rm1.V1), "V1\n0,79", 1, W["L3"]),
             (rm1.rasio(rm1.Y2F), "Y2+fluks\n1,08", 1, W["L3"]), (rm1.rasio(rm1.Y2), "Y2\n1,10", -1, W["L3"]),
             (crt, "TV CRT\n1,34", -1, "#8a8a8a"), (1.5, "Sn60Pb40\n1,50", 1, "#8a8a8a"),
             (63 / 37, "Sn63Pb37\n1,70", -1, "#8a8a8a")]
    for x, lab, d, c in titik:
        a1.plot(x, 0, "o", ms=5.5, color=c, mec="white", mew=0.8, zorder=3)
        a1.text(x, 0.4 * d, lab, ha="center", va="bottom" if d > 0 else "top", fontsize=6, linespacing=1.05)
    a1.set(xlim=(0.68, 1.78), ylim=(-1.6, 1.6), yticks=[], xlabel="Rasio massa Sn/Pb (biru muda: rentang PCB TV utuh)")
    a1.xaxis.set_major_formatter(lambda v, _: ang(v, ".1f"))
    a1.spines["left"].set_visible(False)
    _judul(a1, "(a) Sampel brief berada di rentang PCB TV")
    T = [25, 450]
    warna = {"SnO2": W["L2"], "2PbO": TEKS}
    lab = {"2PbO": "2PbO", "SnO2": "SnO₂", "2ZnO": "2ZnO", "2Cu2O": "2Cu₂O", "2/3Al2O3": "⅔Al₂O₃"}
    for k in rm1.OKSIDA:
        if k == "2SnO":
            continue
        y = [rm1.dg_o2(k, t + 273.15) for t in T]
        a2.plot(T, y, color=warna.get(k, "#9a9a9a"), lw=1.6 if k in warna else 0.9)
        a2.text(458, y[1], lab[k], va="center", fontsize=6, weight="bold" if k in warna else "normal")
    a, b = rm1.dg_o2("SnO2", 623.15), rm1.dg_o2("2PbO", 623.15)
    a2.annotate("", (330, a), (330, b), arrowprops=dict(arrowstyle="<->", color=TEKS, lw=0.7, shrinkA=0, shrinkB=0))
    a2.text(338, (a + b) / 2, f"{ang(b - a)} kJ", ha="left", va="center", fontsize=6)
    a2.text(45, -790, "Sn + 2PbO → SnO₂ + 2Pb:\noksigen pindah ke Sn, jadi oksidasi\nmengikis Sn lebih dulu daripada Pb",
            fontsize=6, va="center", linespacing=1.1)
    a2.set(xlim=(25, 520), xlabel="Suhu (°C)", ylabel="ΔG° (kJ/mol O₂)")
    a2.set_xticks([25, 100, 200, 300, 400])
    a2.yaxis.set_major_formatter(lambda v, _: ang(v))
    a2.grid(axis="y", color=GRID, lw=0.5)
    _judul(a2, "(b) Oksidasi selektif membuang Sn, bukan Pb")
    simpan(fig, "masalah")


def jendela_operasi():
    """(a) Cu terlarut di lelehan S1 dari CALPHAD; (b) Pb residu kesetimbangan S2 dari MIVM per tekanan."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(LEBAR, 1.7), layout="constrained", width_ratios=[1, 1.3])
    M = {"X_CU": 63.546, "X_PB": 207.2, "X_SN": 118.71}
    cu = {}
    with open(Path(__file__).with_name("calphad") / "s1_drossing_hasil.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["run"] == "refined" and r["phase"] == "LIQUID":
                massa = {k: float(r[k]) * v for k, v in M.items()}
                cu[float(r["temperature_k"]) - 273.15] = massa["X_CU"] / sum(massa.values()) * 100
    t = sorted(k for k in cu if 249 < k < 401)
    a1.plot(t, [cu[k] for k in t], "-o", color=W["L2"], lw=1.3, ms=3, mec="white", mew=0.5)
    a1.plot(250, cu[t[0]], "o", ms=7, mfc="none", mec=TEKS, mew=0.9)
    a1.annotate(f"desain\n250 °C: {ang(cu[t[0]], '.2f')}%", (250, cu[t[0]]), (262, 1.05), fontsize=6,
                arrowprops=dict(arrowstyle="-", color=TEKS2, lw=0.6))
    a1.set(xlabel="Suhu drossing (°C)", ylabel="Cu di lelehan (% berat)", ylim=(0, 1.65))
    a1.yaxis.set_major_formatter(lambda v, _: ang(v, ".1f"))
    a1.grid(axis="y", color=GRID, lw=0.5)
    _judul(a1, "(a) S1, CALPHAD")
    suhu = [880 + 5 * i for i in range(65)]
    for p, c in ((1.2, W["L2"]), (2, "#4a5d73"), (5, "#7d8a99"), (10, "#b3bcc6")):
        y = [mv.w_residu(s + 273.15, p) * 100 for s in suhu]
        a2.plot(suhu, y, color=c, lw=1.3 if p == 1.2 else 0.9)
        a2.text(1203, y[-1], f"{ang(p, 'g')} Pa", va="center", fontsize=6, color=TEKS if p == 1.2 else TEKS2)
    for v, t_ in ((1.0, "crude tin 1%"), (0.05, "LME 0,05%")):
        a2.axhline(v, color=TEKS2, lw=0.6, ls=(0, (3, 2)))
        a2.text(1248 if v > 0.5 else 885, v * 1.12, t_, fontsize=5.8, color=TEKS2, va="bottom",
                ha="right" if v > 0.5 else "left")
    a2.plot(982, 1.0, "D", ms=4.5, color=TEKS, zorder=3)
    a2.text(890, 0.5, "desain\n982 °C", fontsize=6, va="center")
    a2.set_yscale("log")
    a2.set(xlim=(880, 1250), ylim=(0.02, 30), xlabel="Suhu S2 (°C)", ylabel="Pb residu (% berat)")
    a2.yaxis.set_major_formatter(lambda v, _: ang(v, "g"))
    a2.set_xticks([900, 1000, 1100, 1200], ["900", "1.000", "1.100", "1.200"])
    _judul(a2, "(b) S2, MIVM")
    simpan(fig, "jendela_operasi")


SINGKAT = {"Payable solder kasar saat ini p0": "p₀ 40–70%", "Pengali CAPEX": "CAPEX ×0,5–2",
           "Harga FOB tungku S2 (pengali)": "harga tungku ×1–4", "Pemulihan pemisah dross": "pemulihan 40–90%",
           "Kredit Sn dross Cu_{6}Sn_{5} (fraksi LME)": "kredit dross 0–40%",
           "Geser payable produk (fraksi LME)": "payable −5/+3 poin", "WACC": "diskonto 10–20%",
           "Harga Sn (US$/t)": "harga Sn 36–49 rb"}


def kepekaan():
    """(a) Tornado NPV L2 pada 7,5 t; (b) harga Sn tahunan terhadap harga impas."""
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(LEBAR, 2.6), layout="constrained", height_ratios=[1.3, 1])
    rows = [r for r in JS["tabel"]["tornado"][1] if r[0] in SINGKAT][::-1]
    num = lambda s: float(s.replace(".", "").replace(",", ".").replace("−", "-"))
    base = _f("npv_l2")
    for i, r in enumerate(rows):
        lo, hi = num(r[3]), num(r[4])
        a1.barh(i, max(lo, hi) - min(lo, hi), left=min(lo, hi), height=0.62, color=W["L2"])
        a1.text(min(lo, hi) - 0.03, i, ang(min(lo, hi), ".2f"), ha="right", va="center", fontsize=5.8)
        a1.text(max(lo, hi) + 0.03, i, ang(max(lo, hi), ".2f"), ha="left", va="center", fontsize=5.8)
    a1.axvline(base, color=TEKS, lw=0.8)
    a1.axvline(0, color="#9a9a9a", lw=0.6, ls=(0, (3, 2)))
    a1.text(base + 0.03, len(rows) - 0.35, f"kasus dasar {ang(base, '.2f')}", fontsize=6, va="bottom")
    a1.set_yticks(range(len(rows)), [SINGKAT[r[0]] for r in rows], fontsize=6)
    a1.tick_params(axis="y", length=0)
    a1.set(xlim=(-1.05, 1.5), ylim=(-0.6, len(rows) + 0.4), xlabel="NPV L2 pada 7,5 t (US$ juta)")
    a1.xaxis.set_major_formatter(lambda v, _: ang(v, "g"))
    _judul(a1, "(a) Tornado NPV L2 pada 7,5 t")
    x, y = list(HARGA_TAHUNAN), [v / 1e3 for v in HARGA_TAHUNAN.values()]
    a2.bar(x, y, width=0.62, color=[ABU] * (len(x) - 1) + ["#8a8a8a"], lw=0)
    garis = [(_f("h_l1"), "L1 = 0", W["L1"]), (_f("h_l2"), "L2 = 0", W["L2"]), (_f("h_l2l1"), "L2 = L1", W["L3"])]
    for h, lab, c in garis:
        a2.plot([2015.5, 2026.5], [h] * 2, color=c, lw=1.4)
        a2.text(2026.7, h, f"{lab}: {ang(h, '.1f')}", va="center", fontsize=6)
    a2.set_xticks([2016, 2018, 2020, 2022, 2024, 2026], ["2016", "2018", "2020", "2022", "2024", "2026*"])
    a2.set(xlim=(2015.4, 2030.2), ylim=(0, 55), ylabel="Harga Sn (ribu US$/t)")
    a2.grid(axis="y", color=GRID, lw=0.5)
    a2.set_axisbelow(True)
    _judul(a2, "(b) Harga Sn tahunan vs harga impas")
    a2.text(2015.6, 52, "*Jan–Okt", fontsize=5.8, color=TEKS2, va="top")
    simpan(fig, "kepekaan")


def peta_jalan():
    """Gantt bergerbang jalur AMDAL dengan CAPEX kumulatif (data sama dengan Gambar 7.1 Full Paper)."""
    cx = {lv: m.capex_level(P, lv, 7.5) for lv in ("L1", "L2")}
    baris = [("Fase 0 (data)", 0, 6, None, "#8a8a8a", ""), ("AMDAL + izin", 6, 18, None, ABU, ""),
             ("L1 kettle", 18, 21, 48, W["L1"], f"US${ang(cx['L1'] / 1e3)} rb"),
             ("L2 tungku S2", 26, 34, 48, W["L2"], f"Σ US${ang(cx['L2'] / 1e3)} rb"),
             ("VD2 (bila lolos)", 42, 45, 48, W["L3v"], "")]
    fig, ax = plt.subplots(figsize=(LEBAR, 1.45), layout="constrained")
    for i, (lab, a, b, op, c, t) in enumerate(baris):
        y = len(baris) - 1 - i
        ax.barh(y, b - a, left=a, height=0.5, color=c)
        if op:
            slo = 2 if lab.startswith(("L1", "L2")) else 0
            if slo:
                ax.barh(y, slo, left=b, height=0.5, color="white", edgecolor=c, hatch="////", lw=0.6)
            ax.barh(y, op - b - slo, left=b + slo, height=0.18, color=c, alpha=0.55)
        if t:
            kiri = lab.startswith("L2")
            ax.text(a - 0.5 if kiri else b + 2.6, y + (0 if kiri else 0.33), t, fontsize=6, va="center",
                    ha="right" if kiri else "left", bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))
    for x, g in ((6, "G0a"), (18, "G0"), (26, "G1"), (42, "G2")):
        ax.plot([x, x], [-0.5, len(baris) - 0.45], color=TEKS, lw=0.6, ls=(0, (3, 2)), zorder=0)
        ax.text(x, len(baris) - 0.42, g, ha="center", va="bottom", fontsize=6.2, weight="bold")
    ax.set_yticks(range(len(baris)), [r[0] for r in reversed(baris)], fontsize=6.2)
    ax.tick_params(axis="y", length=0)
    ax.set(xlim=(0, 48), ylim=(-0.5, len(baris) + 0.05), xlabel="Bulan sejak Fase 0 (arsir: SLO; batang tipis: operasi)")
    ax.set_xticks([0, 6, 18, 26, 36, 42, 48])
    ax.spines["left"].set_visible(False)
    simpan(fig, "peta_jalan")


def aliran_energi():
    """(a) Tujuan Sn dan Pb umpan pada rute L2 (alluvial); (b) listrik dan CO2 per t Sn jual per level."""
    nb = m.neraca(P, 7.5)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(LEBAR, 2.6), layout="constrained", height_ratios=[1.6, 1])
    tujuan = [("crude_S2", "crude tin", W["L2"]), ("dross_S1", "dross S1", "#9aa7b5"), ("skim_S0", "skim S0", "#cfd6de"),
              ("kondensat_S2", "kondensat Pb", "#1f2f44")]
    logam = [("sn", "Sn"), ("pb", "Pb")]
    total = sum(nb["umpan"][e] for e, _ in logam)
    jarak = 0.04 * total
    # simpul kiri (logam) dan kanan (tujuan), dari atas ke bawah
    yk, kiri = total + jarak, {}
    for e, _ in logam:
        kiri[e] = yk
        yk -= nb["umpan"][e] + jarak
    yk, kanan = total + jarak, {}
    for k, _, _ in tujuan:
        kanan[k] = yk
        yk -= sum(nb[k][e] for e, _ in logam) + jarak * 0.6
    s = [i / 40 for i in range(41)]
    h = [3 * t * t - 2 * t ** 3 for t in s]
    pos_k, pos_t = dict(kiri), dict(kanan)
    for e, nama in logam:
        for k, _, c in tujuan:
            v = nb[k][e]
            y0, y1 = pos_k[e], pos_t[k]
            a1.fill_between([0.06 + 0.88 * t for t in s], [y0 - v + (y1 - y0) * u for u in h],
                            [y0 + (y1 - y0) * u for u in h], color=c, alpha=0.55, lw=0)
            pos_k[e] -= v
            pos_t[k] -= v
    for e, nama in logam:
        v = nb["umpan"][e]
        a1.add_patch(plt.Rectangle((0, kiri[e] - v), 0.06, v, color=TEKS))
        a1.text(-0.02, kiri[e] - v / 2, f"{nama}\n{ang(v)} kg", ha="right", va="center", fontsize=6.2)
    y_lab = None
    for k, lab, c in tujuan:
        v = sum(nb[k][e] for e, _ in logam)
        a1.add_patch(plt.Rectangle((0.94, kanan[k] - v), 0.06, v, color=c))
        sn = nb[k]["sn"] / nb["umpan"]["sn"] * 100
        pb = nb[k]["pb"] / nb["umpan"]["pb"] * 100
        y = kanan[k] - v / 2 if y_lab is None else min(kanan[k] - v / 2, y_lab - 0.24 * total)   # jarak 2 baris
        if abs(y - (kanan[k] - v / 2)) > 1:
            a1.plot([1.0, 1.03], [kanan[k] - v / 2, y], color=TEKS2, lw=0.5)
        a1.text(1.04, y, f"{lab} {ang(v)} kg\nSn {ang(sn, '.0f')}%, Pb {ang(pb, '.0f')}% umpan", va="center", fontsize=6,
                linespacing=1.05)
        y_lab = y
    a1.set(xlim=(-0.42, 1.75), ylim=(yk + jarak * 0.6 - total * 0.02, total + jarak * 1.2))
    a1.axis("off")
    _judul(a1, "(a) Ke mana Sn dan Pb umpan pergi (L2, kg/bulan)")
    rows = JS["tabel"]["emisi"][1]
    num = lambda s: float(s.replace(".", "").replace(",", ".").replace("%", ""))
    for i, r in enumerate(rows):
        a2.bar(i, num(r[3]), width=0.58, color=W[r[0]])
        a2.text(i, num(r[3]) + 80, f"{r[4]} t CO₂", ha="center", va="bottom", fontsize=6)
    a2.set_xticks(range(len(rows)), [f"{r[0]}\n{r[5]}" for r in rows], fontsize=6)
    a2.set(ylim=(0, 4100), ylabel="kWh per t Sn jual")
    a2.yaxis.set_major_formatter(lambda v, _: ang(v))
    a2.grid(axis="y", color=GRID, lw=0.5)
    a2.set_axisbelow(True)
    _judul(a2, "(b) Listrik per t Sn jual (%: Sn+Pb terjual)")
    simpan(fig, "aliran_energi")


def ketidakpastian():
    """(a) Peluang tiap level terbaik menurut skala (sampel sama dengan Gambar 6.1a Full Paper); (b) nilai data."""
    skala = [2, 3, 4.4, 6, 7.5, 10, 15, 20, 30, 50]
    urut = ("L0", "L1", "L2", "L3v", "L3")
    hasil = [m.monte_carlo(s, n=10000 if s == 7.5 else 2000, tetap={"p0": P["p0"]})[1] for s in skala]
    ys = [[b[lv] * 100 for b in hasil] for lv in urut]
    fig, (ax, a2) = plt.subplots(2, 1, figsize=(LEBAR, 2.3), layout="constrained", height_ratios=[1.3, 1])
    ax.stackplot(skala, ys, colors=[W[lv] for lv in urut], edgecolor="white", lw=0.8)
    rows = [(r[0].replace("*", ""), float(r[1].replace(",", "."))) for r in JS["tabel"]["evppi"][1]]
    rows = sorted([r for r in rows if r[1] >= 1] + [("Bayaran sekarang, p₀", _f("evppi_p0"))], key=lambda r: r[1])
    rows = [("Biaya Fase 0 (maks.)", _f("f0_biaya_hi"), "#8a8a8a")] + [(k, v, W["L2"]) for k, v in rows] + \
           [("Nilai seluruh Fase 0", _f("f0_nilai"), W["L3"])]
    for i, (k, v, c) in enumerate(rows):
        a2.barh(i, v, height=0.6, color=c)
        a2.text(v + 1.5, i, ang(v), va="center", fontsize=6)
    a2.set_yticks(range(len(rows)), [k for k, _, _ in rows], fontsize=6)
    a2.tick_params(axis="y", length=0)
    a2.set(xlim=(0, _f("f0_nilai") * 1.15), xlabel="ribu US$ pada 7,5 t (EVPPI per data)")
    _judul(a2, "(b) Nilai data dan biaya Fase 0")
    for lv, (x, y) in {"L0": (2.75, 45), "L1": (6.2, 74), "L2": (14, 33), "L3": (34, 75)}.items():
        ax.text(x, y, lv, ha="center", va="center", fontsize=7, weight="bold", color="white" if lv in PUTIH else TEKS)
    ax.text(36, sum(v[8] for v in ys[:3]) + 6, "L3v", fontsize=6, weight="bold", color="white", ha="center",
            va="center")
    for s in (4.4, 7.5):
        ax.axvline(s, color=TEKS, lw=0.7, ls=(0, (3, 2)))
    ax.set_xscale("log")
    ax.set_xticks([2, 4.4, 7.5, 15, 30, 50], ["2", "4,4", "7,5", "15", "30", "50"])
    ax.minorticks_off()
    ax.set(xlim=(2, 50), ylim=(0, 100), xlabel="Skala (t solder kasar/bulan)", ylabel="Peluang terbaik (%)")
    _judul(ax, "(a) Level terbaik, Monte Carlo (p₀ 55%)")
    simpan(fig, "ketidakpastian")


SEMUA = (masalah, diagram_alir, jendela_operasi, kurva_kemurnian, peta_keputusan, kepekaan, ketidakpastian,
         pohon_keputusan, peta_jalan, aliran_energi)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    assert A["npv_l2"] == m.n(m.tea(P, "L2", 7.5)["npv"] / 1e6, 2), "angka_fp.json lebih tua dari model"
    for f in SEMUA:
        f()
    print("OK:", *sorted(x.name for x in OUT.glob("ea_*.png")))
