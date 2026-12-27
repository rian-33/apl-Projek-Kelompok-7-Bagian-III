# 5.3 Pelacakan driver

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T27 – Matriks pelacakan driver  
**Status:** Tunda, menunggu persetujuan

Tabel 5.7 menghubungkan setiap driver pada BAB II dengan keputusan, diagram, dan hasil evaluasinya. Sebagian berarti driver sudah dirancang, tetapi buktinya belum lengkap. Belum berarti driver belum dirancang atau belum memiliki cara uji.

**Tabel 5.7** Pelacakan driver ke keputusan, diagram, dan evaluasi

| Driver | Keputusan | Diagram | Evaluasi / bukti | Status |
|---|---|---|---|---|
| UC-01 Lihat ketersediaan | ADR-002 | Gambar 4.2, 4.3, 4.4, 4.14 | Dirancang, waktu tampil belum diukur | Sebagian |
| UC-02 Ajukan peminjaman | ADR-003 | Gambar 4.3, 4.4, 4.7, 4.8, 4.14 | Diuji pada prototipe, belum lewat REST API (Tabel 5.4) | Sebagian |
| UC-03 Lihat status | ADR-004 | Gambar 4.3, 4.4, 4.8, 4.9, 4.13 | Perhitungan 32 detik (Tabel 5.3) | Sebagian |
| UC-04 Lihat aturan | Belum ada ADR khusus | Gambar 4.3, 4.4 | `lihatAturan()` pada LayananKebijakan, belum diuji | Sebagian |
| UC-05 Atur jadwal dan kebijakan | ADR-006 | Gambar 4.3, 4.4 | Penalaran desain (Tabel 3.19) | Sebagian |
| UC-06 Putuskan permohonan | ADR-004, ADR-006 | Gambar 4.3, 4.4, 4.8, 4.9, 4.13 | Penalaran desain, A-01 belum dikonfirmasi | Sebagian |
| QA-01 Kecepatan ketersediaan | ADR-002 | Gambar 3.2 | Belum diukur, rencana uji pada T28 | Sebagian |
| QA-02 Jadwal tidak bentrok | ADR-002, ADR-003 | Gambar 4.4, 4.7, 4.10, 4.11, 4.14 | 0 bentrok pada 360 putaran dari dua uji prototipe (Tabel 5.4), RS-01 | Sebagian |
| QA-03 Status cepat terlihat | ADR-004 | Gambar 4.9, 4.13 | Perhitungan 32 detik (Tabel 5.3) | Sebagian |
| CON-01 Izin dan ketersediaan ruangan | ADR-003, ADR-004, ADR-006 | Gambar 4.8, 4.9, 4.14 | Slot dan persetujuan dirancang, cara mengisi jadwal akademik belum ada | Sebagian |
| CON-02 Akses lewat peramban | ADR-001 | Gambar 4.10, 4.11 | Perangkat pengguna belum diuji | Sebagian |
| CON-03 Basis data relasional | ADR-002 | Gambar 4.10, 4.11, 4.14 | Transaksi dan penguncian dipakai pada prototipe | Sebagian |
| CON-04 Satu aplikasi modular | ADR-001 | Gambar 4.5, 4.6, 4.10 | Penalaran desain (Tabel 3.4) | Sebagian |
| CRN-01 Struktur awal sistem | ADR-001 | Gambar 4.2, 4.5, 4.6, 4.12 | Lapisan ditetapkan dan dirinci | Sebagian |
| CRN-02 Antrean penguncian | ADR-003 | Gambar 4.7 | 3 dari 120 putaran melewati batas tunggu pada uji pertama, 0 dari 240 pada uji ulang, RS-01 | Sebagian |
| CRN-03 Server tunggal | Belum ada | Gambar 4.10, 4.11 | Cadangan dan pemantauan belum dirancang, RS-06 | Belum |
| CRN-04 Aturan belum diuji | Belum ada | Belum ada | Belum memiliki skenario uji | Belum |

Dari 17 driver pada BAB II, 15 berstatus Sebagian dan 2 berstatus Belum. Enam driver prioritas tinggi pada T06, yaitu QA-02, QA-01, UC-01, UC-02, CON-01, dan CRN-01, semuanya Sebagian. Belum ada driver yang terpenuhi sepenuhnya karena rancangan belum diuji sebagai sistem utuh.

## Padanan ID BAB II dan BAB III

Beberapa ID memiliki arti berbeda pada BAB II dan BAB III. BAB V memakai arti pada BAB II.

| Hal | ID di BAB II | ID di BAB III |
|---|---|---|
| Lihat status permohonan | UC-03 | UC-04 |
| Lihat aturan penggunaan | UC-04 | Bagian dari UC-05 |
| Putuskan permohonan | UC-06 | UC-03 |
| Izin pengelola | CON-01 | CON-02 |
| Akses lewat peramban | CON-02 | CON-03 |
| Basis data relasional | CON-03 | Keputusan ADR-002 |
| Antrean penguncian | CRN-02 | RS-01 |
| Server tunggal | CRN-03 | QA-06, RS-06 |
| Aturan peminjaman belum diuji | CRN-04 | Belum ada |
| Sambungan ke sistem luar | Belum ada | CRN-04 |
| Hak akses, perubahan aturan | Belum ada | QA-04, QA-05 |
| Batas waktu permohonan Menunggu | Belum ada | CRN-05 |

Driver yang hanya ada di BAB III juga dilacak. QA-04, QA-05, dan sambungan ke sistem luar berstatus Sebagian lewat ADR-005 dan ADR-006 (Gambar 4.15). QA-06 dan CRN-05 berstatus Belum.
