# TRD: Stannum

Dokumen 4 dari 6. Mengatur cara membangun: arsitektur, kontrak antarbagian, keamanan, dan pengujian. Skema basis data ada di `03_SKEMA_BACKEND.md`.

## 1. Arsitektur

```
Peramban
   │  HTTPS, cookie sesi
   ▼
Next.js 16 (App Router) di Vercel ──────────────────────────────┐
   │  Server Components membaca Postgres                        │
   │  Route handler: auth, validasi zod, hak peran, audit       │
   ├──────────────► Postgres (Neon)        satu-satunya penulis: Next.js
   ├──────────────► Mesin Python (FastAPI) header X-Engine-Key  │
   │                 └─ engine/model/case02_model.py            │
   ├──────────────► OpenAI API (lewat AI SDK), hanya dari server│
   └──────────────► Vercel Blob (dokumen unggahan, privat)      │
                                                                │
Pipeline (lokal atau CI): python -m engine.pipeline ──► engine/out/baseline.json ──► pnpm db:seed
```

Tiga keputusan yang mengikat:

1. **Peramban tidak pernah memanggil mesin Python atau OpenAI langsung.** Semua lewat route handler Next.js.
2. **Mesin Python tanpa keadaan dan tanpa basis data.** Masukan JSON, keluaran JSON. Yang menyimpan adalah Next.js.
3. **Model tidak ditulis ulang.** `engine/adapter.py` membungkus fungsi model; rumus tetap di `case02_model.py`.

## 2. Tumpukan teknologi

| Lapisan | Pilihan | Alasan |
|---|---|---|
| Kerangka web | Next.js 16, React 19, TypeScript | Sama dengan proyek acuan tim; komponen bisa dipakai ulang |
| Gaya | Tailwind CSS 4 | Sama dengan acuan |
| Grafik | Recharts 3 (batang, garis, Sankey), SVG buatan sendiri untuk peta keputusan dan Gantt | Sudah dikenal tim |
| 3D | three.js tanpa pembungkus React, geometri prosedural | Pola `components/three/` di acuan; tanpa berkas model eksternal |
| Primitif UI | Radix (popover, tooltip, dialog), lucide-react | Aksesibilitas bawaan |
| Basis data | Postgres (Neon), Drizzle ORM dan drizzle-kit | Skema bertipe dan migrasi SQL |
| Validasi | zod di setiap route handler | Batas kepercayaan |
| Mesin | Python 3.12, FastAPI, pydantic; model stdlib | Model sudah stdlib; FastAPI memberi validasi masukan |
| LLM | Vercel AI SDK (`ai`, `@ai-sdk/openai`) | Streaming, pemanggilan alat, keluaran terstruktur dengan zod; penyedia bisa diganti |
| Berkas | Vercel Blob, akses privat | Dokumen unggahan |
| Sesi | Cookie JWT bertanda tangan (`jose`), `httpOnly`, `secure`, `sameSite=lax` | Tanpa tabel sesi |
| Uji | pytest (mesin), vitest (pustaka TS), Playwright (jalur demo) | |
| Pengelola paket | pnpm | |

Versi persis dikunci pada tugas T02 dari versi stabil saat itu. Sebelum memakai fitur Vercel, Next.js, AI SDK, atau OpenAI, pelaksana memeriksa dokumentasi terkini; jangan mengandalkan ingatan.

## 3. Struktur repositori

```
prototype/
  docs/                      enam dokumen ini
  app/                       rute Next.js
    (main)/                  halaman berkerangka: page.tsx per rute di 02_ALUR_APLIKASI
    login/
    api/                     route handler TypeScript
  components/
    ui/                      StatTile, LevelBadge, ProvenanceTag, HeadlineSentence, ...
    charts/                  DecisionMap, FlowDiagram, Tornado, NpvLadder, Gantt, ...
    three/                   kilang-scene.ts, units.ts, flows.ts, stage.ts
  lib/
    engine.ts                klien mesin
    runs.ts, scenario.ts, gates.ts, lots.ts
    auth.ts, audit.ts, format.ts, glosarium.ts, brand.ts
    ai/                      client.ts, facts.ts, guard.ts, tools.ts, schemas.ts, usage.ts
  db/
    schema.ts                skema Drizzle
    migrations/
    seed.ts
  engine/
    model/                   case02_model.py, mivm_pbsn.py, calphad/*.json
    adapter.py
    simulasi.py
    pipeline.py
    api.py                   aplikasi FastAPI
    tests/
    out/baseline.json        hasil pipeline (ikut di-commit)
  api/index.py               pintu masuk Vercel Python Function: from engine.api import app
  e2e/
```

