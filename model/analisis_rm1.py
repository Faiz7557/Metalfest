"""Analisis RM1: mengapa flux tidak memisahkan Sn/Pb, dan apa yang diungkap data V1 -> Y2.

Jalankan: python model/analisis_rm1.py  ->  model/output_rm1.md
Hanya stdlib. Data termokimia 298 K (dH kJ/mol, S J/mol.K): dH PbO, Cu2O, Al2O3 dari NIST-JANAF; SnO2, SnO, ZnO dari
CODATA 1984 (audit/putaran3/riset_spesifikasi_zn_sulfur.md §6); S dari tabel NBS/CRC. Garis Ellingham dihitung
dH - T.dS tanpa koreksi Cp dan peleburan (galat beberapa kJ/mol O2, tidak mengubah urutan).
"""
import math
from pathlib import Path

R = 8.314
# (dH_f, S) pada 298 K
S_EL = {"Pb": 64.8, "Sn": 51.2, "Zn": 41.6, "Cu": 33.15, "Al": 28.3, "O2": 205.15}
OKSIDA = {  # nama: (logam, mol logam per mol O2, mol oksida per mol O2, dH_f oksida, S oksida)
    "2PbO": ("Pb", 2, 2, -219.409, 66.5),      # dH NIST-JANAF
    "SnO2": ("Sn", 1, 1, -577.6, 49.04),
    "2SnO": ("Sn", 2, 2, -280.7, 57.17),
    "2ZnO": ("Zn", 2, 2, -350.5, 43.65),
    "2Cu2O": ("Cu", 4, 2, -170.707, 93.14),    # dH NIST-JANAF
    "2/3Al2O3": ("Al", 4 / 3, 2 / 3, -1675.7, 50.92),
}


def dg_o2(nama, T):
    """dG reaksi pembentukan oksida per mol O2 (kJ) pada T (K)."""
    m, nm, no, dh, s = OKSIDA[nama]
    ds = no * s - nm * S_EL[m] - S_EL["O2"]
    return no * dh - T * ds / 1000


def tukar_sn_pbo(T):
    """Sn + 2PbO -> SnO2 + 2Pb: (dG kJ, K)."""
    dg = dg_o2("SnO2", T) - dg_o2("2PbO", T)
    return dg, math.exp(-dg * 1000 / (R * T))


# Brief Tabel 2.1 (ternormalisasi, %) dan perubahan terukur akibat flux (Gambar 1b brief)
V1 = {"Sn": 36.17, "Pb": 45.87, "Al": 11.03, "Cu": 4.62, "lain": 2.31}
Y2 = {"Sn": 39.58, "Pb": 35.91, "Al": 15.07, "Cu": 5.62, "lain": 3.83}
Y2F = {"Sn": 43.39, "Pb": 40.05, "Al": 9.86, "Cu": 4.57, "lain": 2.14}
TERUKUR = {"Sn": 0.261, "Pb": 0.283, "Al": -0.247, "Zn": -0.528}
SN_UMPAN_KG = 3253        # Sn umpan model pada 7,5 t solder/bulan (output_case02.md §2)
HARGA_SN = 40825          # US$/t, brief


# Sn/Pb PCB TV utuh: CRT 1980-2005, 10 sampel komposit (Adie dkk. 2017); residu shredder TV LCD (JSDEWES pid7.0312)
BOARD = {"PCB TV CRT 1980–2005": 4.21 / 3.15, "Residu shredder TV LCD": 10.87 / 14.24}


def faktor_total(e):
    """Rasio total logam terukur (dengan/tanpa flux) = perubahan terukur / perubahan ternormalisasi."""
    return (1 + TERUKUR[e]) / (Y2F[e] / Y2[e])


def porsi_zn(r_lain):
    """Porsi Zn di 'lain' (tanpa flux, dengan flux) bila unsur lain berubah dengan rasio ternormalisasi r_lain."""
    f = faktor_total("Sn")
    r_zn, r_tot = (1 + TERUKUR["Zn"]) / f, Y2F["lain"] / Y2["lain"]
    z = (r_lain - r_tot) / (r_lain - r_zn)
    return z, z * r_zn / r_tot


def ang(x, fmt):
    """Format angka gaya Indonesia (titik ribuan, koma desimal)."""
    return format(x, fmt).replace(",", "_").replace(".", ",").replace("_", ".")


