# WNI SIMULATOR — Survival Edition
## Database 25 Kartu Surat Tanah (Properti Kota) (`[VERIFIED]`)

**Status Dokumen:** `[VERIFIED]` (Diekstrak langsung dari 25 foto kartu fisik Surat Tanah resmi)  
**Tanggal Ekstraksi:** 16 Desember 2026  
**Cakupan:** Seluruh 25 kartu Surat Tanah yang terbagi dalam 5 wilayah pulau (Sumatra, Kalimantan, Sulawesi, Papua, dan Jawa), mencakup harga beli tanah, tarif sewa 4 tingkat (Kosong, Subsidi 1, Subsidi 2, Rumah OKB), biaya pembangunan/upgrade, serta aturan ekonomi terkait.

> **Instruksi untuk AI Penerima:**  
> Dokumen ini adalah sumber kebenaran resmi (`[VERIFIED]`) untuk seluruh data properti/kota pada *WNI Simulator: Survival Edition*. Gunakan `tile_index` sebagai relasi langsung ke `WNID_Board_Layout_Verified.md` dan `land_price` / `rent` / `build_cost` sebagai nilai baku pada *rules engine*.

---

## 1. Ringkasan Skema Ekonomi per Wilayah (`[VERIFIED]`)

Seluruh kota di dalam satu wilayah pulau memiliki skema harga tanah, tarif sewa, dan biaya bangunan yang **identik** satu sama lain:

| Wilayah | Jumlah Kota | Harga Tanah | Sewa: Kosong | Sewa: Subsidi 1 | Sewa: Subsidi 2 | Sewa: Rumah OKB | Biaya Bangun: Subsidi (per unit) | Biaya Upgrade: Rumah OKB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SUMATERA** | 5 | `IDR 1.500.000` | `IDR 400.000` | `IDR 700.000` | `IDR 1.200.000` | `IDR 2.000.000` | `IDR 350.000` | `IDR 500.000` |
| **KALIMANTAN** | 5 | `IDR 2.000.000` | `IDR 500.000` | `IDR 1.000.000` | `IDR 1.800.000` | `IDR 3.000.000` | `IDR 350.000` | `IDR 500.000` |
| **SULAWESI** | 5 | `IDR 2.500.000` | `IDR 700.000` | `IDR 1.400.000` | `IDR 2.500.000` | `IDR 3.600.000` | `IDR 500.000` | `IDR 800.000` |
| **PAPUA** | 5 | `IDR 3.000.000` | `IDR 900.000` | `IDR 1.800.000` | `IDR 3.000.000` | `IDR 4.500.000` | `IDR 650.000` | `IDR 1.000.000` |
| **JAWA** | 5 | `IDR 4.000.000` | `IDR 1.200.000` | `IDR 2.500.000` | `IDR 4.000.000` | `IDR 5.500.000` | `IDR 750.000` | `IDR 1.200.000` |

### Catatan Mekanik & Anomali Data (`[VERIFIED]`)
1. **Ejaan Wilayah Sumatra:** Pada header kartu Surat Tanah resmi tertulis **`SUMATERA`**, sedangkan pada papan permainan tertulis **`SUMATRA`**.
2. **Ejaan Kota Makassar:** Pada kartu Surat Tanah resmi (`Sulawesi-Makassar.jpg`) tertulis **`Makassar`**, sedangkan pada petak papan fisik (`Index 19`) tertulis **`Makasar`**.
3. **Kemampuan Khusus Kota Bandung (`Index 40`):** Pemilik Surat Tanah **Bandung** dibebaskan dari kewajiban membayar denda `IDR 1.000.000` saat mendarat di petak sudut **PARKIRAN PUNGLI** (`Index 36`).
4. **Aturan Pembangunan & Upgrade (Rulebook Hal. 4 & 7):**
   * Pembangunan **Rumah Subsidi** (maksimal 2 unit per kota) dan *upgrade* ke **Rumah OKB** (membutuhkan 2 Rumah Subsidi; 2 token Subsidi diganti dengan 1 token OKB) **HANYA** dapat dilakukan saat pemain melewati/mendarat di **START** setelah menerima gaji.
   * **Likuidasi / Jual ke Negara (Rulebook Hal. 9):** Jika pemain tidak mampu membayar kewajiban, Surat Tanah maupun bangunan dapat dijual ke Negara seharga **50% dari harga beli (dibulatkan ke atas)**, dan aset tersebut berpindah menjadi milik Negara (aktif menarik sewa untuk Negara).

