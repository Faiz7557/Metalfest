"""Bangun Extended Abstract: content.py + output model -> DOCX (python-docx) -> PDF (Word via docx2pdf) -> pratinjau PNG.

Jalankan: python paper/script/build.py   (dari root proyek atau di mana saja)
Opsi --cepat: lewati regenerasi gambar model.
"""
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.path.insert(0, str(Path(__file__).parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
GBR = ROOT / "EA" / "lampiran" / "gambar"
OUT = ROOT / "paper" / "output"
MODEL_MD = ROOT / "model" / "output_case02.md"
FONT = "Times New Roman"
KOLOM_CM = 7.6
BATAS_KATA = 1480          # aturan 500-1.500, hitungan gaya Word (dipisah spasi) di halaman isi; margin 20
BATAS_HAL = 4

# § di output model -> kode lampiran
SEKSI_KE_LAMPIRAN = {"1": "A", "2": "B", "3": "B", "3b": "C", "3c": "D", "4": "E", "4b": "E", "5": "F", "5b": "F",
                     "6": "G", "7": "G", "8": "G", "7b": "H", "9": "I", "10": "I", "11": "J", "12": "J"}
LEBAR_TABEL = {"Tabel 1": [2.55, 2.45, 2.6], "Tabel 2": [1.0, 3.2, 1.4, 2.0],
               "Tabel 3": [2.8, 1.2, 1.2, 1.2, 1.2]}  # cm, total 7,6
CAPTION_LAMPIRAN = {   # gambar lampiran = gambar Full Paper (lebar 15,5 cm)
    "fullpaper/gambar/diagram_alir.png": "Diagram alir rute utama S0–S2, cabang spesifikasi L1, dan dua tahap akhir "
                                         "bersyarat (kg/bulan pada 7,5 t solder kasar).",
    "fullpaper/gambar/ketidakpastian.png": "(a) Peluang tiap level menjadi yang terbaik menurut skala; (b) sebaran NPV "
                                           "pada 7,5 t solder/bulan (p0 55%).",
    "fullpaper/gambar/peta_jalan.png": "Peta jalan bertahap pada jalur AMDAL dengan CAPEX kumulatif; pada jalur paket, "
                                       "tungku S2 dipesan di G0.",
}
LEBAR_LAMPIRAN = {}   # cm per gambar lampiran; selain itu 15,5

# ---------- sitasi ----------
SITASI = re.compile(r"\[@([^\]]+)\]")

# ---------- teks bersama EA dan Full Paper (lampiran dari output model) ----------
SUBSKRIP = re.compile(r"([αβγ]|(?<![\w}])[xp]\*?|ΔH|V|η)_(Pb|Sn|uap|sel|vdf)\b")
# catatan kerja tim (nama berkas riset) tidak ikut ke naskah
INTERNAL = re.compile(r"\s*\((?:[^()]|\([^()]*\))*?(?:putaran\s?\d|audit/|output_rm1|gelombang)(?:[^()]|\([^()]*\))*?\)")


def rapikan(s):
    """γ_Pb -> subskrip, p*_Pb -> p° (tanda * bentrok dengan markup miring), US$−0,03 -> −US$0,03, flux -> fluks (KBBI)."""
    s = SUBSKRIP.sub(lambda m: m.group(1).replace("*", "°") + "_{" + m.group(2) + "}", s)
    return re.sub(r"\bflux\b", "fluks", s.replace("US$−", "−US$"))


def nomori_sitasi():
    """Nomor IEEE menurut urutan kemunculan pertama di abstrak, isi, lalu lampiran."""
    teks = [C.ABSTRAK]
    for b in C.ISI:
        teks += [x if isinstance(x, str) else " ".join(map(str, x)) for x in b[1:]]
    teks += [b for _, baris in baris_lampiran().values() for b in baris]
    nomor = {}
    for m in SITASI.finditer(" ".join(teks)):
        for k in m.group(1).split(";"):
            k = k.strip().lstrip("@")
            assert k in C.PUSTAKA, f"kunci sitasi tidak ada di PUSTAKA: {k}"
            nomor.setdefault(k, len(nomor) + 1)
    return nomor


def ganti_sitasi(s, nomor):
    def f(m):
        ns = sorted(nomor[k.strip().lstrip("@")] for k in m.group(1).split(";"))
        return ", ".join(f"[{n}]" for n in ns)
    return SITASI.sub(f, s)


# ---------- teks inline ----------
INLINE = re.compile(r"\*\*(.+?)\*\*|(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])|_\{(.+?)\}|\^\{(.+?)\}|`([^`]+)`")


def tulis(par, s, size=None, bold=False, italic=False):
    pos = 0
    for m in INLINE.finditer(s):
        if m.start() > pos:
            _run(par, s[pos:m.start()], size, bold, italic)
        tb, it, sub, sup, kode = m.groups()
        if tb is not None:
            tulis(par, tb, size, True, italic)
        elif it is not None:
            tulis(par, it, size, bold, True)
        elif sub is not None:
            _run(par, sub, size, bold, italic).font.subscript = True
        elif sup is not None:
            _run(par, sup, size, bold, italic).font.superscript = True
        else:
            _run(par, kode, size, bold, italic)
        pos = m.end()
    if pos < len(s):
        _run(par, s[pos:], size, bold, italic)


def _run(par, s, size, bold, italic):
    r = par.add_run(s)
    r.bold, r.italic = bold or None, italic or None
    if size:
        r.font.size = Pt(size)
    return r


def teks_polos(s):
    return INLINE.sub(lambda m: next(g for g in m.groups() if g is not None), s)


# ---------- format ----------
def atur_dokumen(doc):
    st = doc.styles["Normal"]
    st.font.name, st.font.size = FONT, Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    pf = st.paragraph_format
    pf.line_spacing, pf.space_before, pf.space_after = 1.15, Pt(0), Pt(0)
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.5)
    s.top_margin = s.bottom_margin = Cm(2.0)


def kolom(section, n, jarak_cm=0.8):
    cols = section._sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        section._sectPr.append(cols)
    cols.set(qn("w:num"), str(n))
    cols.set(qn("w:space"), str(int(jarak_cm * 567)))


def par(doc, s="", align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=None, bold=False, italic=False, indent=0.0):
    p = doc.add_paragraph()
    p.alignment = align
    if indent:
        p.paragraph_format.first_line_indent = Cm(indent)
    tulis(p, s, size, bold, italic)
    return p


def tabel(doc, header, rows, size=9, lebar=None, satu_blok=False, utuh=False):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    if lebar:
        t.autofit = False
        for j, w in enumerate(lebar):
            t.columns[j].width = Cm(w)
        mar = OxmlElement("w:tblCellMar")
        for sisi in ("left", "right"):
            e = OxmlElement(f"w:{sisi}")
            e.set(qn("w:w"), "57")  # 0,1 cm
            e.set(qn("w:type"), "dxa")
            mar.append(e)
        t._tbl.tblPr.append(mar)
    for row, cells in [(t.rows[0], header)] + [(t.add_row(), r) for r in rows]:
        for j, (c, s) in enumerate(zip(row.cells, cells)):
            if lebar:
                c.width = Cm(lebar[j])
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.keep_with_next = satu_blok
            tulis(p, str(s), size, bold=(row is t.rows[0]))
    if utuh:                             # baris tidak terbelah di dua halaman (tabel gerbang L.1, bahaya K.2)
        for r in t.rows:
            r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    ulang = OxmlElement("w:tblHeader")   # baris judul diulang bila tabel pindah halaman
    ulang.set(qn("w:val"), "true")
    t.rows[0]._tr.get_or_add_trPr().append(ulang)
    return t


def gambar(doc, path, lebar_cm):
    assert path.exists(), path
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Cm(lebar_cm))
    return p


