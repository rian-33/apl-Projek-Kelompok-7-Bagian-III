# 5.1 Evaluasi ATAM

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T26 – Evaluasi ATAM  
**Status:** Tunda, menunggu tinjauan kelompok serta isi RS-02 dan RS-04

Evaluasi memakai langkah pokok ATAM [7], yaitu menelusuri skenario ke keputusan desain, lalu mencari titik sensitivitas, _trade-off_, dan risiko. Skenario diperiksa menurut prioritas pada utility tree (Gambar 2.1), yaitu QA-02 (H/H), QA-01 (H/M), lalu QA-03 (M/L).

Evaluasi ini berupa telaah dokumen terhadap BAB II sampai BAB IV dan ADR. Tinjauan bersama kelompok atau stakeholder belum tercatat, sehingga peserta dan tanggalnya tidak dicantumkan. ID driver mengikuti BAB II. Tanda * berarti driver hanya disebut di BAB III.

**Tabel 5.1** Titik sensitivitas dan _trade-off_

| Keputusan | Jenis | Penjelasan | Skenario |
|---|---|---|---|
| Batas tunggu kunci 3 detik (ADR-003) | Sensitivitas | Batas terlalu pendek menggagalkan pengajuan. Batas terlalu panjang menahan utas server. | QA-02 |
| Pengaturan utas server (ADR-003) | Sensitivitas | Pengajuan yang antre dapat menghabiskan utas (CRN-02). | QA-02, QA-01 |
| Indeks tanggal dan ruangan (ADR-002) | Sensitivitas | Indeks menentukan kecepatan membaca slot. | QA-01 |
| Jeda _polling_ 30 detik (ADR-004) | Sensitivitas | Jeda menentukan waktu terlama status tampil. | QA-03 |
| Penguncian per slot (ADR-003) | _Trade-off_ | Jadwal tidak bentrok, tetapi permintaan lain dapat melambat. | QA-02 dan QA-01 |
| Satu aplikasi dan satu basis data (ADR-001, ADR-002) | _Trade-off_ | Slot dan permohonan berada dalam satu transaksi, tetapi seluruh layanan berhenti jika server mati (CRN-03). | QA-02 dan QA-06* |
| Aplikasi berlapis (ADR-001) | _Trade-off_ | Bagian aplikasi dapat diubah terpisah, tetapi permintaan melewati lebih banyak lapisan. | QA-05* dan QA-01 |
| Catatan audit (ADR-006) | _Trade-off_ | Perubahan dapat ditelusuri, tetapi penyimpanan sedikit melambat. | QA-04* dan QA-01 |

**Tabel 5.2** Risiko arsitektur

| ID | Risiko | Driver | ADR | Tindak lanjut |
|---|---|---|---|---|
| RS-01 | Pengajuan yang antre menghabiskan utas server | QA-02, QA-01, CRN-02 | ADR-003 | Uji lewat REST API dan tentukan pengaturan utas |
| RS-03 | Pengguna tidak dapat masuk saat SSO mati | QA-04* | ADR-005 | Tentukan cara masuk saat SSO mati, konfirmasi A-02 |
| RS-05 | Tahap persetujuan baru masih memerlukan perubahan kode | QA-05* | ADR-006 | Putuskan apakah tahap persetujuan disimpan sebagai data |
| RS-06 | Satu server aplikasi dan satu server basis data menjadi titik kegagalan tunggal (Gambar 4.10) | CRN-03, QA-06* | ADR-001 | Rancang pemantauan, pencadangan, dan pemulihan |

RS-02 dan RS-04 tidak dimuat karena uraiannya hanya ada pada draf laporan dan belum tersedia di repository. Kedua nomor itu tidak dipakai untuk risiko lain. Evaluasi ini juga menemukan empat hal berikut, yang belum diberi ID karena mungkin sudah tercakup di sana.

| Temuan | Dasar | Tindak lanjut |
|---|---|---|
| Permohonan yang tidak diputuskan menahan slot tanpa batas waktu | Gambar 4.9, ADR-004 | Tentukan batas waktu status Menunggu |
| Permohonan yang sudah diperiksa laboran tidak dapat dibedakan dari yang belum | Gambar 4.8, Tabel 3.19 | Tambahkan penanda pemeriksaan atau status baru |
| Kewenangan Kepala Laboratorium belum dikonfirmasi, padahal menentukan data hak akses | A-01, ADR-006 | Konfirmasi kepada Kepala Laboratorium |
| Aturan peminjaman (UC-04) belum memiliki skenario uji | CRN-04 | Susun skenario setelah isi aturan ditetapkan |

**Tabel 5.3** Analisis skenario kualitas

| Skenario | Target | Keputusan | Hasil analisis | Jenis bukti | Status |
|---|---|---|---|---|---|
| QA-02 | 1 diterima, 99 ditolak, 0 bentrok | ADR-003 | Target tercapai pada 240 putaran uji ulang prototipe, dan uji pertama juga tanpa bentrok (Tabel 5.4). Uji lewat REST API belum dilakukan. | Pengukuran prototipe | Sebagian |
| QA-01 | 95% permintaan tampil dalam maksimal 2 detik | ADR-002 | Indeks membatasi data yang dibaca. Waktu tampil belum diukur. | Penalaran desain | Sebagian |
| QA-03 | Status terlihat maksimal 1 menit | ADR-004 | Paling lama sekitar 32 detik, yaitu jeda _polling_ 30 detik ditambah waktu tampil. Waktu tampil 2 detik diasumsikan sama dengan target QA-01. | Perhitungan | Sebagian |

Kegagalan notifikasi dinilai aman. Notifikasi dikirim setelah transaksi selesai, sehingga kegagalannya tidak membatalkan peminjaman (ADR-005, Gambar 4.7).

Hak akses (QA-04*) dan perubahan aturan (QA-05*) sudah dirancang pada ADR-005 dan ADR-006, tetapi belum memiliki target pada T04. Ketersediaan layanan (QA-06*) belum dirancang. Karena itu, ketiganya tidak dinilai pada Tabel 5.3.
