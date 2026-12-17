"""
member.py
=========
Class ``Member`` merepresentasikan anggota perpustakaan.

Encapsulation: daftar pinjaman dan total denda disimpan sebagai atribut
private dan hanya bisa diubah lewat method (bukan diakses langsung).
"""


class Member:
    """Anggota perpustakaan dengan batas jumlah pinjaman."""

    MAKS_PINJAMAN = 3

    def __init__(self, member_id: str, nama: str):
        self._member_id = member_id.strip().upper()  # protected
        self.nama = nama                              # public
        self.__pinjaman = []                          # private: list item_id
        self.__total_denda = 0                        # private

    @property
    def member_id(self) -> str:
        return self._member_id

    @property
    def pinjaman(self) -> tuple:
        """Salinan read-only daftar ID item yang sedang dipinjam."""
        return tuple(self.__pinjaman)

    @property
    def total_denda(self) -> int:
        return self.__total_denda

    def bisa_meminjam(self) -> bool:
        """True jika belum mencapai batas pinjaman dan tidak punya denda."""
        return len(self.__pinjaman) < self.MAKS_PINJAMAN and self.__total_denda == 0

    def catat_pinjam(self, item_id: str):
        """Dipanggil oleh Library saat peminjaman berhasil."""
        self.__pinjaman.append(item_id)

    def catat_kembali(self, item_id: str, denda: int = 0):
        """Dipanggil oleh Library saat pengembalian; menambah denda jika ada."""
        if item_id in self.__pinjaman:
            self.__pinjaman.remove(item_id)
        self.__total_denda += denda

    def bayar_denda(self, nominal: int) -> int:
        """Membayar denda, mengembalikan sisa denda."""
        if nominal <= 0:
            raise ValueError("Nominal pembayaran harus lebih dari 0")
        self.__total_denda = max(0, self.__total_denda - nominal)
        return self.__total_denda

    def __str__(self) -> str:
        return (f"[{self._member_id}] {self.nama} | Pinjaman: {len(self.__pinjaman)}"
                f"/{self.MAKS_PINJAMAN} | Denda: Rp {self.__total_denda:,}")
