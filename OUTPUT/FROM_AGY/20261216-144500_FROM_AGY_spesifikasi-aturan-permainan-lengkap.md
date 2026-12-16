# SPESIFIKASI ATURAN PERMAINAN LENGKAP (GAME RULES SPECIFICATION) — WNID

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-16 14:45:00 WIB (UTC+07:00)
- **Topik:** Spesifikasi Aturan Permainan & Matriks Status Verifikasi (`WNID-002`)
- **Subjek:** Konsolidasi aturan resmi WNI Simulator Digital berdasarkan `REF-001`–`REF-006` dan `WNID-DEC-012`–`WNID-DEC-022`
- **Task ID:** WNID-002
- **Status:** ANSWERED

---

## 1. Identitas & Batasan Dasar

- **Judul:** WNI Simulator — Survival Edition (adaptasi digital: WNID). `[VERIFIED: REF-001]`
- **Kapasitas Pemain Digital:** **3–6 pemain** (menambahkan pion ke-6 untuk versi digital dari 5 pion fisik). `[DECIDED: WNID-DEC-003, WNID-DEC-012]`
- **Standarisasi Ejaan:** Wilayah **`SUMATRA`** dan kota **`Makasar`** (mengikuti papan permainan). `[DECIDED: WNID-DEC-013]`
- **Uang Digital:** Dikelola dan di-generate secara digital oleh sistem (tanpa aset foto uang kertas). `[DECIDED: WNID-DEC-014]`

---

## 2. Setup Permainan

1. **Modal Awal:** Setiap pemain memulai di petak `START` (`index: 0`) dengan uang tunai **`IDR 10.000.000`**. `[VERIFIED: REF-001; DECIDED: WNID-DEC-017]`
2. **Input Umur di Lobby:** Sebelum permainan dimulai, setiap pemain menginput **umur** untuk keperluan resolusi kartu berbasis usia (`M-18`, `M-20`). `[DECIDED: WNID-DEC-021]`
3. **Konfigurasi Mode & Filter Kartu:**
   - Pilihan akhir permainan: *Last Man Standing*, **batas jumlah lap**, atau **voting pemain untuk menyelesaikan permainan**. `[VERIFIED: REF-001; DECIDED: WNID-DEC-022]`
   - Kartu **`T-06 RAYAP BESI DATANG!`** dan **`T-07 DIBUNGKAM`** berstatus **HOLD** pada set standar awal, dengan opsi toggle room untuk mengikutsertakan atau tidak. `[DECIDED: WNID-DEC-021]`
4. **Pemisahan Dek Kartu Fase Awal vs Fase Lanjutan (`Stopwatch`):** `[VERIFIED: REF-001, REF-005, REF-006]`
   - **Musibah (22 kartu):** Awal permainan hanya menggunakan **13 kartu tanpa icon timer (`M-01`–`M-13`)**. **9 kartu dengan icon timer (`M-14`–`M-22`)** dikocok masuk setelah **seluruh pemain aktif** melewati/mendarat di `START` sebanyak **2 kali** (`pass_start_count >= 2`).
   - **Takdir (40 lembar / 35 jenis; `T-22` = `1x`):** Awal permainan hanya menggunakan **24 lembar tanpa icon timer (`T-01`–`T-19`)** *(dikurangi `T-06`/`T-07` jika tidak diikutsertakan sesuai opsi room)*. **16 lembar dengan icon timer (`T-20`–`T-35`)** dikocok masuk setelah kondisi `pass_start_count >= 2` terpenuhi. `[VERIFIED: REF-001, REF-006; DECIDED: WNID-DEC-018, WNID-DEC-021]`
5. **Urutan Giliran:** Ditentukan sebelum giliran pertama dimulai (sesuai lobi/kesepakatan). `[VERIFIED: REF-001]`

---

## 3. Siklus Satu Giliran (*Core Gameplay Loop*)

