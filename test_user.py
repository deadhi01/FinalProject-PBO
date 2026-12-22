
from models.user import Admin, Panitia

# Membuat objek Admin
admin = Admin(1, "Budi", "budi@gmail.com", "12345")

# Membuat objek Panitia
panitia = Panitia(2, "Andi", "andi@gmail.com", "12345")

# Menampilkan informasi
print("=== DATA ADMIN ===")
print(admin.tampilkan_info())
print(admin.deskripsi_peran())

print("\n=== DATA PANITIA ===")
print(panitia.tampilkan_info())
print(panitia.deskripsi_peran())
