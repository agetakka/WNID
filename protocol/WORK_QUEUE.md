# WORK QUEUE — WNID

## P0 — Discovery & Rule Validation

| ID | Task | Owner | Status | Output |
|---|---|---|---|---|
| WNID-001 | Inventarisasi sumber resmi, rulebook, papan, kartu, dan komponen | Agy | IN_PROGRESS | `REFERENCES/REFERENCE_INDEX.md` (`REF-001`–`REF-006`) & `OUTPUT/FROM_AGY/20261216-143000_FROM_AGY_audit-referensi-resmi-dan-inkonsistensi-papan.md` (6 file teks resmi teraudit; foto fisik & folder `DICE`/`PAWN_AND_TOKENS` belum tersedia) |
| WNID-002 | Ekstraksi aturan lengkap dan matriks status verifikasi | Agy | DONE | `OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md` & `20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md` (`WNID-DEC-012`–`025`) |
| WNID-003 | Daftar pertanyaan dan gap aturan untuk Product Owner | Agy | DONE | Seluruh gap aturan & perilaku terjawab (`WNID-DEC-012` s.d. `WNID-DEC-027` di `DECISION_LOG.md`) |
| WNID-004 | Analisis kebutuhan multiplayer LAN 3–6 pemain | Agy | DONE | `OUTPUT/FROM_AGY/20261209-113201_FROM_AGY_analisis-arsitektur-lan-komunikasi-perangkat.md` (`WNID-DEC-008`, `WNID-DEC-009`, `WNID-DEC-011`) |
| WNID-005 | Evaluasi stack web 3D responsive dan Android path | Agy | DONE | `OUTPUT/FROM_AGY/20261209-113202_FROM_AGY_rekomendasi-stack-web-3d-dan-android.md` (`WNID-DEC-010`) |

## P1 — Product & Technical Design

| ID | Task | Owner | Status | Output |
|---|---|---|---|---|
| WNID-010 | Susun Game Design Document | Agy | DONE | `OUTPUT/FROM_AGY/20261216-145500_FROM_AGY_dokumen-desain-game-gdd-wnid.md` (disetujui PO pada `2026-12-16`) |
| WNID-011 | Susun system architecture dan event protocol | Agy | DONE | `OUTPUT/FROM_AGY/20261209-142503_FROM_AGY_blueprint-arsitektur-sistem-dan-event-protocol.md` & `20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md` (disetujui PO pada `2026-12-16`) |
| WNID-012 | Definisikan acceptance criteria MVP | Agy + PO | DONE | `OUTPUT/FROM_AGY/20261216-150000_FROM_AGY_acceptance-criteria-mvp-wnid.md` (disetujui PO pada `2026-12-16`) |
| WNID-013 | Review dan persetujuan desain | PO | DONE | Approved baseline (`WNID-002`, `WNID-010`, `WNID-011`, `WNID-012`, `WNID-DEC-001`–`027`); handover `P2` ke Codex: `20261216-150500_FROM_AGY_persetujuan-baseline-dan-handover-p2-ke-codex.md` |

## P2 — Prototype & Development

| ID | Task | Owner | Status | Output |
|---|---|---|---|---|
| WNID-020 | Setup project skeleton | Codex | IN_REVIEW | Monorepo skeleton runnable; build/typecheck/unit tests lulus. Handover: `OUTPUT/FROM_CODEX/20261216-152100_FROM_CODEX_handover-wnid-020-setup-project-skeleton.md` |
| WNID-021 | Prototype papan 3D classic | Codex | BLOCKED | 3D board (menunggu `WNID-020` selesai; GDD & aturan sudah `DONE`) |
| WNID-022 | Implementasi kamera isometric pan/zoom mouse + touch | Codex | BLOCKED | Camera controls (menunggu `WNID-020` selesai) |
| WNID-023 | LAN room, host, join, synchronization spike | Codex | BLOCKED | LAN prototype (menunggu `WNID-020` selesai; takeover di-hold, resume + Bot) |
| WNID-024 | Game engine dan aturan terverifikasi | Codex | BLOCKED | Playable game (menunggu `WNID-020` selesai; seluruh aturan `WNID-002` siap) |

## P3 — Verification & Release

| ID | Task | Owner | Status | Output |
|---|---|---|---|---|
| WNID-030 | Unit dan integration tests | Codex | BLOCKED | Test report |
| WNID-031 | SIT browser PC/mobile dan LAN 3–6 pemain | Agy | BLOCKED | SIT report |
| WNID-032 | Android packaging feasibility dan proposal | Agy | BACKLOG | Android proposal |
| WNID-033 | Release readiness review | Agy + PO | BLOCKED | Release decision |

## Aturan Queue

- Codex hanya mengerjakan task `READY` yang memiliki acceptance criteria.
- Task `BLOCKED` tidak boleh dikerjakan sebelum dependency diselesaikan.
- Agy boleh mengusulkan perubahan status berdasarkan bukti.
- Perubahan prioritas atau scope produk memerlukan persetujuan Product Owner.
- Setiap perubahan pada `protocol/WORK_QUEUE.md` (status, owner, output, blocker, atau penambahan task baru) **wajib disinkronkan** ke file per-ID di `TASKS/WNID-xxx.md` (dan `TASKS/README.md` bila ada task baru) **serta** `TASKS/00_WNID_TASK_SUMMARY.xlsx` (jalankan `python protocol/sync_tasks_xlsx.py`) agar Product Owner dapat melakukan recon cepat per task maupun keseluruhan.
