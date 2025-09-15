# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 13 September 2025
# Deskripsi : Apakah Positif?

# Definisi dan Spesifikasi
# IsPositif : integer → boolean
# fungsi ispositif untuk mengecek apakah x itu positif atau tidak
# parameter x : int -> bool

#Realisasi (mendefinisikan fungsi)
def ispositif(x: int) -> bool:
    return x > 0

#Aplikasi 
print(ispositif(5)) 
print(ispositif(-5))
print(ispositif(0))