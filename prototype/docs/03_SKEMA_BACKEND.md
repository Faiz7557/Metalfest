# Skema Backend: Stannum

Dokumen 3 dari 6. Basis data Postgres (Neon lewat Vercel Marketplace). Skema dimiliki migrasi Drizzle di `db/`. Hanya aplikasi Next.js yang menulis ke basis data; mesin Python tidak pernah menyentuhnya.

## 1. Prinsip

1. **Model adalah sumber angka, basis data adalah catatannya.** Setiap hasil hitung disimpan bersama versi model dan parameter yang dipakai, sehingga bisa dihitung ulang.
2. **Setiap baris data operasional punya asal:** `simulasi` atau `nyata`. Kolom ini tidak boleh kosong.
3. **Tidak ada penghapusan keras** pada lot, assay, kuotasi, keputusan, dan memo. Koreksi dilakukan dengan baris baru dan penanda `superseded_by`.
4. **Fraksi disimpan sebagai fraksi massa** (0 sampai 1), bukan persen. Uang dalam US$ kecuali disebut lain. Massa dalam kg. Waktu `timestamptz` UTC; tanggal operasional `date`.
5. **Kunci utama** `uuid` (`gen_random_uuid()`) untuk data yang dibuat pengguna, `serial` atau kunci alami untuk data acuan.

## 2. Tipe enumerasi

```sql
create type role            as enum ('manajemen','produksi','k3l','komersial');
create type data_source     as enum ('simulasi','nyata');
create type assumption_status as enum ('brief','terukur','literatur','asumsi_tim','belum_terverifikasi');
create type run_kind        as enum ('dasar','data_nyata','whatif','lot','asisten');
create type level           as enum ('L0','L1','L2','L3');
create type lot_status      as enum ('diterima','diassay','dirute','diproses','terjual');
create type verdict         as enum ('setuju','tolak');
create type gate_code       as enum ('G0','G1','G2');
create type gate_state      as enum ('lolos','belum_lolos','belum_ada_data');
create type gate_verdict    as enum ('lanjut','tahan');
create type doc_kind        as enum ('assay','kuotasi','lain');
create type extraction_state as enum ('menunggu','diekstrak','dikonfirmasi','ditolak','gagal');
create type campaign_state  as enum ('direncanakan','berjalan','selesai');
create type permit_state    as enum ('belum_diurus','diproses','terbit','tidak_berlaku');
create type memo_kind       as enum ('gerbang','ringkasan');
create type ai_feature      as enum ('penjelas','asisten','ekstraksi','memo');
```

## 3. Tabel

### 3.1 Pengguna

```sql
create table users (
  id            uuid primary key default gen_random_uuid(),
  email         text not null unique,
  name          text not null,
  password_hash text not null,            -- scrypt, format "scrypt$N$r$p$salt$hash"
  role          role not null,
  can_switch_role boolean not null default false,
  created_at    timestamptz not null default now()
);
```

Sesi tidak disimpan: cookie bertanda tangan memuat `user_id`, `role` aktif, dan `exp`.

### 3.2 Versi model, asumsi, sumber

```sql
create table model_versions (
  id               serial primary key,
  git_sha          text not null,
  assumptions_hash text not null,          -- sha256 dari ASUMSI + SEBARAN + LEVEL terurut
  label            text not null,          -- mis. "EA 13 Des 2026", "Full Paper draf 1"
  is_current       boolean not null default false,
  created_at       timestamptz not null default now(),
  unique (git_sha, assumptions_hash)
);
create unique index one_current_model on model_versions (is_current) where is_current;

create table sources (
  id        serial primary key,
  cite_key  text not null unique,          -- sama dengan kunci di content.py
  ieee_text text not null,
  url       text,
  verified  boolean not null default false, -- sumber primer sudah dibuka dan dicocokkan
  note      text
);

create table assumptions (
  model_version_id int  not null references model_versions(id),
  key              text not null,          -- sama dengan kunci ASUMSI, mis. 'p0', 'pay_sn_L2'
  value            double precision not null,
  unit             text not null,
  label            text not null,          -- nama untuk orang awam
  description      text not null,          -- isi kolom sumber di model
  status           assumption_status not null,
  dist_min         double precision,       -- SEBARAN; null bila tidak diacak
  dist_mode        double precision,
  dist_max         double precision,
  slider           boolean not null default false,  -- tampil sebagai slider what-if
  primary key (model_version_id, key),
  check ((dist_min is null) = (dist_max is null)),
  check (dist_min is null or (dist_min <= dist_mode and dist_mode <= dist_max))
);

create table assumption_sources (
  model_version_id int  not null,
  key              text not null,
  source_id        int  not null references sources(id),
  primary key (model_version_id, key, source_id),
  foreign key (model_version_id, key) references assumptions(model_version_id, key)
);

create table level_params (
  model_version_id int   not null references model_versions(id),
  level            level not null check (level <> 'L0'),
  product          text  not null,
  capex_usd        double precision not null,
  operators        int   not null,
  supervisors      int   not null,
  lab_usd_yr       double precision not null,
  k3_usd_yr        double precision not null,
  b3_usd_yr        double precision not null,
  var_usd_t        double precision not null,
  primary key (model_version_id, level)
);
```