# ---------- naskah inti ----------
def bangun_inti(doc, nomor):
    par(doc, C.JUDUL, WD_ALIGN_PARAGRAPH.CENTER, 14, bold=True)
    par(doc)
    par(doc, C.PENULIS, WD_ALIGN_PARAGRAPH.CENTER)
    for a in C.AFILIASI:
        par(doc, a, WD_ALIGN_PARAGRAPH.CENTER, 11)
    par(doc)
    par(doc, "ABSTRAK", WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    par(doc, ganti_sitasi(C.ABSTRAK, nomor))
    par(doc)

    sec = doc.add_section(WD_SECTION.CONTINUOUS)
    kolom(sec, 2)
    for i, b in enumerate(C.ISI):
        jenis = b[0]
        if jenis == "h1":
            h = par(doc, b[1], WD_ALIGN_PARAGRAPH.LEFT, bold=True).paragraph_format
            h.keep_with_next = True
            if i:
                h.space_before = Pt(8)   # pengganti baris kosong: hemat ruang, jarak tetap terlihat
        elif jenis == "h2":
            par(doc, b[1], WD_ALIGN_PARAGRAPH.LEFT, bold=True, italic=True).paragraph_format.keep_with_next = True
        elif jenis == "p":
            par(doc, ganti_sitasi(b[1], nomor), indent=0.75)
        elif jenis == "fig":
            gambar(doc, GBR / b[1], KOLOM_CM).paragraph_format.keep_with_next = True
            par(doc, ganti_sitasi(b[2], nomor), WD_ALIGN_PARAGRAPH.CENTER, 10)
        elif jenis == "tab":
            _, cap, header, rows, catatan = b
            par(doc, cap, WD_ALIGN_PARAGRAPH.CENTER, 10).paragraph_format.keep_with_next = True
            rows = [[ganti_sitasi(str(c), nomor) for c in r] for r in rows]
            tabel(doc, header, rows, 9, LEBAR_TABEL[cap.split(".")[0]], satu_blok=True)
            par(doc, ganti_sitasi(catatan, nomor), WD_ALIGN_PARAGRAPH.LEFT, 9)
    par(doc)
    p = par(doc, "", WD_ALIGN_PARAGRAPH.LEFT)
    tulis(p, "Kata Kunci: ", bold=True)
    tulis(p, "; ".join(C.KATA_KUNCI))
    kolom(doc.add_section(WD_SECTION.CONTINUOUS), 1)   # Word menyeimbangkan dua kolom di halaman terakhir isi


def bangun_pustaka(doc, nomor):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    kolom(sec, 1)
    par(doc, "DAFTAR PUSTAKA", WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    for k, n in sorted(nomor.items(), key=lambda x: x[1]):
        p = par(doc, f"[{n}]\t{C.PUSTAKA[k]}", WD_ALIGN_PARAGRAPH.LEFT)
        pf = p.paragraph_format
        pf.left_indent, pf.first_line_indent = Cm(1.0), Cm(-1.0)
        pf.tab_stops.add_tab_stop(Cm(1.0))


# ---------- lampiran dari markdown ----------
def seksi_model():
    seksi, judul = {}, None
    for baris in MODEL_MD.read_text(encoding="utf-8").splitlines():
        if baris.startswith("## "):
            judul = baris[3:].strip()
            seksi[judul] = []
        elif judul:
            seksi[judul].append(baris)
    return seksi


def _seksi_ke_sub():
    """§ model -> nomor sub-bagian lampiran (mis. "8" -> "G.3"), mengikuti urutan sumber di C.LAMPIRAN."""
    sub = {}
    for kode, _, sumber in C.LAMPIRAN:
        model = [x.split(":", 1)[1].rstrip(".") for x in sumber if x.startswith("model:")]
        sub |= {k: f"{kode}.{i}" for i, k in enumerate(model, 1)}
    return sub


def ganti_rujukan_seksi(s):
    sub = _seksi_ke_sub()

    def f(m):
        k = m.group(1)
        if k in sub:
            return "Lampiran " + sub[k]
        return "Lampiran " + SEKSI_KE_LAMPIRAN.get(k, SEKSI_KE_LAMPIRAN.get(k.split(".")[0], "?"))
    s = re.sub(r"§(\d+[a-z]?(?:\.\d)?)", f, s)
    # "Lampiran G dan Lampiran G" -> "Lampiran G"; "Lampiran F–Lampiran I" -> "Lampiran F–I"
    s = re.sub(r"Lampiran ([A-Z])( dan |–)Lampiran \1\b", r"Lampiran \1", s)
    s = re.sub(r"Lampiran ([A-Z])( dan |–)Lampiran ([A-Z])\b", r"Lampiran \1\2\3", s)
    # bilangan negatif dari teks model: tanda minus U+2212
    s = re.sub(r"(?<=\d)-(?=\d)", "–", s)   # rentang angka: en dash
    s = s.replace(">=", "≥").replace("<=", "≤").replace(" x ", " × ").replace("->", "→")
    s = re.sub(r"(\d) ([CF])\b(?![\w-])", "\\1 °\\2", s)   # 593 C -> 593 °C
    return re.sub(r"(?<![\w.,])-(?=\d)", "−", s)


def baris_lampiran():
    """Baris teks tiap sumber lampiran (seksi model atau file md), placeholder sudah diisi."""
    seksi = seksi_model()
    out = {}
    for kode, _, sumber in C.LAMPIRAN:
        for s in sumber:
            jenis, arg = s.split(":", 1)
            if jenis == "model":
                cocok = [j for j in seksi if j.startswith(arg)]
                assert len(cocok) == 1, (arg, cocok)
                out[s] = (cocok[0], seksi[cocok[0]])
            elif jenis == "md":
                baris = (ROOT / arg).read_text(encoding="utf-8").splitlines()
                assert baris[0].startswith("# Lampiran " + kode), arg
                out[s] = (None, [C._isi(b) for b in baris[1:]])
    return out


def md_ke_docx(doc, baris_list, nomor):
    # catatan riset internal tim tidak ikut ke naskah
    baris_list = [re.sub(r"\| [\w-]+\.md \|", "| catatan riset tim (Des 2026) |", x) for x in baris_list
                  if not x.startswith("Sumber lengkap (URL)")] + [""]
    i = 0
    while i < len(baris_list):
        b = ganti_sitasi(ganti_rujukan_seksi(baris_list[i].rstrip()), nomor)
        if b.startswith("|"):
            blok = []
            while i < len(baris_list) and baris_list[i].startswith("|"):
                sel = [ganti_sitasi(ganti_rujukan_seksi(x.strip()), nomor) for x in baris_list[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", x) for x in sel):
                    blok.append(sel)
                i += 1
            n = len(blok[0])
            pendek = sum(len(x) for r in blok for x in r) < 1200   # tabel pendek tidak dipecah halaman
            if blok[0][0] == "Parameter" and n == 4:   # tabel asumsi: kolom sumber paling lebar
                tabel(doc, blok[0], blok[1:], 8.5, [3.4, 2.0, 2.8, 7.3], satu_blok=pendek)
            elif blok[0][0] == "Fase" and n == 5:   # L.1: kolom gerbang paling lebar
                tabel(doc, blok[0], blok[1:], 8.5, [1.55, 2.0, 3.4, 1.9, 6.65], utuh=True)
            elif blok[0][0] == "Unit" and n == 4:   # K.2: kolom pengendalian paling lebar
                tabel(doc, blok[0], blok[1:], 8.5, [2.8, 3.4, 2.8, 6.5], utuh=True)
            elif n >= 9:   # tabel lebar dari model: huruf lebih kecil, margin sel sempit
                w = 15.5 / (n + 1)   # kolom pertama (label baris) dua kali lebih lebar
                tabel(doc, blok[0], blok[1:], 7, [2 * w] + [w] * (n - 1), satu_blok=pendek)
            else:
                tabel(doc, blok[0], blok[1:], 8.5, satu_blok=pendek)
            par(doc)
            continue
        if b.startswith("### "):
            judul(doc, b[4:], italic=True)
        elif b.startswith("## "):
            judul(doc, b[3:])
        elif b.startswith("- "):
            p = par(doc, "•\t" + b[2:], WD_ALIGN_PARAGRAPH.LEFT)
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(0.6), Cm(-0.6)
        elif re.match(r"\d+\. ", b):
            p = par(doc, b)
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(0.6), Cm(-0.6)
        elif b.startswith("> "):
            par(doc, b[2:], italic=True)
        elif b:
            par(doc, b)
        i += 1


def judul(doc, s, italic=False):
    """Judul lampiran: tidak boleh tertinggal sendirian di dasar halaman."""
    p = par(doc, s, WD_ALIGN_PARAGRAPH.LEFT, bold=True, italic=italic)
    p.paragraph_format.keep_with_next = True
    return p


def bangun_lampiran(doc, nomor):
    sec = doc.add_section(WD_SECTION.NEW_PAGE)
    kolom(sec, 1)
    par(doc, "LAMPIRAN", WD_ALIGN_PARAGRAPH.CENTER, bold=True)
    teks = baris_lampiran()
    for kode, nama, sumber in C.LAMPIRAN:
        par(doc).paragraph_format.keep_with_next = True
        judul(doc, f"Lampiran {kode}. {nama}")
        n_sub = n_fig = 0
        for s in sumber:
            jenis, arg = s.split(":", 1)
            if jenis == "fig":
                n_fig += 1
                gambar(doc, ROOT / arg if "/" in arg else GBR / arg,
                       LEBAR_LAMPIRAN.get(arg, 15.5)).paragraph_format.keep_with_next = True
                par(doc, f"Gambar {kode}.{n_fig}. {CAPTION_LAMPIRAN[arg]}", WD_ALIGN_PARAGRAPH.CENTER, 10)
                par(doc)
            else:
                nama_seksi, baris = teks[s]
                if nama_seksi:
                    n_sub += 1
                    j = re.sub(r"^[\d.]+[a-z]?\.?\s+", "", nama_seksi).replace(" (untuk Lampiran)", "")
                    judul(doc, f"{kode}.{n_sub} {j[0].upper()}{j[1:]}")
                md_ke_docx(doc, baris, nomor)


# ---------- cek ----------
def hitung_ketat(s):
    """Hitungan kata paling ketat: tanda hubung, en dash, dan garis miring memisah kata."""
    return len(re.findall(r"[^\s\-/–]+", s))


def hitung_kata(nomor):
    """Kata gaya Word (dipisah spasi) di halaman isi: judul, identitas, abstrak, bab, caption, tabel, kata kunci."""
    teks = [C.JUDUL, C.PENULIS, *C.AFILIASI, "ABSTRAK", C.ABSTRAK, "Kata Kunci: " + "; ".join(C.KATA_KUNCI)]
    for b in C.ISI:
        if b[0] in ("h1", "h2", "p"):
            teks.append(b[1])
        elif b[0] == "fig":
            teks.append(b[2])
        else:
            teks += [b[1], b[4]] + [" ".join(map(str, r)) for r in [b[2]] + b[3]]
    return len(teks_polos(ganti_sitasi(" ".join(teks), nomor)).split())


def cek_isi(nomor):
    semua = " ".join([C.JUDUL, C.ABSTRAK] + [str(x) for b in C.ISI for x in b[1:]] + list(C.PUSTAKA.values()))
    lamp = " ".join(" ".join(baris) for _, baris in baris_lampiran().values())
    lamp += " ".join(" ".join(v) for v in seksi_model().values())
    assert "—" not in semua + lamp, "ada em dash"
    assert "{=" not in semua + lamp, "placeholder tersisa"
    assert C.KATA_KUNCI == sorted(C.KATA_KUNCI, key=lambda k: teks_polos(k).lower()), "kata kunci tidak alfabetis"
    assert len(C.KATA_KUNCI) == 5
    # PUSTAKA dipakai bersama Full Paper; yang tidak disitasi di sini tidak dicetak
    print(f"  {len(set(C.PUSTAKA) - set(nomor))} entri pustaka hanya dipakai Full Paper (tidak dicetak)")
    n = hitung_kata(nomor)
    assert 500 <= n <= BATAS_KATA, f"jumlah kata {n}"
    return n


def cek_pdf(pdf):
    import pymupdf
    d = pymupdf.open(pdf)
    hal_pustaka = next(i for i, pg in enumerate(d) if "DAFTAR PUSTAKA" in pg.get_text())
    prev = OUT / "pratinjau"
    prev.mkdir(exist_ok=True)
    for f in prev.glob("*.png"):
        f.unlink()
    for i, pg in enumerate(d):
        pg.get_pixmap(dpi=70).save(prev / f"hal_{i + 1:02d}.png")
    fonts = {f[3] for pg in d for f in pg.get_fonts()}
    assert hal_pustaka <= BATAS_HAL, f"isi {hal_pustaka} halaman > {BATAS_HAL}"
    # hitung kata gaya Word: semua teks halaman isi (judul, identitas, caption, tabel, kata kunci)
    n_pdf = sum(hitung_ketat(d[i].get_text()) for i in range(hal_pustaka))
    # hitungan ketat (tanda hubung dan garis miring memisah kata) hanya dilaporkan
    cek_angka_judul(d, hal_pustaka, pdf)
    return hal_pustaka, len(d), fonts, n_pdf


def _rapat(s):
    """Teks PDF tanpa spasi/baris baru, supaya angka yang terpotong baris tetap cocok."""
    return re.sub(r"\s+", "", s)


def cek_angka_judul(d, hal_pustaka, pdf):
    # angka naskah: JSON harus lebih baru dari model, dan setiap nilai {=kunci} tampil di halaman isi
    js = ROOT / "model" / "angka_naskah.json"
    assert js.stat().st_mtime >= (ROOT / "model" / "case02_model.py").stat().st_mtime, \
        "angka_naskah.json lebih tua dari case02_model.py: jalankan model dulu"
    # "US$−0,02" dicetak "−US$0,02": lambang mata uang diabaikan saat mencocokkan
    isi = _rapat(" ".join(d[i].get_text() for i in range(hal_pustaka))).replace("US$", "")
    hilang = [k for k in C.KUNCI_NASKAH if _rapat(C._ANGKA[k].replace("-", "−")).replace("US$", "") not in isi]
    assert not hilang, f"nilai JSON tidak ditemukan di halaman isi: {hilang}"
    # judul halaman 1 = judul di nama file (markup dan titik dua dibuang karena Windows)
    polos = teks_polos(C.JUDUL)
    assert polos.replace(":", "") == C.JUDUL_FILE and pdf.name.startswith(C.JUDUL_FILE + "_" + C.TIM + "_")
    assert _rapat(polos).lower() in _rapat(d[0].get_text()).lower(), "judul halaman 1 beda dengan C.JUDUL"


def laporan_font(pdf):
    """Ukuran huruf per jenis teks: badan, tabel, caption (halaman isi) dan lampiran."""
    import pymupdf
    from collections import Counter
    d = pymupdf.open(pdf)
    hal_pustaka = next(i for i, pg in enumerate(d) if "DAFTAR PUSTAKA" in pg.get_text())
    jenis = {"badan": Counter(), "tabel": Counter(), "caption": Counter(), "lampiran": Counter()}
    for i, pg in enumerate(d):
        kotak = [t.bbox for t in pg.find_tables()] if i < hal_pustaka else []
        for blok in pg.get_text("dict")["blocks"]:
            for ln in blok.get("lines", []):
                teks = "".join(sp["text"] for sp in ln["spans"]).strip()
                for sp in ln["spans"]:
                    if not sp["text"].strip():
                        continue
                    if i > hal_pustaka:
                        k = "lampiran"
                    elif i == hal_pustaka:
                        continue
                    elif any(pymupdf.Rect(b).contains(pymupdf.Point(sp["origin"])) for b in kotak):
                        k = "tabel"
                    elif re.match(r"(Gambar|Tabel) \d+\.", teks) or re.match(r"(Gambar|Tabel) \d+\.",
                                                                                "".join(s["text"] for s in blok["lines"][0]["spans"])):
                        k = "caption"
                    else:
                        k = "badan"
                    jenis[k][round(sp["size"] * 2) / 2] += len(sp["text"])
    for k, c in jenis.items():
        print(f"  font {k:8}: " + ", ".join(f"{s:g} pt ({n} huruf)" for s, n in sorted(c.items(), key=lambda x: -x[1])))


def main():
    global baris_lampiran
    if "--cepat" not in sys.argv:
        for f in ("gambar_fp.py", "gambar_ea.py"):   # gambar lampiran (Full Paper) dan gambar kolom naskah
            subprocess.run([sys.executable, f], cwd=ROOT / "model", check=True)
    asli = baris_lampiran       # rujukan bab/gambar Full Paper di lampiran bersama -> nomor naskah ini

    def baris_lampiran():
        ganti = lambda s: re.sub("|".join(map(re.escape, C.RUJUKAN_EA)), lambda m: C.RUJUKAN_EA[m.group(0)], s)
        return {k: (j, [rapikan(INTERNAL.sub("", ganti(x))) for x in v]) for k, (j, v) in asli().items()}
    nomor = nomori_sitasi()
    n_kata = cek_isi(nomor)
    doc = Document()
    doc.core_properties.title = teks_polos(C.JUDUL)
    doc.core_properties.author = re.sub(r"\^\{\d\}", "", C.PENULIS)
    atur_dokumen(doc)
    bangun_inti(doc, nomor)
    bangun_pustaka(doc, nomor)
    bangun_lampiran(doc, nomor)
    OUT.mkdir(parents=True, exist_ok=True)
    nama = f"{C.JUDUL_FILE}_{C.TIM}_Extended Abstract_Engineering Case Competition"
    docx_path, pdf_path = OUT / f"{nama}.docx", OUT / f"{nama}.pdf"
    doc.save(docx_path)
    from docx2pdf import convert
    try:
        convert(str(docx_path), str(pdf_path))
    except Exception as e:  # docx2pdf kadang gagal di Word.Quit setelah PDF selesai ditulis; dicek di bawah
        print("peringatan docx2pdf:", type(e).__name__)
    assert pdf_path.exists() and pdf_path.stat().st_mtime >= docx_path.stat().st_mtime, "PDF gagal dibuat"
    hal, total, fonts, n_pdf = cek_pdf(pdf_path)
    print(f"OK: {n_kata} kata (gaya Word), {n_pdf} kata ketat dari PDF, isi {hal} halaman (total {total}), {len(nomor)} pustaka, "
          f"{len(C.KUNCI_NASKAH)} angka JSON cocok, font {sorted(fonts)}")
    laporan_font(pdf_path)
    print(pdf_path)


if __name__ == "__main__":
    main()
