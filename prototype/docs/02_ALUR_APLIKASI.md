# Alur Aplikasi: Stannum

Dokumen 2 dari 6. Mengatur apa yang tampil di layar dan bagaimana orang berpindah. Fitur dirujuk dengan ID dari `01_PRD.md`.

## 1. Peta rute

| Rute | Judul di layar (pertanyaan) | Fitur | Prioritas | Peran yang boleh menulis |
|---|---|---|---|---|
| `/login` | Masuk | F19 | P0 | semua |
| `/` | Level mana yang dibangun, dan pada syarat apa? | F1 | P0 | manajemen (simpan keputusan) |
| `/kilang` | Seperti apa kilangnya di tiap level? | F12, F13 | P1 | tidak ada |
| `/peta` | Kapan jawabannya berubah? | F2, F14 | P0 | tidak ada |
| `/neraca` | Ke mana tiap kilogram timah dan timbal pergi? | F3 | P0 | tidak ada |
| `/ekonomi` | Berapa untungnya, dan berapa biaya per kilogram timah? | F4 | P0 | semua (simpan skenario) |
| `/ketidakpastian` | Data mana yang harus diukur lebih dulu? | F5 | P0 | tidak ada |
| `/gerbang` | Gerbang mana yang sudah lolos? | F7 | P0 | manajemen (putuskan gerbang) |
| `/lot` | Lot mana yang perlu diputuskan hari ini? | F9 | P0 | produksi |
| `/lot/[id]` | Lot ini diolah sampai mana? | F9, F17 | P0 | produksi |
| `/kuotasi` | Kuotasi mana yang mengubah keputusan? | F10, F17 | P0 | komersial |
| `/kampanye` | Kapan tungku dinyalakan bulan ini? | F11 | P1 | produksi |
| `/k3l` | Bahaya dan izin apa yang berlaku? | F8 | P1 | k3l |
| `/asumsi` | Angka ini bisa dipercaya atau tidak? | F6 | P0 | tidak ada |
| `/memo`, `/memo/[id]` | Memo keputusan | F18 | P1 | manajemen, komersial |

Elemen global: laci Asisten (F16), pemilih skenario aktif, pemilih peran, tombol "Mengapa?" (F15), tombol ekspor (F20).

## 2. Kerangka halaman

```
┌───────────────────────────────────────────────────────────────────────────┐
│ Stannum   [Skenario: Dasar brief ▾]            [Cari]  [Asisten]  [Peran ▾] │
├──────────────┬────────────────────────────────────────────────────────────┤
│ KEPUTUSAN    │  Level mana yang dibangun, dan pada syarat apa?             │
│  Keputusan   │                                                            │
│  Kilang 3D   │  Bangun sampai L2 bila pembeli membayar crude tin minimal   │
│  Peta        │  2,4 poin di atas paduan bersih. Peluang L2 terbaik 62%.    │
│  Gerbang     │                                         [Mengapa?] [Ekspor] │
│ ANALISIS     │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐               │
│  Neraca      │  │ kartu  │ │ kartu  │ │ kartu  │ │ kartu  │  (maks. 4)    │
│  Ekonomi     │  └────────┘ └────────┘ └────────┘ └────────┘               │
│  Ketidakpast.│  ...isi halaman...                                         │
│ OPERASI      │                                                            │
│  Lot         │                                                            │
│  Kuotasi     │                                                            │
│  Kampanye    │                                                            │
│ DASAR        │                                                            │
│  K3L         │                                                            │
│  Asumsi      │                                                            │
│  Memo        │                                                            │
├──────────────┴────────────────────────────────────────────────────────────┤
│ Model v{versi} · {n} asumsi belum terverifikasi · Data lot: Simulasi        │
└───────────────────────────────────────────────────────────────────────────┘
```

Angka pada sketsa adalah ilustrasi. Angka di aplikasi selalu dari model.

Di bawah 768 px: bilah sisi menjadi navigasi bawah empat tab (Keputusan, Lot, Kuotasi, Lainnya). Kilang 3D diganti tampilan 2D.

## 3. Skenario aktif

Seluruh halaman kokpit membaca satu **skenario aktif**. Ada tiga jenis:

| Skenario | Isi | Bisa diubah |
|---|---|---|
| **Dasar brief** | Asumsi model apa adanya | tidak |
| **Data nyata** | Asumsi model, dengan p0 dan *payable* diganti kuotasi nyata yang dikonfirmasi dan masih berlaku, dan komposisi umpan diganti rata-rata tertimbang assay nyata | otomatis |
| **Skenario tersimpan** | Hasil what-if yang disimpan pengguna | pemiliknya |

