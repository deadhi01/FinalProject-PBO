
from datetime import datetime


class Registrasi:
    def __init__(
        self,
        id_registrasi,
        id_peserta,
        id_event,
        tanggal_registrasi=None,
        status="Menunggu"
    ):
        self.__id_registrasi = id_registrasi
        self.__id_peserta = id_peserta
        self.__id_event = id_event

        self.__tanggal_registrasi = (
            tanggal_registrasi
            if tanggal_registrasi is not None
            else datetime.now()
        )

        self.__status = status

    # Property ID Registrasi
    @property
    def id_registrasi(self):
        return self.__id_registrasi

    # Property ID Peserta
    @property
    def id_peserta(self):
        return self.__id_peserta

    # Property ID Event
    @property
    def id_event(self):
        return self.__id_event

    # Property Tanggal Registrasi
    @property
    def tanggal_registrasi(self):
        return self.__tanggal_registrasi

    # Property Status
    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, status_baru):
        daftar_status = [
            "Menunggu",
            "Dikonfirmasi",
            "Diterima",
            "Dibatalkan"
        ]

        if status_baru not in daftar_status:
            raise ValueError("Status registrasi tidak valid!")

        self.__status = status_baru

    # Mengubah status registrasi
    def ubah_status(self, status_baru):
        self.status = status_baru

    # Menerima registrasi
    def terima_registrasi(self):
        self.status = "Diterima"

    # Mengonfirmasi registrasi
    def konfirmasi_registrasi(self):
        self.status = "Dikonfirmasi"

    # Membatalkan registrasi
    def batalkan_registrasi(self):
        self.status = "Dibatalkan"

    # Method getter untuk kompatibilitas
    def get_id_registrasi(self):
        return self.__id_registrasi

    def get_id_peserta(self):
        return self.__id_peserta

    def get_id_event(self):
        return self.__id_event

    def get_tanggal_registrasi(self):
        return self.__tanggal_registrasi

    def get_status(self):
        return self.__status

    # Menampilkan informasi registrasi
    def tampilkan_info(self):
        return (
            f"ID Registrasi : {self.__id_registrasi}\n"
            f"ID Peserta   : {self.__id_peserta}\n"
            f"ID Event     : {self.__id_event}\n"
            f"Tanggal      : {self.__tanggal_registrasi}\n"
            f"Status       : {self.__status}"
        )

    # Representasi objek
    def __str__(self):
        return (
            f"Registrasi {self.__id_registrasi} - "
            f"Peserta {self.__id_peserta} - "
            f"Event {self.__id_event} - "
            f"{self.__status}"
        )
