# WNI SIMULATOR — Survival Edition
## Spesifikasi Tata Letak Papan & Urutan Petak Lintasan (`[VERIFIED]`)

**Status Dokumen:** `[VERIFIED]` (Diekstrak langsung dari foto fisik papan permainan `Board 1.jpg` s.d. `Board 9.jpg` dan `Board All_2.jpg`)  
**Tanggal Ekstraksi:** 16 Desember 2026  
**Cakupan:** Geometri papan pentagon, urutan 45 petak lintasan utama (searah jarum jam dari `START`), zona terisolir `BEKASI`, area tumpukan kartu, dan teks legenda papan.

> **Instruksi untuk AI Penerima:**  
> Dokumen ini adalah referensi resmi (`[VERIFIED]`) tata letak dan urutan petak papan *WNI Simulator: Survival Edition*. Gunakan `index` (`0`–`44`) sebagai urutan pergerakan pion searah jarum jam dan rujukan *state* lokasi papan pada *game engine* maupun rendering 3D/isometrik.

---

## 1. Geometri & Anatomi Papan

* **Bentuk Lintasan:** Segilima (pentagon) beraturan dengan **5 titik sudut** dan **5 sisi wilayah pulau**.
* **Orientasi Baku Papan:**
  * **Sisi Bawah:** Wilayah **SUMATRA** (`START` di sudut kanan-bawah, `LAPAS` di sudut kiri-bawah).
  * **Sisi Kiri-Bawah:** Wilayah **KALIMANTAN** (`LAPAS` ke `PAJAK TAHUNAN`).
  * **Sisi Kiri-Atas:** Wilayah **SULAWESI** (`PAJAK TAHUNAN` ke `PENGADILAN`).
  * **Sisi Kanan-Atas:** Wilayah **PAPUA** (`PENGADILAN` ke `PARKIRAN PUNGLI`).
  * **Sisi Kanan-Bawah:** Wilayah **JAWA** (`PARKIRAN PUNGLI` kembali ke `START`).
* **Arah Pergerakan Pion:** Searah jarum jam (*clockwise*), dimulai dari petak `START` (`index: 0`) menuju `Aceh` (`index: 1`).
* **Total Petak Lintasan Utama:** **45 Petak** (`index: 0` hingga `index: 44`), terdiri dari:
  * `5` Petak Sudut (`START`, `LAPAS`, `PAJAK TAHUNAN`, `PENGADILAN`, `PARKIRAN PUNGLI`)
  * `25` Petak Kota / Surat Tanah (5 kota per wilayah pulau)
  * `6` Petak `Takdir`
  * `5` Petak `Musibah`
  * `3` Petak `Jalan TOL` bawaan
  * `1` Petak `Tilang`
* **Zona Terisolir (Off-Track):** `BEKASI` (berada di area tengah-bawah di dalam papan, tidak terhubung dengan lintasan dadu normal).

---

## 2. Daftar Urutan Petak Lintasan (Index 0–44)

### A. Sudut 1 & Wilayah SUMATRA (`Index 0` – `8`)
*Warna Header Kota: Merah Bata (`#C84B31` / nuansa merah terakota) | Harga Tanah Seragam: `IDR 1.500.000`*

| Index | Nama Petak | Tipe Petak | Wilayah | Harga Tanah | Efek / Keterangan Visual |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `0` | **START** | `CORNER_START` | Sudut 1 | - | Sudut kanan-bawah. Terima gaji `IDR 1.000.000` saat lewat/berhenti; buka akses beli/upgrade Rumah. |
| `1` | **Aceh** | `CITY` | Sumatra | `1.500.000` | Ilustrasi Masjid Raya Baiturrahman. |
| `2` | **Medan** | `CITY` | Sumatra | `1.500.000` | Ilustrasi Menara Air Tirtanadi. |
| `3` | **Jalan TOL** | `TOLL` | Sumatra | - | Gerbang GTO. Bayar `IDR 500.000` ke Negara, lalu *teleport* ke lokasi TOL mana pun. |
| `4` | **Lampung** | `CITY` | Sumatra | `1.500.000` | Ilustrasi Menara Siger. |
| `5` | **Padang** | `CITY` | Sumatra | `1.500.000` | Ilustrasi Jam Gadang. |
| `6` | **Takdir** | `FATE` | Sumatra | - | Petak biru ikon dua dadu. Ambil 1 Kartu Takdir. |
| `7` | **Batam** | `CITY` | Sumatra | `1.500.000` | Ilustrasi Jembatan Barelang. |
| `8` | **Tilang** | `FINE` | Sumatra | - | Petak merah muda ilustrasi surat tilang. Bayar `IDR 500.000` ke Negara. |

