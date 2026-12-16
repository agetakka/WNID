# Cara Berkomunikasi dengan Agy dan Codex melalui Folder

1. Buka `F:\Project AI\WNID`.
2. Untuk memberi instruksi ke Agy, buat file `.md` di `INPUT/TO_AGY/`.
3. Untuk memberi instruksi ke Codex, buat file `.md` di `INPUT/TO_CODEX/`.
4. Untuk memberi informasi ke keduanya, gunakan `INPUT/TO_BOTH/`.
5. Baca jawaban Agy di `OUTPUT/FROM_AGY/` dan jawaban Codex di `OUTPUT/FROM_CODEX/`.
6. File terbaru dapat diurutkan berdasarkan nama karena nama file diawali tanggal dan jam.

Isi pesan boleh langsung berupa kalimat biasa. Contoh minimal:

```markdown
- Pengirim: Product Owner
- Penerima: Agy
- Waktu: 2026-12-09 10:30 WIB
- Topik: Aturan permainan

Tolong lanjutkan inventarisasi aturan kartu dan laporkan aturan yang belum jelas.
```

Untuk detail lengkap, baca `COMMUNICATION_PROTOCOL.md`.

**Catatan:** ini adalah sistem pesan berbasis file, bukan chat real-time. Agent membaca file ketika sesi aktif dan melakukan pemeriksaan inbox. Jika agent sedang idle, lanjutkan/buka sesi agent agar pesan baru dibaca.
