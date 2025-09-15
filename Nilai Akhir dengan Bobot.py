# Nama File : latihan.py
# Pembuat : Said Irfan Halim
# Tanggal : 13 September 2025
# Deskripsi : Nilai Akhir dengan Bobot

# Definisi dan Spesifikasi
# NilaiAkhir : 5 real → real
'''
fungsi yang menerima lima parameter nilai dan mengeluarkan nilai akhir dari rata-rata
semua nilai tersebut, dengan memperhatikan Bobot nilai akhir 
dengan ketentuan sebagai berikut:
- Nilai Aktivitas Partisipatif → 10% (akt)
- Nilai Tugas → 20% (tug)
- Nilai Proyek → 40% (pro)
- Nilai UTS → 15% (uts)
- Nilai UAS → 15% (uas)
'''

#Realisasi (mendefinisikan fungsi)
def nilaiAkhir(akt: float, tug: float, pro: float, uts: float, uas: float) -> float:
    return (0.1 * akt) + (0.2 * tug) + (0.4 * pro) + (0.15 * uts) + (0.15 * uas)
# Aplikasi
hasil = nilaiAkhir(80, 90, 75, 85, 90)
print("Nilai Akhir:", hasil)
hasil = nilaiAkhir(60, 70, 80, 90, 100)
print("Nilai Akhir:", hasil)
hasil = nilaiAkhir(100, 100, 100, 100, 100)
print("Nilai Akhir:", hasil)