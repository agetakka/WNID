# EVALUASI STACK WEB 3D RESPONSIVE & ANDROID PATH — WNID

- **Pengirim:** Agy
- **Penerima:** Product Owner (cc: Codex)
- **Waktu:** 2026-12-09 11:32:02 WIB (UTC+07:00)
- **Topik:** Rekomendasi Tech Stack Web 3D & Jalur Android
- **Subjek:** Evaluasi stack kandidat (React, TypeScript, Three.js, Zustand, Node.js) dan perbandingan PWA vs Capacitor
- **Task ID:** WNID-005
- **Status:** NEEDS_DECISION

## Isi Pesan

Dokumen ini mengevaluasi stack kandidat dari `WNID_CONFIGURATION.md` Bagian 5 dan jalur packaging Android lanjutan berdasarkan kriteria: kemampuan LAN tanpa internet, kemudahan menjalankan host di laptop, performa 3D di browser PC & mobile, responsivitas UI, serta pemisahan `game-engine`.

---

### 1. Evaluasi Stack Aplikasi MVP (Web Browser PC & Mobile + Laptop Host)

#### A. Struktur Monorepo / Modular yang Disarankan
Agar prinsip utama **`Game Engine tidak bergantung pada renderer 3D, UI, maupun transport multiplayer`** terjaga ketat:
- `packages/game-engine` — Pure TypeScript (tanpa DOM, tanpa Three.js, tanpa Socket.IO). Dapat diuji cepat dengan unit test (`Vitest`).
- `packages/shared-protocol` — Kontrak tipe pesan `ClientCommand`, `ServerEvent`, `GameStateSnapshot`, serta validator schema (mis. `Zod`).
- `apps/client` — Web app responsive (`React + TypeScript + Three.js + Zustand`) untuk PC dan mobile.
- `apps/host-server` — Server lokal `Node.js` (`Fastify/Express + Socket.IO`) yang menyajikan bundle statis `apps/client` melalui HTTP LAN + menjalankan room state authoritative via WebSocket.

#### B. Evaluasi per Layer Teknologi

| Layer | Kandidat Utama | Alternatif | Analisis & Rekomendasi |
|---|---|---|---|
| **Bahasa** | **TypeScript** | JavaScript | **Direkomendasikan:** Tipe data ketat meminimalkan bug aturan ekonomi/giliran dan menjaga kontrak event client–server tetap konsisten. |
| **Build & Tooling** | **Vite** | Next.js / Webpack | **Direkomendasikan (Vite):** Build cepat, menghasilkan static bundle murni yang mudah disajikan server Node.js lokal tanpa internet; Next.js tidak cocok karena menambah kompleksitas SSR yang tidak dibutuhkan di LAN. |
| **UI Framework** | **React** | Vue / Svelte | **Direkomendasikan (React):** Ekosistem UI responsive & aksesibilitas kuat, sesuai kandidat awal. |
| **State Management Client** | **Zustand** | Redux Toolkit / Context API | **Direkomendasikan (Zustand):** Ringan, boilerplate minimal, dan mudah dibaca di luar komponen React (berguna untuk sinkronisasi animasi 3D Three.js tanpa re-render React berlebih). |
| **3D Renderer** | **Three.js** *(vanilla module / React bridge)* atau **React Three Fiber (R3F)** | Babylon.js | **Rekomendasi: Three.js (vanilla engine wrapper yang dikontrol React/Zustand, atau R3F bila tim nyaman).** *Catatan penting:* Wrapper Three.js terpisah membuat loop animasi, camera isometric pan/zoom, raycasting petak, dan optimasi FPS mobile lebih mudah dikontrol tanpa terjebak re-render React saat animasi dadu/pion berjalan. |
| **Kamera Isometric & Kontrol** | **Three.js `OrthographicCamera`** + custom pan/zoom controller (`PointerEvents` / `OrbitControls` terkunci rotasi) | `PerspectiveCamera` FOV sempit | **Direkomendasikan (`OrthographicCamera`):** Menjaga sudut isometric konsisten (`WNID-DEC-002`), mendukung pan + zoom dengan batas min/max, mendukung mouse drag/wheel + touch drag/pinch-to-zoom, dan mencegah rotasi bebas tanpa persetujuan PO. |
| **Host Server** | **Node.js + Express/Fastify + Socket.IO** | Python (FastAPI) / Go | **Direkomendasikan (Node.js):** Satu bahasa (TypeScript) antara `game-engine` di server dan UI/types di client — aturan game dapat diimpor langsung oleh server tanpa duplikasi kode! |
| **Testing** | **Vitest** (unit/integration) + **Playwright** (E2E browser/mobile viewport) | Jest | **Direkomendasikan (Vitest):** Sangat cepat untuk test `game-engine` dan terintegrasi langsung dengan Vite/TypeScript. |

---

### 2. Pertimbangan Performa & Responsivitas Browser Mobile

