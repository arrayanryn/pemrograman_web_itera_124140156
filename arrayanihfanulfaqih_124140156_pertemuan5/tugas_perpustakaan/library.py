"""
library.py
==========
Class ``Library`` menyimpan dan mengelola koleksi item perpustakaan serta
anggotanya. Koleksi disimpan di atribut private ``__koleksi`` sehingga
hanya bisa dimodifikasi melalui method publik yang sudah tervalidasi.
"""
from library_item import LibraryItem
from member import Member


class Library:
    """Pengelola koleksi item dan anggota perpustakaan."""

    def __init__(self, nama: str):
        self.nama = nama
        self.__koleksi = {}   # private: {item_id: LibraryItem}
        self.__anggota = {}   # private: {member_id: Member}

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------
    @property
    def jumlah_item(self) -> int:
        return len(self.__koleksi)

    @property
    def jumlah_tersedia(self) -> int:
        return sum(1 for item in self.__koleksi.values() if not item.is_dipinjam)

    # ------------------------------------------------------------------
    # Manajemen koleksi
    # ------------------------------------------------------------------
    def tambah_item(self, item: LibraryItem) -> bool:
        """Menambahkan item ke koleksi. ID harus unik dan bertipe LibraryItem."""
        if not isinstance(item, LibraryItem):
            raise TypeError("Hanya objek turunan LibraryItem yang dapat ditambahkan")
        if item.item_id in self.__koleksi:
            print(f"  [GAGAL] ID {item.item_id} sudah terdaftar.")
            return False
        self.__koleksi[item.item_id] = item
        print(f"  [OK] {item.kategori} '{item.judul}' ditambahkan dengan ID {item.item_id}")
        return True

    def tampilkan_katalog(self, hanya_tersedia: bool = False):
        """Mencetak katalog. Jika hanya_tersedia=True, item dipinjam disembunyikan."""
        judul = "ITEM TERSEDIA" if hanya_tersedia else "KATALOG LENGKAP"
        print(f"\n=== {judul} - {self.nama} ===")
        items = [i for i in self.__koleksi.values()
                 if not (hanya_tersedia and i.is_dipinjam)]
        if not items:
            print("  (kosong)")
        for item in items:
            # Polymorphism: get_detail() berbeda untuk Book/Magazine/DVD
            print("  " + item.get_detail())
        print(f"Total: {len(items)} item ditampilkan "
              f"({self.jumlah_tersedia}/{self.jumlah_item} tersedia)")

    def cari_berdasarkan_id(self, item_id: str):
        """Mengembalikan item dengan ID persis, atau None."""
        return self.__koleksi.get(item_id.strip().upper())

    def cari_berdasarkan_judul(self, kata_kunci: str) -> list:
        """Mengembalikan list item yang judulnya memuat kata kunci (case-insensitive)."""
        kunci = kata_kunci.strip().lower()
        return [i for i in self.__koleksi.values() if kunci in i.judul.lower()]

    def cari(self, kata_kunci: str) -> list:
        """Pencarian gabungan: cocok dengan ID atau sebagian judul."""
        return [i for i in self.__koleksi.values() if i.cocok_dengan(kata_kunci)]

    # ------------------------------------------------------------------
    # Manajemen anggota & sirkulasi
    # ------------------------------------------------------------------
    def daftar_anggota(self, member: Member):
        self.__anggota[member.member_id] = member
        print(f"  [OK] Anggota {member.nama} terdaftar ({member.member_id})")

    def pinjamkan(self, item_id: str, member_id: str) -> bool:
        """Meminjamkan item ke anggota dengan validasi status & batas pinjam."""
        item = self.cari_berdasarkan_id(item_id)
        member = self.__anggota.get(member_id.strip().upper())
        if item is None or member is None:
            print("  [GAGAL] Item atau anggota tidak ditemukan.")
            return False
        if not member.bisa_meminjam():
            print(f"  [GAGAL] {member.nama} mencapai batas pinjaman / masih punya denda.")
            return False
        if not item.pinjam(member.nama):
            print(f"  [GAGAL] '{item.judul}' sedang dipinjam oleh {item.peminjam}.")
            return False
        member.catat_pinjam(item.item_id)
        print(f"  [OK] '{item.judul}' dipinjam {member.nama}, "
              f"maks {item.durasi_pinjam_maks()} hari.")
        return True

    def kembalikan(self, item_id: str, member_id: str, lama_pinjam_hari: int) -> int:
        """Memproses pengembalian dan menghitung denda secara polimorfik."""
        item = self.cari_berdasarkan_id(item_id)
        member = self.__anggota.get(member_id.strip().upper())
        if item is None or member is None or not item.kembalikan():
            print("  [GAGAL] Pengembalian tidak valid.")
            return 0
        terlambat = max(0, lama_pinjam_hari - item.durasi_pinjam_maks())
        denda = item.hitung_denda(terlambat)
        member.catat_kembali(item.item_id, denda)
        print(f"  [OK] '{item.judul}' dikembalikan setelah {lama_pinjam_hari} hari"
              f" (terlambat {terlambat} hari) -> denda Rp {denda:,}")
        return denda
