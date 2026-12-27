# 4.1.3 Pemetaan 4+1 view dan 4.3 Alokasi cloud

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T25 – 4+1 view dan pemetaan cloud  
**Status:** Selesai

## 4.1.3 Pemetaan 4+1 view

Model 4+1 view [9] melihat arsitektur dari empat sudut pandang yang diikat oleh skenario.

**Tabel 4.1** Pemetaan 4+1 view

| View | Pertanyaan yang dijawab | Gambar | Pembaca utama |
|---|---|---|---|
| Logical | Apa saja kelas dan tanggung jawabnya? | 4.4, 4.9, 4.13, 4.14, 4.15 | Perancang dan pengembang |
| Process | Bagaimana urutan kerja saat dijalankan? | 4.7, 4.8 | Pengembang dan penguji |
| Development | Bagaimana kode disusun? | 4.5, 4.6, 4.12 | Pengembang |
| Physical | Di mana perangkat lunak dipasang? | 4.10, 4.11 | Pengelola server |
| Skenario (+1) | Fungsi apa yang mengikat keempat view? | 4.3 (UC-01 sampai UC-06) | Semua stakeholder |

Sebagai contoh, UC-02 dijalankan oleh LayananPeminjaman (logical), mengikuti urutan pada Gambar 4.7 (process), berada di package aplikasi (development), dan dijalankan di server aplikasi (physical).

## 4.3 Alokasi cloud

Alokasi berikut adalah usulan. Penyedia cloud belum dipilih.

**Tabel 4.3** Alokasi elemen ke layanan cloud

| Elemen | Jenis layanan | Alasan | Catatan |
|---|---|---|---|
| Aplikasi (presentasi, aplikasi, akses data, integrasi) | Satu mesin virtual (IaaS) | Satu aplikasi sesuai kapasitas tim (CON-04) | Kapasitas ditambah untuk seluruh aplikasi |
| Basis data relasional | Mesin virtual terpisah atau basis data terkelola | Transaksi ACID dan penguncian baris (QA-02) | Pengaturan penguncian perlu diuji ulang |
| Akses pengguna | Nama domain dan sertifikat TLS | Akses peramban lewat HTTPS (CON-03) | |
| SIAKAD/SSO dan gateway notifikasi | Sistem luar | Sudah dikelola pihak lain (asumsi) | Antarmuka belum dikonfirmasi (A-02) |

Pencadangan, pemantauan, dan pemulihan belum dirancang (QA-06). Waktu tampil pada 300 pengguna bersamaan (QA-01) juga belum diuji, sehingga ukuran mesin virtual belum dapat ditentukan.
