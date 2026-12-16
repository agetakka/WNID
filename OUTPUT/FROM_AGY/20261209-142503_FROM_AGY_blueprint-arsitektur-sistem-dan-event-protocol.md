# BLUEPRINT ARSITEKTUR SISTEM & EVENT PROTOCOL — WNID

- **Pengirim:** Agy
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-09 14:25:03 WIB (UTC+07:00)
- **Topik:** System Architecture dan Event Protocol (Cakupan Non-Rules)
- **Subjek:** Blueprint arsitektur modular, komunikasi LAN host laptop, save-resume lokal, rejoin lintas perangkat, kamera isometric, dan protokol event
- **Task ID:** WNID-011
- **Status:** NEEDS_DECISION

## Isi Pesan

Dokumen ini merupakan blueprint arsitektur teknis **WNID-011** berdasarkan keputusan yang sudah disetujui (`WNID-DEC-001` s.d. `WNID-DEC-011`).

> **Batasan Penting (Guardrail):** Karena `WNID-001` dan `WNID-002` sedang di-hold hingga minggu depan menunggu gameboard fisik dan unggahan rulebook, **seluruh event/payload aturan permainan pada dokumen ini bersifat *extensible placeholder*** dan tidak mengunci atau menebak aturan permainan apa pun.

---

### 1. Struktur Proyek & Pemisahan Layer (Monorepo)

Prinsip arsitektur utama: **Game Engine independen dari renderer 3D, UI, database, maupun transport multiplayer.**

```text
wnid/
├── packages/
│   ├── shared-protocol/          # Kontrak tipe TS + runtime schema validator (Zod)
│   │   ├── src/
│   │   │   ├── room.ts           # Room, Seat, HostMode, Rejoin & Session types
│   │   │   ├── commands.ts       # Client -> Server command schemas
│   │   │   ├── events.ts         # Server -> Client event & snapshot schemas
│   │   │   └── game-placeholder.ts # Envelope placeholder sampai WNID-002 selesai
│   └── game-engine/              # Pure TypeScript rules engine (0 DOM, 0 Three.js, 0 Socket.IO)
│       ├── src/
│       │   ├── engine.ts         # Pure dispatcher: dispatch(state, cmd, rng)
│       │   ├── rng.ts            # Injectable RNG interface (deterministik untuk unit test)
│       │   └── state.ts          # CoreState + placeholder RulesState
├── apps/
│   ├── host-server/              # Node.js + Express/Fastify + Socket.IO + Persistence
│   │   └── src/
│   │       ├── server.ts         # HTTP static server (0.0.0.0:PORT) + Socket.IO attach
│   │       ├── network-info.ts   # Deteksi IP LAN fisik (filter VPN/WSL/Docker) + QR URL
│   │       ├── room-manager.ts   # Otoritas room, seat takeover, lock stateVersion
│   │       ├── save-store.ts     # Atomic JSON save-resume persistence di ./data/saves/
│   │       └── command-router.ts # Validasi payload -> game-engine -> broadcast & autosave
│   └── client/                   # React + TypeScript + Vite + Zustand + Three.js
│       └── src/
│           ├── net/              # Socket.IO client adapter + localStorage token/name
│           ├── store/            # Zustand store (room state, UI flags, game snapshot)
│           ├── renderer/         # Three.js engine wrapper + OrthographicCamera controller
│           ├── ui/               # Lobby, Host Control, Board HUD, Mobile Drawer, Save/Rejoin UI
│           └── assets/           # Seluruh aset dibundel lokal (Zero external CDN)
└── tests/                        # Vitest (unit/integration) + Playwright (E2E/responsive)
```

**Aturan Ketergantungan Antar-Paket:**
- `packages/game-engine` hanya boleh mengimpor `packages/shared-protocol` (tidak boleh mengimpor `three`, `react`, `socket.io`, `fs`, atau `window`).
- `apps/client` **tidak pernah** mengeksekusi mutasi `GameState` secara lokal; UI hanya menampilkan state terbaru dari server dan mengirim `ClientCommand`.

---

### 2. Arsitektur Runtime LAN & Mode Host Fleksibel (`WNID-DEC-008`, `WNID-DEC-009`)