*Payable* per level ada di `assumptions` (`pay_sn_L1` dan seterusnya), sesuai kontrak model pasca-perbaikan EA.

### 3.3 Hasil hitung

```sql
create table runs (
  id               uuid primary key default gen_random_uuid(),
  model_version_id int  not null references model_versions(id),
  kind             run_kind not null,
  name             text,                    -- wajib untuk skenario tersimpan
  overrides        jsonb not null default '{}',  -- hanya parameter yang berbeda dari dasar
  scale_t_month    double precision not null check (scale_t_month between 0.5 and 500),
  installed_level  level,                   -- untuk kind = 'lot'
  best_level       level not null,
  engine_ms        int  not null,
  saved            boolean not null default false,
  created_by       uuid references users(id),
  created_at       timestamptz not null default now(),
  check (not saved or name is not null)
);
create index runs_saved on runs (created_by, created_at desc) where saved;

create table run_levels (
  run_id            uuid  not null references runs(id) on delete cascade,
  level             level not null check (level <> 'L0'),
  npv               double precision not null,
  npv_pre_tax       double precision not null,
  npv_incremental   double precision not null,   -- terhadap level di bawahnya
  irr               double precision,            -- null bila NPV(0) <= 0
  payback_yr        double precision,
  revenue           double precision not null,
  revenue_l0        double precision not null,
  opex              double precision not null,
  opex_fixed        double precision not null,
  opex_variable     double precision not null,
  capex             double precision not null,
  opex_per_kg_sn    double precision not null,
  cost_per_kg_sn    double precision not null,
  rec_sn            double precision not null,
  rec_pb            double precision not null,
  p0_threshold      double precision not null,   -- p0 saat NPV = 0
  kwh_per_t_sn      double precision not null,
  tco2_per_t_sn     double precision not null,
  primary key (run_id, level)
);

create table run_streams (                       -- neraca massa, untuk diagram alir dan 3D
  run_id   uuid not null references runs(id) on delete cascade,
  stream   text not null,   -- umpan, skim_S0, dross_S1, paduan_S1, kondensat_S2, crude_S2, katoda_S3, slime_S3
  element  text not null,   -- sn, pb, al, cu, lain, ag
  kg_month double precision not null check (kg_month >= -1e-6),
  primary key (run_id, stream, element)
);

create table run_cashflows (
  run_id uuid  not null references runs(id) on delete cascade,
  level  level not null check (level <> 'L0'),
  year   int   not null check (year >= 0),
  cf     double precision not null,
  dep    double precision not null,
  primary key (run_id, level, year)
);

create table run_mc (                            -- ringkasan Monte Carlo; satu baris per level termasuk L0
  run_id     uuid  not null references runs(id) on delete cascade,
  level      level not null,
  n          int   not null,
  seed       int   not null,
  p10        double precision,                   -- null untuk L0
  p50        double precision,
  p90        double precision,
  p_feasible double precision,
  p_best     double precision not null check (p_best between 0 and 1),
  histogram  jsonb,                              -- {"edges":[...],"counts":[...]}, 40 kelas
  primary key (run_id, level)
);

create table run_sensitivity (
  run_id      uuid not null references runs(id) on delete cascade,
  key         text not null,                     -- kunci asumsi
  sobol1      double precision,
  evppi_usd   double precision,
  tornado_lo  double precision,
  tornado_hi  double precision,
  npv_at_lo   double precision,
  npv_at_hi   double precision,
  primary key (run_id, key)
);

create table run_extras (                        -- kampanye, titik silang, ambang Ag, evpi: bentuknya kecil dan bersarang
  run_id uuid primary key references runs(id) on delete cascade,
  campaign      jsonb not null,                  -- keluaran kampanye()
  crossovers    jsonb not null,                  -- {"L1_L2":{"lo":..,"hi":..},"L2_L3":{...}}
  pay_gap_breakeven double precision,            -- selisih_payable_impas
  ag_threshold  double precision,
  evpi_usd      double precision
);

create table decision_map (                      -- kisi pra-hitung untuk /peta
  model_version_id int not null references model_versions(id),
  scale_t_month    double precision not null,
  p0               double precision not null,
  pay_gap_l2_l1    double precision not null,    -- irisan selisih payable
  capex_exponent   double precision not null,    -- 0 atau 0.6
  best_level       level not null,
  npv_l1           double precision not null,
  npv_l2           double precision not null,
  npv_l3           double precision not null,
  primary key (model_version_id, scale_t_month, p0, pay_gap_l2_l1, capex_exponent)
);
```

