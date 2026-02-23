from perpustakaan import Perpustakaan 
from buku import Buku
from anggota import Anggota
from peminjaman import Peminjaman
# ==============================
# Simulasi Program
# ==============================

# Membuat objek perpustakaan
perpus = Perpustakaan("Perpustakaan UIN Suska Riau")

# Membuat objek buku
buku1 = Buku("B001", "Pemrograman Python", "Andi")
buku2 = Buku("B002", "Struktur Data", "Budi")

# Menambahkan buku ke perpustakaan
perpus.tambah_buku(buku1)
perpus.tambah_buku(buku2)

# Membuat objek anggota
anggota1 = Anggota("A001", "Alifa Rahmania", "Pekanbaru")

# Proses peminjaman
pinjam1 = Peminjaman(anggota1, buku1)
pinjam1.proses_peminjaman()

# Tampilkan daftar buku
perpus.tampilkan_semua_buku()

# Proses pengembalian
pinjam1.proses_pengembalian()

# Tampilkan kembali daftar buku
perpus.tampilkan_semua_buku()