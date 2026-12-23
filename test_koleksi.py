
from datetime import date

from database.connection import MySQLDatabase
from models.event import Event
from models.narasumber import Narasumber
from services.koleksi_event import KoleksiEvent
from services.koleksi_narasumber import KoleksiNarasumber


# Membuat koneksi database
database = MySQLDatabase()

# Membuat objek koleksi
koleksi_event = KoleksiEvent(database)
koleksi_narasumber = KoleksiNarasumber(database)


try:
    # Mengambil ID panitia
    koneksi = database.connect()
    cursor = koneksi.cursor()

    cursor.execute(
        "SELECT id_user FROM users WHERE role = 'panitia' LIMIT 1"
    )

    hasil = cursor.fetchone()

    cursor.close()
    koneksi.close()

    if hasil is None:
        raise Exception("Data panitia belum tersedia!")

    id_panitia = hasil[0]

    # =================================
    # PENGUJIAN CRUD EVENT
    # =================================

    print("\n=== PENGUJIAN EVENT ===")

    event = Event(
        None,
        "Seminar Artificial Intelligence",
        "Seminar pengenalan AI",
        "Kampus",
        date(2027, 1, 15),
        100,
        id_panitia
    )

    koleksi_event.tambah_event(event)
    print("Event berhasil ditambahkan!")

    print("\nData Event:")
    for item in koleksi_event.tampilkan_event():
        print(item.tampilkan_info())

    event.nama_event = "Seminar AI dan Machine Learning"
    koleksi_event.ubah_event(event)
    print("\nEvent berhasil diubah!")

    koleksi_event.hapus_event(event.id_event)
    print("Event berhasil dihapus!")

    # =================================
    # PENGUJIAN CRUD NARASUMBER
    # =================================

    print("\n=== PENGUJIAN NARASUMBER ===")

    narasumber = Narasumber(
        None,
        "Dr. Budi",
        "Artificial Intelligence",
        "budi@test.com",
        "08123456789"
    )

    koleksi_narasumber.tambah_narasumber(narasumber)
    print("Narasumber berhasil ditambahkan!")

    print("\nData Narasumber:")
    for item in koleksi_narasumber.tampilkan_narasumber():
        print(item.tampilkan_info())

    narasumber.nama = "Dr. Budi Santoso"
    koleksi_narasumber.ubah_narasumber(narasumber)
    print("\nNarasumber berhasil diubah!")

    koleksi_narasumber.hapus_narasumber(
        narasumber.id_narasumber
    )
    print("Narasumber berhasil dihapus!")

    print("\nSemua pengujian berhasil!")

except Exception as e:
    print("\nPengujian gagal:", e)
