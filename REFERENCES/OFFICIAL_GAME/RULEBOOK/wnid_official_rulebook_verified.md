# WNI SIMULATOR — Survival Edition
## Dokumentasi Rulebook Resmi (Halaman 1–9) & Spesifikasi Mekanisme Inti

**Status Dokumen:** `[VERIFIED]` (Diekstrak langsung dari foto rulebook fisik resmi halaman 1–9)  
**Tanggal Ekstraksi:** 16 Desember 2026  
**Cakupan:** Aturan inti permainan, komponen, *setup*, alur giliran, resolusi lokasi, mekanik khusus, dan kondisi menang/kalah.  

> **Instruksi untuk AI Penerima:**  
> Dokumen ini adalah sumber kebenaran resmi (`[VERIFIED]`) dari materi fisik *WNI Simulator: Survival Edition*. Gunakan dokumen ini sebagai acuan utama perancangan *data model* dan *rules engine*. Jangan mengubah nominal, mekanisme, atau menambahkan aturan di luar yang tertulis di bawah ini tanpa persetujuan pemilik proyek.

---

## 1. Informasi Umum & Identitas Permainan
*Sumber: `2 Rulebook Hal 1.jpg` (Halaman 1)*

* **Judul Produk:** WNI SIMULATOR — Survival Edition `[VERIFIED]`
* **Tema & Prinsip Dasar:** *Boardgame* satir yang terinspirasi dari kehidupan warga negara Indonesia. Prinsip utama permainan: *"Boardgame ini bukan Monopoly. Di sini, Negara selalu menang."* `[VERIFIED]`
* **Jumlah Pemain:** `3 - 5 Orang` `[VERIFIED]`
  * *Catatan `[CONFLICT]`:* Dokumen `WNID_Project_Knowledge_Brief.md` (`D-02`) mencantumkan target awal 3–6 pemain, sedangkan *rulebook* fisik dan jumlah pion bawaan hanya mendukung **3–5 pemain**. Perlu keputusan pemilik proyek untuk versi digital.
* **Estimasi Waktu Permainan:** `45 - 60 Menit` `[VERIFIED]`
* **Rekomendasi Usia:** `15+ Tahun` `[VERIFIED]`

---

## 2. Inventaris Komponen Fisik
*Sumber: `2 Rulebook Hal 1.jpg` (Halaman 1) & `5 Rulebook Hal 2.jpg` (Halaman 2)*

| Komponen | Jumlah | Keterangan & Spesifikasi | Status |
|---|---|---|---|
| **Papan Permainan** | 1x | Lintasan segilima (pentagon) dengan zona tengah *Bekasi* dan 2 area deck kartu. | `[VERIFIED]` |
| **Kartu Musibah** | 22x | Kartu berwarna merah; memiliki *tier* efek berdasarkan lemparan 1 dadu (`5-6`, `3-4`, `1-2`). | `[VERIFIED]` |
| **Kartu Takdir** | 40x | Kartu berwarna biru; berisi efek langsung atau pemicu status tertentu. | `[VERIFIED]` |
| **Surat Tanah** | 25x | Kartu kepemilikan kota; memuat Harga Tanah, tarif sewa (Kosong, Subsidi 1, Subsidi 2, Rumah OKB), dan Biaya Bangunan. | `[VERIFIED]` |
| **Uang Kertas (IDR)** | 200 lembar | Mata uang **IDR (Ini Duit Rakyat)** dalam 6 pecahan:<br>• `IDR 2.000.000` (25 lembar)<br>• `IDR 1.000.000` (30 lembar)<br>• `IDR 500.000` (25 lembar)<br>• `IDR 200.000` (30 lembar)<br>• `IDR 100.000` (50 lembar)<br>• `IDR 50.000` (40 lembar) | `[VERIFIED]` |
| **Pion Akrilik** | 5x | Penanda posisi pemain di papan. | `[VERIFIED]` |
| **Token Rumah Bolak-balik** | 30x | Sisi pertama: **Rumah Subsidi**; sisi sebaliknya: **Rumah OKB**. | `[VERIFIED]` |
| **Dadu** | 2x | Dadu 6 sisi standar (`d6`). | `[VERIFIED]` |

---

## 3. Persiapan Permainan (*Setup*)
*Sumber: `5 Rulebook Hal 2.jpg` (Halaman 2) & `9 Hal 3.jpg` (Halaman 3)*

