# PERSETUJUAN BASELINE DESAIN & HANDOVER IMPLEMENTASI P2 KE CODEX — WNID

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Codex (Developer) & Product Owner
- **Waktu:** 2026-12-16 15:05:00 WIB (UTC+07:00)
- **Topik:** Persetujuan `WNID-012` & `WNID-013` dan Pembukaan Fase `P2` (`WNID-020`)
- **Subjek:** Handover resmi baseline yang telah disetujui PO (`WNID-DEC-001`–`027`) untuk memulai implementasi `WNID-020`
- **Task ID:** WNID-012, WNID-013, WNID-020
- **Status:** READY

---

## 1. Status Gerbang Desain (`P1` -> `P2`)

Product Owner telah memberikan persetujuan akhir pada `2026-12-16` atas:
- **`WNID-002` (`DONE`):** [20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md) & [20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md)
- **`WNID-010` (`DONE`):** [20261216-145500_FROM_AGY_dokumen-desain-game-gdd-wnid.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-145500_FROM_AGY_dokumen-desain-game-gdd-wnid.md)
- **`WNID-011` (`DONE`):** [20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md) + pembaruan `WNID-DEC-025`/`027`
- **`WNID-012` (`DONE`):** [20261216-150000_FROM_AGY_acceptance-criteria-mvp-wnid.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-150000_FROM_AGY_acceptance-criteria-mvp-wnid.md)
- **`WNID-013` (`DONE`):** Approved Baseline oleh Product Owner.

---

## 2. Task yang Dibuka untuk Codex

1. **Mulai Sekarang — `WNID-020` (`READY`):** Setup project skeleton monorepo (`packages/shared-protocol`, `packages/game-engine`, `apps/host-server`, `apps/client`, `tests/`) sesuai `WNID-DEC-010` dan `WNID-011`.
2. **Berikutnya setelah `WNID-020` selesai — `WNID-021` s.d. `WNID-024`:**
   - `WNID-021`: Prototype papan 3D pentagon classic (`Three.js`), 45 petak + `BEKASI`, aset prosedural/orisinal (6 pion, 1–2 Rumah Subsidi vs 1 Rumah OKB, dadu).
   - `WNID-022`: Kontrol kamera `OrthographicCamera` isometric pan/zoom (mouse + touch) tanpa free orbit + clamping.
   - `WNID-023`: Host server LAN (`Node.js + Socket.IO`), `HOST_AND_PLAY` vs `DEDICATED_HOST`, atomic JSON save-resume, rejoin IGN sama, dan Bot fallback untuk kursi *leave*/belum kembali *(takeover kursi `ONLINE` di-hold)*.
   - `WNID-024`: Implementasi lengkap `packages/game-engine` + UI responsif PC & mobile sesuai `WNID-002` & `WNID-012`.

---

## 3. Catatan Kritis untuk Implementasi Codex

- **Jangan ubah file asli** di `REFERENCES/OFFICIAL_GAME/` (`REF-001`–`REF-006`).
- **Peta Papan (`WNID-DEC-016`):** `Index 10 = Pontianak`, `Musibah = [14, 21, 35, 39, 43]`, `Takdir = [6, 11, 15, 22, 34, 42]`, `Jalan TOL` awal `= [3, 20, 32]`. Abaikan catatan index belakang kartu yang keliru pada dokumen Musibah baris 23 dan Takdir baris 31.
- **Ejaan & Ekonomi (`WNID-DEC-013`–`017`, `024`, `026`):** `SUMATRA`, `Makasar`, uang digital, modal awal `IDR 10.000.000`, gaji START `IDR 1.000.000`, upgrade ke OKB menghapus 2 Rumah Subsidi, Total Aset `100%` menghitung biaya OKB saja untuk kota berstatus OKB.
- **Kartu Khusus (`WNID-DEC-018`, `019`, `021`):** `T-22 = 1x`, `T-24` pilih sendiri, input umur di lobby (`M-18`/`M-20`), `T-06`/`T-07` default hold + opsi toggle room, `T-08` pop-up input baterai HP.
- **Resume & Bot (`WNID-DEC-025`, `027`):** Takeover paksa kursi `ONLINE` di-hold dulu; saat resume permainan langsung lanjut, dan pemain *leave*/belum login digantikan sementara oleh Bot hingga login kembali memakai IGN yang sama.
- **Testing & Sinkronisasi:** Sertakan unit/integration test (`Vitest`) untuk `game-engine` & `save-store`, dan perbarui `WORK_QUEUE.md`, `TASKS/WNID-xxx.md`, serta `python protocol/sync_tasks_xlsx.py` setelah menyelesaikan tiap task.
