# 4.2 Pola desain 2: Repository

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T23 – Pola desain 2  
**Status:** Selesai

**Tabel 4.2** Gaya dan pola terpilih, baris pola desain Repository

| Tingkat | Pilihan | Elemen | Driver / alasan / konsekuensi |
|---|---|---|---|
| Pola desain | Repository [6] | JadwalRepository, PermohonanRepository, KebijakanRepository, AuditRepository | QA-02, CON-01, QA-05. Penyimpanan slot hanya lewat satu operasi. Jumlah kelas bertambah (ADR-003). |

![Gambar 4.14 Pola Repository](../../diagram/bab-4-desain-arsitektur/gambar-4.14-pola-repository.svg)

**Gambar 4.14** Pola Repository, diadaptasi dari [6]. Driver: UC-01, UC-02, QA-02, CON-01

Layanan hanya mengenal antarmuka repository, sedangkan SQL berada di kelas implementasinya. `simpanJikaKosong()` memeriksa, mengunci, dan menyimpan slot dalam satu operasi dengan batas tunggu 3 detik (usulan), sehingga dua pengajuan tidak dapat memakai slot yang sama. Gambar hanya memuat dua repository utama. KebijakanRepository dan AuditRepository mengikuti susunan yang sama.

Alternatifnya SQL ditulis di setiap layanan. Kelasnya lebih sedikit, tetapi pemeriksaan slot dapat terlewat.
