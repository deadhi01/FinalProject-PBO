
import tkinter as tk
from tkinter import ttk, messagebox

from models.event import Event


class EventGUI(tk.Frame):
    def __init__(self, parent, koleksi_event, id_panitia):
        super().__init__(parent)

        self.__koleksi_event = koleksi_event
        self.__id_panitia = id_panitia
        self.__id_terpilih = None

        self.buat_tampilan()
        self.muat_data()

    # Membuat tampilan GUI
    def buat_tampilan(self):
        judul = tk.Label(
            self,
            text="MANAJEMEN EVENT",
            font=("Arial", 18, "bold")
        )
        judul.pack(pady=10)

        # Form input event
        frame_form = ttk.LabelFrame(
            self,
            text="Form Data Event",
            padding=10
        )
        frame_form.pack(fill="x", padx=10, pady=5)

        self.var_nama = tk.StringVar()
        self.var_lokasi = tk.StringVar()
        self.var_tanggal = tk.StringVar()
        self.var_kuota = tk.StringVar()

        ttk.Label(frame_form, text="Nama Event").grid(
            row=0, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_nama,
            width=40
        ).grid(row=0, column=1, pady=5)

        ttk.Label(frame_form, text="Deskripsi").grid(
            row=1, column=0, sticky="w", pady=5
        )
        self.txt_deskripsi = tk.Text(
            frame_form,
            width=40,
            height=3
        )
        self.txt_deskripsi.grid(row=1, column=1, pady=5)

        ttk.Label(frame_form, text="Lokasi").grid(
            row=2, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_lokasi,
            width=40
        ).grid(row=2, column=1, pady=5)

        ttk.Label(frame_form, text="Tanggal (YYYY-MM-DD)").grid(
            row=3, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_tanggal,
            width=40
        ).grid(row=3, column=1, pady=5)

        ttk.Label(frame_form, text="Kuota").grid(
            row=4, column=0, sticky="w", pady=5
        )
        ttk.Entry(
            frame_form,
            textvariable=self.var_kuota,
            width=40
        ).grid(row=4, column=1, pady=5)

        # Tombol CRUD
        frame_tombol = ttk.Frame(frame_form)
        frame_tombol.grid(
            row=5, column=0, columnspan=2, pady=10
        )

        ttk.Button(
            frame_tombol,
            text="Tambah",
            command=self.tambah_event
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Ubah",
            command=self.ubah_event
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Hapus",
            command=self.hapus_event
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_tombol,
            text="Reset",
            command=self.reset_form
        ).pack(side="left", padx=5)


        # Bagian pencarian event
        frame_cari = ttk.Frame(self)
        frame_cari.pack(fill="x", padx=10, pady=5)

        ttk.Label(
            frame_cari,
            text="Cari Nama Event:"
        ).pack(side="left", padx=5)

        self.var_cari = tk.StringVar()

        ttk.Entry(
            frame_cari,
            textvariable=self.var_cari,
            width=35
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_cari,
            text="Cari",
            command=self.cari_event
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_cari,
            text="Tampilkan Semua",
            command=self.muat_data
        ).pack(side="left", padx=5)


        # Tabel event
        frame_tabel = ttk.LabelFrame(
            self,
            text="Daftar Event",
            padding=10
        )
        frame_tabel.pack(
            fill="both", expand=True, padx=10, pady=10
        )

        kolom = (
            "id", "nama", "lokasi",
            "tanggal", "kuota", "panitia"
        )

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings"
        )

        self.tabel.heading("id", text="ID")
        self.tabel.heading("nama", text="Nama Event")
        self.tabel.heading("lokasi", text="Lokasi")
        self.tabel.heading("tanggal", text="Tanggal")
        self.tabel.heading("kuota", text="Kuota")
        self.tabel.heading("panitia", text="ID Panitia")

        self.tabel.column("id", width=40)
        self.tabel.column("nama", width=200)
        self.tabel.column("lokasi", width=120)
        self.tabel.column("tanggal", width=100)
        self.tabel.column("kuota", width=70)
        self.tabel.column("panitia", width=80)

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
            self.pilih_event
        )

    # Memuat data dari database
    def muat_data(self):
        try:
            self.var_cari.set("")
            self.__koleksi_event.muat_data()

            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for event in self.__koleksi_event.tampilkan_event():
                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        event.id_event,
                        event.nama_event,
                        event.lokasi,
                        event.tanggal,
                        event.kuota,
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

            # Mengosongkan tabel
            for item in self.tabel.get_children():
                self.tabel.delete(item)

            # Menampilkan hasil pencarian
            for event in hasil:
                self.tabel.insert(
                    "",
                    "end",
                    values=(
                        event.id_event,
                        event.nama_event,
                        event.lokasi,
                        event.tanggal,
                        event.kuota,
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
