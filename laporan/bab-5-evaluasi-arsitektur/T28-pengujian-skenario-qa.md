# 5.1 Pengujian skenario kualitas

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T28 – Pengujian aktual skenario QA  
**Status:** Tunda, menunggu skrip dan berkas hasil uji dari Rendi

Pengujian mengikuti urutan evaluasi pada T05, yaitu QA-02, QA-01, lalu QA-03. Yang sudah diuji baru penguncian slot untuk QA-02 pada prototipe. Pengujian dijalankan Rendi Pratama di laptopnya pada 24 Desember 2026. Penulis bagian ini hanya merangkum hasilnya.

## Cara uji QA-02

Uji memakai skrip Python dengan paket `pymysql` dan basis data MariaDB 11.4.8. Ada delapan berkas hasil. Hasil-1 sampai hasil-3 memakai pengaturan utas bawaan, hasil-4 sampai hasil-6 memakai satu utas per koneksi, sedangkan hasil-7 dan hasil-8 adalah pengulangan.

**Tabel 5.4** Hasil uji QA-02 dengan penguncian

| Ukuran | Hasil |
|---|---:|
| Putaran dengan penguncian | 120 |
| Putaran dengan jadwal bentrok | 0 |
| Putaran dengan sebagian pengajuan melewati batas tunggu 3 detik | 3 |

Angka pada Tabel 5.4 diambil dari BAB VI. Skrip dan berkas hasilnya belum ada di repository, sehingga rincian setiap pengaturan dan jumlah pengajuan per putaran belum dapat ditulis.

Tidak ada jadwal yang bentrok, sehingga penguncian pada ADR-003 bekerja pada prototipe. Pada 3 putaran, sebagian pengajuan melewati batas tunggu karena pengaturan utas server. Hal ini menunjukkan bahwa antrean penguncian (CRN-02, RS-01) memang dapat terjadi.

## Batas pengujian

- Target QA-02 adalah 100 pengajuan serentak dengan 1 diterima dan 99 ditolak. Hasil di atas baru membuktikan 0 bentrok, belum target lengkapnya.
- Yang diuji adalah penguncian di basis data, belum lewat REST API.
- Uji dijalankan di satu laptop, sehingga tidak mewakili server dan jaringan kampus.
- Hasil 120 putaran mendukung rancangan, tetapi bukan jaminan untuk semua kondisi.

## Rencana uji berikutnya

Target dan cara ukur berikut diambil dari T04. Semuanya rencana, bukan hasil pengukuran.

| Skenario | Rencana uji | Target | Data yang dicatat |
|---|---|---|---|
| QA-02 | 100 pengajuan serentak pada satu slot lewat REST API | 1 diterima, 99 ditolak, 0 bentrok | Respons setiap pengajuan dan data yang tersimpan |
| QA-01 | 300 pengguna simulasi membuka halaman ketersediaan | Minimal 95% permintaan tampil dalam maksimal 2 detik | Waktu respons dan jumlah galat |
| QA-03 | Putuskan permohonan, lalu amati halaman status | Status terlihat maksimal 1 menit | Selisih waktu keputusan dan waktu tampil |

BAB III juga menyebut QA-04 (hak akses), QA-05 (perubahan aturan), dan QA-06 (ketersediaan layanan). Ketiganya belum memiliki skenario dan target pada T04. Rencana awalnya adalah menjalankan 20 skenario akses untuk QA-04 (Tabel 3.19) dan mengganti pemberi persetujuan tanpa mengubah kode untuk QA-05. QA-06 baru dapat diuji setelah cadangan dan pemantauan dirancang.
