# ADR-002: Basis data relasional untuk jadwal dan permohonan

- Status: Disetujui
- Tanggal: 24 Desember 2026
- Driver: UC-01, QA-01, QA-02
- Riwayat: Memperbarui ADR-002 Tugas Kelompok 1.

## Konteks

Data ruangan, slot, dan permohonan saling berhubungan. Satu slot tidak boleh dimiliki dua permohonan (QA-02), dan halaman ketersediaan harus tampil dalam 2 detik saat dibuka 300 pengguna (QA-01).

## Alternatif

1. Basis data relasional, misalnya MySQL atau PostgreSQL.
2. Basis data dokumen, misalnya MongoDB.

## Keputusan

Memakai alternatif 1 dengan satu basis data. Kolom tanggal dan ruangan pada tabel slot diberi indeks. Produk basis data belum ditentukan.

## Rasional

Transaksi, penguncian baris, dan kunci unik tersedia langsung di basis data relasional. Sebagian basis data dokumen juga mendukung transaksi, tetapi hubungan antara ruangan, slot, dan permohonan harus dijaga lebih banyak oleh kode aplikasi.

## Konsekuensi

- Kelebihan: Aturan satu slot untuk satu permohonan ikut dijaga oleh basis data.
- Kekurangan: Skema harus dirancang sejak awal dan perubahannya memerlukan migrasi. Indeks menambah sedikit pekerjaan saat data disimpan. Basis data menjadi titik kegagalan tunggal, sehingga diusulkan pencadangan harian.

## Rujukan

- Laporan Final Project: Gambar 4.12 dan ADR-003
- L. Bass dkk., Software Architecture in Practice (2021)
