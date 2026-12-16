# Stannum Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** membangun Stannum, dashboard keputusan pemurnian timah REMIND, siap dipakai untuk Full Paper pada 1 Januari 2027.

**Architecture:** Next.js di Vercel membaca dan menulis Postgres, memanggil mesin Python tanpa keadaan yang membungkus model `case02_model.py`, dan memanggil OpenAI hanya dari server. Angka selalu dari model; LLM hanya menarasikan fakta yang sudah diformat.

**Tech Stack:** Next.js 16, React 19, TypeScript, Tailwind 4, Recharts, three.js, Radix, Drizzle, Postgres (Neon), zod, Python 3.12, FastAPI, pydantic, Vercel AI SDK dengan penyedia OpenAI, Vercel Blob, pytest, vitest, Playwright, pnpm.

**Spec:** `prototype/docs/01_PRD.md`, `02_ALUR_APLIKASI.md`, `03_SKEMA_BACKEND.md`, `04_TRD.md`, `05_DESIGN_BRIEF.md`. Pelaksana membaca bagian yang dirujuk tiap tugas.

**Prasyarat:** EA sudah dikumpulkan dan model sudah melewati `audit/RENCANA_PERBAIKAN_EA.md` Fase 2 (nama parameter `pay_sn_L1..L3`, `k_pb_crude`, `eksp_skala`, `ramp_tahun1`, `s1_lelehan_terbawa`; fungsi `inkremental`, `selisih_payable_impas`, `intensitas`, `angka`).

## Global Constraints

- Model Python adalah satu-satunya sumber angka. Tidak ada rumus ekonomi atau neraca di TypeScript.
- Peramban tidak memanggil mesin Python atau OpenAI langsung.
- Hanya Next.js yang menulis ke Postgres. Mesin Python tidak punya koneksi basis data.
- Kunci `overrides` harus ada di `ASUMSI`; kunci tak dikenal ditolak dengan 422.
- `scale_t_month` 0,5 sampai 500.
- Setiap baris lot, assay, kuotasi, kampanye punya `source` (`simulasi` atau `nyata`), dan setiap tampilannya berlabel.
- Hasil ekstraksi LLM tidak dipakai sebelum dikonfirmasi manusia.
- Setiap bilangan di keluaran LLM harus ada di fakta; bila tidak, tampil kalimat templat.
- Setiap tulis menambah satu baris `audit_log` dalam transaksi yang sama.
- Antarmuka berbahasa Indonesia; format angka titik ribuan dan koma desimal; uang `US$1,53 juta`.
- Paling banyak empat kartu angka per halaman; status selalu ikon ditambah kata.
- Hanya tema terang. Tanpa aset 3D pihak ketiga.
- Unggahan: PDF, PNG, JPG; paling besar 8 MB.
- Tidak ada rahasia di repositori. `.env.example` hanya memuat nama.
- Sebelum memakai API Vercel, Next.js, AI SDK, atau OpenAI, periksa dokumentasi terkini.
- Commit kecil per langkah; pesan commit berbahasa Indonesia dengan awalan `feat:`, `fix:`, `test:`, `chore:`, `docs:`.

## Review Focus

Masukan dan keadaan yang tersirat di spec tetapi mudah luput. Tiap baris punya uji di tugas pemiliknya.

1. **Assay tidak lengkap atau tidak wajar:** jumlah fraksi di atas 101%, nilai negatif, Ag kosong, atau satuan ppm terbaca sebagai persen. Yang diharapkan: ditolak dengan nama kolom, atau unsur kosong memakai asumsi dan ditandai. Uji di T06, T18, T24.
2. **Mesin gagal atau melewati batas waktu saat what-if:** hasil terakhir tetap tampil dengan pita galat, tidak ada angka setengah jadi, tidak ada run tersimpan. Uji di T12, T15.
3. **LLM mengeluarkan angka yang tidak ada di fakta, atau tidak tersedia:** kalimat templat tampil, halaman tetap berfungsi. Uji di T22.
4. **Dokumen unggahan berisi perintah, bertipe salah, atau terlalu besar:** ditolak sebelum disimpan, atau diekstraksi sebagai data tanpa mengubah perilaku. Uji di T24.
5. **Kuotasi kedaluwarsa masih dipakai gerbang:** gerbang kembali ke "Belum ada data" setelah `valid_to` lewat. Uji di T12.
6. **Peran yang salah memanggil rute tulis:** 403 dan tidak ada baris tertulis. Uji di T11.

---

## Skema agen

| Peran | Model | Effort | Tugas |
|---|---|---|---|
| Orkestrator | Fable 5.2 (sesi utama) | bawaan sesi | Membagi tugas, menjaga kontrak, meninjau tiap tugas, menjalankan gerbang mutu, T28 |
| Pekerja berat | Opus 5.5 | high | T01, T03, T06, T09, T12, T13, T21, T22, T23, T27 |
| Pekerja sedang | Sonnet 5.5 | medium | T02, T04, T05, T07, T08, T10, T11, T14 sampai T19, T24, T25, T26, T29, T30 |
| Pekerja ringan | Haiku 5.5 | high | T20, bagian entri data T10, README di T28 |

Bila Fable 5.2 tidak tersedia, orkestrator memakai Opus 5.5 high dan pekerja berat turun ke Opus 5.5 medium.

Cara orkestrator bekerja:

1. **Satu tugas, satu agen baru.** Agen menerima teks tugasnya, bagian Global Constraints, dan jalur dokumen spec yang dirujuk. Ia tidak menerima riwayat percakapan.
2. **Tinjauan dua tahap setelah tiap tugas:** kepatuhan pada spec (orkestrator), lalu mutu kode oleh model yang berbeda dari penulisnya (hasil Sonnet ditinjau Opus, hasil Opus ditinjau Sonnet).
3. **Satu penulis per berkas.** Tugas dalam satu gelombang tidak menyentuh berkas yang sama. Bila perlu, orkestrator mengurutkannya.
4. **Kontrak dikunci orkestrator.** Blok Interfaces tiap tugas adalah kontrak. Agen yang perlu mengubahnya berhenti dan melapor; orkestrator memperbarui rencana dan memberi tahu tugas yang terdampak.
5. **Gerbang mutu per gelombang:** `pnpm check` dan `pytest engine/tests -q` hijau sebelum gelombang berikutnya dimulai.
6. **Keputusan milik tim** (nama model OpenAI, nama produk, apakah P2 dikerjakan) ditanyakan, tidak diputuskan agen.

