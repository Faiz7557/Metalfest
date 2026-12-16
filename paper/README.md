# Extended Abstract Case 02 (ECC MetalFest ITB 2027)

Satu sumber isi, satu perintah build. File di `paper/output/` hasil generate: jangan diedit manual.

```
python paper/script/build.py          # gambar (Full Paper + kolom EA) + DOCX + PDF + pratinjau
python paper/script/build.py --cepat  # tanpa regenerasi gambar
```

Butuh: python-docx, docx2pdf, pymupdf, matplotlib, Microsoft Word (konversi PDF dari DOCX, jadi isi keduanya identik).
Peringatan `docx2pdf: AttributeError/com_error` di akhir konversi tidak masalah; build tetap memeriksa bahwa PDF baru terbentuk.

## Alur edit

| Mau mengubah | Edit di |
|---|---|
| Judul, abstrak, teks bab, tabel isi, caption, kata kunci, peta lampiran | `paper/script/content.py` |
| Angka model, tabel lampiran | `model/case02_model.py`, lalu `python model/case02_model.py` dan `python model/angka_fp.py` |
| Gambar kolom naskah (Gambar 1–5, lebar 7,6 cm, `ea_*.png`) | `model/gambar_ea.py` |
| Gambar lampiran (B.1, I.1, L.1) | `model/gambar_fp.py` (gambar Full Paper, lebar 15,5 cm) |
| Lampiran K dan L (dipakai bersama Full Paper) | `EA/lampiran/Lampiran_K_K3_lingkungan.md`, `EA/lampiran/Lampiran_L_peta_jalan.md` |
| Format (font, margin, kolom, lebar tabel) | `paper/script/build.py` |

Angka hasil model tidak diketik: tulis `{=kunci}` di `content.py`. Nilainya dari `model/angka_naskah.json`, lalu
`model/angka_fp.json` (angka Full Paper); kunci yang sama di kedua berkas tetapi beda nilai memakai versi naskah, dan
versi Full Paper-nya tersedia sebagai `{=fp_kunci}`. `US$−0,02` otomatis dicetak `−US$0,02`. Setelah model berubah, angka
ikut berubah, tetapi kalimat yang menyimpulkan (abstrak, 3.2, 3.3, kesimpulan) harus dibaca ulang.

Markup di `content.py`: `*miring*`, `**tebal**`, `_{sub}`, `^{sup}`, sitasi `[@kunci]` atau `[@a; @b]` (juga di sel tabel). Nomor IEEE diberikan otomatis menurut urutan kemunculan pertama.

## Keputusan isi (16 Des 2026)

- Basis angka = model terbaru (basis konservatif, sama dengan Full Paper). Tesis mengikuti Full Paper: *crude tin* ~98% (L2) adalah target kemurnian; pada 7,5 t L1 ≈ L2 dan rata-rata Monte Carlo negatif, jadi Fase 0 dahulu; pada 4,4 t tidak ada level layak.
- Judul (opsi 8 dari tim): "Optimasi Tingkat Kemurnian Timah dari Solder *Board* TV melalui Distilasi Vakum Bertahap Berbasis Kelayakan Tekno-Ekonomi".
- Level: L0 jual solder kasar, L1 paduan S-Pb55Sn45, L2 *crude tin*, L3v lintasan vakum kedua (bila assay lolos), L3 elektrorefining.
- Daftar lampiran A–N sama dengan Full Paper (`build_fp.py`), ditambah tiga gambar Full Paper. Rujukan bab/gambar Full Paper di Lampiran K/L dan teks model diganti lewat `RUJUKAN_EA` di `content.py`.
- `PUSTAKA` dipakai bersama Full Paper (termasuk `pustaka_fp.py`); hanya yang disitasi naskah ini yang dicetak.

## Cek otomatis (build gagal bila dilanggar)

- Tidak ada em dash dan placeholder `{=` di naskah dan lampiran; setiap sitasi ada di `PUSTAKA`.
- Kata kunci 5, urut alfabet.
- Halaman isi ≤4 (DAFTAR PUSTAKA mulai halaman baru).
- Kata di halaman isi ≤1.490 (hitungan ketat dari PDF: judul, identitas, caption, tabel, kata kunci ikut dihitung; tanda hubung dan garis miring memisah kata). Batas lomba 1.500; hitungan Word pada DOCX lebih rendah. Build 16 Des: 1.477.
- Setiap angka `{=kunci}` yang dipakai tampil di halaman isi PDF.
- Nama file = `<judul polos>_<TIM>_Extended Abstract_Engineering Case Competition`, dan judul halaman 1 sama dengan `JUDUL`.

## Keputusan format

- A4, margin kiri/kanan 2,5 cm, atas/bawah 2 cm. Times New Roman 12 pt, spasi 1,15, 0/0 pt, justify.
- Judul 14 pt tebal, rata tengah, kapital tiap awal kata sesuai kaidah (Guidebook hlm. 11): kata tugas (*dari*, *melalui*) huruf kecil, istilah asing (*Board*) miring.
- Judul, identitas, dan abstrak satu kolom; isi dua kolom; Daftar Pustaka dan Lampiran satu kolom di halaman baru.
- Caption 10 pt, isi tabel 9 pt (lampiran 8,5 pt). Teks di dalam gambar kolom 6–7 pt (gambar disisipkan 1:1).
- Lomba ini tidak menyediakan template (dikonfirmasi tim, 8 Des 2026). Layout mengikuti Guidebook dan KB §5.

## Catatan teknis

- Gambar kolom dibuat pada lebar persis 7,6 cm, jadi ukuran huruf di kode = ukuran cetak. Teks di dalam gambar tidak ikut hitungan kata.
- Halaman 3 kolom kanan menyisakan ruang karena Gambar 4 tidak muat dan pindah ke halaman 4. Menambah ±15 kata di Bab 3.3 masih aman; lebih dari itu cek ulang jumlah halaman.
- Filter catatan internal (`INTERNAL`) dan `rapikan()` (subskrip, −US$, flux → fluks) ada di `build.py` dan dipakai juga oleh `build_fp.py`.

## Belum beres (perlu tim)

- Entri pustaka `aacere` (AACE 18R-97) tanpa tahun dan `us845` tanpa nama penemu, di `pustaka_fp.py`. `us845` tidak lagi disitasi EA; `aacere` masih (Bab 2.2).
- Teks lampiran yang berasal dari `model/output_case02.md` belum diaudit EYD sedalam naskah isi (istilah asing belum dimiringkan).

## Wajib sebelum submit

- Tanpa logo kampus. Lembar Pernyataan Orisinalitas dikumpulkan terpisah.
- Nama file output sudah sesuai format lomba; jangan diganti manual.
