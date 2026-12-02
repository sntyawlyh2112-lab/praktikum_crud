import sqlite3

DB_NAME = 'kampus.db'


def koneksi():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def buat_tabel():
    with koneksi() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS mahasiswa (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nim TEXT NOT NULL UNIQUE,
                nama TEXT NOT NULL,
                jurusan TEXT NOT NULL,
                angkatan INTEGER NOT NULL
            )
        """)


# CREATE
def tambah(nim, nama, jurusan, angkatan):
    try:
        with koneksi() as conn:
            conn.execute(
                "INSERT INTO mahasiswa (nim, nama, jurusan, angkatan) VALUES (?, ?, ?, ?)",
                (nim, nama, jurusan, angkatan)
            )
        print("Data berhasil ditambahkan.")
    except sqlite3.IntegrityError:
        print("Gagal: NIM sudah terdaftar.")


# READ
def tampilkan():
    with koneksi() as conn:
        rows = conn.execute(
            "SELECT * FROM mahasiswa ORDER BY nama"
        ).fetchall()

    if not rows:
        print("Belum ada data.")
        return

    print(f"{'ID':<4}{'NIM':<12}{'Nama':<25}{'Jurusan':<20}{'Angkatan'}")

    for r in rows:
        print(
            f"{r['id']:<4}{r['nim']:<12}{r['nama']:<25}"
            f"{r['jurusan']:<20}{r['angkatan']}"
        )


# UPDATE
def ubah(id_, nama, jurusan, angkatan):
    with koneksi() as conn:
        cur = conn.execute(
            "UPDATE mahasiswa SET nama=?, jurusan=?, angkatan=? WHERE id=?",
            (nama, jurusan, angkatan, id_)
        )

    print("Data diubah." if cur.rowcount else "ID tidak ditemukan.")


# DELETE
def hapus(id_):
    with koneksi() as conn:
        cur = conn.execute(
            "DELETE FROM mahasiswa WHERE id=?",
            (id_,)
        )

    print("Data dihapus." if cur.rowcount else "ID tidak ditemukan.")


def menu():
    buat_tabel()

    while True:
        print("\n=== DATA MAHASISWA ===")
        print("1. Tambah")
        print("2. Lihat")
        print("3. Ubah")
        print("4. Hapus")
        print("0. Keluar")

        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tambah(
                input("NIM: "),
                input("Nama: "),
                input("Jurusan: "),
                int(input("Angkatan: "))
            )

        elif pilih == "2":
            tampilkan()

        elif pilih == "3":
            ubah(
                int(input("ID: ")),
                input("Nama baru: "),
                input("Jurusan baru: "),
                int(input("Angkatan baru: "))
            )

        elif pilih == "4":
            hapus(int(input("ID: ")))

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    menu()
