# ADR-004: Status permohonan dengan pola State dan polling 30 detik

- Status: Disetujui
- Tanggal: 24 Desember 2026
- Driver: UC-03, UC-04, QA-03, CON-02
- Riwayat: Memperbarui ADR-004 laporan UTS.

## Konteks

Mahasiswa ingin mengetahui hasil permohonannya (B-01), dan status baru harus terlihat paling lama 1 menit setelah keputusan disimpan (QA-03). Setiap permohonan harus melalui keputusan pengelola (CON-02).

## Alternatif

1. Pola State dengan polling setiap 30 detik.
2. Pola State dengan WebSocket.
3. Kolom status dengan percabangan if-else dan polling.

## Keputusan

Memakai alternatif 1. Status hanya berubah lewat Permohonan.setujui() dan Permohonan.tolak(), yang diteruskan ke kelas status. Halaman status meminta data terbaru ke server setiap 30 detik.

## Rasional

Jeda 30 detik masih berada di bawah target 1 menit. WebSocket menampilkan status lebih cepat, tetapi server harus menjaga koneksi terbuka untuk setiap pengguna. Percabangan if-else lebih singkat, tetapi aturan status harus diulang di setiap operasi.

## Konsekuensi

- Kelebihan: Hanya permohonan Menunggu yang dapat diputuskan, dan label status selalu seragam.
- Kekurangan: Status tidak tampil seketika. Jika 300 pengguna membuka halaman status bersamaan, ada tambahan sekitar 10 permintaan per detik (300 dibagi 30). Jumlah kelas juga bertambah.

## Rujukan

- Laporan Final Project: Tabel 2.4 dan Gambar 4.13
- E. Gamma dkk., Design Patterns (1994)
