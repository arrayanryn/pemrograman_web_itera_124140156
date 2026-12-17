"""
main.py
=======
Skrip eksekusi untuk menguji seluruh fitur Sistem Manajemen Perpustakaan:
penambahan item, katalog, pencarian (judul/ID), status ketersediaan,
peminjaman, pengembalian dengan denda polimorfik, dan bukti enkapsulasi.

Jalankan dari folder ini:  python main.py
"""
from library_item import LibraryItem, Book, Magazine, DVD
from library import Library
from member import Member


def garis(judul: str):
    print("\n" + "=" * 70)
    print(f" {judul}")
    print("=" * 70)


def main():
    perpus = Library("Perpustakaan ITERA")

    garis("1. MENAMBAHKAN ITEM KE PERPUSTAKAAN")
    perpus.tambah_item(Book("B001", "Laskar Pelangi", 2005, "Andrea Hirata", "978-979-3062-79-1", 529))
    perpus.tambah_item(Book("B002", "Clean Code", 2008, "Robert C. Martin", "978-0-13-235088-4", 464))
    perpus.tambah_item(Book("B003", "Python Crash Course", 2019, "Eric Matthes", "978-1-59327-928-8", 544))
    perpus.tambah_item(Magazine("M001", "National Geographic Indonesia", 2026, "Oktober 2026", "Kompas Gramedia"))
    perpus.tambah_item(Magazine("M002", "Majalah Tempo", 2026, "Edisi 45", "Tempo Media"))
    perpus.tambah_item(DVD("D001", "Laskar Pelangi The Movie", 2008, "Riri Riza", 125))
    perpus.tambah_item(Book("B001", "Duplikat ID", 2020, "Anon", "000", 10))  # ditolak

    garis("2. MENAMPILKAN KATALOG")
    perpus.tampilkan_katalog()

    garis("3. MENCARI ITEM BERDASARKAN JUDUL ATAU ID")
    for kunci in ["laskar", "M002", "python", "tidak-ada"]:
        hasil = perpus.cari(kunci)
        print(f"Cari '{kunci}': {len(hasil)} hasil")
        for item in hasil:
            print("   ->", item)
    print("cari_berdasarkan_id('b002'):", perpus.cari_berdasarkan_id("b002"))

    garis("4. PEMINJAMAN & STATUS KETERSEDIAAN")
    perpus.daftar_anggota(Member("A01", "Arrayan"))
    perpus.daftar_anggota(Member("A02", "Nabila"))
    perpus.pinjamkan("B001", "A01")
    perpus.pinjamkan("M001", "A01")
    perpus.pinjamkan("D001", "A02")
    perpus.pinjamkan("B001", "A02")  # gagal, sedang dipinjam
    b001 = perpus.cari_berdasarkan_id("B001")
    print(f"Status B001 -> is_dipinjam = {b001.is_dipinjam}, peminjam = {b001.peminjam}")
    perpus.tampilkan_katalog(hanya_tersedia=True)

    garis("5. PENGEMBALIAN & DENDA (POLYMORPHISM hitung_denda)")
    perpus.kembalikan("B001", "A01", lama_pinjam_hari=17)  # Buku: 3 hari x 1000
    perpus.kembalikan("M001", "A01", lama_pinjam_hari=10)  # Majalah: 3 hari x 500
    perpus.kembalikan("D001", "A02", lama_pinjam_hari=40)  # DVD: dibatasi maks 50.000
    print("Status B001 setelah kembali -> is_dipinjam =", b001.is_dipinjam)

    print("\nDenda 5 hari per jenis item (satu pemanggilan, perilaku berbeda):")
    for item in [perpus.cari_berdasarkan_id(i) for i in ("B002", "M002", "D001")]:
        print(f"   {item.kategori:<8}: Rp {item.hitung_denda(5):,}")

    garis("6. BUKTI ENCAPSULATION & ABSTRACT CLASS")
    try:
        LibraryItem("X", "Abstrak", 2000)
    except TypeError as err:
        print("Instansiasi LibraryItem ditolak:", err)
    try:
        b001.is_dipinjam = True
    except AttributeError:
        print("is_dipinjam read-only: tidak bisa diubah langsung (AttributeError)")
    try:
        b001.judul = "   "
    except ValueError as err:
        print("Setter judul menolak nilai kosong:", err)
    try:
        print(perpus.__koleksi)
    except AttributeError:
        print("perpus.__koleksi private: tidak bisa diakses dari luar (AttributeError)")
    print(f"Jumlah item via property: {perpus.jumlah_item}, tersedia: {perpus.jumlah_tersedia}")


if __name__ == "__main__":
    main()
