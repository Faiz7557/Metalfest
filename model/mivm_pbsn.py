"""MIVM (Molecular Interaction Volume Model) untuk lelehan Pb-Sn + kesetimbangan uap-cair distilasi vakum.

Sumber parameter: Gao, Xu, Yang, Kong, Xu, You, "Isobaric (vapour + liquid) equilibria of binary
Pb-Sn and Sb-Sn system at 2 Pa", J. Min. Metall. Sect. B 54(2)B (2018) 243-249, DOI 10.2298/JMMB180322012G:
  - Tabel 5: Pb-Sn pada 1050 K, gamma_inf Pb 2,195, Sn 6,816; B_ij 0,5198, B_ji 1,2204; Z_Pb 9,478, Z_Sn 6,402
  - Tabel 9: lg p_sat(Pa) = A/T + B lg T + C T + D (Dai & Yang 2000)
  - Tabel 3 & 6: data VLE 2 Pa dan koefisien aktivitas untuk validasi
Persamaan MIVM biner: Tao, Thermochim. Acta 363 (2000) 105-113 (i = Pb, j = Sn).

ponytail: volume molar cair diasumsikan tetap (hanya rasio V_Sn/V_Pb yang berpengaruh);
B(T) diekstrapolasi dari 1050 K dengan energi pasangan tetap. Cukup untuk 1.000-1.300 K.
"""
import math

T0 = 1050.0
GAMMA_INF = (2.195, 6.816)           # Tabel 5: gamma_inf Pb dalam Sn, Sn dalam Pb (1050 K)
# B dihitung ulang dari GAMMA_INF dengan Newton (prosedur yang sama dengan paper). B tercetak di Tabel 5
# (0,5198 / 1,2204) tidak mereproduksi gamma_inf dengan V_m di bawah, kemungkinan karena V_m(T) berbeda.
# Nilai di bawah mereproduksi Tabel 6 dalam 0,5% (lihat cek()).
B_IJ, B_JI = 0.4974, 1.1679          # i = Pb, j = Sn
Z_I, Z_J = 9.478, 6.402
V_I, V_J = 19.42, 17.0               # cm3/mol, Pb dan Sn cair (asumsi; hanya rasio yang dipakai)
M_PB, M_SN = 207.2, 118.71
UAP = {"pb": (-10130, -0.985, 0.0, 13.28), "sn": (-15500, 0.0, 0.0, 10.355)}


def p_sat(el, T):
    A, B, C, D = UAP[el]
    return 10 ** (A / T + B * math.log10(T) + C * T + D)


def dh_uap(el, T):
    """Entalpi penguapan (kJ/mol) dari persamaan tekanan uap: dH = R T^2 dln(p)/dT (Clausius-Clapeyron)."""
    A, B, C, _ = UAP[el]
    return 8.314e-3 * (-A * math.log(10) + B * T + C * math.log(10) * T ** 2)


def _B(T):
    """B = exp(-(eps_ij - eps_jj)/kT); energi pasangan dianggap tetap terhadap suhu."""
    return B_IJ ** (T0 / T), B_JI ** (T0 / T)


def gamma(x_pb, T):
    """Koefisien aktivitas (gamma_Pb, gamma_Sn) menurut MIVM biner."""
    xi, xj = x_pb, 1 - x_pb
    bij, bji = _B(T)
    a = xi * V_I + xj * V_J * bji
    b = xj * V_J + xi * V_I * bij
    t = V_J * bji / a - V_I * bij / b
    ln_gi = (math.log(V_I / a) + xj * t
             - xj ** 2 / 2 * (Z_I * bji ** 2 * math.log(bji) / (xi + xj * bji) ** 2
                              + Z_J * bij * math.log(bij) / (xj + xi * bij) ** 2))
    ln_gj = (math.log(V_J / b) - xi * t
             - xi ** 2 / 2 * (Z_J * bij ** 2 * math.log(bij) / (xj + xi * bij) ** 2
                              + Z_I * bji * math.log(bji) / (xi + xj * bji) ** 2))
    return math.exp(ln_gi), math.exp(ln_gj)


def beta_pb(x_pb, T):
    """Koefisien separasi beta_Pb = gamma_Pb p*_Pb / (gamma_Sn p*_Sn). beta >> 1: Pb ke uap, Sn tertahan."""
    gp, gs = gamma(x_pb, T)
    return gp * p_sat("pb", T) / (gs * p_sat("sn", T))


def y_pb(x_pb, T):
    """Fraksi mol Pb di uap pada kesetimbangan."""
    b = beta_pb(x_pb, T)
    return b * x_pb / (b * x_pb + 1 - x_pb)