#### A. Bootstrapping Server di Laptop Host
1. Saat host menjalankan aplikasi server di laptop, `apps/host-server` mem-bind port TCP (default `3000`, atau otomatis cari port bebas jika terpakai) pada alamat `0.0.0.0`.
2. `network-info.ts` memindai `os.networkInterfaces()` untuk mendapatkan IPv4 LAN aktif (memprioritaskan Wi-Fi/Ethernet `192.168.x.x` / `10.x.x.x` dan menyaring adapter virtual seperti Docker, WSL, Hyper-V, VPN).
3. Server mencetak alamat lokal (`http://localhost:3000`) dan daftar alamat LAN (`http://192.168.x.x:3000`), serta menyediakan endpoint `/api/host-info` agar UI host dapat menampilkan **QR Code** dan **Kode Room** tanpa internet.
4. Seluruh file statis hasil build `apps/client` disajikan langsung oleh `host-server` (zero external CDN, zero internet dependency).

#### B. Dua Mode Host yang Didukung
Saat host membuka `http://localhost:3000` dan membuat room (atau me-resume sesi tersimpan):

| Mode | Perilaku di Laptop Host | Penggunaan |
|---|---|---|
| **`HOST_AND_PLAY`** | Host membuat room, memasukkan *in-game name* miliknya sendiri, dan langsung menempati salah satu kursi pemain di tab browser laptop yang sama (`localhost`). | Host ingin ikut main langsung dari laptop tanpa perlu HP kedua. |
| **`DEDICATED_HOST`** | Laptop host membuka tampilan **Host Board Console** (papan 3D utama, QR Code join, daftar pemain, tombol Save/Pause/Manage Room) dengan peran `HOST_OBSERVER` (tidak memakai kuota 3–6 pemain). | Laptop diletakkan sebagai layar papan utama / TV, sedangkan 3–6 pemain bermain dari HP masing-masing. |

- **Kuota Pemain:** `minPlayers = 3`, `maxPlayers = 6`. Host observer tidak dihitung ke dalam batas 3–6 pemain.

---

### 3. Mekanisme Reconnect, Logout, & Takeover Kursi Lintas Perangkat (`WNID-DEC-011`)

Kebutuhan Product Owner: pemain yang *stuck*, terputus, atau *logout* dapat kembali ke sesi yang sama — termasuk **dari perangkat berbeda dengan memasukkan `in-game name` yang sama**.

#### A. Identitas Kursi & Normalisasi Nama
Setiap pemain yang bergabung ke sesi memiliki struktur kursi:

```typescript
interface PlayerSeat {
  seatId: string;               // UUID tetap selama sesi (mis. "seat-1")
  displayName: string;          // Tampilan asli (mis. "Budi")
  normalizedName: string;       // displayName.trim().toLowerCase() -> kunci unik per room
  connectionStatus: "ONLINE" | "OFFLINE" | "LOGGED_OUT";
  activeSessionToken: string;   // Token rahasia untuk validasi socket saat ini
  lastSeenAt: string;           // ISO timestamp WIB
  isHostPlayer: boolean;
}
```

#### B. Tiga Alur Pemulihan Sesi Pemain
1. **Auto-Reconnect (Tab/HP Sama, Wi-Fi goyang atau layar sempat sleep):**
   - Browser menyimpan `{ roomCode, sessionToken, displayName }` di `localStorage`.
   - Saat koneksi `Socket.IO` tersambung ulang, klien otomatis mengirim `ROOM_REJOIN_BY_TOKEN`.
   - Jika `sessionToken` cocok dengan `activeSessionToken` kursi, server mengubah status menjadi `ONLINE` dan mengirim `STATE_SNAPSHOT` terbaru.
2. **Explicit Logout (`LEAVE_SEAT` / Ganti Perangkat Secara Sadar):**
   - Di UI pemain tersedia tombol **"Keluar Sementara / Ganti Perangkat"**.
   - Server menandai kursi sebagai `LOGGED_OUT`, tetap mempertahankan seluruh aset, posisi pion, kartu, dan giliran pemain di `GameState`, lalu memutus socket lama.
