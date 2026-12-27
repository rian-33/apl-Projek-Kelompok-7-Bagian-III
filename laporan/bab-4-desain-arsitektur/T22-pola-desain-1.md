# 4.2 Pola desain 1: State

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T22 – Pola desain 1  
**Status:** Selesai

**Tabel 4.2** Gaya dan pola terpilih, baris pola desain State

| Tingkat | Pilihan | Elemen | Driver / alasan / konsekuensi |
|---|---|---|---|
| Pola desain | State [5] | Permohonan, StatusPermohonan, Menunggu, Diterima, Ditolak | UC-03, CON-02. Aturan status terkumpul di satu tempat. Jumlah kelas bertambah (ADR-004). |

![Gambar 4.13 Pola State](../../diagram/bab-4-desain-arsitektur/gambar-4.13-pola-state.svg)

**Gambar 4.13** Pola State, diadaptasi dari [5]. Driver: UC-03, UC-04, QA-03, CON-02

Permohonan menyimpan satu objek status dan meneruskan `setujui()` atau `tolak(alasan)` kepadanya. Hanya status Menunggu yang mengubah permohonan menjadi Diterima atau Ditolak. Diterima dan Ditolak menolak kedua operasi itu, sehingga permohonan tidak dapat diputuskan dua kali. Perubahan status sama dengan Gambar 4.9. Jika permohonan ditolak, LayananPeminjaman melepas slot lewat `lepaskan(slot)`.

Alternatifnya percabangan _if-else_ di layanan. Kodenya lebih singkat, tetapi aturan status akan ditulis berulang.
