# 5.2 Architecture Decision Record (ADR)

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T31 – Architecture Decision Record (ADR)  
**Status:** Tunda, menunggu persetujuan kelompok

ADR ditulis dengan format Nygard [8], ditambah alternatif dan rasional. Enam keputusan pada Tabel 5.5 masih berstatus Diusulkan sampai disetujui kelompok. ADR-003 ditulis lengkap di bawah karena menyangkut QA-02, yaitu ASR utama. ADR lainnya ada di Lampiran A, yaitu folder `adr/`.

**Tabel 5.5** Ringkasan keputusan arsitektur

| ID | Keputusan | Alternatif yang tidak dipilih | Driver |
|---|---|---|---|
| [ADR-001](../../adr/ADR-001-aplikasi-server-berlapis.md) | Satu aplikasi server berlapis dengan gaya Client-Server | _Microservices_, aplikasi _desktop_ | CON-03, CON-04, CRN-01, QA-02, QA-05 |
| [ADR-002](../../adr/ADR-002-basis-data-relasional.md) | Basis data relasional untuk jadwal dan permohonan | Basis data dokumen | UC-01, QA-01, QA-02 |
| [ADR-003](../../adr/ADR-003-penguncian-per-slot.md) | Penyimpanan slot melalui Repository dengan penguncian per slot | Penguncian optimistis, hanya kunci unik | UC-02, QA-02, CON-01, CRN-02 |
| [ADR-004](../../adr/ADR-004-state-dan-polling.md) | Status permohonan dengan pola State dan polling 30 detik | WebSocket, percabangan _if-else_ | UC-03, UC-04, QA-03, CON-02 |
| [ADR-005](../../adr/ADR-005-adapter-sistem-luar.md) | Adapter untuk SIAKAD/SSO dan gateway notifikasi | Panggilan langsung, antrean pesan | CRN-03, CRN-04, QA-04 |
| [ADR-006](../../adr/ADR-006-hak-akses-dan-audit.md) | Hak akses berdasarkan peran dan catatan audit | Pemeriksaan di antarmuka saja, hak akses per pengguna | UC-03, UC-05, QA-04, QA-05, CON-02, CRN-03 |

ID driver pada ADR memakai arti di BAB III. Padanannya dengan BAB II ada pada T27.

**Tabel 5.6** ADR-003 Penyimpanan slot dengan penguncian per slot

| Aspek | Isian |
|---|---|
| Judul dan nomor | ADR-003 Penyimpanan slot melalui Repository dengan penguncian per slot |
| Status dan tanggal | Diusulkan, 24 Desember 2026. Memperbarui ADR-003 laporan UTS. |
| Konteks | Informasi ketersediaan hanya berguna jika benar, dan asisten laboratorium menyebut jadwal bertabrakan sebagai kendala (B-02). Dari 100 pengajuan serentak pada slot yang sama, hanya satu yang boleh tersimpan (QA-02). Jadwal akademik harus didahulukan (CON-01). |
| Alternatif | (1) Penguncian pesimistis pada baris slot. (2) Penguncian optimistis dengan nomor versi. (3) Hanya kunci unik di basis data tanpa penguncian. |
| Keputusan | Memakai alternatif 1. Waktu pemakaian dibagi menjadi slot tetap, dan baris slot dibuat saat jadwal semester diisi. Slot untuk jadwal akademik langsung ditandai terpakai. LayananPeminjaman menyimpan slot hanya lewat `JadwalRepository.simpanJikaKosong()`, yang mengunci baris dengan `SELECT … FOR UPDATE`, memeriksa slot, lalu menyimpan atau membatalkan transaksi. Peminjaman lebih dari satu slot mengunci baris menurut urutan waktu. Batas tunggu kunci diusulkan 3 detik. |
| Rasional | Pemeriksaan dan penyimpanan terjadi di satu tempat, dan setiap pengaju langsung menerima jawaban pasti. Penguncian optimistis tidak membuat antrean, tetapi setiap layanan harus menangani konflik versi. Kunci unik pada ruangan, tanggal, dan jam mulai hanya mencegah baris slot ganda. Pada uji prototipe, kunci unik tanpa penguncian tetap menghasilkan bentrok (Tabel 5.4). Slot tetap dipakai agar jadwal tidak tumpang tindih sebagian. |
| Konsekuensi | Kelebihan: jadwal ganda dicegah di tingkat basis data dan sudah diuji pada prototipe dengan 100 pengajuan serentak. Kekurangan: pengajuan pada slot yang sama harus antre dan dapat melewati batas tunggu jika utas server basis data kurang (CRN-02). Pengguna hanya dapat memilih jam sesuai slot. Permohonan Menunggu tetap memegang slot, dan batas waktunya belum diputuskan (CRN-05). |
| Rujukan | T04 (QA-02), Tabel 5.4, Gambar 4.14, dan ADR-002; [6] |
