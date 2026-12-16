# WNID-002 — Ekstraksi Aturan Lengkap dan Matriks Status Verifikasi

- **ID:** WNID-002
- **Prioritas:** P0 — Discovery & Rule Validation
- **Owner:** Agy
- **Status:** `DONE`
- **Terakhir Diperbarui:** 2026-12-16 14:52 WIB

## Ringkasan & Cakupan
Melakukan *reverse engineering* seluruh aturan permainan *WNI Simulator* berdasarkan rulebook dan komponen resmi (alur giliran, dadu, perpindahan pion, petak papan, ekonomi, properti, kartu, pajak, dan kondisi kemenangan) serta menandai setiap aturan sebagai `verified`, `inferred`, atau `unresolved`.

## Status & Progres Terbaru
- **Selesai.** Seluruh aturan inti & kartu telah dikunci PO pada `WNID-DEC-012` s.d. `WNID-DEC-024` (termasuk `100%` harga beli properti + bangunan, quorum voting `>50%`, serta upgrade Rumah OKB menghapus 2 Rumah Subsidi).
- Dokumen **Game Rules Specification** & pembaruannya tersedia di `OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md` dan `OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md`.

## Dependency & Blocker
- Tidak ada blocker (`WNID-010` berstatus `READY`). Detail minor nilai OKB pada `100%` Total Aset dicatat di `WNID-003`.

## Output & Referensi Terkait
- Spesifikasi aturan final: `OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md`
- Pembaruan aturan & `WNID-011`: `OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md`
- Referensi sumber: `REFERENCES/OFFICIAL_GAME/` (`REF-001`–`REF-006` `APPROVED`)

## Riwayat Perubahan
- `2026-12-09 11:37 WIB` — `BACKLOG` -> `BLOCKED` (menunggu `WNID-001` selesai minggu depan).
- `2026-12-16 14:35 WIB` — `BLOCKED` -> `IN_PROGRESS` (audit konsistensi peta papan & aturan inti selesai).
- `2026-12-16 14:38 WIB` — Konflik `Index 10` terpecahkan (`Index 10 = Pontianak`, `WNID-DEC-016`).
- `2026-12-16 14:39 WIB` — Modal awal `IDR 10.000.000` dikunci (`WNID-DEC-017`).
- `2026-12-16 14:46 WIB` — `IN_PROGRESS` -> `DONE` (`WNID-DEC-018`–`022` terkunci; `Game Rules Specification` selesai disusun).
- `2026-12-16 14:52 WIB` — Pembaruan aturan bangunan OKB, rumus `100%`, & quorum `>50%` ditambahkan (`WNID-DEC-023`, `WNID-DEC-024`).
