# ==============================================================================
# Berkas: latihan_buku.py
# Latihan Mandiri (Class & Object): Class Buku dengan diskon & dunder __len__
# ==============================================================================


class Buku:
    """Representasi sebuah buku beserta harga dan jumlah halamannya."""

    def __init__(self, judul: str, penulis: str, harga_asli: float, jumlah_halaman: int):
        self.judul = judul
        self.penulis = penulis
        self.harga_asli = harga_asli
        self.jumlah_halaman = jumlah_halaman

    def hitung_harga_diskon(self, persen: float) -> float:
        """Mengembalikan harga setelah potongan `persen` (0-100)."""
        if not 0 <= persen <= 100:
            raise ValueError("Persentase diskon harus di antara 0 dan 100")
        return self.harga_asli * (1 - persen / 100)

    def __str__(self) -> str:
        return (
            "+------------------ KARTU BUKU ------------------+\n"
            f"| Judul   : {self.judul}\n"
            f"| Penulis : {self.penulis}\n"
            f"| Harga   : Rp {self.harga_asli:,.0f}\n"
            f"| Halaman : {self.jumlah_halaman}\n"
            "+------------------------------------------------+"
        )

    def __len__(self) -> int:
        """len(buku) mengembalikan jumlah halaman."""
        return self.jumlah_halaman


if __name__ == "__main__":
    buku = Buku("Laskar Pelangi", "Andrea Hirata", 95000, 529)
    print(buku)
    print(f"Harga setelah diskon 20%: Rp {buku.hitung_harga_diskon(20):,.0f}")
    print(f"len(buku) = {len(buku)} halaman")
