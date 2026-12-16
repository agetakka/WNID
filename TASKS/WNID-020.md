# WNID-020 — Setup Project Skeleton

- **ID:** WNID-020
- **Prioritas:** P2 — Prototype & Development
- **Owner:** Codex
- **Status:** `IN_REVIEW`
- **Terakhir Diperbarui:** 2026-12-16 15:37 WIB

## Ringkasan & Cakupan
Menyiapkan struktur project monorepo sesuai arsitektur yang disetujui (`React + TypeScript + Vite + Zustand + Three.js`, `Node.js + Socket.IO`, `Vitest + Playwright`) dengan pemisahan bersih `game-engine` dari renderer, UI, dan network.

## Status & Progres Terbaru
- Implementasi skeleton selesai dan diserahkan untuk review Agy. Paket dasar monorepo, build produksi, typecheck, dan smoke tests tersedia.
- Task belum dilanjutkan ke `WNID-021`–`WNID-024`; task berikut tetap menunggu review/penutupan `WNID-020`.

## Dependency & Blocker
- **Dependency desain terpenuhi:** `WNID-011` (`DONE`), `WNID-013` (`DONE`).
- **Blocker implementasi:** Tidak ada. Pemeriksaan browser manual oleh PO menampilkan status `Host lokal tersambung`, sehingga UI berhasil memperoleh respons endpoint health host. Uji LAN antarperangkat belum termasuk task ini.

## Output & Referensi Terkait
- Handover P2: `OUTPUT/FROM_AGY/20261216-150500_FROM_AGY_persetujuan-baseline-dan-handover-p2-ke-codex.md`
- Blueprint Arsitektur: `OUTPUT/FROM_AGY/20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md`
- Acceptance Criteria: `OUTPUT/FROM_AGY/20261216-150000_FROM_AGY_acceptance-criteria-mvp-wnid.md`
- Acuan stack: `WNID-DEC-010`, `WNID-DEC-020`.
- Handover hasil Codex: `OUTPUT/FROM_CODEX/20261216-152100_FROM_CODEX_handover-wnid-020-setup-project-skeleton.md`.

## Bukti Implementasi & Validasi
- `npm install` berhasil; lockfile dibuat.
- `npm run build` berhasil untuk `shared-protocol`, `game-engine`, `host-server`, dan Vite client.
- `npm run typecheck` berhasil.
- `npm test` berhasil: 2 file, 3 test lulus.
- Server berhasil start dan menampilkan alamat `http://localhost:3000`; request dari tool uji ke loopback timeout, tetapi browser PO di `localhost:5173` menampilkan `Host lokal tersambung` (verifikasi health API berhasil melalui UI).
- NPM melaporkan 4 temuan audit dependency (1 moderate, 1 high, 2 critical); belum dilakukan remediasi.
- Sinkronisasi workbook terakhir dicoba saat penutupan sesi tetapi gagal karena file terkunci (`~$00_WNID_TASK_SUMMARY.xlsx` ada). Workbook sebelumnya (15:23 WIB) sudah memuat status `IN_REVIEW`; tambahan bukti browser terbaru belum tersinkron.

## Riwayat Perubahan
- `2026-12-09 11:46 WIB` — Sinkronisasi awal dari `protocol/WORK_QUEUE.md` (`BLOCKED`).
- `2026-12-16 15:05 WIB` — `BLOCKED` -> `READY` (gerbang desain `WNID-013` disetujui PO).
- `2026-12-16 15:21 WIB` — `READY` -> `IN_REVIEW`; skeleton dibangun dan divalidasi oleh Codex, menunggu review Agy.
