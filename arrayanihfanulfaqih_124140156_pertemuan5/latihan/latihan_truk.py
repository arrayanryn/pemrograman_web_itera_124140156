# ==============================================================================
# Berkas: latihan_truk.py
# Latihan Mandiri (Inheritance): Armada Truk Ekspedisi Kargo
# ==============================================================================
import importlib

# Nama modul diawali angka, sehingga diimpor dengan importlib
Kendaraan = importlib.import_module("03_inheritance").Kendaraan


class Truk(Kendaraan):
    """Truk kargo: mewarisi Kendaraan dan menambah logika muatan."""

    def __init__(self, merek: str, model: str, tahun: int, kapasitas_maksimal_ton: float):
        super().__init__(merek, model, tahun)
        self.kapasitas_maksimal_ton = kapasitas_maksimal_ton
        self.muatan_saat_ini = 0.0

    def muat_barang(self, berat_ton: float) -> bool:
        """Menambah muatan jika tidak melampaui kapasitas maksimal."""
        if berat_ton <= 0:
            print("Berat muatan harus lebih dari 0 ton!")
            return False
        if self.muatan_saat_ini + berat_ton > self.kapasitas_maksimal_ton:
            sisa = self.kapasitas_maksimal_ton - self.muatan_saat_ini
            print(f"Gagal memuat {berat_ton} ton: melebihi kapasitas (sisa ruang {sisa} ton)")
            return False
        self.muatan_saat_ini += berat_ton
        print(f"Berhasil memuat {berat_ton} ton. Muatan sekarang {self.muatan_saat_ini} ton")
        return True

    # Method overriding
    def deskripsi(self) -> str:
        return (f"{super().deskripsi()} [Truk Kargo, Muatan: "
                f"{self.muatan_saat_ini}/{self.kapasitas_maksimal_ton} ton]")

    def klakson(self) -> str:
        return "Toooot! Toooot! (Klakson Truk)"


if __name__ == "__main__":
    truk = Truk("Hino", "Ranger", 2021, kapasitas_maksimal_ton=10)
    truk.muat_barang(6)
    truk.muat_barang(5)   # gagal, melebihi kapasitas
    truk.muat_barang(3.5)
    print(truk.deskripsi())
    print(truk.klakson())