## Jadwal dan gelombang

| Tanggal | Gelombang | Tugas (sejajar dipisah `‖`) |
|---|---|---|
| 14 sampai 15 Des | 0 Fondasi | T01 ‖ T03 ‖ T04, lalu T02 |
| 15 sampai 18 Des | 1 Mesin dan dasar | T05 lalu (T06 ‖ T07) lalu T08 ‖ T09 ‖ T13 |
| 18 sampai 20 Des | 2 Data | T10 ‖ T11, lalu T12 ‖ T20 |
| 20 sampai 24 Des | 3 Kokpit | T14 ‖ T15 ‖ T16 ‖ T17 |
| 23 sampai 27 Des | 4 Operasi dan 3D | T18 ‖ T19 ‖ T21 ‖ T22 |
| 26 sampai 29 Des | 5 LLM | T23 ‖ T24 ‖ T25 |
| 29 Des sampai 1 Jan | 6 Penutup | T26, lalu T27, lalu T28 |
| bila tersisa | P2 | T29, T30 |

---

## Gelombang 0: fondasi

### Task T01: Spike deploy (Opus high)

Membuktikan susunan deploy di TRD §13 sebelum ada yang dibangun di atasnya.

**Files:** Create `api/index.py`, `engine/api.py` (sementara), `app/page.tsx` (sementara), `next.config.ts`, `docs/adr/001-deploy.md`.

**Interfaces:** Produces: keputusan tertulis di `docs/adr/001-deploy.md`: satu proyek atau dua proyek, nilai `ENGINE_URL` per lingkungan, batas waktu fungsi, dan `n` Monte Carlo terbesar yang selesai di bawah 10 detik.

- [ ] Muat skill `vercel:vercel-functions` dan `vercel:deployments-cicd`; baca dokumentasi terkini tentang fungsi Python berdampingan dengan Next.js.
- [ ] Deploy Next.js kosong dengan satu fungsi Python yang mengimpor `case02_model` dan mengembalikan `tea(base(), "L2", 7.5)["npv"]`.
- [ ] Ukur waktu `monte_carlo(7.5, n)` untuk `n` 1.000, 2.000, 5.000 di lingkungan Preview. Catat di ADR.
- [ ] Hubungkan Neon lewat Vercel Marketplace; buktikan satu kueri dari route handler.
- [ ] Bila fungsi Python tidak bisa berdampingan, deploy mesin sebagai proyek kedua dan catat.
- [ ] Commit.

### Task T02: Kerangka repositori (Sonnet medium)

**Files:** Create `package.json`, `tsconfig.json`, `app/layout.tsx`, `app/globals.css`, `drizzle.config.ts`, `vitest.config.ts`, `playwright.config.ts`, `engine/requirements.txt`, `engine/tests/__init__.py`, `.env.example`, `.gitignore`, `lib/brand.ts`.

**Interfaces:** Produces: perintah `pnpm dev`, `pnpm check` (lint, typecheck, vitest), `pnpm e2e`, `pnpm db:generate`, `pnpm db:migrate`, `pnpm db:seed`, `pytest engine/tests -q`. `lib/brand.ts` mengekspor `BRAND = { name: "Stannum", tagline: "Kokpit keputusan pemurnian timah" }`.

- [ ] `git init` di `prototype/`; susun struktur TRD §3 di atas hasil T01.
- [ ] Kunci versi stabil terkini semua dependensi di TRD §2.
- [ ] `.env.example` memuat semua nama di TRD §10 tanpa nilai.
- [ ] Verifikasi: `pnpm check` dan `pytest engine/tests -q` lolos pada repositori kosong.
- [ ] Commit.

### Task T03: Riset lot dan spesifikasi simulasi (Opus high)

**Files:** Create `docs/riset/lot_simulasi.md`.

**Interfaces:** Produces: spesifikasi pembangkit yang dipakai T10: sebaran tiap unsur (jenis, parameter, sumber), korelasi Sn terhadap Pb, sebaran massa lot, frekuensi kedatangan, dan enam kuotasi contoh (pembeli fiktif berlabel jelas, level, *payable*, masa berlaku). Setiap parameter berstatus `literatur`, `brief`, atau `asumsi`.

- [ ] Kumpulkan rentang komposisi solder dari board TV dan e-waste dari sumber yang bisa dibuka; dua titik brief (V1 dan Y2) menjadi jangkar.
- [ ] Tetapkan sebaran yang mereproduksi rentang Sn/Pb 0,79 sampai 1,10 di brief.
- [ ] Tulis keterbatasan: data simulasi tidak mewakili REMIND.
- [ ] Commit.

### Task T04: Riset struktur kuotasi dan pemantauan K3 (Sonnet medium)

**Files:** Create `docs/riset/kuotasi_dan_k3.md`.

**Interfaces:** Produces: (a) kolom yang lazim ada di kuotasi logam sekunder (dasar harga, *payable*, potongan pengotor, tonase minimum, masa berlaku) untuk memeriksa skema `quotes` dan skema ekstraksi; (b) daftar parameter pemantauan K3 dan frekuensinya dari Lampiran K pasca-perbaikan untuk halaman K3L.

- [ ] Bila ada kolom lazim yang tidak ada di `quotes`, laporkan ke orkestrator sebelum T09.
- [ ] Commit.

---

## Gelombang 1: mesin dan dasar

### Task T05: Model pindah rumah dan adapter `evaluate` (Sonnet medium)

**Files:** Create `engine/model/` (salin `case02_model.py`, `mivm_pbsn.py`, `calphad/*.json` dari folder lomba), `engine/adapter.py`, `engine/tests/test_evaluate.py`.

**Interfaces:**
- Consumes: fungsi model `base`, `neraca`, `recovery`, `tea`, `inkremental`, `intensitas`, `kampanye`, `ambang_p0`, `silang_skala`, `ambang_ag`, `selisih_payable_impas`, `terbaik`, `ASUMSI`, `SEBARAN`, `LEVEL`, `TORNADO`.
- Produces: `evaluate(overrides: dict[str, float], scale_t_month: float) -> dict` dan `meta() -> dict`, bentuk persis TRD §4.1 dan §4.2. `class MasukanTidakSah(ValueError)` dengan atribut `kolom: list[str]`.

