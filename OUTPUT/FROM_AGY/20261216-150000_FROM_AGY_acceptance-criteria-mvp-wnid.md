# ACCEPTANCE CRITERIA MVP — WNI SIMULATOR DIGITAL (WNID)

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-16 15:00:00 WIB (UTC+07:00)
- **Topik:** Acceptance Criteria MVP (`WNID-012`)
- **Subjek:** Kriteria penerimaan terukur untuk implementasi `P2` (Codex) dan verifikasi/SIT `P3` (Agy & PO)
- **Task ID:** WNID-012, WNID-013
- **Status:** NEEDS_DECISION

---

## 1. Tujuan & Acuan

Dokumen ini menetapkan kriteria penerimaan (*Acceptance Criteria*) yang wajib dipenuhi agar MVP WNID dinyatakan siap untuk **SIT (`P3`)** dan rilis awal browser PC/mobile, berdasarkan:
- `WNID_CONFIGURATION.md` (Bagian 7)
- `protocol/DECISION_LOG.md` (`WNID-DEC-001` s.d. `WNID-DEC-027`)
- `WNID-002` ([20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md))
- `WNID-010` GDD ([20261216-145500_FROM_AGY_dokumen-desain-game-gdd-wnid.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-145500_FROM_AGY_dokumen-desain-game-gdd-wnid.md))
- `WNID-011` Blueprint Arsitektur ([20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md) & [20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md))

---

## 2. Kriteria Penerimaan per Domain

### A. Arsitektur & Pemisahan Layer (`AC-ARCH`)
1. **`game-engine` Murni & Independen:** Paket `packages/game-engine` tidak mengimpor `three`, `react`, `socket.io`, `fs`, maupun API DOM/`window`, dan dapat dijalankan penuh melalui test deterministik (`Vitest`) dengan RNG yang dapat di-inject.
2. **Otoritas State di Server:** Seluruh mutasi game state hanya terjadi di `host-server` melalui command yang tervalidasi skema (`shared-protocol`) dan `expectedVersion === stateVersion`; klien tidak dapat memanipulasi saldo, hasil dadu, atau giliran pemain lain.
3. **Zero Internet / Cloud Dependency:** Seluruh aset statis UI, font/ikon, library 3D, dan komunikasi multiplayer disajikan lokal dari `host-server` tanpa panggilan CDN atau layanan cloud eksternal.

### B. Multiplayer LAN & Room Lifecycle (`AC-NET`)
1. **Kapasitas 3–6 Pemain via LAN:** Room mendukung minimal 3 dan maksimal 6 pemain (`WNID-DEC-012`) pada jaringan Wi-Fi/LAN yang sama; kurang dari 3 pemain tidak bisa memulai permainan.
2. **Dua Mode Host Laptop (`WNID-DEC-009`):**
   - `HOST_AND_PLAY`: Host ikut menempati salah satu dari 3–6 kursi dari browser laptop (`localhost`).
   - `DEDICATED_HOST`: Laptop menjadi papan utama/konsol kontrol (`HOST_OBSERVER`) tanpa memakan kuota 3–6 pemain.
3. **Kemudahan Join LAN:** Host menampilkan `roomCode`, alamat IP LAN (`http://192.168.x.x:PORT`), dan **QR Code**; klien di perangkat lain dapat bergabung melalui browser.
4. **Konsistensi State & Validasi Giliran:** Seluruh klien menerima `STATE_SNAPSHOT` / `GAME_EVENTS_EMITTED` yang sinkron. Command aksi giliran dari pemain yang bukan giliran aktif ditolak server dengan `ERROR_EVENT`.