def rasio(d):
    return d["Sn"] / d["Pb"]


def hilang_sn(r_awal, r_akhir):
    """Fraksi Sn hilang bila Pb pulih penuh dan rasio Sn/Pb turun dari r_awal ke r_akhir."""
    return 1 - r_akhir / r_awal


JANAF_DGF = {"2PbO": -189.283, "2/3Al2O3": -1582.275, "2Cu2O": -147.886}   # dfG 298 K per mol oksida (kJ)


def cek():
    for k, g in JANAF_DGF.items():          # dH + S tabel mereproduksi dfG NIST-JANAF
        assert abs(dg_o2(k, 298.15) / OKSIDA[k][2] - g) < 0.5, (k, dg_o2(k, 298.15) / OKSIDA[k][2])
    for e in ("Sn", "Pb", "Al"):
        assert abs(faktor_total(e) - 1.150) < 0.006, (e, faktor_total(e))
    urut = sorted(OKSIDA, key=lambda k: dg_o2(k, 623))
    assert urut[0] == "2/3Al2O3" and urut[1] == "2ZnO" and urut.index("SnO2") < urut.index("2PbO") < urut.index("2Cu2O")
    assert tukar_sn_pbo(623)[1] > 1e10
    z_lo, z_hi = porsi_zn(0.65)[1], porsi_zn(1 / faktor_total("Sn"))[1]
    assert min(BOARD.values()) < rasio(V1) < rasio(Y2F) < max(BOARD.values())
    assert 0.25 < z_lo < z_hi < 0.55, (z_lo, z_hi)


