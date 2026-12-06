# Harga, payable & syarat pemurnian untuk skrap/antara bertimah (solder scrap, dross, Sn-Pb, crude tin, tin ingot) + produk samping Pb

Konteks model: raw solder REMIND (43% Sn, 40% Pb, 10% Al, 4,6% Cu) diasumsikan p0 = 60% nilai LME Sn (range 50–80%). L1 = 85%, L2 = 93%, L3 = 98%. Pb di L1 = 60%, di L2 = 85%. Referensi: LME Sn US$40.825/t dan Pb US$1.786/t (24 Nov 2026). Catatan disusun 3 Des 2026.

Label jenis angka yang dipakai di bawah:
- **[ASK]**: harga minta/listing marketplace atau promosi pedagang, bukan transaksi.
- **[ESTIMASI]**: estimasi pihak ketiga, bukan harga transaksi.
- **[ASSESSMENT]**: penilaian lembaga harga (SMM/Fastmarkets).
- **[REGULASI]**: teks atau berita peraturan.

Peringatan metode: beberapa halaman sumber (yjrhx.com, zhihu, PDF BPHN) gagal diambil langsung (ECONNRESET/403). Angka dari halaman itu berasal dari ringkasan hasil pencarian dan **wajib diverifikasi ulang** sebelum dikutip di laporan final. Ini ditandai "(via cuplikan pencarian)".

---

## 1. Berapa yang dibayar pembeli skrap/refiner untuk solder scrap / solder dross / tin dross (sebagai % LME atau harga absolut vs LME hari yang sama)?

### Takeaway
Tidak ada lembaga harga (SMM, Fastmarkets, Argus, ScrapMonster) yang menerbitkan assessment publik untuk solder scrap atau dross Sn-Pb yang bisa diakses tanpa langganan. Program reclaim AS/EU memakai "% dari LME" tetapi tidak mempublikasikan angkanya. Bukti terbaik adalah rumus pedagang Tiongkok: **harga = harga ingot × kadar Sn terukur × faktor perolehan (出锡率)**. Contohnya, faktor 80% untuk dross bebas Pb dengan 85% Sn setara 68% dari harga ingot per kg bruto. Kuotasi dross 62–63% Sn di Tiongkok tahun 2026 berkisar ~97–160 元/kg. Jika dibagi nilai Sn yang dikandungnya, hasilnya kira-kira **40–77%**, tergantung tanggal referensi (lihat Inferensi). Rentang p0 = 50–80% di model **konsisten** dengan bukti ini. Tetapi untuk umpan yang kotor (10% Al, 4,6% Cu, 40% Pb), angka 60% lebih masuk akal dianggap batas atas–tengah ketimbang konservatif.

