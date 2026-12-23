
from datetime import datetime

class Kehadiran:
    def __init__(self, id_kehadiran, id_registrasi,
                 waktu_hadir=None, status="Belum Hadir"):
        self.__id_kehadiran = id_kehadiran
        self.__id_registrasi = id_registrasi
        self.__waktu_hadir = waktu_hadir
        self.__status = status

    # Property ID Kehadiran
    @property
    def id_kehadiran(self):
        return self.__id_kehadiran

    # Property ID Registrasi
    @property
    def id_registrasi(self):
        return self.__id_registrasi

    # Property Waktu Hadir
    @property
    def waktu_hadir(self):
        return self.__waktu_hadir

    # Property Status
    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, status_baru):
        daftar_status = ["Belum Hadir", "Hadir", "Tidak Hadir"]

        if status_baru not in daftar_status:
            raise ValueError("Status kehadiran tidak valid!")

        self.__status = status_baru

        if status_baru == "Hadir" and self.__waktu_hadir is None:
            self.__waktu_hadir = datetime.now()

        elif status_baru != "Hadir":
            self.__waktu_hadir = None

    # Mencatat kehadiran peserta
    def catat_kehadiran(self):
        self.status = "Hadir"

    # Mencatat peserta tidak hadir
    def catat_tidak_hadir(self):
        self.status = "Tidak Hadir"

    # Mengatur peserta belum hadir
    def reset_kehadiran(self):
        self.status = "Belum Hadir"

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

    # Representasi objek
    def __str__(self):
        return (
            f"Kehadiran {self.__id_kehadiran} - "
            f"Registrasi {self.__id_registrasi} - "
            f"{self.__status}"
        )
