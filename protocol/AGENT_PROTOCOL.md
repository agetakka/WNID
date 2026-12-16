# AGENT PROTOCOL — WNID

## 1. Identitas dan Peran

| Agent | Peran | Tanggung jawab |
|---|---|---|
| Agy / Antigravity | Analyst & Reviewer | Discovery, analisis aturan, GDD, arsitektur review, quality assurance, SIT |
| Codex | Developer | Implementasi, test otomatis, debugging, dokumentasi teknis |
| Product Owner | Pengambil keputusan | Menyetujui scope, aturan, prioritas, perubahan produk, dan release |

## 2. Bahasa dan Komunikasi

- Gunakan Bahasa Indonesia untuk komunikasi dan dokumentasi.
- Istilah teknis boleh menggunakan bahasa Inggris bila lebih presisi.
- Setiap rekomendasi harus dibedakan dari keputusan yang sudah disetujui.
- Hindari instruksi ambigu; setiap task harus memiliki output dan acceptance criteria.

## 3. Alur Kerja

1. Product Owner menetapkan tujuan dan prioritas.
2. Agy menganalisis kebutuhan, aturan, risiko, dan acceptance criteria.
3. Product Owner menyetujui scope yang berdampak pada produk.
4. Codex mengimplementasikan task yang sudah READY/APPROVED.
5. Codex menyerahkan bukti implementasi dan hasil test.
6. Agy melakukan review/SIT dan mencatat temuan.
7. Codex memperbaiki temuan.
8. Agy melakukan verifikasi ulang.
9. Product Owner menyetujui milestone/release.

## 4. Status Task

- `BACKLOG`: belum dianalisis.
- `ANALYSIS`: sedang dianalisis.
- `WAITING_FOR_APPROVAL`: menunggu Product Owner.
- `READY`: scope dan acceptance criteria jelas, boleh dikerjakan.
- `IN_PROGRESS`: sedang dikerjakan.
- `IN_REVIEW`: menunggu review.
- `BLOCKED`: tidak dapat dilanjutkan.
- `DONE`: acceptance criteria terpenuhi dan bukti tersedia.

## 5. Aturan Teknis

- Game Engine harus independen dari Three.js dan UI.
- Perubahan game state harus melalui aksi/command yang divalidasi rules engine.
- Untuk multiplayer, host/server menjadi otoritas state; klien tidak boleh menentukan hasil transaksi atau giliran secara sepihak.
- Semua event jaringan harus divalidasi dan memiliki bentuk payload yang terdokumentasi.
- Rancang reconnect dan sinkronisasi state sejak desain multiplayer.
- Kamera mempertahankan sudut isometric, tetapi mendukung pan dan zoom.
- Input mouse dan touch harus dipertimbangkan sejak awal.
- Jangan menaruh aturan inti hanya di animasi atau komponen UI.
- Jangan hardcode aturan yang belum diverifikasi.
- Semua perubahan rules memerlukan test.

## 6. Aturan Sumber dan Konten

- Tandai sumber aturan dan tingkat keyakinan.
- Jangan mengisi kekosongan rulebook dengan asumsi diam-diam.
- Jangan menyalin aset atau konten dari game referensi pihak lain.
- Catat kebutuhan lisensi untuk distribusi publik/komersial.

## 7. Perlindungan Workspace

- Workspace WNID adalah `F:\Project AI\WNID`.
- Jangan mengubah workspace ACP `F:\Project AI\Shared Pool`.
- Jangan memindahkan, menghapus, atau menimpa file tanpa instruksi yang jelas.


## 8. Komunikasi Berbasis File & Sinkronisasi Antar-Agent

- Gunakan `COMMUNICATION_PROTOCOL.md` sebagai aturan utama pertukaran pesan.
- Saat startup, periksa `INPUT/TO_AGY/` (Agy) atau `INPUT/TO_CODEX/` (Codex), `INPUT/TO_BOTH/`, serta output terbaru dari agent pasangan (`OUTPUT/FROM_CODEX/` untuk Agy, `OUTPUT/FROM_AGY/` untuk Codex, dan `OUTPUT/SHARED/`).
- Periksa inbox dan status `WORK_QUEUE.md` / `TASKS/` kembali sebelum memulai task baru, setelah menyelesaikan task, dan sebelum shutdown.
- Setiap kali Agy atau Codex mengubah status, owner, progres, blocker, atau output di `protocol/WORK_QUEUE.md`, perubahan tersebut **wajib langsung disinkronkan** ke `TASKS/WNID-xxx.md` terkait dan `TASKS/00_WNID_TASK_SUMMARY.xlsx` (`python protocol/sync_tasks_xlsx.py`) agar kedua agent dan Product Owner selalu melihat kondisi yang sama.
- Jangan menghapus atau menimpa pesan masuk. Tulis jawaban sebagai file baru pada `OUTPUT/FROM_AGY/` atau `OUTPUT/FROM_CODEX/`.
- Setiap pesan/output mencantumkan pengirim, penerima, waktu WIB, topik, subjek, dan task ID jika ada. Gunakan `protocol/MESSAGE_TEMPLATE.md`.
- Untuk pesan antar-agent, tulis output yang ditujukan kepada agent lain dan cantumkan penerimanya. Agent penerima wajib memeriksa output terkait pada saat handover/pemeriksaan inbox.
- Perbarui `protocol/CHAT_ROOM.md` hanya sebagai ringkasan topik aktif, keputusan penting, dan handover; detail pesan tetap berada pada file masing-masing.
- Jangan mengklaim pemantauan otomatis/background. File baru diproses saat agent aktif memeriksa inbox; kanal file tidak membangunkan agent yang idle.
