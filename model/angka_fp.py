"""Angka dan tabel Full Paper, dihitung langsung dari case02_model. Naskah tidak mengetik angka model dengan tangan.

Jalankan: python model/angka_fp.py  ->  model/angka_fp.json  {"angka": {kunci: teks}, "tabel": {nama: [header, baris]}}
Naskah memakai {=kunci} dan {{tabel:nama}} (dibaca paper/script/build_fp.py).
"""
import json
import re
import statistics
from pathlib import Path

import case02_model as m
import mivm_pbsn as mivm

n, pct = m.n, m.pct
P = m.base()
OK = dict(P, x_sb=0.0003)                       # kasus L3v lolos spesifikasi kimia Sn99,85
S, R = 7.5, m.S_REAL
SK = {"": S, "_real": R, "_10": 10.0, "_15": 15.0, "_30": 30.0}
LV = ("L1", "L2", "L3v", "L3")
TETAP = {"p0": P["p0"]}
A, T = {}, {}


def juta(x, d=2):
    return n(round(x / 1e6, d) + 0.0, d)            # + 0.0: hindari "-0,00"


def ribu(x, d=0):
    return n(x / 1e3, d)


def npv(p, lv, s):
    return m.tea(p, lv, s)["npv"]


def dasar():
    nb, rec = m.neraca(P, S), m.recovery(m.neraca(P, S))
    sn0 = nb["umpan"]["sn"]
    for suf, s in SK.items():
        for lv in LV:
            A[f"npv_{lv.lower()}{suf}"] = juta(npv(P, lv, s))
        A["npv_l3vok" + suf] = juta(npv(OK, "L3v", s))
    for lv, p, k in [(lv, P, lv.lower()) for lv in LV] + [("L3v", OK, "l3vok")]:
        r = m.tea(p, lv, S)
        A[f"irr_{k}"], A[f"pb_{k}"] = pct(m.irr(r["cf"]), 0), n(r["payback"], 1) if r["payback"] else "–"
        A[f"capex_{k}"], A[f"opex_{k}"], A[f"ebitda_{k}"] = ribu(r["capex"]), ribu(r["opex"]), ribu(r["dcf"])
        A[f"ambang_{k}"] = pct(m.ambang_p0(p, lv, S))
        A[f"porsi_{k}"] = pct(r["pend"] / (sn0 * 12 / 1000 * P["harga_sn"]), 0)
    A["lompat_15"] = juta(npv(P, "L2", 15.0) - npv(P, "L1", 15.0))
    A["wc"] = ribu(m.tea(P, "L2", S)["wc"])
    A["capex_l3v_tambah"] = ribu(m.capex_level(P, "L3v", S) - m.capex_level(P, "L2", S))
    A["capex_s3_tambah"] = ribu(m.capex_level(P, "L3", S) - m.capex_level(P, "L2", S))
    for lv in LV:
        A[f"rec_{lv.lower()}"] = pct(rec[lv][0])
        A[f"k3_{lv.lower()}"] = ribu(sum(m.capex_blok(b) for b in m.BLOK_LEVEL[lv] if b.startswith("K3")))
    A["sn_umpan"], A["sn_umpan_th"] = n(sn0), n(sn0 * 12 / 1000, 1)
    A["nilai_sn_th"] = juta(sn0 * 12 / 1000 * P["harga_sn"])
    A["nilai_tertinggal"] = juta(sn0 * 12 / 1000 * P["harga_sn"] * (1 - P["p0"]))
    d, d0 = nb["dross_S1"], m.neraca(dict(P, s1_pulih_skenario=0), S)["dross_S1"]
    d00 = m.neraca(dict(P, s1_pulih_skenario=0, s1_dross_pulih=0.0), S)["dross_S1"]
    A.update({"dross_sn": n(d["sn"]), "dross_pct": pct(d["sn"] / sn0), "dross_sn_tanpa": n(d0["sn"]),
              "dross_sn_mentah": n(d00["sn"]), "dross_pct_mentah": pct(d00["sn"] / sn0),
              "npv_l2_tanpa": juta(npv(dict(P, s1_pulih_skenario=0), "L2", S))})
    for k in ("skim_S0", "dross_S1", "paduan_S1", "dross_L1", "paduan_L1", "kondensat_S2", "crude_S2", "dross_L3v",
              "kondensat_L3v", "produk_L3v", "slime_S3", "katoda_S3"):
        A["m_" + k.lower()], A["sn_" + k.lower()] = n(sum(nb[k].values())), n(nb[k]["sn"])
    A["kadar_s1"] = n(nb["paduan_S1"]["sn"] / sum(nb["paduan_S1"].values()) * 100, 1)
    A["kadar_l1asli"] = n(nb["paduan_L1"]["sn"] / sum(nb["paduan_L1"].values()) * 100, 1)
    for lv, p, k in (("L1", P, "l1"), ("L2", P, "l2"), ("L3v", P, "l3v"), ("L3v", OK, "l3vok")):
        A["kadar_" + k] = n(m.kadar_produk(p, lv), 1 if lv in ("L1", "L2") else 2)
    A["pb_tambah"] = n(m.pb_tambah_l1(P, nb))
    A["pb_tambah_usd"] = n(m.pb_tambah_l1(P, nb) * 12 / 1000 * P["harga_pb"] * (1 - m.LEVEL["L1"]["pay_pb"]))
    A["pb_kondensat_pct"] = pct(nb["kondensat_S2"]["pb"] / nb["umpan"]["pb"], 0)
    A["overhead_sn"] = n(nb["crude_S2"]["sn"] * P["vd2_sn_overhead"])
    b, so2 = m.reagen_l1(P, nb)
    A["reagen_l1"], A["so2_l1"] = n(b), n(so2)
    for k, p in (("", P), ("ok", OK)):
        sb, tot, _ = m.spek_l3v(p)
        A["sb_l3v" + k], A["tot_l3v" + k] = pct(sb, 3), pct(tot, 3)
    A["ag_l3v"] = pct(nb["produk_L3v"]["ag"] / sum(nb["produk_L3v"].values()), 3)
    A["npv_l1_tanpa_spek_real"] = juta(npv(dict(P, l1_spek=0), "L1", R))
    A["npv_l2_v1"], A["npv_l1_v1"] = juta(npv(dict(P, w_v1=1.0), "L2", S)), juta(npv(dict(P, w_v1=1.0), "L1", S))
    for k in (2, 3):
        A[f"npv_l2_tungku{k}"] = juta(npv(dict(P, m_tungku=float(k)), "L2", S))
    for suf, s in SK.items():
        A["npv_paket" + suf], A["npv_tahap" + suf] = juta(m.npv_bertahap(P, s, 0)), juta(m.npv_bertahap(P, s, 8))
    # dua tuas: dross ke smelter Sn 25%, Cu umpan -25%
    tuas = dict(P, pay_dross_sn=0.25, x_cu=P["x_cu"] * 0.75)
    A["npv_l2_tuas"] = juta(npv(tuas, "L2", S))
    # jasa toll: fee (US$/t paduan) agar NPV L2 naik US$0,1 juta pada 10 t paduan toll/bulan
    A["fee_toll"] = n(0.1e6 / (m.anuitas(P["wacc"], 10) * (1 - P["pajak"]) * 120))
    # harga turun linear ke median 2021-2025 dalam lima tahun: harga datar setara
    jalur = [P["harga_sn"] + (31383 - P["harga_sn"]) * min(t, 5) / 5 for t in range(1, 11)]
    v = [(1 + P["wacc"]) ** -t for t in range(1, 11)]
    h = sum(a * b for a, b in zip(jalur, v)) / sum(v)
    A["harga_setara"], A["npv_l2_turun"], A["npv_l1_turun"] = n(h / 1e3, 1), juta(npv(dict(P, harga_sn=h), "L2", S)), juta(
        npv(dict(P, harga_sn=h), "L1", S))
    # emisi proses (batas atas): cerobong pada baku mutu desain; sisa NH4Cl cabang L1
    jam = 12 * 22 * 8
    A["pb_cerobong"] = n(5e-6 * 5000 * 1.699 * jam)                 # 5 mg/Nm3 x 5.000 cfm x jam operasi, kg/tahun
    zn = nb["dross_L1"]["zn"] * 12
    nh4 = zn * P["nh4cl_per_zn"]
    A["nh4cl_th"], A["nh3_th"] = n(nh4), n(nh4 * 17.03 / 53.49)
    A["hcl_th"] = n(nh4 * 36.46 / 53.49 - zn * 2 * 36.46 / 65.38)
    A["npv_l2_pb3"] = juta(npv(dict(P, s2_pb_di_crude=0.03), "L2", S))
    for pa in (10, 30):
        q = dict(P, s2_p=pa)
        tk, pbk, _ = m.s2_kondisi(q)
        A.update({f"t_{pa}pa": n(tk - 273.15), f"pb_{pa}pa": pct(pbk, 2), f"npv_l2_{pa}pa": juta(npv(q, "L2", S))})
    A["npv_l2_10pa_982"] = juta(npv(dict(P, s2_p=10, s2_t_maks=1255.15), "L2", S))