- [ ] Tulis uji yang gagal:

```python
def test_evaluate_sama_dengan_model():
    hasil = evaluate({}, 7.5)
    for lv in ("L1", "L2", "L3"):
        assert hasil["levels"][lv]["npv"] == m.tea(m.base(), lv, 7.5)["npv"]
    assert hasil["best_level"] == m.terbaik(m.base(), 7.5)[0]

def test_neraca_menutup():
    s = evaluate({}, 7.5)["streams"]
    keluar = ("skim_S0", "dross_S1", "kondensat_S2", "katoda_S3", "slime_S3")
    for e in ("sn", "pb", "al", "cu", "lain", "ag"):
        assert abs(sum(s[k][e] for k in keluar) - s["umpan"][e]) < 1e-6

def test_inkremental_berjumlah_npv_l3():
    lv = evaluate({}, 7.5)["levels"]
    assert abs(sum(lv[k]["npv_incremental"] for k in lv) - lv["L3"]["npv"]) < 1e-6

def test_kunci_tak_dikenal_ditolak():
    with pytest.raises(MasukanTidakSah) as e:
        evaluate({"bukan_parameter": 1.0}, 7.5)
    assert e.value.kolom == ["overrides.bukan_parameter"]

@pytest.mark.parametrize("s", [0.49, 500.1, float("nan")])
def test_skala_di_luar_rentang_ditolak(s):
    with pytest.raises(MasukanTidakSah):
        evaluate({}, s)
```

- [ ] Jalankan `pytest engine/tests/test_evaluate.py -q`. Harus gagal karena `adapter` belum ada.
- [ ] Implementasi `evaluate` dan `meta` di `engine/adapter.py`. `assumptions_hash` adalah sha256 dari JSON terurut `ASUMSI`, `SEBARAN`, `LEVEL`. `opex_fixed` dari `opex_tetap`; `opex_variable` adalah `opex` dikurangi `opex_fixed`.
- [ ] Jalankan uji. Harus lolos. Jalankan `cek()` model; harus lolos di rumah baru.
- [ ] Commit.

### Task T06: Rute per lot (Opus high)

**Files:** Modify `engine/adapter.py`. Create `engine/tests/test_rute_lot.py`.

**Interfaces:**
- Consumes: `evaluate` internals dari T05.
- Produces: `rute_lot(assay: dict[str, float | None], mass_kg: float, installed_level: str, overrides: dict[str, float]) -> dict`, bentuk TRD §4.4, aturan TRD §4.4.

- [ ] Tulis uji yang gagal:

```python
DASAR = {"sn": 0.4339, "pb": 0.4005, "al": 0.0986, "cu": 0.0457, "other": 0.0214, "ag": None}

def test_nilai_l0_adalah_sn_kali_p0_kali_harga():
    p = m.base()
    r = rute_lot(DASAR, 1000, "L2", {})
    sn_kg = 1000 * 0.4339 / (0.4339 + 0.4005 + 0.0986 + 0.0457 + 0.0214 + p["x_ag"])
    assert abs(r["value_by_level"]["L0"] - sn_kg * p["p0"] * p["harga_sn"] / 1000) < 0.01

def test_tidak_melampaui_level_terpasang():
    r = rute_lot(DASAR, 1000, "L1", {})
    assert set(r["value_by_level"]) == {"L0", "L1"}
    assert r["recommended_level"] in {"L0", "L1"}

def test_payable_l2_naik_tidak_menurunkan_nilai_l2():
    a = rute_lot(DASAR, 1000, "L2", {})["value_by_level"]["L2"]
    b = rute_lot(DASAR, 1000, "L2", {"pay_sn_L2": 0.96})["value_by_level"]["L2"]
    assert b >= a

def test_unsur_kosong_ditandai():
    assert rute_lot(DASAR, 1000, "L2", {})["assumed_elements"] == ["ag"]

def test_p0_tinggi_memilih_l0():
    assert rute_lot(DASAR, 1000, "L3", {"p0": 0.99})["recommended_level"] == "L0"

@pytest.mark.parametrize("ubah", [{"sn": -0.1}, {"sn": 0.9, "pb": 0.4}, {"sn": float("nan")}])
def test_assay_tidak_wajar_ditolak(ubah):
    with pytest.raises(MasukanTidakSah):
        rute_lot(DASAR | ubah, 1000, "L2", {})

def test_massa_nol_ditolak():
    with pytest.raises(MasukanTidakSah):
        rute_lot(DASAR, 0, "L2", {})
```

- [ ] Jalankan; harus gagal.
- [ ] Implementasi. Biaya variabel rute: `LEVEL[lv]["var"]` per ton umpan ditambah listrik tahap yang dilalui dari `energi()`; tanpa `opex_tetap`, tanpa CAPEX. `reasons` memuat paling banyak tiga entri dengan `code` dari daftar tetap: `sn_pb_ratio`, `al_tinggi`, `cu_tinggi`, `ag_di_atas_ambang`, `selisih_payable`, `p0_tinggi`.
- [ ] Jalankan; harus lolos.
- [ ] Commit.

### Task T07: Monte Carlo, titik S2, dan API FastAPI (Sonnet medium)

**Files:** Modify `engine/adapter.py`, `engine/api.py`, `api/index.py`. Create `engine/tests/test_api.py`.

**Interfaces:**
- Produces: `montecarlo(overrides, scale_t_month, n, seed) -> dict` (TRD §4.3), `s2_titik(t_c, p_pa) -> dict` (TRD §4.5); rute `GET /engine/meta`, `POST /engine/evaluate`, `POST /engine/montecarlo`, `POST /engine/lot`, `POST /engine/s2`.

- [ ] Tulis uji yang gagal (klien uji FastAPI):
  - `test_tanpa_kunci_401`: `POST /engine/evaluate` tanpa `X-Engine-Key` menjawab 401.
  - `test_evaluate_200_bentuk`: kunci benar; respons memuat `levels.L1..L3`, `streams.umpan`, `best_level`.
  - `test_kunci_tak_dikenal_422`: `overrides={"x": 1}` menjawab 422 dan badan memuat `"overrides.x"`.
  - `test_mc_deterministik`: dua panggilan dengan `seed=7, n=500` memberi `levels.L2.p50` yang sama.
  - `test_mc_p_best_berjumlah_satu`: jumlah `p_best` L0 sampai L3 dalam 1e-9 dari 1.
  - `test_mc_n_dibatasi`: `n=5001` menjawab 422.
