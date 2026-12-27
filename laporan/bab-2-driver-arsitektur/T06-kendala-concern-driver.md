# T06 — Kendala, Concern, dan Driver

| Nama | NIM | Status |
|---|---|---|
| Muh. Ammar Samkhan | 13020240112 | **Selesai** |

## 2.3 Kendala (Constraints)

| ID | Kendala | Sumber | Dampak desain |
|---|---|---|---|
| CON-01 | Peminjaman di luar praktikum hanya bila ruangan tidak dipakai dan izin diperoleh | Pengelola laboratorium | Perlu pemeriksaan jadwal dan alur persetujuan. |
| CON-02 | Diakses lewat peramban (client-server, REST API) | ADR-001 | Antarmuka web dan API. |
| CON-03 | Basis data relasional dengan transaksi ACID | ADR-002 | Penguncian baris untuk mencegah bentrok. |
| CON-04 | Satu aplikasi modular, sesuai kapasitas tim | ADR-001, evaluasi UTS | Tidak memakai microservices. |

## 2.4 Concern arsitektural

| ID | Concern | Jenis | Catatan |
|---|---|---|---|
| CRN-01 | Menetapkan struktur awal sistem | Umum | Layered, Repository, dan State. |
| CRN-02 | Antrean penguncian saat puncak pengajuan | Risiko | Risiko R1 pada UTS. |
| CRN-03 | Satu server menjadi titik kegagalan tunggal | Risiko | Perlu cadangan dan pemantauan. |
| CRN-04 | Aturan peminjaman (KF-4) belum diuji skenario | Kebutuhan terbuka | Isi aturan ditetapkan Kepala Laboratorium. |

## 2.5 Daftar driver terpilih

| ID | Jenis | Ringkasan | Prioritas | Status |
|---|---|---|---|---|
| QA-02 | Kualitas | Tidak ada jadwal bentrok | Tinggi | Terpilih |
| QA-01 | Kualitas | Cek ketersediaan cepat | Tinggi | Terpilih |
| UC-01 | Fungsional | Lihat ketersediaan | Tinggi | Terpilih |
| UC-02 | Fungsional | Ajukan peminjaman | Tinggi | Terpilih |
| CON-01 | Kendala | Izin dan ketersediaan ruangan | Tinggi | Terpilih |
| CRN-01 | Concern | Struktur awal sistem | Tinggi | Terpilih |
| QA-03 | Kualitas | Status terlihat ≤1 menit | Sedang | Terpilih |
| CRN-03 | Concern | Server tunggal | Sedang | Dipantau |