**Rumah model.** Setelah EA dikumpulkan, `model/` di folder lomba dibekukan sebagai catatan EA. Model yang hidup pindah ke `prototype/engine/model/` dan dipakai untuk Full Paper. Hanya ada satu salinan yang dikembangkan.

## 4. Kontrak mesin Python

Semua rute menuntut header `X-Engine-Key` yang sama dengan variabel lingkungan `ENGINE_KEY`; bila tidak cocok, 401. Masukan tidak sah dijawab 422 dengan daftar kolom.

### 4.1 `GET /engine/meta`

```json
{ "model": { "git_sha": "abc1234", "assumptions_hash": "sha256..." },
  "assumptions": [ { "key": "p0", "value": 0.55, "unit": "fraksi LME", "description": "...",
                     "dist": [0.40, 0.55, 0.90] } ],
  "levels": { "L1": { "product": "...", "capex_usd": 120000, "operators": 4, "supervisors": 1,
                      "lab_usd_yr": 18000, "k3_usd_yr": 6000, "b3_usd_yr": 9000, "var_usd_t": 52 } },
  "tornado_keys": [ { "key": "p0", "label": "...", "lo": 0.40, "hi": 0.77 } ] }
```

Nilai pada contoh adalah bentuk, bukan angka yang mengikat.

### 4.2 `POST /engine/evaluate`

Masukan:

```json
{ "overrides": { "p0": 0.60, "pay_sn_L2": 0.91 }, "scale_t_month": 7.5 }
```

Aturan: kunci `overrides` harus ada di `ASUMSI`; nilainya berhingga; `scale_t_month` 0,5 sampai 500. Kunci tak dikenal ditolak, tidak diabaikan.

Keluaran (nama kolom sama dengan `run_levels`, `run_streams`, `run_extras`):

```json
{ "model": { "git_sha": "...", "assumptions_hash": "..." },
  "scale_t_month": 7.5,
  "best_level": "L2",
  "levels": {
    "L1": { "npv": 0, "npv_pre_tax": 0, "npv_incremental": 0, "irr": 0.31, "payback_yr": 2.9,
            "revenue": 0, "revenue_l0": 0, "revenue_detail": { "sn": 0, "pb": 0, "dross": 0, "ag": 0 },
            "opex": 0, "opex_fixed": 0, "opex_variable": 0, "capex": 0,
            "opex_per_kg_sn": 0, "cost_per_kg_sn": 0, "rec_sn": 0, "rec_pb": 0,
            "p0_threshold": 0, "kwh_per_t_sn": 0, "tco2_per_t_sn": 0,
            "cashflow": [0], "depreciation": [0] },
    "L2": { }, "L3": { } },
  "streams": { "umpan": { "sn": 0, "pb": 0, "al": 0, "cu": 0, "lain": 0, "ag": 0 },
               "skim_S0": { }, "dross_S1": { }, "paduan_S1": { },
               "kondensat_S2": { }, "crude_S2": { }, "katoda_S3": { }, "slime_S3": { } },
  "campaign": { "n": 3, "t_bulan": 0, "jam_jalan": 0, "utilisasi": 0, "kwh_mulai": 0, "stok_bulan": 0 },
  "crossovers": { "L1_L2": { "lo": 0, "hi": 0 }, "L2_L3": { "lo": 0, "hi": 0 } },
  "pay_gap_breakeven": 0.024,
  "ag_threshold": 0.00078,
  "engine_ms": 40 }
```

`irr`, `payback_yr`, `ag_threshold`, dan batas `crossovers` boleh `null`.

### 4.3 `POST /engine/montecarlo`

Masukan: `{ "overrides": {}, "scale_t_month": 7.5, "n": 2000, "seed": 42 }`, dengan `n` 100 sampai 5.000 lewat API (pipeline boleh 10.000).

