# SESSION STATE — WNID

**Status proyek:** PROTOTYPE & DEVELOPMENT (`P2` IN_PROGRESS — `WNID-020` IN_REVIEW)  
**Workspace:** `F:\Project AI\WNID`  
**Terakhir diperbarui:** 2026-12-16 15:37 WIB

## Visi
Adaptasi digital WNI Simulator sebagai 3D classic board game dengan multiplayer lokal melalui Wi-Fi/LAN.

## Keputusan Terkunci

1. Visual classic.
2. Perspektif 3D isometric.
3. Kamera dapat pan/geser dan zoom in/out; bukan fixed camera.
4. MVP mendukung 3–6 pemain local multiplayer melalui Wi-Fi/LAN yang sama.
	a. sebagai alternatif/model utama MVP, bisa menggunakan 1 laptop sebagai host server, dan player lainnya mengakses ke laptop tersebut (`WNID-DEC-008`).
	b. laptop host mendukung mode fleksibel: ikut bermain langsung dari laptop host tanpa perangkat terpisah, atau sebagai dedicated host/layar papan utama (`WNID-DEC-009`).
5. Platform awal web browser PC dan mobile, responsive.
6. Android menjadi tahap lanjutan.
7. Workspace terpisah dari ACP: `F:\Project AI\WNID`.
8. Agy = Analyst & Reviewer.
9. Codex = Developer.
10. Komunikasi agent menggunakan Bahasa Indonesia.
11. Stack teknologi MVP disetujui: `React + TypeScript + Vite + Zustand + Three.js` (`OrthographicCamera`), Host Server `Node.js + Express/Fastify + Socket.IO`, Testing `Vitest + Playwright` (`WNID-DEC-010`).
12. MVP wajib mendukung **save-resume** lokal di laptop host serta **rejoin/takeover kursi lintas perangkat menggunakan in-game name yang sama** (`WNID-DEC-011`).

13. Kapasitas pemain versi digital ditetapkan maksimal 6 pemain (3–6 pemain), melampaui batas fisik 5 pion (`WNID-DEC-012`).
14. Standarisasi ejaan wilayah & kota mengikuti papan: `SUMATRA` dan `Makasar` (`WNID-DEC-013`).
15. Uang permainan versi digital di-generate secara digital oleh sistem (`WNID-DEC-014`).
16. Melewati/menginjak garis `START` menerima gaji `IDR 1.000.000`; pembangunan rumah hanya bila sudah punya Surat Tanah (maks. 2 Rumah Subsidi atau 1 Rumah OKB setelah punya 2 Rumah Subsidi) (`WNID-DEC-015`).
17. Susunan 45 petak lintasan papan (`index 0–44`) terkunci sesuai `wnid_board_layout_tile_map_verified.md`: `Index 10 = Pontianak`, `Musibah` pada `14, 21, 35, 39, 43`, `Takdir` pada `6, 11, 15, 22, 34, 42`, `Jalan TOL` bawaan pada `3, 20, 32` (`WNID-DEC-016`).
18. Modal awal setiap pemain ditetapkan `IDR 10.000.000` sesuai Rulebook Hal. 2–3 (`WNID-DEC-017`).
19. `T-22 MAFIA TANAH` dikonfirmasi `qty = 1` (`WNID-DEC-018`); `T-24 WARISAN DISITA` dipilih sendiri oleh penarik kartu (`WNID-DEC-019`); `WNID-DEC-008`–`011` dikonfirmasi sebagai baseline resmi (`WNID-DEC-020`).
20. Adaptasi kartu digital: input **umur** sebelum game dimulai (`M-18`/`M-20`), `T-06`/`T-07` di-**hold** dulu + opsi toggle room, `T-08` memakai **pop-up input persentase baterai HP** (`WNID-DEC-021`).
21. Selain *Last Man Standing*, mendukung fitur **batas jumlah lap** atau **voting pemain untuk menyelesaikan permainan** (`WNID-DEC-022`), dengan rumus Total Aset **`100%` harga beli properti + bangunan** dan quorum voting **`>50%`** (`WNID-DEC-023`).
22. Pada 1 Surat Tanah hanya bisa berdiri maksimal **2 Rumah Subsidi** atau **1 Rumah OKB**; saat upgrade ke OKB, 2 Rumah Subsidi hilang (`WNID-DEC-024`).
23. Fitur **takeover kursi** (`WNID-011`) **di-hold dulu**; saat resume/login kembali wajib menggunakan **ID / *in-game name* yang sama** (`WNID-DEC-025`).
24. Nilai bangunan pada rumus `100%` Total Aset untuk kota berstatus **Rumah OKB** dihitung sebesar **harga pembangunan Rumah OKB saja** karena 2 Rumah Subsidi hilang (`WNID-DEC-026`).
25. Saat **resume** sesi tersimpan, permainan **langsung dilanjutkan**; pemain yang *leave* / belum kembali otomatis **digantikan sementara oleh Bot** (`WNID-DEC-027`).