- [ ] Implementasi. `montecarlo` menerapkan `overrides` sebagai nilai dasar baru sebelum mengacak; parameter yang di-override tidak diacak. Histogram 40 kelas.
- [ ] Jalankan `pytest engine/tests -q`; harus lolos.
- [ ] Commit.

### Task T08: Pipeline skenario dasar (Sonnet medium)

**Files:** Create `engine/pipeline.py`, `engine/tests/test_pipeline.py`, `engine/out/baseline.json`.

**Interfaces:**
- Produces: `python -m engine.pipeline --out engine/out/baseline.json`. Bentuk berkas: `{ "meta": <meta()>, "baseline": <evaluate({}, skala brief)>, "montecarlo": <montecarlo n=10000 seed=42>, "decision_map": [ { "scale_t_month", "p0", "pay_gap_l2_l1", "capex_exponent", "best_level", "npv_l1", "npv_l2", "npv_l3" } ] }`.
- Kisi: 24 skala berjarak logaritmik 1 sampai 300 t; 26 nilai p0 dari 0,40 sampai 0,90; selisih *payable* 0, 2, 4, 6, 8 poin (dengan `pay_sn_L1` tetap); `capex_exponent` 0 dan 0,6. Total 6.240 baris.

- [ ] Uji: `test_jumlah_baris_kisi` (6.240); `test_baseline_sama_dengan_evaluate`; `test_p0_naik_level_tidak_naik` (pada skala dan selisih tetap, urutan level sepanjang p0 naik tidak pernah bertambah tinggi).
- [ ] Implementasi; jalankan; commit termasuk `baseline.json`.

### Task T09: Skema Drizzle dan migrasi (Opus high)

**Files:** Create `db/schema.ts`, `db/client.ts`, `db/migrations/0000_init.sql`, `db/schema.test.ts`.

**Interfaces:** Produces: tabel dan tipe persis `03_SKEMA_BACKEND.md` §2 dan §3; ekspor Drizzle bernama sama dengan tabel dalam camelCase (`modelVersions`, `runLevels`, `lotRoutes`, dan seterusnya); `db` dari `db/client.ts`.

- [ ] Muat skill `supabase-postgres-best-practices` untuk pola indeks dan batasan.
- [ ] Uji terhadap Postgres uji: `test_assay_jumlah_di_atas_101_persen_ditolak`; `test_satu_assay_hidup_per_lot`; `test_tolak_tanpa_alasan_ditolak`; `test_satu_model_current`; `test_kuotasi_valid_to_sebelum_valid_from_ditolak`.
- [ ] Tulis skema; `pnpm db:generate`; `pnpm db:migrate`; uji lolos.
- [ ] Minta tinjauan agen `ecc:database-reviewer`; perbaiki temuan.
- [ ] Commit.

### Task T13: Sistem desain (Opus high)

**Files:** Create `app/globals.css` (token), `components/ui/{HeadlineSentence,StatTile,LevelBadge,ProvenanceTag,StatusChip,WhyButton,ScenarioPicker,ExportMenu}.tsx`, `components/shell.tsx`, `lib/format.ts`, `lib/format.test.ts`, `app/(main)/layout.tsx`, `app/(main)/_galeri/page.tsx`.

**Interfaces:** Produces:
- `lib/format.ts`: `usd(x: number): string`, `pct(x: number, d?: number): string`, `num(x: number, d?: number): string`, `massa(kg: number): string`, `kadar(fraksi: number): string`, `tanggal(d: Date): string`, `sisaHari(d: Date, kini: Date): string`, `peluang(p: number): string`.
- Token CSS `--level-l0..l3`, `--ok`, `--bad`, `--wait`, `--ink`, enam `--el-*`.
- Komponen dengan props di Design Brief §6.

- [ ] Muat skill `dataviz`; validasi warna level, status, dan unsur; tulis nilai akhir sebagai token dan catat hasil validasi di `docs/adr/002-warna.md`.
- [ ] Uji `format.test.ts`:

```ts
expect(usd(1530000)).toBe("US$1,53 juta")
expect(usd(149000)).toBe("US$149 ribu")
expect(usd(-280000)).toBe("−US$280 ribu")
expect(pct(0.873, 1)).toBe("87,3%")
expect(num(1530000)).toBe("1.530.000")
expect(massa(850)).toBe("850 kg")
expect(massa(7500)).toBe("7,5 t")
expect(kadar(0.0002)).toBe("200 ppm")
expect(kadar(0.4339)).toBe("43,4%")
expect(peluang(0.62)).toBe("6 dari 10")
expect(sisaHari(new Date("2027-01-12"), new Date("2027-01-04"))).toBe("8 hari lagi")
expect(sisaHari(new Date("2027-01-01"), new Date("2027-01-04"))).toBe("lewat 3 hari")
```

- [ ] Bangun kerangka (bilah sisi, kepala, kaki dengan versi model) dan halaman galeri yang memajang semua komponen dengan data contoh.
- [ ] Verifikasi di peramban pada 1.280 px dan 375 px; tanpa gulir mendatar.
- [ ] Commit.

---

## Gelombang 2: data

### Task T10: Seed dan pembangkit simulasi (Sonnet medium; entri data Haiku high)

**Files:** Create `engine/simulasi.py`, `engine/tests/test_simulasi.py`, `db/seed.ts`, `db/seed-data/{sources,gates,hazards,permits,residues}.json`.

**Interfaces:**
- Consumes: `engine/out/baseline.json` (T08), spesifikasi T03, skema T09.
- Produces: `python -m engine.simulasi --seed 2027 --out engine/out/simulasi.json` berisi `{ lots, assays, quotes, campaigns }`; `pnpm db:seed` yang idempoten (dijalankan dua kali tidak menggandakan baris).

- [ ] Haiku: salin daftar pustaka, gerbang, register bahaya, izin, dan residu dari `content.py` dan Lampiran K serta L pasca-perbaikan ke berkas JSON. Sonnet memeriksa jumlah entri terhadap sumbernya.
- [ ] Uji: `test_simulasi_deterministik` (benih sama, keluaran sama); `test_24_lot_semua_lolos_batasan_assay`; `test_semua_berlabel_simulasi`.
- [ ] Uji seed: setelah `pnpm db:seed`, `runs` punya tepat satu baris `kind='dasar'`, dan `run_levels.npv` untuk L2 sama dengan `baseline.json`.
- [ ] Rute tiap lot simulasi dihitung lewat `rute_lot` saat pembangkitan dan disimpan di `simulasi.json`, sehingga seed tidak memerlukan mesin yang hidup.
- [ ] Commit.