Keluaran:

```json
{ "n": 2000, "seed": 42,
  "levels": { "L0": { "p_best": 0.05 },
              "L1": { "p10": 0, "p50": 0, "p90": 0, "p_feasible": 0, "p_best": 0,
                      "histogram": { "edges": [0], "counts": [0] } } },
  "sensitivity": [ { "key": "p0", "sobol1": 0.8, "evppi_usd": 0 } ],
  "tornado": [ { "key": "p0", "label": "...", "lo": 0.40, "hi": 0.77, "npv_at_lo": 0, "npv_at_hi": 0 } ],
  "evpi_usd": 0, "engine_ms": 4200 }
```

### 4.4 `POST /engine/lot`

Masukan:

```json
{ "assay": { "sn": 0.43, "pb": 0.40, "al": 0.10, "cu": 0.046, "other": 0.02, "ag": null },
  "mass_kg": 850, "installed_level": "L2", "overrides": {} }
```

Keluaran:

```json
{ "recommended_level": "L2",
  "value_by_level": { "L0": 0, "L1": 0, "L2": 0 },
  "reasons": [ { "code": "sn_pb_ratio", "value": 1.08 } ],
  "assumed_elements": ["ag"], "engine_ms": 12 }
```

Aturan `rute_lot` (keputusan desain, bukan pilihan pelaksana):

- Rute yang dinilai: L0 sampai `installed_level`.
- Nilai tiap rute adalah **margin variabel** lot itu: pendapatan produk rute dikurangi biaya variabel (reagen dan disposal per ton umpan, listrik tahap yang dilalui). CAPEX, gaji, dan biaya tetap lain tidak dihitung karena sudah tertanam.
- Nilai L0 sama dengan `Sn_kg x p0 x harga_sn / 1000`.
- Komposisi lot menggantikan `x_sn`, `x_pb`, `x_al`, `x_cu`, `x_lain`, `x_ag` setelah dinormalkan. Unsur `null` memakai nilai asumsi dan dicatat di `assumed_elements`.
- Rekomendasi adalah rute bernilai tertinggi; bila seri (selisih di bawah US$1), pilih level lebih rendah.

### 4.5 `POST /engine/s2` (P2, fitur F13)

Masukan `{ "t_c": 982, "p_pa": 1.2 }`, keluaran `{ "pb_in_crude": 0.0065, "sn_in_condensate": 0.0004 }` dari `mivm_pbsn`.

## 5. Route handler Next.js

Semua rute selain `/api/auth/login` menuntut sesi. Kolom "Peran" kosong berarti semua peran.

| Rute | Metode | Peran | Guna |
|---|---|---|---|
| `/api/auth/login`, `/logout`, `/me`, `/role` | POST, POST, GET, POST | | Sesi dan ganti peran |
| `/api/runs/active?scenario=` | GET | | Skenario aktif: `dasar`, `data_nyata`, atau id skenario |
| `/api/runs/whatif` | POST | | Panggil mesin, simpan run `whatif`, kembalikan hasil |
| `/api/runs/[id]/save` | POST | | Beri nama dan simpan skenario |
| `/api/runs/[id]/montecarlo` | POST | | Jalankan Monte Carlo untuk run itu |
| `/api/map?gap=&exp=` | GET | | Irisan `decision_map` |
| `/api/lots` | GET, POST | POST: produksi | Daftar dan tambah lot |
| `/api/lots/[id]/assays` | POST | produksi | Konfirmasi assay, hitung rute |
| `/api/lots/[id]/route` | POST | produksi | Setuju atau tolak rute |
| `/api/quotes` | GET, POST | POST: komersial | Daftar dan konfirmasi kuotasi |
| `/api/campaigns` | GET | | Jadwal bulan |
| `/api/campaigns/[id]` | PATCH | produksi | Ubah status |
| `/api/gates` | GET | | Penilaian terbaru |
| `/api/gates/[code]/decide` | POST | manajemen | Lanjut atau tahan |
| `/api/decisions` | POST | manajemen | Simpan keputusan level |
| `/api/permits/[id]` | PATCH | k3l | Ubah status izin |
| `/api/documents` | POST | produksi, komersial | Unggah ke Blob |
| `/api/documents/[id]/extract` | POST | produksi, komersial | Ekstraksi LLM |
| `/api/ai/explain` | POST | | Penjelas angka |
| `/api/ai/chat` | POST | | Asisten (stream) |
| `/api/ai/memo` | POST | manajemen, komersial | Draf memo |
| `/api/export` | GET | | CSV data grafik, dengan versi model di baris pertama |

