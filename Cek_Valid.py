# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 3 September 2025
# Deskripsi : cek valid

# Definisi dan Spesifikasi
# Cek angka kecil dari 5 atau besar dari 500
# parameter x : int dan range : bool

#Realisasi (mendefinisikan fungsi)
def ApakahValid (x :int) -> bool:
    return x<5 or x>500

#Aplikasi 
print (ApakahValid(6))
print (ApakahValid(0))