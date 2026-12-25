
import tkinter as tk
from tkinter import ttk, messagebox
from gui.tema import WARNA
from gui.space_effects import SpaceBackground

from models.narasumber import Narasumber


class NarasumberGUI(tk.Frame):
    def __init__(self, parent, koleksi_narasumber):
        super().__init__(parent, bg=WARNA["background"])

        self.space_background = SpaceBackground(self)

        self.__koleksi_narasumber = koleksi_narasumber
        self.__id_terpilih = None

        self.buat_tampilan()
        self.muat_data()

    # Membuat tampilan GUI
    
    # Membuat tampilan GUI bergaya Galaxy Pixel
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
            text="✦  MANAJEMEN NARASUMBER  ✦",
            font=("Consolas", 19, "bold"),
            bg=PANEL,
            fg=CYAN,
            pady=12
        ).pack()

        # AREA FORM DAN ILUSTRASI
        area_atas = tk.Frame(self, bg=BG)
        area_atas.pack(fill="x", padx=10, pady=5)

        area_atas.columnconfigure(0, weight=3)
        area_atas.columnconfigure(1, weight=2)

        # PANEL FORM
        frame_form = tk.Frame(
            area_atas,
            bg=PANEL,
            highlightbackground=PURPLE,
            highlightthickness=2
        )
        frame_form.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 8)
        )

        tk.Label(
            frame_form,
            text="✧  FORM DATA NARASUMBER",
            font=("Consolas", 11, "bold"),
            bg=PANEL2,
            fg=CYAN,
            anchor="w",
            padx=12,
            pady=8
        ).pack(fill="x")

        isi_form = tk.Frame(frame_form, bg=PANEL)
        isi_form.pack(fill="both", padx=15, pady=12)

        self.var_nama = tk.StringVar()
        self.var_keahlian = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_telepon = tk.StringVar()

        isi_form.columnconfigure(1, weight=1)

        def buat_label(teks, baris):
            tk.Label(
                isi_form,
                text=teks,
                font=("Consolas", 10, "bold"),
                bg=PANEL,
                fg=WHITE,
                anchor="w"
            ).grid(
                row=baris,
                column=0,
                sticky="w",
                padx=5,
                pady=9
            )

        def buat_entry(variable, baris):
            tk.Entry(
                isi_form,
                textvariable=variable,
                font=("Consolas", 10),
                bg="#0C0920",
                fg=WHITE,
                insertbackground=CYAN,
                relief="flat",
                highlightbackground=PURPLE,
                highlightcolor=CYAN,
                highlightthickness=1
            ).grid(
                row=baris,
                column=1,
                sticky="ew",
                padx=8,
                pady=9,
                ipady=7
            )

        buat_label("★  Nama", 0)
        buat_entry(self.var_nama, 0)

        buat_label("✧  Keahlian", 1)
        buat_entry(self.var_keahlian, 1)

        buat_label("✉  Email", 2)
        buat_entry(self.var_email, 2)

        buat_label("☎  Nomor Telepon", 3)
        buat_entry(self.var_telepon, 3)

        # TOMBOL CRUD
        frame_tombol = tk.Frame(frame_form, bg=PANEL)
        frame_tombol.pack(fill="x", padx=10, pady=12)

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
                padx=10,
                pady=9,
                highlightbackground=warna,
                highlightthickness=2
            )

            tombol.pack(
                side="left",
                expand=True,
                fill="x",
                padx=4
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
            "✚ Tambah",
            "#55E6A5",
            self.tambah_narasumber
        )

        tombol_pixel(
            "✎ Ubah",
            "#FFB347",
            self.ubah_narasumber
        )

        tombol_pixel(
            "▣ Hapus",
            "#FF5470",
            self.hapus_narasumber
        )

        tombol_pixel(
            "↻ Reset",
            CYAN,
            self.reset_form
        )

        # PANEL ILUSTRASI LABORATORIUM
        panel_galaxy = tk.Frame(
            area_atas,
            bg="#08051C",
            highlightbackground=CYAN,
            highlightthickness=2
        )
        panel_galaxy.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        tk.Label(
            panel_galaxy,
            text="✦ SPACE RESEARCH LAB ✦",
            font=("Consolas", 11, "bold"),
            bg=PANEL2,
            fg=CYAN,
            pady=8
        ).pack(fill="x")

        kanvas = tk.Canvas(
            panel_galaxy,
            bg="#08051C",
            height=245,
            highlightthickness=0
        )
        kanvas.pack(fill="both", expand=True, padx=5, pady=5)

        # BINTANG PIXEL
        bintang = [
            (25, 25), (90, 45), (170, 20),
            (220, 65), (55, 115), (190, 150),
            (120, 190), (260, 35), (280, 170)
        ]

        for x, y in bintang:
            kanvas.create_rectangle(
                x, y, x + 4, y + 4,
                fill=CYAN,
                outline=CYAN
            )

        # PLANET
        pola_planet = [
            "001111100",
            "011111110",
            "111111111",
            "111111111",
            "111111111",
            "011111110",
            "001111100"
        ]

        for y, baris in enumerate(pola_planet):
            for x, nilai in enumerate(baris):
                if nilai == "1":
                    kanvas.create_rectangle(
                        30 + x * 8,
                        75 + y * 8,
                        38 + x * 8,
                        83 + y * 8,
                        fill="#9655F5",
                        outline="#9655F5"
                    )

        kanvas.create_line(
            45, 115, 130, 85,
            fill=CYAN,
            width=3
        )

        # GEDUNG LABORATORIUM
        kanvas.create_rectangle(
            155, 115, 285, 195,
            fill="#30205C",
            outline=CYAN,
            width=2
        )

        # Atap
        kanvas.create_rectangle(
            190, 85, 250, 115,
            fill="#6739BD",
            outline="#B58AFF",
            width=2
        )

        kanvas.create_rectangle(
            210, 65, 230, 85,
            fill=CYAN,
            outline=CYAN
        )

        # Jendela laboratorium
        for x in [168, 195, 222, 249]:
            kanvas.create_rectangle(
                x, 130, x + 12, 150,
                fill=CYAN,
                outline=CYAN
            )

        # Pintu
        kanvas.create_rectangle(
            205, 160, 235, 195,
            fill="#9655F5",
            outline="#C7A5FF",
            width=2
        )

        # Antena
        kanvas.create_line(
            220, 65, 220, 45,
            fill="#FFB347",
            width=3
        )

        kanvas.create_rectangle(
            215, 38, 225, 48,
            fill="#FFB347",
            outline="#FFB347"
        )

        tk.Label(
            panel_galaxy,
            text="MISSION: MEET THE EXPERTS",
            font=("Consolas", 8, "bold"),
            bg="#08051C",
            fg="#B58AFF",
            pady=5
        ).pack()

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
            pady=7
        )

        tk.Label(
            frame_tabel,
            text="⚑  DAFTAR NARASUMBER",
            font=("Consolas", 11, "bold"),
            bg=PANEL2,
            fg=CYAN,
            anchor="w",
            padx=12,
            pady=8
        ).pack(fill="x")

        area_tabel = tk.Frame(frame_tabel, bg=PANEL)
        area_tabel.pack(
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )

        kolom = (
            "id", "nama", "keahlian", "email", "telepon"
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

        judul_kolom = {
            "id": "ID",
            "nama": "Nama Narasumber",
            "keahlian": "Keahlian",
            "email": "Email",
            "telepon": "Nomor Telepon"
        }

        for kolom_id, judul in judul_kolom.items():
            self.tabel.heading(kolom_id, text=judul)

        self.tabel.column("id", width=45, anchor="center")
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


    # Memuat data dari database
    def muat_data(self):
        try:
            self.__koleksi_narasumber.muat_data()

            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for narasumber in self.__koleksi_narasumber.tampilkan_narasumber():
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

        except Exception as e:
            messagebox.showerror(
                "Error", f"Gagal memuat data: {e}"
            )

    # Mengambil data dari form
    def ambil_data_form(self):
        nama = self.var_nama.get().strip()
        keahlian = self.var_keahlian.get().strip()
        email = self.var_email.get().strip()
        telepon = self.var_telepon.get().strip()

        if not nama:
            raise ValueError("Nama narasumber wajib diisi!")

        return nama, keahlian, email, telepon

    # Menambahkan narasumber
    def tambah_narasumber(self):
        try:
            data = self.ambil_data_form()

            narasumber = Narasumber(
                None,
                data[0],
                data[1],
                data[2],
                data[3]
            )

            self.__koleksi_narasumber.tambah_narasumber(
                narasumber
            )

            messagebox.showinfo(
                "Berhasil",
                "Narasumber berhasil ditambahkan!"
            )

            self.reset_form()
            self.muat_data()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Memilih narasumber dari tabel
    def pilih_narasumber(self, event):
        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0])["values"]
        self.__id_terpilih = data[0]

        narasumber = next(
            (
                item for item in
                self.__koleksi_narasumber.tampilkan_narasumber()
                if item.id_narasumber == self.__id_terpilih
            ),
            None
        )

        if narasumber is not None:
            self.var_nama.set(narasumber.nama)
            self.var_keahlian.set(narasumber.keahlian or "")
            self.var_email.set(narasumber.email or "")
            self.var_telepon.set(narasumber.no_telepon or "")

    # Mengubah narasumber
    def ubah_narasumber(self):
        try:
            if self.__id_terpilih is None:
                raise ValueError(
                    "Pilih narasumber terlebih dahulu!"
                )

            data = self.ambil_data_form()

            narasumber = Narasumber(
                self.__id_terpilih,
                data[0],
                data[1],
                data[2],
                data[3]
            )

            self.__koleksi_narasumber.ubah_narasumber(
                narasumber
            )

            messagebox.showinfo(
                "Berhasil",
                "Narasumber berhasil diubah!"
            )

            self.reset_form()
            self.muat_data()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Menghapus narasumber
    def hapus_narasumber(self):
        try:
            if self.__id_terpilih is None:
                raise ValueError(
                    "Pilih narasumber terlebih dahulu!"
                )

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Apakah kamu yakin ingin menghapus narasumber ini?"
            )

            if konfirmasi:
                self.__koleksi_narasumber.hapus_narasumber(
                    self.__id_terpilih
                )

                messagebox.showinfo(
                    "Berhasil",
                    "Narasumber berhasil dihapus!"
                )

                self.reset_form()
                self.muat_data()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Mengosongkan form
    def reset_form(self):
        self.var_nama.set("")
        self.var_keahlian.set("")
        self.var_email.set("")
        self.var_telepon.set("")

        self.__id_terpilih = None

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)
