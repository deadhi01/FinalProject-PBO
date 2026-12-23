
class Narasumber:
    def __init__(
        self,
        id_narasumber=None,
        nama="",
        keahlian="",
        email="",
        no_telepon=""
    ):
        self.__id_narasumber = id_narasumber
        self.__nama = nama
        self.__keahlian = keahlian
        self.__email = email
        self.__no_telepon = no_telepon

    # Getter dan Setter ID Narasumber
    @property
    def id_narasumber(self):
        return self.__id_narasumber

    @id_narasumber.setter
    def id_narasumber(self, nilai):
        self.__id_narasumber = nilai

    # Getter dan Setter Nama
    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nilai):
        if not nilai:
            raise ValueError("Nama narasumber tidak boleh kosong!")
        self.__nama = nilai

    # Getter dan Setter Keahlian
    @property
    def keahlian(self):
        return self.__keahlian

    @keahlian.setter
    def keahlian(self, nilai):
        self.__keahlian = nilai

    # Getter dan Setter Email
    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, nilai):
        self.__email = nilai

    # Getter dan Setter Nomor Telepon
    @property
    def no_telepon(self):
        return self.__no_telepon

    @no_telepon.setter
    def no_telepon(self, nilai):
        self.__no_telepon = nilai

    # Menampilkan informasi narasumber
    def tampilkan_info(self):
        return (
            f"ID Narasumber: {self.__id_narasumber}\n"
            f"Nama: {self.__nama}\n"
            f"Keahlian: {self.__keahlian}\n"
            f"Email: {self.__email}\n"
            f"No. Telepon: {self.__no_telepon}"
        )
