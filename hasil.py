# Modul bawaan Python untuk mengambil informasi sistem (dipakai untuk nama komputer)
import platform


# Fungsi menampilkan rekap skor akhir, juara permainan, dan nama perangkat
def tampilkan_hasil_akhir(putaran, skor):
    print()
    print("============================================")
    print("               HASIL PERMAINAN              ")
    print("============================================")
    print("  Jumlah ronde    :", putaran)
    print("  Anda menang     :", skor["pemain"])
    print("  Komputer menang :", skor["komputer"])
    print("  Seri            :", skor["seri"])
    print("--------------------------------------------")

    # Inti: juara ditentukan dengan membandingkan jumlah kemenangan.
    # Ronde seri tidak ikut dihitung dalam perbandingan ini.
    if skor["pemain"] > skor["komputer"]:
        print("  Selamat, Anda juara!")
    elif skor["komputer"] > skor["pemain"]:
        print("  Komputer juara, coba lagi!")
    else:
        # Kalau tidak ada yang lebih banyak, berarti sama -> seri
        print("  Permainan berakhir seri.")

    # platform.node() mengembalikan nama perangkat yang menjalankan program
    print("  Nama komputer   :", platform.node())
    print("============================================")