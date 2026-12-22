
class Event:
    def __init__(
        self,
        id_event=None,
        nama_event="",
        deskripsi="",
        lokasi="",
        tanggal=None,
        kuota=1,
        id_panitia=None
    ):
        self.__id_event = id_event
        self.__nama_event = nama_event
        self.__deskripsi = deskripsi
        self.__lokasi = lokasi
        self.__tanggal = tanggal
        self.__kuota = kuota
        self.__id_panitia = id_panitia

        if kuota <= 0:
            raise ValueError("Kuota event harus lebih dari 0!")

    # Getter dan Setter ID Event
    @property
    def id_event(self):
        return self.__id_event

    @id_event.setter
    def id_event(self, nilai):
        self.__id_event = nilai

    # Getter dan Setter Nama Event
    @property
    def nama_event(self):
        return self.__nama_event

    @nama_event.setter
    def nama_event(self, nilai):
        if not nilai:
            raise ValueError("Nama event tidak boleh kosong!")
        self.__nama_event = nilai

    # Getter dan Setter Deskripsi
    @property
    def deskripsi(self):
        return self.__deskripsi

    @deskripsi.setter
    def deskripsi(self, nilai):
        self.__deskripsi = nilai

    # Getter dan Setter Lokasi
    @property
    def lokasi(self):
        return self.__lokasi

    @lokasi.setter
    def lokasi(self, nilai):
        if not nilai:
            raise ValueError("Lokasi tidak boleh kosong!")
        self.__lokasi = nilai

    # Getter dan Setter Tanggal
    @property
    def tanggal(self):
        return self.__tanggal

    @tanggal.setter
    def tanggal(self, nilai):
        self.__tanggal = nilai

    # Getter dan Setter Kuota
    @property
    def kuota(self):
        return self.__kuota

    @kuota.setter
    def kuota(self, nilai):
        if nilai <= 0:
            raise ValueError("Kuota harus lebih dari 0!")
        self.__kuota = nilai

    # Getter dan Setter ID Panitia
    @property
    def id_panitia(self):
        return self.__id_panitia

    @id_panitia.setter
    def id_panitia(self, nilai):
        self.__id_panitia = nilai

    # Mengubah kuota event
    def ubah_kuota(self, kuota_baru):
        if kuota_baru <= 0:
            raise ValueError("Kuota harus lebih dari 0!")
        self.__kuota = kuota_baru

    # Menghitung sisa kuota event
    def sisa_kuota(self, jumlah_terdaftar):
        if jumlah_terdaftar < 0:
            raise ValueError("Jumlah peserta tidak valid!")

        sisa = self.__kuota - jumlah_terdaftar
        return max(0, sisa)

    # Menampilkan informasi event
    def tampilkan_info(self):
        return (
            f"ID Event: {self.__id_event}\n"
            f"Nama Event: {self.__nama_event}\n"
            f"Deskripsi: {self.__deskripsi}\n"
            f"Lokasi: {self.__lokasi}\n"
            f"Tanggal: {self.__tanggal}\n"
            f"Kuota: {self.__kuota}\n"
            f"ID Panitia: {self.__id_panitia}"
        )
