
import tkinter as tk
from tkinter import ttk, messagebox

from models.kehadiran import Kehadiran
from services.koleksi_kehadiran import KoleksiKehadiran


class KehadiranGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Kehadiran Peserta Event")
        self.root.geometry("900x600")
        self.root.resizable(False, False)

        # Menghubungkan GUI dengan koleksi kehadiran
        self.koleksi = KoleksiKehadiran()

        self.buat_tampilan()

    # Membuat tampilan utama
    def buat_tampilan(self):
        judul = tk.Label(
            self.root,
            text="SISTEM KEHADIRAN PESERTA EVENT",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#1F4E79",
            pady=15
        )
        judul.pack(fill="x")

        # Frame input
        frame_input = tk.LabelFrame(
            self.root,
            text="Form Kehadiran Peserta",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        frame_input.pack(fill="x", padx=20, pady=15)

        tk.Label(
            frame_input,
            text="ID Kehadiran"
        ).grid(row=0, column=0, sticky="w", pady=5)

        self.entry_id = tk.Entry(frame_input, width=35)
        self.entry_id.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(
            frame_input,
            text="ID Registrasi"
        ).grid(row=1, column=0, sticky="w", pady=5)

        self.entry_registrasi = tk.Entry(frame_input, width=35)
        self.entry_registrasi.grid(
            row=1, column=1, padx=10, pady=5
        )

        # Frame tombol
        frame_tombol = tk.Frame(frame_input)
        frame_tombol.grid(
            row=2, column=0, columnspan=2, pady=10
        )

        tk.Button(
            frame_tombol,
            text="Tambah Kehadiran",
            command=self.tambah_kehadiran,
            bg="#198754",
            fg="white",
            width=18
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol,
            text="Catat Hadir",
            command=self.catat_kehadiran,
            bg="#0D6EFD",
            fg="white",
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            frame_tombol,
            text="Hapus",
            command=self.hapus_kehadiran,
            bg="#DC3545",
            fg="white",
            width=12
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
            text="Cari ID Kehadiran:"
        ).pack(side="left")

        self.entry_cari = tk.Entry(frame_cari, width=25)
        self.entry_cari.pack(side="left", padx=10)

        tk.Button(
            frame_cari,
            text="Cari",
            command=self.cari_kehadiran
        ).pack(side="left")

        tk.Button(
            frame_cari,
            text="Tampilkan Semua",
            command=self.tampilkan_data
        ).pack(side="left", padx=5)

        # Frame tabel
        frame_tabel = tk.LabelFrame(
            self.root,
            text="Daftar Kehadiran Peserta",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        frame_tabel.pack(
            fill="both", expand=True, padx=20, pady=10
        )

        kolom = (
            "id_kehadiran",
            "id_registrasi",
            "waktu_hadir",
            "status"
        )

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings",
            height=10
        )

        self.tabel.heading(
            "id_kehadiran", text="ID Kehadiran"
        )
        self.tabel.heading(
            "id_registrasi", text="ID Registrasi"
        )
        self.tabel.heading(
            "waktu_hadir", text="Waktu Hadir"
        )
        self.tabel.heading(
            "status", text="Status"
        )

        self.tabel.column("id_kehadiran", width=130)
        self.tabel.column("id_registrasi", width=130)
        self.tabel.column("waktu_hadir", width=220)
        self.tabel.column("status", width=150)

        self.tabel.pack(fill="both", expand=True)

        # Informasi jumlah peserta
        self.label_jumlah = tk.Label(
            self.root,
            text="Jumlah Data: 0 | Peserta Hadir: 0",
            font=("Arial", 11, "bold"),
            fg="#1F4E79"
        )
        self.label_jumlah.pack(pady=10)

        self.tampilkan_data()

    # Menambahkan data kehadiran
    def tambah_kehadiran(self):
        try:
            id_kehadiran = int(self.entry_id.get())
            id_registrasi = int(self.entry_registrasi.get())

            if id_kehadiran <= 0 or id_registrasi <= 0:
                messagebox.showwarning(
                    "Peringatan",
                    "ID harus lebih besar dari 0!"
                )
                return

            kehadiran = Kehadiran(
                id_kehadiran,
                id_registrasi
            )

            berhasil = self.koleksi.tambah_kehadiran(
                kehadiran
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data kehadiran berhasil ditambahkan!"
                )
                self.reset_form()
                self.tampilkan_data()

        except ValueError:
            messagebox.showerror(
                "Error",
                "ID harus diisi menggunakan angka!"
            )

    # Mencatat kehadiran peserta
    def catat_kehadiran(self):
        try:
            id_kehadiran = int(self.entry_id.get())

            berhasil = self.koleksi.catat_kehadiran(
                id_kehadiran
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Kehadiran peserta berhasil dicatat!"
                )

            self.tampilkan_data()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan ID Kehadiran yang valid!"
            )

    # Menghapus data kehadiran
    def hapus_kehadiran(self):
        try:
            id_kehadiran = int(self.entry_id.get())

            if self.koleksi.cari_kehadiran(
                id_kehadiran
            ) is None:
                messagebox.showwarning(
                    "Peringatan",
                    "Data kehadiran tidak ditemukan!"
                )
                return

            konfirmasi = messagebox.askyesno(
                "Konfirmasi",
                "Yakin ingin menghapus data kehadiran?"
            )

            if konfirmasi:
                self.koleksi.hapus_kehadiran(
                    id_kehadiran
                )
                self.tampilkan_data()
                self.reset_form()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan ID Kehadiran yang valid!"
            )

    # Mencari data kehadiran
    def cari_kehadiran(self):
        try:
            id_kehadiran = int(self.entry_cari.get())

            hasil = self.koleksi.cari_kehadiran(
                id_kehadiran
            )

            self.bersihkan_tabel()

            if hasil:
                self.masukkan_ke_tabel(hasil)
            else:
                messagebox.showinfo(
                    "Informasi",
                    "Data kehadiran tidak ditemukan!"
                )

        except ValueError:
            messagebox.showerror(
                "Error",
                "Masukkan ID Kehadiran berupa angka!"
            )

    # Menampilkan seluruh data
    def tampilkan_data(self):
        self.bersihkan_tabel()

        for kehadiran in self.koleksi.get_semua_kehadiran():
            self.masukkan_ke_tabel(kehadiran)

        self.perbarui_jumlah()

    # Memasukkan data ke tabel
    def masukkan_ke_tabel(self, kehadiran):
        waktu = kehadiran.get_waktu_hadir()

        if waktu is not None:
            waktu = waktu.strftime("%d-%m-%Y %H:%M:%S")
        else:
            waktu = "-"

        self.tabel.insert(
            "",
            "end",
            values=(
                kehadiran.get_id_kehadiran(),
                kehadiran.get_id_registrasi(),
                waktu,
                kehadiran.get_status()
            )
        )

    # Membersihkan tabel
    def bersihkan_tabel(self):
        for item in self.tabel.get_children():
            self.tabel.delete(item)

    # Memperbarui jumlah kehadiran
    def perbarui_jumlah(self):
        jumlah_data = self.koleksi.jumlah_kehadiran()
        jumlah_hadir = self.koleksi.jumlah_peserta_hadir()

        self.label_jumlah.config(
            text=(
                f"Jumlah Data: {jumlah_data} | "
                f"Peserta Hadir: {jumlah_hadir}"
            )
        )

    # Membersihkan form
    def reset_form(self):
        self.entry_id.delete(0, tk.END)
        self.entry_registrasi.delete(0, tk.END)
        self.entry_cari.delete(0, tk.END)


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    aplikasi = KehadiranGUI(root)
    root.mainloop()