def ambang():
    fmt = lambda x, d=1: n(x, d) if x else "–"
    A.update({"x_l1": fmt(m.skala_min(P, "L1")), "x_l2": fmt(m.skala_min(P, "L2")), "x12": fmt(m.silang_skala(P, "L1", "L2")),
              "x13": fmt(m.silang_skala(P, "L1", "L3")), "x23": fmt(m.silang_skala(P, "L2", "L3"), 0),
              "x2v": fmt(m.silang_skala(OK, "L2", "L3v"))})
    A["x12_board"] = n(m.silang_skala(P, "L1", "L2") * 40)
    for suf, s in SK.items():
        a = m.ambang_ag(P, s)
        A["ag" + suf] = pct(a, 3) if a is not None else ">5%"
        for lv, la, k in (("L1", None, "h_l1"), ("L2", None, "h_l2"), ("L3", None, "h_l3"), ("L2", "L1", "h_l2l1")):
            h = m.harga_impas(P, s, lv, la)
            A[k + suf] = n(h / 1000, 1) if h else "–"
        h = m.harga_impas(OK, s, "L3v")
        A["h_l3v" + suf] = n(h / 1000, 1) if h else "–"
        d = m.selisih_pay_impas(P, s)
        A["selisih" + suf] = n(d * 100, 1) if d is not None else "tidak tercapai"
    for lv in LV:
        p = OK if lv == "L3v" else P
        x, y = m.payable_impas(p, lv, S), m.payable_impas(p, lv, R)
        A[f"paymin_{lv.lower()}"] = pct(x)
        A[f"paymin_{lv.lower()}_real"] = pct(y) if y <= 0.995 else "di atas 99,5%"
        A[f"ruang_{lv.lower()}"] = n((m.LEVEL[lv]["pay_sn"] - x) * 100, 1)
    for v in (90, 88, 85):
        A[f"npv_l2_pay{v}"] = juta(npv(dict(P, d_pay_L2=v / 100 - 0.93), "L2", S))
    a1, r1 = m.ambang_payable_l1(P, S), m.pulih_min(P, "L1", S)
    A["gab_pay"], A["gab_pulih"] = pct(a1), pct(r1, 0)
    A["gab_npv"] = juta(npv(dict(P, d_pay_L1=a1 - 0.85, s1_pulih_a=r1), "L1", S))
    A["pulih_min_l2"] = pct(m.pulih_min(P, "L2", S), 0)
    for j, k in (("amdal", "amdal"), ("uklupl", "cepat")):
        A["npv0_l2_" + k] = juta(m.npv_bulan0(P, "L2", S, jalur=j))
    for w in (0.15, 0.20):
        A[f"npv_l2_w{round(w * 100)}"] = juta(npv(dict(P, wacc=w), "L2", S))
    f0, amd = 161e6 / P["kurs"], P["biaya_amdal"] / P["kurs"]      # Fase 0: batas atas Lampiran L.2
    A["f0_biaya_lo"], A["f0_biaya_hi"], A["amdal_usd"] = ribu(73e6 / P["kurs"]), ribu(f0), ribu(amd)
    for lv in ("L1", "L2"):
        r = m.tea(P, lv, S)
        tot = r["capex"] + r["wc"] + f0 + amd
        A["kas_" + lv.lower()], A["kas_pct_" + lv.lower()] = ribu(tot), pct(tot / 1.3e6, 0)
    for f_, k in ((0.0, "0"), (0.02, "2"), (0.05, "5"), (0.10, "10")):
        A["ag_sac" + k] = pct(m.ag_sac(f_), 2)
    for h, k in ((6 / 52, "6mg"), (0.20, "80")):
        A["npv_l2_henti" + k] = juta(npv(dict(P, s2_henti=h), "L2", S))