Karena pemain di LAN banyak yang memakai HP dengan layar lebih kecil dan GPU terbatas:
1. **Viewport & Layout Responsive:**
   - **Desktop/Laptop:** Canvas 3D isometric mendominasi layar (~75–80% area), panel pemain & log transaksi berada di sisi layar.
   - **Mobile (Portrait & Landscape):** Canvas 3D tetap terlihat sebagai area utama, sementara panel saldo/pemain dibuat ringkas/collapsible (*bottom sheet / drawer*) dan tombol aksi giliran (Lempar Dadu, Beli, Akhiri Giliran) mudah dijangkau ibu jari.
2. **Optimasi 3D Classic:**
   - Batasi *device pixel ratio* (`Math.min(window.devicePixelRatio, 2)`) agar HP beresolusi tinggi tidak panas atau lag.
   - Gunakan instancing/shared geometry untuk objek berulang (rumah, properti, petak) dan pencahayaan sederhana (1 directional light + ambient/hemisphere light) sesuai gaya visual classic.
3. **Zero External CDN:**
   - Semua font, ikon, aset 3D, dan skrip **wajib dibundel lokal** di dalam aplikasi (`apps/client`) agar tetap tampil sempurna tanpa akses internet.

---

### 3. Evaluasi Jalur Android (Tahap Lanjutan — `WNID-DEC-005`)

Sesuai `WNID_CONFIGURATION.md` Bagian 4, Android adalah tahap lanjutan dan tidak boleh menunda MVP browser. Perbandingan opsi untuk nanti:

| Kriteria | Opsi 1: **PWA (Progressive Web App)** | Opsi 2: **Capacitor (WebView Wrapper -> APK/AAB)** |
|---|---|---|
| **Kebutuhan Native** | Terbatas pada fitur browser standar | Akses penuh plugin Android (keep-screen-on, hotspot/network info, local storage native, Play Store) |
| **Distribusi Play Store** | Harus dibungkus lagi lewat TWA (*Trusted Web Activity*) | Langsung menghasilkan project Android Studio (`.apk` / `.aab`) |
| **Kesesuaian untuk Game LAN** | Cukup untuk klien install-to-home-screen, tetapi jika dipakai di LAN `http://IP`, browser mobile membatasi beberapa fitur PWA yang butuh `HTTPS` | **Lebih cocok untuk Android APK** karena aset dimuat lokal di dalam APK (`capacitor://localhost`), sehingga WebGL 3D & aset berjalan offline sangat cepat |
| **Dampak ke Arsitektur MVP** | Nol jika UI responsive | Nol **asalkan** layer `network` dan URL server dapat dikonfigurasi (klien APK tinggal memasukkan IP/scan QR laptop host) |

**Rekomendasi Jalur Android:**
- **Tahap MVP:** Fokus murni di **Web Browser PC & Mobile** (tidak perlu setup Capacitor/PWA dulu agar tidak menunda MVP).
- **Tahap Lanjutan (Setelah MVP Web stabil):** Evaluasi **Capacitor** sebagai kandidat utama untuk distribusi APK/Play Store karena tidak bergantung pada HTTPS LAN untuk caching aset UI/3D. Namun keputusan final tetap menunggu persetujuan Product Owner pada `WNID-032`.

---

### 4. Rekomendasi untuk Persetujuan Product Owner

Mohon konfirmasi Product Owner atas paket kandidat teknologi berikut agar dapat dikunci pada tahap Desain (`WNID-011` / `WNID-013`):
1. **Frontend Client:** `React + TypeScript + Vite + Zustand + Three.js` (dengan `OrthographicCamera` untuk isometric pan/zoom).
2. **Backend Host Server (Laptop):** `Node.js + TypeScript + Express/Fastify + Socket.IO` (membagikan web app lokal + menjalankan `game-engine` authoritative).
3. **Testing:** `Vitest` + `Playwright`.
4. **Packaging Android:** Ditunda ke tahap lanjutan (`WNID-032`) dengan kandidat utama **Capacitor** (atau **PWA** bila hanya untuk akses cepat tanpa Play Store).

## Konteks / Referensi

- `WNID_CONFIGURATION.md` (Bagian 2, 4, 5, 7)
- `protocol/DECISION_LOG.md` (`WNID-DEC-001` s.d. `WNID-DEC-009`)
- `protocol/WORK_QUEUE.md` (`WNID-005`, `WNID-032`)

## Tindakan Berikutnya

- **Product Owner:** Memberikan persetujuan atau masukan atas rekomendasi stack di atas.
- **Agy:** Jika disetujui, mendokumentasikan keputusan stack di `DECISION_LOG.md` dan menyiapkan blueprint arsitektur (`WNID-011`) serta acceptance criteria MVP (`WNID-012`) begitu materi aturan `WNID-001` / `WNID-002` tersedia.
