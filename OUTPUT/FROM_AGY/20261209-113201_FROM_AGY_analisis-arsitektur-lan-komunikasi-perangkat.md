# ANALISIS ARSITEKTUR LAN & KOMUNIKASI ANTARPERANGKAT — WNID

- **Pengirim:** Agy
- **Penerima:** Product Owner (cc: Codex)
- **Waktu:** 2026-12-09 11:32:01 WIB (UTC+07:00)
- **Topik:** Analisis Kebutuhan Multiplayer LAN 3–6 Pemain
- **Subjek:** Cara komunikasi antarperangkat, model 1 laptop host server, dan konfigurasi jaringan
- **Task ID:** WNID-004
- **Status:** NEEDS_DECISION

## Isi Pesan

Dokumen ini menganalisis opsi arsitektur jaringan lokal (Wi-Fi/LAN) untuk **3–6 pemain** sesuai keputusan `WNID-DEC-003`, `WNID-DEC-008`, dan `WNID-DEC-009` (termasuk kemampuan **1 laptop sebagai host server**, di mana host dapat langsung ikut bermain dari laptop tersebut atau bertindak sebagai dedicated host).

---

### 1. Mengapa Arsitektur Client–Server Lokal (1 Laptop Host) Paling Tepat

| Aspek | Opsi A: Laptop Host Server (HTTP + WebSocket) *(Direkomendasikan)* | Opsi B: Peer-to-Peer WebRTC (Browser-to-Browser) |
|---|---|---|
| **Ketergantungan Internet** | **0%** — bekerja murni di Wi-Fi/LAN lokal | Sering butuh STUN/signaling server (atau manual copy-paste SDP yang merepotkan di mobile) |
| **Kompatibilitas Browser Mobile** | Tinggi — HP cukup buka URL/QR lewat browser biasa (Chrome/Safari) | Rentan putus saat HP sleep/pindah tab atau dibatasi iOS/Android |
| **Otoritas State (Anti-Cheat/Desync)** | Terpusat di laptop host (single source of truth) | Rumit menentukan host authority jika host di browser mobile |
| **Host Ikut Bermain vs Dedicated** | Mendukung keduanya secara alami (`localhost` untuk host, IP LAN untuk pemain lain) | Membutuhkan tab browser yang tetap aktif terus sebagai "pseudo-server" |
| **Pengiriman Aset 3D & UI** | Laptop host sekaligus menyajikan web app (`HTTP`) dan kanal real-time (`WebSocket`) | Tetap perlu web server terpisah untuk membagikan halaman web ke perangkat lain |

**Kesimpulan Analisis:** Untuk MVP, **Opsi A (1 Laptop menjalankan Server Lokal HTTP + WebSocket)** adalah arsitektur yang paling stabil, tanpa internet, dan mudah digunakan oleh pemain HP/tablet maupun PC lain.

---

### 2. Bagaimana Cara Komunikasi Antarperangkat di LAN?

Secara sederhana, laptop host menjadi **"pusat permainan"** di jaringan Wi-Fi yang sama:

```text
                  [ Router Wi-Fi / Hotspot LAN ]
                   (Jaringan Lokal Tanpa Internet)
          /              |              |              \
  [Laptop Host]     [HP Pemain 2]  [HP Pemain 3]  [Laptop Pemain 4]
  - Jalankan Server - Scan QR /     - Scan QR /    - Buka URL LAN
    (HTTP + WS)       Buka URL LAN    Buka URL LAN
  - Bisa buka
    localhost:PORT
    untuk ikut main!
```

Alur komunikasi teknisnya terdiri dari **2 jalur pada port yang sama** (misal port `3000` atau `8080`):

1. **Jalur HTTP (Ambil Aplikasi & Aset):**
   - Server di laptop mendengarkan pada `0.0.0.0:<PORT>` (bukan hanya `127.0.0.1`), sehingga dapat diakses perangkat lain di Wi-Fi yang sama.
   - Server mendeteksi IP LAN aktif laptop (mis. `192.168.1.15`), lalu membuat **URL Join** (`http://192.168.1.15:3000/?room=ABCD`) dan menampilkannya sebagai **QR Code** + **Kode Room**.
   - Jika host **ingin langsung ikut bermain dari laptop yang sama**, host cukup membuka `http://localhost:3000` (atau UI host otomatis menyediakan tombol *"Gabung sebagai Pemain di Perangkat Ini"*).
   - Pemain lain di HP/laptop lain memindai QR Code (atau mengetik URL tersebut) untuk mengunduh halaman web game langsung dari laptop host tanpa internet.

