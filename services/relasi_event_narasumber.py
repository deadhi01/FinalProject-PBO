
from models.narasumber import Narasumber


class RelasiEventNarasumber:
    def __init__(self, database):
        self.__database = database

    # Mengambil daftar narasumber yang terhubung ke suatu event
    def ambil_narasumber_event(self, id_event):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                SELECT n.id_narasumber, n.nama, n.keahlian,
                       n.email, n.no_telepon
                FROM narasumber n
                JOIN event_narasumber en
                    ON n.id_narasumber = en.id_narasumber
                WHERE en.id_event = %s
                ORDER BY n.nama
            """

            cursor.execute(sql, (id_event,))
            hasil = cursor.fetchall()

            daftar = []

            for data in hasil:
                narasumber = Narasumber(
                    data[0],
                    data[1],
                    data[2],
                    data[3],
                    data[4]
                )

                daftar.append(narasumber)

            return daftar

        finally:
            koneksi.close()

    # Menghubungkan narasumber ke event
    def hubungkan(self, id_event, id_narasumber):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            # Memeriksa apakah hubungan sudah ada
            sql_cek = """
                SELECT COUNT(*)
                FROM event_narasumber
                WHERE id_event = %s
                AND id_narasumber = %s
            """

            cursor.execute(
                sql_cek,
                (id_event, id_narasumber)
            )

            if cursor.fetchone()[0] > 0:
                raise ValueError(
                    "Narasumber sudah terhubung ke event ini!"
                )

            # Menyimpan hubungan ke database
            sql = """
                INSERT INTO event_narasumber
                (id_event, id_narasumber)
                VALUES (%s, %s)
            """

            cursor.execute(
                sql,
                (id_event, id_narasumber)
            )

            koneksi.commit()
            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    # Memutus hubungan narasumber dari event
    def putuskan(self, id_event, id_narasumber):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                DELETE FROM event_narasumber
                WHERE id_event = %s
                AND id_narasumber = %s
            """

            cursor.execute(
                sql,
                (id_event, id_narasumber)
            )

            if cursor.rowcount == 0:
                raise ValueError(
                    "Hubungan event dan narasumber tidak ditemukan!"
                )

            koneksi.commit()
            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()
