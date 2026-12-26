# 4.2 Gaya arsitektur: Client-Server

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T20 – Gaya arsitektur terpilih  
**Status:** Selesai

Gaya arsitektur menentukan jenis komponen dan cara komponen berhubungan di seluruh sistem. Client-Server dari rancangan UTS tetap dipertahankan.

**Tabel 4.2** Gaya dan pola terpilih, baris gaya arsitektur

| Tingkat | Pilihan | Elemen | Driver / alasan / konsekuensi |
|---|---|---|---|
| Gaya arsitektur | Client-Server | Peramban, server aplikasi, basis data | CON-03, QA-02. Jadwal disimpan di satu tempat sehingga semua pengguna membaca data yang sama. Jika server mati, seluruh layanan ikut berhenti (QA-06). |

![Gambar 4.11 Gaya Client-Server](../../diagram/bab-4-desain-arsitektur/gambar-4.11-gaya-client-server.svg)

**Gambar 4.11** Gaya Client-Server, diadaptasi dari [4]. Driver: CON-03, QA-02, QA-06

Klien hanya menampilkan halaman dan mengirim permintaan. Pemeriksaan slot dan hak akses dijalankan di server, jadi hasilnya tidak bergantung pada data di peramban. Alternatifnya adalah aplikasi _desktop_ yang menyimpan data di setiap komputer. Cara ini tidak dipilih karena data jadwal harus disamakan antarkomputer dan mahasiswa harus memasang aplikasi (CON-03).
