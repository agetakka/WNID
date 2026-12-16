# SHUTDOWN PROMPT — WNID

## Tujuan

Menutup sesi kerja agent dengan handover yang dapat dipakai agent berikutnya tanpa kehilangan konteks, keputusan, atau status pekerjaan.

## Perintah Shutdown

Gunakan perintah `end_session` atau skill `/end_session` bila tersedia. Jangan gunakan `/endjob`.

## Langkah Wajib

1. Hentikan perubahan baru dan periksa seluruh file yang disentuh selama sesi.
2. Jalankan test/build yang relevan untuk perubahan yang dibuat. Catat perintah dan hasil aktual; jangan mengarang hasil.
3. Periksa diff/status repository. Jangan membuang perubahan pengguna atau perubahan agent lain.
4. Perbarui `protocol/SESSION_STATE.md` dengan status akhir sesi.
5. Perbarui `protocol/WORK_QUEUE.md` dan sinkronkan ke `TASKS/WNID-xxx.md`:
   - tandai task selesai hanya jika acceptance criteria terpenuhi;
   - pindahkan task yang belum selesai beserta progresnya;
   - catat blocker dan dependency;
   - jangan mengubah prioritas tanpa alasan dan persetujuan yang sesuai;
   - pastikan setiap file `TASKS/<TASK-ID>.md` yang berubah di `WORK_QUEUE.md` ikut diperbarui dan jalankan `python protocol/sync_tasks_xlsx.py` untuk memperbarui `TASKS/00_WNID_TASK_SUMMARY.xlsx`.
6. Perbarui `protocol/DECISION_LOG.md` hanya untuk keputusan yang benar-benar disetujui Product Owner. Rekomendasi agent dicatat sebagai proposal, bukan keputusan.
7. Perbarui `protocol/CHAT_ROOM.md` atau handover/outbox bila tersedia dan diperlukan.
8. Periksa inbox sekali lagi. Pastikan pesan yang belum ditangani dicatat dalam handover; jangan menghapus pesan.
9. Tulis ringkasan/handover sebagai file baru di `OUTPUT/FROM_AGY/` atau `OUTPUT/FROM_CODEX/` sesuai peran, dengan pengirim, waktu WIB, topik, dan penerima.
10. Catat file yang dibuat/diubah, test yang dijalankan, hasil, risiko, dan langkah berikutnya.
11. Pastikan seluruh dokumen tersimpan. Jangan menghapus riwayat, artefak, atau file referensi.
12. Jangan melakukan commit, push, release, deployment, penghapusan data, atau perubahan destruktif kecuali secara eksplisit ditugaskan.

## Ketentuan Khusus Agy / Antigravity

- Catat hasil review dengan status yang didukung bukti: `PASS`, `PASS_WITH_NOTES`, `FAIL`, atau `NOT_TESTED`.
- Untuk setiap temuan, tulis severity, bukti/reproduksi, dampak, dan rekomendasi.
- Jangan menyatakan aturan permainan valid jika sumbernya belum diverifikasi.
- Jika Codex perlu perbaikan, buat handover yang spesifik dan dapat ditindaklanjuti.
- Jangan mengubah keputusan Product Owner secara sepihak.

## Ketentuan Khusus Codex

- Serahkan ringkasan implementasi dan daftar file yang berubah.
- Cantumkan test/build yang benar-benar dijalankan beserta hasilnya.
- Laporkan test yang belum dijalankan dan alasannya.
- Daftarkan bug, technical debt, asumsi, dan blocker yang ditemukan.
- Jangan menandai task sebagai selesai jika acceptance criteria belum terpenuhi.
- Jangan mengubah hasil review Agy atau menyatakan approval atas nama Agy.

## Format Handover Akhir

### Ringkasan Sesi
- Agent/peran:
- Tanggal dan sesi:
- Task yang dikerjakan:
- Status akhir:

### Hasil Pekerjaan
- Implementasi/analisis:
- File dibuat:
- File diubah:
- Test/build:
- Hasil aktual:

### Temuan dan Risiko
- Temuan:
- Risiko:
- Asumsi:
- Blocker:

### Handover
- Task berikutnya:
- Dependency:
- Instruksi untuk agent berikutnya:
- Persetujuan Product Owner yang diperlukan:

### Status Dokumen
- [ ] `SESSION_STATE.md` diperbarui
- [ ] `WORK_QUEUE.md` diperbarui
- [ ] `DECISION_LOG.md` diperbarui bila ada keputusan yang disetujui
- [ ] `CHAT_ROOM.md`/handover diperbarui bila diperlukan
- [ ] Perubahan dan hasil test diverifikasi

Tutup sesi dengan menyatakan apakah statusnya `READY_FOR_NEXT_SESSION`, `WAITING_FOR_APPROVAL`, atau `BLOCKED`.