Bila belum ada data nyata, skenario "Data nyata" tampil terkunci dengan teks "Belum ada kuotasi atau assay nyata. Unggah di Kuotasi atau Lot."

## 4. Alur utama

### 4.1 Masuk dan ganti peran

```
/login ── email + kata sandi akun contoh ──► beranda peran
                                              │
                    [Peran ▾] ── pilih peran ─┘ (hanya akun yang boleh berganti)
```

Sesi berakhir setelah 12 jam. Rute selain `/login` mengalihkan ke `/login` bila tidak ada sesi.

### 4.2 Membaca keputusan (manajemen)

```
/  ──► kalimat rekomendasi
   ├─ [Mengapa?] ──► penjelasan LLM dari fakta skenario
   ├─ klik "Peluang L2 terbaik" ──► /ketidakpastian
   ├─ klik "NPV inkremental L1→L2" ──► /ekonomi (tab Inkremental)
   ├─ klik syarat "selisih payable" ──► /kuotasi
   └─ [Simpan keputusan] ──► dialog: level + catatan ──► tercatat di /gerbang
```

### 4.3 What-if (semua peran)

```
/ekonomi ──► geser slider (p0, payable per level, skala, harga Sn, pengali CAPEX)
          ──► model dijalankan (indikator "Menghitung")
          ──► kartu dan grafik diperbarui; pita "Skenario belum disimpan"
          ├─ [Simpan sebagai skenario] ──► beri nama ──► jadi skenario aktif
          ├─ [Jalankan Monte Carlo] ──► /ketidakpastian dengan skenario ini
          └─ [Kembali ke Dasar brief]
```

Bila model gagal atau melewati batas waktu: hasil terakhir yang berhasil tetap tampil, diberi pita "Perhitungan gagal. Angka di bawah dari skenario sebelumnya." Tidak ada angka setengah jadi.

### 4.4 Kuotasi masuk (komersial)

```
/kuotasi ──► [Tambah kuotasi]
           ├─ isi formulir manual
           └─ [Unggah dokumen] ──► ekstraksi LLM ──► draf dengan kolom terisi
                                                    │  (kolom yang tidak ditemukan kosong, ditandai)
                    periksa, betulkan ──► [Konfirmasi] ┘
           ──► kuotasi tersimpan (sumber: Nyata)
           ──► skenario "Data nyata" dihitung ulang
           ──► gerbang dinilai ulang ──► bila status berubah: pita "G1 berubah: Lolos" + tautan ke /gerbang
```

### 4.5 Lot masuk dan diputuskan (produksi)

```
/lot ──► [Tambah lot] ──► kode, tanggal, massa ──► status "Diterima"
/lot/[id] ──► [Tambah assay] manual atau unggah sertifikat ──► konfirmasi ──► status "Diassay"
           ──► model menghitung rute pada level terpasang
           ──► kartu: "Olah sampai L2. Selisih nilai terhadap jual langsung: US$ X."
           ├─ [Mengapa?]
           ├─ [Setuju] ──► status "Dirute"
           └─ [Tolak] ──► pilih rute lain + alasan wajib ──► status "Dirute"
```

Assay dengan jumlah fraksi di atas 101% atau nilai negatif ditolak di formulir dengan pesan yang menyebut kolomnya. Unsur yang tidak diukur (Ag, Sb, Bi, As) boleh kosong; model memakai nilai asumsi dan kartu rute menandai "Ag tidak diukur, memakai asumsi".

### 4.6 Menilai gerbang (manajemen)

```
/gerbang ──► tiga kartu G0, G1, G2: aturan, nilai sekarang, ambang, status, bukti
          ├─ klik bukti ──► kuotasi atau lot terkait
          ├─ [Susun memo] ──► /memo/[id] (draf LLM) ──► sunting ──► [Simpan]
          └─ [Putuskan] ──► Lanjut atau Tahan + catatan ──► tercatat dengan versi model
```

Status gerbang: **Lolos**, **Belum lolos**, **Belum ada data** (aturan memerlukan data nyata yang belum masuk).

### 4.7 Kilang 3D

```
/kilang ──► adegan pada level skenario aktif
         ├─ pemilih L0 | L1 | L2 | L3 ──► unit dibangun atau dihilangkan, aliran berubah
         ├─ klik unit ──► panel kanan: neraca unit, suhu, energi, bahaya utama, CAPEX inkremental
         │              └─ unit S2 ──► [Lihat ke dalam tungku] (F13)
         ├─ klik aliran ──► nama aliran, kg per bulan per unsur ──► tautan ke /neraca
         └─ [Tampilan 2D] ──► diagram isometrik dengan isi yang sama
```

