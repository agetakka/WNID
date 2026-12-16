# DECISION LOG — WNID

Catat keputusan produk/arsitektur yang telah disetujui Product Owner. Proposal agent tidak dianggap keputusan final.

| ID | Tanggal | Keputusan | Status |
|---|---|---|---|
| WNID-DEC-001 | 2026-12-09 | Visual classic dengan perspektif 3D isometric | APPROVED |
| WNID-DEC-002 | 2026-12-09 | Kamera mendukung pan/geser dan zoom in/out; bukan fixed camera | APPROVED |
| WNID-DEC-003 | 2026-12-09 | MVP local multiplayer 3–6 pemain melalui Wi-Fi/LAN yang sama | APPROVED |
| WNID-DEC-004 | 2026-12-09 | Platform awal web browser PC dan mobile, responsive | APPROVED |
| WNID-DEC-005 | 2026-12-09 | Android menjadi platform lanjutan setelah MVP web | APPROVED |
| WNID-DEC-006 | 2026-12-09 | Workspace proyek `F:\Project AI\WNID`, terpisah dari ACP | APPROVED |
| WNID-DEC-007 | 2026-12-09 | Agy sebagai Analyst/Reviewer dan Codex sebagai Developer; bahasa kerja Indonesia | APPROVED |
| WNID-DEC-008 | 2026-12-09 | Sebagai alternatif/model utama LAN MVP, 1 laptop dapat bertindak sebagai host server dan pemain lain mengaksesnya melalui browser di jaringan Wi-Fi/LAN yang sama | APPROVED |
| WNID-DEC-009 | 2026-12-09 | Laptop host mendukung mode fleksibel: dapat langsung ikut bermain dari laptop host yang sama tanpa perangkat terpisah, maupun berfungsi sebagai dedicated host/layar papan utama | APPROVED |
| WNID-DEC-010 | 2026-12-09 | Stack teknologi MVP disetujui: Client `React + TypeScript + Vite + Zustand + Three.js` (`OrthographicCamera` isometric pan/zoom); Host Server lokal `Node.js + Express/Fastify + Socket.IO`; Testing `Vitest + Playwright` | APPROVED |
| WNID-DEC-011 | 2026-12-09 | MVP wajib mendukung save-resume sesi di host serta rejoin/takeover kursi oleh pemain yang stuck atau logout, termasuk masuk kembali ke sesi yang sama dari perangkat berbeda menggunakan in-game name yang sama | APPROVED |
| WNID-DEC-012 | 2026-12-16 | Kapasitas pemain versi digital ditetapkan maksimal 6 pemain (3–6 pemain), melampaui batas fisik 5 pion dengan menyiapkan pion ke-6 untuk digital | APPROVED |
| WNID-DEC-013 | 2026-12-16 | Standarisasi ejaan wilayah dan kota di versi digital mengikuti papan permainan: `SUMATRA` dan `Makasar` | APPROVED |
| WNID-DEC-014 | 2026-12-16 | Uang permainan versi digital di-generate secara digital oleh sistem (tanpa aset/foto uang kertas fisik) | APPROVED |
| WNID-DEC-015 | 2026-12-16 | Gaji saat menginjak/melewati garis `START` adalah `IDR 1.000.000`; pembangunan rumah hanya diizinkan jika pemain sudah memiliki Surat Tanah, maksimal 2 Rumah Subsidi atau 1 Rumah OKB (syarat upgrade: sudah memiliki 2 Rumah Subsidi) | APPROVED |
| WNID-DEC-016 | 2026-12-16 | Susunan 45 petak lintasan papan (`index 0–44`) mengacu pada `wnid_board_layout_tile_map_verified.md`: `Index 10` adalah **Pontianak**, petak `Musibah` berada di `14, 21, 35, 39, 43` (5 petak), `Takdir` di `6, 11, 15, 22, 34, 42` (6 petak), `Jalan TOL` bawaan di `3, 20, 32` (+ TOL permanen dari kartu) | APPROVED |
| WNID-DEC-017 | 2026-12-16 | Modal awal setiap pemain ditetapkan **`IDR 10.000.000`** sesuai Rulebook resmi Hal. 2–3 | APPROVED |
| WNID-DEC-018 | 2026-12-16 | Kartu Takdir `T-22 MAFIA TANAH` dikonfirmasi berjumlah **1 kartu (`qty = 1`)**, sehingga total dek Takdir adalah 40 lembar (35 jenis) | APPROVED |
| WNID-DEC-019 | 2026-12-16 | Pada kartu `T-24 WARISAN DISITA`, pemain yang menarik kartu **memilih sendiri** 1 Surat Tanah miliknya untuk menjadi Jalan TOL permanen (terlepas dari harganya) | APPROVED |
| WNID-DEC-020 | 2026-12-16 | Keputusan teknis `WNID-DEC-008` s.d. `WNID-DEC-011` (`Three.js`, `Node.js + Socket.IO`, host fleksibel, JSON save-resume, rejoin by name) dikonfirmasi tetap menjadi baseline resmi proyek (mengesampingkan usulan `Phaser.js`/`SQLite` di `WNID_Project_Knowledge_Brief.md`) | APPROVED |
| WNID-DEC-021 | 2026-12-16 | Adaptasi digital kartu khusus: (1) pemain input **umur** sebelum game dimulai (untuk `M-18` & `M-20`), (2) `T-06 RAYAP BESI DATANG!` & `T-07 DIBUNGKAM` di-**hold** dulu dan nanti disediakan opsi room untuk mengikutsertakan atau tidak, (3) saat menarik `T-08 BATERAI SEKARAT`, muncul **pop-up input persentase baterai HP** (atau status tidak bawa HP) lalu menjalankan aturan kartu | APPROVED |
| WNID-DEC-022 | 2026-12-16 | Selain *Last Man Standing*, permainan mendukung fitur **batas jumlah lap** per game atau **voting pemain untuk menyelesaikan permainan** | APPROVED |
| WNID-DEC-023 | 2026-12-16 | Untuk mode batas lap & voting selesai: rumus Total Aset menggunakan **`100%` harga beli properti + bangunan**, dan ambang quorum voting adalah **`> 50%`** | APPROVED |
| WNID-DEC-024 | 2026-12-16 | Pada satu Surat Tanah hanya bisa berdiri maksimal **2 Rumah Subsidi** atau **1 Rumah OKB**; saat upgrade ke Rumah OKB, **2 Rumah Subsidi hilang/ditarik kembali** (dipertahankan hingga pemberitahuan selanjutnya) | APPROVED |
| WNID-DEC-025 | 2026-12-16 | Fitur **takeover kursi** (`WNID-011`) **di-hold dulu**; saat **resume / login kembali**, pemain wajib menggunakan **ID / *in-game name* (IGN) yang sama** dengan IGN yang sedang bermain | APPROVED |
| WNID-DEC-026 | 2026-12-16 | Nilai bangunan pada rumus `100%` Total Aset untuk kota berstatus **Rumah OKB** dihitung sebesar **harga pembangunan Rumah OKB** saja (karena 2 Rumah Subsidi yang ter-upgrade hilang) | APPROVED |
| WNID-DEC-027 | 2026-12-16 | Saat **resume** sesi tersimpan, permainan **langsung dilanjutkan** tanpa menunggu semua pemain lama online; pemain yang *leave* / belum kembali otomatis **digantikan sementara oleh Bot** (hingga login kembali memakai IGN yang sama) | APPROVED |

## Proposal / Belum Diputuskan

- PWA atau Capacitor untuk Android (`WNID-032`, tahap lanjutan).
- Mekanisme host migration antarperangkat bila laptop host hilang permanen (mitigasi MVP via save-resume lokal di laptop host).
