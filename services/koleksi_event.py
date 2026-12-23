
from models.event import Event


class KoleksiEvent:
    def __init__(self, database):
        self.__database = database
        self.__items = []

    # Mengambil data event dari MySQL
    def muat_data(self):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                SELECT id_event, nama_event, deskripsi,
                       lokasi, tanggal, kuota, id_panitia
                FROM events
            """

            cursor.execute(sql)
            hasil = cursor.fetchall()

            self.__items = []

            for data in hasil:
                event = Event(
                    data[0],
                    data[1],
                    data[2],
                    data[3],
                    data[4],
                    data[5],
                    data[6]
                )

                self.__items.append(event)

            return self.__items

        finally:
            koneksi.close()

    # Menampilkan seluruh event
    def tampilkan_event(self):
        return self.__items

    
    # Mencari event berdasarkan nama
    def cari_event(self, kata_kunci):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                SELECT id_event, nama_event, deskripsi,
                       lokasi, tanggal, kuota, id_panitia
                FROM events
                WHERE nama_event LIKE %s
            """

            cursor.execute(sql, (f"%{kata_kunci}%",))
            hasil = cursor.fetchall()

            daftar_event = []

            for data in hasil:
                event = Event(
                    id_event=data[0],
                    nama_event=data[1],
                    deskripsi=data[2],
                    lokasi=data[3],
                    tanggal=data[4],
                    kuota=data[5],
                    id_panitia=data[6]
                )

                daftar_event.append(event)

            return daftar_event

        except Exception as e:
            raise Exception(f"Gagal mencari event: {e}")

        finally:
            koneksi.close()


    # Menambahkan event baru
    def tambah_event(self, event):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                INSERT INTO events
                (nama_event, deskripsi, lokasi,
                 tanggal, kuota, id_panitia)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            nilai = (
                event.nama_event,
                event.deskripsi,
                event.lokasi,
                event.tanggal,
                event.kuota,
                event.id_panitia
            )

            cursor.execute(sql, nilai)
            koneksi.commit()

            event.id_event = cursor.lastrowid
            self.__items.append(event)

            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    # Mengubah data event
    def ubah_event(self, event):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = """
                UPDATE events
                SET nama_event = %s,
                    deskripsi = %s,
                    lokasi = %s,
                    tanggal = %s,
                    kuota = %s,
                    id_panitia = %s
                WHERE id_event = %s
            """

            nilai = (
                event.nama_event,
                event.deskripsi,
                event.lokasi,
                event.tanggal,
                event.kuota,
                event.id_panitia,
                event.id_event
            )

            cursor.execute(sql, nilai)

            if cursor.rowcount == 0:
                raise ValueError("Event tidak ditemukan!")

            koneksi.commit()
            self.muat_data()

            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    # Menghapus data event
    def hapus_event(self, id_event):
        koneksi = self.__database.connect()

        if koneksi is None:
            raise Exception("Koneksi database gagal!")

        try:
            cursor = koneksi.cursor()

            sql = "DELETE FROM events WHERE id_event = %s"

            cursor.execute(sql, (id_event,))

            if cursor.rowcount == 0:
                raise ValueError("Event tidak ditemukan!")

            koneksi.commit()

            self.__items = [
                event for event in self.__items
                if event.id_event != id_event
            ]

            return True

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()
