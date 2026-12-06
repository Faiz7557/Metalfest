# CALPHAD kelarutan Cu di lelehan S1

Database: `NIST-solder.tdb` (U. R. Kattner, NIST, update 04-Aug-2017), unduhan https://www.metallurgy.nist.gov/phase/solder/NIST-solder.tdb.
Solver: pycalphad 0.12.0 lewat helper skill pycalphad (`equilibrate.py`), semua cek neraca dan stabilitas pdens lolos.

Jalankan ulang:

    python <skill>/scripts/equilibrate.py NIST-solder.tdb s1_drossing.json out_s1
    python <skill>/scripts/equilibrate.py NIST-solder.tdb validasi_cusn.json out_cusn

- `s1_drossing.json`: lelehan setelah S0 (fraksi mol Cu 0,0994, Pb 0,3115, sisa Sn), 250–400 °C. FCC_A1 dikeluarkan (solver menggabungkan FCC kaya Cu dan kaya Pb jadi komposisi tak fisik).
- `validasi_cusn.json`: biner Cu-Sn, x_Cu 0,05. Cu cair 0,89% berat pada 227 °C = eutektik Sn-0,9Cu.
- Hasil dipakai sebagai `CALPHAD_S1` dan `s1_cu_sisa` di `case02_model.py`.
