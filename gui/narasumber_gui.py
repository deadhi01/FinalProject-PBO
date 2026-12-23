
import tkinter as tk
from tkinter import ttk, messagebox

from models.narasumber import Narasumber


class NarasumberGUI(tk.Frame):
    def __init__(self, parent, koleksi_narasumber):
        super().__init__(parent)

        self.__koleksi_narasumber = koleksi_narasumber
        self.__id_terpilih = None

        self.buat_tampilan()
        self.muat_data()

    # Membuat tampilan GUI
    def buat_tampilan(self):
        judul = tk.Label(
            self,
            text="MANAJEMEN NARASUMBER",
            font=("Arial", 18, "bold")
        )
        judul.pack(pady=10)

        # Form input narasumber
        frame_form = ttk.LabelFrame(
            self,
            text="Form Data Narasumber",
            padding=10
        )
        frame_form.pack(fill="x", padx=10, pady=5)

        self.var_nama = tk.StringVar()
        self.var_keahlian = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_telepon = tk.StringVar()

        ttk.Label(frame_form, text="Nama").grid(
            row=0, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_nama,
            width=40
        ).grid(row=0, column=1, pady=5)

        ttk.Label(frame_form, text="Keahlian").grid(
            row=1, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_keahlian,
            width=40
        ).grid(row=1, column=1, pady=5)

        ttk.Label(frame_form, text="Email").grid(
            row=2, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_email,
            width=40
        ).grid(row=2, column=1, pady=5)

        ttk.Label(frame_form, text="Nomor Telepon").grid(
            row=3, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_telepon,
            width=40
        ).grid(row=3, column=1, pady=5)

        # Tombol CRUD
        frame_tombol = ttk.Frame(frame_form)
        frame_tombol.grid(
            row=4, column=0, columnspan=2, pady=10
        )

        ttk.Button(
            frame_tombol,
            text="Tambah",
            command=self.tambah_narasumber
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Ubah",
            command=self.ubah_narasumber
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Hapus",
            command=self.hapus_narasumber
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Reset",
            command=self.reset_form
        ).pack(side="left", padx=5)

        # Tabel narasumber
        frame_tabel = ttk.LabelFrame(
            self,
            text="Daftar Narasumber",
            padding=10
        )
        frame_tabel.pack(
            fill="both", expand=True, padx=10, pady=10
        )

        kolom = (
            "id", "nama", "keahlian", "email", "telepon"
        )

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )

        self.tabel.heading("id", text="ID")
        self.tabel.heading("nama", text="Nama")
        self.tabel.heading("keahlian", text="Keahlian")
        self.tabel.heading("email", text="Email")
        self.tabel.heading("telepon", text="Nomor Telepon")

        self.tabel.column("id", width=40)
        self.tabel.column("nama", width=150)
        self.tabel.column("keahlian", width=180)
        self.tabel.column("email", width=180)
        self.tabel.column("telepon", width=130)

        scrollbar = ttk.Scrollbar(
            frame_tabel,
            orient="vertical",
            command=self.tabel.yview
        )

        self.tabel.configure(
            yscrollcommand=scrollbar.set
        )

        self.tabel.pack(
            side="left", fill="both", expand=True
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
