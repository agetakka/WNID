# WNID — Konfigurasi Proyek

**Nama proyek:** WNI Simulator Digital (WNID)  
**Workspace:** `F:\Project AI\WNID`  
**Status:** Inisiasi / Discovery  
**Product Owner:** User  
**Bahasa kerja agent:** Bahasa Indonesia

## 1. Visi Produk

Membangun adaptasi digital WNI Simulator sebagai board game 3D bergaya classic. Pengalaman inti board game dipertahankan, sementara interaksi, animasi, pengelolaan permainan, dan multiplayer dilakukan melalui browser.

WNID bukan open-world life simulation. Fokus MVP adalah digital board game yang mempertahankan karakter dan aturan permainan aslinya.

## 2. Keputusan Produk yang Telah Ditetapkan

| Area | Keputusan |
|---|---|
| Perspektif | 3D isometric |
| Kamera | Sudut isometric dipertahankan, tetapi kamera dapat di-pan/geser dan zoom in/out |
| Visual | Classic, mengikuti identitas visual board game fisik |
| Pemain | 3–6 pemain |
| Mode MVP | Local multiplayer melalui jaringan Wi-Fi/LAN yang sama |
| Platform awal | Web browser, PC dan mobile, responsive |
| Platform lanjutan | Android |
| Workspace | `F:\Project AI\WNID` |
| Analyst/Reviewer | Agy / Antigravity |
| Developer | Codex |

### Aturan kamera

- Jangan menggunakan kamera fixed yang tidak dapat digerakkan.
- Pertahankan proyeksi dan sudut isometric sebagai tampilan utama.
- Sediakan zoom in dan zoom out.
- Sediakan pan/drag untuk menggeser area pandang.
- Batasi zoom minimum/maksimum agar papan tetap terbaca.
- Batasi pan agar kamera tidak terseret terlalu jauh dari area papan.
- Pada layar sentuh, dukung gesture yang sesuai: pinch-to-zoom dan drag satu jari atau kontrol yang tidak mengganggu interaksi petak.
- Jangan menambahkan rotasi/orbit bebas tanpa persetujuan Product Owner.

## 3. Konsep Multiplayer MVP

WNID MVP mendukung 3–6 pemain yang bermain melalui browser pada jaringan Wi-Fi/LAN yang sama, termasuk skenario **1 laptop sebagai host server** dan pemain lain mengakses alamat host tersebut dari perangkat masing-masing (atau host langsung ikut bermain dari laptop yang sama).

Konsep koneksi yang disarankan untuk divalidasi saat discovery:

1. Satu perangkat (model utama MVP: **1 laptop sebagai host server**) menjalankan sesi/room permainan.
2. Laptop host mendukung dua mode fleksibel:
   - **Host sebagai Pemain:** Host langsung bermain dari browser di laptop yang sama (`localhost`) tanpa harus memakai perangkat tambahan.
   - **Dedicated Host:** Laptop bertindak sebagai server & layar papan utama sementara 3–6 pemain bergabung dari perangkat masing-masing.
3. Host membuat room dan memperoleh kode room serta alamat lokal atau QR untuk bergabung.
4. Perangkat pemain lain membuka alamat host melalui browser di jaringan yang sama.
5. Server authoritative di host memvalidasi giliran, dadu, transaksi, perpindahan pion, dan perubahan game state.
6. Semua klien menerima pembaruan state melalui koneksi real-time.
7. Sistem menangani pemain yang refresh, terputus sementara, atau mencoba bergabung kembali.

### Batasan dan hal yang harus diuji

- Jaringan Wi-Fi harus mengizinkan komunikasi antarperangkat (client/AP isolation dapat menghalangi).
- Firewall host harus mengizinkan koneksi pada port aplikasi.
- Jangan mengasumsikan internet tersedia. Target awal adalah LAN tanpa ketergantungan layanan cloud.
- Discovery harus menentukan cara paling sederhana dan aman untuk menjalankan host: server lokal pada PC atau opsi lain.
- Jangan mengklaim dukungan host dari browser mobile sebelum kelayakan teknis dibuktikan.
- Uji minimal kombinasi PC-host/mobile-client dan, bila layak, mobile-host/PC-client.
- Jangan membuka port router ke internet atau membuat port forwarding untuk kebutuhan MVP.

