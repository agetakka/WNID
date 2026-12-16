# WNI SIMULATOR — Survival Edition

## Kartu Panduan Pemain & Aturan Inti Giliran (`[VERIFIED]`)

**Status Dokumen:** `[VERIFIED]` (Diekstrak langsung dari 2 sisi kartu fisik Panduan Pemain: `Player Guide 1.jpg` & `Player Guide 2.jpg`)

**Tanggal Ekstraksi:** 16 Desember 2026

**Cakupan:** Alur giliran pemain (*turn sequence*), aturan dadu kembar (*double dice*), daftar aksi lokasi dan `START`, mekanisme likuidasi aset saat kekurangan uang (*forced liquidation*), serta kondisi menang dan kalah (*win/lose conditions*).

> **Instruksi untuk AI Penerima:**
>
> Dokumen ini merupakan sumber kebenaran resmi (`[VERIFIED]`) untuk alur giliran dasar, mekanik dadu kembar, penjualan paksa aset saat defisit kas, dan penentuan pemenang pada *WNI Simulator: Survival Edition*. Perhatikan bahwa **gaji melewati `START` yang tertera pada kartu panduan fisik ini adalah `IDR 1.000.000`** (IDR 1 juta), dan **dadu kembar memicu pengambilan 1 Kartu TAKDIR** setelah efek lokasi selesai dijalankan (bukan lempar dadu ulang).

---

## 1. Sisi 1: PANDUAN PEMAIN (`Player Guide 1.jpg`)

### A. Cara Bermain (Urutan Giliran)

Di giliranmu lakukan aksi berikut:
1. **Lempar 2 Dadu.**
2. **Maju sesuai angka Dadu.**
3. **Jalankan efek Lokasi yang ditempati.**
4. **Aturan Dadu Kembar (*Double Dice*):** Apabila Kamu mendapatkan hasil Dadu kembar, lakukan poin (2) dan poin (3) – setelah itu Kamu **harus mengambil Kartu TAKDIR** dan jalankan efek Kartu TAKDIR yang diambil.

### B. Daftar Aksi

#### 1. Saat Singgah di Suatu Lokasi:
* **(Surat Tanah Masih Tersedia):** Dapat membeli Surat Tanah di Lokasi tersebut.
* **(Surat Tanah Tidak Tersedia):** Membayar sesuai dengan harga sewa kepada pemegang Surat Tanah.

#### 2. Saat Melalui `START`:
* Menerima gaji **`IDR 1 juta`** (`IDR 1.000.000`).
* Jika memiliki Surat Tanah, dapat membeli / *upgrade* bangunan *(cek Aturan Pembelian Bangunan di RULEBOOK halaman 7)*.

---

## 2. Sisi 2: Kondisi Kalah & Menang (`Player Guide 2.jpg`)

### A. PEMAIN KALAH JIKA:
* **Tidak bisa membayar kewajiban** (Sewa ; Denda ; Aksi Kartu ; Efek Lokasi).
* **Aturan Likuidasi Wajib (Penjualan Paksa ke Negara):** Apabila pemain tidak punya Uang untuk membayar kewajiban, pemain tersebut **WAJIB menjual Surat Tanah / Rumah Subsidi 1 / Rumah Subsidi 2 / Rumah OKB ke Negara seharga `50%` *(dibulatkan ke atas dari harga beli)*** sampai kewajiban terbayar.
* Jika seluruh aset telah dijual dan uang tunai tetap tidak mencukupi untuk melunasi kewajiban, pemain dinyatakan **BANGKRUT (KALAH)**.

### B. PEMAIN MENANG JIKA:
* **Mode Klasik (*Last Player Standing*):** Menjadi pemain yang **TIDAK BANGKRUT**.
* **Mode Batas Waktu (*Timed Mode*):** Menjadi pemain dengan **TOTAL ASET TERBANYAK** saat waktu habis *(jika menggunakan sistem batas waktu)*.

---

## 3. Catatan Implementasi Logika *Game Engine*

1. **Resolusi Dadu Kembar (`is_double == true`):**
   * Urutan eksekusi wajib: `Gerakkan Pion` $\rightarrow$ `Cek Melewati START (Gaji IDR 1.000.000)` $\rightarrow$ `Jalankan Efek Petak Tujuan` $\rightarrow$ `Tarik & Jalankan 1 Kartu TAKDIR`.
   * Tidak ada ekstra lemparan dadu (*extra roll*) dari dadu kembar.
2. **Formula Likuidasi Aset (`50%` Dibulatkan ke Atas):**
   * Saat pemain mengalami defisit kas untuk membayar kewajiban, sistem membuka antarmuka penjualan aset wajib sebelum memicu status bangkrut.
   * Nilai jual kembali ke Negara: $\text{Harga Jual} = \lceil 0.5 \times \text{Harga Beli Aset} \rceil$ (dibulatkan ke atas ke satuan mata uang/kelipatan minimum yang berlaku pada kartu).
   * Bangunan (*Rumah OKB* $\rightarrow$ *Rumah Subsidi 2* $\rightarrow$ *Rumah Subsidi 1*) pada suatu Surat Tanah harus dijual terlebih dahulu sebelum Surat Tanah tersebut dapat dijual ke Negara.
3. **Perhitungan Total Aset (Mode Batas Waktu):**
   * $\text{Total Aset} = \text{Uang Tunai} + \sum \text{Nilai Beli Surat Tanah} + \sum \text{Nilai Beli Bangunan}$ (atau nilai likuidasi sesuai konfigurasi *match*).

---

## 4. Referensi Struktur Data (JSON Core Rules Index)

```json
{
  "guide_type": "PLAYER_GUIDE",
  "turn_sequence": [
    "ROLL_2_DICE",
    "MOVE_PAWN",
    "RESOLVE_TILE_EFFECT",
    "IF_DOUBLE_DICE_DRAW_TAKDIR"
  ],
  "start_pass_rules": {
    "salary_idr": 1000000,
    "allow_building_purchase_or_upgrade": true,
    "requires_owned_title_deed": true
  },
  "bankruptcy_and_liquidation": {
    "trigger_obligations": ["RENT", "FINE", "CARD_ACTION", "TILE_EFFECT"],
    "forced_sale_rate": 0.5,
    "rounding_mode": "CEIL",
    "sellable_assets": [
      "SURAT_TANAH",
      "RUMAH_SUBSIDI_1",
      "RUMAH_SUBSIDI_2",
      "RUMAH_OKB"
    ]
  },
  "win_conditions": {
    "classic_mode": "LAST_PLAYER_NOT_BANKRUPT",
    "timed_mode": "HIGHEST_TOTAL_ASSETS_ON_TIMEOUT"
  }
}
```