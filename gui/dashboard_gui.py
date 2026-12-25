
import tkinter as tk
from tkinter import messagebox


class DashboardGUI(tk.Frame):

    def __init__(self, parent, database):
        super().__init__(parent, bg="#090719")

        self.__database = database

        self.buat_tampilan()
        self.muat_statistik()

    def buat_tampilan(self):

        BG = "#090719"
        PANEL = "#15102F"
        PURPLE = "#873EFF"
        CYAN = "#42E8F5"
        WHITE = "#F0E9FF"

        # HEADER
        header = tk.Frame(
            self,
            bg=PANEL,
            highlightbackground=PURPLE,
            highlightthickness=2
        )
        header.pack(fill="x", padx=12, pady=10)

        tk.Label(
            header,
            text="✦ GALAXY COMMAND DASHBOARD ✦",
            font=("Consolas", 19, "bold"),
            bg=PANEL,
            fg=CYAN,
            pady=15
        ).pack()

        tk.Label(
            self,
            text="WELCOME TO YOUR SPACE EVENT CONTROL CENTER",
            font=("Consolas", 10, "bold"),
            bg=BG,
            fg="#B58AFF"
        ).pack(pady=8)

        # KARTU STATISTIK
        frame_statistik = tk.Frame(self, bg=BG)
        frame_statistik.pack(fill="x", padx=10, pady=15)

        for kolom in range(4):
            frame_statistik.columnconfigure(kolom, weight=1)

        self.label_event = self.buat_kartu(
            frame_statistik,
            0,
            "🚀",
            "TOTAL EVENT",
            CYAN
        )

        self.label_narasumber = self.buat_kartu(
            frame_statistik,
            1,
            "👨‍🚀",
            "TOTAL NARASUMBER",
            "#B58AFF"
        )

        self.label_peserta = self.buat_kartu(
            frame_statistik,
            2,
            "♟",
            "TOTAL PESERTA",
            "#55E6A5"
        )

        self.label_kehadiran = self.buat_kartu(
            frame_statistik,
            3,
            "✦",
            "TOTAL KEHADIRAN",
            "#FFB347"
        )

        # PANEL ILUSTRASI
        panel_galaxy = tk.Frame(
            self,
            bg="#08051C",
            highlightbackground=CYAN,
            highlightthickness=2
        )
        panel_galaxy.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

        tk.Label(
            panel_galaxy,
            text="✦ GALAXY SPACE STATION ✦",
            font=("Consolas", 12, "bold"),
            bg="#211747",
            fg=CYAN,
            pady=10
        ).pack(fill="x")

        self.canvas = tk.Canvas(
            panel_galaxy,
            bg="#08051C",
            height=230,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.gambar_galaxy()

        # STATUS
        self.label_status = tk.Label(
            self,
            text="SYSTEM STATUS : CONNECTING...",
            font=("Consolas", 10, "bold"),
            bg="#15102F",
            fg=CYAN,
            pady=10
        )
        self.label_status.pack(fill="x", padx=12, pady=5)

        # TOMBOL REFRESH
        tombol = tk.Button(
            self,
            text="↻  REFRESH DASHBOARD",
            command=self.muat_statistik,
            font=("Consolas", 10, "bold"),
            bg="#211747",
            fg=CYAN,
            activebackground=CYAN,
            activeforeground="#090719",
            relief="flat",
            cursor="hand2",
            pady=10
        )
        tombol.pack(pady=10)

    def buat_kartu(self, parent, kolom, ikon, judul, warna):

        kartu = tk.Frame(
            parent,
            bg="#15102F",
            highlightbackground=warna,
            highlightthickness=2
        )
        kartu.grid(
            row=0,
            column=kolom,
            sticky="nsew",
            padx=5,
            pady=5
        )

        tk.Label(
            kartu,
            text=ikon,
            font=("Segoe UI Emoji", 25),
            bg="#15102F",
            fg=warna
        ).pack(pady=(12, 2))

        tk.Label(
            kartu,
            text=judul,
            font=("Consolas", 9, "bold"),
            bg="#15102F",
            fg="#B7A9DD"
        ).pack(pady=3)

        nilai = tk.Label(
            kartu,
            text="0",
            font=("Consolas", 25, "bold"),
            bg="#15102F",
            fg=warna
        )
        nilai.pack(pady=(5, 15))

        return nilai

    def gambar_galaxy(self):

        self.canvas.delete("all")

        # Bintang
        bintang = [
            (30, 30), (100, 70), (180, 35),
            (260, 90), (350, 40), (430, 120),
            (520, 50), (610, 100), (700, 35),
            (790, 90), (880, 45), (970, 110)
        ]

        for x, y in bintang:
            self.canvas.create_rectangle(
                x, y, x + 5, y + 5,
                fill="#42E8F5",
                outline="#42E8F5"
            )

        # Planet pixel
        pola = [
            "001111100",
            "011111110",
            "111111111",
            "111111111",
            "111111111",
            "011111110",
            "001111100"
        ]

        for baris, isi in enumerate(pola):
            for kolom, nilai in enumerate(isi):
                if nilai == "1":
                    self.canvas.create_rectangle(
                        100 + kolom * 12,
                        90 + baris * 12,
                        112 + kolom * 12,
                        102 + baris * 12,
                        fill="#9655F5",
                        outline="#9655F5"
                    )

        # Cincin planet
        self.canvas.create_line(
            90, 145, 220, 105,
            fill="#42E8F5",
            width=4
        )

        # Pesawat pixel sederhana
        pola_pesawat = [
            "000010000",
            "000111000",
            "111111111",
            "111111111",
            "001111100",
            "000110000"
        ]

        for baris, isi in enumerate(pola_pesawat):
            for kolom, nilai in enumerate(isi):
                if nilai == "1":
                    self.canvas.create_rectangle(
                        480 + kolom * 9,
                        110 + baris * 9,
                        489 + kolom * 9,
                        119 + baris * 9,
                        fill="#42E8F5",
                        outline="#42E8F5"
                    )

        self.canvas.create_text(
            700,
            180,
            text="EXPLORE THE GALAXY\nMANAGE YOUR EVENTS",
            fill="#B58AFF",
            font=("Consolas", 13, "bold"),
            justify="center"
        )

    def muat_statistik(self):

        koneksi = self.__database.connect()

        if koneksi is None:
            self.label_status.config(
                text="SYSTEM STATUS : DATABASE DISCONNECTED",
                fg="#FF5470"
            )
            return

        try:
            cursor = koneksi.cursor()

            # Menghitung total event
            cursor.execute(
                "SELECT COUNT(*) FROM events"
            )
            total_event = cursor.fetchone()[0]

            # Menghitung total narasumber
            cursor.execute(
                "SELECT COUNT(*) FROM narasumber"
            )
            total_narasumber = cursor.fetchone()[0]

            # Menghitung total peserta
            cursor.execute(
                "SELECT COUNT(*) FROM users WHERE role='peserta'"
            )
            total_peserta = cursor.fetchone()[0]

            # Menghitung total kehadiran
            cursor.execute(
                "SELECT COUNT(*) FROM kehadiran "
                "WHERE status='hadir'"
            )
            total_kehadiran = cursor.fetchone()[0]

            self.label_event.config(text=str(total_event))
            self.label_narasumber.config(
                text=str(total_narasumber)
            )
            self.label_peserta.config(
                text=str(total_peserta)
            )
            self.label_kehadiran.config(
                text=str(total_kehadiran)
            )

            self.label_status.config(
                text="SYSTEM STATUS : ONLINE  |  DATABASE CONNECTED",
                fg="#55E6A5"
            )

            cursor.close()

        except Exception as e:
            self.label_status.config(
                text="SYSTEM STATUS : DATABASE ERROR",
                fg="#FF5470"
            )
            messagebox.showerror(
                "Dashboard Error",
                f"Gagal mengambil statistik:\n{e}"
            )

        finally:
            koneksi.close()