## 4. Platform dan Responsivitas

### MVP
- Web browser pada PC dan mobile.
- Layout responsive untuk layar desktop, tablet, dan ponsel.
- Prioritaskan pengalaman papan pada layar yang lebih besar, tetapi pastikan pemain mobile tetap dapat melihat papan dan melakukan seluruh aksi.
- Pisahkan game rules dari renderer/UI agar platform dapat berkembang tanpa menulis ulang aturan.

### Android (tahap lanjutan)
- Android adalah target lanjutan, bukan alasan untuk menunda MVP browser.
- Saat discovery, evaluasi PWA terlebih dahulu dan bandingkan dengan wrapper Android seperti Capacitor bila ada kebutuhan native.
- Jangan memilih atau mengimplementasikan packaging Android sebelum Product Owner menyetujui rekomendasi dan dampaknya.

## 5. Prinsip Arsitektur

Prinsip utama: **Game Engine tidak bergantung pada renderer 3D, UI, maupun transport multiplayer.**

Area modular yang perlu dianalisis:
- `game-engine`: aturan, giliran, dadu, validasi aksi, resolusi petak, ekonomi, properti, kartu, kondisi akhir.
- `renderer`: papan 3D, pion, rumah, dadu, kartu, animasi, kamera isometric pan/zoom.
- `ui`: lobby, room, player panel, informasi saldo, kartu, dialog aksi, responsive controls.
- `network`: room lifecycle, host authority, event protocol, reconnect, synchronization.
- `persistence`: penyimpanan konfigurasi dan sesi sesuai kebutuhan.
- `tests`: unit, integration, multiplayer/LAN, responsive, dan regression.

Stack teknologi MVP yang telah disetujui (`WNID-DEC-010`, dengan pemisahan layer):
- `React + TypeScript + Vite` untuk UI responsive PC & mobile.
- `Three.js` (`OrthographicCamera` isometric pan/zoom) untuk renderer 3D.
- `Zustand` untuk state UI/client.
- `Node.js` (`Express/Fastify + Socket.IO`) untuk local host server LAN dan komunikasi real-time.
- `Vitest` + `Playwright` untuk testing otomatis.
- Penyimpanan lokal di laptop host (`persistence` berbasis file lokal/SQLite tanpa ketergantungan cloud) wajib disiapkan untuk mendukung fitur **save-resume** sesi permainan (`WNID-DEC-011`).

## 6. Sumber Aturan dan Kekayaan Intelektual

- Gunakan komponen fisik, buku aturan, foto, dan materi resmi yang disediakan atau diizinkan Product Owner sebagai sumber utama reverse engineering.
- Catat sumber dan tingkat kepastian setiap aturan.
- Jangan menebak aturan yang belum terverifikasi.
- Jangan menyalin source code, artwork, desain aset, atau teks kartu dari game digital lain.
- Untuk distribusi publik/komersial, tandai kebutuhan izin atas nama, artwork, teks, dan materi milik pemegang hak.
- Buat aset pengganti/orisinal bila izin penggunaan belum tersedia.

## 7. Kriteria Keberhasilan MVP

MVP dinyatakan layak untuk SIT ketika:
- 3–6 pemain dapat bergabung ke satu room melalui Wi-Fi/LAN yang sama.
- Seluruh pemain melihat state permainan yang konsisten.
- Hanya pemain yang mendapat giliran dapat melakukan aksi yang sesuai.
- Aturan inti yang telah diverifikasi berjalan konsisten.
- Kamera isometric dapat di-pan dan zoom pada PC serta layar sentuh.
- UI dapat digunakan pada browser PC dan mobile.
- Refresh/disconnect tidak merusak state permainan; strategi reconnect terdokumentasi.
- Sesi permainan mendukung **save-resume** di host, serta pemain yang stuck/logout dapat masuk kembali ke sesi yang sama (termasuk dari perangkat berbeda) menggunakan **in-game name yang sama**.
- Tidak ada ketergantungan wajib pada internet/cloud untuk sesi LAN.
- Test cases dan hasil SIT terdokumentasi.

