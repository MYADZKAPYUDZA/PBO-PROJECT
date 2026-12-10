from konfigurasi import total_ronde, nama_pilihan, pesan_hasil, buat_skor_awal
from tampilan import tampilkan_intro, tampilkan_header_ronde, tampilkan_hasil_ronde
from logika import ambil_pilihan_pemain, pilihan_komputer, tentukan_pemenang
from hasil import tampilkan_hasil_akhir


def main():
    skor = buat_skor_awal()
    putaran = 0

    tampilkan_intro(total_ronde)

    while putaran < total_ronde:
        tampilkan_header_ronde(putaran + 1, total_ronde)
        pemain = ambil_pilihan_pemain()
        if pemain is None:
            continue

        putaran += 1
        komputer = pilihan_komputer()
        hasil = tentukan_pemenang(pemain, komputer)
        skor[hasil] += 1

        tampilkan_hasil_ronde(
            pemain, komputer, hasil, skor, nama_pilihan, pesan_hasil
        )

    tampilkan_hasil_akhir(putaran, skor)


if __name__ == "__main__":
    main()
