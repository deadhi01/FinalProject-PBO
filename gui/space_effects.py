
import tkinter as tk
import random


class SpaceBackground:
    def __init__(self, parent):
        self.parent = parent

        self.canvas = tk.Canvas(
            parent,
            bg="#080719",
            highlightthickness=0
        )

        self.canvas.place(
            x=0,
            y=0,
            relwidth=1,
            relheight=1
        )

        self.canvas.lower("all")

        self.stars = []
        self.ship_x = -100
        self.ship_y = 100
        self.ship_direction = 1

        random.seed(25)

        for i in range(65):
            self.stars.append({
                "x": random.randint(0, 1200),
                "y": random.randint(0, 800),
                "size": random.choice([2, 3, 4]),
                "color": random.choice([
                    "#FFFFFF",
                    "#42E8F5",
                    "#B78AFF",
                    "#FF8CFF"
                ]),
                "visible": True
            })

        self.gambar_latar()
        self.animasi()

    # Membuat gambar pixel menggunakan kotak
    def kotak(self, x, y, ukuran, warna):
        self.canvas.create_rectangle(
            x,
            y,
            x + ukuran,
            y + ukuran,
            fill=warna,
            outline=warna
        )

    # Membuat planet pixel
    def gambar_planet(self, x, y):
        warna = [
            "#542A9E",
            "#7545C7",
            "#A779F2",
            "#C6A0FF"
        ]

        pola = [
            "001111100",
            "011111110",
            "111111111",
            "111221111",
            "112222211",
            "112222211",
            "011111110",
            "001111100"
        ]

        for baris, pola_baris in enumerate(pola):
            for kolom, nilai in enumerate(pola_baris):
                if nilai != "0":
                    self.kotak(
                        x + kolom * 8,
                        y + baris * 8,
                        8,
                        warna[int(nilai) % len(warna)]
                    )

        # Cincin planet
        self.canvas.create_line(
            x - 12, y + 35,
            x + 80, y + 12,
            fill="#42E8F5",
            width=3
        )

    # Membuat pesawat pixel
    def gambar_pesawat(self, x, y):
        pola = [
            "000001000000",
            "000011100000",
            "000111110000",
            "111111111111",
            "111111111111",
            "001111110000",
            "000110110000",
            "000010100000"
        ]

        for baris, pola_baris in enumerate(pola):
            for kolom, nilai in enumerate(pola_baris):
                if nilai == "1":
                    warna = "#42E8F5"

                    if baris in [3, 4]:
                        warna = "#A779FF"

                    self.kotak(
                        x + kolom * 5,
                        y + baris * 5,
                        5,
                        warna
                    )

        # Api pesawat
        self.kotak(x - 10, y + 15, 8, "#FFB347")
        self.kotak(x - 18, y + 15, 5, "#FF5470")

    # Membuat maskot astronot pixel
    def gambar_astronaut(self, x, y):
        # Kepala
        self.kotak(x + 15, y, 20, "#E8EAF6")
        self.kotak(x + 10, y + 5, 30, "#E8EAF6")

        # Kaca helm
        self.kotak(x + 15, y + 8, 20, "#42E8F5")
        self.kotak(x + 20, y + 12, 10, "#25205A")

        # Tubuh
        self.kotak(x + 15, y + 35, 20, "#E8EAF6")
        self.kotak(x + 10, y + 40, 30, "#A779FF")

        # Kaki
        self.kotak(x + 10, y + 65, 10, "#E8EAF6")
        self.kotak(x + 30, y + 65, 10, "#E8EAF6")

        # Antena
        self.kotak(x + 24, y - 8, 4, "#42E8F5")

    # Menggambar semua dekorasi
    def gambar_latar(self):
        self.canvas.delete("all")

        lebar = self.parent.winfo_width()
        tinggi = self.parent.winfo_height()

        if lebar < 2 or tinggi < 2:
            lebar = 1100
            tinggi = 650

        # Bintang
        for star in self.stars:
            if star["visible"]:
                self.kotak(
                    star["x"] % lebar,
                    star["y"] % tinggi,
                    star["size"],
                    star["color"]
                )

        # Planet di pojok kanan atas
        self.gambar_planet(lebar - 125, 55)

        # Astronot di pojok kiri bawah
        self.gambar_astronaut(25, tinggi - 105)

        # Pesawat
        self.gambar_pesawat(
            self.ship_x,
            self.ship_y
        )

        # Nebula dekoratif
        self.canvas.create_oval(
            lebar - 280,
            tinggi - 100,
            lebar + 100,
            tinggi + 100,
            fill="#171039",
            outline=""
        )

    # Animasi bintang dan pesawat
    def animasi(self):
        lebar = self.parent.winfo_width()

        if lebar > 2:
            for star in self.stars:
                star["visible"] = random.choice(
                    [True, True, True, False]
                )

            self.ship_x += 5

            if self.ship_x > lebar + 50:
                self.ship_x = -100
                self.ship_y = random.randint(70, 180)

            self.gambar_latar()

        self.parent.after(400, self.animasi)