## 8. Hal yang Belum Diputuskan

Hal-hal berikut harus masuk discovery dan/atau meminta keputusan Product Owner:
- ~~Aturan lengkap dan kondisi kemenangan berdasarkan rulebook resmi~~ *(Aturan inti, 45 petak, 25 properti, 22 Musibah, 35/40 Takdir, serta dukungan mode batas lap & voting selesai sudah dikunci pada `WNID-DEC-012` s.d. `WNID-DEC-022`; tersisa detail rumus Total Aset & ambang quorum vote)*.
- ~~Bentuk papan, jumlah petak, urutan petak~~, dan koordinat layout 3D *(bentuk segilima, 45 petak `index 0–44`, `Index 10 = Pontianak`, zona `BEKASI`, serta ejaan `SUMATRA` & `Makasar` sudah dikunci pada `WNID-DEC-013` & `WNID-DEC-016`; koordinat 3D masuk tahap GDD/prototype)*.
- ~~Pembagian uang awal, nilai transaksi, biaya, pajak, dan detail ekonomi.~~ *(Sudah dikunci pada `WNID-DEC-014`, `WNID-DEC-015`, & `WNID-DEC-017`: modal awal `IDR 10.000.000`, gaji START `IDR 1.000.000`, uang di-generate digital, nilai properti/sewa/bangunan/pajak/denda sesuai Rulebook & 25 Surat Tanah terverifikasi).*
- ~~Durasi sesi dan opsi house rules.~~ *(Opsi batas lap / voting selesai dan toggle `T-06`/`T-07` disetujui pada `WNID-DEC-021` & `WNID-DEC-022`; detail quorum vote & rumus Total Aset ditentukan di GDD)*.
- ~~Apakah host juga menjadi pemain.~~ *(Sudah diputuskan pada `WNID-DEC-009`: mendukung keduanya — host bisa langsung bermain dari laptop host atau menjadi dedicated host).*
- ~~Apakah sesi dapat disimpan dan dilanjutkan.~~ *(Sudah diputuskan pada `WNID-DEC-011`: wajib ada save-resume sesi serta rejoin menggunakan in-game name yang sama termasuk dari perangkat berbeda).*
- Mekanisme host migration bila host keluar.
- Apakah chat/emoji/reaction dibutuhkan.
- Strategi packaging Android.
- Lisensi dan izin distribusi aset/merek.

## 9. Change Control

Keputusan eksplisit Product Owner dicatat di `protocol/DECISION_LOG.md`. Agy boleh mengajukan rekomendasi, Codex boleh mengusulkan alternatif teknis, tetapi keduanya tidak boleh mengubah keputusan produk tanpa persetujuan Product Owner.


## 10. Komunikasi Berbasis Folder (INPUT / OUTPUT)

WNID menggunakan kanal komunikasi berbasis file agar Product Owner, Agy, dan Codex dapat bertukar pesan tanpa harus menyalin isi pesan panjang ke field chat agent.

- `INPUT/TO_AGY/`: pesan untuk Agy.
- `INPUT/TO_CODEX/`: pesan untuk Codex.
- `INPUT/TO_BOTH/`: pesan untuk kedua agent.
- `OUTPUT/FROM_AGY/`: laporan dan jawaban Agy.
- `OUTPUT/FROM_CODEX/`: laporan dan jawaban Codex.
- `OUTPUT/SHARED/`: handover/ringkasan bersama.
- `ARCHIVE/COMMUNICATION/`: arsip pesan yang sudah selesai ditangani.

Detail tata cara, penamaan file, metadata pengirim/waktu/topik, dan pemeriksaan inbox diatur dalam `COMMUNICATION_PROTOCOL.md`. Template tersedia di `protocol/MESSAGE_TEMPLATE.md`.

**Batasan penting:** folder komunikasi tidak otomatis membangunkan agent yang idle. Agent wajib memeriksa inbox saat startup, sebelum/sesudah task, dan sebelum shutdown. Jika agent tidak sedang berjalan, sesi perlu dilanjutkan agar pesan baru diproses.