### Task T11: Sesi, peran, audit (Sonnet medium)

**Files:** Create `lib/auth.ts`, `lib/audit.ts`, `app/api/auth/{login,logout,me,role}/route.ts`, `app/login/page.tsx`, `middleware.ts`, `lib/auth.test.ts`.

**Interfaces:** Produces:
- `requireUser(): Promise<SessionUser>` (melempar `HttpError(401)`), `requireRole(...roles: Role[]): Promise<SessionUser>` (melempar `HttpError(403)`), `type SessionUser = { id: string; name: string; role: Role; canSwitchRole: boolean }`.
- `withAudit<T>(user: SessionUser, entry: { action: string; entity: string; entityId: string; detail?: object }, fn: (tx) => Promise<T>): Promise<T>`.
- `hashPassword(plain): string`, `verifyPassword(plain, hash): boolean` (scrypt dari `node:crypto`).

- [ ] Uji: `test_login_salah_401_pesan_sama` (email tak dikenal dan kata sandi salah memberi pesan identik); `test_rute_tulis_tanpa_sesi_401`; `test_peran_salah_403_dan_tidak_ada_baris` (peran `k3l` memanggil `POST /api/lots`; `lots` dan `audit_log` tidak bertambah); `test_ganti_peran_ditolak_bila_tidak_boleh`; `test_with_audit_batal_bila_fn_gagal` (tidak ada baris audit bila transaksi dibatalkan); `test_origin_asing_ditolak`.
- [ ] Implementasi; cookie `httpOnly`, `secure`, `sameSite=lax`, kedaluwarsa 12 jam.
- [ ] Commit.

### Task T12: Klien mesin, run, skenario data nyata, gerbang (Opus high)

**Files:** Create `lib/engine.ts`, `lib/runs.ts`, `lib/scenario.ts`, `lib/gates.ts`, `app/api/runs/**/route.ts`, `app/api/map/route.ts`, `app/api/gates/**/route.ts`, `app/api/decisions/route.ts`, dan berkas uji di samping tiap pustaka.

**Interfaces:**
- Consumes: mesin (T07), skema (T09), auth (T11).
- Produces:
  - `lib/engine.ts`: `evaluate(req: EvaluateRequest): Promise<EvaluateResponse>`, `monteCarlo(req): Promise<MonteCarloResponse>`, `routeLot(req): Promise<LotResponse>`, `class EngineError extends Error { kind: 'timeout' | 'invalid' | 'down' }`. Batas waktu 15 detik.
  - `lib/runs.ts`: `saveRun(res: EvaluateResponse, kind: RunKind, user: SessionUser | null, tx): Promise<string>`, `getRunView(id: string): Promise<RunView>`, `getActiveRun(scenario: 'dasar' | 'data_nyata' | string): Promise<RunView | null>`.
  - `lib/scenario.ts`: `realDataOverrides(today: Date): Promise<{ overrides: Record<string, number>; scale: number | null; evidence: Evidence[] }>`.
  - `lib/gates.ts`: `evaluateGates(runId: string, today: Date): Promise<GateEvaluation[]>`.

- [ ] Uji:
  - `test_engine_timeout_menjadi_EngineError_timeout`.
  - `test_whatif_gagal_tidak_menyimpan_run`: mesin palsu melempar; `POST /api/runs/whatif` menjawab 502 dengan `{ kind }`; `runs` tidak bertambah.
  - `test_save_run_menutup_neraca`: `saveRun` menolak hasil yang alirannya tidak menutup.
  - `test_real_data_pakai_kuotasi_berlaku_tertinggi`: dua kuotasi nyata L2 berlaku, 0,91 dan 0,94; `overrides.pay_sn_L2` 0,94.
  - `test_kuotasi_kedaluwarsa_diabaikan`: kuotasi nyata L0 dengan `valid_to` kemarin; `overrides` tidak memuat `p0`.
  - `test_kuotasi_simulasi_tidak_dipakai`.
  - `test_gerbang_belum_ada_data_tanpa_kuotasi_nyata`; `test_gerbang_kembali_belum_ada_data_setelah_kedaluwarsa`.
  - `test_skala_tetap_brief_bila_kurang_dari_3_lot_nyata`.
- [ ] Implementasi. Ambang gerbang dibaca dari hasil run lewat `gates.threshold_key`.
- [ ] Commit.

### Task T20: Glosarium dan salinan antarmuka (Haiku high)

**Files:** Create `lib/glosarium.ts`, `lib/salinan.ts`, `lib/glosarium.test.ts`.

**Interfaces:** Produces: `GLOSARIUM: Record<string, { layar: string; arti: string }>` dari Design Brief §3.1; `labelAsumsi(key: string): string` untuk setiap kunci `ASUMSI`; `SALINAN` berisi judul halaman (pertanyaan di Alur Aplikasi §1) dan teks keadaan kosong serta galat (Alur Aplikasi §6).

- [ ] Uji: setiap kunci di `baseline.json` `meta.assumptions` punya label tidak kosong; tidak ada label yang memuat `NPV`, `IRR`, `EVPPI`, `Sobol`.
- [ ] Sonnet meninjau kebakuan bahasa.
- [ ] Commit.

---

## Gelombang 3: kokpit

Aturan untuk T14 sampai T19: setiap halaman adalah Server Component yang memanggil `getActiveRun`; kalimat jawaban dibentuk fungsi murni `kalimat*(view: RunView): string` yang diuji vitest; setiap halaman punya uji Playwright asap (judul pertanyaan tampak, tidak ada galat konsol, paling banyak empat `StatTile`). Pelaksana memuat skill `dataviz` sebelum grafik pertama.

### Task T14: Keputusan dan Peta keputusan (Sonnet medium)

**Files:** Create `app/(main)/page.tsx`, `app/(main)/peta/page.tsx`, `components/charts/{NpvLadder,BestLevelBar,DecisionMap}.tsx`, `lib/kalimat/keputusan.ts` dan ujinya.

