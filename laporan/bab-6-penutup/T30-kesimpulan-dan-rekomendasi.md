# BAB VI Penutup

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T30 – Kesimpulan dan rekomendasi  
**Status:** Selesai

## 6.1 Kesimpulan dan rekomendasi

Laporan ini merancang arsitektur Layanan Peminjaman Ruang Laboratorium FIKOM UMI agar mahasiswa dapat mengetahui ketersediaan ruangan tanpa bertanya kepada laboran. Rancangannya memakai gaya Client-Server dan pola Layered, ditambah pola desain State, Repository, dan Adapter. Enam keputusan utamanya dicatat pada ADR-001 sampai ADR-006 dan sudah disetujui kelompok.

Ketiga tujuan desain sudah memiliki rancangan, tetapi buktinya belum sama kuat. Layanan Ketersediaan dirancang untuk menampilkan ketersediaan ruangan, dan waktu tampilnya belum diukur. Pencegahan dua peminjaman pada slot yang sama sudah diuji dua kali pada prototipe. Dari 360 putaran dengan penguncian, tidak ada jadwal yang bentrok. Pada 3 putaran di uji pertama, sebagian pengajuan melewati batas tunggu 3 detik karena pengaturan utas server. Menurut perhitungan, status permohonan tampil paling lama sekitar 32 detik setelah keputusan disimpan.

Sembilan driver prioritas tinggi sudah terhubung dengan keputusan, diagram, dan evaluasi, tetapi semuanya masih berstatus Sebagian. Dua driver belum tertangani, yaitu ketersediaan layanan (QA-06) dan batas waktu permohonan Menunggu (CRN-05). Target pemeliharaan (QA-05) baru terpenuhi untuk pergantian pemberi persetujuan, sedangkan penambahan tahap persetujuan masih memerlukan perubahan kode.

Risiko terbesar yang tersisa adalah satu server sebagai titik kegagalan tunggal (RS-06). Jika server mati, mahasiswa kembali bergantung pada laboran. Kebutuhan pada laporan ini juga baru berasal dari dua narasumber dan pengalaman anggota tim. Kewenangan persetujuan (A-01) dan pemakaian SIAKAD/SSO (A-02) belum dikonfirmasi.

Tim menyarankan langkah berikut untuk melanjutkan rancangan ini.

1. Konfirmasi A-01 kepada Kepala Laboratorium dan A-02 kepada pengelola SIAKAD.
2. Rancang pemantauan, pencadangan, dan pemulihan server untuk memenuhi QA-06.
3. Tentukan batas waktu permohonan Menunggu dan perlakuan slot setelah batas itu lewat (CRN-05).
4. Putuskan apakah tahapan persetujuan disimpan sebagai data agar QA-05 terpenuhi.
5. Ulangi uji QA-02 lewat REST API, lalu uji QA-01, QA-03, dan QA-04 dengan cara uji pada BAB II.
6. Wawancarai lebih banyak mahasiswa dan laboran, lalu catat jumlah permohonan dan jadwal yang bentrok.
