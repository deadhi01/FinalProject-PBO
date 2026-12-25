
import tkinter as tk
from tkinter import ttk, messagebox

from gui.space_effects import SpaceBackground
from gui.tema import WARNA
from models import event
from models.event import Event


class EventGUI(tk.Frame):
    def __init__(self, parent, koleksi_event, id_panitia):
        super().__init__(parent, bg=WARNA["background"])

        # Background animasi luar angkasa
        self.space_background = SpaceBackground(self)

        self.__koleksi_event = koleksi_event
        self.__id_panitia = id_panitia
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
        MUTED = "#B7A9DD"

        # Judul halaman
        header = tk.Frame(
            self,
            bg=PANEL,
            highlightbackground=PURPLE,
            highlightthickness=2
        )
        header.pack(fill="x", padx=12, pady=8)

        tk.Label(
            header,
            text="✦  MANAJEMEN EVENT  ✦",
            font=("Consolas", 19, "bold"),
            bg=PANEL,
            fg=CYAN,
            pady=12
        ).pack()

        # Area form dan ilustrasi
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
            text="🪐  FORM DATA EVENT",
            font=("Consolas", 11, "bold"),
            bg=PANEL2,
            fg=CYAN,
            anchor="w",
            padx=12,
            pady=8
        ).pack(fill="x")

        isi_form = tk.Frame(frame_form, bg=PANEL)
        isi_form.pack(fill="both", padx=15, pady=10)

        self.var_nama = tk.StringVar()
        self.var_lokasi = tk.StringVar()
        self.var_tanggal = tk.StringVar()
        self.var_kuota = tk.StringVar()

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
                pady=6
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
                pady=6,
                ipady=6
            )

        isi_form.columnconfigure(1, weight=1)

        buat_label("★  Nama Event", 0)
        buat_entry(self.var_nama, 0)

        buat_label("▤  Deskripsi", 1)

        self.txt_deskripsi = tk.Text(
            isi_form,
            height=3,
            font=("Consolas", 10),
            bg="#0C0920",
            fg=WHITE,
            insertbackground=CYAN,
            relief="flat",
            highlightbackground=PURPLE,
            highlightcolor=CYAN,
            highlightthickness=1
        )
        self.txt_deskripsi.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=8,
            pady=6
        )

        buat_label("📍  Lokasi", 2)
        buat_entry(self.var_lokasi, 2)

        buat_label("▦  Tanggal", 3)
        buat_entry(self.var_tanggal, 3)

        buat_label("♟  Kuota", 4)
        buat_entry(self.var_kuota, 4)

        # Tombol pixel
        frame_tombol = tk.Frame(frame_form, bg=PANEL)
        frame_tombol.pack(fill="x", padx=10, pady=(0, 12))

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
                pady=8,
                highlightbackground=warna,
                highlightthickness=2
            )

            tombol.pack(side="left", expand=True, fill="x", padx=4)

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

        tombol_pixel("✚ Tambah", "#55E6A5", self.tambah_event)
        tombol_pixel("✎ Ubah", "#FFB347", self.ubah_event)
        tombol_pixel("▣ Hapus", "#FF5470", self.hapus_event)
        tombol_pixel("↻ Reset", CYAN, self.reset_form)

        # PANEL ILUSTRASI LUAR ANGKASA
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
            text="✦ GALAXY STATION ✦",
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

        # Bintang pixel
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

        # Planet pixel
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
                        35 + x * 9,
                        65 + y * 9,
                        44 + x * 9,
                        74 + y * 9,
                        fill="#9655F5",
                        outline="#9655F5"
                    )

        # Cincin planet
        kanvas.create_line(
            55, 105, 155, 75,
            fill="#42E8F5",
            width=4
        )

        # Stasiun luar angkasa
        kanvas.create_rectangle(
            185, 115, 285, 180,
            fill="#32206E",
            outline=CYAN,
            width=2
        )

        kanvas.create_rectangle(
            215, 90, 255, 115,
            fill="#6739BD",
            outline="#B58AFF",
            width=2
        )

        kanvas.create_rectangle(
            228, 75, 242, 90,
            fill="#42E8F5",
            outline=CYAN
        )

        # Jendela stasiun
        for x in [195, 220, 245, 270]:
            kanvas.create_rectangle(
                x, 130, x + 10, 145,
                fill="#42E8F5",
                outline="#42E8F5"
            )

        kanvas.create_rectangle(
            220, 155, 245, 180,
            fill="#8B5CF6",
            outline="#C7A5FF"
        )

        tk.Label(
            panel_galaxy,
            text="MISSION: MANAGE YOUR EVENTS",
            font=("Consolas", 8, "bold"),
            bg="#08051C",
            fg="#B58AFF",
            pady=5
        ).pack()

        # PANEL PENCARIAN
        frame_cari = tk.Frame(
            self,
            bg=PANEL,
            highlightbackground=PURPLE,
            highlightthickness=2
        )
        frame_cari.pack(fill="x", padx=10, pady=5)

        tk.Label(
            frame_cari,
            text="⌕",
            font=("Consolas", 19, "bold"),
            bg=PANEL,
            fg=CYAN
        ).pack(side="left", padx=8)

        self.var_cari = tk.StringVar()

        tk.Entry(
            frame_cari,
            textvariable=self.var_cari,
            font=("Consolas", 10),
            bg="#0C0920",
            fg=WHITE,
            insertbackground=CYAN,
            relief="flat"
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=5,
            ipady=8
        )

        def tombol_cari(teks, perintah):
            tk.Button(
                frame_cari,
                text=teks,
                command=perintah,
                font=("Consolas", 9, "bold"),
                bg=CYAN,
                fg="#090719",
                activebackground="#B58AFF",
                relief="flat",
                cursor="hand2",
                padx=12,
                pady=7
            ).pack(side="left", padx=5, pady=5)

        tombol_cari("⌕ CARI", self.cari_event)
        tombol_cari("↻ TAMPILKAN SEMUA", self.muat_data)

        # PANEL DAFTAR EVENT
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
            pady=5
        )

        tk.Label(
            frame_tabel,
            text="⚑  DAFTAR EVENT",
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
            "id", "nama", "lokasi",
            "tanggal", "kuota", "terdaftar",
            "sisa", "panitia"
        )

        style = ttk.Style()

        style.configure(
            "Galaxy.Treeview",
            background="#0C0920",
            foreground=WHITE,
            fieldbackground="#0C0920",
            rowheight=30,
            font=("Consolas", 9),
            bordercolor=PURPLE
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
            "nama": "Nama Event",
            "lokasi": "Lokasi",
            "tanggal": "Tanggal",
            "kuota": "Kuota Maksimal",
            "terdaftar": "Terdaftar",
            "sisa": "Sisa Kuota",
            "panitia": "ID Panitia"
    }

        

        for kolom_id, judul in judul_kolom.items():
            self.tabel.heading(kolom_id, text=judul)

        self.tabel.column("id", width=45, anchor="center")
        self.tabel.column("nama", width=200)
        self.tabel.column("lokasi", width=120)
        self.tabel.column("tanggal", width=100)
        self.tabel.column("kuota", width=100, anchor="center")
        self.tabel.column("terdaftar", width=100, anchor="center")
        self.tabel.column("sisa", width=100, anchor="center")
        self.tabel.column("panitia", width=90, anchor="center")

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
            self.pilih_event
        )


    # Memuat data dari database
    
    # Memuat data dari database
    def muat_data(self):
        try:
            self.var_cari.set("")
            self.__koleksi_event.muat_data()

            ringkasan = self.__koleksi_event.ambil_ringkasan_kuota()

            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for event in self.__koleksi_event.tampilkan_event():
                jumlah = ringkasan.get(event.id_event, 0)
                sisa = max(0, event.kuota - jumlah)

                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        event.id_event,
                        event.nama_event,
                        event.lokasi,
                        event.tanggal,
                        event.kuota,
                        jumlah,
                        sisa,
                        event.id_panitia
                    )
                )

        except Exception as e:
            messagebox.showerror(
                "Error", f"Gagal memuat data: {e}"
            )


    
    # Mencari event
    def cari_event(self):
        try:
            kata_kunci = self.var_cari.get().strip()

            if not kata_kunci:
                messagebox.showwarning(
                    "Peringatan",
                    "Masukkan nama event yang ingin dicari!"
                )
                return

            hasil = self.__koleksi_event.cari_event(kata_kunci)
            ringkasan = self.__koleksi_event.ambil_ringkasan_kuota()


            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for event in hasil:
                jumlah = ringkasan.get(event.id_event, 0)
                sisa = max(0, event.kuota - jumlah)

                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        event.id_event,
                        event.nama_event,
                        event.lokasi,
                        event.tanggal,
                        event.kuota,
                        jumlah,
                        sisa,
                        event.id_panitia
                    )
                )

            if not hasil:
                messagebox.showinfo(
                    "Informasi",
                    "Event tidak ditemukan!"
                )

        except Exception as e:
            messagebox.showerror("Error", str(e))


    # Mengambil data dari form
    def ambil_data_form(self):
        nama = self.var_nama.get().strip()
        deskripsi = self.txt_deskripsi.get(
            "1.0", "end-1c"
        ).strip()
        lokasi = self.var_lokasi.get().strip()
        tanggal = self.var_tanggal.get().strip()
        kuota = self.var_kuota.get().strip()

        if not nama or not lokasi or not tanggal or not kuota:
            raise ValueError("Semua data wajib diisi!")

        from datetime import datetime

        tanggal = datetime.strptime(
            tanggal, "%Y-%m-%d"
        ).date()

        kuota = int(kuota)

        return nama, deskripsi, lokasi, tanggal, kuota

    # Menambahkan event
    def tambah_event(self):
        try:
            data = self.ambil_data_form()

            event = Event(
                None,
                data[0],
                data[1],
                data[2],
                data[3],
                data[4],
                self.__id_panitia
            )

            self.__koleksi_event.tambah_event(event)

            messagebox.showinfo(
                "Berhasil", "Event berhasil ditambahkan!"
            )

            self.reset_form()
            self.muat_data()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Memilih event dari tabel
    def pilih_event(self, event_gui):
        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0])["values"]
        self.__id_terpilih = data[0]

        event = next(
            (
                item for item in
                self.__koleksi_event.tampilkan_event()
                if item.id_event == self.__id_terpilih
            ),
            None
        )

        if event is not None:
            self.var_nama.set(event.nama_event)
            self.txt_deskripsi.delete("1.0", "end")
            self.txt_deskripsi.insert("1.0", event.deskripsi or "")
            self.var_lokasi.set(event.lokasi)
            self.var_tanggal.set(str(event.tanggal))
            self.var_kuota.set(str(event.kuota))

    # Mengubah event
    def ubah_event(self):
        try:
            if self.__id_terpilih is None:
                raise ValueError("Pilih event terlebih dahulu!")

            data = self.ambil_data_form()

            event = Event(
                self.__id_terpilih,
                data[0],
                data[1],
                data[2],
                data[3],
                data[4],
                self.__id_panitia
            )

            self.__koleksi_event.ubah_event(event)

            messagebox.showinfo(
                "Berhasil", "Event berhasil diubah!"
            )

            self.reset_form()
            self.muat_data()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Menghapus event
    def hapus_event(self):
        try:
            if self.__id_terpilih is None:
                raise ValueError("Pilih event terlebih dahulu!")

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Apakah kamu yakin ingin menghapus event ini?"
            )

            if konfirmasi:
                self.__koleksi_event.hapus_event(
                    self.__id_terpilih
                )

                messagebox.showinfo(
                    "Berhasil", "Event berhasil dihapus!"
                )

                self.reset_form()
                self.muat_data()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # Mengosongkan form
    def reset_form(self):
        self.var_nama.set("")
        self.var_lokasi.set("")
        self.var_tanggal.set("")
        self.var_kuota.set("")
        self.txt_deskripsi.delete("1.0", "end")

        self.__id_terpilih = None

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)
