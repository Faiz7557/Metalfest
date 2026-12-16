# Extended Abstract Case 02 (ECC MetalFest ITB 2027)

Satu sumber isi, satu perintah build.

```
python paper/script/build.py          # regenerasi gambar model + DOCX + PDF + pratinjau
python paper/script/build.py --cepat  # tanpa regenerasi gambar
```

Butuh: python-docx, docx2pdf, pymupdf, Microsoft Word (untuk konversi PDF).
Peringatan `docx2pdf: AttributeError/com_error` di akhir konversi tidak masalah; build tetap memeriksa bahwa PDF baru terbentuk.

## Alur edit

| Mau mengubah | Edit di |
|---|---|
| Teks naskah, tabel isi, caption, pustaka, peta lampiran | `paper/script/content.py` |
| Angka model, tabel lampiran A–J | `model/case02_model.py` lalu `python model/case02_model.py` |
| Gambar | `model/gambar.py` |
| Lampiran K dan L | `EA/lampiran/Lampiran_K_K3_lingkungan.md`, `EA/lampiran/Lampiran_L_peta_jalan.md` |
| Format (font, margin, kolom, lebar tabel) | `paper/script/build.py` |

Angka di `content.py` diketik manual dari `model/output_case02.md`. Setelah model berubah, cocokkan ulang angka di naskah.

Markup di `content.py`: `*miring*`, `**tebal**`, `_{sub}`, `^{sup}`, sitasi `[@kunci]` atau `[@a; @b]`. Nomor IEEE diberikan otomatis menurut urutan kemunculan pertama.

## Cek otomatis (build gagal bila dilanggar)

- Tidak ada em dash di naskah dan lampiran.
- Kata kunci 5, urut alfabet.
- Setiap entri `PUSTAKA` disitasi, setiap sitasi ada di `PUSTAKA`.
- Halaman isi ≤4 (DAFTAR PUSTAKA mulai halaman baru).
- Kata di halaman isi ≤1.490 (hitungan ketat dari PDF: judul, identitas, caption, tabel, kata kunci ikut dihitung). Batas lomba 1.500; hitungan kata Word pada DOCX sekitar 60 kata lebih rendah.

## Keputusan format

- A4, margin kiri/kanan 2,5 cm, atas/bawah 2 cm. Times New Roman 12 pt, spasi 1,15, 0/0 pt, justify.
- Judul 14 pt tebal, rata tengah, kapital tiap awal kata (aturan lomba).
- Judul, identitas, dan abstrak satu kolom; isi dua kolom; Daftar Pustaka dan Lampiran satu kolom di halaman baru.
- Caption 10 pt, isi tabel 9 pt (lampiran 8,5 pt).
- Lomba ini tidak menyediakan template (dikonfirmasi tim, 8 Des 2026). Layout mengikuti Guidebook dan KB §5.
- Ditanyakan ke narahubung sebelum submit: apakah Daftar Pustaka ikut dihitung dalam 1.500 kata, dan apakah caption/tabel/lampiran boleh di bawah 12 pt.

## Wajib diisi sebelum submit

- `content.py`: `TIM` = "IRIS x GMBB" (dipakai di nama file), `PENULIS` dan `AFILIASI` sudah terisi.
- Tanpa logo kampus.
- Lembar Pernyataan Orisinalitas dikumpulkan terpisah.
- Nama file output: `<JUDUL_FILE>_<TIM>_Extended Abstract_Engineering Case Competition.pdf`.