Ukuran kisi `decision_map`: 24 skala x 26 p0 x 5 selisih *payable* x 2 eksponen = 6.240 baris per versi model.

### 3.4 Dokumen

```sql
create table documents (
  id          uuid primary key default gen_random_uuid(),
  kind        doc_kind not null,
  blob_url    text not null,                     -- Vercel Blob, akses privat
  filename    text not null,
  mime        text not null check (mime in ('application/pdf','image/png','image/jpeg')),
  size_bytes  int  not null check (size_bytes between 1 and 8388608),
  sha256      text not null unique,
  extraction  jsonb,                             -- keluaran terstruktur LLM, apa adanya
  extraction_state extraction_state not null default 'menunggu',
  llm_model   text,
  uploaded_by uuid not null references users(id),
  uploaded_at timestamptz not null default now()
);
```

### 3.5 Lot, assay, rute

```sql
create table lots (
  id          uuid primary key default gen_random_uuid(),
  code        text not null unique,              -- mis. 'LOT-2027-001'
  received_on date not null,
  mass_kg     double precision not null check (mass_kg > 0),
  supplier    text,
  source      data_source not null,
  status      lot_status not null default 'diterima',
  created_by  uuid not null references users(id),
  created_at  timestamptz not null default now()
);
create index lots_status on lots (status, received_on desc);

create table assays (
  id            uuid primary key default gen_random_uuid(),
  lot_id        uuid not null references lots(id),
  method        text not null,                   -- 'ICP-OES', 'XRF', 'AAS', ...
  measured_on   date not null,
  sn  double precision not null check (sn  between 0 and 1),
  pb  double precision not null check (pb  between 0 and 1),
  al  double precision not null check (al  between 0 and 1),
  cu  double precision not null check (cu  between 0 and 1),
  other double precision not null default 0 check (other between 0 and 1),
  ag  double precision check (ag between 0 and 1),   -- null = tidak diukur
  sb  double precision check (sb between 0 and 1),
  bi  double precision check (bi between 0 and 1),
  ars double precision check (ars between 0 and 1),  -- arsen; 'as' adalah kata kunci SQL
  document_id   uuid references documents(id),
  confirmed_by  uuid not null references users(id),
  confirmed_at  timestamptz not null default now(),
  superseded_by uuid references assays(id),
  check (sn + pb + al + cu + other + coalesce(ag,0) + coalesce(sb,0) + coalesce(bi,0) + coalesce(ars,0) <= 1.01)
);
create unique index one_live_assay_per_lot on assays (lot_id) where superseded_by is null;

create table lot_routes (
  id                uuid primary key default gen_random_uuid(),
  lot_id            uuid not null references lots(id),
  run_id            uuid not null references runs(id),
  recommended_level level not null,
  value_by_level    jsonb not null,              -- {"L0":..,"L1":..,"L2":..,"L3":..} margin variabel US$
  reasons           jsonb not null,              -- daftar {kode, teks, angka}
  assumed_elements  text[] not null default '{}',-- unsur yang tidak diukur dan memakai asumsi
  verdict           verdict,
  decided_level     level,
  reject_reason     text,
  decided_by        uuid references users(id),
  decided_at        timestamptz,
  check ((verdict is null) = (decided_by is null)),
  check (verdict <> 'tolak' or (reject_reason is not null and length(reject_reason) >= 5))
);
create index lot_routes_lot on lot_routes (lot_id, decided_at desc);
```

### 3.6 Kuotasi

```sql
create table quotes (
  id            uuid primary key default gen_random_uuid(),
  buyer         text not null,
  product_level level not null,                  -- L0 = solder kasar (menghasilkan p0)
  pay_sn        double precision not null check (pay_sn between 0 and 1),
  pay_pb        double precision check (pay_pb between 0 and 1),
  pb_penalty_per_pct double precision check (pb_penalty_per_pct >= 0),  -- poin payable per 1% Pb
  min_tonnage_t double precision,
  valid_from    date not null,
  valid_to      date not null,
  source        data_source not null,
  document_id   uuid references documents(id),
  confirmed_by  uuid not null references users(id),
  confirmed_at  timestamptz not null default now(),
  superseded_by uuid references quotes(id),
  check (valid_to >= valid_from)
);
create index quotes_live on quotes (product_level, valid_to desc) where superseded_by is null;
```

