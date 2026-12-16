# GAME DESIGN DOCUMENT (GDD) — WNI SIMULATOR DIGITAL (WNID)

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-16 14:55:00 WIB (UTC+07:00)
- **Topik:** Game Design Document (`WNID-010`)
- **Subjek:** Desain lengkap pengalaman bermain, papan 3D isometric, kamera, UI/UX PC & mobile, alur multiplayer LAN, bot fallback, dan aturan permainan terkunci
- **Task ID:** WNID-010
- **Status:** NEEDS_DECISION

---

## 1. Ringkasan Eksekutif & Pilar Desain

**WNI Simulator Digital (WNID)** adalah adaptasi digital *WNI Simulator: Survival Edition* sebagai **3D classic board game** yang mempertahankan identitas, satir, papan segilima, dan aturan permainan aslinya, dimainkan bersama **3–6 pemain** melalui **Wi-Fi/LAN lokal** tanpa internet/cloud (`WNID-DEC-001` s.d. `WNID-DEC-027`).

### Pilar Produk
1. **Setia pada Permainan Fisik:** Seluruh 45 petak lintasan, 25 Surat Tanah, 22 Kartu Musibah, 40 lembar Kartu Takdir, zona `BEKASI`, dan logika likuidasi/bangkrut mengikuti `REF-001`–`REF-006` serta keputusan PO (`WNID-DEC-012`–`027`).
2. **Papan 3D Classic Isometric yang Nyaman Dibaca:** Menggunakan `Three.js` (`OrthographicCamera`) dengan kontrol **pan** dan **zoom in/out** (bukan *fixed camera*), tanpa rotasi bebas.
3. **Host Lokal Fleksibel Tanpa Biaya Server:** 1 laptop menjadi host server lokal (`Node.js + Socket.IO`) dengan mode **`HOST_AND_PLAY`** atau **`DEDICATED_HOST`**, mendukung **save-resume** dan kelanjutan permainan instan dengan penggantian **Bot** sementara untuk pemain yang *leave*.
4. **Satu Basis Aturan (`game-engine`), Dua Pengalaman Layar:** Logika aturan murni terpisah dari renderer 3D, UI, dan jaringan; antarmuka responsif untuk browser **PC** dan **mobile** (Android menjadi tahap lanjutan setelah MVP web).

---

## 2. Daftar Keputusan Kunci yang Menjadi Dasar GDD

GDD ini mengunci dan mengimplementasikan seluruh keputusan `WNID-DEC-001` s.d. `WNID-DEC-027` di `protocol/DECISION_LOG.md`, dengan poin terbaru:
- **Pemain & Identitas:** 3–6 pemain digital (6 pion), ejaan baku `SUMATRA` & `Makasar`, uang di-generate digital (`WNID-DEC-012`–`014`).
- **Ekonomi & Properti:** Modal awal `IDR 10.000.000`; gaji `START` `IDR 1.000.000`; bangun rumah hanya jika sudah punya Surat Tanah (`maks. 2 Rumah Subsidi` atau `1 Rumah OKB`); upgrade ke OKB menghilangkan 2 Rumah Subsidi (`WNID-DEC-015`, `017`, `024`).
- **Peta & Kartu:** 45 petak (`index 0–44`, `Index 10 = Pontianak`), `T-22 = 1x`, `T-24` pilih sendiri, input **umur** sebelum main (`M-18`/`M-20`), `T-06` & `T-07` di-hold + toggle opsi room, `T-08` pop-up input baterai (`WNID-DEC-016`, `018`, `019`, `021`).
- **Durasi & Kondisi Menang:** *Last Man Standing*, **Batas Lap**, atau **Voting Selesai (`> 50%`)**, dengan pemenang Total Aset = `Uang Tunai + 100% Harga Beli Surat Tanah + 100% Biaya Bangunan Aktif` *(kota berstatus OKB hanya menghitung biaya OKB karena 2 Subsidi hilang)* (`WNID-DEC-022`, `023`, `026`).
- **Sesi & Resume:** Takeover paksa kursi `ONLINE` di-hold; saat **resume**, game langsung dapat dilanjutkan, pemain wajib login kembali dengan **ID / IGN yang sama**, dan pemain yang *leave* atau belum kembali sementara dijalankan oleh **Bot** (`WNID-DEC-025`, `027`).

