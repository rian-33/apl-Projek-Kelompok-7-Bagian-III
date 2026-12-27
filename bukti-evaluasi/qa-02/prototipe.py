"""Prototipe penyimpanan slot sesuai ADR-003 (hanya bagian yang diuji untuk QA-02)."""
import pymysql

BATAS_TUNGGU = 3  # detik, sesuai usulan ADR-003

SKEMA = [
    """CREATE TABLE slot_jadwal (
        id INT PRIMARY KEY AUTO_INCREMENT,
        ruangan VARCHAR(30) NOT NULL,
        tanggal DATE NOT NULL,
        jam_mulai TIME NOT NULL,
        status ENUM('KOSONG','TERPAKAI') NOT NULL DEFAULT 'KOSONG',
        UNIQUE KEY satu_slot (ruangan, tanggal, jam_mulai)
    ) ENGINE=InnoDB""",
    """CREATE TABLE permohonan (
        id INT PRIMARY KEY AUTO_INCREMENT,
        nim VARCHAR(20) NOT NULL,
        id_slot INT NOT NULL,
        status ENUM('Menunggu','Diterima','Ditolak') NOT NULL DEFAULT 'Menunggu',
        FOREIGN KEY (id_slot) REFERENCES slot_jadwal(id)
    ) ENGINE=InnoDB""",
]


class JadwalRepositoryDB:
    def __init__(self, koneksi, pakai_kunci=True):
        self.kon, self.pakai_kunci = koneksi, pakai_kunci

    def simpan_jika_kosong(self, ruangan, tanggal, jam_mulai):
        """Mengembalikan id slot jika berhasil dipesan, atau None jika slot sudah terisi."""
        sql = "SELECT id, status FROM slot_jadwal WHERE ruangan=%s AND tanggal=%s AND jam_mulai=%s"
        if self.pakai_kunci:
            sql += " FOR UPDATE"  # permintaan lain pada baris ini menunggu di sini
        with self.kon.cursor() as c:
            c.execute(sql, (ruangan, tanggal, jam_mulai))
            baris = c.fetchone()
            if baris is None or baris[1] != "KOSONG":
                return None
            c.execute("UPDATE slot_jadwal SET status='TERPAKAI' WHERE id=%s", (baris[0],))
            return baris[0]


class PermohonanRepositoryDB:
    def __init__(self, koneksi):
        self.kon = koneksi

    def simpan(self, nim, id_slot):
        with self.kon.cursor() as c:
            c.execute("INSERT INTO permohonan (nim, id_slot) VALUES (%s, %s)", (nim, id_slot))


class LayananPeminjaman:
    def __init__(self, koneksi, pakai_kunci=True):
        self.kon = koneksi
        self.jadwal = JadwalRepositoryDB(koneksi, pakai_kunci)
        self.permohonan = PermohonanRepositoryDB(koneksi)

    def ajukan(self, nim, ruangan, tanggal, jam_mulai):
        """Slot dan permohonan disimpan dalam satu transaksi."""
        self.kon.begin()
        try:
            id_slot = self.jadwal.simpan_jika_kosong(ruangan, tanggal, jam_mulai)
            if id_slot is None:
                self.kon.rollback()
                return "ditolak"
            self.permohonan.simpan(nim, id_slot)
            self.kon.commit()
            return "tersimpan"
        except pymysql.err.OperationalError as e:
            self.kon.rollback()
            if e.args[0] == 1205:  # melewati batas tunggu kunci
                return "batas_waktu"
            raise
