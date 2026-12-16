# WNI Simulator Digital (WNID)
## Project Knowledge Brief untuk Diskusi dan Handoff AI

**Versi:** 1.0  
**Tanggal:** 16 Desember 2026  
**Cakupan:** WNID orisinal saja. Dokumen ini tidak mencakup WNID_OPENCODE, konfigurasi OpenCode, agent OpenCode, atau hasil kerja yang khusus dibuat di workspace clone tersebut.

## 1. Tujuan dokumen

Brief ini memberi AI lain konteks awal untuk membantu diskusi, analisis, perancangan, dan pengembangan WNID. Ini bukan GDD, FSD, atau rulebook final.

AI penerima wajib:
- Memisahkan keputusan pemilik proyek, fakta dari sumber resmi, usulan, asumsi, dan pertanyaan terbuka.
- Tidak mengarang aturan permainan yang belum diverifikasi.
- Menjelaskan alasan, alternatif, risiko, kompleksitas, dan biaya dari rekomendasi.
- Tidak menganggap saran AI sebelumnya sebagai keputusan pemilik proyek.
- Tidak mencampur WNID dengan ACP atau WNID_OPENCODE.

## 2. Ringkasan proyek

WNID adalah proyek untuk membawa permainan papan fisik **WNI Simulator** ke bentuk digital dengan mempertahankan identitas dan mekanisme permainan aslinya.

Tujuan produk:
- Menghadirkan pengalaman bermain WNI Simulator secara digital.
- Mendukung permainan bersama 3–6 pemain melalui jaringan lokal.
- Menampilkan papan, pion/token, dadu, kartu, uang, aset/properti, dan proses permainan secara digital.
- Mengelola giliran, pergerakan, transaksi, dan validasi permainan berdasarkan aturan yang telah diverifikasi.
- Dapat diakses melalui browser PC dan perangkat mobile.

Prinsip utama: **digitalisasi harus mengikuti permainan fisik, bukan menciptakan permainan baru yang hanya memakai nama WNI Simulator.**

WNID terpisah dari ACP. Keduanya tidak boleh mencampur kebutuhan, dokumen, maupun keputusan.

## 3. Keputusan dan batasan yang sudah disepakati

| ID | Area | Keputusan/kesepakatan | Status |
|---|---|---|---|
| D-01 | Identitas | Adaptasi digital permainan papan fisik WNI Simulator; pertahankan identitas gameplay asli. | Disepakati |
| D-02 | Pemain | Target awal 3–6 pemain. | Disepakati |
| D-03 | Multiplayer | Multiplayer lokal melalui Wi-Fi/LAN yang sama. | Disepakati |
| D-04 | Platform awal | Browser, responsif untuk PC dan mobile. | Disepakati |
| D-05 | Platform lanjutan | Android setelah versi browser. | Arah disepakati |
| D-06 | Visual | Papan 3D, perspektif isometrik, gaya klasik. | Disepakati |
| D-07 | Kamera | Tidak terkunci pada satu sudut; mendukung pan dan zoom in/out. | Disepakati |
| D-08 | Biaya awal | Tidak ingin mengeluarkan biaya hosting/server pada tahap awal; prioritaskan pengujian lokal dan opsi gratis. | Batasan tegas |
| D-09 | Ketergantungan | Desain awal tidak boleh bergantung pada internet/cloud untuk menjalankan permainan LAN lokal. | Arah disepakati |
| D-10 | Akurasi aturan | Jangan membuat atau mengasumsikan aturan yang belum didukung bukti resmi. | Batasan tegas |
| D-11 | Referensi | Papan, rulebook, player guide, kartu, dan komponen fisik menjadi sumber utama reverse engineering. | Disepakati |
| D-12 | Pemisahan proyek | WNID terpisah dari ACP. | Batasan tegas |

### Catatan host/server

Host lokal pernah dibahas, termasuk opsi salah satu perangkat pemain menjadi host atau memakai perangkat host khusus. Pilihan finalnya belum dipastikan. Jangan mengasumsikan server cloud diperlukan.

