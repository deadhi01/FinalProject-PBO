
from models.kehadiran import Kehadiran
from services.koleksi_kehadiran import KoleksiKehadiran


def main():
    koleksi = KoleksiKehadiran()

    # Membuat objek kehadiran
    kehadiran1 = Kehadiran(1, 101)

    print("=== DATA KEHADIRAN AWAL ===")
    print(kehadiran1.tampilkan_info())

    # Menambahkan data kehadiran
    print("\n=== MENAMBAHKAN DATA ===")
    koleksi.tambah_kehadiran(kehadiran1)

    # Menampilkan seluruh data
    koleksi.tampilkan_semua()

    # Mencatat kehadiran
    print("\n=== MENCATAT KEHADIRAN ===")
    koleksi.catat_kehadiran(1)

    # Menampilkan data setelah dicatat
    print("\n=== DATA SETELAH DICATAT ===")
    print(kehadiran1.tampilkan_info())

    # Menguji pencatatan ulang
    print("\n=== UJI PENCATATAN ULANG ===")
    koleksi.catat_kehadiran(1)

    # Menghitung jumlah kehadiran
    print("\n=== JUMLAH KEHADIRAN ===")
    print("Jumlah data kehadiran :", koleksi.jumlah_kehadiran())
    print("Jumlah peserta hadir  :", koleksi.jumlah_peserta_hadir())

    # Menghapus data
    print("\n=== MENGHAPUS DATA ===")
    koleksi.hapus_kehadiran(1)

    print("Jumlah data setelah dihapus :",
          koleksi.jumlah_kehadiran())


if __name__ == "__main__":
    main()
