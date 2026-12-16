# WNID-011 — Susun System Architecture dan Event Protocol

- **ID:** WNID-011
- **Prioritas:** P1 — Product & Technical Design
- **Owner:** Agy
- **Status:** `DONE`
- **Terakhir Diperbarui:** 2026-12-16 15:02 WIB

## Ringkasan & Cakupan
Menyusun blueprint arsitektur sistem dan protokol event: pemisahan monorepo (`game-engine`, `shared-protocol`, `client`, `host-server`), alur HTTP + `Socket.IO` di laptop host, mode *host-as-player* vs *dedicated host*, fitur **save-resume** lokal di host, mekanisme **rejoin dengan ID/in-game name yang sama** serta **penggantian Bot sementara saat pemain *leave*** *(takeover kursi `ONLINE` di-hold sesuai `WNID-DEC-025`)*, dan arsitektur kamera `OrthographicCamera` isometric pan/zoom.

## Status & Progres Terbaru
- **Selesai dan disetujui PO (`2026-12-16`).**
- Blueprint teknis disusun pada `OUTPUT/FROM_AGY/20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md` dan diperbarui pada `OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md` (`WNID-DEC-020`, `WNID-DEC-025`, `WNID-DEC-027`).

## Dependency & Blocker
- Tidak ada blocker (selesai).

## Output & Referensi Terkait
- Dokumen blueprint: `OUTPUT/FROM_AGY/20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md`
- Pembaruan status: `OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md`
- Acuan keputusan: `WNID-DEC-001` s.d. `WNID-DEC-027`.

## Riwayat Perubahan
- `2026-12-09 11:37 WIB` — `BLOCKED` -> `READY` (untuk cakupan arsitektur teknis non-rules setelah `WNID-004` & `WNID-005` selesai).
- `2026-12-09 14:25 WIB` — `READY` -> `WAITING_FOR_APPROVAL` (blueprint arsitektur & event protocol non-rules selesai disusun; menunggu review & 3 konfirmasi PO).
- `2026-12-16 14:52 WIB` — `WNID-DEC-025` dicatat (takeover kursi di-hold; resume wajib IGN sama).
- `2026-12-16 14:56 WIB` — `WNID-DEC-027` dicatat (resume langsung lanjut; pemain *leave* digantikan Bot).
- `2026-12-16 15:02 WIB` — `WAITING_FOR_APPROVAL` -> `DONE` (disetujui Product Owner).
