# 4.1.2 Gambar arsitektur perangkat lunak

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T19 – Blueprint arsitektur  
**Status:** Selesai

![Gambar 4.2 Blueprint arsitektur](../../diagram/bab-4-desain-arsitektur/gambar-4.2-blueprint.svg)

**Gambar 4.2** Blueprint arsitektur, diadaptasi dari [3], [4]. Driver: CRN-01, UC-01 sampai UC-05

Gambar 4.2 menggabungkan hasil ketiga iterasi. Permintaan pengguna masuk lewat antarmuka web, lalu Controller meneruskannya ke layanan yang sesuai. Data hanya dibaca dan disimpan lewat repository, sedangkan SIAKAD/SSO dan gateway notifikasi dihubungi lewat PenyediaIdentitas dan PengirimNotifikasi.

Gambar ini menunjukkan struktur logis dan bukan diagram UML baku. Penempatannya pada server ada di subbab 4.1.11. Pemanggilan `periksaAkses()` dan AuditRepository oleh layanan lain tidak digambar supaya gambar tetap terbaca.
