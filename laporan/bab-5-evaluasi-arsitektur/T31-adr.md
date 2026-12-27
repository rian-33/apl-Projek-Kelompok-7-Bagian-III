# 5.2 Architecture Decision Record

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T31 – Architecture Decision Record (ADR)  
**Status:** Tunda, menunggu persetujuan kelompok dan pencocokan dengan ADR asli

Enam keputusan utama dicatat dengan format ADR [8]. Semuanya masih berstatus Diusulkan sampai disetujui kelompok.

**Tabel 5.5** Ringkasan ADR

| ID | Keputusan | Driver | Konsekuensi utama | Status |
|---|---|---|---|---|
| [ADR-001](../../adr/ADR-001.md) | Aplikasi berlapis dengan gaya Client-Server | CRN-01, CON-02, CON-04, QA-05* | Aplikasi mudah dipasang, tetapi server menjadi titik kegagalan tunggal | Diusulkan |
| [ADR-002](../../adr/ADR-002.md) | Basis data relasional dengan indeks tanggal dan ruangan | UC-01, QA-01, QA-02, CON-03 | Data konsisten, tetapi waktu tampil belum diukur | Diusulkan |
| [ADR-003](../../adr/ADR-003.md) | Penguncian pesimistis per slot lewat Repository | UC-02, QA-02, CON-01, CON-03, CRN-02 | Slot tidak bentrok, tetapi pengajuan pada slot yang sama harus antre | Diusulkan |
| [ADR-004](../../adr/ADR-004.md) | Pola State untuk status dan polling 30 detik | UC-03, UC-06, QA-03, CON-01 | Aturan status terkumpul, tetapi ada permintaan berkala ke server | Diusulkan |
| [ADR-005](../../adr/ADR-005.md) | Adapter untuk sistem luar | CRN-04*, QA-04* | Layanan terlindung dari perubahan sistem luar, tetapi SSO mati belum ditangani | Diusulkan |
| [ADR-006](../../adr/ADR-006.md) | Pemeriksaan peran di lapisan aplikasi dan catatan audit | UC-05, UC-06, CON-01, QA-04*, QA-05* | Pemeriksaan tidak dapat dilewati, tetapi tahap persetujuan baru masih mengubah kode | Diusulkan |

ID driver mengikuti BAB II. Tanda * berarti driver hanya disebut di BAB III, dan CRN-04* di sana berarti sambungan ke sistem luar (lihat T27).

ADR-003 ditampilkan lengkap karena menjadi dasar pencegahan jadwal bentrok, dan hanya keputusan ini yang sudah diuji pada prototipe (T28).

**Tabel 5.6** ADR-003 lengkap

| Aspek | Isian |
|---|---|
| ID dan judul | ADR-003 Penguncian pesimistis per slot lewat Repository |
| Status | Diusulkan |
| Driver | UC-02 (ajukan peminjaman), QA-02, CON-01 (izin dan ketersediaan), CON-03 (basis data relasional), CRN-02 (antrean penguncian) |
| Konteks | Beberapa mahasiswa dapat mengajukan slot yang sama pada saat bersamaan. Target QA-02 adalah satu pengajuan diterima dan 99 ditolak dari 100 pengajuan serentak, dan slot jadwal akademik tidak boleh dipinjam. |
| Keputusan | Slot diperiksa, dikunci, dan disimpan lewat satu operasi, yaitu `simpanJikaKosong()` milik JadwalRepository. Kunci berlaku per slot dengan batas tunggu 3 detik (usulan). Slot akademik ditandai terpakai di tabel yang sama. |
| Alternatif | Penguncian optimistis: tidak ada antrean, tetapi setiap layanan harus menangani konflik versi. SQL di setiap layanan: kelas lebih sedikit, tetapi pemeriksaan slot dapat terlewat. Jadwal akademik diperiksa terpisah: jadwal tidak perlu disalin, tetapi dua sumber harus selalu cocok. |
| Keuntungan | Dua pengajuan tidak dapat memakai slot yang sama. Pengajuan untuk slot lain tidak ikut menunggu. |
| Kekurangan | Pengajuan pada slot yang sama harus antre dan dapat menghabiskan utas server (CRN-02, RS-01). Jumlah kelas bertambah. Jadwal akademik harus diisi sebelum peminjaman dibuka. |
| Bukti | Pada uji ulang prototipe, 240 dari 240 putaran memenuhi target 1 diterima dan 99 ditolak. Tanpa penguncian, 40 dari 40 putaran bentrok (Tabel 5.4). Uji lewat REST API belum dilakukan. |

Isi lengkap keenam ADR ada pada Lampiran A, yaitu folder `adr/`.