2. **Jalur WebSocket / Socket.IO (Sinkronisasi Real-Time & Aksi):**
   - Setelah halaman web terbuka, browser klien membuka koneksi **WebSocket** persisten ke laptop host (`ws://192.168.1.15:3000`, atau `ws://localhost:3000` untuk player di laptop host).
   - **Prinsip Host-Authoritative:**
     - Klien **hanya mengirim niat aksi (`ClientCommand`)**, misalnya: `ROLL_DICE`, `BUY_PROPERTY`, `END_TURN`, `CHOOSE_CARD_OPTION`.
     - Klien **tidak pernah** menghitung hasil dadu atau mengubah saldo sendiri.
     - Server di laptop host meneruskan command ke `game-engine` (pure TypeScript), memvalidasi apakah benar giliran pemain tersebut dan aksinya sah, lalu memperbarui `GameState`.
     - Server menyiarkan (`broadcast`) **`StateSnapshot` / `GameEvent`** terbaru ke seluruh klien (dan ke tampilan papan di laptop host) sehingga semua layar selalu seragam.

---

### 3. Perbandingan Protokol Real-Time: Native `ws` vs `Socket.IO`

| Kriteria | Native WebSocket (`ws`) | Socket.IO *(Direkomendasikan untuk LAN MVP)* |
|---|---|---|
| **Auto-Reconnect** | Harus dibuat manual | **Bawaan (otomatis)** saat Wi-Fi goyang / HP sleep sebentar |
| **Room Management** | Harus dikelola manual | **Bawaan** (`socket.join(roomCode)`) |
| **Fallback Jaringan** | Hanya WebSocket | WebSocket utama + fallback HTTP long-polling bila ada proxy/firewall ketat |
| **Ukuran & Kompleksitas** | Sangat ringan, kontrol penuh | Sedikit lebih besar (~40 KB client), tetapi mempercepat stabilitas LAN & reconnect |

*Catatan:* Dengan payload JSON tervalidasi (mis. menggunakan skema Zod/TypeScript), `game-engine` tetap 100% terpisah dari `Socket.IO` melalui adapter tipis di layer `network`.

---

### 4. Konfigurasi Mode Host, Reconnect, dan Keamanan LAN

#### A. Mode Host Fleksibel (`WNID-DEC-009`)
Saat memulai sesi di laptop host, UI cukup menyediakan pilihan sederhana:
- **Mode 1 — Host Ikut Bermain (`Host + Player`):** Laptop host menjalankan server di latar belakang/terminal atau launcher, lalu browser di laptop host langsung masuk ke lobi sebagai Pemain 1 (atau mengambil kursi). Pemain 2–6 bergabung lewat QR/URL.
- **Mode 2 — Dedicated Host (`Board Monitor / Spectator Host`):** Laptop host menampilkan papan 3D utama di layar besar (mis. untuk TV/proyektor/meja bersama), sementara seluruh 3–6 pemain bergabung dari HP/perangkat masing-masing.
- **Konfigurasi jumlah pemain:** Minimal 3, maksimal 6 pemain aktif; observer/layar penonton opsional tidak dihitung ke kuota 6 pemain.

#### B. Penanganan Refresh & Putus Koneksi (`Reconnect`)
Di mobile browser, pemain sering tidak sengaja me-refresh halaman atau layar HP mati sebentar. Strategi yang disarankan:
1. Saat pertama kali bergabung ke room, server menerbitkan **`playerToken`** unik (disimpan di `sessionStorage`/`localStorage` browser pemain) yang terikat ke `seatId` dan nama pemain.
2. Jika browser terputus lalu terhubung ulang (`reconnect` atau refresh tab), klien otomatis mengirim `REJOIN_ROOM` dengan `roomCode` + `playerToken`.
3. Server memulihkan kursi pemain tersebut dan mengirim **`FullStateSnapshot`** terbaru tanpa merusak giliran atau transaksi yang sedang berjalan.
4. Status pemain lain tetap menampilkan indikator **Online / Reconnecting** agar pemain di meja tahu jika ada teman yang HP-nya terputus sementara.

