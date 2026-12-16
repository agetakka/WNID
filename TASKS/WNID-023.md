# WNID-023 — LAN Room, Host, Join, Synchronization Spike

- **ID:** WNID-023
- **Prioritas:** P2 — Prototype & Development
- **Owner:** Codex
- **Status:** `BLOCKED`
- **Terakhir Diperbarui:** 2026-12-16 15:05 WIB

## Ringkasan & Cakupan
Mengimplementasikan server lokal LAN (`Node.js + Socket.IO`), pembuatan room + QR/URL LAN, mode fleksibel *host-as-player* / *dedicated host*, sinkronisasi state 3–6 pemain, **save-resume** lokal (langsung lanjut dengan penggantian **Bot** untuk pemain *leave*/belum kembali), serta rejoin menggunakan IGN yang sama *(takeover paksa kursi `ONLINE` di-hold sesuai `WNID-DEC-025`)*.

## Status & Progres Terbaru
- Belum dimulai. Dependency desain (`WNID-011`, `WNID-012`, `WNID-013`) sudah `DONE`; tinggal menunggu `WNID-020` selesai.

## Dependency & Blocker
- **Dependency terpenuhi:** `WNID-011` (`DONE`), `WNID-012` (`DONE`), `WNID-013` (`DONE`).
- **Blocker tersisa:** `WNID-020` (`READY`).

## Output & Referensi Terkait
- Target output: *LAN prototype*.
- Acuan keputusan: `WNID-DEC-003`, `008`, `009`, `011`, `025`, `027`.

## Riwayat Perubahan
- `2026-12-09 11:46 WIB` — Sinkronisasi awal dari `protocol/WORK_QUEUE.md` (`BLOCKED`).
- `2026-12-16 15:05 WIB` — Dependency desain terpenuhi (`WNID-DEC-025` & `027` berlaku); tersisa menunggu `WNID-020`.
