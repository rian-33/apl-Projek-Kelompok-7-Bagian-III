# T05 — Utility Tree dan Prioritas

| Nama | NIM | Status |
|---|---|---|
| Muh. Ammar Samkhan | 13020240112 | **Selesai** |

## 2.2 Utility tree

![Gambar 2.1](../../diagram/bab-2-driver-arsitektur/gambar-2.1-utility-tree.png)

**Gambar 2.1** Utility tree • QA-01 s.d. QA-03 • (kepentingan bisnis, kesulitan teknis): H = tinggi, M = sedang, L = rendah.

## Prioritas

| Atribut | Penyempurnaan | ID QA | Penting / sulit | Alasan |
|---|---|---|---|---|
| Reliability | Konsistensi jadwal | QA-02 | H / H | Ketersediaan hanya dapat dipercaya bila satu slot tidak diberikan dua kali; sulit dibuat dan diuji. |
| Performance | Kecepatan cek ketersediaan | QA-01 | H / M | Langsung menjawab masalah utama. |
| Usability | Kemudahan melihat status | QA-03 | M / L | Mendukung masalah utama; penerapan sederhana. |

Urutan evaluasi: **QA-02 → QA-01 → QA-03**.
