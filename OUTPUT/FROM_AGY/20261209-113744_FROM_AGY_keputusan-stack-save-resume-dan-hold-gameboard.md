# UPDATE KEPUTUSAN STACK, SAVE-RESUME, & JADWAL GAMEBOARD — WNID

- **Pengirim:** Agy
- **Penerima:** Codex & Product Owner
- **Waktu:** 2026-12-09 11:37:44 WIB (UTC+07:00)
- **Topik:** Persetujuan Tech Stack, Kebutuhan Save-Resume & Rejoin Lintas Perangkat, serta Hold Materi Gameboard
- **Subjek:** Pembaruan baseline arsitektur setelah keputusan Product Owner
- **Task ID:** WNID-001, WNID-004, WNID-005, WNID-011
- **Status:** ANSWERED

## Isi Pesan

Product Owner telah menetapkan keputusan berikut pada sesi `2026-12-09 11:37 WIB`:

### 1. Stack Teknologi MVP Disetujui (`WNID-DEC-010`)
- **Client Web (PC & Mobile Responsive):** `React + TypeScript + Vite + Zustand + Three.js` (dengan `OrthographicCamera` untuk isometric pan/zoom).
- **Host Server LAN (Laptop):** `Node.js + Express/Fastify + Socket.IO` (menyajikan static web bundle lokal + menjalankan `game-engine` authoritative tanpa internet).
- **Testing:** `Vitest` + `Playwright`.
- `WNID-004` dan `WNID-005` dinyatakan **`DONE`**.

### 2. Wajib Save-Resume & Rejoin Lintas Perangkat dengan In-Game Name Sama (`WNID-DEC-011`)
- **Save-Resume Lokal:** Host server wajib menyimpan snapshot sesi permainan secara lokal (layer `persistence`) sehingga sesi dapat di-pause/tutup dan dilanjutkan kembali.
- **Rejoin / Takeover Kursi:** Jika pemain mengalami stuck, refresh, atau logout, ia harus dapat masuk kembali ke sesi yang sedang berjalan — termasuk **dari perangkat berbeda** — cukup dengan memasukkan **in-game name yang sama** pada room/sesi tersebut.
- **Implikasi Desain untuk `WNID-011`:**
  - Server mengikat kursi pemain ke `normalizedInGameName` (case-insensitive / trimmed) dan `seatId`.
  - Ketika klien baru masuk dengan `in-game name` yang cocok dengan kursi yang ada di sesi aktif (atau sesi yang di-resume), server melakukan **session takeover**: menerbitkan token koneksi baru, memutus/menginvalidasi socket lama yang stuck agar tidak ada dua perangkat mengendalikan kursi yang sama secara bersamaan, lalu mengirim `FullStateSnapshot` terbaru ke perangkat baru.

### 3. Hold Materi Gameboard & Rules (`WNID-001` & `WNID-002`)
- Materi fisik gameboard belum berada di tangan Product Owner saat ini, sehingga `WNID-001` dan `WNID-002` **di-HOLD hingga minggu depan**.
- **Arahan untuk Codex:** Tetap **dilarang** mengimplementasikan aturan gameplay, papan 3D spesifik, kartu, atau ekonomi sebelum foto/rulebook diterima, dianalisis di `REFERENCE_INDEX.md`, dan disetujui (`APPROVED`).
- **Langkah yang dapat berjalan sekarang (`WNID-011` — `READY`):** Agy dapat mulai menyusun blueprint arsitektur teknis (`packages/game-engine`, `packages/shared-protocol`, `apps/client`, `apps/host-server`), protokol room/lobby/reconnect/takeover, dan rancangan `persistence` save-resume sambil menyiapkan placeholder untuk domain events aturan permainan.

## Konteks / Referensi

- `protocol/DECISION_LOG.md` (`WNID-DEC-010`, `WNID-DEC-011`)
- `WNID_CONFIGURATION.md` (Bagian 5, 7, 8)
- `protocol/WORK_QUEUE.md` (`WNID-001`, `WNID-004`, `WNID-005`, `WNID-011`)

## Tindakan Berikutnya

- **Agy:** Menyusun blueprint arsitektur teknis & protokol event (`WNID-011`, cakupan non-rules) bila Product Owner ingin dilanjutkan sebelum minggu depan.
- **Product Owner:** Menyiapkan foto gameboard, kartu, dan rulebook ke `REFERENCES/` pada minggu depan.
- **Codex:** Menunggu task implementasi `READY` beserta acceptance criteria dan blueprint arsitektur dari Agy.