### Cited Findings
**Tiongkok: rumus & kuotasi pedagang daur ulang [ASK/promosi pedagang]**
- Rumus pedagang: harga beli = harga timah hari itu × kadar Sn terukur × 出锡率 (perolehan). Contoh: ingot 420.000 元/t, dross bebas Pb 85% Sn, perolehan 80% → ±285 元/kg. Acuannya harga spot SMM/长江 hari itu ditambah kadar Sn hasil uji. Kisaran referensi September 2026 (元/kg): dross gelombang (波峰焊锡渣) 320–330; dross/abu timah bebas Pb 290–360; blok/batang bebas Pb 305–360; kawat timah bebas Pb 300–340; abu timah teroksidasi berat "200-an"; timah ber-Ag (3% Ag) 600–750 — [永佳润 yjrhx.com, "废锡回收怎么计价…2026年最新行情"](http://www.yjrhx.com/hy-xwdetail-1237.html) (via cuplikan pencarian; halaman gagal di-fetch)
- Pedagang lain (郑氏再生资源) mengutip dross bebas Pb / kawat ramah lingkungan 260–345 元/kg, tanpa tanggal acuan — [zshs168.cn](http://www.zshs168.cn/product/180821.html) (via cuplikan pencarian)
- "Juni 2026: limbah timah (kadar Sn 63%) ±120–160 元/kg" — [Zhihu, 废锡回收怎么计价](https://zhuanlan.zhihu.com/p/2079518631847792933) (via cuplikan pencarian)
- Kasus Dongguan: dross dengan basis 62% Sn dikutip 97 元/kg. Halamannya konten promosi dan tanggal acuan harga ingot tidak disebut — [csjcs.com, 2026东莞锡渣回收](https://www.csjcs.com/news/shangxun/Article-poSeKl-662558.html) (via cuplikan pencarian)
- Hong Kong, 30 Jan 2026: 废锡 (焊锡渣/引脚锡) 440–460 HKD/kg, kadar Sn tidak disebut — [Sohu, 2026年香港下炉电子料回收价格](https://www.sohu.com/a/992277328_121986220) (via cuplikan pencarian)
- Listing 1688 (13 Jun 2026): pasta solder bebas Pb/dross 201,87–206,57; "废锡废渣/锡条锡块" 273,61 元/kg; pasta Alpha 338pt ber-Ag 411,55. Tidak ada kadar Sn dan tidak ada harga ingot acuan. Halaman mengklaim diskon bertingkat untuk >500 kg per batch — [1688 wiki, 2026锡条处理废锡回收价格](https://wiki.1688.com/zh/recycling/WKfoxoyx3sn4sg)
- Satu artikel lain (永佳润) secara khusus membahas mengapa selisih harga kawat timah bekas vs dross sangat besar — [yjrhx.com hy-xwdetail-1240](http://www.yjrhx.com/hy-xwdetail-1240.html) (gagal di-fetch, isi belum terverifikasi)

**Tiongkok: harga acuan SMM [ASSESSMENT]**
- SMM 1# tin akhir Nov 2026: kisaran 304.800–309.600 元/t, rata-rata 307.200 元/t. Kontrak SHFE awal Des settle 311.080 元/t — [SMM Tin Midday Review (news.metal.com)](https://news.metal.com/newscontent/KMOHBXXCWMVS6XXB6RUZEDTLPGXFRS5Z5AJMTIQ-smm-tin-midday-review-macro-pressure-and-low-inventory-support-coexist-tin-prices-consolidate) (via cuplikan pencarian; tanggal persis per artikel tidak terkonfirmasi)
- SHFE Sn naik dari ±330.000 元/t awal 2026 ke rekor 470.000 元/t, lalu turun — [SMM, 2026上半年锡价深度复盘](https://hq.smm.cn/tin/content/103999477)
- Halaman metal.com "Tin Scrap" saat ini hanya menampilkan "Tin Scrap / Pure Tin Block" 41,04 USD/kg (+0,08; +0,20%), tanpa tanggal. Item "lead-containing tin dross" (CNY/kg) terakhir bertanggal 21 Nov 2024, dan angkanya tidak tampil — [metal.com/Tin-Scrap](https://metal.com/Tin-Scrap); [hasil pencarian metal.com](https://metal.com/price/Base-Metals/Tin)
- Solder bar 63A SMM: 166.250 元/t (21 Nov 2024). Ini produk jadi, bukan skrap — [metal.com Tin price](https://metal.com/price/Base-Metals/Tin) (via cuplikan pencarian)
- metal.com 15 Okt 2026 (produk solder, USD/t): solder bebas Pb ±50.048; strip solder 60A ±31.200; 63A ±32.651 — [www-old.metal.com/price/Base-Metals/Tin](https://www-old.metal.com/price/Base-Metals/Tin) (via cuplikan pencarian)

**Program reclaim AS/EU [syarat kontrak, % tidak dipublikasikan]**
- Mayer Alloys: harga berbasis LME harian. Mereka "will provide you with a schedule based on a percentage of the LME". Settlement memakai LME + analisis + berat. Persentase, minimum, potongan, dan RC tidak dicantumkan — [Mayer Alloys Scrap Bucket Program](https://mayeralloys.com/solder-scrap-bucket-reclamation-program/)
- RotoMetals: program bucket Sn/Pb minimum 500 lb, harga berbasis persentase LME (angka tidak dicantumkan) — [RotoMetals](https://www.rotometals.com/rotometals-recycle-scrap-program-steel-black-bucket-for-tin-lead-scrap-500-lbs-minimum/)
- AIM: pembayaran berdasarkan harga logam terkini, berat total, analisis alloy, dan kondisi material — [AIM Dross Reclamation](https://www.aimsolder.com/services/dross-reclamation/)
- Indium Corp.: material di-assay saat diterima karena dross mengandung oksida logam dan organik flux — [Indium Solder Dross Recycle](https://www.indium.com/reclaim-and-recycle/solders/)
- Rotec (Belgia): harga = nilai LME pada hari kedatangan. Material harus dipisah per alloy untuk nilai maksimum — [Rotec Metal Reclaim Service](https://www.rotec.be/metal-reclaim-service)
- Dross umumnya bisa memulihkan 40–70% solder murni per berat (ini perolehan in-house, bukan payable) — [Circuitnet expert Q&A](https://www.circuitnet.com/experts/51427.html)
- Klaim vendor: reclaim in-house bisa mempertahankan "hingga 90%" nilai. Klaim promosional dan tanpa tanggal — [US Tech, Why Pay Twice?](https://www.us-tech.com/RelId/1531371/ISvars/default/Why_Pay_Twice_Getting_the_Most_from_Solder_by_Recycling.htm)

**India [ASK]**
- IndiaMART (penjual Rewari): "Tin Dross Scrap" ₹2.500/kg, kadar Sn ≥90%, tanpa tanggal — [IndiaMART Tin Metal Scrap](https://m.indiamart.com/impcat/tin-scrap.html)
- Harga timah murni Mumbai ₹4.893,89/kg (15 Mei 2026, +2,45%) — [Angel One Tin Rate Mumbai](https://www.angelone.in/metals/tin-rate-today/mumbai)
- ScrapMonster: India tin slab scrap 1.275.000 Rupee/ton (±₹1.275/kg), datar sampai Mar 2026, data ±3 bulan basi — [ScrapMonster India tin slab](https://www.scrapmonster.com/prices/india-tin-slab-price-history-chart-3-243)
- IndiaMART: ingot timah murni ₹3.300/kg; kawat solder 60/40 ₹2.000/kg (ask ritel) — [IndiaMART](https://m.indiamart.com/impcat/tin-scrap.html)

**Lainnya [ASK, basi]**
- Made-in-China: solder dross ±US$20–25,50/kg, MOQ 100 kg, halaman bertanda "922 days old" (±pertengahan 2024) — [Made-in-China solder dross price](https://www.made-in-china.com/price/solder-dross-price.html)

### Inferences
- **Rumus faktor perolehan Tiongkok** (contoh yjrhx): 285/(420×0,85) = 80% dari nilai Sn terkandung = 68% dari harga ingot per kg bruto (dross 85% Sn, bebas Pb, tanpa Al/Cu).
- **Dross 62–63% Sn (paling mirip "solder Sn-Pb") dengan asumsi acuan ingot:**
  - Pakai SMM 1# akhir Nov 2026 (307.200 元/t), kasus Dongguan 97 元/kg: 97/(0,62×307,2) ≈ **51%** dari nilai Sn terkandung. Tanggal kasus tidak diketahui, jadi ini ilustratif.
  - Kasus Juni 2026 (120–160 元/kg, 63% Sn), dengan acuan SHFE 2026 antara 330.000 dan 470.000 元/t: 120/(0,63×470) = **41%** sampai 160/(0,63×330) = **77%**. Rentangnya lebar karena tanggal acuan tidak ada.
  - Catatan: harga SMM termasuk PPN 13%. Rasio terhadap LME (tanpa PPN) akan sedikit lebih tinggi bila dibandingkan apple-to-apple.
- **India:** dross ≥90% Sn ₹2.500/kg vs timah murni ₹4.893,89/kg → 51% harga timah murni, atau ±57% nilai Sn terkandung. Tanggal berbeda dan keduanya ask, jadi hanya indikatif.
- **Implikasi untuk p0 REMIND:** umpan REMIND hanya 43% Sn, ditambah 10% Al dan 4,6% Cu (pengotor yang dipenalti refiner Sn-Pb). Jadi umpan ini lebih buruk daripada dross 62–63% Sn di Tiongkok. Bukti mendukung p0 di **rentang 40–65%** dari nilai LME Sn terkandung. p0 = 60% sudah berada di sisi optimistis. Rekomendasi: base 50–55%, sensitivitas 40–70%, dan jangan memakai 80% sebagai batas atas kecuali ada penawaran tertulis.
- Program reclaim AS/EU memakai "% LME" untuk dross **dari alloy murni sendiri** (umpan bersih, satu jenis alloy), bukan skrap PCB campuran. Angka mereka, jika didapat, akan menjadi batas atas bagi REMIND.

### Gaps
- Tidak ada assessment publik SMM/Fastmarkets/Argus untuk "solder scrap" atau "含铅锡渣" yang bisa dibaca tanpa langganan. Halaman SMM lead-containing tin dross berhenti di Nov 2024.
- Tidak ada program reclaim (AIM, Kester, Alpha, Indium, Nihon Superior, Balver Zinn, Mayer, RotoMetals) yang mempublikasikan persentase LME. Perlu permintaan kuotasi tertulis.
- Halaman yjrhx/zhihu/csjcs perlu dibuka manual untuk memastikan angka & tanggal.
- ScrapMonster/Fastmarkets: tidak ditemukan seri "solder scrap Sn-Pb".

---

## 2. Bagaimana syarat pemurnian dikutip (TC/RC, penalti Pb, Cu, Al, Sb, Bi, As) dan berapa diskon crude tin 95–99% vs refined Grade A?

### Takeaway
Tidak ditemukan kuotasi publik untuk "粗锡加工费" (biaya pemurnian crude tin) atau diskon crude tin vs refined. Proksi terdekat adalah TC konsentrat timah Tiongkok April 2026: **12.000 元/t (60%) – 16.000 元/t (40%)**, atau ±3,3–4,4% dari harga SMM 1# saat itu (366.800 元/t). Karena crude tin 99% hanya perlu refining (bukan smelting), asumsi L2 = 93% dan L3 = 98% **masuk akal untuk lot besar**. Untuk lot kecil, pembeli bisa mengenakan potongan tambahan; ini belum terbukti.

### Cited Findings
- Minggu s/d 10 Apr 2026: TC konsentrat 40% = 16.000 元/t dan 60% = 12.000 元/t (rata-rata mingguan, flat). SMM 1# tin 366.800 元/t. Biaya refined tin dari konsentrat beli 367.700 元/t. Premi spot 1.500 元/t — [Laporan riset sekuritas (10jqka PDF)](https://notice.10jqka.com.cn/api/original/881d8bde6b0f4b02.pdf) (via cuplikan pencarian) [ASSESSMENT SMM dikutip broker]
- Sepanjang H1 2026, TC tambang domestik Tiongkok naik kumulatif 5.500 元/t — [SMM, 2026上半年锡价深度复盘](https://hq.smm.cn/tin/content/103999477)
- SMM menerbitkan TC 40% (Yunnan/Gejiu) dan 60% (Hunan, Jiangxi, Guangxi), tetapi angkanya perlu login — [SMM 个旧40%锡精矿加工费](https://m.smm.cn/price/productId/202410240004); [SMM 60%(湖南)](https://m.smm.cn/price/productId/202004270003)
- Transaksi aktual konsentrat 40% Sn di Yunnan 11.000 元/t, dengan tawaran lebih rendah (tanggal tidak terkonfirmasi) — [SMM via hasil pencarian](https://news.metal.com/ru/newscontent/101761522-in-the-future-indonesias-tin-resources-will-be-concentrated-to-large-scale-smelters)
- Struktur RC umum: RC dikenakan per unit logam payable (per lb/gram/oz) untuk analit tertentu. TC dikenakan atas seluruh produk — [Datamine MineMarket, Refining Charges](https://docs.dataminesoftware.com/MineMarket/5.5.3/F-Sales-and-Marketing/01-Sales-Marketing-Configuration/Contract-Charges/Refining-Charges.htm)
- Fastmarkets (Okt 2026): base metals memasuki LME Week 2026 dengan TC "record-low" (konteks konsentrat umum, tidak spesifik timah) — [Fastmarkets](https://fastmarkets.com/insights/base-metals-head-to-lme-week-2026-with-record-low-tcs-war-hit-supply-chains)
- Historis (1992): biaya smelting di Malaysia ±US$290/t Sn terkandung untuk konsentrat 70% Sn. Sudah usang — [USGS Minerals Yearbook 1992 (UW library)](https://search.library.wisc.edu/digital/AFYIUSH2IKTZTI8Q/text/ASYWKPJHDEF4WN8R)

### Inferences
- TC 12.000–16.000 元/t pada harga 366.800 元/t berarti biaya smelting+refining konsentrat ±3,3–4,4% nilai logam. Crude tin 99% melewati tahap smelting, jadi diskon wajarnya ≤ ini ditambah margin pedagang dan penalti. **L2 = 93% (diskon 7%)** cukup konservatif untuk lot besar.
- **L3 = 98%:** refined ≥99,9% yang bukan merek terdaftar LME umumnya dijual di bawah merek terdaftar. Selisih 2% wajar, tetapi belum ada sumber yang mengutipnya.
- Penalti Pb/Cu/Al/Sb/Bi/As: tidak ada tabel publik. Untuk umpan Sn-Pb, Pb biasanya *dibayar* (bukan dipenalti) oleh refiner solder. Cu dan Al hampir pasti dipenalti atau mengurangi faktor perolehan (dari logika rumus 出锡率 di §1).

### Gaps
- Tidak ditemukan harga "粗锡" (crude tin) SMM atau diskon crude-vs-refined yang dipublikasikan.
- Tidak ditemukan tabel penalti untuk Sb, Bi, As, Cu, Al pada pembelian skrap timah.
- Premi/diskon merek non-LME tidak ditemukan.

---

## 3. Payable produk samping timbal: berapa yang dibayar smelter Pb/aki untuk kondensat kaya-Pb (~99% Pb, <1% Sn) atau alloy Pb-Sn?

### Takeaway
Satu-satunya angka % LME yang terbuka adalah estimasi harga beli lapak (yard) AS per 3 Des 2026: **soft lead 52–65% LME** dan aki 24–33% LME. Asumsi model **Pb di L1 = 60%** berada di dalam rentang soft lead. **Pb di L2 = 85%** lebih tinggi dari harga lapak mana pun yang ditemukan. Angka ini hanya bisa dibenarkan jika dijual langsung ke smelter/refiner sebagai bullion yang bersih, dan hal itu belum ada buktinya.

### Cited Findings
- Per 3 Des 2026, LME Pb $0,84/lb (turun 0,28%/24 jam). Soft lead 52–65% LME ($0,44–0,55/lb). Lead wheel weights 12–30% ($0,10–0,25/lb). Aki mobil/truk 24–33% ($0,20–0,28/lb). Metodologi: estimasi (LME × share yang biasanya dibayar lapak), dikalibrasi ke papan harga lapak pada 18 Sep 2026. **[ESTIMASI, harga lapak AS]** — [metalcharts.org scrap lead prices](https://metalcharts.org/scrap-lead-prices)
- Fastmarkets menerbitkan seri "Lead scrap whole batteries, exporter selling price US, fas East Coast" (diluncurkan 31 Mar 2026, mingguan) dan "buying price delivered smelters US ($/cwt)". Angka dan payable perlu langganan — [Fastmarkets MB-PB-0113](https://www.fastmarkets.com/commodity-prices/lead-scrap-whole-batteries-exporter-selling-price-us-fas-east-coast-us-cents-lb-mb-pb-0113/); [MB-PB-0005](https://fastmarkets.com/commodity-prices/lead-scrap-whole-batteries-buying-price-delivered-smelters-us-dollar-cwt-mb-pb-0005); [MB-PB-0003 remelt](https://www.fastmarkets.com/commodity-prices/MB-PB-0003/)
- SMM 24 Jul 2026: pasokan aki bekas di Tiongkok ketat dan pemasok enggan menjual murah — [SMM scrap battery](https://news.metal.com/newscontent/104023276/lead-prices-are-sluggish-and-scrap-battery-remains-in-a-weak-stalemate/)
- Fastmarkets: pemasok timbal Asia Tenggara meminta premi kontrak 2027 hampir dua kali lipat, meski stok LME melimpah — [Fastmarkets](https://www.fastmarkets.com/?p=141017)
- Indonesia [ASK]: Indotrading "Plat Timah Hitam Lembar / Lead Sheet" Rp65–75 rb/kg (penjual menyebutnya taksiran). Ini produk jadi, bukan skrap — [Indotrading jual timah](https://en.indotrading.com/jakarta/jual-timah)

### Inferences
- Kondensat Pb 99% dari vacuum distillation (L2) secara kualitas setara atau lebih baik dari "soft lead" lapak. Batas bawah wajarnya ±52–65% LME (harga lapak). Penjualan langsung ke smelter aki sekunder bisa lebih tinggi. Sebagai pembanding struktural: aki utuh yang mengandung ±60% Pb dibeli 24–33% LME, jadi "% LME per kg logam terkandung" untuk aki ≈ 40–55%.
- Rekomendasi model: Pb L1 = 60% didukung. Pb L2 = 85% sebaiknya diturunkan ke ±65–75% (base), dengan 85% sebagai skenario optimistis, sampai ada kuotasi smelter Indonesia.
- Nilai Pb kecil terhadap NPV: LME Pb US$1.786/t hanya ±4,4% dari LME Sn US$40.825/t. Ketidakpastian payable Pb tidak kritis.

### Gaps
- Tidak ditemukan payable smelter (bukan lapak) untuk bullion/kondensat Pb atau alloy Pb-Sn, baik di Indonesia maupun Asia.
- Tidak ditemukan harga Pb rongsok IDR/kg dari lapak Indonesia yang bertanggal.

---

## 4. Konteks Indonesia: siapa pembeli domestik, aturan ekspor timah (bursa/ICDX, Permendag), status B3/Basel, dan harga lokal IDR/kg

### Takeaway
Rezim ekspor timah Indonesia sejak 2014–2015 hanya mengizinkan produk timah tertentu dengan spesifikasi kadar Sn. Timah murni batangan **wajib melalui bursa** (ICDX/BKDI), dan eksportir timah solder harus menunjukkan bahan baku dari bursa. Raw solder REMIND (43% Sn, berasal dari skrap) dan crude tin 99% **hampir pasti tidak memenuhi syarat ekspor**. Jalur realistisnya adalah penjualan domestik. Aturan 2026 (Permendag 5 & 6/2026) menyederhanakan syarat untuk "timah industri". Status kewajiban bursa pasca-2026 belum terverifikasi. Tidak ditemukan harga "kerak timah"/"timah solder bekas" IDR/kg yang dipublikasikan, dan tidak ditemukan daftar pembeli domestik yang bisa dikutip.

### Cited Findings
**Aturan ekspor [REGULASI]**
- Permendag 33/M-DAG/PER/5/2015 (mengubah Permendag 44/2014) ditetapkan 12 Mei 2015, diundangkan 25 Mei 2015, berlaku 1 Agustus 2015. JDIH Kemendag kini mencatatnya "Tidak Berlaku" setelah perubahan lanjutan, termasuk Permendag 53/2018 — [JDIH Kemendag](https://jdih.kemendag.go.id/peraturan/peraturan-menteri-perdagangan-nomor-33m-dagper52015-tentang-perubahan-atas-peraturan-menteri-perdagangan-nomor-44m-dagper72014-tentang-ketentuan-ekspor-timah)
- Hanya tiga produk timah boleh diekspor: "timah murni batangan dengan kadar Sn 99,9%, timah solder kadar Sn 99,7%, serta barang lainnya dari timah dengan kadar Sn 96%". Timah batangan wajib lewat bursa, untuk ekspor maupun domestik. Eksportir timah solder/bentuk lain harus "bisa menunjukkan bukti bahan bakunya diperoleh dari bursa di tanah air" (Kontan, 19 Mei 2015) — [Kontan](https://industri.kontan.co.id/news/jual-beli-timah-batangan-wajib-lewat-bursa)
- Timah di luar lampiran dilarang diekspor (salinan Berita Negara No. 730/2015) — [BPHN 15pmdag033.pdf](https://bphn.go.id/data/documents/15pmdag033.pdf) (via cuplikan pencarian; PDF 403 saat di-fetch)
- Pembanding: aturan 2013 mensyaratkan timah solder minimal 99,85% Sn — [Permendag 32/2013 (peraturan.bpk.go.id)](https://peraturan.bpk.go.id/Download/267289/Permendag%20No.%2032%20Tahun%202013.pdf) (via cuplikan pencarian)
- Menurut ICDX, pihak yang bertransaksi di luar bursa tidak dapat mengekspor — [ICDX, Transaksi Timah Aman lewat Bursa](https://www.icdx.co.id/member-eligibility/transaksi-timah-aman-dan-terjamin-lewat-bursa); [ICDX, Meninjau Pasar Timah Indonesia](https://www.icdx.co.id/news-detail/publication/meninjau-pasar-timah-indonesia)
- Permendag 5/2026 (mengubah 23/2023 tentang kebijakan ekspor) dan Permendag 6/2026 (mengubah 22/2023 tentang barang dilarang ekspor) diumumkan 9 Apr 2026. Untuk "timah industri", syarat ekspor kini cukup Persetujuan Ekspor (PE) dan Laporan Surveyor (LS), dan syarat Eksportir Terdaftar (ET) dihapus — [Hukumonline, 9 Apr 2026](https://www.hukumonline.com/berita/a/kemendag-terbitkan-dua-permendag-ekspor--aturan-dipangkas-untuk-komoditas-strategis-lt69d74b8c702e6/)
- Diundangkan 26 Mar 2026, berlaku 1 Apr 2026. Ketentuan spesifikasi teknis timah solder (batas kandungan besi, dimensi, berat, kemasan) dihapus — [IMA, Aturan Baru Ekspor Timah…](https://ima-api.org/aturan-baru-ekspor-timah-batu-bara-migas-berlaku-sejak-1-april/) (via cuplikan pencarian)
- Teks resmi: [Permendag 6/2026 (peraturan.go.id)](https://peraturan.go.id/files/Peraturan+Menteri+Perdagangan+6+Tahun+2026.pdf). Fetch gagal (URL lain mengarah ke beranda), jadi isinya belum terverifikasi.

**Status limbah B3 / Basel [REGULASI]**
- PP 22/2021 membagi limbah menjadi B3 dan non-B3. Daftar limbah B3 ada di Lampiran IX — [IEA policy database, PP 22/2021](https://www.iea.org/policies/25661-government-regulation-no-22-of-2021-on-environmental-protection-organisation-and-management)
- PP 22/2021 mengatur perpindahan lintas batas limbah B3 (notifikasi ekspor/PIC, sejalan Basel) — [CRPG](https://crpg.info/b3-waste-transboundary-movement-in-indonesia-export-notification-and-transit-requirements-under-pp-22-2021/)
- Presentasi Indonesia di workshop Kementerian Lingkungan Jepang mencantumkan kode limbah B3 elektronik **B107d** untuk e-waste yang diproses dengan pemisahan manual memakai solder pot — [env.go.jp S1 Indonesia 2025](https://www.env.go.jp/en/recycle/asian_net/Annual_Workshops/2025_PDF/Session1/S1_Indonesia.pdf)
- Tata cara pengelolaan limbah B3: Permen LHK 6/2021 — [DLH Kendal (salinan)](https://www.dlh.kendalkab.go.id/media/document/permen-lhk-no6-tahun-2021-tentang-tata-cara-dan-persyaratan-pengelolan-limbah-bahan-berbahaya-dan-beracun.pdf)
- KMK 29/2025 mencantumkan HS 7204.30.00 (skrap besi/baja berlapis timah) sebagai impor limbah non-B3. Ini skrap baja, bukan dross solder — [Bea Cukai KMK 29/2025](https://repository.beacukai.go.id/peraturan/2025/09/1a4b93a92ab624c71aa5b3bc507061ce-f7f97917c9f9498cba762d67056661e4_kmk_29_km-4_2025-pdf.pdf)

**Harga lokal IDR/kg [ASK ritel; bukan skrap]**
- Tokopedia: Timah Patri Solder 0,5 kg & 1 kg Rp140.000. Timah Solder Asahi 0,6 mm 1 kg Rp1.152.000. Timah daun kiloan Rp68.000/kg — [Tokopedia timah solder 1kg](https://www.tokopedia.com/find/timah-solder-1kg); [Tokopedia timah kiloan murah](https://www.tokopedia.com/find/timah-kiloan-murah)
- biggo.id: "timah putih" Rp11.500 pada listing timah patri batangan. Kondisi dan satuan tidak jelas, jadi tidak layak dipakai — [biggo.id timah batangan solder](https://biggo.id/s/timah+batangan+solder/?p=23)
- Pencarian "kerak timah", "timah solder bekas", "timah rongsok" di Tokopedia/Indotrading **tidak menemukan listing harga beli skrap** — [Indotrading jual timah](https://en.indotrading.com/jakarta/jual-timah)

**Konteks pasar**
- Kapasitas smelter Indonesia lebih rendah dari produksi bijih. Sumber menyebut aturan yang melarang ekspor crude tin (tanggal/status tidak terkonfirmasi) — [SMM, Indonesia's tin resources concentrated to large smelters](https://news.metal.com/ko/newscontent/101761522-in-the-future-indonesias-tin-resources-will-be-concentrated-to-large-scale-smelters)

### Inferences
- Raw solder REMIND (43% Sn, dari skrap PCB) tidak masuk kategori ekspor mana pun di Permendag 33/2015. Spesifikasi kadar Sn 99,9% / 99,7% / 96% jauh di atas 43%, dan bahan bakunya bukan dari bursa. Kemungkinan besar produk ini juga berstatus limbah B3 (turunan e-waste). **Asumsi model sebaiknya: hanya penjualan domestik**, kepada pengolah berizin B3 atau produsen solder.
- **L3 (≥99,9% cathode)** secara teknis memenuhi kadar "timah murni batangan". Tetapi penjualan (ekspor maupun domestik) kemungkinan wajib lewat bursa ICDX/BKDI, dengan persyaratan asal-usul bahan baku (IUP). Kelayakan bahan baku sekunder dari e-waste di bursa belum jelas. Ini risiko regulasi untuk upside L3.
- Angka 99,7% untuk "timah solder" di Kontan janggal (solder Sn-Pb tidak mungkin 99,7% Sn). Kemungkinan ini batas *maksimum* (timah paduan) atau salah kutip. Perlu dicek di lampiran resmi.
- Harga ritel solder baru Rp140.000–1.152.000/kg bukan acuan nilai skrap.

### Gaps
- **Pembeli domestik:** tidak ditemukan sumber yang bisa dikutip tentang pembeli solder/skrap timah di Indonesia (mis. PT Timah Industri, produsen solder Jepang/Korea di Batam/Cikarang, smelter Bangka). Perlu wawancara atau kontak langsung.
- Status kewajiban bursa untuk timah murni batangan setelah Permendag 53/2018 dan 5–6/2026 belum terverifikasi dari teks resmi.
- Kode limbah B3 spesifik untuk dross/solder scrap (Lampiran IX PP 22/2021) belum ditemukan. B107d adalah kode e-waste umum.
- Kepmen ESDM terkait timah (mis. harga patokan, ketentuan pengolahan sekunder) tidak diteliti karena keterbatasan waktu.
- Harga IDR/kg kerak timah/timah rongsok dari lapak tidak ditemukan secara online.

---

## 5. Perak dalam slime solder/anoda: payable dari refiner logam mulia?

### Takeaway
Tidak ditemukan skedul payable atau TC/RC publik untuk slime/anoda bermuatan Ag dari refinery timah/solder. Proksi terdekat: payable Ag di konsentrat tembaga ±90–92%. Di pasar skrap Tiongkok, timah ber-Ag (3% Ag) dihargai 600–750 元/kg vs ±290–360 元/kg untuk dross bebas Pb tanpa Ag (Sep 2026), yang menunjukkan Ag memang dibayar secara signifikan.

### Cited Findings
- Konsentrat tembaga: pedagang menawarkan 90% payable Ag dengan ambang yang turun dari 90 g/t ke 50 g/t lalu 30 g/t. Untuk Ag >50 g/t sebagian tawaran naik ke 92% — [Fastmarkets, sulfur/pyrite/tolling in copper concentrate trade](https://www.fastmarkets.com/insights/sulfur-pyrite-tolling-new-levers-in-copper-concentrate-trade-sources/)
- RC umumnya dikenakan per unit logam payable (per gram/oz Ag) — [Datamine MineMarket](https://docs.dataminesoftware.com/MineMarket/5.5.3/F-Sales-and-Marketing/01-Sales-Marketing-Configuration/Contract-Charges/Refining-Charges.htm)
- Slime anoda biasanya diolah hidrometalurgi (melarutkan Cu, Fe, Ni), lalu residunya dilebur menjadi anoda doré — [911Metallurgist, Electrolytic Copper Refinery of Slimes](https://www.911metallurgist.com/electrolytic-copper-refinery-slimes)
- Tiongkok: timah ber-Ag (3% Ag) 600–750 元/kg (Sep 2026) [ASK pedagang] — [yjrhx.com](http://www.yjrhx.com/hy-xwdetail-1237.html) (via cuplikan pencarian). Pasta Alpha 338pt ber-Ag 411,55 [listing, 13 Jun 2026] — [1688 wiki](https://wiki.1688.com/zh/recycling/WKfoxoyx3sn4sg)

### Inferences
- Untuk slime dari elektrorefining Sn REMIND, asumsi payable Ag 85–92% (setelah RC) adalah rentang yang dapat dipertahankan berdasarkan proksi konsentrat Cu. Untuk lot kecil, minimum lot dan TC tetap dapat menggerus nilai bersih. Solder TV lama (Sn-Pb) umumnya miskin Ag, jadi kontribusi Ag mungkin kecil. Kadar Ag di umpan REMIND perlu diukur.

### Gaps
- Tidak ada skedul payable slime Ag dari refiner (Umicore, Heraeus, Antam LM, dll.) yang dipublikasikan.
- Kadar Ag pada raw solder REMIND tidak diketahui.
