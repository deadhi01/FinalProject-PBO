
from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, id_user=None, nama="", email="", password="", role=""):
        self.__id_user = id_user
        self.__nama = nama
        self.__email = email
        self.__password = password
        self.__role = role

    # Getter dan Setter ID User
    @property
    def id_user(self):
        return self.__id_user

    @id_user.setter
    def id_user(self, nilai):
        self.__id_user = nilai

    # Getter dan Setter Nama
    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nilai):
        if not nilai:
            raise ValueError("Nama tidak boleh kosong!")
        self.__nama = nilai

    # Getter dan Setter Email
    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, nilai):
        if not nilai:
            raise ValueError("Email tidak boleh kosong!")
        self.__email = nilai

    # Getter dan Setter Password
    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, nilai):
        self.__password = nilai

    # Getter dan Setter Role
    @property
    def role(self):
        return self.__role

    @role.setter
    def role(self, nilai):
        self.__role = nilai

    # Method abstrak untuk deskripsi peran user
    @abstractmethod
    def deskripsi_peran(self):
        pass

    def tampilkan_info(self):
        return (
            f"ID User: {self.__id_user}\n"
            f"Nama: {self.__nama}\n"
            f"Email: {self.__email}\n"
            f"Role: {self.__role}"
        )


# Class Admin merupakan turunan dari User
class Admin(User):
    def __init__(self, id_user=None, nama="", email="", password=""):
        super().__init__(
            id_user, nama, email, password, "admin"
        )

    def deskripsi_peran(self):
        return "Admin bertugas mengelola seluruh data event dan sistem."


# Class Panitia merupakan turunan dari User
class Panitia(User):
    def __init__(self, id_user=None, nama="", email="", password=""):
        super().__init__(
            id_user, nama, email, password, "panitia"
        )

    def deskripsi_peran(self):
        return "Panitia bertugas mengelola registrasi dan kehadiran peserta."