---

## 3. Alur Pengguna (*User Flow*) End-to-End

```text
[Buka URL Host (localhost / IP LAN / QR)]
   │
   ├──► [Host: Buat Room Baru] ──► Pilih Mode (HOST_AND_PLAY / DEDICATED_HOST)
   │                                 └─ Atur Opsi Room: Mode Akhir (Last Man / Batas Lap / Vote)
   │                                    & Toggle Kartu (T-06 / T-07: default OFF/Hold)
   │
   ├──► [Host: Resume Sesi Tersimpan] ──► Pilih Save File (./data/saves/)
   │                                       └─ Room langsung siap lanjut; kursi pemain yang leave /
   │                                          belum login dijalankan Bot sampai login dengan IGN sama
   │
   └──► [Player: Gabung Room (Kode Room / QR)]
           └─ Input In-Game Name (IGN) + Umur + Pilih Pion (1–6)
                 │
                 ▼
        [Lobby Menunggu (3–6 Pemain)] ──► Host tekan "Mulai Permainan"
                 │
                 ▼
        [Arena 3D Isometric: Siklus Giliran]
           ├─ Pre-Roll (Kartu Simpan / Opsi Keluar Lapas)
           ├─ Lempar Dadu (2d6 / 1d6 / 3d6) + Animasi
           ├─ Gerak Pion Searah Jarum Jam (atau Arus Balik)
           ├─ Cek START (Gaji IDR 1.000.000 + Modal Bangun/Upgrade Rumah)
           ├─ Resolusi Petak (Kota / Takdir / Musibah / Tol / Pajak / Pengadilan / Lapas / Pungli / Tilang)
           ├─ Cek Double Dice -> Tarik 1 Kartu TAKDIR
           └─ Cek Kondisi Berakhir (Last Man / Batas Lap / Voting >50%)
                 │
                 ▼
        [Layar Hasil Akhir & Peringkat Total Aset]
```

---

## 4. Desain Papan 3D Isometric & Kontrol Kamera

### 4.1 Tata Letak Papan Pentagon 3D Classic
- **Bentuk:** Papan segilima beraturan (pentagon) dengan 5 sudut dan 5 sisi wilayah pulau searah jarum jam:
  1. **Sisi Bawah (`SUMATRA` — Merah Bata `#C84B31`):** `0 START` -> `1 Aceh` -> `2 Medan` -> `3 Jalan TOL` -> `4 Lampung` -> `5 Padang` -> `6 Takdir` -> `7 Batam` -> `8 Tilang`.
  2. **Sisi Kiri-Bawah (`KALIMANTAN` — Oranye `#E07A38`):** `9 LAPAS` -> `10 Pontianak` -> `11 Takdir` -> `12 Palangkaraya` -> `13 Balikpapan` -> `14 Musibah` -> `15 Takdir` -> `16 Samarinda` -> `17 IKN`.
  3. **Sisi Kiri-Atas (`SULAWESI` — Hijau `#4E9F50`):** `18 PAJAK TAHUNAN` -> `19 Makasar` -> `20 Jalan TOL` -> `21 Musibah` -> `22 Takdir` -> `23 Manado` -> `24 Palu` -> `25 Gorontalo` -> `26 Kendari`.
  4. **Sisi Kanan-Atas (`PAPUA` — Biru `#2D7BB6`):** `27 PENGADILAN` -> `28 Sorong` -> `29 Jayapura` -> `30 Manokwari` -> `31 Timika` -> `32 Jalan TOL` -> `33 Merauke` -> `34 Takdir` -> `35 Musibah`.
  5. **Sisi Kanan-Bawah (`JAWA` — Ungu `#7E579B`):** `36 PARKIRAN PUNGLI` -> `37 Surabaya` -> `38 Jogja` -> `39 Musibah` -> `40 Bandung` -> `41 Solo` -> `42 Takdir` -> `43 Musibah` -> `44 Jakarta`.
