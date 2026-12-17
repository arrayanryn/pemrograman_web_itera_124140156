"""
library_item.py
================
Berisi abstract class ``LibraryItem`` sebagai kontrak dasar seluruh item
perpustakaan, beserta subclass konkrit ``Book``, ``Magazine`` dan ``DVD``.

Konsep OOP yang diterapkan:
- Abstraction  : ``LibraryItem(ABC)`` dengan ``@abstractmethod``.
- Inheritance  : ``Book``, ``Magazine``, ``DVD`` mewarisi ``LibraryItem``.
- Encapsulation: atribut protected (``_judul``) dan private (``__dipinjam``),
                 diakses lewat ``@property`` (getter/setter).
- Polymorphism : ``get_detail()``, ``hitung_denda()`` dan ``kategori``
                 di-override dengan perilaku berbeda di tiap subclass.
"""
from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class untuk semua item perpustakaan.

    Tidak dapat diinstansiasi langsung; subclass wajib mengimplementasikan
    ``kategori``, ``get_detail()``, ``hitung_denda()`` dan ``durasi_pinjam_maks()``.
    """

    def __init__(self, item_id: str, judul: str, tahun_terbit: int):
        # Protected: boleh dipakai subclass, tidak untuk diakses dari luar
        self._item_id = item_id.strip().upper()
        self._judul = ""
        self.judul = judul  # lewat setter agar tervalidasi
        self._tahun_terbit = tahun_terbit
        # Private (name mangling): status peminjaman hanya boleh diubah
        # melalui method pinjam() / kembalikan()
        self.__dipinjam = False
        self.__peminjam = None

    # ------------------------------------------------------------------
    # Properties (getter / setter)
    # ------------------------------------------------------------------
    @property
    def item_id(self) -> str:
        """ID unik item (read-only)."""
        return self._item_id

    @property
    def judul(self) -> str:
        """Judul item."""
        return self._judul

    @judul.setter
    def judul(self, nilai: str):
        """Validasi: judul tidak boleh kosong."""
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Judul item tidak boleh kosong!")
        self._judul = nilai.strip()

    @property
    def tahun_terbit(self) -> int:
        return self._tahun_terbit

    @property
    def is_dipinjam(self) -> bool:
        """True jika item sedang dipinjam (read-only)."""
        return self.__dipinjam

    @property
    def peminjam(self):
        """Nama anggota yang sedang meminjam item, atau None."""
        return self.__peminjam

    # ------------------------------------------------------------------
    # Abstract members (wajib di-override subclass)
    # ------------------------------------------------------------------
    @property
    @abstractmethod
    def kategori(self) -> str:
        """Nama kategori item, mis. 'Buku' atau 'Majalah'."""

    @abstractmethod
    def get_detail(self) -> str:
        """Mengembalikan detail spesifik item dalam bentuk teks."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda keterlambatan (rupiah) sesuai jenis item."""

    @abstractmethod
    def durasi_pinjam_maks(self) -> int:
        """Lama maksimal peminjaman (hari) sesuai jenis item."""

    # ------------------------------------------------------------------
    # Concrete methods (dipakai bersama oleh semua subclass)
    # ------------------------------------------------------------------
    def pinjam(self, nama_peminjam: str) -> bool:
        """Menandai item sebagai dipinjam. Gagal jika sudah dipinjam."""
        if self.__dipinjam:
            return False
        self.__dipinjam = True
        self.__peminjam = nama_peminjam
        return True

    def kembalikan(self) -> bool:
        """Menandai item sudah dikembalikan. Gagal jika tidak sedang dipinjam."""
        if not self.__dipinjam:
            return False
        self.__dipinjam = False
        self.__peminjam = None
        return True

    def cocok_dengan(self, kata_kunci: str) -> bool:
        """True jika kata kunci sama dengan ID atau termuat dalam judul."""
        kunci = kata_kunci.strip().lower()
        return kunci == self._item_id.lower() or kunci in self._judul.lower()

    def __str__(self) -> str:
        status = f"Dipinjam oleh {self.__peminjam}" if self.__dipinjam else "Tersedia"
        return (f"[{self._item_id}] {self.kategori:<8} | {self._judul} ({self._tahun_terbit})"
                f" | {status}")

    def __repr__(self) -> str:
        return f"{type(self).__name__}(item_id='{self._item_id}', judul='{self._judul}')"


class Book(LibraryItem):
    """Buku: denda Rp1.000/hari, maksimal pinjam 14 hari."""

    DENDA_PER_HARI = 1000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 penulis: str, isbn: str, jumlah_halaman: int):
        super().__init__(item_id, judul, tahun_terbit)
        self.penulis = penulis
        self.__isbn = isbn  # private: ISBN tidak boleh diubah setelah dibuat
        self.jumlah_halaman = jumlah_halaman

    @property
    def isbn(self) -> str:
        return self.__isbn

    @property
    def kategori(self) -> str:
        return "Buku"

    def get_detail(self) -> str:
        return (f"{self}\n      Penulis: {self.penulis} | ISBN: {self.__isbn}"
                f" | {self.jumlah_halaman} halaman")

    def hitung_denda(self, hari_terlambat: int) -> int:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI

    def durasi_pinjam_maks(self) -> int:
        return 14


class Magazine(LibraryItem):
    """Majalah: denda Rp500/hari, maksimal pinjam 7 hari."""

    DENDA_PER_HARI = 500

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 edisi: str, penerbit: str):
        super().__init__(item_id, judul, tahun_terbit)
        self.edisi = edisi
        self.penerbit = penerbit

    @property
    def kategori(self) -> str:
        return "Majalah"

    def get_detail(self) -> str:
        return f"{self}\n      Edisi: {self.edisi} | Penerbit: {self.penerbit}"

    def hitung_denda(self, hari_terlambat: int) -> int:
        return max(0, hari_terlambat) * self.DENDA_PER_HARI

    def durasi_pinjam_maks(self) -> int:
        return 7


class DVD(LibraryItem):
    """DVD: denda Rp2.000/hari dengan denda maksimal Rp50.000, pinjam 3 hari."""

    DENDA_PER_HARI = 2000
    DENDA_MAKS = 50000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 sutradara: str, durasi_menit: int):
        super().__init__(item_id, judul, tahun_terbit)
        self.sutradara = sutradara
        self.durasi_menit = durasi_menit

    @property
    def kategori(self) -> str:
        return "DVD"

    def get_detail(self) -> str:
        return f"{self}\n      Sutradara: {self.sutradara} | Durasi: {self.durasi_menit} menit"

    def hitung_denda(self, hari_terlambat: int) -> int:
        return min(self.DENDA_MAKS, max(0, hari_terlambat) * self.DENDA_PER_HARI)

    def durasi_pinjam_maks(self) -> int:
        return 3