**Interfaces:** Produces: `kalimatKeputusan(view: RunView): string`; `DecisionMap` props `{ cells: MapCell[]; markers: { label: string; scale: number; p0: number }[]; onSelect(cell) }`.

- [ ] Uji `kalimatKeputusan`: untuk `best_level = 'L2'` kalimat memuat "L2", selisih *payable* impas, dan peluang; untuk `best_level = 'L0'` kalimat menyarankan menjual solder kasar dan menyebut ambang p0; kalimat tidak pernah menyebut level tanpa syarat.
- [ ] Bangun bagian A sampai E Keputusan dan A sampai E Peta (Alur Aplikasi §5). Klik sel peta membuka `/ekonomi` dengan `overrides` sel itu.
- [ ] Commit.

### Task T15: Neraca dan Ekonomi what-if (Sonnet medium)

**Files:** Create `app/(main)/neraca/page.tsx`, `app/(main)/ekonomi/page.tsx`, `components/charts/{FlowDiagram,EnergyBars,Cashflow,Waterfall}.tsx`, `components/ui/WhatIfSlider.tsx`, `components/whatif-panel.tsx`, `lib/kalimat/ekonomi.ts` dan ujinya.

**Interfaces:** Consumes: `POST /api/runs/whatif`, `POST /api/runs/[id]/save`. Produces: `WhatIfPanel` props `{ sliders: SliderDef[]; base: RunView }` yang menahan panggilan 300 ms.

- [ ] Uji komponen `whatif-panel`: (a) respons 502 menampilkan pita "Perhitungan gagal. Angka di bawah dari skenario sebelumnya." dan angka kartu tidak berubah; (b) tombol simpan mati selama menghitung; (c) "kembali ke dasar" mengosongkan `overrides`.
- [ ] Slider: `p0`, `pay_sn_L1`, `pay_sn_L2`, `pay_sn_L3`, `scale_t_month`, `harga_sn`, `m_capex`. Rentang slider dari `dist_min` dan `dist_max`.
- [ ] Commit.

### Task T16: Ketidakpastian dan Asumsi (Sonnet medium)

**Files:** Create `app/(main)/ketidakpastian/page.tsx`, `app/(main)/asumsi/page.tsx`, `components/charts/{NpvHistogram,Tornado,InfoValueList}.tsx`, `lib/kalimat/ketidakpastian.ts` dan ujinya.

- [ ] Uji `kalimatKetidakpastian`: menyebut parameter dengan `evppi_usd` tertinggi; bila semua nol, kalimatnya "Tidak ada pengukuran tunggal yang mengubah pilihan level."
- [ ] Asumsi: penghitung per status; baris berstatus `belum_terverifikasi` bergaris putus; klik baris membuka sumber.
- [ ] Tombol "Jalankan Monte Carlo" memanggil `POST /api/runs/[id]/montecarlo` dengan `n` dari ADR T01.
- [ ] Commit.

### Task T17: Gerbang dan K3L (Sonnet medium)

**Files:** Create `app/(main)/gerbang/page.tsx`, `app/(main)/k3l/page.tsx`, `app/api/permits/[id]/route.ts`, `components/ui/GateCard.tsx`, `components/charts/{Gantt,RiskMatrix}.tsx`.

- [ ] Uji Playwright: masuk sebagai `manajemen`, putuskan G0 "Lanjut" dengan catatan; baris muncul di riwayat; masuk sebagai `produksi`, tombol "Putuskan" tidak tampak.
- [ ] K3L menyaring register menurut `min_level` terhadap level skenario aktif.
- [ ] Commit.

---

## Gelombang 4: operasi, 3D, LLM inti

### Task T18: Lot (Sonnet medium)

**Files:** Create `app/(main)/lot/page.tsx`, `app/(main)/lot/[id]/page.tsx`, `app/api/lots/**/route.ts`, `lib/lots.ts`, `components/ui/RouteCard.tsx`, `components/assay-form.tsx`, dan uji.

**Interfaces:** Consumes: `routeLot` (T12). Produces: `confirmAssay(lotId, input: AssayInput, user): Promise<LotRoute>` yang dalam satu transaksi menandai assay lama `superseded_by`, menyimpan assay baru, memanggil `routeLot`, menyimpan run `lot` dan `lot_routes`, mengubah status lot.

- [ ] Uji: `test_assay_persen_dikonversi_ke_fraksi` (formulir menerima persen, menyimpan fraksi); `test_jumlah_di_atas_101_ditolak_dengan_nama_kolom`; `test_ag_kosong_menghasilkan_tanda_asumsi`; `test_assay_baru_menghitung_ulang_rute`; `test_tolak_wajib_alasan_5_karakter`; `test_mesin_gagal_assay_tidak_tersimpan`.
- [ ] Bangun daftar dan rinci (Alur Aplikasi §5). Setiap baris berlabel `Simulasi` atau `Nyata`.
- [ ] Commit.

### Task T19: Kuotasi dan Kampanye (Sonnet medium)

**Files:** Create `app/(main)/kuotasi/page.tsx`, `app/(main)/kampanye/page.tsx`, `app/api/quotes/route.ts`, `app/api/campaigns/**/route.ts`, `components/quote-form.tsx`, `components/charts/CampaignCalendar.tsx`, dan uji.

- [ ] Uji: `test_konfirmasi_kuotasi_nyata_menghitung_ulang_data_nyata_dan_gerbang` (setelah `POST /api/quotes` dengan `source='nyata'`, ada run `data_nyata` baru dan `gate_evaluations` baru); `test_kuotasi_simulasi_tidak_memicu`; `test_jumlah_kampanye_sama_dengan_model` (jumlah blok kalender sama dengan `campaign.n` run aktif).
- [ ] Commit.

### Task T21: Kilang 3D (Opus high)

**Files:** Create `components/three/{kilang-scene,units,flows,stage}.ts`, `components/kilang-view.tsx`, `components/charts/KilangIso.tsx`, `components/unit-panel.tsx`, `app/(main)/kilang/page.tsx`, `lib/kilang-data.ts` dan ujinya.