## 4. Cakupan pengalaman bermain

Komponen/fungsi yang pernah dibahas sebagai cakupan digitalisasi:
- Papan permainan digital.
- Pion/token pemain.
- Dadu.
- Kartu kejadian/peristiwa.
- Uang atau saldo pemain.
- Aset/properti.
- Pergerakan pemain.
- Sistem giliran.
- Transaksi.
- Validasi kondisi permainan, termasuk menang/kalah jika memang diatur rulebook.

Daftar ini adalah cakupan produk, **bukan spesifikasi final** cara kerja masing-masing komponen.

## 5. Multiplayer dan sesi permainan

Arah kebutuhan:
- 3–6 pemain dalam satu sesi.
- Terhubung melalui Wi-Fi/LAN yang sama.
- Permainan lokal tidak mensyaratkan layanan internet/cloud.
- Sesi permainan perlu dapat disimpan dan dilanjutkan.
- Pemain yang terputus perlu memiliki mekanisme untuk bergabung kembali.

Detail yang masih perlu spesifikasi:
- Host juga bermain atau host khusus.
- Pemulihan sesi jika host terputus.
- Identifikasi pemain saat masuk kembali.
- Perilaku jika pemain terputus ketika gilirannya aktif atau ketika bukan gilirannya.
- Pengambilalihan kendali pemain/perangkat yang terputus.

Jangan menetapkan timeout, takeover, reconnect, atau penggantian pemain tanpa keputusan yang jelas.

## 6. Platform dan teknologi

Target platform:
1. Tahap awal: web browser PC/mobile dengan layout responsif.
2. Tahap berikutnya: Android.

Teknologi yang pernah diusulkan dalam diskusi awal:
- React + TypeScript untuk antarmuka.
- Phaser.js untuk tampilan/interaksi game.
- Node.js untuk server.
- Socket.IO untuk komunikasi multiplayer.
- SQLite untuk penyimpanan lokal.

**Status teknologi: usulan, belum menjadi arsitektur final.** Jangan menganggap daftar ini wajib dipakai. Evaluasi berdasarkan kebutuhan papan 3D, multiplayer LAN, performa perangkat, maintainability, dan biaya. Perspektif visual 3D isometrik dengan pan/zoom adalah keputusan pengalaman visual, sedangkan library/engine untuk mewujudkannya masih dapat dievaluasi.

## 7. Sumber kebenaran aturan permainan

Prioritas sumber:
1. Rulebook resmi/fisik WNI Simulator.
2. Player guide/panduan pemain resmi.
3. Foto papan permainan fisik.
4. Foto kartu dan komponen fisik.
5. Klarifikasi pemilik proyek jika sumber tidak cukup atau bertentangan.

AI tidak boleh menyimpulkan aturan hanya dari nama file, nama kota, gambar yang tidak terbaca jelas, atau kebiasaan permainan papan lain.

Untuk setiap aturan yang diekstrak, catat:
- Pernyataan aturan.
- Sumber dan lokasi bukti (nama foto, halaman, bagian, atau kartu).
- Tingkat keterbacaan/kejelasan bukti.
- Kategori: fakta eksplisit, interpretasi, atau pertanyaan terbuka.
- Konflik dengan sumber lain.

Kategori informasi:
- **Terverifikasi:** tertulis/terlihat jelas pada sumber resmi.
- **Interpretasi:** penafsiran masuk akal, tetapi tidak dinyatakan eksplisit.
- **Asumsi:** dugaan sementara tanpa bukti cukup.
- **Belum diketahui:** belum dapat ditentukan.
- **Konflik sumber:** dua sumber tampak memberikan informasi berbeda.

Interpretasi dan asumsi tidak boleh diubah menjadi aturan resmi tanpa validasi.

## 8. Area aturan yang perlu diekstrak

