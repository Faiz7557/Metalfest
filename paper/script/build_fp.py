"""Bangun Full Paper: fullpaper/naskah/*.md + angka model -> DOCX -> PDF (Word) -> pratinjau PNG.

Jalankan: python paper/script/build_fp.py [--cepat]     (--cepat: tanpa menghitung ulang angka dan gambar)
Memakai ulang fungsi format dari build.py (Extended Abstract).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).parent))
import build as B  # noqa: E402
import content as C  # noqa: E402
from pustaka_fp import PUSTAKA as TAMBAHAN  # noqa: E402

ROOT = B.ROOT
NASKAH, GBR = ROOT / "fullpaper" / "naskah", ROOT / "fullpaper" / "gambar"
OUT = ROOT / "paper" / "output" / "fullpaper"
NAMA = "Full Paper Draf_IRIS x GMBB"
LEBAR = 16.0                                  # cm, lebar area teks (A4, margin 2,5 cm)
TENGAH, KIRI = WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT

C.PUSTAKA.update(TAMBAHAN)
C.LAMPIRAN = [
    ("A", "Tabel Asumsi dan Sumber", ["model:1."]),
    ("B", "Neraca Massa, Perolehan, dan Spesifikasi", ["model:2.", "model:2b.", "model:3.", "model:3d."]),
    ("C", "Termodinamika dan Kinetika Distilasi Vakum", ["model:3b.", "model:4c."]),
    ("D", "Kelarutan Cu di Lelehan S1 (CALPHAD)", ["model:3c."]),
    ("E", "Energi, Emisi, Operasi Kampanye, dan Ketersediaan Tungku", ["model:4.", "model:4b.", "model:4d."]),
    ("F", "Tekno-ekonomi, Arus Kas, dan Basis Finansial", ["model:5.", "model:5b.", "model:5c.", "model:5d."]),
    ("G", "Ambang p0, Titik Silang Skala, dan Peta Keputusan", ["model:6.", "model:7.", "model:8."]),
    ("H", "Tahap Akhir dan Unsur Minor", ["model:3e.", "model:3f.", "model:7b."]),
    ("I", "Analisis Ketidakpastian", [f"model:{k}" for k in ("9.1", "9.2", "9.3", "9.4", "9.5", "9.6", "9.7", "9.8", "10.1", "10.2")]),
    ("J", "Perbandingan dengan Data Luar dan Konteks REMIND", ["model:11.", "model:12."]),
    ("K", "K3 dan Lingkungan", ["md:EA/lampiran/Lampiran_K_K3_lingkungan.md"]),
    ("L", "Peta Jalan dan Gerbang Keputusan", ["md:EA/lampiran/Lampiran_L_peta_jalan.md"]),
    ("M", "CAPEX per Alat", ["model:5g."]),
    ("N", "Kurva Kemurnian, Opsi Dross, Payable, dan Kebutuhan Kas", ["model:5e.", "model:5f.", "model:5h.", "model:5i."]),
]
B.SEKSI_KE_LAMPIRAN.update({"9": "I", "10": "I"})

SUBSKRIP = re.compile(r"([αβγ]|(?<![\w}])[xp]\*?|ΔH|V|η)_(Pb|Sn|uap|sel|vdf)\b")


def rapikan(s):
    """γ_Pb -> subskrip, p*_Pb -> p° (tanda * bentrok dengan markup miring), US$−0,03 -> −US$0,03."""
    s = SUBSKRIP.sub(lambda m: m.group(1).replace("*", "°") + "_{" + m.group(2) + "}", s)
    return s.replace("US$−", "−US$")


TANDA = re.compile(r"\{=(\w+)\}")
# catatan kerja tim (nama berkas riset) tidak ikut ke naskah
INTERNAL = re.compile(r"\s*\((?:[^()]|\([^()]*\))*?(?:putaran\s?\d|audit/|output_rm1|gelombang)(?:[^()]|\([^()]*\))*?\)")


def baca():
    js = json.loads((ROOT / "model" / "angka_fp.json").read_text(encoding="utf-8"))
    angka, tabel, pakai = js["angka"], js["tabel"], set()

    def isi(m):
        pakai.add(m.group(1))
        return angka[m.group(1)]
    bab = [(f.name, rapikan(TANDA.sub(isi, f.read_text(encoding="utf-8")))) for f in sorted(NASKAH.glob("0*.md"))]
    return bab, tabel, pakai


def lebar_kolom(header, rows):
    """Lebar kolom sebanding panjang teks terpanjang per sel (dibatasi), kolom sempit minimal selebar kata terpanjang."""
    kol = list(zip(*([header] + rows)))
    polos = [[B.teks_polos(B.SITASI.sub("[00]", str(c))) for c in k] for k in kol]
    bobot = [min(38, max(len(x) for x in k)) ** 0.72 for k in polos]
    kata = [max(len(w) for x in k for w in x.split() or [""]) * 0.168 + 0.28 for k in polos]
    w = [LEBAR * b / sum(bobot) for b in bobot]
    w = [max(a, b) for a, b in zip(w, kata)]
    lebih = sum(w) - LEBAR
    if lebih > 0:                              # ambil kelebihan dari kolom yang masih longgar
        longgar = [a - b for a, b in zip(w, kata)]
        if sum(longgar) > 0:
            w = [a - lebih * g / sum(longgar) for a, g in zip(w, longgar)]
    return w


def gaya(doc):
    B.atur_dokumen(doc)
    s = doc.sections[0]
    s.top_margin = s.bottom_margin = Cm(2.5)
    for nama, ukuran, sebelum in (("Heading 1", 13, 14), ("Heading 2", 12, 10)):
        st = doc.styles[nama]
        st.font.name, st.font.size, st.font.bold, st.font.italic = B.FONT, Pt(ukuran), True, False
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.element.rPr.rFonts.set(qn("w:asciiTheme"), B.FONT) if False else None
        for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            st.element.rPr.rFonts.set(qn(a), B.FONT)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            st.element.rPr.rFonts.attrib.pop(qn(a), None)
        st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(sebelum), Pt(4)
        st.paragraph_format.keep_with_next = True
    p = s.footer.paragraphs[0]
    p.alignment = TENGAH
    for jenis, teks in (("begin", None), (None, "PAGE"), ("end", None)):
        r = p.add_run()
        r.font.size = Pt(10)
        e = OxmlElement("w:fldChar" if jenis else "w:instrText")
        if jenis:
            e.set(qn("w:fldCharType"), jenis)
        else:
            e.text = teks
        r._r.append(e)


def isi_bab(doc, teks, tabel, nomor, abstrak=False):
    baris = teks.splitlines() + [""]
    i = 0
    while i < len(baris):
        b = B.ganti_sitasi(baris[i].strip(), nomor)
        i += 1
        if not b:
            continue
        if b.startswith("## "):
            p = doc.add_heading(level=2)
            B.tulis(p, b[3:])
            if abstrak:
                p.alignment = TENGAH
        elif b.startswith("# "):
            if abstrak:
                B.par(doc, b[2:], TENGAH, 15, bold=True).paragraph_format.space_after = Pt(8)
                B.par(doc, C.PENULIS, TENGAH)
                for a in C.AFILIASI:
                    B.par(doc, a, TENGAH, 11)
                B.par(doc, f"Tim {C.TIM}", TENGAH, 11).paragraph_format.space_after = Pt(6)
            else:
                B.tulis(doc.add_heading(level=1), b[2:])
        elif b.startswith("{{gambar:"):
            f, cap = b[9:-2].split("|", 1)
            p = B.gambar(doc, GBR / f, 15.5)
            p.paragraph_format.keep_with_next, p.paragraph_format.space_before = True, Pt(6)
            B.par(doc, cap, TENGAH, 10).paragraph_format.space_after = Pt(10)
        elif b.startswith("{{tabel:") or b.startswith("|"):
            if b.startswith("|"):
                blok = [b]
                while i < len(baris) and baris[i].startswith("|"):
                    blok.append(B.ganti_sitasi(baris[i], nomor))
                    i += 1
                sel = [[x.strip() for x in r.strip().strip("|").split("|")] for r in blok]
                sel = [r for r in sel if not all(re.fullmatch(r":?-{3,}:?", x) for x in r)]
                head, rows = sel[0], sel[1:]
            else:
                head, rows = tabel[b[8:-2]]
                head = [B.ganti_sitasi(x, nomor) for x in head]
                rows = [[B.ganti_sitasi(x, nomor) for x in r] for r in rows]
            assert all(len(r) == len(head) for r in rows), head
            B.tabel(doc, head, rows, 9 if len(head) < 8 else 8, lebar_kolom(head, rows), satu_blok=len(rows) <= 14, utuh=True)
            for p in (p for r in doc.tables[-1].rows[-1:] for c in r.cells for p in c.paragraphs):
                p.paragraph_format.keep_with_next = False      # baris terakhir tidak menarik paragraf sesudahnya
            jeda = B.par(doc).paragraph_format
            jeda.line_spacing, jeda.space_after = Pt(8), Pt(0)
        elif re.match(r"\*\*Tabel [\d.]+\*\*", b):
            p = B.par(doc, re.sub(r"\*\*(Tabel [\d.]+)\*\*", r"\1", b), TENGAH, 10)
            p.paragraph_format.keep_with_next, p.paragraph_format.space_before = True, Pt(6)
            p.paragraph_format.space_after = Pt(3)
        elif b.startswith("- ") or re.match(r"\d+\. ", b):
            tanda, sisa = ("•", b[2:]) if b.startswith("- ") else b.split(" ", 1)
            p = B.par(doc, f"{tanda}\t{sisa}")
            pf = p.paragraph_format
            pf.left_indent, pf.first_line_indent, pf.space_after = Cm(0.75), Cm(-0.75), Pt(3)
            pf.tab_stops.add_tab_stop(Cm(0.75))
        else:
            B.par(doc, b).paragraph_format.space_after = Pt(6)


def cek(bab, tabel, pakai):
    semua = "\n".join(t for _, t in bab)
    dipakai = set(re.findall(r"\{\{tabel:(\w+)\}\}", semua))
    tab = "\n".join(" ".join(tabel[k][0] + sum(tabel[k][1], [])) for k in dipakai)
    assert "—" not in semua + tab, "ada em dash"
    assert not re.search(r"\{=|\[TM2\]|GAMBAR BARU|Perlu diperbarui", semua), "penanda kerja tersisa"
    for jenis, pola in (("Tabel", r"^\*\*Tabel ([\d.]+)\.\*\*"), ("Gambar", r"\{\{gambar:[^|]+\|Gambar ([\d.]+)\.")):
        judul = re.findall(pola, semua, re.M)
        rujuk = set(re.findall(jenis + r" (\d+(?:\.\d+)?)", re.sub(pola, "", semua, flags=re.M)))
        assert len(judul) == len(set(judul)), f"nomor {jenis} ganda"
        assert not rujuk - set(judul), f"{jenis} dirujuk tanpa judul: {rujuk - set(judul)}"
        if set(judul) - rujuk:
            print(f"  peringatan: {jenis} tidak dirujuk di teks:", sorted(set(judul) - rujuk))
    print(f"  {len(semua.split())} kata naskah, {len(pakai)} angka model, {len(dipakai)} tabel model")
    return semua + "\n" + tab


def main():
    if "--cepat" not in sys.argv:
        for f in ("angka_fp.py", "gambar_fp.py"):
            subprocess.run([sys.executable, f], cwd=ROOT / "model", check=True)
    model = (ROOT / "model" / "case02_model.py").stat().st_mtime
    for f in ("angka_fp.json", "output_case02.md", "angka_naskah.json"):
        assert (ROOT / "model" / f).stat().st_mtime >= model, f"{f} lebih tua dari case02_model.py"
    bab, tabel, pakai = baca()
    semua = cek(bab, tabel, pakai)
    # tabel sesuai urutan kemunculan, agar nomor sitasi IEEE berurutan
    urut = re.sub(r"\{\{tabel:(\w+)\}\}", lambda m: " ".join(tabel[m.group(1)][0] + sum(tabel[m.group(1)][1], [])), "\n".join(t for _, t in bab))
    asli = B.baris_lampiran
    B.baris_lampiran = lambda: {k: (j, [rapikan(INTERNAL.sub("", x)) for x in v]) for k, (j, v) in asli().items()}
    lamp = " ".join(" ".join(v) for _, v in B.baris_lampiran().values())
    assert "—" not in lamp and "{=" not in lamp, "em dash atau placeholder di lampiran"
    nomor = {}
    for m in B.SITASI.finditer(urut + " " + lamp):
        for k in m.group(1).split(";"):
            k = k.strip().lstrip("@")
            assert k in C.PUSTAKA, f"kunci sitasi tidak ada: {k}"
            nomor.setdefault(k, len(nomor) + 1)
    doc = Document()
    doc.core_properties.title = re.search(r"^# (.+)$", bab[0][1], re.M).group(1)
    doc.core_properties.author = re.sub(r"\^\{\d\}", "", C.PENULIS)
    gaya(doc)
    for k, (_, t) in enumerate(bab):
        isi_bab(doc, t, tabel, nomor, abstrak=k == 0)
    B.bangun_pustaka(doc, nomor)
    B.bangun_lampiran(doc, nomor)
    for t in doc.tables:                       # baris judul: tebal dan berlatar abu-abu
        for c in t.rows[0].cells:
            sh = OxmlElement("w:shd")
            for a, v in (("w:val", "clear"), ("w:color", "auto"), ("w:fill", "EDEDED")):
                sh.set(qn(a), v)
            c._tc.get_or_add_tcPr().append(sh)
            for r in (r for p in c.paragraphs for r in p.runs):
                r.bold = True
    OUT.mkdir(parents=True, exist_ok=True)
    docx, pdf = OUT / f"{NAMA}.docx", OUT / f"{NAMA}.pdf"
    doc.save(docx)
    from docx2pdf import convert
    try:
        convert(str(docx), str(pdf))
    except Exception as e:
        print("peringatan docx2pdf:", type(e).__name__)
    assert pdf.exists() and pdf.stat().st_mtime >= docx.stat().st_mtime, "PDF gagal dibuat"
    import pymupdf
    d = pymupdf.open(pdf)
    prev = OUT / "pratinjau"
    prev.mkdir(exist_ok=True)
    for f in prev.glob("*.png"):
        f.unlink()
    for i, pg in enumerate(d):
        pg.get_pixmap(dpi=80).save(prev / f"hal_{i + 1:02d}.png")
    hp = next(i for i, pg in enumerate(d) if "DAFTAR PUSTAKA" in pg.get_text())
    sisa = re.findall(r".{0,40}(?:putaran ?\d|audit/|gelombang \d|versi EA|output_rm1).{0,40}", " ".join(pg.get_text().replace("\n", " ") for pg in d))
    if sisa:
        print("  peringatan, catatan internal di PDF:", sisa[:8])
    print(f"OK: isi {hp} halaman, total {len(d)}, {len(nomor)} pustaka -> {pdf}")


if __name__ == "__main__":
    main()