1. **Papan:** Letakkan Papan Permainan di tengah area bermain. `[VERIFIED]`
2. **Pion:** Setiap pemain memilih 1 pion dan menempatkannya pada **Lokasi: START**. `[VERIFIED]`
3. **Modal Awal Pemain:** Setiap pemain menerima uang tunai sebesar **IDR 10.000.000** dengan rincian pecahan: `[VERIFIED]`
   * `IDR 2.000.000` × 3 lembar = `IDR 6.000.000`
   * `IDR 1.000.000` × 3 lembar = `IDR 3.000.000`
   * `IDR 500.000` × 1 lembar = `IDR 500.000`
   * `IDR 200.000` × 1 lembar = `IDR 200.000`
   * `IDR 100.000` × 2 lembar = `IDR 200.000`
   * `IDR 50.000` × 2 lembar = `IDR 100.000`
4. **Pemisahan Kartu (Fase Awal vs. Fase Lanjutan):** `[VERIFIED]`
   * Pisahkan **Kartu MUSIBAH** menjadi dua tumpukan berdasarkan **simbol stopwatch/timer** di sudut kanan atas kartu:
     * Tumpukan A: **TANPA SIMBOL** stopwatch.
     * Tumpukan B: **DENGAN SIMBOL** stopwatch.
   * Kocok kedua tumpukan secara terpisah.
   * Letakkan Tumpukan A (Tanpa Simbol) di slot **Kartu MUSIBAH** pada papan permainan; simpan Tumpukan B (Dengan Simbol) di luar papan.
   * Lakukan langkah pemisahan, pengocokan, dan penempatan yang sama persis untuk **Kartu TAKDIR**.
5. **Penentuan Urutan Bermain:** Tentukan pemain pertama berdasarkan kesepakatan pemain (usia, hompimpa, lemparan dadu tertinggi, dll.). `[VERIFIED]`

### Mekanisme *Trigger* Penggabungan Kartu Dengan Simbol (`[VERIFIED]`)
* **Kondisi Pemicu:** Setelah **seluruh pemain melewati Lokasi: START untuk kedua kalinya** (`pass_start_count >= 2` untuk semua pemain aktif).
* **Resolusi:** Gabungkan tumpukan **Kartu MUSIBAH Dengan Simbol** ke sisa tumpukan Kartu Musibah di papan, dan gabungkan tumpukan **Kartu TAKDIR Dengan Simbol** ke sisa tumpukan Kartu Takdir di papan. Kocok ulang masing-masing tumpukan secara terpisah, lalu lanjutkan permainan.

---

## 4. Alur Permainan & Siklus Giliran (*Core Gameplay Loop*)
*Sumber: `10 Hal 4.jpg` (Halaman 4)*

1. **Lempar Dadu:** Pemain aktif melempar **2 Dadu (`2d6`)**. `[VERIFIED]`
2. **Pergerakan Pion:** Majukan pion **searah jarum jam** sebanyak total angka kedua dadu. `[VERIFIED]`
   * *Catatan:* Jika dalam pergerakan tersebut pion melewati (atau berhenti di) **Lokasi: START**, jalankan efek START terlebih dahulu (terima gaji dan opsi pembelian/upgrade rumah).
3. **Resolusi Lokasi:** Jalankan efek dari petak/lokasi tempat pion berhenti. `[VERIFIED]`
4. **Aturan Dadu Kembar (*Double Dice*):** `[VERIFIED]`
   * Jika hasil lemparan pada langkah (1) adalah **angka kembar** (`1-1`, `2-2`, `3-3`, `4-4`, `5-5`, atau `6-6`), setelah menyelesaikan langkah (2) dan (3), pemain **WAJIB mengambil 1 Kartu TAKDIR** dan menjalankan efeknya.
   * *Penting:* Pemain **tidak** mendapatkan lemparan dadu ekstra.
5. **Akhir Giliran:** Giliran berakhir dan berpindah ke pemain berikutnya searah jarum jam. `[VERIFIED]`

---

## 5. Resolusi Efek Seluruh Lokasi Papan
*Sumber: `10 Hal 4.jpg` (Hal 4), `13 Rulebook Hal 5-6.jpg` (Hal 5–6), `14 Rulebook Hal 5 Detail A.jpg`, `15 Rulebook Hal 5-6 Detail A.jpg`, `16 Rulebook Hal 6 Detail A.jpg`*