### C. Save–Resume, Rejoin, & Bot Substitution (`AC-SESS`)
1. **Atomic Save Lokal:** `host-server` menyimpan snapshot sesi secara otomatis setiap perubahan `stateVersion` (dan manual via tombol Simpan/Jeda) ke `./data/saves/` menggunakan *atomic write* (`.tmp` -> rename `.json`).
2. **Resume Langsung Lanjut (`WNID-DEC-027`):** Host dapat memuat file save dari menu awal dan **langsung melanjutkan permainan** pada `stateVersion`, giliran, posisi, dan aset terakhir tanpa wajib menunggu seluruh pemain lama online.
3. **Rejoin Wajib IGN Sama (`WNID-DEC-025`):** Pemain yang kembali bergabung ke sesi berjalan/hasil resume harus menggunakan **ID / *in-game name* (IGN) yang sama** (case-insensitive setelah trim); nama baru yang tidak ada di daftar kursi sesi ditolak saat game sudah berjalan.
4. **Penggantian Bot Sementara (`WNID-DEC-027`):** Pemain yang *leave*, terputus, atau belum login saat resume otomatis ditandai `BOT_CONTROLLED` dan gilirannya dijalankan oleh Bot deterministik sehingga permainan tidak macet. Saat pemain asli login kembali memakai IGN yang sama (selama kursi tidak `ONLINE`), kendali kembali ke pemain tersebut.
5. **Takeover Kursi `ONLINE` Di-Hold (`WNID-DEC-025`):** Percobaan masuk dengan IGN yang kursinya masih berstatus `ONLINE` ditolak (takeover paksa belum diaktifkan).

### D. Papan 3D Classic Isometric & Kamera (`AC-3D`)
1. **Papan Pentagon 45 Petak + `BEKASI` (`WNID-DEC-016`):** Menampilkan papan segilima searah jarum jam (`index 0`–`44` sesuai `REF-003`), warna 5 wilayah (`SUMATRA`, `KALIMANTAN`, `SULAWESI`, `PAPUA`, `JAWA`), ejaan baku `SUMATRA` & `Makasar` (`WNID-DEC-013`), zona `BEKASI`, serta area dek `MUSIBAH` & `TAKDIR`.
2. **Representasi Objek Dinamis:**
   - 6 pion berbeda warna yang tidak saling menutupi saat berada di petak yang sama.
   - Penanda kepemilikan kota dan visual bangunan (`1 Rumah Subsidi`, `2 Rumah Subsidi`, atau `1 Rumah OKB` dengan 2 Rumah Subsidi hilang saat upgrade `WNID-DEC-024`).
   - Penanda visual petak `JALAN TOL` permanen hasil konversi kartu.
3. **Kontrol Kamera Isometric (`WNID-DEC-002`):**
   - Menggunakan `OrthographicCamera` sudut isometric klasik dengan **rotasi/orbit bebas terkunci**.
   - **PC:** Drag mouse untuk pan, scroll wheel untuk zoom, plus tombol `+`, `-`, `Reset View`.
   - **Mobile/Touch:** Drag 1 jari untuk pan (tanpa salah memicu tap), pinch 2 jari untuk zoom, plus tombol `+`, `-`, `Reset View`.
   - **Clamping:** Zoom dan pan dibatasi agar papan selalu terbaca dan tidak terseret keluar layar.

### E. UI/UX Responsif PC & Mobile (`AC-UI`)
1. **Lobby Lengkap:** Klien dapat mengisi IGN, **umur** (`WNID-DEC-021`), dan memilih pion; Host dapat memilih mode akhir (*Last Man Standing* / Batas Lap / aktifkan Voting Selesai) dan toggle kartu `T-06`/`T-07` (default: hold/nonaktif).
2. **Responsivitas Layar:** Seluruh aksi (lempar dadu, beli tanah, bangun rumah di `START`, pakai kartu simpan, pop-up `T-08`, pilih kota `T-24` & teleport `TOL`, jual aset likuidasi, dan voting selesai) dapat dilakukan dengan nyaman pada viewport desktop (`>= 1280×720`) maupun mobile (`360×640`–`430×932`) tanpa konten terpotong atau tombol tidak dapat diklik.