def kinetika():
    nb, kp = m.neraca(P, S), m.kampanye(P, m.neraca(P, S))
    pad, cr = nb["paduan_S1"], nb["crude_S2"]
    t2, w0 = m.t_operasi(P), pad["pb"] / (pad["pb"] + pad["sn"])
    a, b = pad["sn"] / kp["n"], cr["sn"] / kp["n"]
    baris = []
    for nama, al, lu in (("Pesimis", 0.05, 4.0), ("Dasar", P["s2_alpha"], P["s2_luas"]), ("Optimis", 0.30, 23.0)):
        h = (m.jam_distilasi(a, w0, 0.01, t2, al, lu), m.jam_distilasi(a, w0, 0.0005, t2, al, lu),
             m.jam_distilasi(b, 0.01, P["vd2_pb_produk"], P["vd2_t"], al, lu))
        baris.append((nama, m.nilai_asumsi(al), n(lu), *[n(x, 1) for x in h]))
        for x, k in zip(h, ("1", "lme", "vd2")):
            A[f"jam_{nama.lower()}_{k}"] = n(x, 1)
    T["kinetika"] = (["Kasus", "α", "Luas (m²)", "S2 sampai Pb 1% (jam)", "S2 satu lintasan sampai Pb 0,05% (jam)",
                      "VD2, Pb 1% ke 0,03% (jam)"], baris)
    A["rayleigh_sn"] = pct(1 - mivm.rayleigh(w0, 0.0005, t2)[0], 2)
    A["pb_gelembung_vd2"] = pct(mivm.w_residu(P["vd2_t"], P["vd2_p"]), 2)
    minggu6 = kp["t_bulan"] * 12 / 52 * 6
    jam_bln = kp["jam_jalan"] * kp["n"]
    nyata = kp["t_bulan"] / jam_bln * 24                         # t paduan/hari pada daya 100 kW
    A["kap_nyata"], A["jam_bulan"] = n(nyata, 1), n(jam_bln, 0)
    A["kwh_kampanye"] = n(m.energi(P, nb)["S2 distilasi vakum"] / 12 / kp["n"])
    A.update({"jam_listing": n(kp["jam_jalan"], 1), "n_kampanye": str(kp["n"]), "utilisasi": pct(kp["utilisasi"], 1),
              "jam_kampanye": n(P["s2_jam_panas"] + kp["jam_jalan"], 0), "kwh_mulai": n(kp["kwh_mulai"]),
              "sn_kampanye": n(a), "paduan_hari": n(kp["t_bulan"] / 30.4 * 1000),
              "jenuh": n(S * 729.6 / jam_bln),
              "paduan_6mg": n(minggu6, 1), "kejar_6mg": n(minggu6 / nyata * 24 / 8)})
    en, et = m.energi(P, nb), m.energi(P, nb, teori=True)
    th = lambda d: sum(d.values()) * 12 / 1000
    e2 = en["S2 distilasi vakum"] / th(nb["paduan_S1"])
    e2k = e2 + kp["kwh_mulai"] / th(nb["paduan_S1"])
    A["e_s2"], A["e_s2k"] = n(e2), n(e2k)
    f = lambda k, t: (n(et[k] / t, 1), pct(et[k] / en[k], 0), n(en[k] / t))
    T["energi"] = (["Tahap", "Basis", "Kebutuhan dasar (kWh/t)", "Efisiensi", "Model (kWh/t)", "Pembanding (kWh/t)"], [
        ("S0–S1 pelelehan", "t umpan", *f("S0-S1 pelelehan", th(nb["umpan"])), "–"),
        ("S2 distilasi vakum", "t paduan S1", *f("S2 distilasi vakum", th(nb["paduan_S1"])),
         "~600 industri >10 t/hari [@jia2013]; ≤950 penjual [@chmm]"),
        ("S2 dengan *start-up* kampanye", "t paduan S1", "–", "–", n(e2k), "792–850 dua tahap [@cn827]; ≤950 [@chmm]"),
        ("VD2 lintasan kedua", "t produk L3v", *f("S3v distilasi vakum kedua", th(nb["produk_L3v"])), "tidak dilaporkan [@us022]"),
        ("S3 elektrorefining", "t katode", *f("S3 elektrorefining", nb["katoda_S3"]["sn"] * 12 / 1000),
         "180–220 DC [@mysteel]; 151 [@kim2014]")])
    rows = []
    for lv in LV:
        e = m.emisi(P, nb, lv)
        rows.append((lv, n(e["kwh"]), n(e["proses_tco2"], 1), n(e["kwh_per_t_sn"]), n(e["tco2_per_t_sn"], 2), pct(e["logam_jual"])))
        A.update({f"kwh_{lv.lower()}": n(e["kwh"]), f"kwht_{lv.lower()}": n(e["kwh_per_t_sn"]),
                  f"sirkular_{lv.lower()}": pct(e["logam_jual"])})
    T["emisi"] = (["Level", "Listrik (kWh/tahun)", "Emisi (t CO₂/tahun)", "kWh per t Sn jual", "t CO₂ per t Sn jual",
                   "Sn+Pb umpan ke produk jual"], rows)
    e = m.emisi(P, nb, "L2")
    usd = e["kwh"] * P["tarif_listrik"] / P["kurs"]
    A["listrik_usd"] = n(usd)
    A["listrik_pct"] = pct(usd / m.tea(P, "L2", S)["pend_rinci"]["sn"], 1)


