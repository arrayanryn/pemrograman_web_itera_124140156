# Tugas Praktikum Pertemuan 5 — Python OOP

## 👤 Identitas Mahasiswa

| | |
| --- | --- |
| **Nama** | Arrayan Ihsanul Faqih |
| **NIM** | 124140156 |
| **Kelas** | Praktikum Pemrograman Web |

Repositori ini berisi seluruh latihan hands-on materi Pertemuan 5 (Python OOP)
dan tugas **Sistem Manajemen Perpustakaan Sederhana**.

## 📂 Struktur Folder

```
arrayanihfanulfaqih_124140156_pertemuan5/
├── latihan/
│   ├── 01_everything_is_object.py   # Hands-on 1: semua di Python adalah objek
│   ├── 01_procedural_vs_oop.py      # Hands-on 2: prosedural vs OOP (+ pemodelan toko)
│   ├── 02_class_object.py           # Hands-on 3: class/instance attribute, dunder
│   ├── 03_inheritance.py            # Hands-on 4: super(), overriding, MRO
│   ├── 04_encapsulation.py          # Hands-on 5: public/protected/private, @property
│   ├── 05_polymorphism.py           # Hands-on 6: polymorphism, duck typing, overloading
│   ├── 06_abstract_class.py         # Hands-on 7: ABC & interface
│   ├── latihan_buku.py              # Latihan mandiri: Buku + __len__
│   ├── latihan_truk.py              # Latihan mandiri: Truk(Kendaraan)
│   ├── latihan_karyawan.py          # Latihan mandiri: gaji pokok >= UMR via setter
│   ├── latihan_notifikasi.py        # Latihan mandiri: broadcast multi-kanal
│   └── latihan_storage.py           # Latihan mandiri: FileStorage(ABC)
├── tugas_perpustakaan/
│   ├── library_item.py              # LibraryItem(ABC), Book, Magazine, DVD
│   ├── member.py                    # Member (anggota perpustakaan)
│   ├── library.py                   # Library (koleksi private __koleksi)
│   └── main.py                      # Skrip demo seluruh fitur
├── docs/                            # Output terminal (.txt) & screenshot (.png)
├── README.md
└── .gitignore
```

---

## 📚 Tugas: Sistem Manajemen Perpustakaan

### Alur program
1. `main.py` membuat objek `Library("Perpustakaan ITERA")`.
2. Beberapa `Book`, `Magazine`, dan `DVD` ditambahkan lewat `tambah_item()`
   (ID duplikat ditolak, hanya turunan `LibraryItem` yang diterima).
3. Katalog ditampilkan lewat `tampilkan_katalog()` — bisa seluruh item atau
   hanya yang tersedia (`hanya_tersedia=True`).
4. Pencarian lewat `cari(kata_kunci)` (cocok ID **atau** sebagian judul),
   `cari_berdasarkan_id()` dan `cari_berdasarkan_judul()`.
5. Anggota (`Member`) meminjam item → status `is_dipinjam` berubah dan item
   hilang dari daftar "tersedia". Item yang sedang dipinjam tidak bisa dipinjam lagi.
6. Pengembalian menghitung keterlambatan dan denda sesuai jenis item.
7. Bagian akhir membuktikan enkapsulasi dan abstract class (instansiasi
   `LibraryItem` ditolak, properti read-only, setter tervalidasi, atribut private).

### Penerapan pilar OOP

| Pilar | Penerapan |
| --- | --- |
| **Class & Object** | `LibraryItem`, `Book`, `Magazine`, `DVD`, `Member`, `Library`; objek dibuat di `main.py`. Dunder `__str__`/`__repr__` untuk tampilan. |
| **Abstraction** | `LibraryItem(ABC)` dengan abstract property `kategori` dan abstract method `get_detail()`, `hitung_denda()`, `durasi_pinjam_maks()`. Tidak bisa diinstansiasi langsung. |
| **Inheritance** | `Book`, `Magazine`, `DVD` mewarisi `LibraryItem` dan memanggil `super().__init__()`; method `pinjam()`, `kembalikan()`, `cocok_dengan()` diwarisi tanpa ditulis ulang. |
| **Encapsulation** | Protected: `_item_id`, `_judul`, `_member_id`. Private: `__dipinjam`, `__peminjam`, `__isbn`, `__koleksi`, `__anggota`, `__pinjaman`, `__total_denda`. Akses lewat `@property` (`is_dipinjam`, `item_id`, `isbn`, `jumlah_item`, …) dan setter tervalidasi `@judul.setter`. |
| **Polymorphism** | `get_detail()`, `hitung_denda()`, `durasi_pinjam_maks()` dipanggil seragam oleh `Library` tanpa `if-elif` jenis item: Buku Rp1.000/hari (14 hari), Majalah Rp500/hari (7 hari), DVD Rp2.000/hari maks Rp50.000 (3 hari). |

### ▶️ Cara menjalankan

```bash
cd arrayanihfanulfaqih_124140156_pertemuan5/tugas_perpustakaan
python main.py
```

Latihan dijalankan dari folder `latihan/`, misalnya `python 03_inheritance.py`.
Tidak ada dependensi eksternal (Python 3.10+).

### 📸 Screenshot output

Fitur penambahan, katalog, pencarian, peminjaman, pengembalian & bukti enkapsulasi:

![Screenshot tugas perpustakaan](docs/screenshot-tugas-perpustakaan.png)

Latihan hands-on 1–7:

![Screenshot latihan](docs/screenshot-latihan.png)

Latihan mandiri:

![Screenshot latihan mandiri](docs/screenshot-latihan-mandiri.png)

Output mentah juga tersedia di [`docs/output-tugas-perpustakaan.txt`](docs/output-tugas-perpustakaan.txt),
[`docs/output-latihan.txt`](docs/output-latihan.txt) dan
[`docs/output-latihan-mandiri.txt`](docs/output-latihan-mandiri.txt).