### F. Aturan Inti & Dek Kartu (`AC-RULES`)
1. **Setup & Ekonomi (`WNID-DEC-014`, `015`, `017`):** Uang dikelola digital; setiap pemain mulai di `START` (`index 0`) dengan **`IDR 10.000.000`**; melewati/mendarat di `START` memberi gaji **`IDR 1.000.000`** dan membuka pembelian/upgrade bangunan hanya bagi pemilik Surat Tanah.
2. **Siklus Giliran & Dadu Kembar:** Lempar `2d6`, maju searah jarum jam, resolusi `START` saat lewat/berhenti, resolusi petak tujuan, dan bila **dadu kembar** wajib menarik **1 Kartu TAKDIR** setelah efek petak (tanpa lempar ulang).
3. **Fase Dek *Stopwatch*:** Awal permainan hanya memakai `M-01`–`M-13` (13 kartu) dan `T-01`–`T-19` (24 lembar, dikurangi `T-06`/`T-07` bila nonaktif). Kartu berikon *stopwatch* (`M-14`–`M-22` dan `T-20`–`T-35`) baru masuk dan dikocok ulang setelah seluruh pemain aktif memiliki `pass_start_count >= 2`.
4. **25 Surat Tanah & Efek Lokasi:** Seluruh harga tanah, sewa 4 tingkat, biaya bangun/upgrade, `TILANG` (`500rb`), `PAJAK TAHUNAN` (`500rb × jumlah surat tanah`), `PARKIRAN PUNGLI` (`1jt`, gratis untuk pemilik `Bandung`), `PENGADILAN` (`1d6`), `LAPAS` (sewa ke Negara; bebas via dadu kembar / `1,5jt` / 3 giliran), `JALAN TOL` (`500rb` + teleport ke TOL aktif), dan `BEKASI` berjalan 100% sesuai `REF-001`–`REF-004`.
5. **22 Musibah & 35/40 Takdir:** Seluruh efek `M-01`–`M-22` dan `T-01`–`T-35` terimplementasi sesuai `REF-005`, `REF-006`, serta aturan khusus:
   - `T-22 MAFIA TANAH` berjumlah `1x` (`WNID-DEC-018`).
   - `T-24 WARISAN DISITA` membuka pilihan kota milik pemain sendiri (`WNID-DEC-019`).
   - `M-18` & `M-20` membaca umur pemain dari data lobby (`WNID-DEC-021`).
   - `T-08` memunculkan pop-up input persentase baterai HP (`WNID-DEC-021`).
   - Maksimal 2 kartu simpan `HANYA SEKALI PAKAI` (`T-01`–`T-05`) per pemain.
6. **Likuidasi, Bangkrut, & Menang:**
   - Kekurangan kas memicu penjualan paksa ke Negara seharga `ceil(0.5 × harga beli)` (bangunan sebelum Surat Tanah); aset terjual/sitaan tetap aktif memungut sewa untuk Negara; kekurangan pembayaran pemain bangkrut ke penagih dilunasi oleh Negara.
   - **Menang:** *Last Man Standing*, **Batas Lap**, atau **Voting Selesai (`> 50%` pemain aktif)** dengan pemenang **Total Aset tertinggi** = `Uang Tunai + 100% Harga Beli Surat Tanah + 100% Biaya Bangunan Aktif` *(kota berstatus OKB hanya menghitung biaya OKB, `WNID-DEC-023`, `024`, `026`)*.

### G. Pengujian & Verifikasi (`AC-QA`)
1. **Unit & Integration Tests (`Vitest`):** Menguji seluruh aturan ekonomi, likuidasi, fase *stopwatch*, dadu kembar, setiap tipe petak, sampling/cakupan kartu Musibah & Takdir, perhitungan Total Aset `100%` (termasuk OKB), Bot fallback, dan atomic save-resume.
2. **UI & Responsive E2E (`Playwright`):** Menguji alur room 3+ pemain pada viewport desktop dan mobile (termasuk pan/zoom kamera dan modal aksi kartu).
3. **SIT LAN Nyata (`WNID-031`):** Minimal 1 sesi uji langsung pada jaringan Wi-Fi/LAN dengan laptop host + klien browser HP/PC (3–6 kursi), termasuk uji disconnect -> Bot mengambil alih -> resume & rejoin dengan IGN sama.

---

## 3. Gerbang Persetujuan (`WNID-013`)

Dengan disusunnya `WNID-012` ini (dan telah disetujuinya GDD `WNID-010` & Arsitektur `WNID-011`), dokumen ini siap untuk **persetujuan final Product Owner (`WNID-013`)** agar `WNID-020` s.d. `WNID-024` (`P2`) dapat dibuka statusnya menjadi `READY` untuk Codex.
