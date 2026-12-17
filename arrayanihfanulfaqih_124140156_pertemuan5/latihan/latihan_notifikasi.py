# ==============================================================================
# Berkas: latihan_notifikasi.py
# Latihan Mandiri (Polymorphism / Duck Typing): Dispatcher Multi-Saluran Notifikasi
# ==============================================================================


class NotifikasiEmail:
    def kirim(self, pesan: str, penerima: str):
        print(f"[EMAIL]    -> {penerima}@student.itera.ac.id : {pesan}")


class NotifikasiSMS:
    def kirim(self, pesan: str, penerima: str):
        print(f"[SMS]      -> {penerima} : {pesan[:50]}")


class NotifikasiWhatsApp:
    def kirim(self, pesan: str, penerima: str):
        print(f"[WHATSAPP] -> {penerima} : *PENTING* {pesan}")


def broadcast_pengumuman(daftar_channel: list, pesan: str, penerima: str = "mahasiswa"):
    """Mengirim pesan yang sama ke seluruh kanal tanpa if-elif (polimorfisme)."""
    for channel in daftar_channel:
        channel.kirim(pesan, penerima)


if __name__ == "__main__":
    kanal = [NotifikasiEmail(), NotifikasiSMS(), NotifikasiWhatsApp()]
    broadcast_pengumuman(kanal, "Kuliah hari ini dipindah ke daring karena cuaca ekstrem.")
