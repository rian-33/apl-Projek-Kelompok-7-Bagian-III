# 4.1.5 Class diagram

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T12 – Class diagram  
**Status:** Selesai

![Gambar 4.4 Class diagram](../../diagram/bab-4-desain-arsitektur/gambar-4.4-class-diagram.svg)

**Gambar 4.4** Class diagram layanan peminjaman. Driver: UC-01 sampai UC-06, QA-02, QA-05, CRN-04

Gambar 4.4 menurunkan elemen dan antarmuka pada iterasi 2 dan 3 menjadi kelas. Bagian atas memuat layanan dan antarmuka yang dipakainya, sedangkan bagian bawah memuat kelas domain.

Kelompok kelasnya sebagai berikut.

| Kelompok | Kelas / antarmuka | Tanggung jawab |
|---|---|---|
| Layanan | LayananKetersediaan, LayananPeminjaman, LayananStatus, LayananKebijakan, LayananAutentikasi | Menjalankan aturan setiap use case |
| Akses data | JadwalRepository, PermohonanRepository, KebijakanRepository, AuditRepository | Membaca dan menyimpan data |
| Integrasi | PenyediaIdentitas, PengirimNotifikasi | Batas ke sistem luar |
| Domain | Permohonan, SlotJadwal, Pengguna, HakAkses, AturanPenggunaan | Menyimpan data dan hubungan antarobjek |
| Status | StatusPermohonan, Menunggu, Diterima, Ditolak | Menjaga aturan perubahan status |

Operasi `cariById(id)` pada PermohonanRepository ditambahkan karena `putuskan(id, keputusan)` perlu mengambil permohonan berdasarkan ID. Operasi ini belum tercantum pada Tabel 3.11. Atribut kelas domain merupakan usulan rancangan.

Supaya gambar tetap terbaca, pemanggilan `periksaAkses()` dan AuditRepository oleh layanan lain, serta dependensi layanan ke kelas domain, tidak digambar.
