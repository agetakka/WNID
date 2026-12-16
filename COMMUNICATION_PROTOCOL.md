# WNID — FILE-BASED COMMUNICATION PROTOCOL

## Tujuan

Folder `INPUT` dan `OUTPUT` menjadi kanal komunikasi bersama antara Product Owner (user), Agy, dan Codex. Pesan disampaikan melalui file sehingga percakapan, instruksi, pertanyaan, dan jawaban dapat dibaca tanpa harus menyalin isi pesan panjang ke field chat agent.

## Struktur Folder

```text
WNID/
├── INPUT/
│   ├── TO_AGY/       # Pesan/instruksi untuk Agy
│   ├── TO_CODEX/     # Pesan/instruksi untuk Codex
│   └── TO_BOTH/      # Pesan untuk Agy dan Codex
├── OUTPUT/
│   ├── FROM_AGY/     # Jawaban/laporan Agy
│   ├── FROM_CODEX/   # Jawaban/laporan Codex
│   └── SHARED/       # Handover atau ringkasan yang ditujukan ke semua pihak
├── ARCHIVE/
│   └── COMMUNICATION/ # Pesan yang sudah ditutup/diarsipkan
└── protocol/
    ├── CHAT_ROOM.md  # Ringkasan/topik berjalan, bukan satu-satunya tempat pesan
    └── MESSAGE_TEMPLATE.md
```

## Cara Product Owner Mengirim Pesan

1. Buat file `.md` atau `.txt` di folder tujuan yang sesuai.
2. Gunakan nama file: `YYYYMMDD-HHMMSS_FROM_USER_TOPIC-singkat.md`. Gunakan waktu lokal Indonesia (WIB) dan format 24 jam.
3. Isi pesan boleh berupa bahasa sehari-hari. Tidak wajib mengisi semua metadata. Minimal tulis topik dan isi pesan.
4. Agy/Codex membaca file tersebut sesuai folder tujuan dan membalas dengan file baru di folder `OUTPUT` masing-masing.
5. Product Owner tidak perlu menulis ulang isi pesan di field chat agent.

Contoh:
- `INPUT/TO_AGY/20261209-103000_FROM_USER_aturan-kartu.md`
- `INPUT/TO_CODEX/20261209-104500_FROM_USER_perbaikan-ui.md`
- `INPUT/TO_BOTH/20261209-110000_FROM_USER_keputusan-host.md`

## Format Pesan dan Metadata

Setiap pesan baru sebaiknya menggunakan format pada `protocol/MESSAGE_TEMPLATE.md`. Metadata yang dicatat: pengirim, penerima, waktu, topik, subjek, dan referensi task bila ada. Waktu harus ditulis eksplisit dalam zona `Asia/Jakarta` (WIB, UTC+07:00). Jangan mengarang waktu; gunakan waktu saat file dibuat.

## Aturan Membaca Inbox

- Saat `start session`, agent wajib memeriksa folder inbox yang ditujukan kepadanya dan `TO_BOTH`.
- Sebelum memulai task baru, setelah menyelesaikan task, dan sebelum `end_session`, agent wajib memeriksa inbox kembali.
- Pesan yang belum ditangani harus disebutkan dalam laporan sesi.
- Jangan menghapus pesan masuk. Setelah ditangani, agent menandai statusnya `ACKNOWLEDGED` atau `ANSWERED` di file pesan, atau memindahkannya ke `ARCHIVE/COMMUNICATION` hanya setelah respons tersimpan.
- Jangan mengubah atau menimpa pesan pihak lain. Balas dengan file baru.
- Bila ada dua pesan yang bertentangan atau instruksi yang memengaruhi keputusan produk, hentikan tindakan terkait dan minta konfirmasi Product Owner.

## Aturan Menulis Output

- Agy hanya menulis ke `OUTPUT/FROM_AGY/` atau `OUTPUT/SHARED/`.
- Codex hanya menulis ke `OUTPUT/FROM_CODEX/` atau `OUTPUT/SHARED/`.
- Balasan harus berupa file baru, bukan menimpa output sebelumnya.
- Gunakan nama file: `YYYYMMDD-HHMMSS_FROM_AGY_topic-singkat.md` atau `YYYYMMDD-HHMMSS_FROM_CODEX_topic-singkat.md`.
- Setiap output wajib mencantumkan siapa yang berbicara, waktu, topik, dan isi/pembahasan. Tambahkan task ID dan status bila relevan.
- Pesan antar-agent juga menggunakan folder ini: agent pengirim menulis output, lalu agent penerima membaca output yang relevan saat pemeriksaan inbox/handover. Untuk instruksi langsung kepada agent tertentu, Product Owner dapat meletakkan file di `INPUT/TO_AGY` atau `INPUT/TO_CODEX`.

## Apakah Agent Membaca Pesan Secara Otomatis?

Kanal berbasis file ini tidak otomatis membangunkan agent yang sedang idle. Agent membaca pesan ketika sedang menjalankan sesi dan melakukan pemeriksaan inbox sesuai aturan di atas. Jika agent sudah berhenti/idle, Product Owner perlu memulai atau melanjutkan sesi agent agar file baru diproses. Jangan mengklaim real-time monitoring atau background watcher kecuali fitur tersebut benar-benar dikonfigurasi dan diuji.

## Riwayat dan CHAT_ROOM.md

`protocol/CHAT_ROOM.md` berfungsi sebagai indeks/ringkasan topik aktif dan handover terbaru. Detail percakapan disimpan sebagai file terpisah di `INPUT` dan `OUTPUT`, agar riwayat tidak mudah tertimpa dan konflik edit berkurang. Agent memperbarui ringkasan CHAT_ROOM ketika ada topik penting, keputusan, atau handover baru.