Kuotasi yang dipakai skenario "Data nyata": `source = 'nyata'`, `superseded_by is null`, dan tanggal hari ini di dalam `valid_from..valid_to`. Per level diambil yang `pay_sn`-nya tertinggi.

### 3.7 Kampanye tungku

```sql
create table campaigns (
  id            uuid primary key default gen_random_uuid(),
  month         date not null,                   -- tanggal 1 bulan itu
  seq           int  not null,                   -- urutan dalam bulan
  planned_start date not null,
  planned_end   date not null,
  alloy_t       double precision not null check (alloy_t > 0),
  kwh_startup   double precision not null,
  state         campaign_state not null default 'direncanakan',
  source        data_source not null,
  run_id        uuid not null references runs(id),
  unique (month, seq)
);

create table campaign_lots (
  campaign_id uuid not null references campaigns(id) on delete cascade,
  lot_id      uuid not null references lots(id),
  primary key (campaign_id, lot_id)
);
```

### 3.8 Gerbang

```sql
create table gates (
  code        gate_code primary key,
  title       text not null,
  rule_text   text not null,                     -- kalimat aturan untuk manusia
  metric      text not null,                     -- 'p0', 'scale_t_month', 'pay_gap_l2_l1', 'ag_fraction'
  comparator  text not null check (comparator in ('<','<=','>=','>')),
  threshold_key text not null,                   -- kunci di run_extras/run_levels yang memberi ambang
  needs_real_data boolean not null default true
);

create table gate_evaluations (
  id           uuid primary key default gen_random_uuid(),
  gate         gate_code not null references gates(code),
  run_id       uuid not null references runs(id),
  value        double precision,                 -- null bila belum ada data
  threshold    double precision not null,
  state        gate_state not null,
  evidence     jsonb not null default '[]',      -- [{"type":"quote","id":".."},{"type":"lot","id":".."}]
  evaluated_at timestamptz not null default now()
);
create index gate_eval_latest on gate_evaluations (gate, evaluated_at desc);

create table gate_decisions (
  id            uuid primary key default gen_random_uuid(),
  evaluation_id uuid not null references gate_evaluations(id),
  verdict       gate_verdict not null,
  note          text not null,
  memo_id       uuid,
  decided_by    uuid not null references users(id),
  decided_at    timestamptz not null default now()
);
```

Ambang gerbang tidak disimpan sebagai angka tetap. Ia dibaca dari hasil model pada saat penilaian (`threshold_key`), sehingga ikut berubah bila model berubah.

### 3.9 K3 dan lingkungan

```sql
create table hazards (
  id          serial primary key,
  stage       text not null check (stage in ('S0','S1','S2','S3','umum')),
  min_level   level not null,                    -- bahaya berlaku mulai level ini
  hazard      text not null,
  cause       text not null,
  control     text not null,
  regulation  text,
  severity    int not null check (severity between 1 and 5),
  likelihood  int not null check (likelihood between 1 and 5),
  source_id   int references sources(id)
);

create table permits (
  id         serial primary key,
  name       text not null,
  regulation text not null,
  min_level  level not null,
  state      permit_state not null default 'belum_diurus',
  note       text
);

create table residues (
  id        serial primary key,
  stream    text not null,                       -- sama dengan run_streams.stream
  handling  text not null,                       -- satu status: 'dijual' atau 'diserahkan ke pengelola limbah B3'
  regulation text,
  note      text
);
```

### 3.10 Keputusan level, memo, LLM, audit

