# Final Project Arsitektur Perangkat Lunak

**Deskripsi Arsitektur Perangkat Lunak dengan Attribute-Driven Design (ADD) 3.0**

## Informasi proyek

| Keterangan | Isi |
|---|---|
| Kelompok | 07 |
| Kelas | Belum ditetapkan |
| Judul proyek / layanan inti | Belum ditetapkan |
| Dosen pengampu | Belum ditetapkan |
| Program studi / fakultas | Belum ditetapkan |
| Repository | Repository proyek ini |
| Pembaruan pembagian tugas | 26 Desember 2026 |
| Verifikator | Muh. Ammar Samkhan |

## Anggota kelompok

| No. | Nama | Stambuk | Tanggung jawab utama |
|---:|---|---|---|
| 1 | Muh. Ammar Samkhan | 13020240112 | Konteks dan stakeholder, kebutuhan fungsional, skenario kualitas, utility tree, kendala, concern, driver, diagram konteks, dan use case diagram |
| 2 | Rendi Pratama | 13020240184 | Catatan iterasi ADD, blueprint dan pilihan arsitektur, kesimpulan, referensi, dan finalisasi |
| 3 | Muhammad Adrian | 13020240262 | Class, component, package, dan deployment diagram; pola desain; pemetaan 4+1 view dan cloud |
| 4 | Muh. Fahmi Ashar | 13020240333 | Sequence, activity, dan state machine diagram; evaluasi ATAM, pengujian skenario QA, pelacakan driver, repository dan bukti kontribusi, serta ADR |

> PIC “SD” pada template sumber merujuk kepada **Muh. Fahmi Ashar**.

## Struktur laporan

| Bagian | Cakupan |
|---|---|
| Sampul dan daftar isi | Identitas proyek, anggota, dosen, dan daftar isi/gambar/tabel |
| **BAB I – Pendahuluan** | Latar belakang, masalah, tujuan desain, jenis dan kedalaman proyek, ruang lingkup, stakeholder, serta peta power/interest |
| **BAB II – Driver arsitektur** | Kebutuhan fungsional utama, skenario atribut kualitas, utility tree dan prioritas, kendala, concern, serta driver terpilih |
| **BAB III – Peta dan catatan iterasi ADD** | Peta iterasi dan catatan langkah ADD 2–7: tujuan, elemen, alternatif desain, tanggung jawab, antarmuka, keputusan, sketsa, analisis, dan tindak lanjut |
| **BAB IV – Desain arsitektur dan views** | Ikhtisar arsitektur, pemetaan 4+1 view, diagram arsitektur/UML, gaya dan pola desain, rancangan komponen, serta alokasi cloud |
| **BAB V – Evaluasi arsitektur** | Evaluasi ATAM/SAAM, analisis dan bukti skenario, keterbatasan evaluasi, ADR, serta pelacakan driver ke keputusan |
| **BAB VI – Penutup** | Kesimpulan dan rekomendasi |
| Daftar pustaka dan lampiran | Referensi IEEE, ADR lengkap, serta bukti studi kasus seperti wawancara, survei, atau observasi |

## Struktur folder

```text
laporan/
├── bab-3-iterasi-add/          T07, T08, T09
├── bab-4-desain-arsitektur/    T19, T20, T21
├── bab-6-penutup/              T30
└── daftar-pustaka/             T32
diagram/
├── bab-3-iterasi-add/          Gambar 3.1, 3.2, 3.3
└── bab-4-desain-arsitektur/    Gambar 4.2, 4.11, 4.12
```

- Isi laporan disimpan di `laporan/` pada folder babnya. Satu tugas satu berkas, dan nama berkas diawali ID tugas, misalnya `T12-class-diagram.md`.
- Gambar disimpan di `diagram/` pada folder bab yang sama, satu berkas untuk setiap gambar. Nama berkas diawali nomor gambar, misalnya `gambar-4.2-blueprint.svg`.
- Folder bab lain memakai nama `bab-1-pendahuluan`, `bab-2-driver-arsitektur`, `bab-5-evaluasi-arsitektur`, dan `lampiran`.
- Folder berikut dibuat saat isinya tersedia: `adr/` untuk ADR (T31), `bukti-data/` untuk bukti wawancara (T02), `bukti-evaluasi/` untuk hasil uji (T28), dan `hasil/` untuk PDF akhir (T32).

## Pembagian tugas

Status awal mengikuti template: **Tunda** (belum tuntas dan masih dapat dilanjutkan). Setiap item memiliki satu PIC agar tanggung jawab tidak tertukar.

### Muh. Ammar Samkhan

