# 5.1 Pengujian skenario kualitas

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T28 – Pengujian aktual skenario QA  
**Status:** Tunda, menunggu berkas hasil uji

Skenario yang sudah diuji baru QA-02, yaitu pencegahan jadwal bentrok. Pengujian dijalankan Rendi Pratama di laptopnya pada 24 Desember 2026. Penulis bagian ini hanya merangkum hasilnya.

## Cara uji

Uji memakai skrip Python dengan paket `pymysql` dan basis data MariaDB 11.4.8. Langkah setiap putaran, jumlah pengajuan serentak, dan cara menghitung bentrok: `[menunggu skrip uji]`.

Uji dijalankan dengan dua pengaturan utas server. Hasil-1 sampai hasil-3 memakai pengaturan bawaan, sedangkan hasil-4 sampai hasil-6 memakai satu utas per koneksi.

**Tabel 5.4** Hasil uji QA-02 dengan penguncian

| Pengaturan | Berkas | Putaran | Putaran bentrok | Putaran dengan batas tunggu terlewati |
|---|---|---:|---:|---:|
| Utas bawaan | hasil-1 sampai hasil-3 | `[menunggu hasil]` | `[menunggu hasil]` | `[menunggu hasil]` |
| Satu utas per koneksi | hasil-4 sampai hasil-6 | `[menunggu hasil]` | `[menunggu hasil]` | `[menunggu hasil]` |
| **Jumlah** | hasil-1 sampai hasil-6 | **120** | **0** | **3** |

Angka pada baris jumlah diambil dari BAB VI (T30). Angka itu dianggap mencakup hasil-1 sampai hasil-6 dan belum dicocokkan dengan berkasnya. Hasil-7 dan hasil-8 adalah pengulangan, sehingga tidak dimasukkan ke tabel.

Tidak ada jadwal yang bentrok pada 120 putaran dengan penguncian. Pada 3 putaran, sebagian pengajuan melewati batas tunggu 3 detik karena pengaturan utas server (RS-01).

## Batas pengujian

- Yang diuji adalah prototipe penguncian di basis data, belum lewat REST API.
- Uji dijalankan di satu laptop, sehingga tidak mewakili server dan jaringan kampus.
- Hasil tanpa bentrok pada 120 putaran mendukung rancangan, tetapi bukan jaminan untuk semua kondisi.

## Rencana uji untuk skenario lain

Semua baris berikut adalah rencana, bukan hasil pengukuran.

| Skenario | Rencana uji | Target | Alat / data yang dicatat |
|---|---|---|---|
| QA-01 | Uji beban 300 pengguna membuka halaman ketersediaan | `[menunggu T04]` | Waktu respons dan jumlah galat |
| QA-02 | Ulangi uji pengajuan serentak lewat REST API | 0 bentrok | Jumlah permohonan tersimpan per slot |
| QA-03 | Catat selisih waktu keputusan disimpan dan status tampil | Paling lama 1 menit | Waktu simpan dan waktu tampil |
| QA-04 | Jalankan 20 skenario akses dengan peran berbeda | `[menunggu T04]` | Respons server dan catatan audit |
| QA-05 | Ganti pemberi persetujuan lewat data, lalu coba tambah satu tahap persetujuan | `[menunggu T04]` | Berkas kode yang berubah dan lama pengerjaan |
| QA-06 | Matikan server, lalu pulihkan dari cadangan | `[menunggu T04]` | Lama layanan berhenti dan data yang hilang |

Uji QA-06 baru dapat dijalankan setelah pemantauan, pencadangan, dan pemulihan dirancang.