Halaman membaca Postgres langsung lewat Server Components; rute di atas untuk mutasi dan untuk interaksi sisi klien.

## 6. Skenario "Data nyata" dan gerbang

`lib/scenario.ts` membentuk `overrides` dari data nyata:

| Parameter | Diambil dari |
|---|---|
| `p0` | Kuotasi nyata `product_level = 'L0'` yang berlaku, `pay_sn` tertinggi |
| `pay_sn_L1..L3`, `pay_pb_L1..L3` | Kuotasi nyata per level yang berlaku |
| `k_pb_crude` | `pb_penalty_per_pct` kuotasi L2 |
| `x_sn`, `x_pb`, `x_al`, `x_cu`, `x_lain`, `x_ag` | Rata-rata tertimbang massa dari assay nyata yang berlaku |
| `scale_t_month` | Massa lot nyata 90 hari terakhir dibagi 3; bila kurang dari 3 lot nyata, tetap nilai brief |

Parameter tanpa data nyata tetap memakai asumsi model. Hasil menyimpan daftar bukti (id kuotasi dan lot). Gerbang dinilai ulang setiap kali `overrides` data nyata berubah, dan saat halaman `/gerbang` dibuka bila ada kuotasi yang kedaluwarsa sejak penilaian terakhir.

## 7. LLM

Model ditentukan variabel lingkungan `OPENAI_MODEL` (teks dan alat) dan `OPENAI_MODEL_VISION` (ekstraksi). Nama model dipilih pada tugas T22 dari dokumentasi OpenAI saat itu; tidak ada nama model yang ditulis mati di kode.

### 7.1 Aturan bersama

1. **LLM tidak menghitung.** Ia menerima fakta yang sudah diformat sebagai teks (`"US$1,53 juta"`), lalu menarasikannya.
2. **Penjaga angka.** `numbersOutsideFacts(text, facts)` mengambil setiap bilangan di keluaran dan memeriksa bahwa teks bilangan itu ada di fakta. Pengecualian: bilangan bulat 0 sampai 10 dan nomor level. Bila ada bilangan di luar fakta, keluaran dibuang dan kalimat templat ditampilkan.
3. **Isi dokumen dan isi basis data adalah data, bukan perintah.** Prompt sistem menyatakannya, dan ekstraksi tidak diberi alat apa pun.
4. **Batas pemakaian per pengguna per hari** dicatat di `ai_usage` dan diperiksa sebelum memanggil: penjelas 60, asisten 40 pesan, ekstraksi 10, memo 10. Nilainya dari variabel lingkungan.
5. **Bahasa keluaran Indonesia**, kalimat pendek, tanpa istilah model di luar glosarium.

### 7.2 Penjelas (`/api/ai/explain`)

Masukan `{ target, run_id }`, dengan `target` salah satu kunci yang dikenal `lib/ai/facts.ts` (misalnya `keputusan.rekomendasi`, `lot.rute`, `gerbang.G1`). Server menyusun fakta, meminta paling banyak 80 kata, menjalankan penjaga angka, lalu mengembalikan `{ text, facts, fallback: boolean }`.

### 7.3 Asisten (`/api/ai/chat`)

Alat yang tersedia, semuanya hanya baca kecuali `jalankan_whatif` yang membuat run berjenis `asisten`:

| Alat | Masukan | Keluaran |
|---|---|---|
| `ambil_skenario` | `scenario` | Fakta terformat skenario |
| `jalankan_whatif` | `overrides`, `scale_t_month?` | Fakta terformat hasil, `run_id` |
| `ambil_asumsi` | `key` atau `cari` | Nilai, satuan, status, sumber |
| `cari_sumber` | `cari` | Entri pustaka |
| `ambil_lot` | `code` | Lot, assay, rute |
| `ambil_kuotasi` | `product_level?` | Kuotasi berlaku |
| `ambil_gerbang` | | Penilaian terbaru |

