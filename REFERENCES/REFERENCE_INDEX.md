# WNID - REFERENCE INDEX

**Project:** WNI Simulator Digital (WNID)  
**Document:** Reference Index  
**Owner:** Product Owner  
**Purpose:** Central registry for visual references, game assets, and design inspiration.

---

## 1. General Rules

1. All reference files must be stored inside the `REFERENCES` directory.
2. Original reference files must never be modified, overwritten, or deleted by agents.
3. Every reference must have a unique Reference ID.
4. Agy is responsible for inspecting and documenting references.
5. Codex must consult this index before implementing visual elements.
6. References are not automatically approved design decisions.
7. If a reference is unclear, Agy must ask the Product Owner.

## 2. Reference Categories

| Category | Folder | Description |
|---|---|---|
| Board Design | BOARD_DESIGN | Original board, layout, tiles, paths |
| Game Pieces | GAME_PIECES | Pawns, dice, houses, tokens |
| Cards | CARDS | Destiny, Misfortune, Property cards |
| Visual Inspiration | VISUAL_INSPIRATION | Art style, lighting, perspective |
| UI/UX | UI_UX | Menus, HUD, player interface |

## 3. Reference Registry

Agy must register each discovered reference in the table below. Original reference files must never be modified, overwritten, or deleted.

### Reference Types (Klasifikasi Sumber)

- `OFFICIAL_REFERENCE`: Referensi resmi dari produk/komponen asli (mis. papan asli, kartu asli, buku aturan, foto fisik resmi).
- `VISUAL_INSPIRATION`: Referensi gaya visual, pencahayaan, atau komposisi sebagai inspirasi (tidak mengikat untuk disalin).
- `APPROVED_DESIGN`: Desain atau spesifikasi visual yang telah disetujui Product Owner untuk diimplementasikan.

### Reference Status (Status Persetujuan)

- `PENDING_REVIEW`: Baru ditemukan, belum dianalisis oleh Agy.
- `ANALYZED`: Sudah diperiksa dan didokumentasikan oleh Agy; menunggu konfirmasi/persetujuan Product Owner.
- `APPROVED`: Disetujui secara eksplisit oleh Product Owner sesuai batasan pada bagian Design Decisions.
- `REJECTED`: Ditolak secara eksplisit oleh Product Owner (tidak boleh digunakan).
- `ARCHIVED`: Tidak lagi digunakan secara aktif.

### Active Registry

Contoh format baris:
`| REF-001 | board-top.jpg | BOARD_DESIGN | OFFICIAL_REFERENCE | Referensi layout & urutan petak papan asli | Foto papan asli WNID | Product Owner | ANALYZED |`

| Reference ID | File Name | Category | Type | Purpose | Description | Source | Status |
|---|---|---|---|---|---|---|---|
| REF-001 | `OFFICIAL_GAME/RULEBOOK/wnid_official_rulebook_verified.md` | RULEBOOK | OFFICIAL_REFERENCE | Induk aturan inti, setup, giliran, resolusi petak, BEKASI, Tol permanen, bangkrut & menang/kalah | Baseline aturan inti disetujui PO (`WNID-DEC-012`, `015`, `016`, `017`: 3–6 pemain, modal awal `IDR 10.000.000`, gaji START `IDR 1.000.000`); foto fisik Hal. 1–9 belum diunggah | Product Owner | APPROVED |
| REF-002 | `OFFICIAL_GAME/PLAYER_GUIDE/wnid_player_guide_core_rules_verified.md` | PLAYER_GUIDE | OFFICIAL_REFERENCE | Urutan giliran, dadu kembar (ambil Kartu Takdir), gaji START `IDR 1.000.000`, likuidasi `50%` | Baseline alur giliran & likuidasi disetujui (`WNID-DEC-015`); foto `Player Guide 1-2.jpg` belum diunggah | Product Owner | APPROVED |
| REF-003 | `OFFICIAL_GAME/BOARD/wnid_board_layout_tile_map_verified.md` | BOARD | OFFICIAL_REFERENCE | Peta 45 petak (`index 0–44`) searah jarum jam & zona `BEKASI` | Ekstraksi foto papan tervalidasi PO (`WNID-DEC-016`: `Index 10 = Pontianak`, `Musibah = 14, 21, 35, 39, 43`); foto `Board *.jpg` belum diunggah | Product Owner | APPROVED |
| REF-004 | `OFFICIAL_GAME/MONEY_AND_PROPERTY/wnid_property_cards_database_verified.md` | MONEY_AND_PROPERTY | OFFICIAL_REFERENCE | Database 25 Surat Tanah (`tile_index`, harga, sewa 4 tier, biaya bangunan, pasif Bandung) | Baseline 25 properti disetujui (`WNID-DEC-013` ejaan `SUMATRA`/`Makasar`, `WNID-DEC-014` uang digital); foto fisik kartu belum diunggah | Product Owner | APPROVED |
| REF-005 | `OFFICIAL_GAME/CARDS/wnid_musibah_cards_database_verified.md` | CARDS | OFFICIAL_REFERENCE | Database 22 Kartu Musibah (`M-01`–`M-22`, fase *stopwatch*, tier `5-6`/`3-4`/`1-2`) | Baseline 22 Kartu Musibah disetujui (`WNID-DEC-021`: input umur awal untuk `M-18`/`M-20`; catatan index non-aturan `6, 18, 27, 39` hanya dicatat dan tidak mengubah peta `REF-003`); foto belum diunggah | Product Owner | APPROVED |
| REF-006 | `OFFICIAL_GAME/CARDS/wnid_takdir_cards_database_verified.md` | CARDS | OFFICIAL_REFERENCE | Database 35 jenis / 40 lembar Kartu Takdir (`T-01`–`T-35`, simpan maks. 2, fase *stopwatch*) | Baseline Kartu Takdir disetujui (`WNID-DEC-018` `T-22=1x`, `WNID-DEC-019` `T-24` pilih sendiri, `WNID-DEC-021` `T-06`/`T-07` hold+toggle & `T-08` pop-up input; catatan index `3, 14, 24, 34` tidak dipakai); foto belum diunggah | Product Owner | APPROVED |

