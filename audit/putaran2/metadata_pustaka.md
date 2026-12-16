# Metadata Pustaka: Lima Entri (Putaran 2)

Tanggal akses web: 7 Desember 2026 (sesuai brief). Catatan: tanggal sistem mesin pada saat pengerjaan 6 Desember 2026; sesuaikan bila perlu.
Naskah tidak diubah. `paper/script/content.py` tidak diubah. Tidak ada commit.

## Tabel ringkasan

| Kunci | Status akses | Yang kurang sebelumnya | Entri IEEE lengkap siap tempel | URL yang dibuka |
|---|---|---|---|---|
| lme | Lengkap. Dokumen dibuka dan dibaca langsung. Tanggal terbit tidak tercetak di dokumen, sehingga memakai n.d. | Judul tidak persis; tanpa tanggal akses | London Metal Exchange, "Special Contract Rules for Tin: Quality: Tin and Tin Alloys – Ingot Tin, BS EN 610:1996 (Grade Designation 99.85)," London, UK, n.d. [Daring]. Tersedia: https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf [Diakses: 7 Des. 2026]. | https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Tin.pdf |
| us938 | Lengkap. Google Patents terbuka; 7 penemu tercantum | 4 dari 7 penemu tertulis | K. Govaerts dkk., "Solder and method for producing high purity lead," U.S. Patent 11 839 938 B2, 12 Des. 2023. | https://patents.google.com/patent/US11839938B2/en |
| us709 | Lengkap. Google Patents terbuka; 8 penemu tercantum | 4 dari 8 penemu tertulis | B. Yang dkk., "Vacuum refining furnace," U.S. Patent 9 540 709 B2, 10 Jan. 2017. | https://patents.google.com/patent/US9540709B2/en |
| yang2025 | Lengkap. Crossref terbuka; 8 penulis tercantum | 6 dari 8 penulis, dengan "dan" sebelum nama keenam | Y. Yang dkk., "Efficient electrolytic refining of crude solder assisted by additives in a fluosilicic acid system," *Materials*, vol. 18, no. 17, Art. no. 4122, 2025, doi: 10.3390/ma18174122. | https://api.crossref.org/works/10.3390/ma18174122 (DOI: https://doi.org/10.3390/ma18174122) |
| cn827 | Lengkap, dengan catatan romanisasi nama (lihat di bawah). Google Patents terbuka; 8 penemu tercantum dalam aksara Tionghoa | Tanpa nama penemu dan pemegang | W. Dai dkk., "Method for distilling and purifying crude tin alloy in vacuum," CN Patent 101570827B, 1 Sep. 2010. | https://patents.google.com/patent/CN101570827B/en |

Tidak ada entri yang tidak bisa dibuka.

## Daftar lengkap penulis dan penemu (urutan asli)

Entri IEEE memakai "dkk." (et al.) karena lebih dari enam nama, sesuai aturan IEEE yang juga dipakai untuk yang2025 di audit. Bila panitia menghendaki seluruh nama, daftar berikut bisa dipakai.

- **us938 (7 penemu, Google Patents):** Koen Govaerts; Pelle Lemmens; Kris Mannaerts; Jan Dirk A. Goris; Yves De Visscher; Charles Geenen; Bert Coletti. IEEE: K. Govaerts, P. Lemmens, K. Mannaerts, J. D. A. Goris, Y. De Visscher, C. Geenen, dan B. Coletti.
- **us709 (8 penemu, Google Patents):** Bin Yang; Bin Su; Jianren Pan; Wentong Tang; Wei Chen; Zefei Fan; Wenlin Li; Menglin Li. IEEE: B. Yang, B. Su, J. Pan, W. Tang, W. Chen, Z. Fan, W. Li, M. Li.
- **cn827 (8 penemu, Google Patents, aksara Tionghoa):** 戴卫平 (Dai Weiping); 速斌 (Su Bin); 曹劲松 (Cao Jinsong); 杨斌 (Yang Bin); 刘大春 (Liu Dachun); 马文会 (Ma Wenhui); 陈巍 (Chen Wei); 李贵 (Li Gui). IEEE: W. Dai, B. Su, J. Cao, B. Yang, D. Liu, W. Ma, W. Chen, G. Li (nama keluarga didahulukan, sesuai urutan Tionghoa).
- **yang2025 (8 penulis, Crossref):** Yuantao Yang; Zhaoyi Wang; Xuanbing Wang; Wanli Xu; Haibin Yuan; Qingdong Liu; Ruidong Xu; Linjing Yang. Inisial cocok dengan daftar di `audit/cek_sitasi.md` (B5).
- **lme:** tidak ada penulis; penerbit London Metal Exchange.

## Catatan dan yang perlu dicek tim

1. **cn827, romanisasi nama.** Google Patents hanya menampilkan aksara Tionghoa dan tidak memuat pinyin (dicek dua halaman: CN101570827B dan CN101570827A). Romanisasi di atas berasal dari `audit/cek_sitasi.md` B5 dan belum saya cocokkan dengan dokumen PDF paten. Sebelum entri ditempel, cocokkan dengan PDF paten asli.
2. **cn827 dan paten lain, pemegang paten.** Pemegang tercatat: Kunming Dingbang Technology Co., Ltd. (awal), kini Kunming Diboo Technology Co., Ltd. (us709 juga Kunming Diboo). Pemegang tidak dimasukkan ke entri, konsisten dengan format us938 dan us709 yang sudah ada. Tambahkan bila panitia meminta.
3. **lme, isi dokumen.** Dokumen hanya memuat grade 99.85 (Sn minimum 99,85%). Tidak ada grade 99.90. Klaim naskah "L3 katoda ≥99,9% Sn sesuai BS EN 610 [@lme]" tidak didukung dokumen ini. Ini di luar lingkup metadata dan diteruskan ke tim untuk keputusan naskah.
4. **lme, tanggal.** PDF memuat metadata tanggal pembuatan 3 Februari 2017, tetapi tanggal itu tidak tercetak di dokumen, sehingga tidak dipakai. Entri memakai n.d.
5. **yang2025, judul.** Crossref memakai huruf kapital pada setiap kata. Entri memakai huruf kapital awal kalimat, sama dengan `content.py`.
6. **Pemeriksaan juga dilakukan terhadap urutan penulis.** Nama yang2025 dari Crossref (ringkasan WebFetch) cocok dengan daftar di `audit/cek_sitasi.md`. Nama us938 dan us709 cocok dengan daftar di audit yang sama.
