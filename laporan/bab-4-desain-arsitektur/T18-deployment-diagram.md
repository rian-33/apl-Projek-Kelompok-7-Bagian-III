# 4.1.11 Deployment diagram

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T18 – Deployment diagram  
**Status:** Selesai

![Gambar 4.10 Deployment diagram](../../diagram/bab-4-desain-arsitektur/gambar-4.10-deployment-diagram.svg)

**Gambar 4.10** Deployment diagram. Driver: CON-03, CON-04, QA-02, QA-06

Gambar 4.10 menempatkan aplikasi pada perangkat dan server. Pengguna hanya memerlukan peramban. Aplikasi dan basis data berada pada node terpisah, sesuai gaya Client-Server pada Gambar 4.11.

| Node | Isi | Sambungan |
|---|---|---|
| Perangkat pemohon dan pengelola | Peramban web | HTTPS ke server aplikasi |
| Server aplikasi (VM) | `aplikasi-peminjaman-lab` | SQL ke server basis data, HTTPS ke sistem luar |
| Server basis data | DBMS relasional, skema peminjaman | Hanya menerima koneksi dari server aplikasi |
| SIAKAD/SSO dan gateway notifikasi | Sistem luar | HTTPS |

Penempatan di cloud, jaringan privat, dan protokol ke sistem luar masih usulan. MariaDB dipilih sebagai contoh karena dipakai pada uji prototipe (T28). Rancangan ini hanya memiliki satu server aplikasi dan satu server basis data, sehingga keduanya menjadi titik kegagalan tunggal (QA-06, RS-06). Cadangan dan pemantauan belum dirancang.