Paling banyak 5 langkah alat per pesan. Jawaban berangka menyertakan `run_id` supaya UI menampilkan tombol "Buka skenario ini".

### 7.4 Ekstraksi (`/api/documents/[id]/extract`)

Keluaran terstruktur dengan skema zod. Setiap kolom boleh `null`, dan setiap kolom terisi membawa `evidence` (potongan teks dari dokumen yang menjadi dasarnya).

```ts
AssayExtraction = { method, measured_on, sn, pb, al, cu, other, ag, sb, bi, ars,   // fraksi 0..1 atau null
                    unit_seen: 'persen' | 'ppm' | 'fraksi' | null,
                    evidence: Record<string, string> }
QuoteExtraction = { buyer, product_level, pay_sn, pay_pb, pb_penalty_per_pct,
                    min_tonnage_t, valid_from, valid_to, evidence: Record<string, string> }
```

Server mengubah persen dan ppm ke fraksi berdasarkan `unit_seen`, dan menandai kolom yang hasil konversinya di luar 0 sampai 1. Hasil disimpan di `documents.extraction` dan tidak dipakai sampai manusia mengonfirmasi lewat rute assay atau kuotasi. Cara mengirim PDF ke model (berkas langsung atau halaman yang dirender ke gambar) ditetapkan pada tugas T24 dari dokumentasi OpenAI.

### 7.5 Memo (`/api/ai/memo`)

Masukan `{ kind, gate?, run_id }`. Server menyusun fakta, meminta memo dengan kerangka tetap (Keputusan yang diminta, Dasar angka, Syarat, Risiko, Data yang masih kurang), menjalankan penjaga angka, lalu menyimpan `memos` beserta `facts`.

## 8. Kilang 3D

- three.js dimuat hanya di `/kilang` lewat `next/dynamic` dengan `ssr: false`.
- Semua bentuk dari geometri primitif (silinder, kotak, torus, tabung). Tidak ada berkas GLB, tekstur, atau aset pihak ketiga.
- Data adegan dari skenario aktif: `streams` untuk ketebalan aliran, `levels` untuk panel unit, `hazards` untuk bahaya per unit.
- `components/three/kilang-scene.ts` mengekspor `createKilangScene(canvas, data): { setLevel(level), setData(data), pick(x, y), dispose() }`. Komponen React hanya memegang kanvas dan panel.
- Anggaran: bongkahan three.js paling besar 200 kB terkompresi, 60 gambar per detik pada GPU terintegrasi laptop, di bawah 150 *draw call*.
- Pengganti 2D (`components/charts/KilangIso.tsx`) memakai data yang sama dan dipilih otomatis bila WebGL tidak ada, lebar di bawah 768 px, atau `prefers-reduced-motion`.

## 9. Keamanan

| Ancaman | Kendali |
|---|---|
| Kunci OpenAI bocor atau dipakai orang lain | Hanya di variabel lingkungan server; rute LLM menuntut sesi; batas harian per pengguna |
| Mesin Python dipanggil dari luar | `X-Engine-Key`; mesin tidak menerima permintaan tanpa kunci |
| Masukan tidak sah ke model | pydantic di mesin dan zod di Next.js; kunci `overrides` dibatasi ke daftar `ASUMSI` |
| Eskalasi peran | Peran dibaca dari sesi di server; setiap rute tulis memanggil `requireRole` |
| Injeksi perintah lewat dokumen unggahan | Ekstraksi tanpa alat, keluaran terikat skema, hasil wajib dikonfirmasi manusia |
| Berkas berbahaya | Hanya PDF, PNG, JPG; paling besar 8 MB; tipe diperiksa dari *magic bytes*, bukan dari nama; Blob privat |
| Injeksi SQL | Drizzle dengan parameter; tidak ada SQL dari rangkaian teks |
| XSS dari keluaran LLM atau isian pengguna | Dirender sebagai teks; memo Markdown dirender dengan daftar elemen yang diizinkan |
| CSRF | `sameSite=lax` dan pemeriksaan header `Origin` pada rute tulis |
| Kata sandi akun contoh | Tidak ada di repositori; dari `DEMO_PASSWORD`; disimpan sebagai hash scrypt |

