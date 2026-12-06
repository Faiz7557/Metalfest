"""Simulasi skor Extended Abstract ECC MetalFest ITB 2027 per case.

Skor tiap komponen = skala 1-5 dalam bentuk segitiga (pesimis, realistis, optimis),
hasil penilaian subjektif atas laporan riset "Analisis case ECC MetalFest 2027.md".
Ubah angka di SKOR lalu jalankan:  python simulasi_skor.py

ponytail: komponen diasumsikan saling bebas (independen); korelasi antarkomponen
(tim yang kuat biasanya kuat di semua komponen) membuat sebaran nyata lebih lebar.
"""
import random
import statistics

# Bobot versi PPT TM (total 100) dan versi tabel guidebook hlm. 19-21
# (Keberlanjutan 15, Koherensi 3 -> total 103, dinormalisasi ke 100).
BOBOT_PPT = {"format": 4, "bahasa": 3, "keterbacaan": 3, "identifikasi": 15, "teknis": 20,
             "inovasi": 15, "data": 10, "kelayakan": 15, "keberlanjutan": 10, "koherensi": 5}
BOBOT_GB = dict(BOBOT_PPT, keberlanjutan=15, koherensi=3)

# (pesimis, realistis, optimis) skala 1-5
SKOR = {
    "Case 01": {"format": (3, 4, 5), "bahasa": (3, 4, 5), "keterbacaan": (3, 4, 5),
                "identifikasi": (3, 4, 5), "teknis": (3, 4, 5), "inovasi": (2, 3, 4),
                "data": (3.5, 4.5, 5), "kelayakan": (3.5, 4.5, 5), "keberlanjutan": (2.5, 3.5, 4.5),
                "koherensi": (4, 4.5, 5)},
    "Case 02": {"format": (3, 4, 5), "bahasa": (3, 4, 5), "keterbacaan": (3, 4, 5),
                "identifikasi": (3, 4.5, 5), "teknis": (3, 4.5, 5), "inovasi": (3, 4, 5),
                "data": (3, 4, 5), "kelayakan": (3, 4, 5), "keberlanjutan": (2.5, 3.5, 4.5),
                "koherensi": (3.5, 4.5, 5)},
    "Case 03": {"format": (2, 3, 4), "bahasa": (3, 4, 5), "keterbacaan": (2, 3, 4),
                "identifikasi": (3, 4, 5), "teknis": (2.5, 4, 5), "inovasi": (3, 4, 4.5),
                "data": (2, 3, 4), "kelayakan": (2, 3, 4), "keberlanjutan": (3.5, 4.5, 5),
                "koherensi": (2, 3, 4)},
}
# Peluang kena penalti -5 poin (lewat batas kata/halaman): asumsi, Case 03 paling padat.
P_PENALTI = {"Case 01": 0.05, "Case 02": 0.08, "Case 03": 0.25}


def nilai(skor, bobot):
    """Skor 0-100 dari skor komponen 1-5 dan bobot (dinormalisasi)."""
    total_bobot = sum(bobot.values())
    return sum(bobot[k] * skor[k] / 5 for k in bobot) * 100 / total_bobot


def monte_carlo(case, bobot, n=20000, seed=7):
    rng = random.Random(seed)
    hasil = []
    for _ in range(n):
        s = {k: rng.triangular(lo, hi, mode) for k, (lo, mode, hi) in SKOR[case].items()}
        v = nilai(s, bobot)
        if rng.random() < P_PENALTI[case]:
            v -= 5
        hasil.append(v)
    hasil.sort()
    return hasil


def pct(xs, p):
    return xs[int(p / 100 * (len(xs) - 1))]


def demo():
    # self-check: bobot PPT = 100; skor 5 penuh = 100; skor 1 penuh = 20
    assert sum(BOBOT_PPT.values()) == 100
    assert abs(nilai(dict.fromkeys(BOBOT_PPT, 5), BOBOT_PPT) - 100) < 1e-9
    assert abs(nilai(dict.fromkeys(BOBOT_GB, 1), BOBOT_GB) - 20) < 1e-9

    for nama, bobot in (("PPT TM", BOBOT_PPT), ("Guidebook (normalisasi)", BOBOT_GB)):
        print(f"\n== Bobot {nama}")
        sims = {}
        for case in SKOR:
            realistis = nilai({k: v[1] for k, v in SKOR[case].items()}, bobot)
            sims[case] = mc = monte_carlo(case, bobot)
            print(f"{case}: realistis {realistis:5.1f} | P10 {pct(mc,10):5.1f}  P50 {pct(mc,50):5.1f}"
                  f"  P90 {pct(mc,90):5.1f} | mean {statistics.mean(mc):5.1f}")
        cases = list(SKOR)
        rng = random.Random(1)
        for i, a in enumerate(cases):
            for b in cases[i + 1:]:
                # pasangkan sampel acak (bukan urutan terurut) agar perbandingan independen
                xb = sims[b][:]
                rng.shuffle(xb)
                menang = sum(x > y for x, y in zip(sims[a], xb)) / len(xb)
                print(f"  P({a} > {b}) ~ {menang:.2f}")

    print("\n== Kontribusi poin per komponen (realistis, bobot PPT)")
    for case in SKOR:
        baris = {k: BOBOT_PPT[k] * SKOR[case][k][1] / 5 for k in BOBOT_PPT}
        hilang = sorted(((BOBOT_PPT[k] - v, k) for k, v in baris.items()), reverse=True)[:3]
        print(case, " ".join(f"{k}={v:.1f}" for k, v in baris.items()))
        print("   poin hilang terbesar:", ", ".join(f"{k} -{d:.1f}" for d, k in hilang))


if __name__ == "__main__":
    demo()
