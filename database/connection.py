
import mysql.connector
from mysql.connector import Error


class MySQLDatabase:
    def __init__(self):
        self.__config = {
            "host": "localhost",
            "port": 3301,
            "user": "root",
            "password": "mysqlku",  
            "database": "final_project_pbo"
        }

    def connect(self):
        try:
            koneksi = mysql.connector.connect(**self.__config)

            if koneksi.is_connected():
                return koneksi

        except Error as e:
            print("Koneksi database gagal:", e)

        return None
