# T04 — Skenario Atribut Kualitas

| Nama | NIM | Status |
|---|---|---|
| Muh. Ammar Samkhan | 13020240112 | **Selesai** |

## 2.2 Skenario atribut kualitas

### QA-01 — Performance

**Sumber target:** ASR-1 (target usulan)

| Aspek | Isian |
|---|---|
| Sumber | Mahasiswa FIKOM |
| Stimulus | 300 mahasiswa membuka halaman ketersediaan bersamaan |
| Artefak | Layanan Ketersediaan dan Basis Data Jadwal |
| Lingkungan | Operasi normal pada jam sibuk |
| Respons | Menampilkan ruangan kosong dan terpakai beserta jadwal |
| Ukuran respons | Minimal 95% permintaan tampil dalam maksimal 2 detik |

**Pengukuran:** Uji beban dengan 300 pengguna simulasi, lalu ukur waktu respons. **Status:** belum diuji.

### QA-02 — Reliability

**Sumber target:** ASR-2 (target usulan)

| Aspek | Isian |
|---|---|
| Sumber | Mahasiswa FIKOM |
| Stimulus | 100 mahasiswa mengajukan ruang, tanggal, dan jam yang sama bersamaan |
| Artefak | Layanan Peminjaman dan Basis Data Jadwal |
| Lingkungan | Operasi normal, slot masih kosong |
| Respons | Meloloskan satu permohonan dan menolak lainnya dengan pemberitahuan |
| Ukuran respons | 1 diterima, 99 ditolak, 0 jadwal bentrok |

**Pengukuran:** Uji permintaan serentak pada satu slot, lalu periksa data yang tersimpan. **Status:** belum diuji.

### QA-03 — Usability

**Sumber target:** ASR-3 (target usulan)

| Aspek | Isian |
|---|---|
| Sumber | Pemberi keputusan dan mahasiswa |
| Stimulus | Permohonan disetujui atau ditolak |
| Artefak | Layanan Status dan antarmuka mahasiswa |
| Lingkungan | Operasi normal |
| Respons | Memperbarui dan menampilkan status tanpa mahasiswa menghubungi pengelola |
| Ukuran respons | Status terlihat maksimal 1 menit |

**Pengukuran:** Ukur selisih waktu keputusan dengan tampilnya status. **Status:** belum diuji.
