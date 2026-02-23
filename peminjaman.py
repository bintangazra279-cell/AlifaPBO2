from datetime import datetime 
class Peminjaman:
    def __init__(self, anggota, buku):
        self.anggota = anggota
        self.buku = buku
        self.tanggal_pinjam = datetime.now()
        self.tanggal_kembali = None

    def proses_peminjaman(self):
        self.anggota.pinjam_buku(self.buku)

    def proses_pengembalian(self):
        self.tanggal_kembali = datetime.now()
        self.anggota.kembalikan_buku(self.buku)