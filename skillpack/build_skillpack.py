"""Bundle ~/.claude/skills (symlinks dereferenced) + plugin list into one zip with README."""
import json, os, re, sys, zipfile
from datetime import date
from pathlib import Path

HOME = Path.home() / ".claude"
SRC = HOME / "skills"
OUT = Path(sys.argv[1])
SKIP_DIRS = {"node_modules", "__pycache__", ".git", ".venv", "venv"}
TOP_SKIP = {"synced", ".trash"}  # synced = Anthropic built-ins, .trash = deleted


def desc_of(skill_md: Path) -> str:
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return ""
    fm = m.group(1)
    try:
        import yaml
        d = (yaml.safe_load(fm) or {}).get("description", "")
    except Exception:
        dm = re.search(r"^description:\s*(.*)$", fm, re.M)
        d = dm.group(1) if dm else ""
    d = " ".join(str(d).split()).strip("'\"")
    return (d[:180] + "…") if len(d) > 180 else d


def walk(root: Path):
    for dp, dns, fns in os.walk(root, followlinks=True):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for f in fns:
            yield Path(dp) / f


skills = sorted(p for p in SRC.iterdir() if p.is_dir() and p.name not in TOP_SKIP and any(p.iterdir()))
rows, nfiles = [], 0
OUT.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for s in skills:
        md = s / "SKILL.md"
        sub = [md] if md.exists() else sorted(s.rglob("SKILL.md"))
        rows.append((s.name, desc_of(sub[0]) if sub else "(kumpulan sub-skill)"))
        for f in walk(s):
            z.write(f, f"skillpack/skills/{s.name}/{f.relative_to(s).as_posix()}")
            nfiles += 1

    inst = json.loads((HOME / "plugins" / "installed_plugins.json").read_text(encoding="utf-8"))["plugins"]
    mk = json.loads((HOME / "plugins" / "known_marketplaces.json").read_text(encoding="utf-8"))
    plug_lines, mk_used = [], {}
    for pid in sorted(inst):
        name, market = pid.split("@")
        src = (mk.get(market) or {}).get("source", {})
        mk_used[market] = (src.get("source"), src.get("repo") or src.get("url") or src.get("path", "?"))
        plug_lines.append(f"| `{name}` | `{market}` |")
    add_cmds = [f"/plugin marketplace add {loc}" for m, (kind, loc) in sorted(mk_used.items()) if kind != "directory"]
    local = [f"- `{m}` → `{loc}` (folder lokal, tidak portabel)" for m, (kind, loc) in sorted(mk_used.items()) if kind == "directory"]
    inst_cmds = [f"/plugin install {pid}" for pid in sorted(inst)]

    table = "\n".join(f"| `{n}` | {d.replace('|', '/')} |" for n, d in rows)
    nl = "\n"
    readme = f"""# Skillpack Claude Code — {date.today().isoformat()}

Kumpulan seluruh skill yang terinstal di `~/.claude/skills` ({len(rows)} skill, {nfiles} file),
plus daftar plugin marketplace beserta perintah instalnya.

## Isi

```
skillpack/
├── README.md        ← file ini
├── install.ps1      ← salin semua skill ke ~/.claude/skills (Windows)
├── install.sh       ← sama, untuk macOS/Linux/Git Bash
└── skills/<nama>/   ← satu folder per skill (SKILL.md + aset)
```

Yang **tidak** ikut:
- `node_modules/`, `__pycache__/`, `.git/` — jalankan ulang `npm install` di folder skill yang membutuhkannya (mis. `design-dna/scripts`).
- `synced/` — skill bawaan Anthropic yang disinkronkan otomatis oleh aplikasi.
- Plugin marketplace — besar dan bisa diinstal ulang; lihat bagian **Plugin**.

Skill yang berupa symlink (dari `~/.agents/skills`) sudah di-*dereference*: yang dibundel adalah file aslinya.

## Instalasi

Ekstrak zip, lalu dari folder `skillpack/`:

```powershell
powershell -ExecutionPolicy Bypass -File .\\install.ps1
```

```bash
bash install.sh
```

Skill dengan nama yang sudah ada **tidak ditimpa** (dilewati). Hapus dulu foldernya jika ingin memperbarui.
Restart Claude Code setelah instalasi.

## Daftar skill ({len(rows)})

| Skill | Deskripsi |
|---|---|
{table}

## Plugin ({len(inst)})

| Plugin | Marketplace |
|---|---|
{nl.join(plug_lines)}

Pasang ulang di Claude Code (ketik satu per satu). Tambah marketplace dulu:

```
{nl.join(add_cmds)}
```

Lalu instal plugin:

```
{nl.join(inst_cmds)}
```

Marketplace lokal (salin manual foldernya dari mesin asal, lalu `/plugin marketplace add <path>`):
{nl.join(local)}
"""
    z.writestr("skillpack/README.md", readme)
    z.writestr("skillpack/install.ps1", r"""$dst = Join-Path $HOME '.claude\skills'
New-Item -ItemType Directory -Force $dst | Out-Null
Get-ChildItem (Join-Path $PSScriptRoot 'skills') -Directory | ForEach-Object {
  $t = Join-Path $dst $_.Name
  if (Test-Path $t) { Write-Host "skip  $($_.Name) (sudah ada)" }
  else { Copy-Item $_.FullName $t -Recurse; Write-Host "ok    $($_.Name)" }
}
""")
    z.writestr("skillpack/install.sh", """#!/usr/bin/env bash
set -e
dst="$HOME/.claude/skills"; mkdir -p "$dst"
cd "$(dirname "$0")/skills"
for d in */; do d=${d%/}
  if [ -e "$dst/$d" ]; then echo "skip  $d (sudah ada)"; else cp -R "$d" "$dst/$d"; echo "ok    $d"; fi
done
""")
    (OUT.parent / "README.md").write_text(readme, encoding="utf-8")

print(f"{len(rows)} skills, {nfiles} files, {len(inst)} plugins -> {OUT} ({OUT.stat().st_size/1e6:.1f} MB)")
