
from models.registrasi import Registrasi

# Membuat objek registrasi
registrasi1 = Registrasi(1, 101, 201)

print("=== DATA REGISTRASI AWAL ===")
print(registrasi1.tampilkan_info())

# Mengubah status registrasi
registrasi1.ubah_status("Dikonfirmasi")

print("\n=== DATA REGISTRASI SETELAH DIKONFIRMASI ===")
print(registrasi1.tampilkan_info())