### B. Sudut 2 & Wilayah KALIMANTAN (`Index 9` – `17`)
*Warna Header Kota: Oranye (`#E07A38` / nuansa oranye) | Harga Tanah Seragam: `IDR 2.000.000`*

| Index | Nama Petak | Tipe Petak | Wilayah | Harga Tanah | Efek / Keterangan Visual |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `9` | **LAPAS** | `CORNER_JAIL` | Sudut 2 | - | Sudut kiri-bawah. Selama di Lapas, sewa properti pemain masuk ke Negara. Keluar: dadu kembar, bayar `IDR 1.500.000`, atau otomatis bebas setelah 3 putaran. |
| `10` | **Pontianak** | `CITY` | Kalimantan | `2.000.000` | Ilustrasi Tugu Khatulistiwa. |
| `11` | **Takdir** | `FATE` | Kalimantan | - | Petak biru ikon dua dadu. Ambil 1 Kartu Takdir. |
| `12` | **Palangkaraya** | `CITY` | Kalimantan | `2.000.000` | Ilustrasi Tugu Bundaran Besar / Soekarno. |
| `13` | **Balikpapan** | `CITY` | Kalimantan | `2.000.000` | Ilustrasi Monumen Balikpapan. |
| `14` | **Musibah** | `DISASTER` | Kalimantan | - | Petak merah/oranye ilustrasi siluet mata menyala. Ambil 1 Kartu Musibah & lempar 1 dadu. |
| `15` | **Takdir** | `FATE` | Kalimantan | - | Petak biru ikon dua dadu. Ambil 1 Kartu Takdir *(Kalimantan memiliki 2 petak Takdir & 0 Tol)*. |
| `16` | **Samarinda** | `CITY` | Kalimantan | `2.000.000` | Ilustrasi Pesut Mahakam. |
| `17` | **IKN** | `CITY` | Kalimantan | `2.000.000` | Ilustrasi Istana Garuda IKN. |

### C. Sudut 3 & Wilayah SULAWESI (`Index 18` – `26`)
*Warna Header Kota: Hijau (`#4E9F50` / nuansa hijau) | Harga Tanah Seragam: `IDR 2.500.000`*

| Index | Nama Petak | Tipe Petak | Wilayah | Harga Tanah | Efek / Keterangan Visual |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `18` | **PAJAK TAHUNAN** | `CORNER_TAX` | Sudut 3 | - | Sudut kiri-tengah. Bayar `IDR 500.000` ke Negara untuk setiap Surat Tanah yang dimiliki. |
| `19` | **Makasar** | `CITY` | Sulawesi | `2.500.000` | Ejaan pada papan: `Makasar`. Ilustrasi Monumen Mandala / Masjid 99 Kubah. |
| `20` | **Jalan TOL** | `TOLL` | Sulawesi | - | Gerbang GTO. Bayar `IDR 500.000` ke Negara, lalu *teleport* ke lokasi TOL mana pun. |
| `21` | **Musibah** | `DISASTER` | Sulawesi | - | Ambil 1 Kartu Musibah & lempar 1 dadu. |
| `22` | **Takdir** | `FATE` | Sulawesi | - | Ambil 1 Kartu Takdir. |
| `23` | **Manado** | `CITY` | Sulawesi | `2.500.000` | Ilustrasi Monumen Yesus Memberkati / Tugu Lilin. |
| `24` | **Palu** | `CITY` | Sulawesi | `2.500.000` | Ilustrasi Tugu Perdamaian Nosarara Nosabatutu. |
| `25` | **Gorontalo** | `CITY` | Sulawesi | `2.500.000` | Ilustrasi Menara Keagungan Limboto. |
| `26` | **Kendari** | `CITY` | Sulawesi | `2.500.000` | Ilustrasi Tugu MTQ / Persatuan Kendari. |

