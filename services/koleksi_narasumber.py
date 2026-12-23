
from models.narasumber import Narasumber


class KoleksiNarasumber:
    def __init__(self, database):
        self.__database = database
        self.__items = []

    # Mengambil data narasumber dari MySQL
    def muat_data(self):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                SELECT id_narasumber, nama, keahlian,
                       email, no_telepon
                FROM narasumber
            """

            cursor.execute(sql)
            hasil = cursor.fetchall()

            self.__items = []

            for data in hasil:
                narasumber = Narasumber(
                    data[0],
                    data[1],
                    data[2],
                    data[3],
                    data[4]
                )

                self.__items.append(narasumber)

            return self.__items

        finally:
            koneksi.close()

    # Menampilkan seluruh narasumber
    def tampilkan_narasumber(self):
        return self.__items

    # Menambahkan narasumber baru
    def tambah_narasumber(self, narasumber):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                INSERT INTO narasumber
                (nama, keahlian, email, no_telepon)
                VALUES (%s, %s, %s, %s)
            """

            nilai = (
                narasumber.nama,
                narasumber.keahlian,
                narasumber.email,
                narasumber.no_telepon
            )

            cursor.execute(sql, nilai)
            koneksi.commit()

            narasumber.id_narasumber = cursor.lastrowid
            self.__items.append(narasumber)

            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    # Mengubah data narasumber
    def ubah_narasumber(self, narasumber):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                UPDATE narasumber
                SET nama = %s,
                    keahlian = %s,
                    email = %s,
                    no_telepon = %s
                WHERE id_narasumber = %s
            """

            nilai = (
                narasumber.nama,
                narasumber.keahlian,
                narasumber.email,
                narasumber.no_telepon,
                narasumber.id_narasumber
            )

            cursor.execute(sql, nilai)

            if cursor.rowcount == 0:
                raise ValueError("Narasumber tidak ditemukan!")

            koneksi.commit()
            self.muat_data()

            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    # Menghapus data narasumber
    def hapus_narasumber(self, id_narasumber):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                DELETE FROM narasumber
                WHERE id_narasumber = %s
            """

            cursor.execute(sql, (id_narasumber,))

            if cursor.rowcount == 0:
                raise ValueError("Narasumber tidak ditemukan!")

            koneksi.commit()

            self.__items = [
                narasumber for narasumber in self.__items
                if narasumber.id_narasumber != id_narasumber
            ]

            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()
