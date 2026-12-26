
import json
import os


class Persistence:
    def __init__(self, nama_file="database/data_event.json"):
        self.__nama_file = nama_file

        # Membuat folder database jika belum tersedia
        folder = os.path.dirname(self.__nama_file)

        if folder:
            os.makedirs(folder, exist_ok=True)

        # Membuat file JSON jika belum tersedia
        if not os.path.exists(self.__nama_file):
            self.simpan_data({
                "registrasi": [],
                "kehadiran": []
            })

    # Menyimpan data ke file JSON
    def simpan_data(self, data):
        try:
            with open(self.__nama_file, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

            print("Data berhasil disimpan!")
            return True

        except (OSError, TypeError, ValueError) as error:
            print(f"Gagal menyimpan data: {error}")
            return False

    # Membaca data dari file JSON
    def baca_data(self):
        try:
            with open(self.__nama_file, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            print("File database tidak ditemukan.")
            return {"registrasi": [], "kehadiran": []}

        except json.JSONDecodeError:
            print("File database memiliki format JSON yang tidak valid.")
            return {"registrasi": [], "kehadiran": []}

        except OSError as error:
            print(f"Gagal membaca data: {error}")
            return {"registrasi": [], "kehadiran": []}

    # Menghapus seluruh data
    def hapus_semua_data(self):
        data_kosong = {
            "registrasi": [],
            "kehadiran": []
        }

        return self.simpan_data(data_kosong)

    # Mengambil lokasi file database
    def get_nama_file(self):
        return self.__nama_file