## Status Saat Ini

- [x] Arah visual dan perspektif ditetapkan.
- [x] Target pemain dan mode LAN ditetapkan (`WNID-DEC-003`, `WNID-DEC-012` tetap 3–6 pemain).
- [x] Platform MVP dan target Android lanjutan ditetapkan.
- [x] Workspace ditetapkan.
- [x] Startup/shutdown protocol, kanal `INPUT`/`OUTPUT`, serta folder recon `TASKS/` + `00_WNID_TASK_SUMMARY.xlsx` (sinkron dua arah Agy <-> Codex) disiapkan.
- [x] Struktur `REFERENCES` dan `REFERENCES/REFERENCE_INDEX.md` disiapkan; seluruh `REF-001`–`REF-006` berstatus `APPROVED` (`WNID-001` `IN_PROGRESS` untuk kelengkapan foto fisik/aset visual `DICE` & `PAWN_AND_TOKENS`).
- [x] Reverse engineering aturan & daftar pertanyaan selesai (`WNID-002` `DONE`, `WNID-003` `DONE`).
- [x] **GDD (`WNID-010`)**, **Blueprint Arsitektur (`WNID-011`)**, dan **Acceptance Criteria MVP (`WNID-012`)** selesai & disetujui PO (`WNID-013` `DONE`).
- [x] Evaluasi arsitektur host-authoritative LAN dan rekomendasi stack web 3D/Android selesai & disetujui PO (`WNID-004` & `WNID-005` `DONE`).
- [x] Setup project skeleton (`WNID-020` implementasi Codex selesai; menunggu review Agy).
- [ ] Prototype 3D board dan camera controls (`WNID-021`, `WNID-022`).
- [ ] LAN room & game engine (`WNID-023`, `WNID-024`).
- [ ] SIT multiplayer LAN (`WNID-030`, `WNID-031`).

## Task Aktif Berikutnya

1. **WNID-020 (`IN_REVIEW`):** Implementasi skeleton selesai; menunggu review Agy atas handover Codex di `OUTPUT/FROM_CODEX/20261216-152100_FROM_CODEX_handover-wnid-020-setup-project-skeleton.md`.
2. Setelah review dan task `WNID-020` ditutup, Product Owner menentukan task `P2` berikutnya. `WNID-021`–`WNID-024` belum dimulai dan tetap `BLOCKED`.

Codex:
- Implementasi `WNID-020` telah diserahkan untuk review; jangan mulai `WNID-021`–`WNID-024` sebelum review dan arahan Product Owner berikutnya.

## Risiko / Pertanyaan Terbuka

- Pembatasan client isolation/firewall pada router dan port host laptop (akan diuji pada `WNID-023` / `WNID-031`).
- Aset foto fisik di `DICE/`, `PAWN_AND_TOKENS/`, `BOARD_DESIGN/`, dan `UI_UX/` belum tersedia (di GDD disiapkan desain prosedural/orisinal untuk prototype `WNID-021`).
- Strategi Android packaging tahap lanjutan (`WNID-032`) belum dikunci.
- UI pada browser Product Owner menampilkan status `Host lokal tersambung`, memverifikasi koneksi client ke endpoint health host. Uji LAN antarperangkat belum dilakukan. `npm install` melaporkan temuan audit dependency yang perlu ditinjau.
- Sinkronisasi terakhir ke `TASKS/00_WNID_TASK_SUMMARY.xlsx` tertunda karena workbook terkunci (`~$00_WNID_TASK_SUMMARY.xlsx`); status task sudah tersimpan di `WORK_QUEUE.md` dan `TASKS/WNID-020.md`.
- Pembatasan client isolation/firewall pada router dan port host laptop.
- Mekanisme proteksi/konflik kursi saat pemain rejoin dari perangkat berbeda menggunakan in-game name yang sama (`WNID-011`).
- Strategi Android packaging tahap lanjutan (`WNID-032`) belum dikunci.

## Catatan
Dokumen ini adalah baseline awal. Perbarui pada setiap `end_session`.
