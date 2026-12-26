# 3.2 Catatan iterasi 3

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T09 – Iterasi ADD 3  
**Status:** Selesai

Tanggal: 26 Desember 2026. Rujukan: hasil iterasi 2 pada Gambar 3.2.

## Langkah 2. Tujuan iterasi dan driver terpilih

**Tabel 3.14** Tujuan dan driver iterasi 3

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Merancang alur persetujuan, status, hak akses, dan sambungan ke sistem luar. |
| ID driver dan alasan pemilihan | UC-03, UC-04, dan UC-05 melanjutkan alur pengajuan. QA-03, QA-04, dan QA-05 menyangkut status, kewenangan, dan aturan. CON-02 dan CRN-04 menyangkut izin pengelola dan sistem luar. Catatan audit (QA-04) sedikit memperlambat setiap perubahan. |

## Langkah 3. Elemen yang disempurnakan

**Tabel 3.15** Elemen yang disempurnakan pada iterasi 3

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| LayananPeminjaman | Dapat menyimpan pengajuan, tetapi belum dapat memutuskannya (UC-03, CON-02). |
| Lapisan aplikasi | Belum ada layanan status, akses, dan kebijakan (UC-04, UC-05, QA-03, QA-04, QA-05). |
| Lapisan integrasi | Belum ada antarmuka ke SIAKAD/SSO dan gateway notifikasi (QA-04, CRN-04). |

## Langkah 4. Konsep desain dan alternatif

**Tabel 3.16** Alternatif konsep iterasi 3

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| UC-03, CON-02 | Pola State | Aturan status terkumpul di kelas status | Jumlah kelas bertambah | Dipilih |
| UC-03, CON-02 | Percabangan _if-else_ | Kode lebih singkat | Aturan ditulis berulang | Tidak |
| UC-04, QA-03 | _Polling_ 30 detik | Sederhana dan masih di bawah target 1 menit | Ada permintaan berkala ke server | Dipilih |
| UC-04, QA-03 | WebSocket | Status tampil lebih cepat | Server menjaga koneksi setiap pengguna | Tidak |
| QA-04 | Peran diperiksa di lapisan aplikasi | Tidak dapat dilewati lewat REST API | Setiap layanan harus memanggil pemeriksaan | Dipilih |
| QA-04 | Peran diperiksa di antarmuka saja | Pekerjaan di server lebih sedikit | Dapat dilewati dengan permintaan langsung | Tidak |
| UC-05, QA-05 | Peran dan tindakan disimpan sebagai data | Pemberi persetujuan diganti tanpa mengubah kode | Data peran harus dikelola | Dipilih |
| UC-05, QA-05 | Peran ditulis di kode | Tidak perlu halaman pengaturan | Perubahan memerlukan pemasangan ulang | Tidak |
| CRN-04 | Adapter | Perubahan sistem luar tidak menyebar ke layanan | Ada kelas tambahan untuk setiap sistem luar | Dipilih |
| CRN-04 | Panggilan langsung | Kode lebih singkat | Kode layanan ikut berubah jika sistem luar berubah | Tidak |

Semua pilihan memakai struktur yang sudah ada, jadi tidak ada server tambahan. Notifikasi dikirim setelah transaksi selesai, sehingga kegagalannya tidak membatalkan peminjaman. Kewenangan Kepala Laboratorium (A-01) dan antarmuka SIAKAD/SSO (A-02) masih berupa asumsi.

## Langkah 5. Instans elemen, tanggung jawab dan antarmuka

**Tabel 3.17** Elemen dan antarmuka iterasi 3

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| LayananPeminjaman | Memutuskan permohonan | `putuskan(id, keputusan)` |
| LayananStatus | Menampilkan status permohonan | `ambilStatus(nim): List<Permohonan>` |
| LayananAutentikasi | Mengenali pengguna dan memeriksa perannya | `masuk(token): Pengguna`, `periksaAkses(pengguna, tindakan): Boolean` |
| LayananKebijakan | Mengatur jadwal, hak akses, dan aturan penggunaan | `aturJadwal(slot)`, `aturHakAkses(hak)`, `simpanAturan(aturan)`, `lihatAturan()` |
| KebijakanRepository | Menyimpan hak akses dan aturan penggunaan | `cariHakAkses(peran)`, `simpanHakAkses(hak)`, `cariAturan()`, `simpanAturan(aturan)` |
| Permohonan, StatusPermohonan | Menjaga aturan status | `setujui()`, `tolak(alasan)`, `labelStatus()` |
| AuditRepository | Menambah catatan audit | `catat(pelaku, tindakan, hasil)` |
| PenyediaIdentitas | Memeriksa identitas pengguna | `verifikasi(token): Pengguna` |
| PengirimNotifikasi | Mengirim pemberitahuan | `kirim(nim, pesan): Boolean` |

## Langkah 6. Sketsa view dan keputusan desain

![Gambar 3.3 Sketsa hasil iterasi 3](../../diagram/bab-3-iterasi-add/gambar-3.3-sketsa-iterasi-3.svg)

**Gambar 3.3** Sketsa hasil iterasi 3. Driver: UC-03, UC-04, UC-05, QA-04, CRN-04

**Tabel 3.18** Keputusan desain iterasi 3

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| State dan _polling_ (permohonan dan halaman status) | UC-03, UC-04, QA-03, CON-02 | Hanya permohonan Menunggu yang dapat diputuskan | ADR-004 |
| Adapter (lapisan integrasi) | CRN-04, QA-04 | Antarmuka luar masih asumsi (A-02) | ADR-005 |
| Pemeriksaan peran dan catatan audit (lapisan aplikasi) | UC-05, QA-04, QA-05, CON-02 | Pembagian peran mengikuti A-01 | ADR-006 |

## Langkah 7. Analisis dan tinjauan

**Tabel 3.19** Tinjauan driver iterasi 3

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| UC-03, CON-02 | Sebagian | Permohonan diputuskan lewat kelas status (ADR-004) | Pemeriksaan oleh laboran belum memiliki status sendiri, dan A-01 perlu dikonfirmasi |
| UC-04, QA-03 | Sebagian | Perhitungan 32 detik (Tabel 5.3) | Ukur waktu status tampil |
| UC-05, QA-05 | Sebagian | Pemberi persetujuan dapat diganti lewat data (ADR-006) | Tahap persetujuan baru masih memerlukan perubahan kode (RS-05) |
| QA-04 | Sebagian | Peran diperiksa dan perubahan dicatat (ADR-006) | Uji 20 skenario akses |
| CRN-04 | Sebagian | Gangguan notifikasi tidak membatalkan peminjaman | SSO mati belum ditangani (RS-03) |
| QA-06, CRN-05 | Belum | Belum dibahas | Diusulkan untuk iterasi berikutnya |