1. **Pre-Roll (Opsional):** Pemain dapat memakai kartu simpan (`HANYA SEKALI PAKAI`) yang valid sebelum melempar dadu (mis. `T-03 KABUR AJA DULU`, `T-04 PEWARIS`), atau melakukan mekanisme keluar dari `LAPAS`. `[VERIFIED: REF-001, REF-006]`
2. **Lempar Dadu:** Pemain melempar **2 Dadu (`2d6`)** *(kecuali terkena efek `T-10 BUDAK KORPORAT TIPES`: 1 dadu; atau memakai `T-04 PEWARIS`: 3 dadu)*. Setelah lempar, pemain boleh memakai `T-05 MAIN DUKUN` jika punya. `[VERIFIED: REF-001, REF-002, REF-006]`
3. **Pergerakan Pion:** Pion maju searah jarum jam (`index 0` -> `44` -> `0`) sesuai total dadu *(kecuali saat efek `T-16 ARUS BALIK` aktif: berlawanan arah jarum jam tanpa gaji START)*. `[VERIFIED: REF-001, REF-003, REF-006]`
4. **Melewati / Mendarat di `START`:** Jika melewati atau berhenti di `START` dalam pergerakan normal, jalankan efek `START` terlebih dahulu (gaji `IDR 1.000.000` + opsi beli/upgrade rumah bagi yang sudah punya Surat Tanah). `[VERIFIED: REF-001, REF-002; DECIDED: WNID-DEC-015]`
5. **Resolusi Petak Tujuan:** Jalankan efek petak tempat pion berhenti. `[VERIFIED: REF-001, REF-002]`
6. **Aturan Dadu Kembar (*Double Dice*):** Jika 2 dadu menghasilkan angka kembar (dan tidak masuk ke aturan khusus keluar Lapas), setelah langkah (3)–(5) selesai, pemain **WAJIB menarik 1 Kartu TAKDIR** dan menjalankan efeknya. **Tidak ada lemparan dadu ekstra.** `[VERIFIED: REF-001, REF-002]`
7. **Akhir Giliran:** Giliran berpindah ke pemain aktif berikutnya searah urutan pemain. `[VERIFIED: REF-001]`

---

## 4. Peta 45 Petak & Resolusi Lokasi (`WNID-DEC-016`)

