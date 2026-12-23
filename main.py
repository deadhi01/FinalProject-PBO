

import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import MySQLDatabase
from services.koleksi_event import KoleksiEvent
from services.koleksi_narasumber import KoleksiNarasumber
from gui.event_gui import EventGUI
from gui.narasumber_gui import NarasumberGUI


class EventApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Sistem Manajemen Event dan Seminar")
        self.geometry("1100x650")
        self.minsize(900, 550)

        # Membuat koneksi database
        self.database = MySQLDatabase()

        # Membuat koleksi data
        self.koleksi_event = KoleksiEvent(self.database)
        self.koleksi_narasumber = KoleksiNarasumber(
            self.database
        )

        # Mengambil ID panitia
        self.id_panitia = self.ambil_id_panitia()

        if self.id_panitia is None:
            messagebox.showerror(
                "Error",
                "Data panitia belum tersedia di database!"
            )
            self.destroy()
            return

        # Membuat tampilan aplikasi
        self.buat_tampilan()

    # Mengambil ID panitia dari database
    def ambil_id_panitia(self):
        koneksi = self.database.connect()

        if koneksi is None:
            messagebox.showerror(
                "Error",
                "Tidak dapat terhubung ke database!"
            )
            return None

        try:
            cursor = koneksi.cursor()

            sql = """
                SELECT id_user
                FROM users
                WHERE role = 'panitia'
                LIMIT 1
            """

            cursor.execute(sql)
            hasil = cursor.fetchone()

            cursor.close()

            if hasil:
                return hasil[0]

            return None

        except Exception as e:
            messagebox.showerror(
                "Error", f"Gagal mengambil data panitia: {e}"
            )
            return None

        finally:
            koneksi.close()

    # Membuat tampilan utama
    def buat_tampilan(self):
        # Bagian header
        header = tk.Frame(
            self,
            bg="#1F3A5F",
            height=80
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        judul = tk.Label(
            header,
            text="SISTEM MANAJEMEN EVENT",
            font=("Arial", 20, "bold"),
            bg="#1F3A5F",
            fg="white"
        )
        judul.pack(pady=20)

        # Bagian navigasi menggunakan Notebook
        notebook = ttk.Notebook(self)
        notebook.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # Tab Event
        tab_event = ttk.Frame(notebook)

        notebook.add(
            tab_event,
            text="Manajemen Event"
        )

        EventGUI(
            tab_event,
            self.koleksi_event,
            self.id_panitia
        ).pack(fill="both", expand=True)

        # Tab Narasumber
        tab_narasumber = ttk.Frame(notebook)

        notebook.add(
            tab_narasumber,
            text="Manajemen Narasumber"
        )

        NarasumberGUI(
            tab_narasumber,
            self.koleksi_narasumber
        ).pack(fill="both", expand=True)


# Menjalankan aplikasi
if __name__ == "__main__":
    aplikasi = EventApp()
    aplikasi.mainloop()
