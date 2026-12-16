# PENGUNCIAN BASELINE REQUIREMENT & DAFTAR SISA KONFLIK — WNID

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-16 14:36:00 WIB (UTC+07:00)
- **Topik:** Penguncian Requirement Dasar (WNID-DEC-012 s.d. WNID-DEC-017) & Audit Sisa Konflik
- **Subjek:** Penetapan modal awal IDR 10.000.000, penguncian baseline aturan/papan/ekonomi, serta daftar konflik & celah tersisa
- **Task ID:** WNID-002, WNID-003
- **Status:** NEEDS_DECISION

---

## 1. Requirement & Aturan Dasar yang Telah Dikunci (`APPROVED`)

Berdasarkan persetujuan Product Owner pada `2026-12-16` (`WNID-DEC-012` s.d. `WNID-DEC-017`), requirement berikut resmi dikunci sebagai baseline:

1. **Jumlah Pemain (`WNID-DEC-012`):** `3–6 pemain` pada versi digital (menambahkan pion ke-6 di atas 5 pion fisik).
2. **Standarisasi Ejaan (`WNID-DEC-013`):** Menggunakan ejaan papan permainan: **`SUMATRA`** dan **`Makasar`**.
3. **Representasi Uang (`WNID-DEC-014`):** Uang permainan di-generate secara digital oleh sistem (tanpa foto uang kertas fisik).
4. **Modal Awal Pemain (`WNID-DEC-017`):** Setiap pemain memulai dengan uang tunai **`IDR 10.000.000`** sesuai Rulebook Hal. 2–3.
5. **Gaji `START` & Pembangunan Rumah (`WNID-DEC-015`):** Melewati/menginjak garis `START` menerima gaji **`IDR 1.000.000`**; pembangunan rumah hanya dapat dilakukan jika pemain sudah memiliki Surat Tanah, maksimal **2 Rumah Subsidi** atau **1 Rumah OKB** *(syarat upgrade: sudah memiliki 2 Rumah Subsidi)* saat momen `START` setelah menerima gaji.
6. **Peta 45 Petak Lintasan Papan (`WNID-DEC-016`):** Mengacu penuh pada `wnid_board_layout_tile_map_verified.md` (`index 0–44` searah jarum jam + `ISOLATED_ZONE: BEKASI`):
   - `START`: `0` | `LAPAS`: `9` | `PAJAK TAHUNAN`: `18` | `PENGADILAN`: `27` | `PARKIRAN PUNGLI`: `36` | `TILANG`: `8`
   - `Takdir` (6 petak): `6, 11, 15, 22, 34, 42`
   - `Musibah` (5 petak): `14, 21, 35, 39, 43`
   - `Jalan TOL` bawaan (3 petak): `3, 20, 32` (+ petak Tol permanen dinamis dari kartu `T-23`, `T-24`, `T-29`, `M-15`)
   - `25 Kota / Surat Tanah`: sesuai `wnid_property_cards_database_verified.md` (termasuk `Index 10 = Pontianak`, `Index 40 = Bandung` dengan efek pasif bebas pungli di `PARKIRAN PUNGLI`).

---

## 2. Daftar Konflik & Celah Aturan yang Masih Tersisa

Hasil pemeriksaan lintas seluruh dokumen (`OFFICIAL_GAME/*`, `WNID_Project_Knowledge_Brief.md`, `DECISION_LOG.md`, dan `WNID-011`):

### A. Konflik / Perbedaan Antar-Dokumen Sumber
1. **Catatan Visual Belakang Kartu vs Peta Papan (Non-aturan):**
   - `wnid_musibah_cards_database_verified.md` (baris 23) masih menulis index petak Musibah `6, 18, 27, 39` (keliru; acuan resmi terkunci di `14, 21, 35, 39, 43`).
   - `wnid_takdir_cards_database_verified.md` (baris 31) masih menulis index petak Takdir `3, 14, 24, 34` (keliru; acuan resmi terkunci di `6, 11, 15, 22, 34, 42`).
   - *Rekomendasi:* Abaikan catatan index di dua dokumen kartu tersebut; `game-engine` hanya membaca peta papan (`WNID-DEC-016`). Dokumen asli tidak diubah sesuai batasan.
2. **Konflik Teks Kartu `T-24 WARISAN DISITA` vs Ringkasan Rulebook Hal. 8:**
   - `wnid_official_rulebook_verified.md` (Bagian 6.3, baris 168) menulis `T-24`: *"Surat Tanah **termurah** milik pemain -> berubah menjadi Tol."*
   - `wnid_takdir_cards_database_verified.md` (baris 178) menulis `T-24`: *"Satu Surat Tanah milikmu berubah menjadi Lokasi: TOL secara permanen"* (tidak mencantumkan kata "termurah").
   - *Pertanyaan ke PO:* Saat `T-24` aktif, apakah otomatis mengambil Surat Tanah **termurah**, atau pemain boleh **memilih** satu Surat Tanah miliknya?
