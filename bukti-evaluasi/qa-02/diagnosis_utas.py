"""Mencari penyebab batas tunggu terlewati pada putaran pertama (lihat hasil-1 sampai hasil-3).

    python diagnosis_utas.py

Membandingkan pengaturan utas bawaan MariaDB dengan satu utas per koneksi, masing-masing tiga
kali dengan server yang baru dinyalakan. Waktu pemenang ikut dicatat karena transaksi pemenang
seharusnya tidak menunggu siapa pun.
"""
import statistics, threading, time
import uji_qa02 as u
from prototipe import SKEMA, LayananPeminjaman


def putaran(admin, nama):
    slot = (nama, *u.SLOT[1:])
    with admin.cursor() as c:
        c.execute("INSERT INTO slot_jadwal (ruangan, tanggal, jam_mulai) VALUES (%s,%s,%s)", slot)
    admin.commit()
    koneksi = [u.sambung() for _ in range(u.PENGAJU)]
    aba_aba, catatan = threading.Barrier(u.PENGAJU), []

    def kerja(i):
        aba_aba.wait()
        t = time.perf_counter()
        hasil = LayananPeminjaman(koneksi[i]).ajukan(f"MHS{i:03d}", *slot)
        catatan.append(((time.perf_counter() - t) * 1000, hasil))

    utas = [threading.Thread(target=kerja, args=(i,)) for i in range(u.PENGAJU)]
    for x in utas: x.start()
    for x in utas: x.join()
    for k in koneksi: k.close()
    pemenang = [w for w, h in catatan if h == "tersimpan"]
    return (f"pemenang {pemenang[0]:7.1f} ms, median semua {statistics.median(w for w, _ in catatan):7.1f} ms, "
            f"melewati batas tunggu {sum(h == 'batas_waktu' for _, h in catatan)}")


baris = []
for ulang in range(1, 4):
    for per_koneksi in (False, True):
        u.PER_KONEKSI = per_koneksi
        server = u.nyalakan()
        try:
            k = u.sambung(None)
            k.cursor().execute("CREATE DATABASE uji_qa02"); k.close()
            admin = u.sambung()
            for s in SKEMA: admin.cursor().execute(s)
            nama = "satu utas per koneksi" if per_koneksi else "pengaturan bawaan"
            for r in range(1, 4):
                baris.append(f"{nama}, server ke-{ulang}, putaran {r}: {putaran(admin, f'{ulang}-{r}')}")
                print(baris[-1])
            admin.close()
        finally:
            u.matikan(server)
(u.FOLDER / "hasil-diagnosis.txt").write_text("\n".join(baris) + "\n", encoding="utf-8")