| ID | Item pekerjaan | Target keluaran | Status |
|---|---|---|---|
| T01 | Konteks dan stakeholder | BAB I, §1.1–1.3 | Tunda |
| T02 | Bukti observasi / wawancara | Lampiran B | Tunda |
| T03 | Kebutuhan fungsional | BAB II, §2.1 | Tunda |
| T04 | Skenario atribut kualitas | BAB II, §2.2 | Tunda |
| T05 | Utility tree dan prioritas | BAB II, §2.2 | Tunda |
| T06 | Kendala, concern, dan driver | BAB II, §2.3–2.5 | Tunda |
| T10 | Diagram konteks | BAB IV, §4.1.1 | Tunda |
| T11 | Use case diagram | BAB IV, §4.1.4 | Tunda |

### Rendi Pratama

| ID | Item pekerjaan | Target keluaran | Status |
|---|---|---|---|
| T07 | Iterasi ADD 1 | [BAB III, §3.1–3.2](laporan/bab-3-iterasi-add/T07-peta-dan-iterasi-1.md) | Selesai |
| T08 | Iterasi ADD 2 | [BAB III, §3.2](laporan/bab-3-iterasi-add/T08-iterasi-2.md) | Selesai |
| T09 | Iterasi ADD 3 | [BAB III, §3.2](laporan/bab-3-iterasi-add/T09-iterasi-3.md) | Selesai |
| T19 | Blueprint arsitektur | [BAB IV, §4.1.2](laporan/bab-4-desain-arsitektur/T19-blueprint.md) | Selesai |
| T20 | Gaya arsitektur terpilih | [BAB IV, §4.2](laporan/bab-4-desain-arsitektur/T20-gaya-arsitektur.md) | Selesai |
| T21 | Pola arsitektur terpilih | [BAB IV, §4.2](laporan/bab-4-desain-arsitektur/T21-pola-arsitektur.md) | Selesai |
| T30 | Kesimpulan dan rekomendasi | [BAB VI](laporan/bab-6-penutup/T30-kesimpulan-dan-rekomendasi.md) | Tunda, menunggu BAB IV selesai |
| T32 | Referensi dan finalisasi | [Daftar pustaka](laporan/daftar-pustaka/T32-daftar-pustaka.md) dan PDF akhir | Tunda, menunggu semua bagian digabung |

### Muhammad Adrian

| ID | Item pekerjaan | Target keluaran | Status |
|---|---|---|---|
| T12 | Class diagram | BAB IV, §4.1.5 | Tunda |
| T16 | Component diagram | BAB IV, §4.1.6 | Tunda |
| T17 | Package diagram | BAB IV, §4.1.7 | Tunda |
| T18 | Deployment diagram | BAB IV, §4.1.11 | Tunda |
| T22 | Pola desain 1 (nama pola ditetapkan kemudian) | BAB IV, §4.2 | Tunda |
| T23 | Pola desain 2 (nama pola ditetapkan kemudian) | BAB IV, §4.2 | Tunda |
| T24 | Pola desain 3 (nama pola ditetapkan kemudian) | BAB IV, §4.2 | Tunda |
| T25 | 4+1 view dan pemetaan cloud | BAB IV, §4.1.3 dan §4.3 | Tunda |

### Muh. Fahmi Ashar

| ID | Item pekerjaan | Target keluaran | Status |
|---|---|---|---|
| T13 | Sequence diagram | BAB IV, §4.1.8 | Tunda |
| T14 | Activity diagram | BAB IV, §4.1.9 | Tunda |
| T15 | State machine diagram | BAB IV, §4.1.10 | Tunda |
| T26 | Evaluasi ATAM | BAB V, §5.1 | Tunda |
| T27 | Matriks pelacakan driver | BAB V, §5.3 | Tunda |
| T28 | Pengujian aktual skenario QA | BAB V, §5.1 | Tunda |
| T29 | Repository dan bukti kontribusi | Tautan repository dan bukti kontribusi | Tunda |
| T31 | Architecture Decision Record (ADR) | BAB V, §5.2 dan Lampiran A | Tunda |

## Rekapitulasi status

| Selesai | Tunda | Gagal | Total item |
|---:|---:|---:|---:|
| 6 | 26 | 0 | 32 |

## Panduan pembaruan

1. PIC bertanggung jawab atas target keluaran yang tercantum pada itemnya; koordinasikan perubahan pembagian tugas sebelum memindahkan PIC.
2. Perbarui status, bukti/keluaran, dan alasan atau tindak lanjut secara bersamaan. Untuk status **Tunda** atau **Gagal**, tuliskan alasan serta target baru bila memungkinkan.
3. Gunakan status **Selesai** hanya jika target keluaran tercapai dan buktinya tersedia.
4. Pertahankan ID T01–T32 agar pekerjaan mudah dilacak ke bab dan bagian laporan.
5. Perbarui rekapitulasi agar jumlah status selalu sama dengan jumlah seluruh item.
6. Lengkapi informasi proyek yang masih bertanda “Belum ditetapkan” setelah disepakati kelompok.