3. **Rejoin / Takeover Lintas Perangkat dengan In-Game Name yang Sama:**
   - Pemain membuka URL room dari HP/perangkat baru, memilih tab **"Masuk Lagi / Ambil Alih Sesi"**, lalu mengetik `roomCode` + `in-game name` yang sama.
   - Server mencari kursi dengan `normalizedName === inputName.trim().toLowerCase()`:
     - **Kasus A (Kursi berstatus `OFFLINE` atau `LOGGED_OUT`):** Server langsung menyetujui masuk, menerbitkan `activeSessionToken` baru, mengikat socket baru ke kursi tersebut, mengubah status menjadi `ONLINE`, dan mengirim `STATE_SNAPSHOT`.
     - **Kasus B (Kursi masih terbaca `ONLINE`, mis. tab lama di HP pertama nge-freeze / nyangkut):** Server tidak langsung memblokir pemain; server mengembalikan status konfirmasi `RECLAIM_CONFIRM_REQUIRED` (*"Pemain dengan nama X masih tercatat terhubung. Ambil alih sesi dari perangkat ini?"*). Setelah pemain mengonfirmasi (`confirmTakeover: true`):
       1. Server mengirim event `SESSION_REPLACED` ke socket lama dan memutus socket lama (`socket.disconnect(true)`).
       2. Server mengganti `activeSessionToken` dengan token baru sehingga socket lama tidak lagi bisa mengirim command apa pun meskipun masih terbuka di tab lama.
       3. Server mengirim `STATE_SNAPSHOT` ke perangkat baru dan menyiarkan `PLAYER_STATUS_CHANGED` ke seluruh pemain di room agar transparan.
   - **Kasus C (Nama tidak cocok saat game sudah `IN_PROGRESS`):** Ditolak dengan error `SEAT_NOT_FOUND_IN_ACTIVE_GAME` (pemain baru tidak bisa menyusup di tengah game yang sedang berjalan dengan nama baru, kecuali nanti aturan resmi mendukung *drop-in* — saat ini asumsi default: daftar pemain dikunci saat game dimulai).

---

### 4. Arsitektur Save–Resume Lokal (`persistence` di Laptop Host — `WNID-DEC-011`)

#### A. Format & Lokasi Penyimpanan
- Disimpan secara lokal di laptop host pada direktori `./data/saves/` (berkas JSON per `sessionId`, mis. `wnid-save-20261209-143000-ABCD.json`).
- **Atomic Write:** Setiap penyimpanan menulis terlebih dahulu ke `<file>.tmp`, melakukan flush, lalu me-rename ke `<file>.json`. Ini mencegah file save rusak (*corrupt*) jika laptop mati mendadak atau aplikasi ditutup paksa.
- **Metadata File Save (`SaveFileRecord`):**
  - `schemaVersion`: versi skema save (untuk kompatibilitas migrasi di masa depan).
  - `sessionId`, `roomCode`, `createdAt`, `updatedAt`, `saveLabel`.
  - `hostMode`: `"HOST_AND_PLAY" | "DEDICATED_HOST"`.
  - `gameStatus`: `"IN_PROGRESS" | "PAUSED" | "FINISHED"`.
  - `seats`: daftar `PlayerSeat` (ketika di-load ulang, seluruh status koneksi direset menjadi `OFFLINE` menunggu reclaim).
  - `engineState`: snapshot penuh dari `packages/game-engine` (`stateVersion`, `turnIndex`, `phase`, `rulesState`).

#### B. Kapan Penyimpanan Terjadi
1. **Auto-Save:** Otomatis tersimpan setiap kali aksi gameplay berhasil mengubah `stateVersion` (berjalan *asynchronous* non-blocking dengan antrean penulisan berurutan agar urutan snapshot tidak terbalik).
2. **Manual Save / Pause:** Host dapat menekan **"Simpan & Jeda Permainan"** kapan saja; server menandai `gameStatus = "PAUSED"` dan memastikan file save ter-flush sebelum sesi ditutup.

#### C. Alur Resume Sesi
1. Di halaman awal Host (`http://localhost:3000`), tersedia menu **"Lanjutkan Sesi Tersimpan (Resume)"** yang membaca daftar file dari `./data/saves/`.
2. Host memilih sesi yang ingin dilanjutkan -> server memuat `SaveFileRecord` ke memori dengan status room `WAITING_FOR_RECLAIM`, membuat `roomCode` aktif (memakai kode lama atau baru, ditampilkan bersama QR).
3. Pemain bergabung dari HP/laptop masing-masing (atau host langsung masuk dari `localhost` bila mode `HOST_AND_PLAY`) dengan memasukkan **in-game name yang sama** sesuai daftar kursi yang tampil di layar lobi.
4. Begitu seluruh kursi yang ikut bermain kembali `ONLINE` (atau host menekan **"Lanjutkan Sekarang"** jika ingin melanjutkan dengan pemain yang ada), status kembali ke `IN_PROGRESS` tepat pada `stateVersion`, giliran, posisi, dan aset terakhir.