Ini adalah agenda analisis, bukan aturan yang sudah diketahui:
1. Persiapan permainan dan penentuan pemain.
2. Kondisi awal setiap pemain.
3. Urutan giliran dan siklus satu giliran.
4. Pelemparan dadu dan pergerakan pion.
5. Urutan dan hubungan antarpetak.
6. Fungsi setiap petak khusus.
7. Kepemilikan, pembelian, peningkatan, atau pengelolaan aset/properti jika tersedia.
8. Penghasilan, pembayaran, biaya, denda, pajak, dan transaksi.
9. Efek setiap jenis kartu dan kapan kartu digunakan.
10. Kondisi khusus seperti penahanan atau bebas jika memang ada.
11. Kondisi bangkrut/keluar permainan jika memang ada.
12. Kondisi akhir permainan dan penentuan pemenang.
13. Durasi, aturan seri, dan house rules jika ada.

Setiap butir memerlukan bukti atau keputusan eksplisit. Jangan mengisi detail berdasarkan asumsi.

## 9. Tahapan pengembangan yang pernah dibahas

### Tahap 1: Reverse engineering dan validasi aturan
Inventarisasi komponen; pahami papan dan urutan petak; ekstrak rulebook/player guide; inventarisasi kartu dan efeknya; petakan uang, aset, transaksi; catat konflik dan pertanyaan terbuka.

### Tahap 2: Perancangan game
Susun GDD; tetapkan model data; definisikan state dan lifecycle permainan; rancang arsitektur multiplayer lokal; rancang penyimpanan/pemulihan sesi; tetapkan kebutuhan UI/UX.

### Tahap 3: Prototype papan dan interaksi
Buat representasi papan; implementasikan kamera pan/zoom; tampilkan pion dan pergerakannya; validasi skala, keterbacaan, dan pengalaman PC/mobile.

### Tahap 4: Game engine dan gameplay
Implementasikan aturan yang telah disetujui; integrasikan dadu, giliran, kartu, uang, aset, transaksi; uji rules engine terpisah dari UI; integrasikan multiplayer LAN.

### Tahap 5: Pengujian dan penyempurnaan
Uji aturan terhadap sumber fisik; uji multiplayer dan kondisi koneksi terputus; uji penyimpanan/pemulihan sesi; uji browser PC/mobile; siapkan jalur Android.

Ini rencana konseptual, bukan bukti bahwa tahapan telah selesai atau menjadi baseline jadwal final.

## 10. Hal yang belum diputuskan

### Produk dan gameplay
- Apakah ada mode solo/bot atau hanya multiplayer manusia?
- Apakah ada batas waktu permainan?
- Apa kondisi kemenangan/kekalahan resmi?
- Apakah ada variasi mode atau house rules?
- Apakah aturan fisik direplikasi apa adanya atau ada penyesuaian digital? Penyesuaian harus disetujui dan didokumentasikan.

### Multiplayer
- Host ikut bermain atau host khusus?
- Apa yang terjadi jika host terputus?
- Apa yang terjadi jika pemain terputus saat gilirannya aktif?
- Apa yang terjadi jika pemain terputus di luar gilirannya?
- Bagaimana identitas divalidasi saat pemain bergabung kembali?
- Apakah pemain pengganti/bot diperbolehkan?

### Teknis
- Teknologi final untuk rendering papan 3D.
- Pilihan backend/server lokal.
- Mekanisme host discovery di LAN.
- Format penyimpanan dan pemulihan sesi.
- Spesifikasi minimum perangkat.
- Strategi packaging Android.

### Visual dan aset
- Tingkat kemiripan visual dengan papan fisik.
- Aset dibuat ulang atau menggunakan aset yang memiliki izin.
- Standar resolusi, orientasi, dan layout layar mobile.

## 11. Batasan biaya dan operasional

- Jangan mengasumsikan tersedia anggaran hosting/server.
- Jangan merekomendasikan layanan berbayar sebagai prasyarat awal.
- Prioritaskan local development, local testing, dan free tier selama memadai.
- Rekomendasi yang berpotensi menimbulkan biaya harus menjelaskan biaya dan ketergantungannya.
- Jangan mengaktifkan layanan, membuat langganan, atau mengeluarkan biaya tanpa persetujuan pemilik proyek.

