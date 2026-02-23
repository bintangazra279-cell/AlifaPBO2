class Buku:
    def __init__(self, id_buku, judul, penulis):
        self.id_buku = id_buku
        self.judul = judul
        self.penulis = penulis
        self.status = "Tersedia"

    def tampilkan_info(self):
        print(f"ID: {self.id_buku}")
        print(f"Judul: {self.judul}")
        print(f"Penulis: {self.penulis}")
        print(f"Status: {self.status}")

    def ubah_status(self, status):
        self.status = status