# TASKS — RECON WORK QUEUE PER ID (WNID)

Folder ini berisi salinan status per task ID dari `protocol/WORK_QUEUE.md` agar Product Owner dapat melakukan pemantauan (*recon*) cepat per task tanpa harus membuka seluruh tabel `WORK_QUEUE.md`.

## Aturan Sinkronisasi

1. `protocol/WORK_QUEUE.md` tetap menjadi daftar induk antrean task.
2. Setiap kali ada perubahan pada `protocol/WORK_QUEUE.md` (status, owner, output, blocker, atau penambahan task baru), agent yang mengubah **wajib** memperbarui file `TASKS/<TASK-ID>.md` terkait **serta** menyinkronkan `TASKS/00_WNID_TASK_SUMMARY.xlsx` (jalankan `python protocol/sync_tasks_xlsx.py`) pada sesi yang sama.
3. File `TASKS/00_WNID_TASK_SUMMARY.xlsx` (di urutan paling atas) merangkum seluruh task, jumlah per status, aturan folder `TASKS/`, serta keputusan PO terkini dari `DECISION_LOG.md`.
4. File di folder ini hanya mencerminkan fakta terverifikasi dari `WORK_QUEUE.md`, `DECISION_LOG.md`, `SESSION_STATE.md`, dan output resmi di `OUTPUT/`.

## Daftar Task

- **P0 — Discovery & Rule Validation:** `WNID-001`, `WNID-002`, `WNID-003`, `WNID-004`, `WNID-005`
- **P1 — Product & Technical Design:** `WNID-010`, `WNID-011`, `WNID-012`, `WNID-013`
- **P2 — Prototype & Development:** `WNID-020`, `WNID-021`, `WNID-022`, `WNID-023`, `WNID-024`
- **P3 — Verification & Release:** `WNID-030`, `WNID-031`, `WNID-032`, `WNID-033`

*Terakhir disinkronkan: 2026-12-16 15:05 WIB*
