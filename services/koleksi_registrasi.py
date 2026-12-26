
from models.registrasi import Registrasi


class KoleksiRegistrasi:
    def __init__(self):
        self.__daftar_registrasi = []

    # Menambahkan data registrasi
    def tambah_registrasi(self, registrasi):

        # Memastikan data berupa objek Registrasi
        if not isinstance(registrasi, Registrasi):
            print("Data harus berupa objek Registrasi!")
            return False

        # Memeriksa ID registrasi yang sama
        if self.cari_registrasi(
            registrasi.id_registrasi
        ) is not None:
            print("ID registrasi sudah digunakan!")
            return False

        # Menyimpan data
        self.__daftar_registrasi.append(registrasi)

        print("Registrasi berhasil ditambahkan!")
        return True

    # Mencari registrasi berdasarkan ID
    def cari_registrasi(self, id_registrasi):

        for registrasi in self.__daftar_registrasi:

            if registrasi.id_registrasi == id_registrasi:
                return registrasi

        return None

    # Menghapus data registrasi
    def hapus_registrasi(self, id_registrasi):

        registrasi = self.cari_registrasi(id_registrasi)

        if registrasi is not None:

            self.__daftar_registrasi.remove(registrasi)

            print("Registrasi berhasil dihapus!")
            return True

        print("Data registrasi tidak ditemukan!")
        return False

    # Menampilkan seluruh data registrasi
    def tampilkan_semua(self):

        if not self.__daftar_registrasi:
            print("Belum ada data registrasi.")
            return

        print("\n=== DAFTAR REGISTRASI PESERTA ===")

        for registrasi in self.__daftar_registrasi:

            print("------------------------------")
            print(registrasi.tampilkan_info())

    # Menghitung jumlah registrasi
    def jumlah_registrasi(self):
        return len(self.__daftar_registrasi)

    # Mengambil seluruh data registrasi
    def get_semua_registrasi(self):
        return self.__daftar_registrasi.copy()