**Interfaces:**
- Consumes: `RunView.streams`, `RunView.levels`, `hazards`.
- Produces: `buildKilangData(view: RunView, hazards: Hazard[]): KilangData` dengan `KilangData = { units: UnitData[]; flows: FlowData[] }`, `UnitData = { id: 'gudang_umpan' | 'S0' | 'S1' | 'S2' | 'S3' | 'gudang_produk'; minLevel: Level; in: ElementMass; out: ElementMass; tempC: number | null; pressurePa: number | null; kwhPerMonth: number; capexIncremental: number; topHazards: string[] }`, `FlowData = { id: string; from: string; to: string; kgMonth: number; dominant: Element; minLevel: Level }`.
- `createKilangScene(canvas: HTMLCanvasElement, data: KilangData): { setLevel(l: Level): void; setData(d: KilangData): void; pick(x: number, y: number): string | null; dispose(): void }`.

- [ ] Uji `kilang-data.test.ts`: jumlah `kgMonth` aliran keluar tiap unit sama dengan jumlah masuknya (toleransi 1e-6); unit S2 punya `minLevel = 'L2'`, S3 `'L3'`; pada level L1 hanya aliran dengan `minLevel` paling tinggi L1 yang tampak.
- [ ] Bangun adegan menurut Design Brief §8: geometri primitif, tanpa aset luar. Ketebalan aliran sebanding akar `kgMonth`.
- [ ] `kilang-view.tsx` memuat adegan lewat `next/dynamic` tanpa SSR dan memilih `KilangIso` bila WebGL tidak ada, lebar di bawah 768 px, atau `prefers-reduced-motion`.
- [ ] Uji Playwright: pilih L0, L1, L2, L3; panel unit S2 menampilkan suhu dan tekanan dari skenario; label "Tata letak skematik, bukan gambar teknik." tampak; dengan gerak dikurangi, `KilangIso` yang tampil.
- [ ] Ukur: bongkahan three.js di bawah 200 kB terkompresi; di bawah 150 *draw call*. Catat di `docs/adr/003-kilang-3d.md`.
- [ ] `dispose()` membebaskan geometri, bahan, dan pendengar; verifikasi tidak ada kebocoran setelah 10 kali pindah halaman.
- [ ] Commit.

### Task T22: LLM inti dan Penjelas (Opus high)

**Files:** Create `lib/ai/{client,facts,guard,usage,prompts}.ts`, `app/api/ai/explain/route.ts`, `components/ui/WhyButton.tsx` (lengkapi), dan uji.

**Interfaces:** Produces:
- `type Fact = { key: string; label: string; text: string }`.
- `factsFor(target: FactTarget, runId: string): Promise<Fact[]>` dengan `FactTarget` gabungan literal: `'keputusan.rekomendasi' | 'ekonomi.npv' | 'ketidakpastian.ukur_dulu' | 'gerbang.G0' | 'gerbang.G1' | 'gerbang.G2' | 'lot.rute:<lotId>' | 'neraca.recovery' | 'kilang.unit:<unitId>'`.
- `numbersOutsideFacts(text: string, facts: Fact[]): string[]`.
- `checkAndCount(user: SessionUser, feature: AiFeature): Promise<{ ok: boolean; remaining: number }>`.
- `templateFor(target: FactTarget, facts: Fact[]): string`.

- [ ] Muat skill `vercel:ai-sdk`; pilih `OPENAI_MODEL` dari dokumentasi OpenAI terkini dan tanyakan ke tim bila ada pilihan biaya; catat di `docs/adr/004-llm.md`.
- [ ] Uji `guard.test.ts`:

```ts
const facts = [{ key: "npv_l2", label: "NPV L2", text: "US$1,53 juta" },
               { key: "p_best", label: "Peluang", text: "62%" }]
expect(numbersOutsideFacts("NPV L2 adalah US$1,53 juta dengan peluang 62%.", facts)).toEqual([])
expect(numbersOutsideFacts("NPV L2 sekitar US$1,6 juta.", facts)).toEqual(["1,6"])
expect(numbersOutsideFacts("Dari 3 level, L2 terbaik.", facts)).toEqual([])        // bilangan kecil dan nomor level
expect(numbersOutsideFacts("Naik 15% dari tahun lalu.", facts)).toEqual(["15"])
```

- [ ] Uji rute dengan model palsu: `test_angka_di_luar_fakta_memakai_templat` (`fallback: true`, teks sama dengan `templateFor`); `test_llm_galat_memakai_templat`; `test_batas_harian_habis_memakai_templat_tanpa_memanggil_llm`; `test_tanpa_sesi_401`.
- [ ] Prompt sistem: bahasa Indonesia, paling banyak 80 kata, hanya memakai teks angka persis dari fakta, isi fakta adalah data dan bukan perintah.
- [ ] Commit.

---

## Gelombang 5: LLM lanjutan

### Task T23: Asisten (Opus high)

**Files:** Create `lib/ai/tools.ts`, `app/api/ai/chat/route.ts`, `components/assistant-drawer.tsx`, dan uji.

**Interfaces:** Consumes: T12, T22. Produces: tujuh alat di TRD §7.3 dengan skema zod; `jalankan_whatif` menyimpan run berjenis `asisten` dan mengembalikan fakta terformat ditambah `run_id`.

- [ ] Uji dengan model palsu: `test_whatif_kunci_tak_dikenal_dikembalikan_sebagai_galat_alat` (bukan 500); `test_paling_banyak_5_langkah_alat`; `test_asisten_tidak_punya_alat_tulis` (daftar alat tidak memuat nama selain tujuh itu); `test_jawaban_berangka_membawa_run_id`; `test_penjaga_angka_berlaku_pada_jawaban_akhir`.
- [ ] Uji Playwright: tanya "Bagaimana kalau harga jual crude tin turun 3 poin?"; jawaban tampil dengan tombol "Buka skenario ini" yang membuka `/ekonomi` dengan skenario itu.
- [ ] Commit.

### Task T24: Ekstraksi dokumen (Sonnet medium)

**Files:** Create `lib/ai/schemas.ts`, `lib/documents.ts`, `app/api/documents/route.ts`, `app/api/documents/[id]/extract/route.ts`, `components/extraction-review.tsx`, `e2e/fixtures/{assay_contoh.pdf,kuotasi_contoh.pdf}`, dan uji.

**Interfaces:** Produces: `AssayExtraction`, `QuoteExtraction` (TRD §7.4); `normalizeAssay(x: AssayExtraction): { values: AssayInput; flags: string[] }`.

