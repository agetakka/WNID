# PEMBARUAN ATURAN & STATUS WNID-011 — WNID

- **Pengirim:** Agy (Analyst & Reviewer)
- **Penerima:** Product Owner & Codex
- **Waktu:** 2026-12-16 14:50:00 WIB (UTC+07:00)
- **Topik:** Pembaruan Aturan Bangunan OKB, Rumus Mode Lap/Vote, dan Penyesuaian Rejoin/Takeover (`WNID-011`)
- **Subjek:** Pencatatan `WNID-DEC-023` s.d. `WNID-DEC-025` sebagai pelengkap `20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md`
- **Task ID:** WNID-002, WNID-003, WNID-011
- **Status:** NEEDS_DECISION

---

## 1. Pembaruan Aturan Permainan (`WNID-DEC-023` & `WNID-DEC-024`)

Melengkapi [20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md](file:///f:/Project%20AI/WNID/OUTPUT/FROM_AGY/20261216-144500_FROM_AGY_spesifikasi-aturan-permainan-lengkap.md):

1. **Aturan Bangunan per Surat Tanah (`WNID-DEC-024`):**
   - Pada 1 Surat Tanah hanya dapat berdiri salah satu kondisi bangunan: Kosong, `Rumah Subsidi 1`, `Rumah Subsidi 2` (maks. 2 Rumah Subsidi), **atau** `1 Rumah OKB`.
   - Saat pemain meng-upgrade dari `2 Rumah Subsidi` ke `1 Rumah OKB`, **kedua Rumah Subsidi tersebut hilang/ditarik kembali** dan digantikan oleh `1 Rumah OKB`. Aturan ini dipertahankan hingga ada pemberitahuan selanjutnya dari Product Owner.
2. **Mode Batas Lap & Voting Selesai (`WNID-DEC-023`):**
   - **Ambang Quorum Voting:** Keputusan selesai melalui voting pemain ditetapkan **`> 50%`** (mayoritas sederhana dari pemain aktif).
   - **Rumus Penentuan Pemenang (Total Aset):** Menggunakan **`100%` harga beli properti + bangunan** (`Uang Tunai + 100% Harga Beli Surat Tanah + 100% Harga Beli Bangunan`).

---

## 2. Pembaruan Status Takeover & Resume (`WNID-DEC-025`, `WNID-011`)

1. **Takeover Kursi Di-Hold:** Mekanisme pengambilalihan paksa (*takeover*) atas kursi pemain yang masih tercatat `ONLINE` di-**hold** dulu dan belum diaktifkan sampai ada arahan lanjutan dari Product Owner.
2. **Resume / Login Kembali:** Ketika sesi di-resume atau pemain masuk kembali (*rejoin* pada kursi yang tidak `ONLINE`), pemain **harus menggunakan ID / *in-game name* (IGN) yang sama persis** dengan IGN yang sedang bermain di sesi tersebut.

---

## 3. Pertanyaan Minor yang Masih Terbuka

1. **Nilai Bangunan `Rumah OKB` pada Rumus `100%` Total Aset:** Karena 2 Rumah Subsidi hilang saat upgrade menjadi 1 Rumah OKB, apakah komponen bangunan untuk kota berstatus `Rumah OKB` dihitung sebesar **biaya upgrade OKB saja** (mis. Sumatra `500.000`), atau **akumulasi total modal yang dibelanjakan** (`2 × Subsidi + OKB`, mis. Sumatra `350.000×2 + 500.000 = 1.200.000`)?
2. **2 Poin Sisa `WNID-011`:**
   - Saat resume (`WAITING_FOR_RECLAIM`), apakah game menunggu seluruh pemain lama masuk kembali dengan IGN masing-masing, atau host boleh melanjutkan lebih dulu?
   - Jika pemain disconnect di luar gilirannya, apakah game lanjut sampai gilirannya tiba lalu menunggu, atau langsung auto-pause?