---

## 2. Daftar Lengkap 25 Kartu Surat Tanah (Urut Lintasan Papan)

### A. Wilayah SUMATERA (5 Kartu)
*Sumber: `Sumatera-Aceh.jpg`, `Sumatera-Medan.jpg`, `Sumatera-Lampung.jpg`, `Sumatera-Padang.jpg`, `Sumatera-Batam.jpg`*

| Index Papan | Kota | Harga Tanah | Kosong | Subsidi 1 | Subsidi 2 | Rumah OKB | Biaya Subsidi | Biaya OKB |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1` | **Aceh** | `1.500.000` | `400.000` | `700.000` | `1.200.000` | `2.000.000` | `350.000` | `500.000` |
| `2` | **Medan** | `1.500.000` | `400.000` | `700.000` | `1.200.000` | `2.000.000` | `350.000` | `500.000` |
| `4` | **Lampung** | `1.500.000` | `400.000` | `700.000` | `1.200.000` | `2.000.000` | `350.000` | `500.000` |
| `5` | **Padang** | `1.500.000` | `400.000` | `700.000` | `1.200.000` | `2.000.000` | `350.000` | `500.000` |
| `7` | **Batam** | `1.500.000` | `400.000` | `700.000` | `1.200.000` | `2.000.000` | `350.000` | `500.000` |

### B. Wilayah KALIMANTAN (5 Kartu)
*Sumber: `Kalimantan-Pontianak.jpg`, `Kalimantan-Palangkaraya.jpg`, `Kalimantan-Balikpapan.jpg`, `Kalimantan-Samarinda.jpg`, `Kalimantan-IKN.jpg`*

| Index Papan | Kota | Harga Tanah | Kosong | Subsidi 1 | Subsidi 2 | Rumah OKB | Biaya Subsidi | Biaya OKB |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `10` | **Pontianak** | `2.000.000` | `500.000` | `1.000.000` | `1.800.000` | `3.000.000` | `350.000` | `500.000` |
| `12` | **Palangkaraya** | `2.000.000` | `500.000` | `1.000.000` | `1.800.000` | `3.000.000` | `350.000` | `500.000` |
| `13` | **Balikpapan** | `2.000.000` | `500.000` | `1.000.000` | `1.800.000` | `3.000.000` | `350.000` | `500.000` |
| `16` | **Samarinda** | `2.000.000` | `500.000` | `1.000.000` | `1.800.000` | `3.000.000` | `350.000` | `500.000` |
| `17` | **IKN** | `2.000.000` | `500.000` | `1.000.000` | `1.800.000` | `3.000.000` | `350.000` | `500.000` |

### C. Wilayah SULAWESI (5 Kartu)
*Sumber: `Sulawesi-Makassar.jpg`, `Sulawesi-Manado.jpg`, `Sulawesi-Palu.jpg`, `Sulawesi-Gorontalo.jpg`, `Sulawesi-Kendari.jpg`*

| Index Papan | Kota | Harga Tanah | Kosong | Subsidi 1 | Subsidi 2 | Rumah OKB | Biaya Subsidi | Biaya OKB |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `19` | **Makassar** *(Papan: `Makasar`)* | `2.500.000` | `700.000` | `1.400.000` | `2.500.000` | `3.600.000` | `500.000` | `800.000` |
| `23` | **Manado** | `2.500.000` | `700.000` | `1.400.000` | `2.500.000` | `3.600.000` | `500.000` | `800.000` |
| `24` | **Palu** | `2.500.000` | `700.000` | `1.400.000` | `2.500.000` | `3.600.000` | `500.000` | `800.000` |
| `25` | **Gorontalo** | `2.500.000` | `700.000` | `1.400.000` | `2.500.000` | `3.600.000` | `500.000` | `800.000` |
| `26` | **Kendari** | `2.500.000` | `700.000` | `1.400.000` | `2.500.000` | `3.600.000` | `500.000` | `800.000` |

### D. Wilayah PAPUA (5 Kartu)
*Sumber: `Papua-Sorong.jpg`, `Papua-Jayapura.jpg`, `Papua-Manokwari.jpg`, `Papua-Timika.jpg`, `Papua-Merauke.jpg`*

| Index Papan | Kota | Harga Tanah | Kosong | Subsidi 1 | Subsidi 2 | Rumah OKB | Biaya Subsidi | Biaya OKB |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `28` | **Sorong** | `3.000.000` | `900.000` | `1.800.000` | `3.000.000` | `4.500.000` | `650.000` | `1.000.000` |
| `29` | **Jayapura** | `3.000.000` | `900.000` | `1.800.000` | `3.000.000` | `4.500.000` | `650.000` | `1.000.000` |
| `30` | **Manokwari** | `3.000.000` | `900.000` | `1.800.000` | `3.000.000` | `4.500.000` | `650.000` | `1.000.000` |
| `31` | **Timika** | `3.000.000` | `900.000` | `1.800.000` | `3.000.000` | `4.500.000` | `650.000` | `1.000.000` |
| `33` | **Merauke** | `3.000.000` | `900.000` | `1.800.000` | `3.000.000` | `4.500.000` | `650.000` | `1.000.000` |

### E. Wilayah JAWA (5 Kartu)
*Sumber: `Jawa-Surabaya.jpg`, `Jawa-Jogja.jpg`, `Jawa-Bandung.jpg`, `Jawa-Solo.jpg`, `Jawa-Jakarta.jpg`*

| Index Papan | Kota | Harga Tanah | Kosong | Subsidi 1 | Subsidi 2 | Rumah OKB | Biaya Subsidi | Biaya OKB |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `37` | **Surabaya** | `4.000.000` | `1.200.000` | `2.500.000` | `4.000.000` | `5.500.000` | `750.000` | `1.200.000` |
| `38` | **Jogja** | `4.000.000` | `1.200.000` | `2.500.000` | `4.000.000` | `5.500.000` | `750.000` | `1.200.000` |
| `40` | **Bandung** *(Pasif: Bebas Pungli)* | `4.000.000` | `1.200.000` | `2.500.000` | `4.000.000` | `5.500.000` | `750.000` | `1.200.000` |
| `41` | **Solo** | `4.000.000` | `1.200.000` | `2.500.000` | `4.000.000` | `5.500.000` | `750.000` | `1.200.000` |
| `44` | **Jakarta** | `4.000.000` | `1.200.000` | `2.500.000` | `4.000.000` | `5.500.000` | `750.000` | `1.200.000` |

---

## 3. Referensi Struktur Data (JSON Property Cards)

```json
{
  "total_properties": 25,
  "currency": "IDR",
  "properties": [
    {
      "id": "ACEH",
      "tile_index": 1,
      "name_card": "Aceh",
      "name_board": "Aceh",
      "region_card": "SUMATERA",
      "region_board": "SUMATRA",
      "land_price": 1500000,
      "rent": { "empty": 400000, "subsidi_1": 700000, "subsidi_2": 1200000, "rumah_okb": 2000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "MEDAN",
      "tile_index": 2,
      "name_card": "Medan",
      "name_board": "Medan",
      "region_card": "SUMATERA",
      "region_board": "SUMATRA",
      "land_price": 1500000,
      "rent": { "empty": 400000, "subsidi_1": 700000, "subsidi_2": 1200000, "rumah_okb": 2000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "LAMPUNG",
      "tile_index": 4,
      "name_card": "Lampung",
      "name_board": "Lampung",
      "region_card": "SUMATERA",
      "region_board": "SUMATRA",
      "land_price": 1500000,
      "rent": { "empty": 400000, "subsidi_1": 700000, "subsidi_2": 1200000, "rumah_okb": 2000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "PADANG",
      "tile_index": 5,
      "name_card": "Padang",
      "name_board": "Padang",
      "region_card": "SUMATERA",
      "region_board": "SUMATRA",
      "land_price": 1500000,
      "rent": { "empty": 400000, "subsidi_1": 700000, "subsidi_2": 1200000, "rumah_okb": 2000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "BATAM",
      "tile_index": 7,
      "name_card": "Batam",
      "name_board": "Batam",
      "region_card": "SUMATERA",
      "region_board": "SUMATRA",
      "land_price": 1500000,
      "rent": { "empty": 400000, "subsidi_1": 700000, "subsidi_2": 1200000, "rumah_okb": 2000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "PONTIANAK",
      "tile_index": 10,
      "name_card": "Pontianak",
      "name_board": "Pontianak",
      "region_card": "KALIMANTAN",
      "region_board": "KALIMANTAN",
      "land_price": 2000000,
      "rent": { "empty": 500000, "subsidi_1": 1000000, "subsidi_2": 1800000, "rumah_okb": 3000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "PALANGKARAYA",
      "tile_index": 12,
      "name_card": "Palangkaraya",
      "name_board": "Palangkaraya",
      "region_card": "KALIMANTAN",
      "region_board": "KALIMANTAN",
      "land_price": 2000000,
      "rent": { "empty": 500000, "subsidi_1": 1000000, "subsidi_2": 1800000, "rumah_okb": 3000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "BALIKPAPAN",
      "tile_index": 13,
      "name_card": "Balikpapan",
      "name_board": "Balikpapan",
      "region_card": "KALIMANTAN",
      "region_board": "KALIMANTAN",
      "land_price": 2000000,
      "rent": { "empty": 500000, "subsidi_1": 1000000, "subsidi_2": 1800000, "rumah_okb": 3000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "SAMARINDA",
      "tile_index": 16,
      "name_card": "Samarinda",
      "name_board": "Samarinda",
      "region_card": "KALIMANTAN",
      "region_board": "KALIMANTAN",
      "land_price": 2000000,
      "rent": { "empty": 500000, "subsidi_1": 1000000, "subsidi_2": 1800000, "rumah_okb": 3000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "IKN",
      "tile_index": 17,
      "name_card": "IKN",
      "name_board": "IKN",
      "region_card": "KALIMANTAN",
      "region_board": "KALIMANTAN",
      "land_price": 2000000,
      "rent": { "empty": 500000, "subsidi_1": 1000000, "subsidi_2": 1800000, "rumah_okb": 3000000 },
      "build_cost": { "subsidi": 350000, "rumah_okb": 500000 },
      "passive_effect": null
    },
    {
      "id": "MAKASSAR",
      "tile_index": 19,
      "name_card": "Makassar",
      "name_board": "Makasar",
      "region_card": "SULAWESI",
      "region_board": "SULAWESI",
      "land_price": 2500000,
      "rent": { "empty": 700000, "subsidi_1": 1400000, "subsidi_2": 2500000, "rumah_okb": 3600000 },
      "build_cost": { "subsidi": 500000, "rumah_okb": 800000 },
      "passive_effect": null
    },
    {
      "id": "MANADO",
      "tile_index": 23,
      "name_card": "Manado",
      "name_board": "Manado",
      "region_card": "SULAWESI",
      "region_board": "SULAWESI",
      "land_price": 2500000,
      "rent": { "empty": 700000, "subsidi_1": 1400000, "subsidi_2": 2500000, "rumah_okb": 3600000 },
      "build_cost": { "subsidi": 500000, "rumah_okb": 800000 },
      "passive_effect": null
    },
    {
      "id": "PALU",
      "tile_index": 24,
      "name_card": "Palu",
      "name_board": "Palu",
      "region_card": "SULAWESI",
      "region_board": "SULAWESI",
      "land_price": 2500000,
      "rent": { "empty": 700000, "subsidi_1": 1400000, "subsidi_2": 2500000, "rumah_okb": 3600000 },
      "build_cost": { "subsidi": 500000, "rumah_okb": 800000 },
      "passive_effect": null
    },
    {
      "id": "GORONTALO",
      "tile_index": 25,
      "name_card": "Gorontalo",
      "name_board": "Gorontalo",
      "region_card": "SULAWESI",
      "region_board": "SULAWESI",
      "land_price": 2500000,
      "rent": { "empty": 700000, "subsidi_1": 1400000, "subsidi_2": 2500000, "rumah_okb": 3600000 },
      "build_cost": { "subsidi": 500000, "rumah_okb": 800000 },
      "passive_effect": null
    },
    {
      "id": "KENDARI",
      "tile_index": 26,
      "name_card": "Kendari",
      "name_board": "Kendari",
      "region_card": "SULAWESI",
      "region_board": "SULAWESI",
      "land_price": 2500000,
      "rent": { "empty": 700000, "subsidi_1": 1400000, "subsidi_2": 2500000, "rumah_okb": 3600000 },
      "build_cost": { "subsidi": 500000, "rumah_okb": 800000 },
      "passive_effect": null
    },
    {
      "id": "SORONG",
      "tile_index": 28,
      "name_card": "Sorong",
      "name_board": "Sorong",
      "region_card": "PAPUA",
      "region_board": "PAPUA",
      "land_price": 3000000,
      "rent": { "empty": 900000, "subsidi_1": 1800000, "subsidi_2": 3000000, "rumah_okb": 4500000 },
      "build_cost": { "subsidi": 650000, "rumah_okb": 1000000 },
      "passive_effect": null
    },
    {
      "id": "JAYAPURA",
      "tile_index": 29,
      "name_card": "Jayapura",
      "name_board": "Jayapura",
      "region_card": "PAPUA",
      "region_board": "PAPUA",
      "land_price": 3000000,
      "rent": { "empty": 900000, "subsidi_1": 1800000, "subsidi_2": 3000000, "rumah_okb": 4500000 },
      "build_cost": { "subsidi": 650000, "rumah_okb": 1000000 },
      "passive_effect": null
    },
    {
      "id": "MANOKWARI",
      "tile_index": 30,
      "name_card": "Manokwari",
      "name_board": "Manokwari",
      "region_card": "PAPUA",
      "region_board": "PAPUA",
      "land_price": 3000000,
      "rent": { "empty": 900000, "subsidi_1": 1800000, "subsidi_2": 3000000, "rumah_okb": 4500000 },
      "build_cost": { "subsidi": 650000, "rumah_okb": 1000000 },
      "passive_effect": null
    },
    {
      "id": "TIMIKA",
      "tile_index": 31,
      "name_card": "Timika",
      "name_board": "Timika",
      "region_card": "PAPUA",
      "region_board": "PAPUA",
      "land_price": 3000000,
      "rent": { "empty": 900000, "subsidi_1": 1800000, "subsidi_2": 3000000, "rumah_okb": 4500000 },
      "build_cost": { "subsidi": 650000, "rumah_okb": 1000000 },
      "passive_effect": null
    },
    {
      "id": "MERAUKE",
      "tile_index": 33,
      "name_card": "Merauke",
      "name_board": "Merauke",
      "region_card": "PAPUA",
      "region_board": "PAPUA",
      "land_price": 3000000,
      "rent": { "empty": 900000, "subsidi_1": 1800000, "subsidi_2": 3000000, "rumah_okb": 4500000 },
      "build_cost": { "subsidi": 650000, "rumah_okb": 1000000 },
      "passive_effect": null
    },
    {
      "id": "SURABAYA",
      "tile_index": 37,
      "name_card": "Surabaya",
      "name_board": "Surabaya",
      "region_card": "JAWA",
      "region_board": "JAWA",
      "land_price": 4000000,
      "rent": { "empty": 1200000, "subsidi_1": 2500000, "subsidi_2": 4000000, "rumah_okb": 5500000 },
      "build_cost": { "subsidi": 750000, "rumah_okb": 1200000 },
      "passive_effect": null
    },
    {
      "id": "JOGJA",
      "tile_index": 38,
      "name_card": "Jogja",
      "name_board": "Jogja",
      "region_card": "JAWA",
      "region_board": "JAWA",
      "land_price": 4000000,
      "rent": { "empty": 1200000, "subsidi_1": 2500000, "subsidi_2": 4000000, "rumah_okb": 5500000 },
      "build_cost": { "subsidi": 750000, "rumah_okb": 1200000 },
      "passive_effect": null
    },
    {
      "id": "BANDUNG",
      "tile_index": 40,
      "name_card": "Bandung",
      "name_board": "Bandung",
      "region_card": "JAWA",
      "region_board": "JAWA",
      "land_price": 4000000,
      "rent": { "empty": 1200000, "subsidi_1": 2500000, "subsidi_2": 4000000, "rumah_okb": 5500000 },
      "build_cost": { "subsidi": 750000, "rumah_okb": 1200000 },
      "passive_effect": "IMMUNE_PARKIRAN_PUNGLI"
    },
    {
      "id": "SOLO",
      "tile_index": 41,
      "name_card": "Solo",
      "name_board": "Solo",
      "region_card": "JAWA",
      "region_board": "JAWA",
      "land_price": 4000000,
      "rent": { "empty": 1200000, "subsidi_1": 2500000, "subsidi_2": 4000000, "rumah_okb": 5500000 },
      "build_cost": { "subsidi": 750000, "rumah_okb": 1200000 },
      "passive_effect": null
    },
    {
      "id": "JAKARTA",
      "tile_index": 44,
      "name_card": "Jakarta",
      "name_board": "Jakarta",
      "region_card": "JAWA",
      "region_board": "JAWA",
      "land_price": 4000000,
      "rent": { "empty": 1200000, "subsidi_1": 2500000, "subsidi_2": 4000000, "rumah_okb": 5500000 },
      "build_cost": { "subsidi": 750000, "rumah_okb": 1200000 },
      "passive_effect": null
    }
  ]
}
```