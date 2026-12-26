# 4.2 Pola arsitektur: Layered

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T21 – Pola arsitektur terpilih  
**Status:** Selesai

Pola arsitektur membagi tanggung jawab di dalam aplikasi. Layered dari rancangan UTS tetap dipertahankan.

**Tabel 4.2** Gaya dan pola terpilih, baris pola arsitektur

| Tingkat | Pilihan | Elemen | Driver / alasan / konsekuensi |
|---|---|---|---|
| Pola arsitektur | Layered | Lapisan presentasi, aplikasi, akses data dan integrasi, penyimpanan | CRN-01, QA-05. Tampilan, aturan peminjaman, dan akses data dapat diubah terpisah. Permintaan melewati lebih banyak lapisan (QA-01). |

![Gambar 4.12 Pola Layered](../../diagram/bab-4-desain-arsitektur/gambar-4.12-pola-layered.svg)

**Gambar 4.12** Pola Layered, diadaptasi dari [3]. Driver: CRN-01, QA-05

Panah menunjukkan arah dependensi. Setiap lapisan hanya memanggil lapisan tepat di bawahnya, jadi Controller tidak boleh membaca basis data secara langsung. SIAKAD/SSO dan gateway notifikasi tidak digambar karena berada di luar sistem. Layanan Autentikasi, Layanan Kebijakan, KebijakanRepository, AuditRepository, dan dua antarmuka integrasi belum ada pada rancangan UTS. Semuanya ditambahkan untuk memenuhi QA-04, QA-05, dan CRN-04.

_Microservices_ juga dapat memisahkan tanggung jawab, tetapi setiap layanannya harus dipasang dan dipantau sendiri. Pemeriksaan slot dan penyimpanan permohonan juga dapat berada di layanan berbeda, dan QA-02 menjadi lebih sulit dijaga. Layered lebih mudah dikerjakan oleh empat perancang (CON-04). Kekurangannya, server aplikasi harus dipasang dan ditambah kapasitasnya sebagai satu kesatuan.
