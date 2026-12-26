
from datetime import datetime


class Kehadiran:
    def __init__(self, id_kehadiran, id_registrasi):
        self.__id_kehadiran = id_kehadiran
        self.__id_registrasi = id_registrasi
        self.__waktu_hadir = None
        self.__status = "Belum Hadir"

    # Getter
    def get_id_kehadiran(self):
        return self.__id_kehadiran

    def get_id_registrasi(self):
        return self.__id_registrasi

    def get_waktu_hadir(self):
        return self.__waktu_hadir

    def get_status(self):
        return self.__status

    # Mencatat kehadiran peserta
    def catat_kehadiran(self):
        if self.__status == "Belum Hadir":
            self.__waktu_hadir = datetime.now()
            self.__status = "Hadir"
            return True

        return False

    # Mengubah status kehadiran
    def batalkan_kehadiran(self):
        self.__waktu_hadir = None
        self.__status = "Belum Hadir"

    # Menampilkan informasi kehadiran
    def tampilkan_info(self):
        waktu = (
            self.__waktu_hadir.strftime("%d-%m-%Y %H:%M:%S")
            if self.__waktu_hadir
            else "-"
        )

        return (
            f"ID Kehadiran : {self.__id_kehadiran}\n"
            f"ID Registrasi: {self.__id_registrasi}\n"
            f"Waktu Hadir  : {waktu}\n"
            f"Status       : {self.__status}"
        )