## 12. Panduan untuk AI penerima

AI adalah partner analisis dan diskusi, bukan pemilik keputusan.

1. Baca brief sebelum memberi saran.
2. Jelaskan apakah jawaban berasal dari keputusan proyek, fakta materi resmi, pengetahuan umum, atau rekomendasi AI.
3. Jika ada beberapa opsi, bandingkan manfaat, risiko, kompleksitas, biaya, dan konsekuensi jangka panjang.
4. Tunjukkan konflik/celah informasi, jangan menutupinya dengan asumsi.
5. Ajukan pertanyaan yang paling menentukan terlebih dahulu.
6. Jangan mengubah keputusan tanpa persetujuan eksplisit pemilik proyek.
7. Jangan mengklaim membaca file/foto lokal yang tidak diberikan.
8. Jangan menyebut aturan sebagai resmi tanpa sumber.
9. Jangan mencampur konteks WNID dengan ACP atau WNID_OPENCODE.
10. Cantumkan status informasi dan sumber pada dokumen turunan.

Label yang disarankan:
- `[DECIDED]` keputusan pemilik proyek.
- `[VERIFIED]` fakta didukung materi resmi.
- `[PROPOSAL]` usulan belum disetujui.
- `[ASSUMPTION]` asumsi sementara.
- `[OPEN QUESTION]` pertanyaan belum terjawab.
- `[CONFLICT]` informasi bertentangan.
- `[RISK]` risiko.
- `[NEEDS OWNER APPROVAL]` perlu persetujuan pemilik proyek.

## 13. Ringkasan singkat

WNID adalah proyek digitalisasi permainan papan fisik WNI Simulator. Target awalnya 3–6 pemain melalui Wi-Fi/LAN lokal, dimulai dari browser PC/mobile responsif dan diarahkan ke Android. Pengalaman papan yang dipilih adalah 3D isometrik bergaya klasik dengan kamera pan dan zoom.

Proyek harus dapat dimulai dan diuji tanpa biaya hosting/server eksternal, serta tidak bergantung pada cloud/internet untuk permainan LAN. Papan, rulebook, player guide, kartu, dan komponen fisik adalah sumber utama rekonstruksi aturan. Aturan yang belum terbukti tidak boleh dikarang. Penyimpanan/pemulihan sesi dan kemampuan pemain bergabung kembali termasuk arah kebutuhan, tetapi detail perilakunya masih harus dispesifikasikan.

React, TypeScript, Phaser.js, Node.js, Socket.IO, dan SQLite pernah diusulkan dalam diskusi awal, tetapi belum menjadi arsitektur final. Prioritas konseptual adalah validasi aturan dan komponen, perancangan game, prototype papan, implementasi gameplay/multiplayer, lalu pengujian.

**Keputusan akhir tetap berada pada pemilik proyek.**

## 14. Prompt untuk AI penerima

Saya sedang mengembangkan proyek WNI Simulator Digital (WNID). Gunakan dokumen ini sebagai konteks awal.

1. Rangkum pemahamanmu tentang tujuan, ruang lingkup, keputusan, batasan, dan hal yang belum diputuskan.
2. Tunjukkan keputusan yang bertentangan atau informasi yang belum cukup.
3. Jangan menganggap proposal teknologi atau asumsi gameplay sebagai keputusan final.
4. Jangan menciptakan aturan WNI Simulator tanpa bukti materi resmi.
5. Bantu saya mendiskusikan langkah pengembangan berikutnya secara kritis dan praktis.
6. Untuk setiap rekomendasi, jelaskan alasan, alternatif, risiko, dampak biaya, dan keputusan yang perlu saya ambil.
7. Pisahkan fakta, keputusan, usulan, dan pertanyaan terbuka.

Mulailah dengan menyampaikan pemahamanmu dan daftar pertanyaan paling penting sebelum desain teknis dan implementasi dilanjutkan.
