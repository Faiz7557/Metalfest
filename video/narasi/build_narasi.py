"""Tambah suara narator (Kak Mira & Dodi) ke video-distilasi-vakum.mp4.

Alur: naskah.json (teks bubble + detik muncul) -> edge-tts per baris -> video
dipotong per bubble; bila suara lebih panjang dari bubble, frame terakhir bubble
itu ditahan (freeze) sampai suara selesai -> suara ditaruh di timeline baru -> mux.
Hasil jadi sedikit lebih panjang dari video asli, tapi suara tidak pernah tumpuk.

Jalankan dari root repo:  python video/narasi/build_narasi.py
Edit teks/pelafalan: ubah naskah.json atau tabel SAY di bawah, lalu jalankan ulang.
Butuh: pip install edge-tts numpy ; ffmpeg di PATH ; koneksi internet (edge-tts).
"""
import asyncio, hashlib, json, re, subprocess
from pathlib import Path

import edge_tts
import numpy as np

HERE = Path(__file__).parent
SRC = HERE.parent / "video-distilasi-vakum.mp4"
OUT = HERE.parent / "video-distilasi-vakum-narasi.mp4"
CACHE = HERE / "_cache"  # mp3 per baris (di-.gitignore)
SR = 48000
VOICE = {"Kak Mira": "id-ID-GadisNeural", "Dodi": "id-ID-ArdiNeural"}
RATE = 5           # persen, sedikit lebih cepat dari default, tetap enak didengar
LEAD = 0.15        # detik setelah bubble mulai muncul
TAIL = 0.4         # jeda minimal setelah suara sebelum bubble berikutnya

# Pelafalan khusus untuk TTS saja (teks di layar tidak berubah). Urutan penting.
NUM = "nol satu dua tiga".split()
SAY = [
    (r"Cu6Sn5", "C U enam S N lima"), (r"\bH2O\b", "H dua O"), (r"\bCO2e\b", "C O dua ekuivalen"),
    (r"\b([LSG])([0-3])\b", lambda m: f"{m[1]} {NUM[int(m[2])]}"),
    (r"\bB3\b", "B tiga"), (r"\bSn\b", "S N"), (r"\bPb\b", "P B"), (r"\bAg\b", "A G"),
    (r"\bLME\b", "L M E"), (r"\bMIVM\b", "M I V M"), (r"\bEVPPI\b", "E V P P I"),
    (r"\bNPV\b", "N P V"), (r"\bIRR\b", "I R R"), (r"\bNAB\b", "N A B"), (r"\bPCB\b", "P C B"),
    (r"\bWACC\b", "wak"), (r"\bCAPEX\b", "kapeks"), (r"\bOPEX\b", "opeks"), (r"\bCALPHAD\b", "kalfad"),
    (r"\bHP\b", "ha pe"), (r"\bTV\b", "tivi"), (r"\bREMIND\b", "Rimain"),
    (r"\bpayable\b", "peyabel"), (r"\bpayback\b", "pebek"), (r"\bcrude tin\b", "krud tin"),
    (r"\bslime\b", "slaim"), (r"\bbaghouse\b", "beghaus"), (r"\bliquation\b", "likuesyen"),
    (r"\bliquidus\b", "likuidus"), (r"\bdrossing\b", "drosing"), (r"\brecovery\b", "rikaveri"),
    (r"\belektrorefining\b", "elektro rifaining"), (r"\bengineering\b", "enjiniring"),
    (r"\b[Ff]lux\b", "fluks"), (r"\bkg\b", "kilogram"), (r"\bmg\b", "miligram"), (r"%", " persen"),
]


def say(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return text


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


async def tts(text, voice, rate):
    key = hashlib.md5(f"{voice}|{rate}|{text}".encode()).hexdigest()[:12]
    path = CACHE / f"{key}.mp3"
    if not path.exists():
        await edge_tts.Communicate(text, voice, rate=f"{rate:+d}%").save(str(path))
    return decode(path)


def video_len():
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(SRC)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout)


FPS = 30


def fr(t):
    """Bulatkan detik ke grid frame supaya potongan tidak menumpuk drift."""
    return round(t * FPS) / FPS


async def main():
    lines = json.loads((HERE / "naskah.json").read_text(encoding="utf-8"))
    CACHE.mkdir(exist_ok=True)
    seg_dir = CACHE / "seg"
    seg_dir.mkdir(exist_ok=True)
    total = fr(video_len())
    bg = decode(SRC)  # audio asli (pelan), ikut diregangkan bersama video

    # potongan: [0, bubble pertama) apa adanya, lalu satu potongan per bubble
    cuts = [(0.0, fr(lines[0]["start"]), 0.0, None)]
    for i, ln in enumerate(lines):
        a = await tts(say(ln["text"]), VOICE[ln["spk"]], RATE)
        s0 = fr(ln["start"])
        s1 = fr(lines[i + 1]["start"]) if i + 1 < len(lines) else total
        extra = max(0.0, fr(LEAD + len(a) / SR + TAIL - (s1 - s0) + 1 / FPS))
        cuts.append((s0, s1, extra, a))

    voice_parts, bg_parts, concat = [], [], []
    for k, (s0, s1, extra, a) in enumerate(cuts):
        n = int(round((s1 - s0 + extra) * SR))
        v = np.zeros(n, np.float32)
        if a is not None:
            o = int(LEAD * SR)
            v[o:o + len(a)] = a[: n - o]
        b = np.zeros(n, np.float32)
        piece = bg[int(s0 * SR):int(s1 * SR)][:n]
        b[:len(piece)] = piece
        voice_parts.append(v)
        bg_parts.append(b)
        out = seg_dir / f"{k:03d}.mp4"
        vf = f"tpad=stop_mode=clone:stop_duration={extra:.4f}" if extra else "null"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s0:.4f}", "-t", f"{s1 - s0:.4f}", "-i", str(SRC),
                        "-vf", vf, "-an", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p", str(out)], check=True)
        concat.append(f"file '{out.as_posix()}'")
        print(f"{k:3d}/{len(cuts) - 1}  bubble {s1 - s0:4.1f}s  +tahan {extra:4.1f}s", flush=True)

    (seg_dir / "list.txt").write_text("\n".join(concat), encoding="utf-8")
    video_only = CACHE / "video_only.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(seg_dir / "list.txt"),
                    "-c", "copy", str(video_only)], check=True)

    wavs = {}
    for name, parts in (("narasi", voice_parts), ("bg", bg_parts)):
        pcm = (np.clip(np.concatenate(parts), -1, 1) * 32767).astype("<i2").tobytes()
        wavs[name] = CACHE / f"{name}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        str(wavs[name])], input=pcm, check=True)
    # suara narator dinormalisasi ke -16 LUFS, audio asli dipertahankan di bawahnya
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video_only), "-i", str(wavs["narasi"]), "-i", str(wavs["bg"]),
                    "-filter_complex",
                    "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[v];"
                    "[2:a]volume=0.6[b];[b][v]amix=inputs=2:duration=longest:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
                    "-shortest", "-movflags", "+faststart", str(OUT)], check=True)
    added = sum(c[2] for c in cuts)
    print(f"durasi: {total:.1f}s -> {total + added:.1f}s (+{added:.1f}s freeze)")
    print("selesai:", OUT)


if __name__ == "__main__":
    assert say("L2 dan S0, Cu6Sn5 55%") == "L dua dan S nol, C U enam S N lima 55 persen"
    assert fr(1.016) == 1.0 and fr(1.02) == 31 / 30
    asyncio.run(main())
