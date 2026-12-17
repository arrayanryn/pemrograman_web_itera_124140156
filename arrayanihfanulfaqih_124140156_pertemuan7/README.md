# Tugas Praktikum Pertemuan 7 — Basis Data: SQLAlchemy, Alembic & Pyramid

## 👤 Identitas Mahasiswa

| | |
| --- | --- |
| **Nama** | Arrayan Ihsanul Faqih |
| **NIM** | 124140156 |
| **Kelas** | Praktikum Pemrograman Web |

## 📝 Deskripsi: BookstoreAPI

REST API pengelolaan **penulis (Author)** dan **buku (Book)** dengan arsitektur
berlapis seperti studi kasus ProductsAPI pada modul:

| Lapisan | Lokasi | Isi |
| --- | --- | --- |
| Models | `bookstore_api/models/` | `BaseModel` abstrak (id, `created_at`, `updated_at`), `Author`, `Book` |
| Schemas | `bookstore_api/schemas/` | Validasi input & serialisasi output dengan **Marshmallow 3** |
| Services | `bookstore_api/services/` | `AuthorService`, `BookService`: aturan bisnis & query |
| Views | `bookstore_api/views/` | Endpoint HTTP (`author.py`, `book.py`), preflight `cors.py`, 404 JSON |
| Migration | `bookstore_api/alembic/versions/` | Migrasi Alembic tabel `authors` & `books` |
| Tests | `tests/` | pytest + WebTest (SQLite via `testing.ini`) |

### Relasi 2 model (one-to-many)

```
authors (1) ───< (N) books
  id  PK                 id         PK
  name (index)           title      (index)
  email UNIQUE           isbn       UNIQUE
  bio                    published_year, price, stock
  created_at/updated_at  is_active  (soft delete)
                         author_id  FK -> authors.id (ON DELETE CASCADE, index)
```

- `Book.author_id = ForeignKey('authors.id')` + `relationship('Author', back_populates='books')`
- `Author.books = relationship('Book', back_populates='author', cascade='all, delete-orphan')`
- Detail penulis menampilkan daftar bukunya (nested), dan setiap buku menampilkan penulisnya.

### Aturan bisnis (service layer)

- Email penulis unik (case-insensitive); ISBN buku unik.
- Buku hanya bisa dibuat/dipindah ke `author_id` yang ada.
- `DELETE /books/{id}` adalah **soft delete** (`is_active = False`), buku tidak muncul lagi di GET.
- Penulis yang masih memiliki buku aktif **tidak bisa dihapus** (409 Conflict).
- ISBN tidak bisa diubah lewat PUT (tidak ada di `BookUpdateSchema` → 400 "Unknown field").

### Validasi Marshmallow

| Field | Aturan |
| --- | --- |
| `Author.name` | wajib, 2–100 karakter |
| `Author.email` | wajib, format email valid |
| `Author.bio` | maks 1000 karakter, boleh `null` |
| `Book.title` | wajib, 1–200 karakter |
| `Book.isbn` | wajib, ISBN-10/13 (boleh tanda hubung) |
| `Book.price` | wajib, ≥ 0.01 |
| `Book.stock` | ≥ 0 (default 0) |
| `Book.published_year` | 1450 s.d. tahun depan |
| `Book.author_id` | wajib, ≥ 1, harus ada di tabel `authors` |

Field `id`, `created_at`, `updated_at`, `is_active`, `book_count` bersifat `dump_only`.

### Endpoint

| Method | Endpoint | Fungsi | Status |
| --- | --- | --- | --- |
| GET | `/api/v1/authors?search=` | Daftar penulis | 200 |
| POST | `/api/v1/authors` | Tambah penulis | 201 / 400 |
| GET | `/api/v1/authors/{id}` | Detail penulis + buku | 200 / 404 |
| PUT | `/api/v1/authors/{id}` | Update parsial penulis | 200 / 400 / 404 |
| DELETE | `/api/v1/authors/{id}` | Hapus penulis | 204 / 404 / 409 |
| GET | `/api/v1/authors/{id}/books` | Buku milik penulis | 200 / 404 |
| GET | `/api/v1/books?author_id=&search=` | Daftar buku aktif | 200 / 400 |
| POST | `/api/v1/books` | Tambah buku | 201 / 400 |
| GET | `/api/v1/books/{id}` | Detail buku + penulis | 200 / 404 |
| PUT | `/api/v1/books/{id}` | Update parsial buku | 200 / 400 / 404 |
| DELETE | `/api/v1/books/{id}` | Soft delete buku | 204 / 404 |
| OPTIONS | `/*` | Preflight CORS | 200 |

---

## ⚙️ Instalasi & Konfigurasi

```bash
python -m venv venv
# Windows PowerShell: venv\Scripts\Activate.ps1   |   macOS/Linux: source venv/bin/activate
pip install -e ".[testing]"          # atau: pip install -r requirements.txt && pip install -e .
```

### File `.env`

Salin `.env.example` menjadi `.env` (file `.env` tidak di-commit) lalu sesuaikan:

```ini
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=bookstore_api_db
```

`get_database_url()` di `bookstore_api/models/__init__.py` membaca nilai ini dan
menimpa `sqlalchemy.url` untuk `development.ini`/`production.ini`, sedangkan
`testing.ini` (pytest) tetap memakai SQLite.

### Database PostgreSQL

```bash
psql -U postgres -h localhost -c "CREATE DATABASE bookstore_api_db;"
# atau Docker:
docker run --name pg-bookstore -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=bookstore_api_db -p 5432:5432 -d postgres:16
```

### Migrasi Alembic & seeding

```bash
alembic -c development.ini upgrade head        # membuat tabel authors & books
python -m bookstore_api.scripts.initialize_db  # 3 penulis + 5 buku (idempoten)
alembic -c development.ini current             # cek revisi aktif
alembic -c development.ini downgrade -1        # rollback bila perlu
```

Migrasi dibuat dengan `alembic -c development.ini revision --autogenerate -m "create authors and books tables"`.

### Menjalankan server

```bash
pserve development.ini --reload       # http://localhost:6543
```

### Menjalankan pengujian

```bash
pytest -v          # 12 test: model/relasi + endpoint authors & books
bash test_api.sh   # uji end-to-end dengan cURL ke server yang sedang berjalan
```

> Bonus frontend React pada modul bersifat opsional dan tidak dikerjakan di tugas ini;
> API sudah mengaktifkan CORS sehingga siap dipakai frontend di port lain.

---

## 📸 Bukti Pengujian

Migrasi, seeding, `alembic check`, dan isi tabel (JOIN books–authors):

![Migrasi dan seeding](docs/screenshot-migrasi-seeding.png)

pytest:

![pytest](docs/screenshot-pytest.png)

cURL endpoint Authors:

![cURL authors](docs/screenshot-curl-authors.png)

cURL endpoint Books:

![cURL books](docs/screenshot-curl-books.png)

Output mentah: [`docs/output-curl-authors.txt`](docs/output-curl-authors.txt),
[`docs/output-curl-books.txt`](docs/output-curl-books.txt),
[`docs/output-migrasi-seeding.txt`](docs/output-migrasi-seeding.txt),
[`docs/output-pytest.txt`](docs/output-pytest.txt).
