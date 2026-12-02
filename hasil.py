# Bagian 4 (Orang 4): Ringkasan dan Hasil Akhir Permainan

import platfrom

def tampilan_hasil_akhir(putaran, skor):
    """Menampilkan rekap skor akhir, juara permainan, dan nama perangkat."""
print()
print("============================================")
print("            HASIL PERMAINAN                 ")
print("============================================")

# Rekap data, diambil dari dictionary skor lewat key-nya
print(f" Jumlah ronde       : {putaran}")
print(f" Anda menang        : {skor['pemain']}")
print(f" Komputer menang    : {skor['komputer']}")
print(f" Seri               : {skor['imbang']}")
print("--------------------------------------------")