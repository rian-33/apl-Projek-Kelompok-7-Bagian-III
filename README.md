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

| Bagian | Cakupan | Penanggung jawab |
|---|---|---|
| Sampul dan daftar isi | Identitas proyek, anggota, dosen, dan daftar isi/gambar/tabel | Rendi (T32) |
| **BAB I – Pendahuluan** | Latar belakang, masalah, tujuan desain, jenis dan kedalaman proyek, ruang lingkup, stakeholder, serta peta power/interest | Ammar (T01) |
| **BAB II – Driver arsitektur** | Kebutuhan fungsional utama, skenario atribut kualitas, utility tree dan prioritas, kendala, concern, serta driver terpilih | Ammar (T03–T06) |
| **BAB III – Peta dan catatan iterasi ADD** | Peta iterasi dan catatan langkah ADD 2–7: tujuan, elemen, alternatif desain, tanggung jawab, antarmuka, keputusan, sketsa, analisis, dan tindak lanjut | Rendi (T07–T09) |
| **BAB IV – Desain arsitektur dan views** | Ikhtisar arsitektur, pemetaan 4+1 view, diagram arsitektur/UML, gaya dan pola desain, rancangan komponen, serta alokasi cloud | Ammar (T10, T11), Rendi (T19–T21), Adrian (T12, T16–T18, T22–T25), Fahmi (T13–T15) |
| **BAB V – Evaluasi arsitektur** | Evaluasi ATAM/SAAM, analisis dan bukti skenario, keterbatasan evaluasi, ADR, serta pelacakan driver ke keputusan | Fahmi (T26–T28, T31) |
| **BAB VI – Penutup** | Kesimpulan dan rekomendasi | Rendi (T30) |
| Daftar pustaka dan lampiran | Referensi IEEE, ADR lengkap, serta bukti studi kasus seperti wawancara, survei, atau observasi | Rendi (T32), Ammar (T02), Fahmi (T29, T31) |

## Struktur folder

```text
laporan/
├── bab-1-pendahuluan/           Ammar    T01
├── bab-2-driver-arsitektur/     Ammar    T03, T04, T05, T06
├── bab-3-iterasi-add/           Rendi    T07, T08, T09
├── bab-4-desain-arsitektur/     Ammar    T10, T11
│                                Rendi    T19, T20, T21
│                                Adrian   T12, T16, T17, T18, T22, T23, T24, T25
│                                Fahmi    T13, T14, T15
├── bab-5-evaluasi-arsitektur/   Fahmi    T26, T27, T28, T31
├── bab-6-penutup/               Rendi    T30
├── daftar-pustaka/              Rendi    T32
└── lampiran/                    Ammar    T02
                                 Fahmi    T29
diagram/
├── bab-1-pendahuluan/           Ammar    Gambar 1.1
├── bab-2-driver-arsitektur/     Ammar    Gambar 2.1
├── bab-3-iterasi-add/           Rendi    Gambar 3.1, 3.2, 3.3
└── bab-4-desain-arsitektur/     Ammar    Gambar 4.1, 4.3
                                 Rendi    Gambar 4.2, 4.11, 4.12
                                 Adrian   Gambar 4.4, 4.5, 4.6, 4.10, 4.13, 4.14, 4.15
                                 Fahmi    Gambar 4.7, 4.8, 4.9
adr/                             Fahmi    berkas ADR (T31)
bukti-data/                      Ammar    bukti wawancara (T02)
bukti-evaluasi/                  Fahmi    hasil uji (T28)
hasil/                           Rendi    PDF akhir (T32)
```

- Satu tugas satu berkas di `laporan/`, dan nama berkas diawali ID tugas.
- Satu gambar satu berkas di `diagram/`, dan nama berkas diawali nomor gambar, misalnya `gambar-4.2-blueprint.svg`.
- Folder yang belum ada dibuat oleh penanggung jawabnya saat mengunggah bagiannya.

## Pembagian tugas

