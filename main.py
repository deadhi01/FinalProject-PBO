
import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import MySQLDatabase
from services.koleksi_event import KoleksiEvent
from services.koleksi_narasumber import KoleksiNarasumber

from gui.relasi_event_narasumber_gui import RelasiEventNarasumberGUI
from services.relasi_event_narasumber import RelasiEventNarasumber
from gui.dashboard_gui import DashboardGUI
from gui.event_gui import EventGUI
from gui.narasumber_gui import NarasumberGUI
from gui.tema import WARNA, terapkan_tema


class EventApp(tk.Tk):

    def __init__(self):
        super().__init__()

        terapkan_tema(self)

        self.title("Final Project PBO - Space Event Management")
        self.geometry("1250x750")
        self.minsize(1050, 650)
        self.configure(bg=WARNA["background"])

        self.database = MySQLDatabase()

        self.koleksi_event = KoleksiEvent(self.database)
        self.koleksi_narasumber = KoleksiNarasumber(
            self.database
        )
        self.relasi_event_narasumber = RelasiEventNarasumber(
            self.database
)

        self.id_panitia = self.ambil_id_panitia()

        if self.id_panitia is None:
            messagebox.showerror(
                "Database Error",
                "Data panitia belum tersedia!"
            )
            self.destroy()
            return

        self.buat_tampilan()

    def ambil_id_panitia(self):
        koneksi = self.database.connect()

        if koneksi is None:
            return None

        try:
            cursor = koneksi.cursor()
            cursor.execute(
                "SELECT id_user FROM users "
                "WHERE role='panitia' LIMIT 1"
            )

            hasil = cursor.fetchone()
            cursor.close()

            return hasil[0] if hasil else None

        except Exception as e:
            messagebox.showerror("Error", str(e))
            return None

        finally:
            koneksi.close()

    # Membuat tampilan utama
    def buat_tampilan(self):

        # Layout utama
        layout = tk.Frame(
            self,
            bg=WARNA["background"]
        )
        layout.pack(fill="both", expand=True)

        # SIDEBAR
        self.sidebar = tk.Frame(
            layout,
            bg="#100C2B",
            width=220,
            highlightbackground=WARNA["ungu"],
            highlightthickness=2
        )
        self.sidebar.pack(
            side="left",
            fill="y",
            padx=(8, 0),
            pady=8
        )
        self.sidebar.pack_propagate(False)

        self.tombol_menu(
            "📊  Dashboard",
            self.tampilkan_dashboard
        )

        # Logo Galaxy
        tk.Label(
            self.sidebar,
            text="🪐",
            font=("Segoe UI Emoji", 42),
            bg="#100C2B",
            fg=WARNA["cyan"]
        ).pack(pady=(25, 0))

        tk.Label(
            self.sidebar,
            text="GALAXY\nEVENT",
            font=("Consolas", 22, "bold"),
            bg="#100C2B",
            fg="#C7A5FF",
            justify="center"
        ).pack(pady=5)

        tk.Label(
            self.sidebar,
            text="COMMAND CENTER",
            font=("Consolas", 10, "bold"),
            bg="#100C2B",
            fg=WARNA["cyan"]
        ).pack(pady=(0, 20))

        self.garis_sidebar()

        # Menu Event
        self.tombol_menu(
            "🚀  Manajemen Event",
            self.tampilkan_event
        )

        self.tombol_menu(
            "👨‍🚀  Manajemen Narasumber",
            self.tampilkan_narasumber
        )

        self.tombol_menu(
            "🔗  Relasi Event-Narasumber",
            self.tampilkan_relasi
        )

        self.garis_sidebar()

        tk.Label(
            self.sidebar,
            text="✦ SPACE MISSION ✦",
            font=("Consolas", 10, "bold"),
            bg="#100C2B",
            fg=WARNA["ungu"]
        ).pack(pady=15)

        tk.Label(
            self.sidebar,
            text="Explore the galaxy,\nmanage your events!",
            font=("Consolas", 9),
            bg="#100C2B",
            fg=WARNA["abu"]
        ).pack(pady=5)

        tk.Label(
            self.sidebar,
            text="👾",
            font=("Segoe UI Emoji", 42),
            bg="#100C2B"
        ).pack(side="bottom", pady=25)

        # AREA KONTEN
        self.area_konten = tk.Frame(
            layout,
            bg=WARNA["background"]
        )
        self.area_konten.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=8
        )

        # HEADER
        header = tk.Frame(
            self.area_konten,
            bg="#17102F",
            height=85,
            highlightbackground=WARNA["cyan"],
            highlightthickness=2
        )
        header.pack(fill="x", pady=(0, 10))
        header.pack_propagate(False)

        tk.Label(
            header,
            text="✦ GALAXY EVENT COMMAND CENTER ✦",
            font=("Consolas", 19, "bold"),
            bg="#17102F",
            fg=WARNA["cyan"]
        ).pack(pady=(15, 2))

        tk.Label(
            header,
            text="SPACE EVENT MANAGEMENT SYSTEM",
            font=("Consolas", 9),
            bg="#17102F",
            fg="#C7A5FF"
        ).pack()

        # HALAMAN
        self.halaman = tk.Frame(
            self.area_konten,
            bg=WARNA["background"]
        )
        self.halaman.pack(fill="both", expand=True)

        # FOOTER
        footer = tk.Label(
            self.area_konten,
            text="🪐  SPACE EVENT MANAGEMENT SYSTEM"
                 "     ✦     READY FOR MISSION! 🚀",
            font=("Consolas", 9, "bold"),
            bg="#17102F",
            fg=WARNA["cyan"],
            pady=10
        )
        footer.pack(fill="x", pady=(8, 0))

        self.tampilkan_event()

    def garis_sidebar(self):
        tk.Frame(
            self.sidebar,
            bg=WARNA["ungu"],
            height=2
        ).pack(fill="x", padx=15, pady=12)

    def tombol_menu(self, teks, perintah):
        tombol = tk.Button(
            self.sidebar,
            text=teks,
            command=perintah,
            font=("Consolas", 10, "bold"),
            bg="#211747",
            fg=WARNA["putih"],
            activebackground=WARNA["cyan"],
            activeforeground="#090B1A",
            relief="flat",
            bd=0,
            cursor="hand2",
            anchor="w",
            padx=12,
            pady=14
        )

        tombol.pack(fill="x", padx=12, pady=5)

        # Efek hover
        tombol.bind(
            "<Enter>",
            lambda e: tombol.config(
                bg=WARNA["ungu"],
                fg="white"
            )
        )

        tombol.bind(
            "<Leave>",
            lambda e: tombol.config(
                bg="#211747",
                fg=WARNA["putih"]
            )
        )

    def tampilkan_relasi(self):
        self.bersihkan_halaman()

        RelasiEventNarasumberGUI(
            self.halaman,
            self.koleksi_event,
            self.koleksi_narasumber,
            self.relasi_event_narasumber
        ).pack(fill="both", expand=True)
    
    def bersihkan_halaman(self):
        for widget in self.halaman.winfo_children():
            widget.destroy()


    def tampilkan_event(self):
        self.bersihkan_halaman()

        EventGUI(
            self.halaman,
            self.koleksi_event,
            self.id_panitia
        ).pack(fill="both", expand=True)

    def tampilkan_dashboard(self):
        self.bersihkan_halaman()
    
        DashboardGUI(
            self.halaman,
            self.database
        ).pack(fill="both", expand=True)

    def tampilkan_narasumber(self):
        self.bersihkan_halaman()

        NarasumberGUI(
            self.halaman,
            self.koleksi_narasumber
        ).pack(fill="both", expand=True)


if __name__ == "__main__":
    aplikasi = EventApp()
    aplikasi.mainloop()
