#Menampilkan judul permainan dan daftar pilihan 
def tampilkan_intro(TOTAL_RONDE):
        print("        GUNTING BATU KERTAS              ")
        print("=========================================")
        print(f"Jumlah ronde : {TOTAL_RONDE}")
        print("-----------------------------------------")
        print("[1] Gunting [2] Batu [3] Kertas")

#Menampilkan ronde ke berapa yang sedang berlangsung
def tampilan_header_ronde(ronde_ke, TOTAL_RONDE):
        print()
        print(f"[ RONDE {ronde_ke} / {TOTAL_RONDE} ]")
        print("-----------------------------------------")

#Menampilkan pilihan pemain, pilihan komputer, hasil ronde dan skor sementara
def tampilan_hasil_ronde(pemain, komputer, hasil, skor, nama_pilihan, pesan_hasil):
        print(f"  Anda          : {nama_pilihan[pemain]}")
        print(f"  Komputer      : {nama_pilihan[komputer]}")
        print(f"  Hasil         : {pesan_hasil[hasil]}")
        print(f"  Skor          : Anda {skor['pemain']} - {skor['komputer']} Komputer (seri {skor['seri']}")