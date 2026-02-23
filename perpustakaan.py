class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []

    def tambah_buku(self, buku):
        self.daftar_buku.append(buku)
        print("Buku berhasil ditambahkan")

    def hapus_buku(self, buku):
        self.daftar_buku.remove(buku)
        print("Buku berhasil dihapus")

    def tampilkan_semua_buku(self):
        for buku in self.daftar_buku:
            buku.tampilkan_info()
            print("-" * 20)