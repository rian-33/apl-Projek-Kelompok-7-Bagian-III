"""Uji QA-02: 100 pengajuan serentak pada satu slot, diulang 20 kali.

    python uji_qa02.py               pengaturan utas bawaan MariaDB
    python uji_qa02.py per-koneksi   satu utas server untuk setiap koneksi

Server MariaDB dari folder mariadb/ dinyalakan sementara di 127.0.0.1:3399 dengan folder data
baru (data-<waktu>), lalu dimatikan lagi setelah uji selesai. Uji pembanding tanpa penguncian
dijalankan untuk memastikan skrip ini memang dapat mendeteksi jadwal bentrok.
"""
import csv, platform, statistics, subprocess, sys, threading, time
from datetime import datetime
from pathlib import Path
import pymysql
from prototipe import BATAS_TUNGGU, SKEMA, LayananPeminjaman

FOLDER = Path(__file__).resolve().parent
PORT, PENGAJU, ULANGAN = 3399, 100, 20
PER_KONEKSI = sys.argv[1:] == ["per-koneksi"]
SLOT = ("Lab Uji", "2026-12-28", "08:00:00")


def sambung(db="uji_qa02"):
    return pymysql.connect(host="127.0.0.1", port=PORT, user="root", password="", database=db,
                           init_command=f"SET SESSION innodb_lock_wait_timeout={BATAS_TUNGGU}")


