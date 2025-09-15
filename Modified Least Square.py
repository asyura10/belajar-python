# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 13 September 2025
# Deskripsi : Modified Least Square

# Definisi dan Spesifikasi
# Cari jarak sebuah titik dari titik (0,0) dengan rumus MLS
#fungsi MLS untuk mencari jarak sebuah titik dari titik (0,0) dengan rumus MLS
# parameter x : 2 real dan range : real

#Realisasi (mendefinisikan fungsi)
def MLS(x,y):
    return (x*x + y*y) ** 0.5 #(mengkalikan x dan y dengan dirinya sendiri lalu diakarkan)

#Aplikasi 
print(MLS(1,2))  
print(MLS(3,4))  