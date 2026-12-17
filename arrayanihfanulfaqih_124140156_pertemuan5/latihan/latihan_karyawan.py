# ==============================================================================
# Berkas: latihan_karyawan.py
# Latihan Mandiri (Encapsulation): Penggajian Karyawan dengan @property
# ==============================================================================


class Karyawan:
    """Karyawan dengan gaji pokok private yang dijaga minimal UMR."""

    UMR = 3_200_000

    def __init__(self, nama: str, jabatan: str, gaji_pokok: float):
        self.nama = nama          # public
        self.jabatan = jabatan    # public
        self.__gaji_pokok = 0.0   # private (name mangling)
        self.gaji_pokok = gaji_pokok  # lewat setter agar tervalidasi

    @property
    def gaji_pokok(self) -> float:
        return self.__gaji_pokok

    @gaji_pokok.setter
    def gaji_pokok(self, nilai: float):
        if nilai < Karyawan.UMR:
            raise ValueError(f"Gaji pokok tidak boleh di bawah UMR (Rp {Karyawan.UMR:,})")
        self.__gaji_pokok = float(nilai)

    def hitung_gaji_bersih(self, pajak_persen: float) -> float:
        """Gaji pokok dikurangi pajak dalam persen."""
        return self.__gaji_pokok * (1 - pajak_persen / 100)


if __name__ == "__main__":
    k = Karyawan("Dewi Lestari", "Backend Developer", 8_500_000)
    print(f"{k.nama} ({k.jabatan}) gaji pokok: Rp {k.gaji_pokok:,.0f}")
    print(f"Gaji bersih (pajak 5%): Rp {k.hitung_gaji_bersih(5):,.0f}")
    try:
        k.gaji_pokok = 2_000_000
    except ValueError as err:
        print("Validasi setter:", err)
    try:
        print(k.__gaji_pokok)
    except AttributeError:
        print("Akses langsung k.__gaji_pokok ditolak (AttributeError)")
