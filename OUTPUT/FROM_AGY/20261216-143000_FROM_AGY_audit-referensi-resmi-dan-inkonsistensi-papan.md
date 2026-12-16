# AUDIT REFERENSI RESMI & PEMBAHASAN INKONSISTENSI — WNID

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-16 14:30:00 WIB (UTC+07:00)
- **Topik:** Audit Struktur `REFERENCES/OFFICIAL_GAME/` dan Pembahasan Inkonsistensi Peta Papan & Aturan
- **Subjek:** Inventarisasi sumber resmi, validasi indeks petak papan, pencatatan keputusan PO, dan daftar klarifikasi tersisa
- **Task ID:** WNID-001, WNID-002, WNID-003
- **Status:** NEEDS_DECISION

---

## 1. Hasil Pemeriksaan Langsung `REFERENCES/OFFICIAL_GAME/`

Pemeriksaan dilakukan langsung pada setiap subfolder di `F:\Project AI\WNID\REFERENCES\OFFICIAL_GAME\` tanpa memindahkan, mengganti nama, menyalin, atau mengubah file sumber asli.

| Subfolder | File Ditemukan | Ukuran | Status Kelengkapan |
|---|---|---:|---|
| `MONEY_AND_PROPERTY/` | `wnid_property_cards_database_verified.md` | 18.260 B | Memuat 25 kartu Surat Tanah. **Belum tersedia:** foto fisik 25 kartu dan referensi token Rumah Subsidi/OKB. *(Catatan: Uang permainan diputuskan di-generate secara digital oleh PO).* |
| `CARDS/` | `wnid_musibah_cards_database_verified.md`<br>`wnid_takdir_cards_database_verified.md` | 17.413 B<br>24.713 B | Memuat 22 Kartu Musibah (`M-01`–`M-22`) dan 35 jenis / 40 lembar Kartu Takdir (`T-01`–`T-35`). **Belum tersedia:** file foto fisik kartu dan foto tampak belakang. |
| `RULEBOOK/` | `wnid_official_rulebook_verified.md` | 15.393 B | Memuat ekstraksi Rulebook Hal. 1–9. **Belum tersedia:** file foto fisik halaman rulebook. |
| `PLAYER_GUIDE/` | `wnid_player_guide_core_rules_verified.md` | 4.731 B | Memuat ekstraksi 2 sisi Panduan Pemain. **Belum tersedia:** file foto fisik `Player Guide 1.jpg` & `Player Guide 2.jpg`. |
| `BOARD/` | `wnid_board_layout_tile_map_verified.md` | 15.310 B | Memuat peta 45 petak (`index 0`–`44`) dan zona `BEKASI`. **Belum tersedia:** file foto fisik papan. |
| `DICE/` | *(Kosong — 0 file)* | - | Rulebook menyebut `2x` Dadu `d6`; belum ada referensi/foto di folder ini. |
| `PAWN_AND_TOKENS/` | *(Kosong — 0 file)* | - | Rulebook menyebut `5x` Pion Akrilik fisik (ditambah menjadi 6 pion untuk versi digital) dan `30x` Token Rumah Bolak-balik; belum ada referensi/foto di folder ini. |

### Catatan Versi, Duplikasi, & Referensi Visual Lain
- **Duplikasi lintas lokasi:** Ke-6 file `wnid_*_verified.md` di `REFERENCES/OFFICIAL_GAME/*/` memiliki salinan **100% identik (hash SHA-256 sama)** di root workspace (`F:\Project AI\WNID\wnid_*.md`). Tidak ditemukan versi revisi berbeda di dalam folder.
- **Folder visual `REFERENCES/` lainnya:** `BOARD_DESIGN/`, `CARDS/`, `GAME_PIECES/`, `UI_UX/`, dan `VISUAL_INSPIRATION/` masih berisi 0 file.
- **Referensi foto fisik yang dirujuk di dalam dokumen (belum diunggah ke workspace):**
  - Rulebook: `2 Rulebook Hal 1.jpg`, `5 Rulebook Hal 2.jpg`, `9 Hal 3.jpg`, `10 Hal 4.jpg`, `13 Rulebook Hal 5-6.jpg`, `14 Rulebook Hal 5 Detail A.jpg`, `15 Rulebook Hal 5-6 Detail A.jpg`, `16 Rulebook Hal 6 Detail A.jpg`, `17 Rulebook Hal 7.jpg`, `18 Rulebook Hal 8.jpg`, `20 Rulebook Hal 8 Detail B.jpg`, `21 Rulebook Hal 8 Detail C.jpg`, `22 Rulebook Hal 9.jpg`.
  - Player Guide: `Player Guide 1.jpg`, `Player Guide 2.jpg`.
  - Papan: `Board 1.jpg` s.d. `Board 9.jpg`, `Board All.jpg`, `Board All_2.jpg`.
  - Surat Tanah: 25 file `<Wilayah>-<Kota>.jpg`.
  - Musibah: 22 foto `IMG20261213163322.jpg`–`IMG20261213163907.jpg` + `Tampak Belakang.jpg`.
  - Takdir: 41 foto `IMG20261213164023.jpg`–`IMG20261213164618.jpg` + `Tampak Belakang_2.jpg`.

---

## 2. Hubungan Antar-Database dan Dokumen Aturan

1. **`wnid_official_rulebook_verified.md` (Induk Aturan):** Mengatur setup, modal awal, pemisahan dek berikon *stopwatch* (`pass_start_count >= 2` semua pemain aktif), alur giliran, resolusi setiap tipe petak, pembangunan rumah di `START`, zona terisolir `BEKASI`, Tol permanen, likuidasi paksa `50%`, eliminasi, dan menang/kalah.
2. **`wnid_player_guide_core_rules_verified.md` (Ringkasan Giliran & Kondisi Akhir):** Mengonfirmasi urutan giliran, aturan dadu kembar (ambil 1 Kartu Takdir setelah efek lokasi, tanpa lempar ulang), gaji `START`, serta formula likuidasi `ceil(0.5 × harga_beli)` dan urutan penjualan bangunan sebelum Surat Tanah.
3. **`wnid_board_layout_tile_map_verified.md` (Peta Lintasan):** Memetakan aturan lokasi pada rulebook ke `45` petak (`index 0`–`44` searah jarum jam) + `ISOLATED_ZONE: BEKASI`.
4. **`wnid_property_cards_database_verified.md` (Ekonomi Properti):** Terhubung ke peta papan melalui `tile_index` (25 kota pada 5 pulau) dan ke rulebook melalui tarif sewa 4 tingkat, biaya bangun/upgrade, likuidasi, serta kemampuan pasif **Bandung** (`index 40`: gratis di `PARKIRAN PUNGLI` `index 36`).
5. **`wnid_musibah_cards_database_verified.md` & `wnid_takdir_cards_database_verified.md` (Dek Kartu):** Terhubung ke rulebook melalui pemisahan fase awal/lanjutan (*stopwatch*), batas simpan maksimal 2 kartu `HANYA SEKALI PAKAI` (`T-01`–`T-05`), mekanik `BEKASI` (`M-05`, `M-14`, `M-21`, `T-34`), serta 4 pemicu **Tol Permanen** (`T-23`, `T-24`, `T-29`, `M-15`).

---

## 3. Pembahasan Inkonsistensi Peta Papan (Poin 1a – 1i)

Berikut hasil perbandingan antara daftar index yang disampaikan Product Owner (1a–1i) terhadap isi aktual `wnid_board_layout_tile_map_verified.md`, `wnid_property_cards_database_verified.md`, `wnid_musibah_cards_database_verified.md`, dan `wnid_takdir_cards_database_verified.md`:

| Poin PO | Daftar Index PO | Data di Peta Papan (`board_layout`) | Data di Catatan Belakang Kartu | Status & Pembahasan |
|---|---|---|---|---|
| **1a. START** | `0` | `0` (`CORNER_START`) | — | **KONSISTEN.** |
| **1b. LAPAS** | `9` | `9` (`CORNER_JAIL`) | — | **KONSISTEN.** |
| **1c. PARKIRAN PUNGLI** | `36` | `36` (`CORNER_PUNGLI`) | — | **KONSISTEN.** |
| **1d. TILANG** | `8` | `8` (`FINE`, Sumatra) | — | **KONSISTEN.** |
| **1e. Takdir** | `6, 11, 15, 22, 34, 42` | `6, 11, 15, 22, 34, 42` (6 petak) | `wnid_takdir_cards_database_verified.md` baris 31 menulis `3, 14, 24, 34` | **KONSISTEN dengan Peta Papan.** Catatan visual di dokumen kartu Takdir baris 31 **keliru** karena `3` = Jalan TOL, `14` = Musibah, dan `24` = Palu. |
| **1f. Musibah** | `10, 14, 21, 35, 39, 43` | `14, 21, 35, 39, 43` (5 petak). **`10` = Pontianak** (`CITY`, Kalimantan) | `wnid_musibah_cards_database_verified.md` baris 23 menulis `6, 18, 27, 39` | **INKONSISTENSI KRITIS (`[CONFLICT]`).** Lihat pembahasan khusus di bawah. |
| **1g. Pajak Tahunan** | `18` | `18` (`CORNER_TAX`) | Dokumen Musibah baris 23 sempat menulis `18` sebagai Musibah | **KONSISTEN dengan Peta Papan.** Catatan di dokumen Musibah baris 23 keliru. |
| **1h. Pengadilan** | `27` | `27` (`CORNER_COURT`) | Dokumen Musibah baris 23 sempat menulis `27` sebagai Musibah | **KONSISTEN dengan Peta Papan.** Catatan di dokumen Musibah baris 23 keliru. |
| **1i. Jalan TOL** | `3, 20, 32` + konversi kartu | `3, 20, 32` (3 petak bawaan) + 4 kartu konversi permanen (`T-23`, `T-24`, `T-29`, `M-15`) | Dokumen Takdir baris 31 sempat menulis `3` sebagai Takdir | **KONSISTEN dengan Peta Papan & Rulebook.** Catatan di dokumen Takdir baris 31 keliru. Di *game engine*, daftar petak TOL harus bersifat **dinamis per sesi** karena kartu dapat mengubah Surat Tanah menjadi TOL permanen. |

### Pembahasan Khusus Poin 1f (`Musibah` Index `10` vs `Pontianak`)
1. Pada `wnid_board_layout_tile_map_verified.md` (Bagian 1, 2, dan 4), total petak papan adalah **45 petak** (`0`–`44`), dengan komposisi:
   - `5` petak sudut (`0, 9, 18, 27, 36`)
   - `25` petak kota (5 kota per wilayah pulau)
   - `6` petak Takdir (`6, 11, 15, 22, 34, 42`)
   - `5` petak Musibah (`14, 21, 35, 39, 43`)
   - `3` petak Jalan TOL (`3, 20, 32`)
   - `1` petak Tilang (`8`)
   *(Total: `5 + 25 + 6 + 5 + 3 + 1 = 45` petak).*
2. Pada sisi Kalimantan (`index 9` s.d. `17`), urutan yang tertulis di peta papan dan database Surat Tanah adalah:
   - `9` LAPAS, **`10` Pontianak**, `11` Takdir, `12` Palangkaraya, `13` Balikpapan, `14` Musibah, `15` Takdir, `16` Samarinda, `17` IKN.
3. Jika **`Index 10` menjadi `Musibah`**, maka akan terjadi tabrakan dengan **`Pontianak`** (`tile_index: 10` di `wnid_property_cards_database_verified.md`), sehingga Kalimantan hanya memiliki 4 kota (atau total papan menjadi 46 petak).
4. **Tindakan yang dibutuhkan:** Mohon konfirmasi PO apakah `Index 10` tetap **Pontianak** (dan daftar `Musibah` yang benar adalah `14, 21, 35, 39, 43`), ataukah susunan petak di sisi Kalimantan pada papan fisik asli berbeda (jika berbeda, mohon konfirmasi posisi `Pontianak`).

### Temuan Inkonsistensi Lainnya pada Dokumen Sumber
- **Anomali jumlah foto `T-22 MAFIA TANAH`:** `wnid_takdir_cards_database_verified.md` baris 167 menulis `Jumlah Kartu: 1x` (agar total kartu Takdir tetap 40 lembar), namun mencantumkan 2 nama file sumber (`IMG20261213164545.jpg`, `IMG20261213164608.jpg`). Perlu konfirmasi apakah 2 file itu foto dari 1 lembar yang sama atau memang ada 2 lembar.
- **Bagian 8 pada `wnid_official_rulebook_verified.md`:** Masih tertulis `[OPEN QUESTION]` / "Belum Diekstrak" untuk peta papan, 25 Surat Tanah, 22 Musibah, dan 40 Takdir, padahal keempat file databasenya sudah tersedia di `REFERENCES/OFFICIAL_GAME/`.

---

## 4. Keputusan Product Owner yang Dicatat (2026-12-16)

Berdasarkan arahan PO pada sesi 2026-12-16, keputusan berikut dicatat ke `protocol/DECISION_LOG.md`:
1. **`WNID-DEC-012` (Kapasitas Pemain Digital):** Meskipun permainan fisik maksimal 5 pemain (5 pion), WNID versi digital ditetapkan **mendukung maksimal 6 pemain (`3–6 pemain`)**, sehingga perlu 1 pion tambahan (pion ke-6) di versi digital.
2. **`WNID-DEC-013` (Standarisasi Ejaan Wilayah & Kota):** Versi digital mengikuti ejaan papan permainan, yaitu **`SUMATRA`** (bukan `SUMATERA`) dan **`Makasar`** (bukan `Makassar`).
3. **`WNID-DEC-014` (Representasi Uang Digital):** Uang dalam game digital **di-generate oleh sistem**, sehingga tidak memerlukan pemindaian/aset foto uang kertas fisik.
4. **`WNID-DEC-015` (Gaji Melewati START & Syarat Pembangunan Rumah):** Setiap menginjak atau melewati garis `START`, pemain menerima gaji **`IDR 1.000.000`**; pemain baru dapat membangun rumah apabila **sudah memiliki Surat Tanah** dengan batas per kota maksimal **2 Rumah Subsidi** atau **1 Rumah OKB** *(syarat upgrade: sudah memiliki 2 Rumah Subsidi)*. *(Catatan: aturan waktu pembangunan tetap mengikuti Rulebook Hal. 7 saat melewati/mendarat di START).*

---

## 5. Pertanyaan Terbuka yang Membutuhkan Konfirmasi PO (`WNID-003`)

1. **Konflik `Index 10` (`Musibah` vs `Pontianak`):** Apakah `Index 10` tetap **Pontianak** (sehingga Musibah di `14, 21, 35, 39, 43`), atau ada pergeseran petak di sisi Kalimantan?
2. **Konflik Modal Awal Pemain (`IDR 2.000.000` vs `IDR 10.000.000`):**
   - Pada arahan poin 3 tertulis *"gaji awal 2 juta dan setiap menginjak/melewati garis start dapat 1 juta"*.
   - Pada `wnid_official_rulebook_verified.md` Hal. 2–3 tercatat **Modal Awal Pemain = `IDR 10.000.000`** (`3×2jt + 3×1jt + 1×500rb + 1×200rb + 2×100rb + 2×50rb`), sedangkan catatan konflik Hal. 6 menyebut cetakan sudut `START` di papan (`Board All.jpg`) sempat terbaca `IDR 2 Juta`.
   - Mohon konfirmasi PO: apakah **modal awal bermain tetap `IDR 10.000.000`** sesuai Rulebook (dan angka 2 juta tadi merujuk pada cetakan lama di sudut START yang dikoreksi menjadi 1 juta), **ATAU** PO memang ingin mengubah **modal awal pemain menjadi `IDR 2.000.000`**?
3. **Konfirmasi Teknis `WNID-011` & Baseline Tech Stack:**
   - 3 pertanyaan perilaku pada blueprint `WNID-011` (takeover kursi `ONLINE`, syarat resume `WAITING_FOR_RECLAIM`, dan auto-pause vs lanjut saat disconnect di luar giliran).
   - Konfirmasi apakah `WNID-DEC-008` s.d. `WNID-DEC-011` (`Three.js`, host laptop fleksibel, atomic JSON save-resume, rejoin by name) tetap berlaku menimpa catatan umum di `WNID_Project_Knowledge_Brief.md`.

## Tindakan Berikutnya
- **Product Owner:** Memberikan konfirmasi atas poin `Index 10` (Musibah vs Pontianak), modal awal (`IDR 10.000.000` vs `IDR 2.000.000`), serta 3 pertanyaan perilaku `WNID-011`.
- **Agy:** Melanjutkan penyelesaian spesifikasi aturan (`WNID-002`) dan persiapan GDD (`WNID-010`) setelah klarifikasi di atas terjawab.
- **Codex:** Menunggu sampai `WNID-002`, `WNID-010`, `WNID-012`, dan `WNID-013` disetujui sebelum memulai implementasi `P2`.
