# 4.1.9 Activity diagram

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T14 – Activity diagram  
**Status:** Selesai

![Gambar 4.8 Activity diagram peminjaman ruangan](../../diagram/bab-4-desain-arsitektur/gambar-4.8-activity-diagram.svg)

**Gambar 4.8** Activity diagram peminjaman ruangan. Driver: UC-02, UC-03, UC-04, CON-02

Gambar 4.8 menunjukkan alur dari pengajuan sampai mahasiswa melihat status akhirnya. Sistem memeriksa hak akses dan slot lebih dulu. Jika salah satunya gagal, mahasiswa menerima pesan kegagalan dan permohonan tidak disimpan. Jika berhasil, permohonan disimpan dengan status Menunggu. Rincian langkah ini ada pada Gambar 4.7.

Laboran kemudian memeriksa kelengkapan. Permohonan yang belum lengkap ditolak dengan alasan dan slotnya dilepas, sehingga mahasiswa harus mengajukan ulang. Cara ini tidak menambah status baru, tetapi slotnya dapat diambil pemohon lain. Permohonan yang lengkap diteruskan ke Kepala Laboratorium untuk disetujui atau ditolak.

Setiap keputusan dicatat pada audit, lalu mahasiswa diberi notifikasi. Status juga dapat dilihat selama permohonan masih Menunggu, tetapi tidak digambar supaya alurnya tetap terbaca. Kewenangan Kepala Laboratorium masih berupa asumsi (A-01). Laboran juga harus diberi hak menolak pada data hak akses (ADR-006).
