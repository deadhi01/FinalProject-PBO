
from database.connection import MySQLDatabase


if __name__ == "__main__":
    db = MySQLDatabase()
    koneksi = db.connect()

    if koneksi:
        print("Koneksi database berhasil!")

        koneksi.close()
    else:
        print("Koneksi database gagal!")
