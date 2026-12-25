
import tkinter as tk
from tkinter import ttk, messagebox

from gui.tema import WARNA
from gui.space_effects import SpaceBackground


class RelasiEventNarasumberGUI(tk.Frame):

    def __init__(
        self,
        parent,
        koleksi_event,
        koleksi_narasumber,
        relasi
    ):
        super().__init__(parent, bg=WARNA["background"])

        self.space_background = SpaceBackground(self)

        self.__koleksi_event = koleksi_event
        self.__koleksi_narasumber = koleksi_narasumber
        self.__relasi = relasi

        self.__daftar_event = {}
        self.__daftar_narasumber = {}
        self.__id_narasumber_terpilih = None

        self.buat_tampilan()
        self.muat_pilihan()

    # Membuat tampilan GUI
    def buat_tampilan(self):

        BG = "#090719"
        PANEL = "#15102F"
        PANEL2 = "#211747"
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
        header.pack(fill="x", padx=12, pady=8)

        tk.Label(
            header,
            text="✦  RELASI EVENT - NARASUMBER  ✦",
            font=("Consolas", 18, "bold"),
            bg=PANEL,
            fg=CYAN,
            pady=12
        ).pack()

        # PANEL PEMILIHAN
        frame_pilih = tk.Frame(
            self,
            bg=PANEL,
            highlightbackground=PURPLE,
            highlightthickness=2
        )
        frame_pilih.pack(fill="x", padx=10, pady=8)

        tk.Label(
            frame_pilih,
            text="🪐  HUBUNGKAN EVENT DENGAN NARASUMBER",
            font=("Consolas", 11, "bold"),
            bg=PANEL2,
            fg=CYAN,
            anchor="w",
            padx=12,
            pady=9
        ).pack(fill="x")

        isi = tk.Frame(frame_pilih, bg=PANEL)
        isi.pack(fill="x", padx=15, pady=15)

        isi.columnconfigure(1, weight=1)

        tk.Label(
            isi,
            text="Pilih Event",
            font=("Consolas", 10, "bold"),
            bg=PANEL,
            fg=WHITE
        ).grid(row=0, column=0, sticky="w", padx=5, pady=8)

        self.var_event = tk.StringVar()

        self.combo_event = ttk.Combobox(
            isi,
            textvariable=self.var_event,
            state="readonly",
            font=("Consolas", 10)
        )
        self.combo_event.grid(
            row=0, column=1,
            sticky="ew", padx=8, pady=8
        )

        self.combo_event.bind(
            "<<ComboboxSelected>>",
            self.pilih_event
        )

        tk.Label(
            isi,
            text="Pilih Narasumber",
            font=("Consolas", 10, "bold"),
            bg=PANEL,
            fg=WHITE
        ).grid(row=1, column=0, sticky="w", padx=5, pady=8)

        self.var_narasumber = tk.StringVar()

        self.combo_narasumber = ttk.Combobox(
            isi,
            textvariable=self.var_narasumber,
            state="readonly",
            font=("Consolas", 10)
        )
        self.combo_narasumber.grid(
            row=1, column=1,
            sticky="ew", padx=8, pady=8
        )

        # TOMBOL
        frame_tombol = tk.Frame(isi, bg=PANEL)
        frame_tombol.grid(
            row=2, column=0,
            columnspan=2,
            sticky="ew",
            pady=12
        )

        def tombol_pixel(teks, warna, perintah):
            tombol = tk.Button(
                frame_tombol,
                text=teks,
                command=perintah,
                font=("Consolas", 9, "bold"),
                bg=PANEL2,
                fg=WHITE,
                activebackground=warna,
                activeforeground="#090719",
                relief="flat",
                bd=0,
                cursor="hand2",
                padx=12,
                pady=9,
                highlightbackground=warna,
                highlightthickness=2
            )

            tombol.pack(
                side="left",
                expand=True,
                fill="x",
                padx=5
            )

            tombol.bind(
                "<Enter>",
                lambda e: tombol.config(
                    bg=warna,
                    fg="#090719"
                )
            )

            tombol.bind(
                "<Leave>",
                lambda e: tombol.config(
                    bg=PANEL2,
                    fg=WHITE
                )
            )

        tombol_pixel(
            "✚ HUBUNGKAN",
            "#55E6A5",
            self.hubungkan
        )

        tombol_pixel(
            "↻ REFRESH",
            CYAN,
            self.muat_pilihan
        )

        tombol_pixel(
            "✖ PUTUSKAN HUBUNGAN",
            "#FF5470",
            self.putuskan
        )

        # PANEL DAFTAR NARASUMBER
        frame_tabel = tk.Frame(
            self,
            bg=PANEL,
            highlightbackground=PURPLE,
            highlightthickness=2
        )
        frame_tabel.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=8
        )

        tk.Label(
            frame_tabel,
            text="⚑  DAFTAR NARASUMBER PADA EVENT",
            font=("Consolas", 11, "bold"),
            bg=PANEL2,
            fg=CYAN,
            anchor="w",
            padx=12,
            pady=9
        ).pack(fill="x")

        area_tabel = tk.Frame(frame_tabel, bg=PANEL)
        area_tabel.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )

        kolom = (
            "id",
            "nama",
            "keahlian",
            "email",
            "telepon"
        )

        style = ttk.Style()

        style.configure(
            "Galaxy.Treeview",
            background="#0C0920",
            foreground=WHITE,
            fieldbackground="#0C0920",
            rowheight=30,
            font=("Consolas", 9)
        )

        style.configure(
            "Galaxy.Treeview.Heading",
            background="#30205C",
            foreground=CYAN,
            font=("Consolas", 9, "bold"),
            padding=8
        )

        style.map(
            "Galaxy.Treeview",
            background=[("selected", "#7139C7")],
            foreground=[("selected", "#FFFFFF")]
        )

        self.tabel = ttk.Treeview(
            area_tabel,
            columns=kolom,
            show="headings",
            style="Galaxy.Treeview"
        )

        judul = {
            "id": "ID",
            "nama": "Nama Narasumber",
            "keahlian": "Keahlian",
            "email": "Email",
            "telepon": "Nomor Telepon"
        }

        for kolom_id, teks in judul.items():
            self.tabel.heading(kolom_id, text=teks)

        self.tabel.column("id", width=50, anchor="center")
        self.tabel.column("nama", width=180)
        self.tabel.column("keahlian", width=180)
        self.tabel.column("email", width=200)
        self.tabel.column("telepon", width=130)

        scrollbar = ttk.Scrollbar(
            area_tabel,
            orient="vertical",
            command=self.tabel.yview
        )

        self.tabel.configure(
            yscrollcommand=scrollbar.set
        )

        self.tabel.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(side="right", fill="y")

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_narasumber
        )

    
        

    # Memuat pilihan event dan narasumber
    def muat_pilihan(self):
        try:
            daftar_event = self.__koleksi_event.muat_data()
            daftar_narasumber = self.__koleksi_narasumber.muat_data()

            self.__daftar_event = {
                f"{item.id_event} - {item.nama_event}": item.id_event
                for item in daftar_event
            }

            self.__daftar_narasumber = {
                f"{item.id_narasumber} - {item.nama}": item.id_narasumber
                for item in daftar_narasumber
            }

            self.combo_event["values"] = list(
                self.__daftar_event.keys()
            )

            self.combo_narasumber["values"] = list(
                self.__daftar_narasumber.keys()
            )

            self.var_event.set("")
            self.var_narasumber.set("")
            self.__id_narasumber_terpilih = None

            self.kosongkan_tabel()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal memuat pilihan: {e}"
            )

    # Mengosongkan tabel
    def kosongkan_tabel(self):
        for item in self.tabel.get_children():
            self.tabel.delete(item)

    # Mengambil ID event yang dipilih
    def ambil_id_event(self):
        pilihan = self.var_event.get()

        if not pilihan:
            raise ValueError("Pilih event terlebih dahulu!")

        return self.__daftar_event[pilihan]

    # Ketika event dipilih
    def pilih_event(self, event=None):
        try:
            id_event = self.ambil_id_event()
            self.__id_narasumber_terpilih = None
            self.var_narasumber.set("")

            self.muat_relasi(id_event)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Memuat daftar narasumber pada event
    def muat_relasi(self, id_event):
        daftar = self.__relasi.ambil_narasumber_event(
            id_event
        )

        self.kosongkan_tabel()

        for narasumber in daftar:
            self.tabel.insert(
                "",
                "end",
                values=(
                    narasumber.id_narasumber,
                    narasumber.nama,
                    narasumber.keahlian,
                    narasumber.email,
                    narasumber.no_telepon
                )
            )

    # Menghubungkan narasumber ke event
    def hubungkan(self):
        try:
            id_event = self.ambil_id_event()

            pilihan = self.var_narasumber.get()

            if not pilihan:
                raise ValueError(
                    "Pilih narasumber terlebih dahulu!"
                )

            id_narasumber = self.__daftar_narasumber[pilihan]

            self.__relasi.hubungkan(
                id_event,
                id_narasumber
            )

            messagebox.showinfo(
                "Berhasil",
                "Narasumber berhasil dihubungkan ke event!"
            )

            self.var_narasumber.set("")
            self.muat_relasi(id_event)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Memilih narasumber dari tabel
    def pilih_narasumber(self, event=None):
        pilihan = self.tabel.selection()

        if not pilihan:
            self.__id_narasumber_terpilih = None
            return

        data = self.tabel.item(pilihan[0])["values"]

        self.__id_narasumber_terpilih = data[0]

    # Memutuskan hubungan narasumber dengan event
    def putuskan(self):
        try:
            id_event = self.ambil_id_event()

            if self.__id_narasumber_terpilih is None:
                raise ValueError(
                    "Pilih narasumber dari tabel terlebih dahulu!"
                )

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Apakah kamu yakin ingin memutus hubungan ini?"
            )

            if konfirmasi:
                self.__relasi.putuskan(
                    id_event,
                    self.__id_narasumber_terpilih
                )

                messagebox.showinfo(
                    "Berhasil",
                    "Hubungan berhasil diputuskan!"
                )

                self.__id_narasumber_terpilih = None
                self.muat_relasi(id_event)

        except Exception as e:
            messagebox.showerror("Error", str(e))