def nyalakan():
    bin_ = next((FOLDER / "mariadb").glob("**/bin/mariadbd.exe")).parent
    data = FOLDER / f"data-{datetime.now():%Y%m%d-%H%M%S}"
    subprocess.run([bin_ / "mariadb-install-db.exe", f"--datadir={data}"], check=True, capture_output=True)
    p = subprocess.Popen([bin_ / "mariadbd.exe", "--no-defaults", f"--datadir={data}", f"--port={PORT}",
                          "--bind-address=127.0.0.1", "--max-connections=200", "--console",
                          *(["--thread-handling=one-thread-per-connection"] if PER_KONEKSI else [])],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        try:
            sambung(None).close()
            return p
        except pymysql.err.OperationalError:
            if p.poll() is not None:
                raise RuntimeError("server MariaDB berhenti sebelum siap")
            time.sleep(0.5)
    p.terminate()
    raise RuntimeError("server MariaDB tidak siap dalam 30 detik")


def matikan(p):
    """hanya mematikan server yang dinyalakan skrip ini"""
    try:
        sambung(None).cursor().execute("SHUTDOWN")
    except pymysql.err.Error:
        pass
    try:
        p.wait(30)
    except subprocess.TimeoutExpired:
        p.terminate()


def satu_putaran(admin, nomor, pakai_kunci):
    slot = (f"{SLOT[0]} {nomor}", *SLOT[1:])  # setiap putaran memakai slot baru
    with admin.cursor() as c:
        c.execute("INSERT INTO slot_jadwal (ruangan, tanggal, jam_mulai) VALUES (%s,%s,%s)", slot)
        id_slot = c.lastrowid
    admin.commit()

    koneksi = [sambung() for _ in range(PENGAJU)]  # dibuka lebih dulu agar semua mulai bersamaan
    aba_aba = threading.Barrier(PENGAJU)
    catatan = [None] * PENGAJU

    def kerja(i):
        layanan = LayananPeminjaman(koneksi[i], pakai_kunci)
        aba_aba.wait()
        mulai = time.perf_counter()
        try:
            hasil = layanan.ajukan(f"MHS{i:03d}", *slot)
        except Exception as e:
            hasil = f"galat: {e}"
        catatan[i] = (hasil, mulai, time.perf_counter())

    utas = [threading.Thread(target=kerja, args=(i,)) for i in range(PENGAJU)]
    for u in utas: u.start()
    for u in utas: u.join()
    for k in koneksi: k.close()

    # dihitung dari basis data, bukan dari jawaban layanan
    with admin.cursor() as c:
        c.execute("SELECT COUNT(*) FROM permohonan WHERE id_slot=%s", (id_slot,))
        di_db = c.fetchone()[0]
    admin.commit()
    hasil = [h for h, _, _ in catatan]
    peristiwa = sorted([(m, 1) for _, m, _ in catatan] + [(s, -1) for _, _, s in catatan])
    aktif = puncak = 0
    for _, delta in peristiwa:
        aktif += delta
        puncak = max(puncak, aktif)
    return {
        "tersimpan_di_db": di_db,
        "bentrok": max(di_db - 1, 0),
        "ditolak": hasil.count("ditolak"),
        "batas_waktu": hasil.count("batas_waktu"),
        "galat": sum(h.startswith("galat") for h in hasil),
        "aktif_bersamaan": puncak,
        "terlama_ms": round(max(s - m for _, m, s in catatan) * 1000, 1),
        "total_ms": round((max(s for _, _, s in catatan) - min(m for _, m, _ in catatan)) * 1000, 1),
    }


def ringkas(nama, baris):
    lulus = sum(b["tersimpan_di_db"] == 1 and b["ditolak"] == PENGAJU - 1 for b in baris)
    simpan = [b["tersimpan_di_db"] for b in baris]
    puncak = [b["aktif_bersamaan"] for b in baris]
    lama = [b["terlama_ms"] for b in baris]
    return "\n".join([
        nama,
        f"  putaran sesuai target (1 tersimpan, {PENGAJU - 1} ditolak): {lulus} dari {len(baris)}",
        f"  permohonan tersimpan per putaran: {min(simpan)} sampai {max(simpan)}",
        f"  jumlah bentrok: {sum(b['bentrok'] for b in baris)}",
        f"  melewati batas tunggu: {sum(b['batas_waktu'] for b in baris)}; galat: {sum(b['galat'] for b in baris)}",
        f"  pengajuan aktif bersamaan (puncak per putaran): {min(puncak)} sampai {max(puncak)}",
        f"  waktu pengajuan terlama: median {statistics.median(lama):.1f} ms, maksimum {max(lama):.1f} ms",
    ])


def main():
    server = nyalakan()
    try:
        k = sambung(None)
        c = k.cursor()
        c.execute("SELECT VERSION(), @@thread_handling"); versi, utas_server = c.fetchone()
        c.execute("CREATE DATABASE uji_qa02"); k.close()
        admin = sambung()
        for s in SKEMA: admin.cursor().execute(s)
        semua, nomor = {}, 0
        for nama, kunci in (("dengan penguncian (ADR-003)", True), ("pembanding tanpa penguncian", False)):
            semua[nama] = []
            for _ in range(ULANGAN):
                nomor += 1
                semua[nama].append(satu_putaran(admin, nomor, kunci))
        admin.close()
    finally:
        matikan(server)

    ke = 1 + len(list(FOLDER.glob("hasil-*.csv")))  # hasil lama tidak ditimpa
    with open(FOLDER / f"hasil-{ke}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["uji", "putaran", *next(iter(semua.values()))[0]])
        for nama, baris in semua.items():
            for i, b in enumerate(baris, 1): w.writerow([nama, i, *b.values()])
    teks = "\n".join([
        "Hasil uji QA-02", f"Waktu: {datetime.now():%d-%m-%Y %H:%M}",
        f"Lingkungan: MariaDB {versi}, Python {platform.python_version()}, {platform.system()} {platform.release()}, klien dan server pada satu komputer",
        f"Pengaturan utas server: {utas_server}",
        f"Beban: {PENGAJU} pengajuan serentak pada satu slot, {ULANGAN} putaran, batas tunggu kunci {BATAS_TUNGGU} detik", "",
        *(ringkas(n, b) + "\n" for n, b in semua.items())])
    (FOLDER / f"hasil-{ke}.txt").write_text(teks, encoding="utf-8")
    print(teks)


if __name__ == "__main__":
    main()