- **Area Tengah Papan:**
  - **Zona Terisolir `BEKASI`:** Area lingkaran ungu di tengah-bawah untuk penanda pion terasing dan penanda visual rumah hanyut.
  - **2 Tumpukan Dek Kartu 3D:** Dek `MUSIBAH` (kiri, dekat Kalimantan) dan Dek `TAKDIR` (kanan, dekat Jawa) dengan indikator visual saat fase *Stopwatch* sudah tergabung (`pass_start_count >= 2`).
- **Objek 3D Dinamis di Atas Papan:**
  - **6 Pion Pemain:** Bentuk pion classic dengan 6 warna kontras yang dapat dibedakan jelas pada sudut isometric; ketika lebih dari 1 pion berada di petak yang sama, posisi pion disusun otomatis (*slot offset*) agar tidak saling menumpuk.
  - **Kepemilikan & Bangunan Kota:** Penanda warna pemilik pada tepi petak kota; model 3D **1 Rumah Subsidi**, **2 Rumah Subsidi**, atau **1 Rumah OKB** *(visual berbeda jelas: Rumah OKB berukuran lebih besar/mewah dan menggantikan 2 model Rumah Subsidi)*.
  - **Penanda TOL Permanen:** Overlay gerbang/badge `TOL` pada petak kota yang terkonversi oleh `T-23`, `T-24`, `T-29`, atau `M-15`.
  - **Dadu 3D:** Animasi 2 dadu `d6` (atau 1 / 3 dadu sesuai kondisi kartu) di area tengah papan.

### 4.2 Sistem Kamera Isometric Pan & Zoom (`WNID-DEC-002`)
- **Kamera:** `THREE.OrthographicCamera` pada sudut isometric classic (elevasi tetap ~`35.264°`, azimuth terkunci agar tulisan & orientasi papan selalu konsisten; tidak ada *free orbit*).
- **Kontrol PC:** Drag klik-kiri/tengah untuk **pan**; scroll wheel untuk **zoom in/out**; tombol HUD `+`, `-`, `Reset View`.
- **Kontrol Mobile:** 1-jari drag untuk **pan** (dengan threshold gerak minimum agar tidak bentrok dengan *tap* pilih petak/tombol); 2-jari **pinch-to-zoom**; tombol `+`, `-`, `Reset View`.
- **Batasan (*Clamping*):** `zoom` dibatasi `[minZoom, maxZoom]` dan titik fokus kamera dibatasi dalam *bounding box* papan agar papan tidak hilang dari layar.

---

## 5. Sistem Aturan & State Machine Gameplay (`game-engine`)

Seluruh aturan mengikuti [20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md) & [20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-145000_FROM_AGY_pembaruan-aturan-dan-status-wnid011.md), dengan rincian interaksi digital berikut:

### 5.1 Fase Dek & Kartu Khusus
- **Trigger Fase Lanjutan (`Stopwatch`):** Sistem melacak `pass_start_count` tiap pemain aktif. Begitu semua pemain yang masih aktif (tidak bangkrut) memiliki `pass_start_count >= 2`, tumpukan kartu berikon *stopwatch* (`M-14`–`M-22` dan `T-20`–`T-35`) digabung ke sisa dek aktif masing-masing dan dikocok ulang otomatis (disertai notifikasi UI ke seluruh pemain).
- **Toggle `T-06` & `T-07`:** Host dapat mengaktifkan/menonaktifkan kartu `T-06` dan `T-07` sebelum game dimulai (default: nonaktif/hold).
- **Pop-Up Khusus Kartu:**
  - **`T-08 BATERAI SEKARAT`:** Menampilkan dialog pilihan persentase baterai ke pemain penarik kartu (`>=50%`, `<50%`, `<30%`, `Tidak bawa HP`) sebelum mengeksekusi denda.
  - **`T-24 WARISAN DISITA`:** Menampilkan daftar Surat Tanah milik pemain penarik kartu untuk memilih 1 kota yang akan diubah permanen menjadi `JALAN TOL`.
  - **`T-01`–`T-05` (`HANYA SEKALI PAKAI`):** Maksimal 2 kartu disimpan di tangan pemain; tombol pakai hanya aktif pada jendela waktu yang sah (mis. `T-02 ORANG DALAM` saat menghadapi Kartu Musibah; `T-04 PEWARIS` sebelum lempar dadu; `T-05 MAIN DUKUN` tepat setelah lempar dadu).
  - **`T-34 TENDER PROYEK`:** Mini-game lempar `2d6` berurutan mulai dari pemain aktif hingga seluruh pemain melempar (seri lempar ulang antar pemain yang seri) untuk memperebutkan aset/uang di `BEKASI`.

