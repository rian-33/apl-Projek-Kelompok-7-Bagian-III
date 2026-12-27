# T01 — Konteks dan Stakeholder

## 1.1 Latar belakang dan masalah utama 

Layanan Peminjaman Ruang Laboratorium FIKOM UMI berada di bawah subsistem Layanan Pendukung Kampus pada Smart Campus UMI. Mahasiswa boleh memakai laboratorium di luar jadwal praktikum selama ruangan tidak dipakai kegiatan lain dan izin sudah diperoleh. Saat ini izin diajukan dengan menemui atau menghubungi laboran.

**Masalah utama:** mahasiswa belum dapat mengetahui ketersediaan laboratorium secara mandiri dan harus bertanya langsung kepada laboran.

**Dampak:** mahasiswa bergantung pada laboran, dan ada potensi benturan jadwal penggunaan laboratorium.

**Bukti:** wawancara mahasiswa (R1) dan asisten laboratorium (R2), lihat [T02](../lampiran/T02-bukti-wawancara.md).

## 1.2 Tujuan desain dan jenis proyek (Design Purpose)

| Aspek | Isian |
|---|---|
| Tujuan desain | Merancang arsitektur agar mahasiswa dapat melihat ketersediaan, mengajukan peminjaman, dan memantau status secara mandiri tanpa jadwal bentrok. |
| Jenis proyek | Greenfield pada domain yang sudah dikenal (proses saat ini masih manual). |
| Kedalaman desain | Rancangan arsitektur; belum ada implementasi. |
| Kriteria keberhasilan | Target usulan QA-01 s.d. QA-03 memiliki rancangan yang menjawabnya dan dapat diuji. |

## 1.3 Ruang lingkup dan stakeholder

**Termasuk:** informasi ketersediaan dan jadwal, pengajuan peminjaman, keputusan persetujuan atau penolakan, status permohonan, aturan penggunaan, serta pengaturan jadwal dan kebijakan.

**Tidak termasuk:** peminjaman alat secara terpisah.

| Stakeholder | Peran | Power | Interest | Concern utama |
|---|---|---|---|---|
| Mahasiswa | Mengajukan peminjaman dan memakai fasilitas | Rendah | Tinggi | Mengetahui ketersediaan dan status tanpa bertanya langsung |
| Laboran | Operasional harian dan melayani pengajuan | Rendah | Tinggi | Jadwal tertata dan tidak bentrok |
| Asisten Laboratorium | Membantu kegiatan dan mengawasi pemakaian | Rendah | Tinggi | Mengetahui siapa memakai ruangan dan kapan |
| Kepala Laboratorium | Mengatur jadwal, memberi izin, mengelola fasilitas | Tinggi | Tinggi | Penggunaan tertib, fasilitas terjaga, jadwal tidak bentrok |

![Gambar 1.1](../../diagram/bab-1-pendahuluan/gambar-1.1-peta-stakeholder.png)

**Gambar 1.1** Peta power/interest stakeholder. Penilaian power dan interest adalah analisis tim.  