Lintasan utama mengacu penuh pada [wnid_board_layout_tile_map_verified.md](file:///f:/Project%20AI/WNID/REFERENCES/OFFICIAL_GAME/BOARD/wnid_board_layout_tile_map_verified.md) (`index 0`–`44`) + zona terisolir `BEKASI`:

- **`START` (`Index 0`):** Terima gaji **`IDR 1.000.000`** dari Negara; setelah itu boleh membeli/upgrade bangunan pada Surat Tanah yang sudah dimiliki (`maks. 2 Rumah Subsidi` atau `1 Rumah OKB` dengan mengganti 2 Rumah Subsidi). `[VERIFIED: REF-001, REF-002; DECIDED: WNID-DEC-015]`
- **`KOTA / SURAT TANAH` (25 petak; `Index 1,2,4,5,7` Sumatra; `10,12,13,16,17` Kalimantan; `19,23,24,25,26` Sulawesi; `28,29,30,31,33` Papua; `37,38,40,41,44` Jawa):**
  - Tanpa pemilik: boleh beli sesuai harga tanah pada [wnid_property_cards_database_verified.md](file:///f:/Project%20AI/WNID/REFERENCES/OFFICIAL_GAME/MONEY_AND_PROPERTY/wnid_property_cards_database_verified.md). `[VERIFIED: REF-001, REF-004]`
  - Dimiliki pemain lain: wajib bayar sewa (`Kosong`, `Subsidi 1`, `Subsidi 2`, `Rumah OKB`). Jika pemilik sedang berada di `LAPAS`, sewa dibayarkan ke **Negara**. `[VERIFIED: REF-001]`
  - Dimiliki Negara (sitaan/bangkrut): wajib bayar sewa ke **Negara**. `[VERIFIED: REF-001]`
  - Dimiliki sendiri: tidak ada efek. `[VERIFIED: REF-001]`
- **`TAKDIR` (`Index 6, 11, 15, 22, 34, 42`):** Tarik 1 Kartu TAKDIR teratas dan jalankan (atau simpan ke tangan jika bertanda `HANYA SEKALI PAKAI`, maksimal 2 kartu simpan per pemain). `[VERIFIED: REF-001, REF-006; DECIDED: WNID-DEC-016]`
- **`MUSIBAH` (`Index 14, 21, 35, 39, 43`):** Tarik 1 Kartu MUSIBAH teratas, lempar 1 dadu (`1d6`), jalankan efek tier `5–6` (Ringan), `3–4` (Sedang), atau `1–2` (Brutal). *(Catatan: indeks `6, 18, 27, 39` pada keterangan belakang kartu Musibah dan `3, 14, 24, 34` pada keterangan belakang kartu Takdir dicatat sebagai catatan non-aturan yang tidak digunakan).* `[VERIFIED: REF-001, REF-005; DECIDED: WNID-DEC-016]`
- **`TILANG` (`Index 8`):** Bayar denda **`IDR 500.000`** ke Negara. `[VERIFIED: REF-001]`
- **`LAPAS` (`Index 9`):** Selama berada di dalam `LAPAS`, seluruh pendapatan sewa Surat Tanah miliknya masuk ke Negara. Cara keluar: (1) lempar 2 dadu kembar di gilirannya, (2) bayar tebusan **`IDR 1.500.000`** ke Negara, atau (3) otomatis bebas setelah melewati **3 putaran/giliran**. `[VERIFIED: REF-001]`
- **`PAJAK TAHUNAN` (`Index 18`):** Bayar **`IDR 500.000 × jumlah Surat Tanah`** yang dimiliki ke Negara. `[VERIFIED: REF-001]`
- **`PENGADILAN` (`Index 27`):** Lempar `1d6`: `5–6` terima **`IDR 1.000.000`** dari Negara; `3–4` masuk `LAPAS` + denda **`IDR 1.500.000`**; `1–2` masuk `LAPAS` + denda **`ceil(50% × uang tunai)`**. `[VERIFIED: REF-001]`
- **`PARKIRAN PUNGLI` (`Index 36`):** Bayar **`IDR 1.000.000`** ke Negara (**GRATIS** jika memiliki Surat Tanah **Bandung** `index 40`). `[VERIFIED: REF-001, REF-004]`
- **`JALAN TOL` (`Index 3, 20, 32` + TOL permanen hasil kartu):** Bayar **`IDR 500.000`** ke Negara, lalu boleh *teleport* ke lokasi TOL aktif mana pun di papan. `[VERIFIED: REF-001, REF-003]`
- **`BEKASI` (Zona Terisolir / Off-Track):** Tempat pengasingan pion sementara (skip giliran sesuai kartu, lalu kembali ke lokasi terakhir sebelum ke Bekasi) dan pembuangan permanen token rumah hanyut. `[VERIFIED: REF-001]`

---

## 5. Aturan Khusus Kartu yang Ditetapkan (`WNID-DEC-018` s.d. `WNID-DEC-021`)

- **`T-22 MAFIA TANAH`:** Jumlah kartu dalam dek adalah **`1x`** (total fisik dek Takdir = **40 lembar**). `[DECIDED: WNID-DEC-018]`
- **`T-24 WARISAN DISITA`:** Pemain yang menarik kartu **memilih sendiri** 1 Surat Tanah miliknya untuk diubah secara permanen menjadi `JALAN TOL` (terlepas dari harganya). `[DECIDED: WNID-DEC-019]`
- **`M-18 AWAS ADA BOOMERS!!!` & `M-20 GENERASI SANDWICH`:** Penentuan pemain paling tua dan paling muda menggunakan **data umur yang diinput pemain di lobby sebelum permainan dimulai**. `[DECIDED: WNID-DEC-021]`
- **`T-06 RAYAP BESI DATANG!` & `T-07 DIBUNGKAM`:** Di-**hold** terlebih dahulu; disediakan fitur opsi room untuk mengikutsertakan atau tidak. `[DECIDED: WNID-DEC-021]`
- **`T-08 BATERAI SEKARAT`:** Saat pemain menarik kartu ini, muncul **pop-up** bagi pemain tersebut untuk mengisi persentase baterai HP-nya (atau pilihan tidak bawa HP), lalu efek denda kartu dieksekusi sesuai input (`>=50%` aman; `<50%` bayar `500.000`; `<30%` bayar `1.000.000`; tidak bawa HP bayar `2.000.000`). `[DECIDED: WNID-DEC-021]`

---

## 6. Likuidasi, Kebangkrutan, & Kondisi Kemenangan

- **Likuidasi Wajib (`50%` dibulatkan ke atas):** Jika uang tunai tidak cukup membayar kewajiban (sewa, pajak, denda, aksi kartu, efek lokasi), pemain **wajib menjual** aset ke Negara seharga **`ceil(0.5 × harga beli)`** (bangunan di kota terkait harus dijual bertahap sebelum Surat Tanahnya dijual). Aset yang dijual ke Negara menjadi milik Negara dan tetap memungut sewa untuk Negara. `[VERIFIED: REF-001, REF-002]`
- **Bangkrut & Eliminasi:** Jika seluruh aset habis terjual dan kewajiban belum lunas, pemain **BANGKRUT (tereliminasi)**. Kekurangan pembayaran ke pemain penagih dilunasi oleh Negara, dan sisa aset diserahkan ke Negara (tetap aktif memungut sewa). `[VERIFIED: REF-001]`
- **Kondisi Kemenangan:** `[VERIFIED: REF-001, REF-002; DECIDED: WNID-DEC-022]`
  1. **Mode Standar (*Last Man Standing*):** Pemain terakhir yang tidak bangkrut menjadi pemenang (*THE REAL WNI*).
  2. **Mode Batas Lap / Voting Selesai:** Permainan dapat dikonfigurasi menggunakan batas jumlah lap tertentu atau diselesaikan melalui mekanisme voting pemain. *(Detail teknis rumus Total Aset `100%` harga beli vs `50%` likuidasi dan ambang quorum vote dicatat untuk diselesaikan di `WNID-003`/`WNID-010`).*

---

## 7. Matriks Status Verifikasi (`WNID-002`)

| Domain Aturan | Status | Acuan Utama |
|---|---|---|
| Jumlah pemain digital (`3–6`), ejaan (`SUMATRA`/`Makasar`), uang digital | `VERIFIED & LOCKED` | `WNID-DEC-012`, `013`, `014` |
| Modal awal (`IDR 10.000.000`), gaji START (`IDR 1.000.000`), syarat bangunan | `VERIFIED & LOCKED` | `REF-001`, `REF-002`, `WNID-DEC-015`, `017` |
| Peta 45 petak (`index 0–44`) & zona `BEKASI` | `VERIFIED & LOCKED` | `REF-003`, `WNID-DEC-016` |
| Data 25 Surat Tanah (harga, sewa 4 tier, biaya bangunan, pasif Bandung) | `VERIFIED & LOCKED` | `REF-004` |
| Siklus giliran, dadu kembar, resolusi semua petak, likuidasi, bangkrut | `VERIFIED & LOCKED` | `REF-001`, `REF-002` |
| Dek 22 Kartu Musibah (`M-01`–`M-22`) & 40 lembar Kartu Takdir (`T-01`–`T-35`) | `VERIFIED & LOCKED` | `REF-005`, `REF-006`, `WNID-DEC-018`, `019`, `021` |
| Mode batas lap & voting selesai (detail quorum vote & rumus Total Aset) | `PARTIAL (OPEN DETAIL)` | `WNID-DEC-022` (dilanjutkan ke `WNID-003` / `WNID-010`) |
