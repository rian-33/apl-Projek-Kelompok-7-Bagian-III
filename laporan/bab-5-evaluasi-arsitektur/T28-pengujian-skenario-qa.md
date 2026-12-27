# 5.1 Pengujian skenario kualitas

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T28 – Pengujian aktual skenario QA  
**Status:** Tunda, menunggu persetujuan dan berkas uji pertama dari Rendi

Pengujian mengikuti urutan evaluasi pada T05, yaitu QA-02, QA-01, lalu QA-03. Yang sudah diuji baru penguncian slot untuk QA-02 pada prototipe basis data. Pengujiannya dilakukan dua kali.

## Cara uji QA-02

**Uji pertama** dijalankan Rendi Pratama di laptopnya pada 24 Desember 2026, dengan skrip Python, paket `pymysql`, dan MariaDB 11.4.8. Hasil-1 sampai hasil-3 memakai pengaturan utas bawaan, hasil-4 sampai hasil-6 memakai satu utas per koneksi, sedangkan hasil-7 dan hasil-8 adalah pengulangan. Skrip dan berkas hasilnya belum ada di repository, sehingga angkanya diambil dari BAB VI.

**Uji ulang** dijalankan lewat Claude Code di mesin Linux cloud (4 CPU) pada 27 Desember 2026 atas permintaan penulis. Skripnya ditulis baru, dengan MariaDB 11.4.8 dan `pymysql` 1.2.4. Pada setiap putaran, 100 pengajuan dikirim bersamaan ke satu slot kosong. Setiap pengajuan mengikuti ADR-003, yaitu mengunci slot, memeriksa status, lalu menyimpan slot, permohonan, dan audit dalam satu transaksi. Batas tunggu kuncinya 3 detik. Putaran dinyatakan bentrok jika lebih dari satu permohonan tersimpan pada slot itu.

Uji ulang juga dijalankan tanpa penguncian sebagai pembanding. Skrip dan seluruh hasilnya ada di [bukti-evaluasi/qa-02-ulang/](../../bukti-evaluasi/qa-02-ulang/).

**Tabel 5.4** Hasil uji QA-02

| Uji | Pengaturan utas | Putaran | Bentrok | Tepat 1 diterima, 99 ditolak | Batas tunggu terlewati |
|---|---|---:|---:|---:|---:|
| Pertama, dengan penguncian | Bawaan dan satu utas per koneksi | 120 | 0 | Tidak tercatat | 3 |
| Ulang, dengan penguncian | Satu utas per koneksi | 120 | 0 | 120 | 0 |
| Ulang, dengan penguncian | Kumpulan utas (_thread pool_) | 120 | 0 | 120 | 0 |
| Ulang, tanpa penguncian | Keduanya, masing-masing 20 putaran | 40 | 40 | 0 | 0 |

Dengan penguncian, tidak ada jadwal yang bentrok pada kedua uji. Pada uji ulang, semua 240 putaran juga memenuhi target 1 diterima dan 99 ditolak. Tanpa penguncian, semua putaran bentrok, dengan 13 sampai 100 permohonan tersimpan pada satu slot. Perbandingan ini menunjukkan bahwa bentrok dicegah oleh penguncian (ADR-003).

Batas tunggu yang terlewati pada uji pertama tidak muncul pada uji ulang. Pengajuan terlama pada uji ulang dengan penguncian hanya 0,063 detik. Perbedaan komputer, sistem operasi, dan skrip dapat memengaruhi hasil ini, sehingga risiko antrean (CRN-02, RS-01) tetap dicatat.

## Batas pengujian

- Yang diuji adalah penguncian di basis data, belum lewat REST API. Target QA-02 belum terbukti untuk sistem utuh.
- Klien dan basis data berada di satu mesin, sehingga tidak ada jeda jaringan. Waktunya tidak mewakili server dan jaringan kampus.
- Setiap putaran hanya memakai satu slot. Pengajuan ke banyak slot sekaligus belum diuji.
- Hasil ini mendukung rancangan, tetapi bukan jaminan untuk semua kondisi.

## Rencana uji berikutnya

Target dan cara ukur berikut diambil dari T04. Semuanya rencana, bukan hasil pengukuran.

| Skenario | Rencana uji | Target | Data yang dicatat |
|---|---|---|---|
| QA-02 | 100 pengajuan serentak pada satu slot lewat REST API | 1 diterima, 99 ditolak, 0 bentrok | Respons setiap pengajuan dan data yang tersimpan |
| QA-01 | 300 pengguna simulasi membuka halaman ketersediaan | Minimal 95% permintaan tampil dalam maksimal 2 detik | Waktu respons dan jumlah galat |
| QA-03 | Putuskan permohonan, lalu amati halaman status | Status terlihat maksimal 1 menit | Selisih waktu keputusan dan waktu tampil |

BAB III juga menyebut QA-04 (hak akses), QA-05 (perubahan aturan), dan QA-06 (ketersediaan layanan). Ketiganya belum memiliki skenario dan target pada T04. Rencana awalnya adalah menjalankan 20 skenario akses untuk QA-04 (Tabel 3.19) dan mengganti pemberi persetujuan tanpa mengubah kode untuk QA-05. QA-06 baru dapat diuji setelah cadangan dan pemantauan dirancang.