```sql
create table level_decisions (
  id         uuid primary key default gen_random_uuid(),
  run_id     uuid not null references runs(id),
  level      level not null,
  note       text not null,
  decided_by uuid not null references users(id),
  decided_at timestamptz not null default now()
);

create table memos (
  id         uuid primary key default gen_random_uuid(),
  kind       memo_kind not null,
  gate       gate_code references gates(code),
  run_id     uuid not null references runs(id),
  title      text not null,
  body_md    text not null,
  facts      jsonb not null,                     -- fakta yang dikirim ke LLM
  llm_model  text,
  edited     boolean not null default false,
  created_by uuid not null references users(id),
  created_at timestamptz not null default now(),
  check (kind <> 'gerbang' or gate is not null)
);
alter table gate_decisions add foreign key (memo_id) references memos(id);

create table chat_threads (
  id         uuid primary key default gen_random_uuid(),
  user_id    uuid not null references users(id),
  created_at timestamptz not null default now()
);

create table chat_messages (
  id         bigserial primary key,
  thread_id  uuid not null references chat_threads(id) on delete cascade,
  role       text not null check (role in ('user','assistant','tool')),
  content    jsonb not null,
  run_id     uuid references runs(id),           -- what-if yang dijalankan pesan ini
  created_at timestamptz not null default now()
);

create table ai_usage (
  user_id    uuid not null references users(id),
  day        date not null,
  feature    ai_feature not null,
  requests   int not null default 0,
  tokens_in  int not null default 0,
  tokens_out int not null default 0,
  primary key (user_id, day, feature)
);

create table audit_log (
  id        bigserial primary key,
  at        timestamptz not null default now(),
  user_id   uuid references users(id),
  action    text not null,                       -- 'lot.create', 'assay.confirm', 'quote.confirm', 'route.decide', 'gate.decide', 'run.save', ...
  entity    text not null,
  entity_id text not null,
  detail    jsonb not null default '{}'
);
create index audit_entity on audit_log (entity, entity_id, at desc);
```

## 4. Hubungan

```
model_versions ─┬─ assumptions ── assumption_sources ── sources
                ├─ level_params
                ├─ decision_map
                └─ runs ─┬─ run_levels, run_streams, run_cashflows, run_mc, run_sensitivity, run_extras
                         ├─ lot_routes ── lots ── assays ── documents
                         ├─ campaigns ── campaign_lots ── lots
                         ├─ gate_evaluations ── gate_decisions ── memos
                         ├─ level_decisions
                         └─ chat_messages ── chat_threads ── users
quotes ── documents
hazards, permits, residues: data acuan
ai_usage, audit_log ── users
```

## 5. Hak akses per peran

Diperiksa di route handler, bukan di basis data. Semua peran boleh membaca semuanya.

| Aksi | manajemen | produksi | k3l | komersial |
|---|---|---|---|---|
| Simpan skenario (`runs.saved`) | ya | ya | ya | ya |
| Tambah lot, konfirmasi assay, putuskan rute | tidak | ya | tidak | tidak |
| Tambah dan konfirmasi kuotasi | tidak | tidak | tidak | ya |
| Ubah status kampanye | tidak | ya | tidak | tidak |
| Putuskan gerbang, simpan keputusan level | ya | tidak | tidak | tidak |
| Ubah status izin | tidak | tidak | ya | tidak |
| Buat memo | ya | tidak | tidak | ya |
| Unggah dokumen | tidak | ya (assay) | tidak | ya (kuotasi) |

## 6. Data awal (seed)

| Tabel | Isi | Asal |
|---|---|---|
| `model_versions`, `assumptions`, `level_params`, `decision_map` | Versi model berjalan | `engine/out/baseline.json` dari pipeline |
| `runs` dan anak-anaknya | Satu run `dasar` dengan Monte Carlo 10.000 iterasi | pipeline |
| `sources`, `assumption_sources` | Daftar pustaka EA dan lampirannya | `paper/script/content.py` |
| `gates` | G0, G1, G2 | Lampiran L pasca-perbaikan |
| `hazards`, `permits`, `residues` | Register K3 dan izin | Lampiran K pasca-perbaikan |
| `users` | Empat akun contoh, satu per peran; kata sandi dari variabel lingkungan `DEMO_PASSWORD` | skrip seed |
| `lots`, `assays`, `quotes`, `campaigns` | 24 lot, 6 kuotasi, kampanye 2 bulan, semua `source = 'simulasi'` | pembangkit simulasi (tugas T03, T10) |

Pembangkit simulasi memakai benih tetap, sehingga data simulasi sama di setiap lingkungan.

## 7. Aturan integritas yang dijaga aplikasi

| Aturan | Tempat |
|---|---|
| Hasil ekstraksi LLM tidak pernah langsung menjadi `assays` atau `quotes`; harus lewat konfirmasi manusia | route handler konfirmasi |
| Rute lot dihitung ulang ketika assay digantikan | `assays` insert dengan `superseded_by` |
| Skenario "Data nyata" dan penilaian gerbang dihitung ulang ketika kuotasi nyata dikonfirmasi atau kedaluwarsa | route handler kuotasi dan pemeriksaan saat halaman dibuka |
| `run_streams` menutup per unsur (jumlah keluar sama dengan umpan, toleransi 1e-6 kg) | diperiksa saat menyimpan run |
| Setiap tulis menambah satu baris `audit_log` dalam transaksi yang sama | pembungkus `withAudit()` |