Status awal mengikuti template: **Tunda** (belum tuntas dan masih dapat dilanjutkan). Setiap item memiliki satu PIC agar tanggung jawab tidak tertukar. Kolom Berkas menunjukkan nama berkas untuk setiap tugas, dan foldernya mengikuti [struktur folder](#struktur-folder). Berkas yang sudah tersedia berupa tautan.

### Muh. Ammar Samkhan

| ID | Item pekerjaan | Target keluaran | Berkas | Status |
|---|---|---|---|---|
| T01 | Konteks dan stakeholder | BAB I, §1.1–1.3, Gambar 1.1 | [T01-konteks-dan-stakeholder.md](laporan/bab-1-pendahuluan/T01-konteks-dan-stakeholder.md) | Selesai |
| T02 | Bukti observasi / wawancara | Lampiran B | [T02-bukti-wawancara.md](laporan/lampiran/T02-bukti-wawancara.md) dan folder [bukti-data/](bukti-data/) | Selesai |
| T03 | Kebutuhan fungsional | BAB II, §2.1 | [T03-kebutuhan-fungsional.md](laporan/bab-2-driver-arsitektur/T03-kebutuhan-fungsional.md) | Selesai |
| T04 | Skenario atribut kualitas | BAB II, §2.2 | [T04-skenario-atribut-kualitas.md](laporan/bab-2-driver-arsitektur/T04-skenario-atribut-kualitas.md) | Selesai |
| T05 | Utility tree dan prioritas | BAB II, §2.2, Gambar 2.1 | [T05-utility-tree-dan-prioritas.md](laporan/bab-2-driver-arsitektur/T05-utility-tree-dan-prioritas.md) | Selesai |
| T06 | Kendala, concern, dan driver | BAB II, §2.3–2.5 | [T06-kendala-concern-driver.md](laporan/bab-2-driver-arsitektur/T06-kendala-concern-driver.md) | Selesai |
| T10 | Diagram konteks | BAB IV, §4.1.1, Gambar 4.1 | [T10-diagram-konteks.md](laporan/bab-4-desain-arsitektur/T10-diagram-konteks.md) | Selesai |
| T11 | Use case diagram | BAB IV, §4.1.4, Gambar 4.3 | [T11-use-case-diagram.md](laporan/bab-4-desain-arsitektur/T11-use-case-diagram.md) | Selesai |

### Rendi Pratama

| ID | Item pekerjaan | Target keluaran | Berkas | Status |
|---|---|---|---|---|
| T07 | Iterasi ADD 1 | BAB III, §3.1–3.2, Gambar 3.1 | [T07-peta-dan-iterasi-1.md](laporan/bab-3-iterasi-add/T07-peta-dan-iterasi-1.md) | Selesai |
| T08 | Iterasi ADD 2 | BAB III, §3.2, Gambar 3.2 | [T08-iterasi-2.md](laporan/bab-3-iterasi-add/T08-iterasi-2.md) | Selesai |
| T09 | Iterasi ADD 3 | BAB III, §3.2, Gambar 3.3 | [T09-iterasi-3.md](laporan/bab-3-iterasi-add/T09-iterasi-3.md) | Selesai |
| T19 | Blueprint arsitektur | BAB IV, §4.1.2, Gambar 4.2 | [T19-blueprint.md](laporan/bab-4-desain-arsitektur/T19-blueprint.md) | Selesai |
| T20 | Gaya arsitektur terpilih | BAB IV, §4.2, Gambar 4.11 | [T20-gaya-arsitektur.md](laporan/bab-4-desain-arsitektur/T20-gaya-arsitektur.md) | Selesai |
| T21 | Pola arsitektur terpilih | BAB IV, §4.2, Gambar 4.12 | [T21-pola-arsitektur.md](laporan/bab-4-desain-arsitektur/T21-pola-arsitektur.md) | Selesai |
| T30 | Kesimpulan dan rekomendasi | BAB VI | [T30-kesimpulan-dan-rekomendasi.md](laporan/bab-6-penutup/T30-kesimpulan-dan-rekomendasi.md) | Tunda, menunggu BAB IV selesai |
| T32 | Referensi dan finalisasi | Daftar pustaka dan PDF akhir | [T32-daftar-pustaka.md](laporan/daftar-pustaka/T32-daftar-pustaka.md) dan folder `hasil/` | Tunda, menunggu semua bagian digabung |

### Muhammad Adrian

| ID | Item pekerjaan | Target keluaran | Berkas | Status |
|---|---|---|---|---|
| T12 | Class diagram | BAB IV, §4.1.5, Gambar 4.4 | [T12-class-diagram.md](laporan/bab-4-desain-arsitektur/T12-class-diagram.md) | Selesai |
| T16 | Component diagram | BAB IV, §4.1.6, Gambar 4.5 | [T16-component-diagram.md](laporan/bab-4-desain-arsitektur/T16-component-diagram.md) | Selesai |
| T17 | Package diagram | BAB IV, §4.1.7, Gambar 4.6 | [T17-package-diagram.md](laporan/bab-4-desain-arsitektur/T17-package-diagram.md) | Selesai |
| T18 | Deployment diagram | BAB IV, §4.1.11, Gambar 4.10 | [T18-deployment-diagram.md](laporan/bab-4-desain-arsitektur/T18-deployment-diagram.md) | Selesai |
| T22 | Pola desain 1: State | BAB IV, §4.2, Gambar 4.13 | [T22-pola-desain-1.md](laporan/bab-4-desain-arsitektur/T22-pola-desain-1.md) | Selesai |
| T23 | Pola desain 2: Repository | BAB IV, §4.2, Gambar 4.14 | [T23-pola-desain-2.md](laporan/bab-4-desain-arsitektur/T23-pola-desain-2.md) | Selesai |
| T24 | Pola desain 3: Adapter | BAB IV, §4.2, Gambar 4.15 | [T24-pola-desain-3.md](laporan/bab-4-desain-arsitektur/T24-pola-desain-3.md) | Selesai |
| T25 | 4+1 view dan pemetaan cloud | BAB IV, §4.1.3 dan §4.3 | [T25-pemetaan-view-dan-cloud.md](laporan/bab-4-desain-arsitektur/T25-pemetaan-view-dan-cloud.md) | Selesai |

### Muh. Fahmi Ashar

| ID | Item pekerjaan | Target keluaran | Berkas | Status |
|---|---|---|---|---|
| T13 | Sequence diagram | BAB IV, §4.1.8, Gambar 4.7 | [T13-sequence-diagram.md](laporan/bab-4-desain-arsitektur/T13-sequence-diagram.md) | Selesai |
| T14 | Activity diagram | BAB IV, §4.1.9, Gambar 4.8 | [T14-activity-diagram.md](laporan/bab-4-desain-arsitektur/T14-activity-diagram.md) | Selesai |
| T15 | State machine diagram | BAB IV, §4.1.10, Gambar 4.9 | [T15-state-machine-diagram.md](laporan/bab-4-desain-arsitektur/T15-state-machine-diagram.md) | Selesai |
| T26 | Evaluasi ATAM | BAB V, §5.1 | [T26-evaluasi-atam.md](laporan/bab-5-evaluasi-arsitektur/T26-evaluasi-atam.md) | Tunda, menunggu tinjauan kelompok serta isi RS-02 dan RS-04 |
| T27 | Matriks pelacakan driver | BAB V, §5.3 | [T27-pelacakan-driver.md](laporan/bab-5-evaluasi-arsitektur/T27-pelacakan-driver.md) | Tunda, menunggu persetujuan |
| T28 | Pengujian aktual skenario QA | BAB V, §5.1 | [T28-pengujian-skenario-qa.md](laporan/bab-5-evaluasi-arsitektur/T28-pengujian-skenario-qa.md) dan folder [bukti-evaluasi/](bukti-evaluasi/) | Tunda, menunggu persetujuan dan berkas uji pertama dari Rendi |
| T29 | Repository dan bukti kontribusi | Tautan repository dan bukti kontribusi | [T29-bukti-kontribusi.md](laporan/lampiran/T29-bukti-kontribusi.md) | Tunda, diperbarui terakhir setelah finalisasi T30 dan T32 |
| T31 | Architecture Decision Record (ADR) | BAB V, §5.2 dan Lampiran A | [T31-adr.md](laporan/bab-5-evaluasi-arsitektur/T31-adr.md) dan folder [adr/](adr/) | Tunda, menunggu persetujuan kelompok dan pencocokan dengan ADR asli |

## Rekapitulasi status

| Selesai | Tunda | Gagal | Total item |
|---:|---:|---:|---:|
| 25 | 7 | 0 | 32 |

## Panduan pembaruan

1. PIC bertanggung jawab atas target keluaran yang tercantum pada itemnya; koordinasikan perubahan pembagian tugas sebelum memindahkan PIC.
2. Perbarui status, bukti/keluaran, dan alasan atau tindak lanjut secara bersamaan. Untuk status **Tunda** atau **Gagal**, tuliskan alasan serta target baru bila memungkinkan.
3. Gunakan status **Selesai** hanya jika target keluaran tercapai dan buktinya tersedia.
4. Pertahankan ID T01–T32 agar pekerjaan mudah dilacak ke bab dan bagian laporan.
5. Perbarui rekapitulasi agar jumlah status selalu sama dengan jumlah seluruh item.
6. Lengkapi informasi proyek yang masih bertanda “Belum ditetapkan” setelah disepakati kelompok.
