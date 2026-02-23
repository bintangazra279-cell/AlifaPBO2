class Anggota:
    def __init__(self, id_anggota, nama, alamat):
        self.id_anggota = id_anggota
        self.nama = nama
        self.alamat = alamat

    def pinjam_buku(self, buku):
        if buku.status == "Tersedia":
            buku.ubah_status("Dipinjam")
            print(f"{self.nama} berhasil meminjam buku {buku.judul}")
        else:
            print("Buku sedang tidak tersedia")

    def kembalikan_buku(self, buku):
        buku.ubah_status("Tersedia")
        print(f"{self.nama} mengembalikan buku {buku.judul}")