## 10. Variabel lingkungan

| Nama | Guna |
|---|---|
| `DATABASE_URL` | Postgres |
| `SESSION_SECRET` | Tanda tangan cookie (32 byte acak) |
| `ENGINE_URL`, `ENGINE_KEY` | Alamat dan kunci mesin Python |
| `OPENAI_API_KEY`, `OPENAI_MODEL`, `OPENAI_MODEL_VISION` | LLM |
| `BLOB_READ_WRITE_TOKEN` | Vercel Blob |
| `DEMO_PASSWORD` | Kata sandi akun contoh saat seed |
| `AI_CAP_PENJELAS`, `AI_CAP_ASISTEN`, `AI_CAP_EKSTRAKSI`, `AI_CAP_MEMO` | Batas harian |

`.env.example` memuat nama tanpa nilai. `.env*` selain itu masuk `.gitignore`.

## 11. Anggaran kinerja

| Operasi | Sasaran |
|---|---|
| `/engine/evaluate` | di bawah 300 ms di server, di bawah 1 detik dirasakan pengguna |
| `/engine/montecarlo` n = 2.000 | di bawah 10 detik |
| Halaman kokpit (skenario dasar, dari Postgres) | LCP di bawah 2,5 detik pada 4G |
| Ganti level di Kilang 3D | di bawah 1 detik |

Bila Monte Carlo melewati batas waktu fungsi pada tugas T01, `n` API diturunkan dan pipeline tetap menyediakan hasil 10.000 iterasi untuk skenario dasar.

## 12. Pengujian

| Lapisan | Alat | Yang diuji |
|---|---|---|
| Mesin | pytest | `evaluate` sama dengan pemanggilan langsung fungsi model; neraca menutup; aturan `rute_lot`; penolakan masukan tidak sah |
| Pustaka TS | vitest | `format.ts`, `guard.ts`, `scenario.ts`, `gates.ts`, pemetaan hasil mesin ke baris tabel |
| Rute | vitest dengan Postgres uji | Hak peran (403), validasi (422), audit tertulis |
| Jalur demo | Playwright | Enam langkah di PRD §8 dengan data seed; setiap halaman memuat tanpa galat konsol |
| Kesamaan angka | pytest + vitest | Skenario dasar di basis data sama dengan `engine/out/baseline.json` |

Perintah: `pytest engine/tests -q`, `pnpm test`, `pnpm typecheck`, `pnpm lint`, `pnpm e2e`. Satu perintah gabungan `pnpm check` menjalankan semuanya kecuali `e2e`.

## 13. Deploy

- Satu proyek Vercel: Next.js di akar, fungsi Python di `api/index.py`, `/engine/*` diarahkan ke fungsi itu lewat *rewrite*. Susunan persisnya dibuktikan pada tugas T01.
- **Cadangan bila satu proyek tidak bisa:** mesin dideploy sebagai proyek Vercel kedua dengan kode yang sama; hanya `ENGINE_URL` yang berubah.
- Lingkungan: Preview (tiap cabang, basis data cabang Neon) dan Production.
- Migrasi dijalankan sebelum deploy produksi; seed dijalankan sekali, lalu hanya ketika versi model berubah.
- Lokal: `uvicorn engine.api:app --port 8001` dan `pnpm dev`.

## 14. Risiko teknis

| Risiko | Tindakan |
|---|---|
| Fungsi Python di Vercel melewati batas waktu untuk Monte Carlo | Diukur di T01; turunkan `n`, atau hitung di muka |
| Model pasca-EA tidak memakai nama parameter di kontrak | T05 menyesuaikan `adapter.py`; kontrak JSON mesin tidak berubah |
| Mutu ekstraksi rendah pada foto dokumen | Kolom kosong lebih baik daripada tebakan; konfirmasi manusia wajib; formulir manual selalu tersedia |
| Internet di tempat final buruk | Rekaman layar jalur demo disiapkan; skenario dasar terbaca tanpa LLM |
| 3D berat di ponsel | Pengganti 2D otomatis |