def tabel_neraca():
    nb = m.neraca(P, S)
    nama = {"umpan": "Umpan", "skim_S0": "*Skim* S0", "dross_S1": "*Dross* S1", "paduan_S1": "Paduan S1",
            "dross_L1": "*Dross* L1 (cabang)", "paduan_L1": "Paduan L1 sebelum pengenceran (cabang)",
            "kondensat_S2": "Kondensat S2", "crude_S2": "*Crude tin* S2", "dross_L3v": "*Dross* sulfur L3v",
            "kondensat_L3v": "Kondensat VD2", "produk_L3v": "Produk L3v", "katoda_S3": "Katode S3 (alternatif)",
            "slime_S3": "*Slime* S3 (alternatif)"}
    rows = []
    for k, lab in nama.items():
        d, t = nb[k], sum(nb[k].values())
        rows.append((lab, n(t), *[n(d[e], 1 if 0.05 < d[e] < 5 else 0) for e in ("sn", "pb", "al", "cu", "lain", "zn")],
                     "≥99,9 (target)" if k == "katoda_S3" else n(d["sn"] / t * 100, 2)))
    T["neraca"] = (["Aliran", "Total", "Sn", "Pb", "Al", "Cu", "Ca+Ni+Fe", "Zn", "Sn (%)"], rows)
    A["tutup"] = n(sum(sum(nb[k].values()) for k in ("skim_S0", "dross_S1", "kondensat_S2", "katoda_S3", "slime_S3")))
    T["perolehan"] = (["Level", "Tahap terakhir", "Produk", "Kadar Sn", "Perolehan Sn ke produk jual"], [
        ("L1", "S1 + spesifikasi", "Paduan S-Pb55Sn45", A["kadar_l1"] + "%", A["rec_l1"]),
        ("L2", "S2", "*Crude tin*", A["kadar_l2"] + "%", A["rec_l2"]),
        ("L3v", "S2 + VD2", "Sn, kimia Sn99,85 bila assay lolos", A["kadar_l3vok"] + "%", A["rec_l3v"]),
        ("L3", "S3", "Katode Sn", "≥99,9% (target)", A["rec_l3"])])
    kad = lambda d, e, dd=3: n(d[e] / sum(d.values()) * 100, dd)
    s1, l1, cr, lv = nb["paduan_S1"], nb["paduan_L1"], nb["crude_S2"], nb["produk_L3v"]
    sb_ = sum(nb["umpan"].values()) * P["x_sb"]
    A["sb_crude"] = n(sb_ / (sum(cr.values()) + sb_) * 100, 2)
    T["spesifikasi"] = (["Unsur", "ISO 9453 maks. [@iso9453]", "Paduan S1", "Produk L1", "Sn99,85 maks. [@lme]",
                         "Ekspor maks. [@permendag6]", "*Crude tin* S2", "Produk L3v"], [
        ("Sn", "44,5–45,5 (Sn45)", kad(s1, "sn", 1), A["kadar_l1"], "≥99,85", "≥99,9", A["kadar_l2"], A["kadar_l3vok"]),
        ("Pb", "sisa", kad(s1, "pb", 1), n(100 - m.kadar_produk(P, "L1") - 0.08, 1), "0,050", "0,030", kad(cr, "pb"), kad(lv, "pb")),
        ("Cu", "0,08", kad(s1, "cu"), kad(l1, "cu"), "0,050", "0,015", kad(cr, "cu"), kad(lv, "cu")),
        ("Zn", "0,001", kad(s1, "zn"), kad(l1, "zn"), "0,0010", "0,0010", kad(cr, "zn"), kad(lv, "zn")),
        ("Sb", "0,20 (E: 0,05)", "tidak diukur", "tidak diukur", "0,050", "0,015", A["sb_crude"],
         A["sb_l3vok"][:-1] + " / " + A["sb_l3v"][:-1]),
        ("Ag", "0,10", "tidak diukur", "tidak diukur", "tidak dibatasi", "masuk total", "tidak diukur", A["ag_l3v"][:-1]),
        ("Total pengotor", "–", "–", "–", "0,150", "0,1", "–", A["tot_l3vok"][:-1] + " / " + A["tot_l3v"][:-1])])
    prod, ump = sum(lv.values()), sum(nb["umpan"].values())

    def maks(b, buang, tinggal):
        x = b * prod / ump / (1 - buang) / tinggal
        return pct(x, 2 if x > 0.0005 else 3)
    A["sb_maks"], A["bi_maks"], A["as_maks"] = maks(0.0005, P["vd2_sb_buang"], 1.0), maks(0.0003, 0, 0.05), maks(0.0003, 0, 0.60)
    x = next(i / 1e5 for i in range(1, 200) if not m.spek_l3v(dict(OK, x_ag=i / 1e5))[2]) - 1e-5
    A["ag_maks"] = pct(x, 2)
    T["minor"] = (["Unsur", "Batas Sn99,85", "Penyisihan di S2 dan VD2", "Kadar maks. di umpan",
                   "Terukur di solder 60/40 bekas [@ferrell1976]"], [
        ("Sb", "0,050%", "83% ke *overhead* VD2 (inferensi satu tabel paten [@us022])", A["sb_maks"], "0,125% (2 lot)"),
        ("Bi", "0,030%", "95–99% ikut Pb ke kondensat S2", A["bi_maks"], "<0,002–0,02%"),
        ("As", "0,030%", "40–80% menguap di S2 (orde besar)", A["as_maks"], "tidak diukur"),
        ("Ag", "total ≤0,15%", "tidak menguap [@us938]", "~" + A["ag_maks"], "0,018% (1 lot)")])


