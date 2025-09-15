# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 3 September 2025
# Deskripsi : Mean Olympique

# Definisi dan Spesifikasi
# MeanOlympique : integer integer integer integer (4 int) -> float
# Menghasilkan nilai rata-rata dari a, b, c, dan d.
# Prekondisi: a, b, c, dan d adalah bilangan bulat.


#realisasi (mendefinisikan fungsi)
def meanOlympique(a: int, b: int, c: int, d: int) -> float:

    def pemeriksa(a, b, c, d):
        return a > 0 and b > 0 and c > 0 and d > 0

    if pemeriksa(a, b, c, d):
        def min(a, b):
            return ((a + b) - abs(a - b)) / 2

        def max(a, b):
            return ((a + b) + abs(a - b)) / 2

        # Cari min manual
        min1 = min(a, b)
        min2 = min(c, d)
        terkecil = min(min1, min2)

        # Cari max manual
        max1 = max(a, b)
        max2 = max(c, d)
        terbesar = max(max1, max2)

        total = a + b + c + d - terkecil - terbesar
        return total / 2
    else:
        return "Input harus bilangan bulat positif dan tidak boleh nol"
# Aplikasi
hasil = meanOlympique(10, 20, 50, 25)
print("Mean Olympique:", hasil)