def t_didih(x_pb, p_pa):
    """Suhu gelembung (K) campuran pada tekanan sistem p_pa."""
    def f(T):
        gp, gs = gamma(x_pb, T)
        return x_pb * gp * p_sat("pb", T) + (1 - x_pb) * gs * p_sat("sn", T) - p_pa
    lo, hi = 600.0, 2500.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def x_dari_w(w_pb):
    return (w_pb / M_PB) / (w_pb / M_PB + (1 - w_pb) / M_SN)


def w_dari_x(x_pb):
    return x_pb * M_PB / (x_pb * M_PB + (1 - x_pb) * M_SN)


def w_residu(T, p_pa):
    """Fraksi massa Pb residu pada kesetimbangan (garis gelembung) di suhu T dan tekanan p_pa.

    0 bila T melebihi titik didih Sn murni pada p_pa (residu ikut menguap).
    """
    def p_gelembung(x):
        gp, gs = gamma(x, T)
        return x * gp * p_sat("pb", T) + (1 - x) * gs * p_sat("sn", T)
    if p_gelembung(1e-12) >= p_pa:
        return 0.0
    lo, hi = 1e-12, 1.0                 # pada T tetap tekanan gelembung naik bila x_Pb naik
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if p_gelembung(mid) < p_pa else (lo, mid)
    return w_dari_x(math.sqrt(lo * hi))


def t_untuk_target(w_pb_target, p_pa):
    """Suhu minimum (K) agar residu turun ke w_pb_target pada tekanan p_pa."""
    return t_didih(x_dari_w(w_pb_target), p_pa)


def rayleigh(w_pb_awal, w_pb_akhir, T, n=4000):
    """Distilasi batch kesetimbangan (Rayleigh) pada suhu T dari w_awal ke w_akhir Pb di residu.

    dn_Sn/dn_Pb = x_Sn / (beta x_Pb). Kembalikan (fraksi Sn tertahan, fraksi massa Sn di kondensat).
    Ini batas termodinamika: tanpa percikan, entrainment, atau kondensasi balik.
    """
    x0, x1 = x_dari_w(w_pb_awal), x_dari_w(w_pb_akhir)
    n_pb, n_sn = x0, 1 - x0
    sn0, pb0 = n_sn, n_pb
    n_pb_akhir = x1 / (1 - x1) * n_sn
    r = math.log(n_pb / n_pb_akhir) / n
    for _ in range(n):
        x = n_pb / (n_pb + n_sn)
        d_pb = n_pb * (1 - math.exp(-r))
        n_sn -= d_pb * (1 - x) / (beta_pb(x, T) * x)
        n_pb -= d_pb
    sn_uap, pb_uap = (sn0 - n_sn) * M_SN, (pb0 - n_pb) * M_PB
    return n_sn / sn0, sn_uap / (sn_uap + pb_uap)


def cek():
    tabel6 = {0.1: (2.080, 1.003), 0.3: (1.810, 1.040), 0.5: (1.514, 1.178), 0.7: (1.234, 1.620), 0.9: (1.034, 3.420)}
    for x, (gp, gs) in tabel6.items():
        a, b = gamma(x, T0)
        assert abs(a / gp - 1) < 0.005 and abs(b / gs - 1) < 0.005, (x, a, b)
    assert abs(gamma(1e-10, T0)[0] / GAMMA_INF[0] - 1) < 0.001
    assert abs(gamma(1 - 1e-10, T0)[1] / GAMMA_INF[1] - 1) < 0.001
    # Tabel 3: y_Pb terhitung paper 0,9999 (dibulatkan) pada ketiga titik
    for x, T in ((0.8720, 1057), (0.5288, 1138), (0.2136, 1227)):
        assert y_pb(x, T) > 0.99985, (x, y_pb(x, T))
    # dH_uap Pb ~180 kJ/mol di sekitar titik didih normal (CRC 179,5)
    assert 175 < dh_uap("pb", 1260) < 190, dh_uap("pb", 1260)


if __name__ == "__main__":
    cek()
    for x in (0.8720, 0.5288, 0.2136):
        T = t_didih(x, 2.0)
        print("x", x, "T_didih 2 Pa", round(T, 1))
    for T in (1173, 1273, 1373):
        print("T", T, "beta(x=0.5)", f"{beta_pb(0.5, T):.3g}", "beta(x=0.01)", f"{beta_pb(0.01, T):.3g}",
              "w_residu 10 Pa", f"{w_residu(T, 10):.2e}")
    for p in (2, 10, 20):
        print("P", p, "T untuk Pb 1%", round(t_untuk_target(0.01, p)), "Pb 0,05%", round(t_untuk_target(0.0005, p)))
    print("rayleigh 1273 K, 49% -> 1% Pb", rayleigh(0.497, 0.01, 1273))
    print("cek OK")
