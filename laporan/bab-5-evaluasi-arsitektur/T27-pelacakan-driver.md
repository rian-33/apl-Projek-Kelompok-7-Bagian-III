# 5.3 Pelacakan driver

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T27 – Matriks pelacakan driver  
**Status:** Tunda, menunggu T06, diagram anggota lain, dan daftar 16 driver

Tabel 5.7 menghubungkan setiap driver dengan keputusan, diagram yang sudah jadi, dan hasil evaluasinya. Sebagian berarti driver sudah dirancang, tetapi buktinya belum lengkap. Belum berarti driver belum dirancang.

**Tabel 5.7** Pelacakan driver ke keputusan, diagram, dan evaluasi

| Driver | Keputusan | Diagram | Evaluasi / bukti | Status |
|---|---|---|---|---|
| UC-01 | ADR-002 | Gambar 3.2, 4.2 | Indeks ditetapkan, belum diukur (Tabel 3.13) | Sebagian |
| UC-02 | ADR-003 | Gambar 3.2, 4.2, 4.7, 4.8 | Uji prototipe (Tabel 5.4) | Sebagian |
| UC-03 | ADR-004 | Gambar 3.3, 4.2, 4.8, 4.9 | Penalaran desain (Tabel 3.19) | Sebagian |
| UC-04 | ADR-004 | Gambar 3.3, 4.2, 4.8, 4.9 | Perhitungan 32 detik (Tabel 5.3) | Sebagian |
| UC-05 | ADR-006 | Gambar 3.3, 4.2 | Penalaran desain (Tabel 3.19) | Sebagian |
| QA-01 | ADR-002 | Gambar 3.2 | Belum diukur, rencana uji pada T28 | Sebagian |
| QA-02 | ADR-002, ADR-003 | Gambar 3.1, 3.2, 4.7, 4.11 | 0 bentrok pada 120 putaran (Tabel 5.4), RS-01 | Sebagian |
| QA-03 | ADR-004 | Gambar 4.9 | Perhitungan 32 detik (Tabel 5.3) | Sebagian |
| QA-04 | ADR-005, ADR-006 | Gambar 3.3, 4.7 | Belum diuji, RS-03 | Sebagian |
| QA-05 | ADR-001, ADR-006 | Gambar 4.12 | Penalaran desain (Tabel 5.3), RS-05 | Sebagian |
| QA-06 | Belum ada | Gambar 4.11 | Belum dirancang, RS-06 | Belum |
| CON-01 | ADR-003 | Gambar 3.2 | Slot akademik ditandai terpakai, cara mengisinya belum dirancang | Sebagian |
| CON-02 | ADR-004, ADR-006 | Gambar 4.8, 4.9 | A-01 belum dikonfirmasi | Sebagian |
| CON-03 | ADR-001 | Gambar 3.1, 4.11 | Perangkat pengguna belum diuji | Sebagian |
| CON-04 | ADR-001 | Gambar 4.12 | Penalaran desain (Tabel 3.4) | Sebagian |
| CRN-01 | ADR-001 | Gambar 3.1, 4.2, 4.12 | Lapisan ditetapkan dan dirinci (BAB III) | Sebagian |
| CRN-04 | ADR-005 | Gambar 3.3, 4.7 | Gangguan notifikasi tidak membatalkan peminjaman, RS-03 | Sebagian |
| CRN-05 | Belum ada | Belum ada | Batas waktu Menunggu baru berupa usulan | Belum |

Dari 18 driver yang disebut di BAB III, 16 berstatus Sebagian dan 2 berstatus Belum, yaitu QA-06 dan CRN-05. Belum ada driver yang terpenuhi sepenuhnya karena rancangan belum diuji sebagai sistem utuh.

> Draf memuat 16 driver. Daftar ini perlu dicocokkan dengan T06 dan draf untuk menentukan dua driver yang tidak dimasukkan. Nomor diagram Ammar dan Adrian ditambahkan setelah berkasnya ada.
