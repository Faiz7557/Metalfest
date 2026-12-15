# Full Paper Case 02: cara mengedit dan membangun

Satu sumber isi, satu perintah:

```
python model/case02_model.py        # hanya bila ASUMSI atau rumus model berubah (~4 menit)
python paper/script/build_fp.py     # angka + gambar + DOCX + PDF + pratinjau (~2 menit)
python paper/script/build_fp.py --cepat   # hanya teks berubah
```

Hasil: `paper/output/fullpaper/Full Paper Draf_IRIS x GMBB.{docx,pdf}`. Jangan mengedit berkas di `output/`.

| Mau mengubah | Edit di |
|---|---|
| Teks bab | `fullpaper/naskah/00–08_*.md` |
| Angka atau tabel hasil model | jangan diketik; pakai `{=kunci}` dan `{{tabel:nama}}`, definisinya di `model/angka_fp.py` |
| Asumsi model | `ASUMSI`, `SEBARAN`, `CAPEX_RINCI`, `LEVEL` di `model/case02_model.py` |
| Gambar | `model/gambar_fp.py`, keluaran `fullpaper/gambar/`; di naskah `{{gambar:berkas.png\|Gambar X.Y. Judul}}` |
| Pustaka baru | `paper/script/pustaka_fp.py` (pustaka EA di `content.py`) |
| Isi Lampiran A–N | peta `C.LAMPIRAN` di `paper/script/build_fp.py`; K dan L di `EA/lampiran/` |
| Format (setelah aturan TM2 keluar) | `gaya()`, `LEBAR`, dan `NAMA` di `paper/script/build_fp.py` |

Build gagal bila ada em dash, `{=kunci}` tak dikenal, sitasi tak dikenal, tabel atau gambar dirujuk tanpa judul, atau angka lebih tua dari model.

## Memasukkan jawaban TM2 atau data Fase 0

1. Ubah nilai di `ASUMSI` (misalnya `p0`, `x_nonlogam`, `x_ag`, `x_sb`) dan rentangnya di `SEBARAN`.
2. Jalankan dua perintah di atas. Semua angka, tabel, dan gambar ikut berubah.
3. Baca ulang kalimat yang menyimpulkan (abstrak, Tabel 1, 5.2, 5.9, 6.2, 6.7, 8): angkanya otomatis, kesimpulannya tidak. `angka_fp.py` berhenti bila pilihan menurut rata-rata pada 7,5 t bukan lagi L0.

## Keputusan yang sudah diambil (16 Des 2026)

- Angka utama memakai basis konservatif: kontingensi 20%, komisioning, suku cadang, pompa, utilitas, daya listrik, *scrubber*, modal kerja 2 bulan.
- L2 adalah target kemurnian; L3v opsi bersyarat assay. Nilai dasar Sb 0,125% (satu-satunya data).
- Pada 7,5 t, naskah menyarankan Fase 0 dahulu. Tesis ini belum dikonfirmasi tim (lihat `TESIS_DAN_STRUKTUR.md`).
- Bahasa formal akademik, tanpa em dash, gaya dirapikan dengan skill `ai-paraphrase`.
- Format sementara: A4, satu kolom, Times New Roman 12, spasi 1,15. Ganti setelah TM2 (1 Januari 2027).

## Catatan teknis

- Konversi PDF memakai Microsoft Word lewat `docx2pdf`. Pesan `com_error` di akhir tidak masalah selama PDF baru terbentuk.
- Sebaran CAPEX segitiga 0,5; 0,667; 2 terhadap estimasi yang sudah memuat kontingensi: mediannya 1, sesuai pengertian AACE Kelas 5.
- Metadata yang belum lengkap: `jsdewes` (penulis dan judul), `us845` (penulis), `stania` (tanggal terbit).
