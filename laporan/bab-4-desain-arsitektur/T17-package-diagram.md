# 4.1.7 Package diagram

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T17 – Package diagram  
**Status:** Selesai

![Gambar 4.6 Package diagram](../../diagram/bab-4-desain-arsitektur/gambar-4.6-package-diagram.svg)

**Gambar 4.6** Package diagram. Driver: CRN-01, QA-05, CON-04

Gambar 4.6 menunjukkan susunan kode mengikuti pola Layered pada Gambar 4.12.

| Package | Isi | Boleh bergantung pada |
|---|---|---|
| presentasi | Antarmuka web dan controller | aplikasi |
| aplikasi | Layanan autentikasi, ketersediaan, peminjaman, status, dan kebijakan | aksesdata, integrasi, domain |
| aksesdata | Antarmuka repository dan implementasinya | domain |
| integrasi | Penyedia identitas dan pengirim notifikasi | Sistem luar |
| domain | Model data dan kelas status | Tidak ada |

Package domain bukan lapisan tambahan. Isinya objek yang dipakai bersama oleh lapisan aplikasi dan akses data, sehingga tidak boleh bergantung pada package lain. Package presentasi tidak boleh mengakses aksesdata secara langsung (QA-05).
