# 4.1.8 Sequence diagram

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T13 – Sequence diagram  
**Status:** Selesai

![Gambar 4.7 Sequence diagram pengajuan peminjaman](../../diagram/bab-4-desain-arsitektur/gambar-4.7-sequence-diagram.svg)

**Gambar 4.7** Sequence diagram pengajuan peminjaman. Driver: UC-02, QA-02, QA-04, CRN-04

Gambar 4.7 menunjukkan mahasiswa mengajukan peminjaman. Prasyaratnya, mahasiswa sudah masuk dan memiliki hak akses untuk mengajukan. LayananPeminjaman memeriksa hak akses, lalu mengunci dan menyimpan slot lewat `simpanJikaKosong()`. Slot, permohonan, dan catatan audit disimpan dalam satu transaksi. Notifikasi dikirim setelah transaksi selesai.

Kegagalan ditangani sebagai berikut.

- **Tidak punya hak akses:** `periksaAkses()` menghasilkan `false`. Proses berhenti sebelum transaksi dimulai, dan percobaannya dicatat tersendiri lewat AuditRepository (ADR-006, tidak digambar).
- **Slot terisi:** `simpanJikaKosong()` menghasilkan `false`. Transaksi dibatalkan dan permohonan tidak disimpan.
- **Batas tunggu kunci 3 detik terlewati:** transaksi dibatalkan dan mahasiswa diminta mencoba lagi. Kondisi ini dilaporkan sebagai galat karena slot belum tentu terisi (tidak digambar). Nilai 3 detik masih usulan (ADR-003).
- **Notifikasi gagal:** `kirim()` menghasilkan `false`. Kegagalannya dicatat (ADR-005), permohonan tetap tersimpan, dan mahasiswa dapat melihatnya di halaman status.