def tabel_tekno():
    kon = 1 + P["kontingensi"]
    kolom = []
    for lv in LV:
        tot = m.capex_level(P, lv, S)
        k3 = sum(m.capex_blok(b) for b in m.BLOK_LEVEL[lv] if b.startswith("K3"))
        kolom.append((ribu(tot / kon - k3), ribu(k3), ribu(tot - tot / kon), ribu(tot),
                      ribu(m.LUAS_M2[lv] * P["sewa_m2"] * 12 / P["kurs"], 1)))
    pos = ("Alat proses, komisioning, suku cadang", "K3 dan lingkungan", "Kontingensi 20%", "**CAPEX total**",
           "Sewa bangunan (OPEX per tahun)")
    T["capex"] = (["Pos (US$ ribu)", *LV], [(a, *b) for a, b in zip(pos, zip(*kolom))])
    ps = [(P, "L1"), (P, "L2"), (OK, "L3v"), (P, "L3v"), (P, "L3")]
    h = [m.tea(p, lv, S) for p, lv in ps]
    sn0 = m.neraca(P, S)["umpan"]["sn"] * 12 / 1000 * P["harga_sn"]
    kg = [r["opex"] / r["opex_per_kg"] for r in h]
    T["hasil"] = (["Indikator", "L1", "L2", "L3v (assay lolos)", "L3v (Sb 0,125%)", "L3"], [
        ("CAPEX (US$ ribu)", *[ribu(r["capex"]) for r in h]),
        ("Modal kerja (US$ ribu)", *[ribu(r["wc"]) for r in h]),
        ("ΔPendapatan (US$ ribu/tahun)", *[ribu(r["pend"] - r["pend_0"]) for r in h]),
        ("OPEX tetap (US$ ribu/tahun)", *[ribu(m.opex_tetap(p, lv, S)) for p, lv in ps]),
        ("OPEX variabel (US$ ribu/tahun)", *[ribu(r["opex"] - m.opex_tetap(p, lv, S)) for r, (p, lv) in zip(h, ps)]),
        ("ΔEBITDA (US$ ribu/tahun)", *[ribu(r["dcf"]) for r in h]),
        ("**NPV₁₀ setelah pajak (US$ juta)**", *[juta(r["npv"]) for r in h]),
        ("IRR setelah pajak", *[pct(m.irr(r["cf"]), 0) for r in h]),
        ("*Payback* (tahun)", *[n(r["payback"], 1) for r in h]),
        ("Biaya penuh per kg Sn (US$)", *[n(r["biaya_level_per_kg"] + r["pend_0"] / k, 2) for r, k in zip(h, kg)]),
        ("Penerimaan per kg Sn (US$)", *[n(r["pend"] / k, 2) for r, k in zip(h, kg)]),
        ("Porsi nilai Sn terkandung yang diterima", *[pct(r["pend"] / sn0, 0) for r in h]),
        ("Ambang p0 (NPV = 0)", *[pct(m.ambang_p0(p, lv, S)) for p, lv in ps])])
    rows = [("L0 solder kasar", "43,4", "0", "0", "0", "0")]
    for lab, lv, p in (("L1 paduan S-Pb55Sn45", "L1", P), ("L2 *crude*, Pb 3%", "L2", dict(P, s2_pb_di_crude=0.03)),
                       ("**L2 *crude*, Pb 1% (base)**", "L2", P), ("L2 *crude*, Pb 0,6%", "L2", dict(P, s2_pb_di_crude=0.006)),
                       ("L3v, Sb umpan 0,125% (luar spesifikasi)", "L3v", P), ("L3v, assay lolos", "L3v", OK),
                       ("L3 elektrorefining", "L3", P)):
        rows.append((lab, "≥99,9" if lv == "L3" else n(m.kadar_produk(p, lv), 1 if lv != "L3v" else 2),
                     *[juta(npv(p, lv, s)) for s in (S, R, 15.0, 30.0)]))
    T["kemurnian"] = (["Produk", "Kadar Sn (%)", "7,5 t", "4,4 t", "15 t", "30 t"], rows)
    f = lambda x: n(x) if x else "–"
    T["harga"] = (["Skala", "L1 = 0", "L2 = 0", "L3v = 0 (assay lolos)", "L3 = 0", "L2 = L1"],
                  [(n(s, 1) + " t", f(m.harga_impas(P, s, "L1")), f(m.harga_impas(P, s, "L2")), f(m.harga_impas(OK, s, "L3v")),
                    f(m.harga_impas(P, s, "L3")), f(m.harga_impas(P, s, "L2", "L1"))) for s in (S, R)])
    tot_x = sum(P["x_" + e] for e in m.EL if e != "zn")
    hulu = lambda f_: (dict(P, x_cu=P["x_cu"] * (1 - f_)), (tot_x - P["x_cu"] * f_) / tot_x)
    opsi = [("Tanpa pemisah (pengepresan 40%)", dict(P, s1_pulih_skenario=0), 1, "asumsi"),
            ("**Pemisah solder-*dross* 80% (base)**", P, 1, "[@us370]"),
            ("Base + lelehan terbawa 0,5 kg/kg", dict(P, s1_terbawa=0.5), 1, "asumsi uji; analog skala 10 g [@metals2022]"),
            ("Natrium sulfida (94% lelehan terbawa)", dict(P, s1_pulih_skenario=2), 1, "[@us761]"),
            ("*Dross* ke *smelter* Sn, *payable* 25%", dict(P, pay_dross_sn=0.25), 1, "asumsi uji; tidak ada kuotasi"),
            ("*Dross* ke *smelter* Sn, *payable* 40%", dict(P, pay_dross_sn=0.40), 1, "asumsi uji; tidak ada kuotasi"),
            ("*Dross* ke pengelola B3 (kredit 0 + biaya)", dict(P, dross_b3=1), 1, "[@kemenlh2026]"),
            ("Hulu: Cu umpan −25%", *hulu(0.25), "arah diketahui, besar belum terukur"),
            ("Hulu: Cu umpan −50%", *hulu(0.50), "arah diketahui, besar belum terukur")]
    b7 = npv(P, "L2", S)
    T["dross"] = (["Opsi", "Sn di *dross* (kg/bulan)", "NPV L2 (US$ juta)", "ΔNPV L2 (US$ ribu)", "Dasar"],
                  [(a, n(m.neraca(q, S * f_)["dross_S1"]["sn"]), juta(npv(q, "L2", S * f_)),
                    "0" if q is P else ribu(npv(q, "L2", S * f_) - b7), d) for a, q, f_, d in opsi])
    for k, i in (("ter05", 2), ("dross_25", 4), ("dross_40", 5), ("dross_b3", 6), ("cu25", 7), ("cu50", 8)):
        A["d_" + k] = T["dross"][1][i][3]
    rg = lambda a, b, p: "–".join(n(x, 1) if x else "–" for x in
                                  (m.silang_skala(dict(p, eksp_capex=e), a, b) for e in (0.5, 0.7)))
    T["silang"] = (["Kondisi", "Skala (t solder/bulan)", "Rentang (eksponen CAPEX 0,5–0,7)", "Setara *board* (t/bulan)"], [
        ("L1 layak (NPV = 0)", A["x_l1"], "–", n(m.skala_min(P, "L1") * 40)),
        ("L2 layak (NPV = 0)", A["x_l2"], "–", n(m.skala_min(P, "L2") * 40)),
        ("L3v melampaui L2 (assay lolos)", A["x2v"], "–", n(m.silang_skala(OK, "L2", "L3v") * 40)),
        ("L2 melampaui L1", A["x12"], "–", A["x12_board"]),
        ("L3 melampaui L2 (Ag 0,02%)", A["x23"], rg("L2", "L3", P), n(m.silang_skala(P, "L2", "L3") * 40))])
    wr = (1 + P["wacc"]) / (1 + P["inflasi"]) - 1
    sk = [("Base: harga datar, diskonto 12%", P, None), (f"Riil konsisten: diskonto riil {pct(wr, 1)}", dict(P, wacc=wr), None),
          ("Nominal konsisten: eskalasi 2,5%/tahun", dict(P, eskalasi=0.025), None),
          ("Diskonto 15%", dict(P, wacc=0.15), None), ("Diskonto 20%", dict(P, wacc=0.20), None),
          ("Dari bulan 0, jalur AMDAL (18 bulan, Rp0,65 miliar)", P, "amdal"),
          ("Dari bulan 0, jalur kawasan industri (9 bulan, Rp0,15 miliar)", P, "uklupl")]
    v = lambda q, lv, j: juta(npv(q, lv, S) if j is None else m.npv_bulan0(q, lv, S, jalur=j))
    T["finansial"] = (["Basis", "L1", "L2", "L3v (assay lolos)"],
                      [(a, v(q, "L1", j), v(q, "L2", j), v(dict(q, x_sb=0.0003), "L3v", j)) for a, q, j in sk])
    rows = []
    for lv, d in (("L1", (0.85, 0.80, 0.75, 0.65)), ("L2", (0.93, 0.90, 0.88, 0.85)), ("L3v", (0.98, 0.96, 0.95, 0.93)),
                  ("L3", (0.98, 0.96, 0.95, 0.93))):
        p = OK if lv == "L3v" else P
        rows.append((lv + (" (assay lolos)" if lv == "L3v" else ""), A[f"paymin_{lv.lower()}"], A[f"paymin_{lv.lower()}_real"],
                     *[f"{pct(x, 0)}: {juta(npv(dict(p, **{'d_pay_' + lv: x - m.LEVEL[lv]['pay_sn']}), lv, S))}" for x in d]))
    T["payable"] = (["Level", "Minimum, 7,5 t", "Minimum, 4,4 t", "Asumsi", "Uji 1", "Uji 2", "Uji 3"], rows)
    rows = []
    for x in (0.0, 0.1, 0.2):
        q = dict(P, x_nonlogam=x)
        rows.append((pct(x, 0), n(m.neraca(q, S)["umpan"]["sn"]), juta(npv(q, "L2", S)), juta(npv(q, "L1", R)),
                     n(m.skala_min(q, "L1"), 1), n(m.silang_skala(q, "L1", "L2"), 1)))
    T["nonlogam"] = (["Non-logam", "Sn umpan (kg/bulan, 7,5 t)", "NPV L2 pada 7,5 t (US$ juta)", "NPV L1 pada 4,4 t (US$ juta)",
                      "Skala min. L1 (t/bulan)", "Silang L1–L2 (t/bulan)"], rows)
    A["npv_l2_nl20"] = rows[2][2]
    rows = []
    for f_ in (0.0, 0.02, 0.05, 0.10):
        q = dict(P, x_ag=m.ag_sac(f_))
        rows.append((pct(f_, 0), pct(q["x_ag"], 2), juta(npv(q, "L2", S)), juta(npv(q, "L3", S)), juta(npv(q, "L1", R)),
                     juta(npv(q, "L3", R)), f"{m.terbaik(q, S)[0]} / {m.terbaik(q, R)[0]}"))
    T["sac"] = (["Porsi SAC305 di solder umpan", "Ag umpan", "NPV L2, 7,5 t", "NPV L3, 7,5 t", "NPV L1, 4,4 t", "NPV L3, 4,4 t",
                 "Terbaik 7,5 t / 4,4 t"], rows)
    rows = []
    for t in (0.0, 0.3, 0.6):
        a, b, c = m.kristalisasi_l1(P, S, t)
        rows.append((n(t, 1), pct(a), pct(b), pct(c)))
    T["eutektik"] = (["Cairan terbawa kristal (kg/kg)", "Porsi Sn ke cairan", "Kadar Sn kristal",
                      "*Payable* Sn60Pb40 agar setara L1"], rows)
    A["eut_pay0"], A["eut_pay3"] = rows[0][3], rows[1][3]


