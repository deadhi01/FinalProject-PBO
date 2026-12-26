
import json
import os
import tempfile

from services.persistence import Persistence


def main():
    print("=== PENGUJIAN PERSISTENCE ===")

    # Menggunakan folder sementara agar data asli tidak terhapus
    with tempfile.TemporaryDirectory() as folder:
        nama_file = os.path.join(folder, "data_event.json")

        persistence = Persistence(nama_file)

        # 1. Menguji pembuatan file JSON
        print("\n=== UJI PEMBUATAN FILE ===")
        print("Lokasi file:", persistence.get_nama_file())
        print("File tersedia:", os.path.exists(nama_file))

        # 2. Menguji pembacaan data awal
        print("\n=== UJI BACA DATA AWAL ===")
        print(persistence.baca_data())

        # 3. Menguji penyimpanan data
        print("\n=== UJI SIMPAN DATA ===")
        data = {
            "registrasi": [
                {
                    "id_registrasi": 1,
                    "id_peserta": 101,
                    "id_event": 201
                }
            ],
            "kehadiran": [
                {
                    "id_kehadiran": 1,
                    "id_registrasi": 1,
                    "status": "Hadir"
                }
            ]
        }

        hasil_simpan = persistence.simpan_data(data)
        print("Hasil penyimpanan:", hasil_simpan)

        # 4. Menguji pembacaan data tersimpan
        print("\n=== UJI BACA DATA TERSIMPAN ===")
        hasil_baca = persistence.baca_data()
        print(hasil_baca)

        assert hasil_baca == data, "Data tidak sesuai!"

        # 5. Menguji penghapusan seluruh data
        print("\n=== UJI HAPUS SEMUA DATA ===")
        hasil_hapus = persistence.hapus_semua_data()
        print("Hasil penghapusan:", hasil_hapus)
        print("Data setelah dihapus:", persistence.baca_data())

        assert persistence.baca_data() == {
            "registrasi": [],
            "kehadiran": []
        }

        print("\n=== SEMUA PENGUJIAN BERHASIL ===")


if __name__ == "__main__":
    main()