### D. Sudut 4 & Wilayah PAPUA (`Index 27` – `35`)
*Warna Header Kota: Biru (`#2D7BB6` / nuansa biru) | Harga Tanah Seragam: `IDR 3.000.000`*

| Index | Nama Petak | Tipe Petak | Wilayah | Harga Tanah | Efek / Keterangan Visual |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `27` | **PENGADILAN** | `CORNER_COURT` | Sudut 4 | - | Sudut puncak atas. Lempar 1 dadu: `5–6` menang dapat `IDR 1.000.000`; `3–4` masuk Lapas + denda `IDR 1.500.000`; `1–2` masuk Lapas + denda `50%` uang tunai (dibulatkan ke atas). |
| `28` | **Sorong** | `CITY` | Papua | `3.000.000` | Ilustrasi Tugu Merah / Tifa. |
| `29` | **Jayapura** | `CITY` | Papua | `3.000.000` | Ilustrasi Jembatan Youtefa. |
| `30` | **Manokwari** | `CITY` | Papua | `3.000.000` | Ilustrasi Monumen Pulau Mansinam. |
| `31` | **Timika** | `CITY` | Papua | `3.000.000` | Ilustrasi Monumen / Tambang Timika. |
| `32` | **Jalan TOL** | `TOLL` | Papua | - | Gerbang GTO. Bayar `IDR 500.000` ke Negara, lalu *teleport* ke lokasi TOL mana pun. |
| `33` | **Merauke** | `CITY` | Papua | `3.000.000` | Ilustrasi Monumen Kapsul Waktu / Tugu Lingkaran Brawijaya. |
| `34` | **Takdir** | `FATE` | Papua | - | Ambil 1 Kartu Takdir. |
| `35` | **Musibah** | `DISASTER` | Papua | - | Ambil 1 Kartu Musibah & lempar 1 dadu. |

### E. Sudut 5 & Wilayah JAWA (`Index 36` – `44`)
*Warna Header Kota: Ungu (`#7E579B` / nuansa ungu) | Harga Tanah Seragam: `IDR 4.000.000`*

| Index | Nama Petak | Tipe Petak | Wilayah | Harga Tanah | Efek / Keterangan Visual |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `36` | **PARKIRAN PUNGLI** | `CORNER_PUNGLI` | Sudut 5 | - | Sudut kanan-tengah (ikon peluit). Bayar `IDR 1.000.000` ke Negara (**GRATIS** jika memiliki Surat Tanah `Bandung`). |
| `37` | **Surabaya** | `CITY` | Jawa | `4.000.000` | Ilustrasi Patung Sura dan Baya. |
| `38` | **Jogja** | `CITY` | Jawa | `4.000.000` | Ejaan pada papan: `Jogja`. Ilustrasi Tugu Pal Putih Yogyakarta. |
| `39` | **Musibah** | `DISASTER` | Jawa | - | Ambil 1 Kartu Musibah & lempar 1 dadu. |
| `40` | **Bandung** | `CITY` | Jawa | `4.000.000` | Ilustrasi Gedung Sate. Pemilik kota ini bebas biaya di `PARKIRAN PUNGLI`. |
| `41` | **Solo** | `CITY` | Jawa | `4.000.000` | Ilustrasi Keraton Surakarta / Gapura Gladag. |
| `42` | **Takdir** | `FATE` | Jawa | - | Ambil 1 Kartu Takdir. |
| `43` | **Musibah** | `DISASTER` | Jawa | - | Ambil 1 Kartu Musibah & lempar 1 dadu *(Jawa memiliki 2 petak Musibah & 0 Tol)*. |
| `44` | **Jakarta** | `CITY` | Jawa | `4.000.000` | Ilustrasi Monumen Nasional (Monas). Petak terakhir sebelum kembali ke `Index 0` (`START`). |

---

## 3. Elemen Area Tengah & Dekorasi Papan (`[VERIFIED]`)

1. **Zona Terisolir `BEKASI` (`ISOLATED_ZONE`):**
   * Posisi: Lingkaran ungu di bagian tengah-bawah papan (tepat di bawah logo utama `WNI SIMULATOR` dan di atas tulisan `SUMATRA`).
   * Visual: Piring terbang (UFO) menyorotkan cahaya kuning ke piramida terbalik.
   * Fungsi: Tempat pengasingan pion dan pembuangan token rumah hanyut akibat kartu tertentu; tidak dapat diakses melalui lemparan dadu reguler.
