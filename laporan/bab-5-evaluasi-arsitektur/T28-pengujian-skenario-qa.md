# 5.1 Pengujian skenario kualitas

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T28 – Pengujian aktual skenario QA  
**Status:** Selesai

Pengujian mengikuti urutan evaluasi pada T05, yaitu QA-02, QA-01, lalu QA-03. Yang sudah diuji baru penguncian slot untuk QA-02 pada prototipe basis data. Pengujiannya dilakukan dua kali.

## Cara uji QA-02

Dalam satu putaran, 100 pengajuan dikirim serentak ke satu slot kosong, dengan batas tunggu kunci 3 detik. Slot dan permohonan disimpan dalam satu transaksi sesuai ADR-003. Setelah itu, jumlah permohonan dihitung langsung dari basis data. Sebagai pembanding, uji yang sama dijalankan tanpa penguncian. Kedua uji memakai MariaDB 11.4.8, dengan klien dan server pada satu komputer.

**Uji pertama** dijalankan Rendi Pratama di laptopnya (Windows 11) pada 24 Desember 2026. Hasil-1 sampai hasil-3 memakai pengaturan utas bawaan, sedangkan hasil-4 sampai hasil-6 memakai satu utas per koneksi. Setiap uji terdiri dari 20 putaran. Hasil-7 dan hasil-8 adalah pengulangan dan hasilnya sejalan, sehingga tidak dimasukkan ke tabel. Skrip dan hasil mentahnya ada di [bukti-evaluasi/qa-02/](../../bukti-evaluasi/qa-02/).

**Uji ulang** dijalankan lewat Claude Code di mesin Linux cloud pada 27 Desember 2026 atas permintaan penulis, dengan skrip yang ditulis baru. Skrip dan hasilnya ada di [bukti-evaluasi/qa-02-ulang/](../../bukti-evaluasi/qa-02-ulang/).

**Tabel 5.4** Hasil uji prototipe QA-02

| Pengujian | Bentrok | Putaran sesuai target | Melewati batas tunggu | Waktu terlama |
|---|---:|---:|---:|---:|
| **Uji pertama, Windows** | | | | |
| Dengan penguncian, utas bawaan | 0 | 57 dari 60 | 17 dari 6.000 pengajuan | 3.190,7 milidetik |
| Dengan penguncian, satu utas per koneksi | 0 | 60 dari 60 | 0 | 35,2 milidetik |
| Tanpa penguncian, utas bawaan | 4.746 | 0 dari 60 | 0 | 186,0 milidetik |
| Tanpa penguncian, satu utas per koneksi | 4.684 | 0 dari 60 | 0 | 206,0 milidetik |
| **Uji ulang, Linux** | | | | |
| Dengan penguncian, kumpulan utas | 0 | 120 dari 120 | 0 | 63,0 milidetik |
| Dengan penguncian, satu utas per koneksi | 0 | 120 dari 120 | 0 | 52,8 milidetik |
| Tanpa penguncian, kedua pengaturan | 3.334 | 0 dari 40 | 0 | 116,9 milidetik |

Bentrok dihitung dari jumlah permohonan tersimpan setelah permohonan pertama. Putaran sesuai target berarti tepat 1 permohonan tersimpan dan 99 ditolak.

Dengan penguncian, tidak ada jadwal yang bentrok pada kedua uji. Tanpa penguncian, semua putaran bentrok. Jadi, bentrok dicegah oleh penguncian dan bukan kebetulan.

Pada uji pertama, batas tunggu hanya terlewati pada putaran pertama setelah server menyala dengan pengaturan bawaan MariaDB di Windows, yaitu kumpulan utas (_pool-of-threads_). Saat itu server belum menyediakan cukup utas, sehingga transaksi yang berhasil pun ikut tertahan. Masalah ini tidak muncul saat setiap koneksi mendapat satu utas, dan tidak muncul pada uji ulang di Linux. Karena itu, pengaturan utas perlu diperiksa pada server yang akan dipakai (RS-01).

## Batas pengujian

- Uji ini tidak mencakup antarmuka web, REST API, dan jaringan. Target QA-02 belum terbukti untuk sistem utuh.
- Waktunya tidak mewakili server dan jaringan kampus.
- Setiap putaran hanya memakai satu slot. Peminjaman lebih dari satu slot belum diuji.
- Angka 100 pengajuan adalah asumsi tim.

## Rencana uji berikutnya

Target dan cara ukur berikut diambil dari T04. Semuanya rencana, bukan hasil pengukuran.

| Skenario | Rencana uji | Target | Data yang dicatat |
|---|---|---|---|
| QA-02 | 100 pengajuan serentak pada satu slot lewat REST API | 1 diterima, 99 ditolak, 0 bentrok | Respons setiap pengajuan dan data yang tersimpan |
| QA-01 | 300 pengguna simulasi membuka halaman ketersediaan | Minimal 95% permintaan tampil dalam maksimal 2 detik | Waktu respons dan jumlah galat |
| QA-03 | Putuskan permohonan, lalu amati halaman status | Status terlihat maksimal 1 menit | Selisih waktu keputusan dan waktu tampil |

QA-04 sampai QA-06 dipakai di BAB III, tetapi belum memiliki skenario pada T04. Targetnya diambil dari draf laporan.

| Skenario | Rencana uji | Target | Data yang dicatat |
|---|---|---|---|
| QA-04 | 20 skenario akses lintas peran | 0 perubahan tanpa hak, 100% tercatat | Respons server dan catatan audit |
| QA-05 | Latihan lima jenis perubahan aturan oleh pengelola | Berlaku paling lama 1 jam kerja, tanpa perubahan kode | Lama perubahan dan riwayat kode |
| QA-06 | Pantau waktu aktif selama satu bulan dan latih pemulihan | Dapat diakses minimal 99% jam kerja per bulan | Lama layanan berhenti |
