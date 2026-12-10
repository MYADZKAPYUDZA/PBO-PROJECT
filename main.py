# mengambil data/fungsi dari file konfigurasi.py: jumlah ronde, nama pilihan, pesan hasil, dan pembuat skor awal
from konfigurasi import total_ronde, nama_pilihan, pesan_hasil, buat_skor_awal
# mengambil fungsi untuk menampilkan teks ke layar dari file tampilan.py
from tampilan import tampilkan_intro, tampilkan_header_ronde, tampilkan_hasil_ronde
# mengambil fungsi aturan permainan dari file logika.py
from logika import ambil_pilihan_pemain, pilihan_komputer, tentukan_pemenang
# mengambil fungsi untuk menampilkan hasil akhir dari file hasil.py
from hasil import tampilkan_hasil_akhir


# mendefinisikan fungsi utama yang mengatur jalannya permainan
def main():
    # membuat skor awal (kemungkinan dictionary berisi menang, kalah, seri = 0)
    skor = buat_skor_awal()
    # penghitung ronde yang sudah dimainkan, dimulai dari 0
    putaran = 0

    # menampilkan pembukaan permainan beserta jumlah total ronde
    tampilkan_intro(total_ronde)

    # mengulang selama ronde yang dimainkan masih kurang dari total ronde
    while putaran < total_ronde:
        # menampilkan judul ronde (ditambah 1 agar mulai dari "Ronde 1", bukan 0)
        tampilkan_header_ronde(putaran + 1, total_ronde)
        # meminta pemain memasukkan pilihannya
        pemain = ambil_pilihan_pemain()
        # mengecek apakah input tidak valid (fungsi mengembalikan None)
        if pemain is None:
            # kembali ke awal perulangan tanpa menambah ronde, jadi ronde ini diulang
            continue

        # menambah hitungan ronde karena input sudah valid
        putaran += 1
        # komputer menentukan pilihannya (kemungkinan secara acak)
        komputer = pilihan_komputer()
        # membandingkan pilihan pemain dan komputer untuk menentukan hasilnya
        hasil = tentukan_pemenang(pemain, komputer)
        # menambah 1 pada skor sesuai hasil ronde
        skor[hasil] += 1

        # menampilkan hasil ronde ini
        tampilkan_hasil_ronde(
            # data yang dikirim: kedua pilihan, hasil, skor, nama pilihan, dan pesan hasil
            pemain, komputer, hasil, skor, nama_pilihan, pesan_hasil
        )

    # setelah semua ronde selesai, menampilkan hasil akhir permainan
    tampilkan_hasil_akhir(putaran, skor)


# mengecek apakah file ini dijalankan langsung (bukan di-import oleh file lain)
if __name__ == "__main__":
    # jika ya, jalankan permainan
    main()
