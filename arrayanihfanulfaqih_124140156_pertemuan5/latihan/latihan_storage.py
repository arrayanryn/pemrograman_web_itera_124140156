# ==============================================================================
# Berkas: latihan_storage.py
# Latihan Mandiri (Abstract Class): Interface File Storage Service
# ==============================================================================
from abc import ABC, abstractmethod


class FileStorage(ABC):
    """Kontrak layanan penyimpanan berkas."""

    @abstractmethod
    def upload_file(self, nama_file: str, data_bytes: bytes) -> str:
        pass

    @abstractmethod
    def download_file(self, nama_file: str) -> bytes:
        pass


class LocalDiskStorage(FileStorage):
    """Simulasi penyimpanan di folder lokal (memakai dict sebagai 'disk')."""

    def __init__(self, folder: str = "./uploads"):
        self.folder = folder
        self._disk = {}

    def upload_file(self, nama_file: str, data_bytes: bytes) -> str:
        path = f"{self.folder}/{nama_file}"
        self._disk[path] = data_bytes
        print(f"[LocalDisk] Disimpan {len(data_bytes)} byte ke {path}")
        return path

    def download_file(self, nama_file: str) -> bytes:
        return self._disk.get(f"{self.folder}/{nama_file}", b"")


class CloudStorage(FileStorage):
    """Simulasi penyimpanan ke server cloud (bucket)."""

    def __init__(self, bucket: str):
        self.bucket = bucket
        self._objects = {}

    def upload_file(self, nama_file: str, data_bytes: bytes) -> str:
        url = f"https://storage.cloud.example/{self.bucket}/{nama_file}"
        self._objects[nama_file] = data_bytes
        print(f"[Cloud] Upload {len(data_bytes)} byte -> {url}")
        return url

    def download_file(self, nama_file: str) -> bytes:
        return self._objects.get(nama_file, b"")


if __name__ == "__main__":
    for storage in (LocalDiskStorage(), CloudStorage("paw-itera")):
        storage.upload_file("laporan.txt", b"Laporan praktikum PAW")
        print("  Isi diunduh:", storage.download_file("laporan.txt").decode())
    try:
        FileStorage()
    except TypeError as err:
        print("Abstract class tidak bisa diinstansiasi:", err)
