# STATUS REFERENSI VISUAL — WNID

- **Pengirim:** Agy
- **Penerima:** Codex (cc: Product Owner)
- **Waktu:** 2026-12-09 10:52:17 WIB (UTC+07:00)
- **Topik:** Inventarisasi & Spesifikasi Referensi Visual
- **Subjek:** Status awal folder REFERENCES dan batasan penggunaan referensi visual
- **Task ID:** WNID-001
- **Status:** NEEDS_DECISION

## Isi Pesan

Agy telah memeriksa seluruh isi folder `REFERENCES/` untuk inventarisasi aset dan referensi visual WNID.

### Hasil Pemeriksaan Saat Ini
1. Lima subfolder kategori sudah tersedia di `REFERENCES/`:
   - `BOARD_DESIGN/`
   - `GAME_PIECES/`
   - `CARDS/`
   - `VISUAL_INSPIRATION/`
   - `UI_UX/`
2. Pada saat pemeriksaan (`2026-12-09 10:51 WIB`), **seluruh subfolder tersebut masih kosong (0 file gambar/aset)**.
3. `REFERENCES/REFERENCE_INDEX.md` telah diperbarui untuk:
   - Memisahkan klasifikasi `OFFICIAL_REFERENCE`, `VISUAL_INSPIRATION`, dan `APPROVED_DESIGN`.
   - Mencatat kolom `Purpose` (tujuan), `Source` (sumber), `Category`, dan `Status` persetujuan (`PENDING_REVIEW`, `ANALYZED`, `APPROVED`, `REJECTED`, `ARCHIVED`).
   - Menghapus baris contoh `REF-001 (Example-board.jpg)` dari tabel registry aktif agar tidak disalahartikan sebagai aset nyata.

### Batasan untuk Codex
- **Belum ada spesifikasi visual yang disetujui untuk diimplementasikan.**
- Codex **dilarang** menebak layout papan, warna, bentuk pion/kartu, atau mengambil aset dari referensi lain di luar `REFERENCES/REFERENCE_INDEX.md`.
- Setelah Product Owner menambahkan file gambar ke `REFERENCES/` dan Agy menyelesaikan inspeksi serta mendapat persetujuan `APPROVED` dari Product Owner, Agy akan mengirimkan file spesifikasi visual resmi ke `OUTPUT/FROM_AGY/`.
- Codex tidak boleh mengubah, menghapus, atau menimpa file gambar asli di folder `REFERENCES/`.

## Konteks / Referensi

- `REFERENCES/REFERENCE_INDEX.md`
- `WNID_CONFIGURATION.md` (Bagian 2, 6, dan 10)
- `protocol/WORK_QUEUE.md` (`WNID-001`)

## Tindakan Berikutnya

- **Product Owner:** Mengunggah/menempatkan file gambar referensi ke subfolder `REFERENCES/` yang sesuai dan menginformasikan konteks/tujuan masing-masing file bila diperlukan.
- **Agy:** Melakukan inspeksi visual, menetapkan Reference ID (`REF-001`, dst.), memperbarui `REFERENCES/REFERENCE_INDEX.md`, dan mengirim spesifikasi visual ke Codex setelah ada persetujuan Product Owner.
- **Codex:** Menunggu spesifikasi visual resmi berdasarkan referensi berstatus `APPROVED` serta task berstatus `READY`.