3. **Konflik Dokumen Teknis (`WNID_Project_Knowledge_Brief.md` vs `DECISION_LOG.md`):**
   - `WNID_Project_Knowledge_Brief.md` (16 Des 2026) menyebut `Phaser.js`, `SQLite`, serta model host & save-resume sebagai *"usulan, belum menjadi arsitektur final"*.
   - Sementara `DECISION_LOG.md` (`WNID-DEC-008` s.d. `WNID-DEC-011`, 9 Des 2026) sudah mencatat status `APPROVED` untuk `React + TypeScript + Vite + Zustand + Three.js` (`OrthographicCamera`), `Node.js + Express/Fastify + Socket.IO`, host fleksibel (`HOST_AND_PLAY` / `DEDICATED_HOST`), dan atomic JSON save-resume + rejoin by name.
   - *Pertanyaan ke PO:* Mohon konfirmasi bahwa `WNID-DEC-008` s.d. `WNID-DEC-011` tetap menjadi baseline resmi proyek.
4. **Anomali Jumlah Foto `T-22 MAFIA TANAH`:**
   - Tercatat `Jumlah Kartu: 1x` (konsisten dengan total 40 lembar Kartu Takdir di Rulebook), namun kolom sumber mencantumkan 2 nama file (`IMG20261213164545.jpg`, `IMG20261213164608.jpg`). Perlu konfirmasi apakah tetap `qty = 1`.

### B. Celah Adaptasi Kartu Fisik ke Game Digital (`[OPEN QUESTION]`)
5. **Kartu Berbasis Umur Pemain (`M-18 AWAS ADA BOOMERS!!!` & `M-20 GENERASI SANDWICH`):**
   - Kartu menyebut *"pemain yang paling TUA UMURNYA"* dan *"PALING MUDA"*. Di game digital, apakah pemain wajib mengisi umur/tahun lahir saat masuk lobby, atau dipilih/ditentukan dengan cara lain?
6. **Kartu Interaksi Fisik / Perangkat (`T-06`, `T-07`, `T-08`):**
   - `T-06 RAYAP BESI DATANG!`: *"Semua Pemain harus berdiri selama satu putaran..."* (selain efek mekanis pemilik Medan dapat `IDR 200.000`).
   - `T-07 DIBUNGKAM`: *"tidak boleh bersuara/bicara; setiap tertangkap bicara bayar IDR 500.000 ke Negara."* (Di versi digital: diabaikan, pakai tombol lapor/klaim pelanggaran, atau diganti efek mute chat?).
   - `T-08 BATERAI SEKARAT`: *"Cek HP: >=50% aman, <50% bayar 500rb, <30% bayar 1jt, tidak bawa HP bayar 2jt."* (Di browser PC/iOS, Battery API dibatasi/tidak tersedia; apakah pemain menginput/memilih status baterai sendiri atau diganti mekanik digital lain?).
7. **Mode Batas Waktu & Perhitungan Total Aset (`wnid_player_guide_core_rules_verified.md` baris 62):**
   - Rulebook menyebut mode standar (*Last Man Standing*) dan mode batas waktu (contoh: `60 menit`) opsional; untuk perhitungan **Total Aset** saat waktu habis ada 2 variasi: memakai `100%` harga beli atau `50%` nilai likuidasi. Perlu ditetapkan apakah MVP mendukung mode batas waktu atau fokus *Last Man Standing* dulu.

### C. Pertanyaan Non-Rules yang Belum Diputuskan (`WNID-011`)
8. **3 Detail Perilaku Blueprint `WNID-011`:**
   - Konfirmasi takeover kursi yang masih tercatat `ONLINE` (`in-game name` sama).
   - Aturan resume `WAITING_FOR_RECLAIM` (wajib semua pemain lama online dulu atau host boleh lanjut).
   - Penanganan disconnect saat bukan giliran pemain tersebut (lanjut sampai gilirannya vs auto-pause).

## Tindakan Berikutnya
- **Product Owner:** Meninjau poin 2–8 di atas (terutama `T-24`, `M-18`/`M-20`, `T-06`–`T-08`, konfirmasi `WNID-DEC-008`–`011`, dan 3 poin `WNID-011`).
- **Agy:** Mengunci spesifikasi aturan final (`WNID-002`) dan mulai menyusun GDD (`WNID-010`) sesuai keputusan PO.
