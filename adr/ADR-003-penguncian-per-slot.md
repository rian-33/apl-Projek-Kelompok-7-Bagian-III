# ADR-003: Penyimpanan slot melalui Repository dengan penguncian per slot

- Status: Diusulkan
- Tanggal: 24 Desember 2026
- Driver: UC-02, QA-02, CON-01, CRN-02
- Riwayat: Memperbarui ADR-003 laporan UTS.

## Konteks

Informasi ketersediaan hanya berguna jika benar, dan asisten laboratorium menyebut jadwal bertabrakan sebagai kendala (B-02). Dari 100 pengajuan serentak pada slot yang sama, hanya satu yang boleh tersimpan (QA-02). Jadwal akademik harus didahulukan (CON-01).

## Alternatif

1. Penguncian pesimistis pada baris slot.
2. Penguncian optimistis dengan nomor versi.
3. Hanya kunci unik di basis data tanpa penguncian.

## Keputusan

Memakai alternatif 1. Waktu pemakaian dibagi menjadi slot tetap, dan baris slot dibuat saat jadwal semester diisi. Slot untuk jadwal akademik langsung ditandai terpakai. LayananPeminjaman menyimpan slot hanya lewat JadwalRepository.simpanJikaKosong(), yang mengunci baris dengan SELECT … FOR UPDATE, memeriksa slot, lalu menyimpan atau membatalkan transaksi. Peminjaman lebih dari satu slot mengunci baris menurut urutan waktu. Batas tunggu kunci diusulkan 3 detik.

## Rasional

Pemeriksaan dan penyimpanan terjadi di satu tempat, dan setiap pengaju langsung menerima jawaban pasti. Penguncian optimistis tidak membuat antrean, tetapi setiap layanan harus menangani konflik versi. Kunci unik pada ruangan, tanggal, dan jam mulai hanya mencegah baris slot ganda. Pada uji prototipe, kunci unik tanpa penguncian tetap menghasilkan bentrok (Tabel 5.4). Slot tetap dipakai agar jadwal tidak tumpang tindih sebagian.

## Konsekuensi

- Kelebihan: Jadwal ganda dicegah di tingkat basis data dan sudah diuji pada prototipe dengan 100 pengajuan serentak.
- Kekurangan: Pengajuan pada slot yang sama harus antre dan dapat melewati batas tunggu jika utas server basis data kurang (CRN-02). Pengguna hanya dapat memilih jam sesuai slot. Permohonan Menunggu tetap memegang slot, dan batas waktunya belum diputuskan (CRN-05).

## Rujukan

- Laporan Final Project: Tabel 2.3, Tabel 5.4, Gambar 4.14, dan ADR-002
- M. Fowler, Patterns of Enterprise Application Architecture (2002)
