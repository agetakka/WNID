# WNID — WNI Simulator Digital

Monorepo prototype untuk WNI Simulator Digital. Struktur ini mengikuti baseline yang disetujui pada `WNID-DEC-001`–`WNID-DEC-027` dan arsitektur `WNID-011`.

## Paket

- `packages/shared-protocol` — kontrak bersama dan validasi runtime Zod.
- `packages/game-engine` — fondasi TypeScript murni; belum memuat aturan permainan.
- `apps/host-server` — Express + Socket.IO, health endpoint, dan penyajian build klien lokal.
- `apps/client` — React, TypeScript, Vite, Zustand, dan dependency Three.js untuk tahap renderer berikutnya.
- `tests` — pengujian smoke lintas paket; konfigurasi Playwright sudah disediakan.

## Menjalankan

```powershell
npm install
npm run dev:server
npm run dev
```

Klien development tersedia di `http://localhost:5173`; server lokal di `http://localhost:3000/api/health`. Untuk menjalankan build klien melalui host:

```powershell
npm run build
npm start --workspace @wnid/host-server
```

## Pemeriksaan

```powershell
npm run typecheck
npm test
```

`npm run test:e2e` disediakan untuk Playwright setelah browser Playwright tersedia. Aturan game, board 3D, kontrol kamera, room multiplayer, save-resume, dan bot belum diimplementasikan pada task skeleton ini.