Tampilan 2D dipakai otomatis bila WebGL tidak tersedia, lebar layar di bawah 768 px, atau pengguna memilih gerak dikurangi.

### 4.8 Asisten

```
[Asisten] ──► laci kanan
  pengguna: "Bagaimana kalau payable L2 turun 3 poin?"
  asisten:  memanggil model ──► "NPV L2 menjadi US$ X, L1 menjadi terbaik." [Buka skenario ini]
```

Asisten hanya membaca dan menjalankan what-if. Ia tidak menyimpan lot, kuotasi, atau keputusan.

## 5. Isi tiap halaman (urutan bagian sama dengan urutan di layar)

### `/` Keputusan
A. Kalimat rekomendasi. B. Empat kartu: level optimum dan peluangnya, NPV inkremental langkah berikutnya, peluang L0, jumlah asumsi belum terverifikasi. C. Tangga level: L0 sampai L3 dengan NPV inkremental tiap anak tangga. D. Tiga syarat terdekat untuk berubah (misalnya "selisih *payable* tinggal 0,4 poin dari titik impas"). E. Riwayat keputusan.

### `/peta` Peta keputusan
A. Kalimat ("Pada skala di bawah X t, L1; di atas Y t, L3"). B. Peta skala terhadap p0, sel diwarnai level. C. Pemilih selisih *payable*. D. Penanda "kondisi brief" dan "data nyata". E. Rentang titik silang dengan dua asumsi skala CAPEX.

### `/neraca`
A. Kalimat *recovery*. B. Diagram alir per unsur. C. Tabel *recovery* dan kadar per level. D. Energi per ton Sn per tahap. E. Residu dan ke mana perginya.

### `/ekonomi`
A. Kalimat. B. Empat kartu: NPV, IRR, *payback*, biaya per kg Sn. C. Slider what-if. D. Tab: Arus kas, Inkremental, Rincian pendapatan, OPEX tetap dan variabel. E. Titik impas p0, skala, dan harga.

### `/ketidakpastian`
A. Kalimat ("Mengukur p0 bernilai paling tinggi"). B. Sebaran NPV per level. C. Peluang tiap level terbaik. D. Tornado. E. Daftar "ukur ini lebih dulu": parameter, nilai informasi, cara mengukurnya. F. Catatan batasan (masukan diacak bebas).

### `/gerbang`
A. Kalimat status. B. Tiga kartu gerbang. C. Peta jalan (Gantt) dengan urutan yang mengikuti gerbang. D. Riwayat keputusan gerbang.

### `/lot` dan `/lot/[id]`
Daftar: A. Kalimat ("3 lot menunggu keputusan"). B. Penghitung per status. C. Tabel lot. Rinci: A. Kepala lot dan label sumber. B. Kartu rute dengan setuju atau tolak. C. Assay dibanding komposisi brief. D. Nilai per rute. E. Dokumen terlampir.

### `/kuotasi`
A. Kalimat. B. Tabel kuotasi per tingkat produk dengan masa berlaku. C. Perbandingan kuotasi terhadap asumsi model. D. Dampak pada gerbang.

### `/kampanye`
A. Kalimat ("Tungku dinyalakan 3 kali bulan ini"). B. Kalender kampanye. C. Lot per kampanye. D. Energi *start-up* dan utilisasi.

### `/k3l`
A. Kalimat. B. Register bahaya per tahap, tersaring menurut level. C. Izin dan statusnya. D. Residu dan pengelolaannya. E. Intensitas energi dan emisi terhadap L0.

### `/asumsi`
A. Kalimat ("N dari M parameter masih asumsi tim"). B. Penghitung per status. C. Tabel parameter dengan sebaran dan sumber. D. Daftar sumber dengan status verifikasi. E. Versi model dan perubahannya.

## 6. Keadaan kosong, memuat, dan galat

| Keadaan | Tampilan |
|---|---|
| Belum ada lot | "Belum ada lot. Tambah lot pertama atau muat data simulasi." |
| Belum ada kuotasi nyata | Skenario "Data nyata" terkunci dengan petunjuk |
| Model sedang menghitung | Kartu memudar, indikator "Menghitung"; tombol simpan mati |
| Model gagal | Hasil terakhir tetap, pita galat (§4.3) |
| LLM tidak tersedia atau batas harian habis | Tombol "Mengapa?" menampilkan kalimat templat; Asisten menampilkan "Asisten tidak tersedia sekarang. Angka di halaman tetap berlaku." |
| Ekstraksi tidak menemukan kolom | Kolom kosong bertanda "Tidak ditemukan di dokumen" |
| Tidak berwenang menulis | Tombol tidak tampil; rute API menjawab 403 |