---

### 5. Katalog Event Protokol (`packages/shared-protocol`)

Semua pesan divalidasi dengan skema runtime (mis. `Zod`). Setiap pesan membawa `requestId` (opsional untuk ack) dan error terstandar `{ code, message }`.

#### A. Client -> Server (`ClientCommand`)

| Event / Command | Payload Ringkas | Siapa Boleh Mengirim | Keterangan |
|---|---|---|---|
| `ROOM_CREATE` | `{ hostMode, hostDisplayName?, roomSettings }` | Host (`localhost`) | Membuat room baru dan mengembalikan `roomCode` + URL LAN. |
| `ROOM_RESUME_SAVED` | `{ sessionId, hostMode, hostDisplayName? }` | Host (`localhost`) | Memuat file save ke room `WAITING_FOR_RECLAIM`. |
| `ROOM_JOIN` | `{ roomCode, displayName }` | Pemain baru (Lobby) | Bergabung saat room masih `LOBBY` (maks 6 pemain). |
| `ROOM_REJOIN_BY_TOKEN` | `{ roomCode, sessionToken }` | Klien reconnect | Pemulihan otomatis saat refresh / Wi-Fi putus sebentar. |
| `ROOM_REJOIN_BY_NAME` | `{ roomCode, displayName, confirmTakeover? }` | Pemain stuck / pindah device | Reclaim kursi berdasarkan `normalizedName` (wajib konfirmasi bila kursi masih `ONLINE`). |
| `ROOM_LEAVE_TEMP` | `{}` | Pemain aktif | Logout sadar ke status `LOGGED_OUT` tanpa menghapus data kursi. |
| `ROOM_SAVE_NOW` | `{ label? }` | Host | Menyimpan snapshot manual (+ opsional pause). |
| `ROOM_START_GAME` | `{}` | Host | Memulai permainan (validasi `3 <= players <= 6`). |
| `ROOM_KICK_SEAT` | `{ seatId }` | Host (di `LOBBY` saja) | Mengeluarkan pemain di lobby sebelum game dimulai. |
| `GAME_ACTION` | `{ expectedVersion, actionType, payload }` | Pemain yang sedang mendapat giliran | **Envelope gameplay** (validasi `expectedVersion === stateVersion` untuk cegah double-tap). |

#### B. Server -> Client (`ServerEvent`)

| Event | Payload Ringkas | Penerima | Keterangan |
|---|---|---|---|
| `ROOM_JOINED` | `{ roomCode, seatId, sessionToken, displayName, isHost }` | Pengirim join/rejoin | Klien menyimpan `sessionToken` ke `localStorage`. |
| `SESSION_REPLACED` | `{ reason, replacedAt }` | Socket lama | Memberi tahu tab lama bahwa kursi telah diambil alih di perangkat baru. |
| `STATE_SNAPSHOT` | `{ roomState, seats, engineState, stateVersion }` | Satu klien (rejoin) / Broadcast | Kondisi penuh terotorisasi untuk sinkronisasi sempurna tanpa desync. |
| `PLAYER_STATUS_CHANGED` | `{ seatId, displayName, connectionStatus }` | Broadcast ke room | Memperbarui indikator Online/Offline/Logged Out di seluruh layar. |
| `GAME_EVENTS_EMITTED` | `{ stateVersion, events[], nextState }` | Broadcast ke room | Hasil aksi yang sudah divalidasi `game-engine` untuk memicu animasi 3D & log. |
| `SAVE_STATUS` | `{ sessionId, savedAt, ok }` | Host | Konfirmasi bahwa auto-save / manual save berhasil ditulis ke disk. |
| `ERROR_EVENT` | `{ code, message, retryable }` | Pengirim | Penolakan command tidak sah (bukan giliran, versi basi, nama tidak ditemukan, room penuh). |

#### C. Placeholder Gameplay Commands (`[MENUNGGU WNID-002]`)
Daftar `actionType` di bawah ini **hanyalah slot kontrak arsitektur** sampai rulebook & gameboard fisik dianalisis di `WNID-002`:
- `PLACEHOLDER_START_TURN` / `PLACEHOLDER_ROLL_DICE` / `PLACEHOLDER_RESOLVE_CHOICE` / `PLACEHOLDER_END_TURN`
- Struktur akhir setiap command dan validasinya **baru boleh dikunci** setelah `WNID-002` dan `WNID-010` disetujui.