def laporan():
    L = ["# Output analisis RM1: flux, oksidasi selektif, dan data V1 ke Y2",
         "", "> Dihasilkan `model/analisis_rm1.py`. Data termokimia 298 K (NIST-JANAF dan CODATA; ΔfG° PbO, Al₂O₃, Cu₂O "
         "cocok dengan JANAF dalam 0,5 kJ/mol), garis Ellingham dH − T·dS.", ""]
    L += ["## 1. Garis Ellingham (kJ per mol O₂)", "",
          "| Oksida | 25 °C | 250 °C | 350 °C | 450 °C |", "|---|---|---|---|---|"]
    for k in sorted(OKSIDA, key=lambda k: dg_o2(k, 623)):
        L.append(f"| {k} | " + " | ".join(ang(dg_o2(k, T), ".0f") for T in (298.15, 523.15, 623.15, 723.15)) + " |")
    dg, K = tukar_sn_pbo(623.15)
    L += ["", f"Urutan oksidasi (paling mudah dahulu): Al > Zn > Sn > Pb > Cu. Reaksi tukar Sn + 2PbO → SnO₂ + 2Pb "
          f"pada 350 °C: ΔG = {ang(dg, '.0f')} kJ, K = {ang(K, '.1e')}. Dengan a_Pb ≈ 0,5 dan oksida murni, PbO baru stabil bila "
          f"a_Sn < {0.25 / K:.0e}: selama masih ada Sn di lelehan, PbO yang terbentuk direduksi kembali oleh Sn. "
          "Oksida yang terbentuk di permukaan lelehan Sn-Pb pada kesetimbangan adalah oksida Sn. Zn dan Al teroksidasi "
          "lebih dahulu daripada Sn, sehingga keduanya dapat dibuang lewat drossing oksidatif.", ""]
    L += ["## 2. Basis massa: total logam terukur naik 15% dengan flux", "",
          "| Unsur | Perubahan terukur (brief) | Perubahan ternormalisasi | Rasio total logam terukur |",
          "|---|---|---|---|"]
    for e in ("Sn", "Pb", "Al"):
        L.append(f"| {e} | {ang(TERUKUR[e], '+.1%')} | {ang(Y2F[e] / Y2[e] - 1, '+.1%')} | {ang(faktor_total(e), '.3f')} |")
    L += ["", "Tiga unsur memberi rasio yang sama (1,15): per massa sampel, logam terukur naik 15% dengan flux. Sampel "
          "memuat bahan non-logam (oksida, residu flux, organik) yang besarnya tidak diberikan brief; komposisi "
          "ternormalisasi menyembunyikannya. Neraca massa perlu parameter fraksi non-logam (S-02).", ""]
    L += ["## 3. Inferensi kadar Zn di umpan", "",
          "Brief hanya memberi Zn+Ca+Ni+Fe gabungan (2,14% dengan flux) dan perubahan Zn terukur −52,8%. Bila unsur "
          "lain di kelompok itu berubah dengan rasio ternormalisasi r:", "",
          "| r unsur lain | Porsi Zn tanpa flux | Porsi Zn dengan flux | Zn di solder (dengan flux) |", "|---|---|---|---|"]
    for r in (0.65, 0.75, 1 / faktor_total("Sn")):
        z0, z1 = porsi_zn(r)
        L.append(f"| {ang(r, '.2f')} | {ang(z0, '.0%')} | {ang(z1, '.0%')} | {ang(z1 * Y2F['lain'], '.2f')}% |")
    L += ["", "r = 0,87 berarti unsur lain tidak berubah terhadap massa sampel (hanya pengenceran). Zn di umpan "
          "sekitar 0,6–1,1%: larut dalam Sn (eutektik Sn-Zn ~9% Zn), jadi tidak ikut dross padat S1.", ""]
    L += ["## 4. Rasio Sn/Pb: tungku pembongkar mengubah rasio jauh lebih besar daripada flux", "",
          "| Sampel | Sn/Pb |", "|---|---|", f"| V1 (PR-04, kondisi dasar) | {ang(rasio(V1), '.2f')} |",
          f"| Y2 tanpa flux | {ang(rasio(Y2), '.2f')} |", f"| Y2 dengan flux | {ang(rasio(Y2F), '.2f')} |",
          *[f"| {k} | {ang(v, '.2f')} |" for k, v in BOARD.items()],
          "| Solder Sn63Pb37 / Sn60Pb40 | 1,70 / 1,50 |", ""]
    L += ["Hipotesis oksidasi selektif: bila Pb pulih penuh dan perubahan rasio berasal dari Sn yang masuk dross "
          "tungku pembongkar. Baris pertama adalah besar efek kondisi tungku (Sn yang lebih sedikit terkutip bila "
          "REMIND beroperasi pada kondisi V1 dibanding Y2). Tiga baris berikutnya adalah Sn yang hilang di hulu pada "
          "operasi sekarang menurut tiga anggapan rasio asal.", "",
          "| Skenario | Sn hilang | Sn (kg/bulan, 7,5 t) | Nilai Sn terkandung (US$ juta/th) |",
          "|---|---|---|---|"]
    h = hilang_sn(rasio(Y2), rasio(V1))
    baris = [("Kondisi V1 terhadap Y2 (efek kondisi tungku)", h, SN_UMPAN_KG * h)]
    for nama, r0 in (("Y2 flux terhadap solder asal Sn60Pb40", 1.5), ("Y2 flux terhadap solder asal Sn63Pb37", 63 / 37),
                     ("Y2 flux terhadap PCB TV CRT utuh", BOARD["PCB TV CRT 1980–2005"])):
        h = hilang_sn(r0, rasio(Y2F))
        baris.append((nama, h, SN_UMPAN_KG * h / (1 - h)))
    for nama, h, kg in baris:
        L.append(f"| {nama} | {ang(h, '.0%')} | {ang(kg, ',.0f')} | {ang(kg * 12 / 1000 * HARGA_SN / 1e6, '.2f')} |")
    L += ["", "Hipotesis ini belum terbukti dan bukan satu-satunya penjelasan. Tiga bukti tandingan: (1) PCB TV utuh sendiri "
          "memiliki Sn/Pb 1,34 (CRT) dan 0,76 (LCD), sehingga V1 dan Y2 berada di dalam rentang variasi jenis board; "
          "(2) Zn lebih mudah teroksidasi daripada Sn tetapi masih tersisa ~0,6–1,1% di solder; (3) kehilangan 28–36% "
          "berarti 1,6–2,4 t SnO₂/bulan, aliran yang seharusnya terlihat di lantai pabrik. Angka terhadap Sn63Pb37 karena "
          "itu batas atas. Yang membedakan adalah assay Sn dan Pb di dross tungku pembongkar dan keterangan beda kondisi "
          "V1/Y2 dari REMIND.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    cek()
    out = Path(__file__).with_name("output_rm1.md")
    out.write_text(laporan(), encoding="utf-8")
    print("OK: self-check lolos, hasil ditulis ke", out)