## 4. Visual Analysis

For each analyzed image, Agy should document:

- Main object and visible components.
- Shape, dimensions, and proportions when observable.
- Color palette.
- Perspective and camera angle.
- Material and texture characteristics.
- Lighting and shadow.
- Important visual details.
- Potential implementation approach.

Do not invent measurements or details that cannot be verified from the image.

## 5. Design Decisions

References that have been explicitly approved by the Product Owner may be used as implementation guidance.

For each approved reference, record:

- Reference ID.
- Approved elements.
- Elements that must not be copied.
- Intended use in WNID.
- Related decision log entry, if available.

## 6. Reference History

| Date | Reference ID | Action | By | Notes |
|---|---|---|---|---|
| 2026-12-09 10:51 WIB | - | INITIAL_INVENTORY | Agy | Inventarisasi awal folder `REFERENCES`: 5 subfolder (`BOARD_DESIGN`, `GAME_PIECES`, `CARDS`, `VISUAL_INSPIRATION`, `UI_UX`) sudah tersedia dan masih kosong (0 file). Struktur registry diperbarui untuk membedakan `OFFICIAL_REFERENCE`, `VISUAL_INSPIRATION`, dan `APPROVED_DESIGN`. |
| 2026-12-16 14:32 WIB | REF-001 s.d. REF-006 | AUDIT_AND_REGISTER | Agy | Mendaftarkan 6 dokumen ekstraksi terverifikasi di `REFERENCES/OFFICIAL_GAME/*` (hash SHA-256 identik dengan salinan di root). Folder `DICE/`, `PAWN_AND_TOKENS/`, serta foto fisik yang dirujuk masih kosong. Detail audit dicatat di `OUTPUT/FROM_AGY/20261216-143000_FROM_AGY_audit-referensi-resmi-dan-inkonsistensi-papan.md`. |
| 2026-12-16 14:38 WIB | REF-001 s.d. REF-004 | APPROVE_BASELINE | Agy (atas keputusan PO) | Mengunci baseline `REF-001` s.d. `REF-004` menjadi `APPROVED` sesuai `WNID-DEC-012` s.d. `WNID-DEC-017` (modal awal `IDR 10.000.000`, gaji START `IDR 1.000.000`, peta 45 petak `Index 10 = Pontianak`, ejaan `SUMATRA`/`Makasar`, uang digital). `REF-005` & `REF-006` tetap `ANALYZED` menunggu klarifikasi detail kartu. |
| 2026-12-16 14:46 WIB | REF-005 s.d. REF-006 | APPROVE_BASELINE | Agy (atas keputusan PO) | Mengunci `REF-005` & `REF-006` menjadi `APPROVED` sesuai `WNID-DEC-018` (`T-22 = 1x`), `WNID-DEC-019` (`T-24` pilih sendiri), dan `WNID-DEC-021` (input umur awal, `T-06`/`T-07` hold+toggle, `T-08` pop-up input baterai). Catatan index belakang kartu di dokumen asli dibiarkan apa adanya dan dicatat non-berwenang. |

---

## 7. Agent Responsibilities

**Agy - Analyst & Reviewer**
- Inspect new references.
- Maintain this index.
- Produce visual analysis and implementation guidance.
- Request clarification or approval when necessary.

**Codex - Developer**
- Read relevant approved references.
- Follow documented visual specifications.
- Report missing or conflicting references.
- Never modify original reference files.

**Product Owner**
- Provide references.
- Explain intended usage when necessary.
- Approve or reject design directions.
- Retain final authority over visual decisions.

---

*This document is a living index and must be updated whenever new references are added or their status changes.*