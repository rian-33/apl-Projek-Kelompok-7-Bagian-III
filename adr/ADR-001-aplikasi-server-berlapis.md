# ADR-001: Satu aplikasi server berlapis dengan gaya Client-Server

- Status: Diusulkan
- Tanggal: 24 Desember 2026
- Driver: CON-03, CON-04, CRN-01, QA-02, QA-05
- Riwayat: Memperbarui ADR-001 Tugas Kelompok 1.

## Konteks

Layanan diakses lewat peramban (CON-03) dan dirancang oleh empat orang (CON-04). Tampilan, aturan peminjaman, dan akses data perlu dipisahkan agar perubahan aturan tidak menyebar (CRN-01, QA-05).

## Alternatif

1. Satu aplikasi server dengan empat lapisan dan REST API.
2. Microservices dengan basis data untuk setiap layanan.
3. Aplikasi desktop dengan data di setiap komputer.

## Keputusan

Memakai alternatif 1. Peramban menjadi klien. Aplikasi dibagi menjadi lapisan presentasi, aplikasi, akses data dan integrasi, serta penyimpanan. Setiap lapisan hanya memanggil lapisan tepat di bawahnya.

## Rasional

Pemeriksaan slot dan penyimpanan permohonan dapat dilakukan dalam satu transaksi (QA-02). Pada penilaian berbobot di laporan UTS, rancangan ini memperoleh 4,60 dan rancangan microservices 3,30. Nilai itu adalah penilaian tim, bukan hasil pengukuran.

## Konsekuensi

- Kelebihan: Hanya satu aplikasi yang perlu dipasang dan dipantau, dan setiap lapisan dapat diuji terpisah.
- Kekurangan: Jika server mati, seluruh layanan berhenti (QA-06). Kapasitas hanya dapat ditambah untuk seluruh aplikasi.

## Rujukan

- Laporan Final Project: Gambar 4.11 dan Gambar 4.12
- L. Bass dkk., Software Architecture in Practice (2021)
- M. Richards dan N. Ford, Fundamentals of Software Architecture (2020)
