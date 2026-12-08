# Bagian 4 (Orang 4): Ringkasan dan Hasil Akhir Permainan

# Modul bawaan Python untuk mengambil informasi sistem (dipakai untuk nama komputer)
import platform


def tampilkan_hasil_akhir(putaran, skor):
    """Menampilkan rekap skor akhir, juara permainan, dan nama perangkat."""
    print()
    print("============================================")
    print("               HASIL PERMAINAN              ")
    print("============================================")
    print(f"  Jumlah ronde    : {putaran}")
    print(f"  Anda menang     : {skor['pemain']}")
    print(f"  Komputer menang : {skor['komputer']}")
    print(f"  Seri            : {skor['seri']}")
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
    print(f"  Nama komputer   : {platform.node()}")
    print("============================================")