### 5.2 Pembangunan Rumah & Perhitungan Total Aset
- **Syarat Bangun/Upgrade:** Hanya muncul di panel aksi saat melewati/berhenti di `START` setelah gaji `IDR 1.000.000` diberikan, dan hanya untuk Surat Tanah yang sudah dimiliki pemain.
- **State Bangunan per Kota:** `NONE` -> `SUBSIDI_1` -> `SUBSIDI_2` -> `RUMAH_OKB` (ketika upgrade ke `RUMAH_OKB`, `SUBSIDI_2` dihapus dan diganti 1 token `RUMAH_OKB`; tidak bisa menambah bangunan lagi).
- **Rumus Total Aset (Mode Batas Lap & Voting Selesai):**
  $$\text{Total Aset} = \text{Uang Tunai} + \sum \text{Harga Beli Surat Tanah} + \sum \text{Harga Bangunan Aktif}$$
  - `SUBSIDI_1`: `1 × biaya_subsidi` wilayah tersebut.
  - `SUBSIDI_2`: `2 × biaya_subsidi` wilayah tersebut.
  - `RUMAH_OKB`: `1 × biaya_okb` wilayah tersebut *(2 Rumah Subsidi sebelumnya hilang dan tidak dihitung dalam nilai bangunan, `WNID-DEC-026`)*.

### 5.3 Kondisi Akhir & Voting Selesai
1. **Last Man Standing:** Permainan berakhir otomatis jika tersisa 1 pemain yang tidak bangkrut.
2. **Batas Jumlah Lap:** Host menentukan target lap di lobby (mis. 5 / 10 / 15 lap). Ketika kondisi lap terpenuhi sesuai konfigurasi, game berakhir dan pemenang ditentukan oleh **Total Aset tertinggi** (jika seri, bandingkan uang tunai; jika masih seri, diumumkan seri bersama).
3. **Voting Menyelesaikan Permainan (`> 50%`):** Pemain aktif dapat mengusulkan voting selesai (dengan cooldown agar tidak di-spam). Jika suara setuju mencapai **`> 50%` dari pemain aktif (non-bangkrut)**, permainan berakhir segera dan pemenang ditentukan oleh **Total Aset tertinggi**.

---

## 6. Desain Multiplayer LAN, Bot Fallback, & Save–Resume

### 6.1 Mode Host (`WNID-DEC-009`)
- **`HOST_AND_PLAY`:** Host bermain langsung di laptop server (`localhost`) sebagai salah satu dari 3–6 kursi.
- **`DEDICATED_HOST`:** Laptop bertindak sebagai papan utama / konsol kontrol host (`HOST_OBSERVER`, tidak memakan kuota 3–6 pemain).

### 6.2 Bot Substitution & Resume (`WNID-DEC-025`, `WNID-DEC-027`)
- **Takeover Kursi Di-Hold:** Sistem tidak mengizinkan perangkat lain mengambil alih paksa kursi yang masih berstatus `ONLINE`.
- **Saat Pemain *Leave* / *Disconnect*:**
  - Permainan **tidak berhenti/macet**. Kursi pemain yang *leave* atau belum tersambung ditandai status `BOT_CONTROLLED` (dengan indikator jelas di HUD) dan gilirannya dijalankan oleh **Bot sederhana deterministik** di `host-server` (melempar dadu, membayar kewajiban otomatis, melakukan likuidasi termurah jika kas kurang, tidak membeli aset berisiko atau memilih aksi default aman agar permainan terus berjalan).
