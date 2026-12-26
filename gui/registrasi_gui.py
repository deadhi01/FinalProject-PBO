
import tkinter as tk
from tkinter import ttk, messagebox

from models.registrasi import Registrasi
from services.koleksi_registrasi import KoleksiRegistrasi


class RegistrasiGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Registrasi Event")
        self.root.geometry("850x550")
        self.root.resizable(False, False)

        # Menghubungkan GUI dengan koleksi registrasi
        self.koleksi = KoleksiRegistrasi()

        self.buat_tampilan()

    # Membuat tampilan utama
    def buat_tampilan(self):
        judul = tk.Label(
            self.root,
            text="SISTEM REGISTRASI PESERTA EVENT",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#1F4E79",
            pady=15
        )
        judul.pack(fill="x")

        # Frame input
        frame_input = tk.LabelFrame(
            self.root,
            text="Form Registrasi Peserta",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        frame_input.pack(fill="x", padx=20, pady=15)

        tk.Label(frame_input, text="ID Registrasi").grid(
            row=0, column=0, sticky="w", pady=5
        )
        self.entry_id = tk.Entry(frame_input, width=35)
        self.entry_id.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_input, text="ID Peserta").grid(
            row=1, column=0, sticky="w", pady=5
        )
        self.entry_peserta = tk.Entry(frame_input, width=35)
        self.entry_peserta.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(frame_input, text="ID Event").grid(
            row=2, column=0, sticky="w", pady=5
        )
        self.entry_event = tk.Entry(frame_input, width=35)
        self.entry_event.grid(row=2, column=1, padx=10, pady=5)

        # Tombol
        frame_tombol = tk.Frame(frame_input)
        frame_tombol.grid(row=3, column=0, columnspan=2, pady=10)

        tk.Button(
            frame_tombol,
            text="Tambah Registrasi",
            command=self.tambah_registrasi,
            bg="#198754",
            fg="white",
            width=18
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol,
            text="Hapus Registrasi",
            command=self.hapus_registrasi,
            bg="#DC3545",
            fg="white",
            width=18
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol,
            text="Reset",
            command=self.reset_form,
            width=12
        ).pack(side="left", padx=5)

        # Frame pencarian
        frame_cari = tk.Frame(self.root)
        frame_cari.pack(fill="x", padx=20, pady=5)

        tk.Label(
            frame_cari,
            text="Cari ID Registrasi:"
        ).pack(side="left")

        self.entry_cari = tk.Entry(frame_cari, width=25)
        self.entry_cari.pack(side="left", padx=10)

        tk.Button(
            frame_cari,
            text="Cari",
            command=self.cari_registrasi
        ).pack(side="left")

        tk.Button(
            frame_cari,
            text="Tampilkan Semua",
            command=self.tampilkan_data
        ).pack(side="left", padx=5)

        # Tabel data registrasi
        frame_tabel = tk.LabelFrame(
            self.root,
            text="Daftar Registrasi Peserta",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        frame_tabel.pack(fill="both", expand=True, padx=20, pady=10)

        kolom = (
            "id_registrasi",
            "id_peserta",
            "id_event",
            "tanggal",
            "status"
        )

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings",
            height=8
        )

        self.tabel.heading("id_registrasi", text="ID Registrasi")
        self.tabel.heading("id_peserta", text="ID Peserta")
        self.tabel.heading("id_event", text="ID Event")
        self.tabel.heading("tanggal", text="Tanggal Registrasi")
        self.tabel.heading("status", text="Status")

        self.tabel.column("id_registrasi", width=100)
        self.tabel.column("id_peserta", width=100)
        self.tabel.column("id_event", width=100)
        self.tabel.column("tanggal", width=180)
        self.tabel.column("status", width=120)

        self.tabel.pack(fill="both", expand=True)

        # Menampilkan data awal
        self.tampilkan_data()

    # Menambahkan registrasi
    def tambah_registrasi(self):
        try:
            id_registrasi = int(self.entry_id.get())
            id_peserta = int(self.entry_peserta.get())
            id_event = int(self.entry_event.get())

            if min(id_registrasi, id_peserta, id_event) <= 0:
                messagebox.showwarning(
                    "Peringatan",
                    "Semua ID harus lebih besar dari 0!"
                )
                return

            registrasi = Registrasi(
                id_registrasi,
                id_peserta,
                id_event
            )

            berhasil = self.koleksi.tambah_registrasi(registrasi)

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Registrasi berhasil ditambahkan!"
                )
                self.reset_form()
                self.tampilkan_data()

        except ValueError:
            messagebox.showerror(
                "Error",
                "ID harus diisi dengan angka!"
            )

    # Menghapus registrasi
    def hapus_registrasi(self):
        try:
            id_registrasi = int(self.entry_id.get())

            if self.koleksi.cari_registrasi(id_registrasi) is None:
                messagebox.showwarning(
                    "Peringatan",
                    "Data registrasi tidak ditemukan!"
                )
                return

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Yakin ingin menghapus registrasi ini?"
            )

            if konfirmasi:
                self.koleksi.hapus_registrasi(id_registrasi)
                self.tampilkan_data()
                self.reset_form()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan ID Registrasi yang valid!"
            )

    # Mencari registrasi
    def cari_registrasi(self):
        try:
            id_registrasi = int(self.entry_cari.get())
            hasil = self.koleksi.cari_registrasi(id_registrasi)

            self.bersihkan_tabel()

            if hasil:
                self.masukkan_ke_tabel(hasil)
            else:
                messagebox.showinfo(
                    "Informasi",
                    "Registrasi tidak ditemukan!"
                )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan ID Registrasi berupa angka!"
            )

    # Menampilkan seluruh data
    def tampilkan_data(self):
        self.bersihkan_tabel()

        for registrasi in self.koleksi.get_semua_registrasi():
            self.masukkan_ke_tabel(registrasi)

    # Memasukkan data ke tabel
    def masukkan_ke_tabel(self, registrasi):
        tanggal = registrasi._Registrasi__tanggal_registrasi

        self.tabel.insert(
            "",
            "end",
            values=(
                registrasi.get_id_registrasi(),
                registrasi.get_id_peserta(),
                registrasi.get_id_event(),
                tanggal.strftime("%d-%m-%Y %H:%M:%S"),
                registrasi.get_status()
            )
        )

    # Membersihkan tabel
    def bersihkan_tabel(self):
        for item in self.tabel.get_children():
            self.tabel.delete(item)

    # Membersihkan form
    def reset_form(self):
        self.entry_id.delete(0, tk.END)
        self.entry_peserta.delete(0, tk.END)
        self.entry_event.delete(0, tk.END)
        self.entry_cari.delete(0, tk.END)


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    aplikasi = RegistrasiGUI(root)
    root.mainloop()
