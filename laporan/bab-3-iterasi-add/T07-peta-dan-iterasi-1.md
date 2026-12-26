# BAB III Peta dan catatan iterasi

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T07 – Peta iterasi dan iterasi ADD 1  
**Status:** Selesai

## 3.1 Peta iterasi

Rancangan disusun dalam tiga iterasi mengikuti langkah 2 sampai 7 ADD 3.0 [1]. Iterasi 1 menentukan struktur seluruh sistem, lalu iterasi 2 dan 3 merinci elemen hasil iterasi sebelumnya. QA-06 dan CRN-05 belum dibahas dan menjadi tindak lanjut.

**Tabel 3.1** Peta iterasi

| Iterasi | Tujuan | Driver | Elemen | Materi / keluaran |
|---|---|---|---|---|
| 1 | Menentukan struktur sistem secara keseluruhan | CRN-01, CON-03, CON-04, QA-02, QA-05 | Seluruh sistem | Materi: driver BAB II, rancangan UTS. Keluaran: Client-Server berlapis dan satu basis data (Gambar 3.1) |
| 2 | Menampilkan ketersediaan dan mencegah jadwal bentrok | UC-01, UC-02, QA-01, QA-02, CON-01 | Lapisan aplikasi dan akses data | Materi: Gambar 3.1, taktik UTS. Keluaran: dua layanan, Repository, dan penguncian slot (Gambar 3.2) |
| 3 | Mengatur persetujuan, status, hak akses, dan sambungan ke sistem luar | UC-03, UC-04, UC-05, QA-03, QA-04, QA-05, CON-02, CRN-04 | Lapisan aplikasi, akses data, dan integrasi | Materi: Gambar 3.2, ASR Tugas Kelompok 1. Keluaran: State, hak akses, audit, dan Adapter (Gambar 3.3) |

## 3.2 Catatan iterasi 1

Tanggal: 26 Desember 2026. Rujukan: driver BAB II dan rancangan UTS.

### Langkah 2. Tujuan iterasi dan driver terpilih

**Tabel 3.2** Tujuan dan driver iterasi 1

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Menentukan pembagian sistem, letak data, dan cara pengguna mengakses layanan. |
| ID driver dan alasan pemilihan | CRN-01 dipilih karena layanan dibangun dari awal. CON-03 dan CON-04 membatasi cara akses dan ukuran tim. QA-02 dan QA-05 dipengaruhi letak data dan pemisahan lapisan. Pemisahan yang lebih banyak membantu QA-05, tetapi memberatkan tim kecil (CON-04). |

### Langkah 3. Elemen yang disempurnakan

**Tabel 3.3** Elemen yang disempurnakan pada iterasi 1

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| Seluruh sistem | Belum ada perangkat lunak. Semua driver iterasi ini menyangkut seluruh sistem. |

### Langkah 4. Konsep desain dan alternatif

**Tabel 3.4** Alternatif konsep iterasi 1

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| CRN-01, CON-04, QA-05 | Satu aplikasi berlapis | Lapisan terpisah, tetapi cukup dipasang sekali | Kapasitas ditambah untuk seluruh aplikasi | Dipilih |
| CRN-01, CON-04, QA-05 | _Microservices_ | Kapasitas setiap layanan dapat ditambah sendiri | Banyak bagian yang harus dipasang dan dipantau | Tidak |
| CON-03 | Client-Server lewat peramban | Pengguna tidak perlu memasang aplikasi | Layanan bergantung pada server | Dipilih |
| CON-03 | Aplikasi _desktop_ | Data tetap dapat dibuka tanpa server | Data antarkomputer harus disamakan | Tidak |
| QA-02 | Basis data relasional | Transaksi dan penguncian baris tersedia | Skema harus dirancang sejak awal | Dipilih |
| QA-02 | Basis data dokumen | Bentuk data mudah diubah | Hubungan antardata lebih banyak dijaga kode aplikasi | Tidak |

Satu aplikasi dan satu basis data dipilih karena pemeriksaan slot dan penyimpanan permohonan dapat berada dalam satu transaksi. Akibatnya, seluruh layanan berhenti jika server mati (QA-06). Tim mengasumsikan jumlah pengguna masih dapat dilayani satu server.

### Langkah 5. Instans elemen, tanggung jawab dan antarmuka

**Tabel 3.5** Elemen dan antarmuka iterasi 1

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| Peramban | Menampilkan halaman dan mengirim permintaan | HTTPS ke REST API |
| Lapisan presentasi | Menerima permintaan dan memeriksa masukan | Masukan permintaan HTTP, keluaran respons |
| Lapisan aplikasi | Menjalankan aturan peminjaman | Dipanggil oleh lapisan presentasi |
| Lapisan akses data dan integrasi | Membaca dan menyimpan data, menghubungi sistem luar | SQL ke basis data, antarmuka ke SIAKAD/SSO dan gateway |
| Basis data relasional | Menyimpan data layanan | SQL dan transaksi |

### Langkah 6. Sketsa view dan keputusan desain

![Gambar 3.1 Sketsa hasil iterasi 1](../../diagram/bab-3-iterasi-add/gambar-3.1-sketsa-iterasi-1.svg)

**Gambar 3.1** Sketsa hasil iterasi 1. Driver: CRN-01, CON-03, QA-02

**Tabel 3.6** Keputusan desain iterasi 1

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| Aplikasi berlapis (seluruh sistem) | CRN-01, CON-04, QA-05 | Dapat dikerjakan oleh tim kecil | ADR-001 |
| Client-Server (peramban dan server) | CON-03 | Asumsi: pengguna memiliki perangkat dan jaringan | ADR-001 |
| Basis data relasional (penyimpanan) | QA-02 | Slot dan permohonan disimpan dalam satu transaksi | ADR-002 |

### Langkah 7. Analisis dan tinjauan

**Tabel 3.7** Tinjauan driver iterasi 1

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| CRN-01 | Sebagian | Lapisan ditetapkan (Gambar 3.1) | Isi setiap lapisan dirinci pada iterasi 2 dan 3 |
| CON-03, CON-04 | Sebagian | Akses lewat peramban ditetapkan | Perangkat pengguna belum diuji |
| QA-02 | Sebagian | Slot dan permohonan berada di satu basis data | Pengajuan serentak ditangani pada iterasi 2 |
| QA-05 | Sebagian | Aturan berada di lapisan aplikasi | Perubahan aturan dirancang pada iterasi 3 |

Cara slot diperiksa dan disimpan belum ada, sehingga menjadi tujuan iterasi 2.
