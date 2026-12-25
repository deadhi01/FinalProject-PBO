
import tkinter as tk
from tkinter import ttk


# Warna utama tema Galaxy Pixel Space
WARNA = {
    "background": "#090B1A",
    "panel": "#15132B",
    "panel2": "#201B3D",
    "ungu": "#8B5CF6",
    "cyan": "#42E8F5",
    "putih": "#E8EAF6",
    "abu": "#A5A8C7",
    "merah": "#FF5470",
    "hijau": "#55E6A5"
}


def terapkan_tema(root):
    style = ttk.Style(root)

    # Menggunakan tema dasar yang mudah dikustomisasi
    style.theme_use("clam")

    # Tampilan Frame
    style.configure(
        "TFrame",
        background=WARNA["background"]
    )

    style.configure(
        "Galaxy.TFrame",
        background=WARNA["background"]
    )

    # Label
    style.configure(
        "TLabel",
        background=WARNA["background"],
        foreground=WARNA["putih"],
        font=("Consolas", 10)
    )

    # LabelFrame
    style.configure(
        "TLabelframe",
        background=WARNA["panel"],
        bordercolor=WARNA["ungu"],
        relief="solid"
    )

    style.configure(
        "TLabelframe.Label",
        background=WARNA["panel"],
        foreground=WARNA["cyan"],
        font=("Consolas", 10, "bold")
    )

    # Entry
    style.configure(
        "TEntry",
        fieldbackground=WARNA["panel2"],
        foreground=WARNA["putih"],
        insertcolor=WARNA["cyan"],
        bordercolor=WARNA["ungu"],
        padding=6
    )

    # Tombol
    style.configure(
        "TButton",
        background=WARNA["ungu"],
        foreground=WARNA["putih"],
        font=("Consolas", 9, "bold"),
        bordercolor=WARNA["cyan"],
        padding=(12, 7)
    )

    style.map(
        "TButton",
        background=[
            ("active", WARNA["cyan"]),
            ("pressed", "#6840C9")
        ],
        foreground=[
            ("active", WARNA["background"]),
            ("pressed", "#FFFFFF")
        ],
        relief=[
            ("pressed", "sunken"),
            ("active", "raised")
        ]
    )

    # Tabel
    style.configure(
        "Treeview",
        background=WARNA["panel2"],
        foreground=WARNA["putih"],
        fieldbackground=WARNA["panel2"],
        rowheight=30,
        font=("Consolas", 9),
        bordercolor=WARNA["ungu"]
    )

    style.configure(
        "Treeview.Heading",
        background="#302653",
        foreground=WARNA["cyan"],
        font=("Consolas", 9, "bold"),
        padding=8
    )

    style.map(
        "Treeview",
        background=[("selected", WARNA["ungu"])],
        foreground=[("selected", "#FFFFFF")]
    )

    # Notebook / Tab
    style.configure(
        "TNotebook",
        background=WARNA["background"],
        bordercolor=WARNA["ungu"],
        tabmargins=[5, 5, 5, 0]
    )

    style.configure(
        "TNotebook.Tab",
        background=WARNA["panel2"],
        foreground=WARNA["abu"],
        font=("Consolas", 9, "bold"),
        padding=(18, 10)
    )

    style.map(
        "TNotebook.Tab",
        background=[
            ("selected", WARNA["ungu"]),
            ("active", "#39305E")
        ],
        foreground=[
            ("selected", "#FFFFFF"),
            ("active", WARNA["cyan"])
        ]
    )

    # Scrollbar
    style.configure(
        "Vertical.TScrollbar",
        background=WARNA["panel2"],
        troughcolor=WARNA["background"],
        bordercolor=WARNA["background"],
        arrowcolor=WARNA["cyan"]
    )

    root.configure(bg=WARNA["background"])
