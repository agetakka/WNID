# WNID-001 — Inventarisasi Sumber Resmi, Rulebook, Papan, Kartu, dan Komponen

- **ID:** WNID-001
- **Prioritas:** P0 — Discovery & Rule Validation
- **Owner:** Agy
- **Status:** `IN_PROGRESS`
- **Terakhir Diperbarui:** 2026-12-16 14:35 WIB

## Ringkasan & Cakupan
Mengumpulkan, menginspeksi, dan mendata seluruh materi sumber resmi *WNI Simulator* (rulebook, panduan pemain, foto papan, kartu, dadu, uang/properti, pion/token, serta referensi visual) ke dalam `REFERENCES/REFERENCE_INDEX.md` dengan ID unik (`REF-xxx`), klasifikasi sumber (`OFFICIAL_REFERENCE` / `VISUAL_INSPIRATION` / `APPROVED_DESIGN`), dan status persetujuan PO.

## Status & Progres Terbaru
- Audit langsung isi `REFERENCES/OFFICIAL_GAME/` selesai: 6 dokumen `wnid_*_verified.md` telah terdaftar sebagai `REF-001` s.d. `REF-006` (`ANALYZED`) di `REFERENCES/REFERENCE_INDEX.md`.
- Ditemukan salinan identik (hash SHA-256 sama) untuk ke-6 file tersebut di root workspace; tidak dipindahkan/diubah sesuai batasan.
- PO memutuskan uang permainan di-generate digital (`WNID-DEC-014`) dan kapasitas digital 6 pemain (`WNID-DEC-012`).
- Folder `OFFICIAL_GAME/DICE/`, `OFFICIAL_GAME/PAWN_AND_TOKENS/`, serta 5 subfolder visual `REFERENCES/` masih kosong (0 file); seluruh file foto fisik yang dirujuk dokumen belum tersedia di workspace.

## Dependency & Blocker
- **Kelengkapan yang masih ditunggu:** Foto fisik papan/kartu/rulebook (untuk validasi visual bila diperlukan) serta referensi visual `DICE/`, `PAWN_AND_TOKENS/` (pion 1–6 & token rumah), `BOARD_DESIGN/`, `UI_UX/`.

## Output & Referensi Terkait
- Indeks target: `REFERENCES/REFERENCE_INDEX.md` (`REF-001` s.d. `REF-006`)
- Laporan audit resmi: `OUTPUT/FROM_AGY/20261216-143000_FROM_AGY_audit-referensi-resmi-dan-inkonsistensi-papan.md`
- Output status awal ke Codex: `OUTPUT/FROM_AGY/20261209-105217_FROM_AGY_status-referensi-visual.md`

## Riwayat Perubahan
- `2026-12-09 10:52 WIB` — `READY` -> `IN_PROGRESS` (struktur `REFERENCE_INDEX.md` diperbarui; 0 file ditemukan).
- `2026-12-09 11:37 WIB` — `IN_PROGRESS` -> `BLOCKED` (di-hold oleh PO sampai minggu depan menunggu gameboard fisik & rulebook).
- `2026-12-16 14:35 WIB` — `BLOCKED` -> `IN_PROGRESS` (6 dokumen `OFFICIAL_GAME/*` diaudit dan didaftarkan sebagai `REF-001`–`REF-006`; menunggu aset visual/foto fisik yang masih kosong).