#### C. Keamanan Dasar di LAN (Tanpa Over-Engineering)
- **Tidak membuka port router (Port Forwarding):** Sesuai `WNID_CONFIGURATION.md`, aplikasi hanya bekerja di subnet LAN lokal.
- **Room Code + Session Token:** Koneksi ke aksi permainan divalidasi dengan `roomCode` dan `playerToken` milik kursi aktif (mencegah pemain A mengirim command atas nama pemain B).
- **HTTP biasa vs HTTPS di LAN:** Untuk MVP LAN lokal, `http://192.168.x.x:PORT` jauh lebih mudah karena **tidak memerlukan sertifikat SSL self-signed** yang memicu peringatan keamanan di HP pemain. Catatan: kamera untuk scan QR di browser mobile memang butuh HTTPS, sehingga pemain cukup **memindai QR lewat aplikasi Kamera bawaan HP** (iOS/Android otomatis membaca QR lalu membuka tautan `http://` di browser), atau mengetik alamat singkatnya.

---

### 5. Konfigurasi Jaringan & Potensi Kendala Lapangan (Wajib Diuji saat SIT)

1. **Windows Firewall di Laptop Host:**
   - Saat server Node.js pertama kali berjalan dan membuka koneksi LAN, Windows Firewall akan memunculkan popup *"Allow access on Private networks"*.
   - **Solusi konfigurasi:** Profil Wi-Fi di laptop host harus diset ke **Private Network** (bukan Public), dan port aplikasi (mis. `3000`) diizinkan pada rule firewall lokal. Dokumentasikan panduan 1 halaman untuk pengguna/host.
2. **Client / AP Isolation pada Router Wi-Fi:**
   - Wi-Fi kantor/kafe/kampus sering mengaktifkan *AP/Client Isolation* yang memblokir HP berbicara ke laptop di Wi-Fi yang sama.
   - **Mitigasi:** Gunakan Wi-Fi rumah pribadi atau **Mobile Hotspot** (tethering dari salah satu HP, lalu laptop host dan HP pemain lain terhubung ke hotspot tersebut — tetap **tanpa butuh kuota internet** setelah halaman terbuka/berjalan di LAN lokal, walau perlu diuji per perangkat).
3. **Multi-Adapter Network di Laptop Host:**
   - Laptop sering punya banyak IP virtual (VPN, Docker, WSL, VirtualBox).
   - **Solusi:** Server harus memfilter interface jaringan dan memprioritaskan IP Wi-Fi/Ethernet fisik aktif (`192.168.x.x` / `10.x.x.x`), serta menyediakan dropdown pemilih IP bila ada lebih dari satu adapter aktif.
4. **Power Saving / Sleep pada Laptop Host:**
   - Jika laptop host masuk mode *Sleep*, seluruh room terputus. Dokumentasikan agar laptop host mematikan *Auto-Sleep* saat sesi bermain berlangsung.

---

### 6. Pertanyaan / Keputusan yang Dibutuhkan dari Product Owner

1. **Teknologi transport real-time:** Apakah menyetujui kandidat **`Socket.IO`** di atas server lokal **Node.js** sebagai mekanisme komunikasi utama?
2. **Jika Laptop Host keluar/tutup mendadak (Host Departure):** Untuk MVP, apakah cukup menyatakan sesi berakhir / perlu di-host ulang (atau nanti disimpan snapshot lokal di laptop host untuk *resume*), alih-alih membangun *host migration* antarperangkat yang kompleks?
3. **Dukungan `localhost` + QR saat awal sesi:** Apakah alur di mana host menjalankan aplikasi di laptop lalu langsung membuka browser di laptop itu (untuk membuat room, melihat QR, dan opsional ikut bermain) sudah sesuai dengan pengalaman yang diharapkan?

## Konteks / Referensi

- `WNID_CONFIGURATION.md` (Bagian 3, 5, 7, 8)
- `protocol/DECISION_LOG.md` (`WNID-DEC-003`, `WNID-DEC-008`, `WNID-DEC-009`)
- `protocol/WORK_QUEUE.md` (`WNID-004`)

## Tindakan Berikutnya

- **Product Owner:** Meninjau rekomendasi di atas dan memberikan keputusan atas 3 poin pertanyaan (khususnya `Socket.IO` dan strategi *host departure/save-resume*).
- **Agy:** Setelah disetujui, menuangkan spesifikasi event jaringan lengkap (`ClientCommand` & `ServerEvent` schema) ke dalam task `WNID-011`.
