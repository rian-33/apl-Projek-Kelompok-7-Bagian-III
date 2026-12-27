# 4.2 Pola desain 3: Adapter

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T24 – Pola desain 3  
**Status:** Selesai

**Tabel 4.2** Gaya dan pola terpilih, baris pola desain Adapter

| Tingkat | Pilihan | Elemen | Driver / alasan / konsekuensi |
|---|---|---|---|
| Pola desain | Adapter [5] | PenyediaIdentitas, AdapterSiakadSso, PengirimNotifikasi, AdapterGatewayNotifikasi | CRN-04, QA-04. Perubahan sistem luar tidak menyebar ke layanan. Ada kelas tambahan untuk setiap sistem luar (ADR-005). |

![Gambar 4.15 Pola Adapter](../../diagram/bab-4-desain-arsitektur/gambar-4.15-pola-adapter.svg)

**Gambar 4.15** Pola Adapter, diadaptasi dari [5]. Driver: CRN-04, QA-04

Layanan memanggil antarmuka milik aplikasi, lalu adapter menerjemahkannya ke antarmuka sistem luar. Jika SIAKAD/SSO atau gateway berubah, hanya adapternya yang diganti. Notifikasi dikirim setelah transaksi selesai, sehingga kegagalannya tidak membatalkan peminjaman.

Antarmuka kedua sistem luar belum dikonfirmasi (A-02). Adapter tidak mengatasi SSO yang mati, sehingga pengguna tetap tidak dapat masuk (RS-03).