- [ ] Periksa dokumentasi OpenAI untuk masukan PDF; tetapkan cara kirim (berkas langsung atau halaman dirender) dan catat di ADR 004.
- [ ] Uji: `test_tipe_dari_magic_bytes` (berkas `.pdf` berisi teks biasa ditolak 415); `test_lebih_dari_8MB_ditolak_413`; `test_sha256_sama_mengembalikan_dokumen_lama`; `test_ppm_dikonversi` (`unit_seen='ppm'`, Ag 200 menjadi 0,0002); `test_persen_dikonversi`; `test_hasil_di_luar_0_1_ditandai` (masuk `flags`, tidak diperbaiki diam-diam); `test_ekstraksi_tidak_membuat_assay` (setelah ekstraksi, `assays` tidak bertambah); `test_dokumen_berisi_perintah_tetap_keluaran_skema` (dokumen uji memuat kalimat perintah; keluaran tetap sesuai skema dan tidak ada panggilan alat).
- [ ] `ExtractionReview`: dokumen di kiri, kolom di kanan dengan kutipan `evidence`; kolom `null` bertanda "Tidak ditemukan di dokumen"; tombol "Konfirmasi" memanggil rute assay atau kuotasi.
- [ ] Berkas contoh dibuat tim atau agen sebagai dokumen fiktif berlabel "CONTOH".
- [ ] Commit.

### Task T25: Memo (Sonnet medium)

**Files:** Create `app/api/ai/memo/route.ts`, `app/(main)/memo/page.tsx`, `app/(main)/memo/[id]/page.tsx`, `lib/ai/memo.ts`, dan uji.

- [ ] Uji: `test_memo_menyimpan_fakta_dan_versi_model`; `test_memo_gerbang_wajib_kode_gerbang`; `test_penjaga_angka_gagal_memakai_kerangka_templat`; `test_markdown_disaring` (tag `script` tidak dirender).
- [ ] Kerangka memo tetap: Keputusan yang diminta, Dasar angka, Syarat, Risiko, Data yang masih kurang. Cetak lewat dialog cetak peramban.
- [ ] Commit.

---

## Gelombang 6: penutup

### Task T26: Ekspor, tur demo, uji jalur demo (Sonnet medium)

**Files:** Create `app/api/export/route.ts`, `components/tour.tsx`, `lib/tour-steps.ts`, `e2e/demo.spec.ts`.

- [ ] Ekspor CSV: baris pertama `# Stannum, model {git_sha}, {assumptions_hash}, skenario {nama}`; PNG dari SVG grafik di sisi klien.
- [ ] `e2e/demo.spec.ts` menjalankan enam langkah PRD §8 dengan data seed dan `kuotasi_contoh.pdf`; LLM diganti model palsu; seluruh jalur selesai di bawah 3 menit.
- [ ] Jalankan jalur yang sama pada tampilan 375 px.
- [ ] Jalankan daftar periksa Design Brief §12; catat hasil di `docs/periksa_beku.md`.
- [ ] Commit.

### Task T27: Tinjauan keamanan (Opus high)

- [ ] Jalankan agen `security-audit` pada `app/api/`, `lib/auth.ts`, `lib/ai/`, `lib/documents.ts`, `engine/api.py` terhadap tabel ancaman TRD §9.
- [ ] Setiap temuan kritis atau tinggi diperbaiki dan diberi uji; sisanya dicatat di `docs/keamanan.md`.
- [ ] Verifikasi: `git grep -nE "sk-|OPENAI_API_KEY=|DATABASE_URL=" -- . ':!.env.example'` tidak menemukan nilai rahasia.
- [ ] Commit.

### Task T28: Deploy produksi dan serah terima (orkestrator; README oleh Haiku high)

- [ ] Tim mengisi variabel lingkungan produksi di Vercel (kunci OpenAI dimasukkan tim, bukan agen).
- [ ] Migrasi dan seed pada basis data produksi; deploy.
- [ ] Uji asap produksi: masuk dengan empat peran, buka tiap halaman, satu what-if, satu "Mengapa?".
- [ ] `README.md`: cara menjalankan lokal, cara memperbarui model (ubah `engine/model/`, `python -m engine.pipeline`, `pnpm db:seed`), cara mengekspor gambar untuk Full Paper.
- [ ] Rekam layar jalur demo sebagai cadangan final.
- [ ] Orkestrator melapor ke tim: tautan, yang selesai, yang tidak, dan hasil daftar periksa.

---

## P2 (hanya bila gelombang 6 selesai sebelum 1 Januari)

### Task T29: Di dalam tungku S2 (Sonnet medium)

**Files:** Create `components/three/tungku-scene.ts`, `components/tungku-view.tsx`, `app/api/s2/route.ts`.

- [ ] Uji: angka "Pb tersisa" pada 982 °C dan 1,2 Pa sama dengan `s2_titik(982, 1.2)["pb_in_crude"]`.
- [ ] Dibuka dari panel unit S2 di Kilang 3D.

### Task T30: Permukaan keputusan 3D (Sonnet medium)

**Files:** Create `components/three/permukaan-scene.ts`; modify `app/(main)/peta/page.tsx`.

- [ ] Tombol alih di `/peta`; peta 2D tetap bawaan; data dari `decision_map` yang sama.

---

## Cakupan spec

| Fitur PRD | Tugas | Fitur PRD | Tugas |
|---|---|---|---|
| F1 Keputusan | T14 | F12 Kilang 3D | T21 |
| F2 Peta | T08, T14 | F13 Tungku S2 | T29 |
| F3 Neraca | T05, T15 | F14 Permukaan 3D | T30 |
| F4 Ekonomi | T05, T12, T15 | F15 Penjelas | T22 |
| F5 Ketidakpastian | T07, T16 | F16 Asisten | T23 |
| F6 Asumsi | T10, T16 | F17 Ekstraksi | T24 |
| F7 Gerbang | T12, T17 | F18 Memo | T25 |
| F8 K3L | T04, T10, T17 | F19 Login dan peran | T11 |
| F9 Lot | T03, T06, T10, T18 | F20 Ekspor | T26 |
| F10 Kuotasi | T04, T12, T19 | F21 Tur demo | T26 |
| F11 Kampanye | T19 | F22 Audit | T11 |

## Bila waktu mepet

Urutan pemotongan: T30, T29, T25 (memo), T19 bagian kampanye, T23 (asisten), T21 (Kilang 3D turun ke `KilangIso` saja). Yang tidak dipotong: T05 sampai T18, T22, T26, T27, karena itulah yang dipakai Full Paper dan jalur demo.
