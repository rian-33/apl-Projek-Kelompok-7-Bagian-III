# 4.1.10 State machine diagram

**Nama:** Muh. Fahmi Ashar  
**NIM:** 13020240333  
**Bagian:** T15 – State machine diagram  
**Status:** Selesai

![Gambar 4.9 State machine diagram Permohonan](../../diagram/bab-4-desain-arsitektur/gambar-4.9-state-machine-diagram.svg)

**Gambar 4.9** State machine diagram Permohonan. Driver: UC-03, UC-04, QA-03, CON-02

Gambar 4.9 menunjukkan perubahan status satu objek Permohonan. Status awalnya Menunggu, yaitu setelah pengajuan berhasil disimpan. Operasi `setujui()` mengubahnya menjadi Diterima dan slot tetap terpakai. Operasi `tolak(alasan)` mengubahnya menjadi Ditolak. Slotnya kemudian dilepas lewat `lepaskan(slot)` milik JadwalRepository supaya dapat diajukan lagi.

Hanya permohonan Menunggu yang dapat diputuskan (ADR-004). Karena itu, dari Diterima dan Ditolak hanya ada panah ke status akhir (_final state_). Artinya, siklus keputusan sudah selesai, sedangkan status terakhirnya tetap tersimpan dan dapat dilihat mahasiswa. Aturan ini dijaga oleh kelas StatusPermohonan, sedangkan hak pemberi keputusan diperiksa lebih dulu lewat `periksaAkses()` (ADR-006).

Pemeriksaan oleh laboran belum memiliki status sendiri. Status Kedaluwarsa juga tidak digambar karena baru berupa usulan (CRN-05). Akibatnya, permohonan yang tidak diputuskan tetap Menunggu dan slotnya tetap terpakai.
