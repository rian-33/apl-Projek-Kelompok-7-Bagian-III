# 5.1 Evaluasi arsitektur (ATAM)

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T26 – Evaluasi ATAM  
**Status:** Tunda, menunggu tinjauan dan persetujuan kelompok

Evaluasi memeriksa apakah rancangan pada BAB IV dan ADR-001 sampai ADR-006 mendukung enam skenario kualitas. Hasil evaluasi UTS dipakai sebagai masukan dan disesuaikan dengan keputusan yang baru.

**Tabel 5.1** Pelaksanaan evaluasi

| Aspek | Isian |
|---|---|
| Metode dan alasan | ATAM ringkas [7], ditambah uji prototipe untuk QA-02. ATAM dipilih karena rancangan harus memenuhi beberapa atribut kualitas yang saling memengaruhi. SAAM lebih banyak menilai kemudahan perubahan. |
| Ruang lingkup | QA-01 sampai QA-06 terhadap gaya, pola, dan ADR. Kinerja penempatan pada node dan cloud belum dinilai. |
| Peserta / tanggal | Berupa telaah dokumen. Tinjauan bersama kelompok belum tercatat, dan pihak laboratorium belum dilibatkan. |
| Artefak desain | T04, T05, Gambar 2.1, Gambar 4.4 sampai Gambar 4.15, dan ADR-001 sampai ADR-006. |

## Analisis skenario

Singkatan: SP titik sensitivitas, TP titik _trade-off_, RS risiko, NR non-risiko. Prioritas QA-01 sampai QA-03 mengikuti T05. QA-04 sampai QA-06 belum ada pada T04 dan T05, sehingga prioritas dan targetnya diambil dari draf laporan.

**Tabel 5.2** Analisis skenario

| Skenario | Pendekatan | Sensitivitas / _trade-off_ | Risiko / non-risiko |
|---|---|---|---|
| QA-02 (H, H) | Penguncian per slot (ADR-003) | **SP-01:** batas tunggu kunci 3 detik dan jumlah utas server basis data.<br>**TP-01:** penguncian menjaga jadwal tetap benar, tetapi pengajuan harus antre (QA-02 dan QA-01). | **RS-01:** pengajuan yang antre dapat memakai seluruh koneksi atau utas basis data, sehingga halaman ketersediaan ikut lambat.<br>**RS-02:** permohonan Menunggu memegang slot tanpa batas waktu (CRN-05). |
| QA-01 (H, M) | Indeks tanggal dan ruangan (ADR-002) | **SP-02:** jumlah koneksi basis data yang tersedia saat 300 pengguna membuka halaman. | **NR-01:** indeks dinilai cukup tanpa _cache_ selama data jadwal hanya mencakup laboratorium FIKOM. |
| QA-04 (H, M) | Pemeriksaan peran dan catatan audit (ADR-006), Adapter untuk SSO (ADR-005) | **TP-02:** catatan audit dalam transaksi yang sama selalu lengkap, tetapi perubahan batal jika catatan gagal disimpan (QA-04 dan QA-06). | **RS-03:** jika SSO mati, pengguna tidak dapat masuk.<br>**RS-04:** peran didaftarkan secara manual, sehingga salah daftar dapat memberi akses berlebih. |
| QA-05 (M, M) | Pasangan peran dan tindakan sebagai data (ADR-006), pola State (ADR-004) | **SP-03:** pemberi persetujuan disimpan sebagai data, sedangkan tahapan persetujuan berada di kelas status. | **RS-05:** tahap persetujuan baru memerlukan kelas status baru, sehingga target tanpa perubahan kode belum terpenuhi. |
| QA-06 (M, M) | Satu server aplikasi dan satu basis data (ADR-001, ADR-002) | **TP-03:** satu server lebih mudah dikelola, tetapi menjadi titik kegagalan tunggal (CON-04 dan QA-06). | **RS-06:** server menjadi titik kegagalan tunggal, sedangkan cara dan lama pemulihannya belum dirancang. |
| QA-03 (M, L) | Pola State dan _polling_ 30 detik (ADR-004) | **SP-04:** jeda _polling_. Jeda 30 detik memenuhi target, sedangkan 90 detik tidak.<br>**TP-04:** jeda lebih pendek mempercepat status, tetapi menambah beban (QA-03 dan QA-01). | **NR-02:** status terlambat paling lama sekitar 32 detik, yaitu jeda 30 detik ditambah waktu respons 2 detik. |

## Bukti dan hasil per skenario

**Tabel 5.3** Bukti dan hasil per skenario

| ID | Target | Metode dan bukti | Hasil / status | Tindak lanjut |
|---|---|---|---|---|
| QA-01 | 95% permintaan tampil dalam maksimal 2 detik pada 300 pengguna | Penalaran desain dari ADR-002 | Didukung rancangan, belum diukur | Uji beban 300 pengguna simulasi. |
| QA-02 | 1 diterima, 99 ditolak, 0 bentrok | Pengukuran pada prototipe dengan MariaDB 11.4.8 (Tabel 5.4) | 0 bentrok pada prototipe. Target penuh tercapai pada semua putaran jika setiap koneksi mendapat satu utas. | Uji lewat REST API pada server yang akan dipakai, termasuk peminjaman lebih dari satu slot. |
| QA-03 | Status terlihat maksimal 1 menit | Perhitungan: 30 + 2 = 32 detik | Didukung rancangan, belum diukur | Ukur selisih waktu keputusan disimpan dan status tampil. |
| QA-04 | 0 perubahan tanpa hak, 100% tercatat | Penalaran desain dari ADR-006 | Didukung rancangan, belum diuji | Jalankan 20 skenario akses lintas peran, lalu cocokkan dengan catatan audit. |
| QA-05 | Paling lama 1 jam kerja, tanpa perubahan kode | Penalaran desain dari ADR-006 dan Gambar 4.13 | Didukung sebagian. Ganti pemberi persetujuan bisa, tambah tahap belum bisa. | Putuskan bersama kelompok apakah tahapan dijadikan data atau targetnya dibatasi. |
| QA-06 | Minimal 99% jam kerja per bulan | Perhitungan: 8 × 22 × 1% = 1,76 jam waktu henti per bulan | Belum didukung rancangan | Rancang pemantauan, pencadangan, dan pemulihan, lalu lakukan latihan pemulihan. |

Selain QA-02, evaluasi ini baru berupa penalaran desain dan perhitungan. Angka 300 pengguna dan 100 pengajuan juga masih asumsi tim. Jadi, masalah utama baru terjawab pada tingkat rancangan.

## Penanganan risiko

RS-06 dan RS-05 perlu ditangani lebih dahulu karena rancangan belum memenuhi targetnya. Tindakan berikut masih berupa usulan.

- **RS-01:** batasi jumlah koneksi untuk pengajuan dan periksa pengaturan utas server sebelum dipakai.
- **RS-02:** beri batas waktu dan status Kedaluwarsa untuk permohonan Menunggu.
- **RS-03:** pengguna yang sudah masuk tetap dapat bekerja sampai sesinya berakhir.
- **RS-04:** Kepala Laboratorium memeriksa ulang daftar peran setiap awal semester.
- **RS-05:** putuskan apakah tahapan persetujuan disimpan sebagai data.
- **RS-06:** rancang pemantauan, pencadangan, dan pemulihan. Pencadangan harian sudah diusulkan pada ADR-002.