---

### 6. Arsitektur Renderer 3D Isometric & Kontrol Kamera (`WNID-DEC-002`)

1. **Proyeksi & Sudut:**
   - Menggunakan `THREE.OrthographicCamera` yang diposisikan pada sudut isometric klasik (mis. elevasi ~35.264° atau sudut isometric klasik yang nyaman dibaca, **terkunci sudut rotasinya** agar tidak bisa *free orbit* tanpa persetujuan PO).
2. **Kontrol Pan & Zoom (`CameraController`):**
   - **PC / Mouse:** Drag klik-kiri/tengah untuk **pan** di bidang XZ papan; Scroll wheel untuk **zoom in/out**; serta tombol UI `+`, `-`, dan `Reset View`.
   - **Mobile / Touch:** 1-jari drag untuk **pan** (dengan threshold jarak gerak minimal agar *tap* memilih petak/tombol tidak tertukar dengan drag); 2-jari **pinch-to-zoom**; serta tombol `+ / - / Reset View` untuk HP.
   - **Clamping / Batas Aman:**
     - `zoom` dibatasi dalam `[minZoom, maxZoom]` agar papan tetap terbaca dan tidak terlalu jauh/terlalu dekat.
     - `target.x` dan `target.z` dibatasi dalam *bounding box* area papan agar kamera tidak terseret keluar arena.
3. **Pemisahan Animasi dari Aturan:**
   - Ketika server mengirim `GAME_EVENTS_EMITTED`, renderer memutar animasi (mis. perpindahan pion, putaran dadu) secara lokal di client. State game di server sudah deterministik dan tervalidasi; animasi hanya mempresentasikan hasilnya.

---

### 7. Hal yang Perlu Konfirmasi Product Owner untuk Mengunci `WNID-011`

Sebelum nanti masuk ke `WNID-012` (Acceptance Criteria) & `WNID-013` (Design Approval), mohon tinjauan atas 3 detail perilaku sistem berikut:
1. **Konfirmasi Takeover Kursi (`in-game name` sama):** Apakah skema *"bila kursi target sedang `OFFLINE`/`LOGGED_OUT` langsung masuk; bila masih `ONLINE` tampilkan dialog konfirmasi ambil alih dan keluarkan perangkat lama"* sudah sesuai dengan ekspektasi?
2. **Aturan Resume Sesi (`WAITING_FOR_RECLAIM`):** Saat sesi hasil *save* dibuka ulang, apakah game **wajib menunggu seluruh pemain lama login kembali** (atau boleh dilanjutkan oleh host jika ada pemain yang berhalangan dengan opsi pause/kick setelah diskusi meja)?
3. **Pengaturan Game Saat Menunggu Reconnect:** Jika di tengah permainan ada 1 pemain HP-nya tiba-tiba putus saat bukan gilirannya, apakah game tetap boleh berjalan sampai tiba gilirannya (lalu menunggu pemain tersebut reconnect), atau langsung auto-pause?

## Konteks / Referensi

- `WNID_CONFIGURATION.md` (Bagian 2, 3, 4, 5, 7)
- `protocol/DECISION_LOG.md` (`WNID-DEC-001` s.d. `WNID-DEC-011`)
- `OUTPUT/FROM_AGY/20261209-113201_FROM_AGY_analisis-arsitektur-lan-komunikasi-perangkat.md`
- `OUTPUT/FROM_AGY/20261209-113202_FROM_AGY_rekomendasi-stack-web-3d-dan-android.md`
- `TASKS/WNID-011.md`

## Tindakan Berikutnya

- **Product Owner:** Meninjau blueprint `WNID-011` ini dan menjawab 3 pertanyaan detail di Bagian 7 (untuk memperjelas acceptance criteria `WNID-012`).
- **Agy:** Jika disetujui, memperbarui `WNID-011` dengan keputusan 3 poin tersebut dan mulai menyiapkan draf **WNID-012** (Acceptance Criteria MVP untuk bagian non-rules).
- **Codex:** Membaca blueprint ini sebagai referensi desain; **tetap menunggu** sampai `WNID-012` & `WNID-013` disetujui sebelum memulai implementasi `P2`.
