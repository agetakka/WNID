# WNID-022 — Implementasi Kamera Isometric Pan/Zoom Mouse + Touch

- **ID:** WNID-022
- **Prioritas:** P2 — Prototype & Development
- **Owner:** Codex
- **Status:** `BLOCKED`
- **Terakhir Diperbarui:** 2026-12-16 15:05 WIB

## Ringkasan & Cakupan
Mengimplementasikan kontrol kamera `OrthographicCamera` isometric yang dapat di-pan/geser dan zoom in/out (mouse drag/wheel + touch drag/pinch-to-zoom) dengan batas pan & zoom serta tanpa rotasi/orbit bebas (`WNID-DEC-002`).

## Status & Progres Terbaru
- Belum dimulai. Dependency desain (`WNID-010`, `WNID-011`, `WNID-013`) sudah `DONE`; tinggal menunggu `WNID-020` / `WNID-021`.

## Dependency & Blocker
- **Dependency terpenuhi:** `WNID-011` (`DONE`), `WNID-013` (`DONE`).
- **Blocker tersisa:** `WNID-020` (`READY`) / `WNID-021`.

## Output & Referensi Terkait
- Target output: *Camera controls*.
- Acuan aturan kamera: `WNID_CONFIGURATION.md` (Bagian 2), `WNID-DEC-002`, & `WNID-010` GDD.

## Riwayat Perubahan
- `2026-12-09 11:46 WIB` — Sinkronisasi awal dari `protocol/WORK_QUEUE.md` (`BLOCKED`).
- `2026-12-16 15:05 WIB` — Dependency desain terpenuhi; tersisa menunggu `WNID-020`/`WNID-021`.
