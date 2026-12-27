"""QA-02 prototype test: N concurrent requests compete for one empty slot.

Mirrors simpanJikaKosong() (ADR-003): SELECT ... FOR UPDATE, mark the slot,
then store the request and the audit row in the same transaction.
Mode "tanpa" drops the row lock and serves as the control.

Usage:
  python uji_qa02.py --port 3307 --mode kunci --putaran 40 --keluaran hasil.json
"""
import argparse
import datetime
import importlib.metadata
import json
import platform
import statistics
import threading
import time

import pymysql

DB = "uji_qa02_ulang"
LOCK_WAIT_TIMEOUT = 1205
SCHEMA = [
    f"DROP DATABASE IF EXISTS {DB}",
    f"CREATE DATABASE {DB}",
    f"""CREATE TABLE {DB}.slot_jadwal (
        id INT PRIMARY KEY, tanggal DATE NOT NULL, ruangan VARCHAR(20) NOT NULL,
        jam VARCHAR(11) NOT NULL, status VARCHAR(10) NOT NULL,
        INDEX idx_tanggal_ruangan (tanggal, ruangan)) ENGINE=InnoDB""",
    # No unique key on slot_id: only the lock may prevent a double booking.
    f"""CREATE TABLE {DB}.permohonan (
        id INT AUTO_INCREMENT PRIMARY KEY, slot_id INT NOT NULL, nim VARCHAR(20) NOT NULL,
        status VARCHAR(10) NOT NULL, INDEX (slot_id)) ENGINE=InnoDB""",
    f"""CREATE TABLE {DB}.audit (
        id INT AUTO_INCREMENT PRIMARY KEY, pelaku VARCHAR(20) NOT NULL,
        tindakan VARCHAR(30) NOT NULL, hasil VARCHAR(20) NOT NULL) ENGINE=InnoDB""",
]


def ajukan(conn, slot_id, nim, lock):
    """Run one request and return its outcome."""
    try:
        with conn.cursor() as cur:
            conn.begin()
            sql = "SELECT status FROM slot_jadwal WHERE id=%s" + (" FOR UPDATE" if lock else "")
            cur.execute(sql, (slot_id,))
            if cur.fetchone()[0] != "kosong":
                conn.rollback()
                return "ditolak"
            cur.execute("UPDATE slot_jadwal SET status='terpakai' WHERE id=%s", (slot_id,))
            cur.execute("INSERT INTO permohonan (slot_id, nim, status) VALUES (%s, %s, 'Menunggu')",
                        (slot_id, nim))
            cur.execute("INSERT INTO audit (pelaku, tindakan, hasil) VALUES (%s, 'ajukan', 'berhasil')",
                        (nim,))
            conn.commit()
            return "diterima"
    except pymysql.err.OperationalError as exc:
        conn.rollback()
        return "batas_tunggu" if exc.args[0] == LOCK_WAIT_TIMEOUT else f"galat_{exc.args[0]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=3307)
    ap.add_argument("--user", default="root")
    ap.add_argument("--password", default="")
    ap.add_argument("--mode", choices=["kunci", "tanpa"], default="kunci")
    ap.add_argument("--putaran", type=int, default=40)
    ap.add_argument("--pengajuan", type=int, default=100)
    ap.add_argument("--batas-tunggu", type=int, default=3)
    ap.add_argument("--keluaran", required=True)
    a = ap.parse_args()

    login = dict(host=a.host, port=a.port, user=a.user, password=a.password)
    admin = pymysql.connect(**login, autocommit=True)
    cur = admin.cursor()
    for stmt in SCHEMA:
        cur.execute(stmt)
    admin.select_db(DB)
    cur.executemany(
        "INSERT INTO slot_jadwal VALUES (%s, '2027-01-04', %s, '08:00-10:00', 'kosong')",
        [(i, f"Lab-{i}") for i in range(1, a.putaran + 1)])

    setting = f"SET SESSION innodb_lock_wait_timeout={a.batas_tunggu}"
    conns = [pymysql.connect(**login, database=DB, init_command=setting) for _ in range(a.pengajuan)]
    names = ("version", "version_compile_os", "thread_handling", "thread_pool_size",
             "tx_isolation", "innodb_flush_log_at_trx_commit", "max_connections")
    server = {}
    with conns[0].cursor() as c:
        for name in names + ("innodb_lock_wait_timeout",):
            c.execute("SHOW VARIABLES LIKE %s", (name,))
            row = c.fetchone()
            server[name] = row[1] if row else None
    conns[0].commit()

    started = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    rounds, times = [], []
    for slot_id in range(1, a.putaran + 1):
        barrier = threading.Barrier(a.pengajuan)
        outcome = [None] * a.pengajuan

        def worker(i):
            barrier.wait()
            t0 = time.perf_counter()
            result = ajukan(conns[i], slot_id, f"mhs-{i:03d}", a.mode == "kunci")
            outcome[i] = (result, time.perf_counter() - t0)

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(a.pengajuan)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        cur.execute("SELECT COUNT(*) FROM permohonan WHERE slot_id=%s", (slot_id,))
        stored = cur.fetchone()[0]
        count = {}
        for result, sec in outcome:
            count[result] = count.get(result, 0) + 1
            times.append(sec)
        rounds.append({"putaran": slot_id, "hasil": count, "tersimpan": stored, "bentrok": stored > 1,
                       "sesuai_target": count == {"diterima": 1, "ditolak": a.pengajuan - 1} and stored == 1,
                       "terlama_detik": round(max(s for _, s in outcome), 4)})

    summary = {
        "putaran": a.putaran,
        "putaran_bentrok": sum(r["bentrok"] for r in rounds),
        "putaran_sesuai_target": sum(r["sesuai_target"] for r in rounds),
        "putaran_dengan_batas_tunggu": sum("batas_tunggu" in r["hasil"] for r in rounds),
        "tersimpan_terbanyak_per_slot": max(r["tersimpan"] for r in rounds),
        "galat_lain": sum(n for r in rounds for k, n in r["hasil"].items() if k.startswith("galat")),
        "waktu_pengajuan_detik": {"median": round(statistics.median(times), 4),
                                  "p95": round(statistics.quantiles(times, n=20)[18], 4),
                                  "terlama": round(max(times), 4)},
    }
    report = {"mulai_utc": started, "mode": a.mode, "pengajuan_per_putaran": a.pengajuan,
              "server": server,
              "klien": {"python": platform.python_version(), "os": platform.system(),
                        "pymysql": importlib.metadata.version("pymysql")},
              "ringkasan": summary, "rincian": rounds}
    with open(a.keluaran, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1)
    print(a.keluaran, json.dumps(summary))


if __name__ == "__main__":
    main()
