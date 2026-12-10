# mengambil data/fungsi dari file konfigurasi.py, tampilan.py, logika.py, dan hasil.py
from konfigurasi import total_ronde, nama_pilihan, pesan_hasil, buat_skor_awal
from tampilan import tampilkan_intro, tampilkan_header_ronde, tampilkan_hasil_ronde
from logika import ambil_pilihan_pemain, pilihan_komputer, tentukan_pemenang
from hasil import tampilkan_hasil_akhir

# mendefinisikan fungsi utama yang mengatur jalannya permainan
def main():
    skor = buat_skor_awal()  #membuat skor awal (kemungkinan dictionary berisi menang, kalah, seri = 0)
    putaran = 0  #penghitung ronde yang sudah dimainkan, dimulai dari 0
    tampilkan_intro(total_ronde)  # menampilkan pembukaan permainan beserta jumlah total ronde

    # mengulang selama ronde yang dimainkan masih kurang dari total ronde
    while putaran < total_ronde:
        tampilkan_header_ronde(putaran + 1, total_ronde)
        pemain = ambil_pilihan_pemain()
        if pemain is None:
            continue

        # menambah hitungan ronde karena input sudah valid
        putaran += 1
        komputer = pilihan_komputer()
        hasil = tentukan_pemenang(pemain, komputer)
        skor[hasil] += 1

        # menampilkan hasil ronde ini
        tampilkan_hasil_ronde(
            pemain, komputer, hasil, skor, nama_pilihan, pesan_hasil
        )

    # setelah semua ronde selesai, menampilkan hasil akhir permainan
    tampilkan_hasil_akhir(putaran, skor)

# mengecek apakah file ini dijalankan langsung (bukan di-import oleh file lain)
if __name__ == "__main__":
    main()
