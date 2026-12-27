# ADR-006: Hak akses berdasarkan peran dan catatan audit

- Status: Diusulkan
- Tanggal: 24 Desember 2026
- Driver: UC-03, UC-05, QA-04, QA-05, CON-02, CRN-03
- Riwayat: Keputusan baru, belum ada pada laporan UTS.

## Konteks

Pengguna tanpa kewenangan tidak boleh mengubah status permohonan atau jadwal. Setiap perubahan status dan percobaan yang ditolak harus tercatat (QA-04). SIAKAD/SSO memberi identitas pengguna, tetapi belum diketahui apakah peran di laboratorium ikut diberikan (A-02).

## Alternatif

1. Peran diperiksa di lapisan aplikasi, dan catatan audit disimpan di basis data yang sama.
2. Peran diperiksa di antarmuka web saja, dan catatan audit ditulis ke berkas log.
3. Hak akses diatur satu per satu untuk setiap pengguna, dan catatan audit disimpan di basis data.

## Keputusan

Memakai alternatif 1. Setiap layanan memanggil LayananAutentikasi.periksaAkses() sebelum mengubah data. Semua peran dapat melihat jadwal. Mahasiswa mengajukan dan melihat permohonannya sendiri, laboran memeriksa kelengkapan, dan Kepala Laboratorium memutuskan permohonan serta mengatur jadwal dan kebijakan (A-01). Pasangan peran dan tindakan disimpan sebagai data.

AuditRepository mencatat pelaku, waktu, tindakan, dan hasilnya. Catatan perubahan disimpan dalam transaksi yang sama dengan perubahannya. Catatan percobaan yang ditolak disimpan tersendiri. Aplikasi tidak menyediakan operasi untuk mengubah atau menghapus catatan.

## Rasional

Pemeriksaan di antarmuka dapat dilewati dengan mengirim permintaan langsung ke REST API. Jumlah peran hanya empat, sehingga pengaturan per pengguna menambah pekerjaan tanpa manfaat yang jelas. Dengan transaksi yang sama, perubahan tidak dapat tersimpan tanpa catatannya.

## Konsekuensi

- Kelebihan: Kewenangan dapat diubah lewat data tanpa mengubah kode (QA-05), dan setiap keputusan dapat ditelusuri.
- Kekurangan: Setiap perubahan memerlukan penyimpanan tambahan, dan perubahan batal jika catatannya gagal disimpan. Pengelola basis data masih dapat mengubah catatan secara langsung. Peran pengguna harus didaftarkan oleh pengelola, dan lama penyimpanan catatan belum ditentukan.

## Rujukan

- Laporan Final Project: Tabel 2.5, Gambar 4.12, Gambar 4.15, dan ADR-005
- L. Bass dkk., Software Architecture in Practice (2021)
