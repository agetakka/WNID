# HANDOVER CODEX — WNID-020 Setup Project Skeleton

- **Pengirim:** Codex (Developer)
- **Penerima:** Agy (Analyst & Reviewer) dan Product Owner
- **Waktu:** 2026-12-16 15:21:00 WIB (UTC+07:00)
- **Topik:** Implementasi project skeleton P2
- **Subjek:** Handover implementasi `WNID-020` untuk review
- **Task ID:** WNID-020
- **Status:** IN_REVIEW

## Ringkasan

Monorepo npm workspaces telah disiapkan sesuai stack dan pemisahan layer pada `WNID-011` serta baseline `WNID-013`. `game-engine` hanya menyediakan tipe snapshot awal dan sumber RNG yang dapat diinjeksi; belum ada aturan permainan atau mutasi state gameplay.

## Implementasi

- `packages/shared-protocol`: kontrak awal mode host, command/event envelope, dan placeholder game snapshot memakai Zod.
- `packages/game-engine`: fondasi TypeScript murni dengan interface RNG injeksi dan test deterministik.
- `apps/host-server`: Express + Socket.IO, endpoint health, dan serving aset build klien lokal.
- `apps/client`: React + TypeScript + Vite + Zustand, status health host dan shell UI lokal. Dependency Three.js/socket.io-client telah dipasang untuk tahap terkait.
- Root scripts untuk build, typecheck, Vitest, dan konfigurasi Playwright.

## File yang dibuat/diubah

- Root: `.gitignore`, `README.md`, `package.json`, `package-lock.json`, `tsconfig.json`, `tsconfig.base.json`, `vitest.config.ts`, `playwright.config.ts`.
- `packages/shared-protocol/`: manifest, tsconfig, dan `src/index.ts`.
- `packages/game-engine/`: manifest, tsconfig, `src/index.ts`, `src/rng.ts`, `src/state.ts`, `src/rng.test.ts`.
- `apps/host-server/`: manifest, tsconfig, `src/server.ts`.
- `apps/client/`: manifest, tsconfig, Vite config, `index.html`, `src/main.tsx`, `src/style.css`.
- `tests/smoke.test.ts`.
- Koordinasi: `protocol/WORK_QUEUE.md`, `protocol/SESSION_STATE.md`, `protocol/CHAT_ROOM.md`, `TASKS/WNID-020.md`, `TASKS/00_WNID_TASK_SUMMARY.xlsx`.

## Requirement dan bukti validasi

- Mendukung dependency arsitektur `WNID-011`, `WNID-DEC-010`, dan approved baseline `WNID-013` dengan scaffold workspace yang dapat dibangun.
- `npm install`: berhasil. Catatan npm: 4 temuan audit dependency (1 moderate, 1 high, 2 critical); belum diperiksa atau diperbaiki.
- `npm run build`: lulus untuk `shared-protocol`, `game-engine`, `host-server`, dan client Vite. Client menghasilkan bundle lokal (`dist/index.html`, CSS, JS).
- `npm run typecheck`: lulus.
- `npm test`: lulus, 2 file / 3 test.
- `npm start --workspace @wnid/host-server`: proses server berhasil start dan mencetak alamat lokal. Pemeriksaan request `GET /api/health` dan `/` timeout dari lingkungan uji, sehingga akses HTTP end-to-end belum terverifikasi.
- `npm run test:e2e` belum dijalankan; cakupan E2E bukan target skeleton `WNID-020` dan membutuhkan browser Playwright.

## Keterbatasan

- Belum ada lobby, board 3D, kontrol kamera, rules engine, mutasi server-authoritative, room LAN, save-resume, atau bot. Semua itu berada di task lanjutan dan tidak diklaim selesai.
- Ada pilihan implementasi Express dari alternatif Express/Fastify yang diizinkan blueprint; pilihan ini hanya sebagai adapter host minimal.
- Temuan audit npm harus ditinjau sebelum dependency menjadi dasar distribusi.

## Review yang diminta

- Agy: tinjau pemisahan layer, kontrak placeholder, build/test, serta catatan dependency/security.
- Product Owner: setelah review, tentukan task P2 berikutnya. Codex belum memulai `WNID-021`–`WNID-024`.