### 5.1 Lokasi: KOTA (Surat Tanah) `[VERIFIED]`
* **Status Tanpa Pemilik (Tersedia di Negara):** Pemain **BOLEH** membeli Surat Tanah tersebut seharga *Harga Tanah* yang tercantum pada kartu.
* **Status Dimiliki Pemain Lain:** Pemain wajib membayar uang sewa kepada pemilik Surat Tanah sesuai tingkat bangunan yang berdiri di atasnya:
  1. *Tanah Kosong*
  2. *Rumah Subsidi 1*
  3. *Rumah Subsidi 2*
  4. *Rumah OKB*
  * *Pengecualian:* Jika pemilik Surat Tanah sedang berada di dalam **Lokasi: LAPAS**, uang sewa tersebut **dibayarkan ke Negara**, bukan ke pemilik.
* **Status Dimiliki Negara (Hasil Sitaan/Bangkrut):** Pemain wajib membayar uang sewa ke **Negara** sesuai tingkat bangunan yang terpasang di kota tersebut.
* **Status Dimiliki Sendiri:** Tidak ada efek.

### 5.2 Lokasi: START `[VERIFIED]`
* **Gaji:** Setiap kali melewati atau mendarat di START, pemain menerima **GAJI sebesar IDR 1.000.000** dari Negara.
  * *Catatan `[CONFLICT]`:* Teks cetakan sudut pada papan (`Board All.jpg`) sempat terbaca `IDR 2 Juta`, namun *rulebook* resmi (Halaman 6) secara eksplisit menetapkan **IDR 1.000.000**.
* **Momen Pembangunan:** Pemain **HANYA** dapat membeli atau melakukan *upgrade* Rumah pada saat melewati/mendarat di START, tepat **setelah menerima GAJI**.

### 5.3 Lokasi: PAJAK TAHUNAN `[VERIFIED]`
* Pemain wajib membayar pajak ke Negara sebesar **IDR 500.000 dikalikan jumlah Surat Tanah** yang dimiliki saat itu (`500.000 × total_surat_tanah`).

### 5.4 Lokasi: MUSIBAH `[VERIFIED]`
1. Ambil 1 kartu teratas dari tumpukan **Kartu MUSIBAH**.
2. Lempar **1 Dadu (`1d6`)** sesuai instruksi kartu.
3. Jalankan efek berdasarkan *tier* hasil dadu:
   * `5–6` = **RINGAN** (penalti kecil)
   * `3–4` = **SEDANG** (kehilangan uang/aset atau giliran)
   * `1–2` = **BRUTAL** (kehilangan aset besar, masuk LAPAS, atau denda besar)

### 5.5 Lokasi: TAKDIR `[VERIFIED]`
1. Ambil 1 kartu teratas dari tumpukan **Kartu TAKDIR**.
2. Jalankan efek sesuai teks yang tertulis pada kartu tersebut.

### 5.6 Lokasi: LAPAS `[VERIFIED]`
* **Hilang Hak Sewa:** Selama pion pemain berada di dalam LAPAS, **seluruh pendapatan sewa dari Surat Tanah miliknya diberikan ke Negara**.
* **Syarat Keluar dari LAPAS:**
  1. Pada gilirannya, pemain berhasil melempar **2 Dadu dengan hasil kembar**, **ATAU**
  2. Membayar tebusan sebesar **IDR 1.500.000 ke Negara**.
  3. **Bebas Otomatis:** Pemain otomatis bebas setelah melewati **3 putaran/giliran** terhitung sejak pertama kali masuk ke LAPAS.

### 5.7 Lokasi: TILANG `[VERIFIED]`
* Pemain wajib membayar denda sebesar **IDR 500.000 ke Negara**.

### 5.8 Lokasi: TOL `[VERIFIED]`
* Pemain wajib membayar tarif tol sebesar **IDR 500.000 ke Negara**, kemudian pemain **dapat berpindah (*teleport*)** ke **Lokasi: TOL mana pun** di papan permainan (mencakup Tol bawaan papan maupun Lokasi Tol Permanen hasil efek kartu).

### 5.9 Lokasi: PARKIRAN PUNGLI `[VERIFIED]`
* Pemain wajib membayar pungli sebesar **IDR 1.000.000 ke Negara**.
* **Pengecualian:** **GRATIS (bebas biaya)** apabila pemain memiliki **Surat Tanah: BANDUNG**.