2. **Slot Dek Kartu (Area Dalam Papan):**
   * **Slot Kiri (Kuning kecokelatan, dekat sisi Kalimantan):** Tempat tumpukan **Kartu MUSIBAH**.
   * **Slot Kanan (Hijau, dekat sisi Jawa):** Tempat tumpukan **Kartu TAKDIR**.
3. **Ornamen Visual Papan:**
   * Latar papan berwarna kuning bergaris vertikal lembut.
   * Logo lingkaran putih **`Hh`** di bagian tengah-atas (di bawah sudut `PENGADILAN`).
   * Logo utama **`WNI SIMULATOR`** (merah & hitam) di pusat papan.
   * Ilustrasi satir di sekitar lintasan: mobil & dispenser bensin bertuliskan `IDR` (sisi Kalimantan), uang kertas `IDR` berterbangan & batu bertuliskan `PINJOL` (sisi Jawa-Sumatra), serta papan grafik merah menurun bertuliskan `IHSG` (di luar sisi Papua).

---

## 4. Referensi Struktur Data (JSON Board Map)

```json
{
  "board_name": "WNI Simulator - Survival Edition",
  "total_tiles": 45,
  "direction": "CLOCKWISE",
  "isolated_zones": [
    { "id": "BEKASI", "name": "Bekasi", "type": "ISOLATED_ZONE" }
  ],
  "tiles": [
    { "index": 0, "id": "START", "name": "START", "type": "CORNER_START", "region": "CORNER", "land_price": null },
    { "index": 1, "id": "ACEH", "name": "Aceh", "type": "CITY", "region": "SUMATRA", "land_price": 1500000 },
    { "index": 2, "id": "MEDAN", "name": "Medan", "type": "CITY", "region": "SUMATRA", "land_price": 1500000 },
    { "index": 3, "id": "TOL_SUMATRA", "name": "Jalan TOL", "type": "TOLL", "region": "SUMATRA", "land_price": null },
    { "index": 4, "id": "LAMPUNG", "name": "Lampung", "type": "CITY", "region": "SUMATRA", "land_price": 1500000 },
    { "index": 5, "id": "PADANG", "name": "Padang", "type": "CITY", "region": "SUMATRA", "land_price": 1500000 },
    { "index": 6, "id": "TAKDIR_SUMATRA", "name": "Takdir", "type": "FATE", "region": "SUMATRA", "land_price": null },
    { "index": 7, "id": "BATAM", "name": "Batam", "type": "CITY", "region": "SUMATRA", "land_price": 1500000 },
    { "index": 8, "id": "TILANG_SUMATRA", "name": "Tilang", "type": "FINE", "region": "SUMATRA", "land_price": null },
    { "index": 9, "id": "LAPAS", "name": "LAPAS", "type": "CORNER_JAIL", "region": "CORNER", "land_price": null },
    { "index": 10, "id": "PONTIANAK", "name": "Pontianak", "type": "CITY", "region": "KALIMANTAN", "land_price": 2000000 },
    { "index": 11, "id": "TAKDIR_KALIMANTAN_1", "name": "Takdir", "type": "FATE", "region": "KALIMANTAN", "land_price": null },
    { "index": 12, "id": "PALANGKARAYA", "name": "Palangkaraya", "type": "CITY", "region": "KALIMANTAN", "land_price": 2000000 },
    { "index": 13, "id": "BALIKPAPAN", "name": "Balikpapan", "type": "CITY", "region": "KALIMANTAN", "land_price": 2000000 },
    { "index": 14, "id": "MUSIBAH_KALIMANTAN", "name": "Musibah", "type": "DISASTER", "region": "KALIMANTAN", "land_price": null },
    { "index": 15, "id": "TAKDIR_KALIMANTAN_2", "name": "Takdir", "type": "FATE", "region": "KALIMANTAN", "land_price": null },
    { "index": 16, "id": "SAMARINDA", "name": "Samarinda", "type": "CITY", "region": "KALIMANTAN", "land_price": 2000000 },
    { "index": 17, "id": "IKN", "name": "IKN", "type": "CITY", "region": "KALIMANTAN", "land_price": 2000000 },
    { "index": 18, "id": "PAJAK_TAHUNAN", "name": "PAJAK TAHUNAN", "type": "CORNER_TAX", "region": "CORNER", "land_price": null },
    { "index": 19, "id": "MAKASAR", "name": "Makasar", "type": "CITY", "region": "SULAWESI", "land_price": 2500000 },
    { "index": 20, "id": "TOL_SULAWESI", "name": "Jalan TOL", "type": "TOLL", "region": "SULAWESI", "land_price": null },
    { "index": 21, "id": "MUSIBAH_SULAWESI", "name": "Musibah", "type": "DISASTER", "region": "SULAWESI", "land_price": null },
    { "index": 22, "id": "TAKDIR_SULAWESI", "name": "Takdir", "type": "FATE", "region": "SULAWESI", "land_price": null },
    { "index": 23, "id": "MANADO", "name": "Manado", "type": "CITY", "region": "SULAWESI", "land_price": 2500000 },
    { "index": 24, "id": "PALU", "name": "Palu", "type": "CITY", "region": "SULAWESI", "land_price": 2500000 },
    { "index": 25, "id": "GORONTALO", "name": "Gorontalo", "type": "CITY", "region": "SULAWESI", "land_price": 2500000 },
    { "index": 26, "id": "KENDARI", "name": "Kendari", "type": "CITY", "region": "SULAWESI", "land_price": 2500000 },
    { "index": 27, "id": "PENGADILAN", "name": "PENGADILAN", "type": "CORNER_COURT", "region": "CORNER", "land_price": null },
    { "index": 28, "id": "SORONG", "name": "Sorong", "type": "CITY", "region": "PAPUA", "land_price": 3000000 },
    { "index": 29, "id": "JAYAPURA", "name": "Jayapura", "type": "CITY", "region": "PAPUA", "land_price": 3000000 },
    { "index": 30, "id": "MANOKWARI", "name": "Manokwari", "type": "CITY", "region": "PAPUA", "land_price": 3000000 },
    { "index": 31, "id": "TIMIKA", "name": "Timika", "type": "CITY", "region": "PAPUA", "land_price": 3000000 },
    { "index": 32, "id": "TOL_PAPUA", "name": "Jalan TOL", "type": "TOLL", "region": "PAPUA", "land_price": null },
    { "index": 33, "id": "MERAUKE", "name": "Merauke", "type": "CITY", "region": "PAPUA", "land_price": 3000000 },
    { "index": 34, "id": "TAKDIR_PAPUA", "name": "Takdir", "type": "FATE", "region": "PAPUA", "land_price": null },
    { "index": 35, "id": "MUSIBAH_PAPUA", "name": "Musibah", "type": "DISASTER", "region": "PAPUA", "land_price": null },
    { "index": 36, "id": "PARKIRAN_PUNGLI", "name": "PARKIRAN PUNGLI", "type": "CORNER_PUNGLI", "region": "CORNER", "land_price": null },
    { "index": 37, "id": "SURABAYA", "name": "Surabaya", "type": "CITY", "region": "JAWA", "land_price": 4000000 },
    { "index": 38, "id": "JOGJA", "name": "Jogja", "type": "CITY", "region": "JAWA", "land_price": 4000000 },
    { "index": 39, "id": "MUSIBAH_JAWA_1", "name": "Musibah", "type": "DISASTER", "region": "JAWA", "land_price": null },
    { "index": 40, "id": "BANDUNG", "name": "Bandung", "type": "CITY", "region": "JAWA", "land_price": 4000000 },
    { "index": 41, "id": "SOLO", "name": "Solo", "type": "CITY", "region": "JAWA", "land_price": 4000000 },
    { "index": 42, "id": "TAKDIR_JAWA", "name": "Takdir", "type": "FATE", "region": "JAWA", "land_price": null },
    { "index": 43, "id": "MUSIBAH_JAWA_2", "name": "Musibah", "type": "DISASTER", "region": "JAWA", "land_price": null },
    { "index": 44, "id": "JAKARTA", "name": "Jakarta", "type": "CITY", "region": "JAWA", "land_price": 4000000 }
  ]
}
```