# 5.1 Evaluasi ATAM

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T26 – Evaluasi ATAM  
**Status:** Tunda, menunggu draf, peserta, dan tanggal tinjauan

Evaluasi memakai langkah pokok ATAM [7], yaitu menelusuri skenario ke keputusan desain, lalu mencari titik sensitivitas, _trade-off_, dan risiko. Skenarionya adalah QA-01 sampai QA-06, dan keputusannya adalah ADR-001 sampai ADR-006.

- **Peserta tinjauan:** `[belum diisi]`
- **Tanggal tinjauan:** `[belum diisi]`

**Tabel 5.1** Titik sensitivitas dan _trade-off_

| Keputusan | Jenis | Penjelasan | Skenario | Sumber |
|---|---|---|---|---|
| Batas tunggu kunci 3 detik (ADR-003) | Sensitivitas | Batas terlalu pendek menggagalkan pengajuan. Batas terlalu panjang menahan utas server. | QA-02 | Tabel 3.12 |
| Pengaturan utas server (ADR-003) | Sensitivitas | Pengajuan yang antre dapat menghabiskan utas. | QA-01, QA-02 | Tabel 3.13 |
| Jeda _polling_ 30 detik (ADR-004) | Sensitivitas | Jeda menentukan waktu terlama status tampil. | QA-03 | Tabel 3.16 |
| Indeks tanggal dan ruangan (ADR-002) | Sensitivitas | Indeks menentukan kecepatan membaca slot. | QA-01 | Tabel 3.12 |
| Penguncian per slot (ADR-003) | _Trade-off_ | Jadwal tidak bentrok, tetapi permintaan lain dapat melambat. | QA-02 dan QA-01 | Tabel 3.8 |
| Satu aplikasi dan satu basis data (ADR-001, ADR-002) | _Trade-off_ | Slot dan permohonan berada dalam satu transaksi, tetapi seluruh layanan berhenti jika server mati. | QA-02 dan QA-06 | Subbab 3.2, iterasi 1 |
| Aplikasi berlapis (ADR-001) | _Trade-off_ | Bagian aplikasi dapat diubah terpisah, tetapi permintaan melewati lebih banyak lapisan. | QA-05 dan QA-01 | Tabel 4.2 |
| Catatan audit (ADR-006) | _Trade-off_ | Perubahan dapat ditelusuri, tetapi penyimpanan sedikit melambat. | QA-04 dan QA-01 | Tabel 3.14 |

**Tabel 5.2** Risiko arsitektur

| ID | Risiko | Skenario / driver | ADR | Tindak lanjut |
|---|---|---|---|---|
| RS-01 | Pengajuan yang antre menghabiskan utas server | QA-02, QA-01 | ADR-003 | Uji lewat REST API dan tentukan pengaturan utas |
| RS-02 | `[menunggu draf]` | | | |
| RS-03 | Pengguna tidak dapat masuk saat SSO mati | QA-04, CRN-04 | ADR-005 | Tentukan cara masuk saat SSO mati, konfirmasi A-02 |
| RS-04 | `[menunggu draf]` | | | |
| RS-05 | Tahap persetujuan baru masih memerlukan perubahan kode | QA-05 | ADR-006 | Putuskan apakah tahap persetujuan disimpan sebagai data |
| RS-06 | Satu server menjadi titik kegagalan tunggal | QA-06 | ADR-001 | Rancang pemantauan, pencadangan, dan pemulihan |

Tiga temuan berikut belum diberi ID karena mungkin sudah tercakup dalam RS-02 atau RS-04.

- Permohonan yang tidak diputuskan menahan slot tanpa batas waktu (CRN-05, Gambar 4.9).
- Permohonan yang sudah diperiksa laboran tidak dapat dibedakan dari yang belum, karena keduanya berstatus Menunggu (Gambar 4.8).
- Kewenangan Kepala Laboratorium (A-01) belum dikonfirmasi, padahal menentukan data hak akses.

**Tabel 5.3** Analisis skenario kualitas

| Skenario | Keputusan | Hasil analisis | Jenis bukti | Status |
|---|---|---|---|---|
| QA-01 | ADR-002 | Indeks membatasi data yang dibaca. Waktu tampil belum diukur. | Penalaran desain | Sebagian |
| QA-02 | ADR-003 | 0 bentrok pada 120 putaran dengan penguncian (Tabel 5.4). | Pengukuran prototipe | Sebagian |
| QA-03 | ADR-004 | Status tampil paling lama sekitar 32 detik, di bawah target 1 menit. Jeda _polling_ menyumbang 30 detik. Rincian 2 detik sisanya: `[menunggu draf]`. | Perhitungan | Sebagian |
| QA-04 | ADR-005, ADR-006 | Peran diperiksa di server dan perubahan dicatat. Belum diuji. | Penalaran desain | Sebagian |
| QA-05 | ADR-001, ADR-006 | Pemberi persetujuan dapat diganti lewat data. Tahap baru masih mengubah kode. | Penalaran desain | Sebagian |
| QA-06 | Belum ada | Pemantauan, pencadangan, dan pemulihan belum dirancang. | Belum ada | Belum |

Hal yang dinilai aman dalam rancangan adalah kegagalan notifikasi. Notifikasi dikirim setelah transaksi selesai, sehingga kegagalannya tidak membatalkan peminjaman (ADR-005, Gambar 4.7).

Evaluasi ini masih terbatas. Hanya QA-02 yang memiliki hasil pengukuran, dan pengukuran itu belum lewat REST API. Skenario lain dinilai dari rancangan atau perhitungan.