### 5.10 Lokasi: PENGADILAN `[VERIFIED]`
* Pemain melempar **1 Dadu (`1d6`)** untuk menentukan putusan hakim:
  * **Hasil `5–6` (Menang!):** Pemain menerima kompensasi **IDR 1.000.000** dari Negara.
  * **Hasil `3–4` (Kalah):** Pion pemain langsung dipindahkan ke **Lokasi: LAPAS** dan membayar denda **IDR 1.500.000** ke Negara.
  * **Hasil `1–2` (Kalah Sedih):** Pion pemain langsung dipindahkan ke **Lokasi: LAPAS** dan membayar denda sebesar **50% dari total uang tunai IDR yang dimiliki (dibulatkan ke atas)** ke Negara.

---

## 6. Mekanik Khusus & Detail Properti
*Sumber: `17 Rulebook Hal 7.jpg` (Halaman 7), `18 Rulebook Hal 8.jpg` (Halaman 8), `20 Rulebook Hal 8 Detail B.jpg`, `21 Rulebook Hal 8 Detail C.jpg`*

### 6.1 Aturan Pembelian & *Upgrade* Bangunan `[VERIFIED]`
* **Tingkatan Bangunan:**
  1. **Rumah Subsidi 1:** Dapat dibeli setelah memiliki Surat Tanah kota terkait.
  2. **Rumah Subsidi 2:** Batas maksimal **2 Rumah Subsidi** per lokasi/Surat Tanah.
  3. **Rumah OKB:** Hanya dapat dibeli/*upgrade* jika lokasi tersebut **sudah memiliki 2 Rumah Subsidi**. Saat di-*upgrade*, **2 token Rumah Subsidi** di lokasi tersebut ditarik kembali dan digantikan oleh **1 token Rumah OKB**.
* **Waktu & Batas Pembangunan:**
  * Hanya boleh dilakukan saat melewati/berhenti di **Lokasi: START** setelah menerima **GAJI**.
  * Pemain diperbolehkan membangun/meng-*upgrade* rumah di **beberapa lokasi sekaligus** dalam satu momen START selama saldo mencukupi dan syarat *tier* terpenuhi.

### 6.2 BEKASI — Zona Terisolir `[VERIFIED]`
* **Aksesibilitas:** Bekasi tidak berada di lintasan dadu normal dan tidak dapat dikunjungi melalui pergerakan biasa; hanya dapat dimasuki akibat efek kartu tertentu.
* **Fungsi Zona Bekasi:**
  1. **Pengasingan Pion:** Tempat pengasingan sementara akibat efek kartu tertentu (contoh: Kartu `M-05`, `M-14`, dll.).
  2. **Pembuangan Rumah ("Hanyut"):** Tempat pembuangan token Rumah yang hanyut akibat efek kartu. Seluruh bangunan yang masuk ke Bekasi berstatus **HANGUS** secara permanen dan tidak dapat dikembalikan ke pemiliknya.
* **Aturan Pemulihan Pion:** Pion yang diasingkan ke Bekasi wajib melewati (*skip*) giliran sesuai jumlah yang diinstruksikan kartu, lalu kembali ke **lokasi terakhirnya sebelum memasuki Bekasi**.

### 6.3 Lokasi Tol Permanen `[VERIFIED]`
* **Mekanisme Konversi:** Kartu tertentu dapat mengubah petak kota menjadi **Lokasi: TOL secara PERMANEN** dan tidak dapat dipulihkan kembali menjadi kota.
* **Konsekuensi Penyitaan:**
  * Kartu pemicu diletakkan di atas petak kota tersebut sebagai penanda Tol baru.
  * Pemilik asli kota **tidak memperoleh kompensasi** atas Surat Tanah maupun seluruh bangunan di atasnya yang disita Negara.
  * Siapa pun yang mendarat di petak tersebut diperlakukan sama seperti mendarat di **Lokasi: TOL** (bayar `IDR 500.000` ke Negara, lalu boleh *teleport* ke Lokasi Tol mana pun).
* **4 Kartu Pemicu TOL Permanen:**
  1. **`T-23 PEMBEBASAN LAHAN`:** Pemain memilih 1 Surat Tanah mana pun milik pemain lain $\rightarrow$ berubah menjadi Tol.
  2. **`T-24 WARISAN DISITA`:** Surat Tanah termurah milik pemain yang menginjak/menarik kartu $\rightarrow$ berubah menjadi Tol.
  3. **`T-29 TAMBANG ILEGAL`:** Surat Tanah termahal milik pemain yang menginjak/menarik kartu $\rightarrow$ berubah menjadi Tol.
  4. **`M-15 TANAH LONGSOR` (Kartu Musibah, hasil dadu `1–2 BRUTAL`):** Surat Tanah termurah milik penginjak $\rightarrow$ berubah menjadi Tol.

---

## 7. Kondisi Bangkrut, Eliminasi, & Kemenangan
*Sumber: `22 Rulebook Hal 9.jpg` (Halaman 9)*

### 7.1 Likuidasi Aset & Kondisi KALAH (BANGKRUT) `[VERIFIED]`
* **Likuidasi Paksa:** Jika uang tunai pemain tidak cukup untuk membayar kewajiban (sewa, pajak, denda, atau efek kartu), pemain **WAJIB menjual** asetnya (**Surat Tanah / Rumah Subsidi 1 / Rumah Subsidi 2 / Rumah OKB**) kepada Negara dengan nilai jual **50% dari harga beli (dibulatkan ke atas)** hingga kewajiban tersebut terbayar.
* **Status Aset yang Dijual ke Negara:**
  * Hak kepemilikan pemain atas aset yang dijual **HANGUS** (tidak ada *refund* tambahan).
  * Aset tersebut resmi menjadi **milik Negara** dan tetap aktif di papan: setiap pemain lain yang mendarat di lokasi tersebut wajib membayar sewa ke Negara sesuai status tanah/bangunan yang terpasang.
* **Penetapan Bangkrut:** Apabila seluruh Surat Tanah dan bangunan telah terjual dan pemain tetap tidak mampu melunasi sisa kewajibannya, pemain dinyatakan **BANGKRUT** dan **tereliminasi** dari permainan.

### 7.2 Resolusi Aset Saat Pemain Tereliminasi `[VERIFIED]`
* **Eliminasi Karena Pemain Lain (gagal bayar sewa, dll.):**
  * Kekurangan pembayaran yang tidak sanggup dilunasi oleh pemain bangkrut akan **dibayarkan/dilunasi oleh Negara kepada pemain penagih**.
  * Seluruh sisa aset milik pemain bangkrut (Surat Tanah beserta semua Rumah di atasnya) diserahkan ke Negara dalam keadaan aktif; setiap pemain yang mendarat di lokasi tersebut wajib membayar sewa ke Negara.
* **Eliminasi Karena Kartu atau Negara:**
  * Seluruh aset tersisa milik pemain bangkrut langsung diserahkan ke Negara dan tetap aktif memungut sewa untuk Negara.

### 7.3 Kondisi MENANG `[VERIFIED]`
1. **Mode Standar (*Last Man Standing* / *Survival*):** Pemain terakhir yang **TIDAK BANGKRUT** dan bertahan di permainan dinyatakan **MENANG** (bergelar *THE REAL WNI*). `[VERIFIED]`
2. **Mode Alternatif (*Batas Waktu*):** Pemain dapat menyepakati batas durasi permainan di awal (contoh: **60 menit**). Ketika waktu habis, pemain dengan **TOTAL ASET TERBANYAK** dinyatakan **MENANG**. `[VERIFIED]`

---

## 8. Daftar Referensi Terbuka (Belum Diekstrak)
Untuk melengkapi *rules engine* hingga 100% siap implementasi kode, dokumen berikut masih diperlukan pada tahap berikutnya:
* `[OPEN QUESTION]` **Data Papan Lengkap:** Urutan eksak seluruh petak pada 5 sisi papan (Sumatra, Kalimantan, Sulawesi, Papua, Jawa) beserta titik-titik petak *Musibah*, *Takdir*, *Tol*, dan *Tilang*.
* `[OPEN QUESTION]` **Database 25 Surat Tanah:** Tabel harga beli tanah, tarif sewa tiap *tier* (`Kosong`, `Subsidi 1`, `Subsidi 2`, `Rumah OKB`), dan biaya pembangunan untuk masing-masing kota.
* `[OPEN QUESTION]` **Database 22 Kartu Musibah & 40 Kartu Takdir:** Teks persis, kode kartu (`M-01` s.d. `M-22`, `T-01` s.d. `T-40`), status simbol *stopwatch*, dan efek mekanis setiap kartu.