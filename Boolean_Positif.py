# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 3 September 2025
# Deskripsi : Boolean Positif

# Definisi dan Spesifikasi
# Cek angka itu positif apa gak 
# parameter x : integer dan range nya bool

#realisasi (mendefinisikan fungsi)
def boolean_positif(x: int) -> bool:
    """Menghasilkan nilai True jika x >= 0, dan False jika negatif"""
    return x >= 0

#Aplikasi
print (boolean_positif(5))  
print (boolean_positif(-3))