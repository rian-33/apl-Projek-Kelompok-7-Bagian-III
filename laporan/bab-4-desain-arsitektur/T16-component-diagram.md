# 4.1.6 Component diagram

**Nama:** Muhammad Adrian  
**NIM:** 13020240262  
**Bagian:** T16 – Component diagram  
**Status:** Selesai

![Gambar 4.5 Component diagram](../../diagram/bab-4-desain-arsitektur/gambar-4.5-component-diagram.svg)

**Gambar 4.5** Component diagram. Driver: CRN-01, CON-04, QA-05, CRN-04

Gambar 4.5 membagi aplikasi menjadi komponen dan menunjukkan antarmuka di antaranya. Semua komponen di bawah ini dipasang sebagai satu aplikasi (ADR-001), kecuali basis data dan sistem luar.

| Komponen | Antarmuka disediakan | Bergantung pada |
|---|---|---|
| Antarmuka Web | Halaman pengguna | Controller REST API |
| Controller REST API | REST API lewat HTTPS | Lima komponen layanan |
| Layanan Autentikasi | `masuk`, `periksaAkses` | IIdentitas, IKebijakan |
| Layanan Kebijakan | `aturJadwal`, `aturHakAkses`, `simpanAturan`, `lihatAturan` | IKebijakan, IJadwal |
| Layanan Ketersediaan | `cariKetersediaan` | IJadwal |
| Layanan Status | `ambilStatus` | IPermohonan |
| Layanan Peminjaman | `ajukan`, `putuskan` | IJadwal, IPermohonan, IAudit, INotifikasi |
| Repository Kebijakan dan Jadwal | IKebijakan, IJadwal | Basis data relasional |
| Repository Audit dan Permohonan | IAudit, IPermohonan | Basis data relasional |
| Adapter Identitas | IIdentitas (PenyediaIdentitas) | SIAKAD/SSO |
| Adapter Notifikasi | INotifikasi (PengirimNotifikasi) | Gateway notifikasi |

Nama antarmuka berawalan I mewakili antarmuka repository dan integrasi pada Gambar 4.4. Pemanggilan `periksaAkses()` dan IAudit oleh layanan lain tidak digambar.
