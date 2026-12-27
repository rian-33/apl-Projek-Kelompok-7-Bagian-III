# 3.2 Catatan iterasi 2

**Nama:** Rendi Pratama  
**NIM:** 13020240184  
**Bagian:** T08 – Iterasi ADD 2  
**Status:** Selesai

Tanggal: 26 Desember 2026. Rujukan: hasil iterasi 1 pada Gambar 3.1.

## Langkah 2. Tujuan iterasi dan driver terpilih

**Tabel 3.8** Tujuan dan driver iterasi 2

| Aspek | Isian |
|---|---|
| Tujuan iterasi | Merancang elemen yang menampilkan ketersediaan ruangan dan menyimpan pengajuan tanpa jadwal bentrok. |
| ID driver dan alasan pemilihan | UC-01 dan UC-02 adalah fungsi utama layanan. QA-01 dan QA-02 menentukan cara data dibaca dan disimpan, dan CON-01 mendahulukan jadwal akademik. Penguncian untuk QA-02 dapat memperlambat permintaan lain, sehingga berlawanan dengan QA-01. |

## Langkah 3. Elemen yang disempurnakan

**Tabel 3.9** Elemen yang disempurnakan pada iterasi 2

| Elemen | Kondisi awal / alasan dipilih |
|---|---|
| Lapisan aplikasi | Belum dibagi menjadi layanan. UC-01 dan UC-02 dijalankan di lapisan ini. |
| Lapisan akses data | Belum ada operasi untuk slot, yang menentukan QA-01, QA-02, dan CON-01. |

## Langkah 4. Konsep desain dan alternatif

**Tabel 3.10** Alternatif konsep iterasi 2

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
|---|---|---|---|---|
| UC-01, QA-01 | Indeks tanggal dan ruangan | Data yang tampil selalu terbaru | Penyimpanan sedikit lebih lambat | Dipilih |
| UC-01, QA-01 | _Cache_ jadwal | Beban basis data berkurang | Data dapat tertinggal dari jadwal terbaru | Tidak |
| UC-02, QA-02 | Penguncian pesimistis per slot | Slot diperiksa dan disimpan di satu tempat | Pengajuan pada slot yang sama harus antre | Dipilih |
| UC-02, QA-02 | Penguncian optimistis | Tidak ada antrean | Setiap layanan harus menangani konflik versi | Tidak |
| QA-02 | Repository | Penyimpanan slot hanya lewat satu operasi | Jumlah kelas bertambah | Dipilih |
| QA-02 | SQL di setiap layanan | Kelas lebih sedikit | Pemeriksaan slot dapat terlewat | Tidak |
| CON-01 | Slot akademik ditandai di tabel slot | Pemeriksaan slot cukup dari satu sumber | Jadwal harus diisi sebelum peminjaman dibuka | Dipilih |
| CON-01 | Jadwal akademik diperiksa terpisah | Jadwal tidak perlu disalin | Dua sumber harus selalu cocok | Tidak |

_Cache_ tidak dipilih karena data jadwal laboratorium FIKOM relatif kecil dan informasi ketersediaan harus benar. Penguncian dibatasi per slot supaya pengajuan untuk slot lain tidak ikut menunggu. Tim mengasumsikan waktu pemakaian dapat dibagi menjadi slot tetap.

## Langkah 5. Instans elemen, tanggung jawab dan antarmuka

**Tabel 3.11** Elemen dan antarmuka iterasi 2

| Elemen | Tanggung jawab | Antarmuka / kontrak |
|---|---|---|
| LayananKetersediaan | Menyusun daftar ruangan kosong dan terpakai | `cariKetersediaan(tanggal): List<SlotJadwal>` |
| LayananPeminjaman | Memproses pengajuan dalam satu transaksi | `ajukan(permohonan): Hasil` |
| JadwalRepository | Membaca, mengunci, dan menyimpan slot | `cariByTanggal(tanggal): List<SlotJadwal>`, `simpanJikaKosong(slot): Boolean`, `lepaskan(slot)` |
| PermohonanRepository | Menyimpan dan membaca permohonan | `simpan(p)`, `cariById(id): Permohonan`, `cariByNim(nim): List<Permohonan>`, `perbarui(p)` |

## Langkah 6. Sketsa view dan keputusan desain

![Gambar 3.2 Sketsa hasil iterasi 2](../../diagram/bab-3-iterasi-add/gambar-3.2-sketsa-iterasi-2.svg)

**Gambar 3.2** Sketsa hasil iterasi 2. Driver: UC-01, UC-02, QA-01, QA-02

**Tabel 3.12** Keputusan desain iterasi 2

| Keputusan / lokasi | Driver | Rasional / asumsi | ID ADR |
|---|---|---|---|
| Indeks tanggal, ruangan (tabel slot) | UC-01, QA-01 | Halaman hanya membaca data yang dibutuhkan | ADR-002 |
| Penguncian di `simpanJikaKosong()` | UC-02, QA-02, CON-01 | Batas tunggu kunci 3 detik (usulan) | ADR-003 |
| Repository (lapisan akses data) | QA-02 | Penyimpanan slot lewat satu operasi | ADR-003 |

## Langkah 7. Analisis dan tinjauan

**Tabel 3.13** Tinjauan driver iterasi 2

| Driver | Status | Bukti / alasan | Risiko / tindak lanjut |
|---|---|---|---|
| UC-01, QA-01 | Sebagian | Indeks ditetapkan, belum diukur | Uji beban 300 pengguna |
| UC-02, QA-02 | Sebagian | 0 bentrok pada prototipe (Tabel 5.4) | Uji lewat REST API. Pengajuan yang antre dapat menghabiskan utas server (RS-01) |
| CON-01 | Sebagian | Slot akademik ditandai terpakai | Cara mengisi jadwal akademik belum dirancang |

Permohonan berstatus Menunggu belum dapat diputuskan. Alurnya dirancang pada iterasi 3.