def ketidakpastian():
    sampel, rows = {}, []
    for suf, s in (("", S), ("_real", R), ("_10", 10.0), ("_15", 15.0), ("_30", 30.0)):
        mc, best, xs, ys = m.monte_carlo(s, tetap=TETAP)
        sampel[suf] = (xs, ys, mc)
        pil = max(mc, key=lambda q: mc[q]["rata"])
        A["mc_pilih" + suf] = pil if mc[pil]["rata"] > 0 else "L0"
        A["mc_l0" + suf], A["evpi" + suf] = pct(best["L0"], 0), ribu(m.evpi(list(ys.values())))
        for i, lv in enumerate(LV):
            v, k = mc[lv], lv.lower()
            A.update({f"mc_{k}{suf}": juta(v["rata"]), f"mc50_{k}{suf}": juta(v["p50"]), f"mcp_{k}{suf}": pct(v["p_layak"], 0),
                      f"mcrugi_{k}{suf}": pct(1 - v["p_layak"], 0), f"mcb_{k}{suf}": pct(best[lv], 0)})
            b = "**" if A["mc_pilih" + suf] == lv else ""
            if suf != "_15":
                rows.append((n(s, 1) + " t" if i == 0 else "", b + lv + b, juta(npv(P, lv, s)), juta(v["rata"]),
                             f"{juta(v['p10'])} / {juta(v['p50'])} / {juta(v['p90'])}", pct(v["p_layak"], 0), pct(best[lv], 0)))
    T["mc"] = (["Skala", "Level", "NPV base", "Rata-rata", "P10 / P50 / P90", "Peluang NPV > 0", "Peluang terbaik"], rows)
    # skala terkecil di mana rata-rata Monte Carlo L2 positif
    lo, hi = 7.5, 15.0
    for _ in range(6):
        x = (lo + hi) / 2
        mc, _, _, _ = m.monte_carlo(x, n=4000, tetap=TETAP)
        lo, hi = (lo, x) if mc["L2"]["rata"] > 0 else (x, hi)
    A["x_mc_l2"] = n((lo + hi) / 2, 1)
    # p0 acak 40-55-70%: nilai membaca faktur
    _, _, xs, ys = m.monte_carlo(S, n=10000, seb_ganti={"p0": (0.40, 0.55, 0.70)})
    A["evppi_p0"] = ribu(m.evppi(xs["p0"], list(ys.values())))
    # peluang produk L3v lolos kimia Sn99,85; IRR dan payback L2 (P50) pada 7,5 t
    xs = sampel[""][0]
    irr, pb, lolos, N = [], [], 0, 3000
    for i in range(N):
        q = dict(P, **{k: xs[k][i] for k in xs})
        lolos += m.spek_l3v(q)[2]
        r = m.tea(q, "L2", S)
        irr.append(m.irr(r["cf"]) or -1.0)       # tidak balik modal: di bawah semua IRR positif
        pb.append(r["payback"] or 99.0)
    A["p_lolos"] = pct(lolos / N, 0)
    A["irr50_l2"], A["pb50_l2"] = pct(statistics.median(irr), 0), n(statistics.median(pb), 1)
    lab = {"d_pay_L1": "*Payable* paduan L1", "d_pay_L2": "*Payable* *crude tin*", "s2_dt_industri": "ΔT S2 di atas kesetimbangan",
           "s2_p": "Tekanan tungku S2", "x_ag": "Kadar Ag umpan", "x_sb": "Kadar Sb umpan", "m_capex": "CAPEX",
           "s1_pulih_a": "Pemulihan pemisah *dross*", "pay_dross_sn": "Harga *dross*", "harga_sn": "Harga Sn (36–49 ribu)",
           "s1_terbawa": "Lelehan terbawa *dross*", "s0_snpb_ke_skim": "Logam terbawa *skim* S0", "w_v1": "Variasi umpan V1–Y2", "s2_pb_di_crude": "Pb di *crude tin*"}
    data = []
    for k, nama in lab.items():
        e = [m.evppi(sampel[suf][0][k], list(sampel[suf][1].values())) for suf in ("", "_real", "_30")]
        data.append((e[0], nama, e, m.sobol1(sampel[""][0][k], sampel[""][1]["L2"])))
        A["evppi_" + k.lower()], A["evppi_" + k.lower() + "_real"] = ribu(e[0]), ribu(e[1])
    data.sort(key=lambda r: -r[0])
    T["evppi"] = (["Parameter", "EVPPI 7,5 t", "EVPPI 4,4 t", "EVPPI 30 t", "Indeks Sobol NPV L2, 7,5 t"],
                  [(nama, *[ribu(x, 1) for x in e], n(sb, 2)) for _, nama, e, sb in data])
    # Fase 0: semua peluang memakai penyebut yang sama (seluruh kasus)
    rows = []
    for suf, s in (("", S), ("_real", R)):
        xs, ys, mc = sampel[suf]
        v = m.nilai_fase0(s, xs, ys, TETAP)
        lv0 = max(mc, key=lambda q: mc[q]["rata"])
        rugi0, rugi1 = 1 - mc[lv0]["p_layak"], v["p_bangun"] * v["p_rugi"]
        A.update({"f0_nilai" + suf: ribu(v["nilai"]), "f0_bangun" + suf: pct(v["p_bangun"], 0), "f0_rugi" + suf: pct(v["p_rugi"], 0),
                  "f0_rugi_total" + suf: pct(rugi1, 0), "f0_paket" + suf: pct(v["p_paket"], 0), "f0_aturan" + suf: ribu(v["aturan"]),
                  "f0_sekarang" + suf: ribu(v["sekarang"]), "f0_sempurna" + suf: ribu(v["sempurna"]),
                  "rugi_sekarang" + suf: pct(rugi0, 0), "lv_sekarang" + suf: lv0})
        rows.append((n(s, 1) + " t", f"{lv0}: {ribu(mc[lv0]['rata'])}", pct(rugi0, 0), ribu(v["aturan"]), pct(v["p_bangun"], 0),
                     pct(rugi1, 0), ribu(v["nilai"])))
    T["fase0"] = (["Skala", "Langsung membangun: rata-rata NPV", "Peluang rugi", "Setelah Fase 0: rata-rata NPV",
                   "Peluang membangun", "Peluang rugi (dari semua kasus)", "Nilai data Fase 0"], rows)
    rows = []
    for j, (_, sb) in enumerate(m.HARGA_SN_SKENARIO):
        isi = []
        for suf, s in (("", S), ("_real", R)):
            mc, best, _, _ = m.monte_carlo(s, n=4000, tetap=TETAP, seb_ganti={"harga_sn": sb})
            lv = max(mc, key=lambda q: mc[q]["rata"])
            isi += [f"{lv}, {juta(mc[lv]['rata'])}" if mc[lv]["rata"] > 0 else "L0", pct(best["L0"], 0)]
            A[f"rz{j}_pilih{suf}"], A[f"rz{j}_l0{suf}"] = isi[-2:]
        rows.append((("Jangka pendek, base", "Historis 2016–2025", "Rezim 2021–2026")[j], " / ".join(n(x) for x in sb), *isi))
    T["rezim"] = (["Sebaran harga Sn", "Min / modus / maks (US$/t)", "Pilihan, 7,5 t (US$ juta)", "Peluang L0, 7,5 t",
                   "Pilihan, 4,4 t", "Peluang L0, 4,4 t"], [rows[0], rows[2], rows[1]])
    for x in (0.40, 0.45, 0.50, 0.60):
        for suf, s in (("", S), ("_real", R)):
            mc, best, _, _ = m.monte_carlo(s, n=4000, tetap={"p0": x})
            lv = max(mc, key=lambda q: mc[q]["rata"])
            A[f"p{round(x * 100)}_pilih{suf}"] = f"{lv} (US${juta(mc[lv]['rata'])} juta)" if mc[lv]["rata"] > 0 else "L0"
            A[f"p{round(x * 100)}_l0{suf}"] = pct(best["L0"], 0)
    mc, _, _, ys = m.monte_carlo(S, n=4000, tetap=TETAP, rho=0.9)
    pil = max(mc, key=lambda q: mc[q]["rata"])
    A["rho_pilih"], A["rho_evpi"] = pil if mc[pil]["rata"] > 0 else "L0", ribu(m.evpi(list(ys.values())))
    tor = m.tornado("L2", S)
    T["tornado"] = (["Parameter", "Rendah", "Tinggi", "NPV L2 rendah", "NPV L2 tinggi", "Rentang (US$ juta)"],
                    [(a, m.nilai_asumsi(lo), m.nilai_asumsi(hi), juta(x), juta(y), juta(abs(y - x))) for a, lo, hi, x, y in tor[:12]])
    kunci = {t[0]: t[1] for t in m.TORNADO}
    A.update({"tor_" + kunci[a].lower(): juta(abs(y - x)) for a, _, _, x, y in tor})


if __name__ == "__main__":
    for f in (dasar, ambang, kinetika, tabel_neraca, tabel_tekno, ketidakpastian):
        f()
    # Uji: angka JSON = fungsi model; bila baris ini gagal, baca ulang kalimat kesimpulan di naskah
    assert A["npv_l2"] == juta(m.tea(m.base(), "L2", 7.5)["npv"]) and A["mc_pilih"] == "L0"     # tesis: tanpa data, tidak membangun pada 7,5 t
    minus = lambda x: re.sub(r"(?<![\w.,\d])-(?=\d)", "−", str(x))
    A = {k: minus(v) for k, v in A.items()}
    T = {k: [list(h), [[minus(c) for c in r] for r in rs]] for k, (h, rs) in T.items()}
    Path(__file__).with_name("angka_fp.json").write_text(json.dumps({"angka": A, "tabel": T}, ensure_ascii=False, indent=1),
                                                         encoding="utf-8")
    print(len(A), "angka,", len(T), "tabel")
