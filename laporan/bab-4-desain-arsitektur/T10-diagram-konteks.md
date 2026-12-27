# T10 — Diagram Konteks

| Nama | NIM | Status |
|---|---|---|
| Muh. Ammar Samkhan | 13020240112 | **Selesai** |

## 4.1.1 Diagram konteks

![Gambar 4.1](../../diagram/bab-4-desain-arsitektur/gambar-4.1-diagram-konteks.png)

**Gambar 4.1** Diagram konteks • UC-01 s.d. UC-06 • Elips adalah layanan, kotak adalah entitas luar, panah adalah aliran data.

| Entitas | Masukan ke layanan | Keluaran dari layanan |
|---|---|---|
| Mahasiswa | Cek ketersediaan, pengajuan | Ketersediaan, status, aturan |
| Laboran | Validasi / keputusan permohonan | Daftar permohonan masuk |
| Asisten Laboratorium | Permintaan melihat jadwal | Jadwal pemakaian ruangan |
| Kepala Laboratorium | Jadwal, kebijakan, keputusan izin | Rekap jadwal dan pemakaian |
