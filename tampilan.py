#Menampilkan judul permainan dan daftar pilihan 
def tampilkan_intro(total_ronde):
        print("=========================================")
        print("        GUNTING BATU KERTAS              ")
        print("=========================================")
        print(f"Jumlah ronde : {total_ronde}")
        print("-----------------------------------------")
        print("[1] Gunting [2] Batu [3] Kertas")

#Menampilkan ronde ke berapa yang sedang berlangsung
def tampilkan_header_ronde(ronde_ke, total_ronde):
        print()
        print(f"[ RONDE {ronde_ke} / {total_ronde} ]")
        print("-----------------------------------------")

#Menampilkan pilihan pemain, pilihan komputer, hasil ronde dan skor sementara
def tampilkan_hasil_ronde(pemain, komputer, hasil, skor, nama_pilihan, pesan_hasil):
        print(f"  Anda          : {nama_pilihan[pemain]}")
        print(f"  Komputer      : {nama_pilihan[komputer]}")
        print(f"  Hasil         : {pesan_hasil[hasil]}")
        print(f"  Skor          : Anda {skor['pemain']} - {skor['komputer']} Komputer (seri {skor['seri']})")