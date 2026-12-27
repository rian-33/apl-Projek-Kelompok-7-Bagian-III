# ADR-005: Adapter untuk SIAKAD/SSO dan gateway notifikasi

- Status: Disetujui
- Tanggal: 24 Desember 2026
- Driver: CRN-03, CRN-04, QA-04
- Riwayat: Keputusan baru, belum ada pada laporan UTS.

## Konteks

Layanan bergantung pada SIAKAD/SSO untuk identitas dan pada gateway untuk notifikasi. Antarmuka keduanya belum diketahui (A-02). Gangguan notifikasi tidak boleh membatalkan peminjaman yang sudah tersimpan (CRN-04).

## Alternatif

1. Adapter di balik antarmuka milik layanan.
2. Layanan memanggil sistem luar secara langsung.
3. Adapter dengan antrean pesan untuk notifikasi.

## Keputusan

Memakai alternatif 1. LayananAutentikasi memakai PenyediaIdentitas dan LayananPeminjaman memakai PengirimNotifikasi. Notifikasi dikirim setelah transaksi selesai. Jika kirim() mengembalikan false, kegagalan dicatat (CRN-03) dan peminjaman tetap tersimpan.

## Rasional

Perubahan pada sistem luar cukup ditangani di kelas adapter. Antrean pesan dapat mengirim ulang notifikasi, tetapi menambah komponen yang harus dipasang dan dipantau. Mahasiswa tetap dapat melihat hasilnya di halaman status (ADR-004).

## Konsekuensi

- Kelebihan: Layanan dapat diuji dengan sistem luar tiruan, dan penyedia notifikasi dapat diganti tanpa mengubah layanan.
- Kekurangan: Notifikasi yang gagal tidak dikirim ulang otomatis. Jika SSO mati, pengguna tidak dapat masuk. Nama operasi sistem luar masih asumsi.

## Rujukan

- Laporan Final Project: Gambar 4.15 dan ADR-004
- E. Gamma dkk., Design Patterns (1994)
