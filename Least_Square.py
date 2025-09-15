# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 3 September 2025
# Deskripsi : Least Square

# Definisi dan Spesifikasi
# Cari jarak terdekat dari titik (x1, y1) ke (x2, y2) gunakan 
# parameter x : 4 real dan range : real

#Realisasi (mendefinisikan fungsi)
def FX2(x):
    #Menghasilkan kuadrat dari x
    return x * x

def dif2(x, y):
    #Menghasilkan kuadrat dari selisih x dan y
    return FX2(x - y)

def LS(x1, x2, y1, y2):
    #Least Square: jarak antara titik (x1,y1) dengan (x2,y2)
    return (dif2(x2, x1) + dif2(y2, y1)) ** 0.5

#Aplikasi 
print(LS(1, 5, 3, 6))  
print(LS(0, 3, 0, 4))  