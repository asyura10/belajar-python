# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 13 September 2025
# Deskripsi : Mean Olympique

# Definisi dan Spesifikasi
# MeanOlympique : integer integer integer integer (4 int) -> float
'''
Menghasilkan nilai rata-rata dari a, b, c, dan d. dengan 
buang nilai terkecil ke 2 dan terbesar ke 2
'''

#Realisasi (mendefinisikan fungsi)
def meanOlympique(a: int, b: int, c: int, d: int) -> float:
    def min(a, b):
            return ((a + b) - abs(a - b)) / 2
    def max(a, b):
        return ((a + b) + abs(a - b)) / 2
    # Cari min manual
    min1 = min(a, b)
    min2 = min(c, d)
    terkecil2 = max(min1, min2)
    # Cari max manual
    max1 = max(a, b)   
    max2 = max(c, d)
    terbesar2 = min(max1, max2)
    total = a + b + c + d - terkecil2 - terbesar2
    return total / 2
# Aplikasi
hasil = meanOlympique(10, 20, 80, 25)   
print("Mean Olympique:", hasil)
hasil = meanOlympique(1, 2, 3, 4)   
print("Mean Olympique:", hasil) 