- **Saat Resume Sesi Tersimpan:**
  - Host memuat file save dari `./data/saves/` dan **dapat langsung melanjutkan permainan** tanpa wajib menunggu semua pemain lama online.
  - Kursi pemain yang belum masuk dijalankan sementara oleh Bot.
  - Pemain yang login kembali wajib memasukkan **ID / In-Game Name (IGN) yang sama** dengan IGN kursi di sesi tersebut; begitu cocok (dan kursi sedang tidak `ONLINE`), kendali kursi dikembalikan ke pemain manusia.

---

## 7. Desain UI/UX Responsif (PC & Mobile)

### 7.1 Tampilan PC / Laptop (Landscape)
- **Area Tengah (70–75% layar):** Kanvas 3D papan pentagon isometric + tombol kontrol kamera (`+`, `-`, `Reset`) di pojok kanan bawah.
- **Panel Kiri:** Daftar 3–6 pemain (avatar/warna pion, IGN, umur, saldo `IDR`, jumlah Surat Tanah, status `ONLINE`/`BOT`, status `LAPAS`/`BEKASI`, jumlah lap).
- **Panel Kanan:** Tab **Properti Saya**, **Kartu Simpan (`0/2`)**, dan **Log Aktivitas Permainan** + tombol **Ajukan Vote Selesai** & (untuk Host) **Simpan / Jeda**.
- **Action Bar Bawah Tengah:** Kontekstual sesuai fase giliran (`Lempar Dadu`, `Beli Tanah`, `Lewati`, `Bangun Rumah`, `Bayar Tebusan Lapas`, `Gunakan Kartu Simpan`).

### 7.2 Tampilan Mobile (Portrait & Landscape)
- **Prioritas Visual:** Kanvas 3D tetap menempati porsi atas-tengah layar (~55–65%) dengan bar ringkas informasi giliran aktif & saldo pemain sendiri di bagian atas.
- **Kontrol Aksi Utama:** Tombol aksi besar mudah dijangkau ibu jari (*thumb zone*) di bawah layar, muncul kontekstual saat giliran pemain aktif (saat bukan gilirannya, tampil status ringkas siapa yang sedang bermain).
- **Bottom Sheet / Drawer:** Panel geser untuk melihat daftar seluruh pemain, portofolio Surat Tanah (termasuk status sewa & upgrade), kartu simpan, serta tombol **Vote Selesai**.
- **Dialog / Pop-up:** Modal terpusat yang jelas untuk tarik Kartu Takdir/Musibah (termasuk animasi/tombol lempar `1d6` Musibah & Pengadilan), input baterai `T-08`, pilihan kota `T-24` & teleport `Jalan TOL`, serta panel likuidasi paksa saat kas kurang.

---

## 8. Kesiapan Aset & Pekerjaan Tahap Berikutnya (`WNID-012` & `P2`)

1. **Aset Data & Aturan (`SIAP`):** Seluruh data 45 petak, 25 Surat Tanah, 22 Musibah, dan 40 lembar Takdir telah disetujui (`REF-001`–`REF-006`).
2. **Aset Visual 3D/2D (`Perlu Generasi / Pembuatan Orisinal di P2`):** Karena folder `DICE/`, `PAWN_AND_TOKENS/`, `BOARD_DESIGN/`, dan `UI_UX/` belum memiliki foto fisik, aset visual 3D (6 pion, token Rumah Subsidi & Rumah OKB, dadu, tekstur classic papan pentagon, serta template kartu) akan dibuat secara prosedural/orisinal di fase prototype (`WNID-021`) dengan mengacu pada deskripsi resmi pada `REF-001`–`REF-006` dan persetujuan desain (`WNID-013`).
3. **Langkah Berikutnya (`WNID-012` & `WNID-013`):**
   - Menyusun **Acceptance Criteria MVP (`WNID-012`)** yang terukur (menggabungkan blueprint teknis `WNID-011`, aturan `WNID-002`, dan desain GDD `WNID-010`).
   - Review dan persetujuan desain final oleh Product Owner (`WNID-013`) sebelum Codex memulai setup skeleton & implementasi `P2`.
