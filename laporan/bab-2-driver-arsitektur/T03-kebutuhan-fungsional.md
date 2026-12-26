# T03 — Kebutuhan Fungsional

## 2.1 Kebutuhan fungsional utama (Primary Functionality)

| ID | Use case | Deskripsi | Alasan arsitektural |
|---|---|---|---|
| UC-01 | Lihat ketersediaan dan jadwal (KF-1) | Menampilkan ruangan kosong atau terpakai beserta jadwalnya. | Harus cepat saat diakses bersamaan (QA-01). |
| UC-02 | Ajukan peminjaman (KF-2) | Mahasiswa mengajukan peminjaman laboratorium. | Pengajuan serentak tidak boleh menghasilkan bentrok (QA-02). |
| UC-03 | Lihat status permohonan (KF-3) | Menampilkan status menunggu, diterima, atau ditolak. | Status harus segera terlihat (QA-03). |
| UC-04 | Lihat aturan penggunaan (KF-4) | Menyediakan aturan dan persyaratan. | Aturan ditetapkan pengelola dan dapat berubah. |
| UC-05 | Atur jadwal dan kebijakan (KF-5) | Kepala Laboratorium mengatur jadwal dan kebijakan. | Memerlukan pembatasan hak akses. |
| UC-06 | Putuskan permohonan (KF-2) | Menyetujui atau menolak permohonan. | Hanya status menunggu yang boleh diputuskan. |

UC-06 adalah bagian keputusan dari KF-2 yang dipisahkan karena pelakunya berbeda dari pengaju.
