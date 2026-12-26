
from models.kehadiran import Kehadiran


class KoleksiKehadiran:
    def __init__(self):
        self.__daftar_kehadiran = []

    # Menambahkan data kehadiran
    def tambah_kehadiran(self, kehadiran):
        if not isinstance(kehadiran, Kehadiran):
            print("Data harus berupa objek Kehadiran!")
            return False

        if self.cari_kehadiran(
            kehadiran.get_id_kehadiran()
        ) is not None:
            print("ID kehadiran sudah digunakan!")
            return False

        self.__daftar_kehadiran.append(kehadiran)
        print("Data kehadiran berhasil ditambahkan!")
        return True

    # Mencari kehadiran berdasarkan ID
    def cari_kehadiran(self, id_kehadiran):
        for kehadiran in self.__daftar_kehadiran:
            if kehadiran.get_id_kehadiran() == id_kehadiran:
                return kehadiran

        return None

    # Menghapus data kehadiran
    def hapus_kehadiran(self, id_kehadiran):
        kehadiran = self.cari_kehadiran(id_kehadiran)

        if kehadiran is not None:
            self.__daftar_kehadiran.remove(kehadiran)
            print("Data kehadiran berhasil dihapus!")
            return True

        print("Data kehadiran tidak ditemukan!")
        return False

    # Mencatat kehadiran peserta
    def catat_kehadiran(self, id_kehadiran):
        kehadiran = self.cari_kehadiran(id_kehadiran)

        if kehadiran is not None:
            berhasil = kehadiran.catat_kehadiran()

            if berhasil:
                print("Kehadiran peserta berhasil dicatat!")
                return True

            print("Peserta sudah tercatat hadir!")
            return False

        print("Data kehadiran tidak ditemukan!")
        return False

    # Menampilkan seluruh data kehadiran
    def tampilkan_semua(self):
        if not self.__daftar_kehadiran:
            print("Belum ada data kehadiran.")
            return

        print("\n=== DAFTAR KEHADIRAN PESERTA ===")

        for kehadiran in self.__daftar_kehadiran:
            print("------------------------------")
            print(kehadiran.tampilkan_info())

    # Menghitung jumlah data kehadiran
    def jumlah_kehadiran(self):
        return len(self.__daftar_kehadiran)

    # Menghitung jumlah peserta yang hadir
    def jumlah_peserta_hadir(self):
        jumlah = 0

        for kehadiran in self.__daftar_kehadiran:
            if kehadiran.get_status() == "Hadir":
                jumlah += 1

        return jumlah

    # Mengambil salinan seluruh data kehadiran
    def get_semua_kehadiran(self):
        return self.__daftar_kehadiran.copy()
