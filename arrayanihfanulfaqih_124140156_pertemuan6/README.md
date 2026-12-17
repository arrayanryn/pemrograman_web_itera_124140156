# Tugas Praktikum Pertemuan 6 — Pyramid Framework (RESTful API Mahasiswa & Matakuliah)

## 👤 Identitas Mahasiswa

| | |
| --- | --- |
| **Nama** | Arrayan Ihsanul Faqih |
| **NIM** | 124140156 |
| **Kelas** | Praktikum Pemrograman Web |

## 📝 Deskripsi Aplikasi

Aplikasi RESTful API berbasis **Pyramid + SQLAlchemy ORM + Alembic + PostgreSQL**
yang dikembangkan dari praktikum CRUD Mahasiswa, ditambah modul baru
**Manajemen Data Matakuliah**.

| Lapisan | Berkas |
| --- | --- |
| Model ORM | `pyramid_mahasiswa/models/mahasiswa.py`, `pyramid_mahasiswa/models/matakuliah.py` (+ `to_dict()`) |
| Registrasi model & session | `pyramid_mahasiswa/models/__init__.py` |
| Migrasi Alembic | `pyramid_mahasiswa/alembic/versions/20261218_create_mahasiswa_table.py`, `20261218_create_matakuliah_table.py` |
| Seeding | `pyramid_mahasiswa/scripts/initialize_db.py` (2 mahasiswa + 4 mata kuliah, idempoten) |
| Views (controller) | `pyramid_mahasiswa/views/mahasiswa.py`, `pyramid_mahasiswa/views/matakuliah.py` |
| Routes (URL Dispatch) | `pyramid_mahasiswa/routes.py` (dengan predikat `request_method`) |
| Pengujian | `test_api.sh` (cURL), `tests/test_api.py` (pytest + WebTest) |

### Model `Matakuliah` (tabel `matakuliah`)

| Kolom | Tipe | Keterangan |
| --- | --- | --- |
| `id` | Integer | Primary key, autoincrement |
| `kode_mk` | Text | Unique, not null (disimpan huruf besar, mis. `IF3140`) |
| `nama_mk` | Text | Not null |
| `sks` | Integer | Not null, **> 0** (validasi view + `CHECK` constraint DB) |
| `semester` | Integer | Not null, **> 0** (validasi view + `CHECK` constraint DB) |

### Endpoint

| Method | Endpoint | Fungsi | Status |
| --- | --- | --- | --- |
| GET | `/api/mahasiswa` | Daftar seluruh mahasiswa | 200 |
| GET | `/api/mahasiswa/{id}` | Detail mahasiswa | 200 / 404 |
| POST | `/api/mahasiswa` | Tambah mahasiswa (wajib `nim`, `nama`, `jurusan`) | 200 / 400 |
| PUT | `/api/mahasiswa/{id}` | Ubah mahasiswa | 200 / 400 / 404 |
| DELETE | `/api/mahasiswa/{id}` | Hapus mahasiswa | 200 / 404 |
| GET | `/api/matakuliah` | Daftar seluruh mata kuliah (urut semester) | 200 |
| GET | `/api/matakuliah/{id}` | Detail mata kuliah | 200 / 404 |
| POST | `/api/matakuliah` | Tambah mata kuliah (wajib `kode_mk`, `nama_mk`, `sks`, `semester`) | 200 / 400 |
| PUT | `/api/matakuliah/{id}` | Ubah sebagian field mata kuliah | 200 / 400 / 404 |
| DELETE | `/api/matakuliah/{id}` | Hapus mata kuliah | 200 / 404 |

Validasi yang mengembalikan **400 Bad Request**: field wajib kosong, `sks`/`semester`
bukan bilangan bulat atau ≤ 0, `kode_mk`/`nim` duplikat, body bukan JSON,
format `tanggal_lahir` bukan `YYYY-MM-DD`. ID yang tidak ada → **404 Not Found**.

---

## ⚙️ Instalasi & Menjalankan

### 1. Virtual environment & dependensi

```bash
python -m venv venv
# Windows PowerShell: venv\Scripts\Activate.ps1   |   macOS/Linux: source venv/bin/activate
pip install --upgrade pip setuptools
pip install -e ".[testing]"        # termasuk psycopg2-binary
```

### 2. Database PostgreSQL

```sql
-- psql -U postgres
CREATE DATABASE pyramid_mahasiswa;
CREATE USER pyramid_user WITH ENCRYPTED PASSWORD 'pyramid_pass';
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
\c pyramid_mahasiswa
GRANT ALL ON SCHEMA public TO pyramid_user;
```

Alternatif Docker:
`docker run --name paw-postgres -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d postgres:16`
lalu jalankan perintah SQL di atas lewat `docker exec -it paw-postgres psql -U postgres`.

Koneksi diatur di `development.ini`:

```ini
sqlalchemy.url = postgresql+psycopg2://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

> Dialek ditulis eksplisit `postgresql+psycopg2://` karena SQLAlchemy 2.1 memakai
> driver `psycopg` (v3) sebagai default untuk `postgresql://`.

### 3. Migrasi & seeding

```bash
alembic -c development.ini upgrade head            # membuat tabel mahasiswa & matakuliah
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

Migrasi dibuat dengan:
`alembic -c development.ini revision --autogenerate -m "create mahasiswa table"` dan
`alembic -c development.ini revision --autogenerate -m "create matakuliah table"`.

### 4. Menjalankan server

```bash
pserve development.ini --reload     # http://localhost:6543
```

### 5. Pengujian

```bash
bash test_api.sh          # menguji semua endpoint dengan cURL (Git Bash / Linux / macOS)
pytest -q                 # functional test memakai testing.ini (SQLite)
```

---

## 📸 Bukti Pengujian

Migrasi Alembic, seeding, dan isi tabel PostgreSQL:

![Migrasi dan seeding](docs/screenshot-migrasi-seeding.png)

cURL endpoint Mahasiswa (GET all, GET by id, POST, POST tanpa NIM → 400, PUT, DELETE, GET → 404):

![cURL mahasiswa](docs/screenshot-curl-mahasiswa.png)

cURL endpoint Matakuliah (GET all, GET by id, POST, validasi 400, duplikat, PUT, DELETE, 404):

![cURL matakuliah](docs/screenshot-curl-matakuliah.png)

pytest:

![pytest](docs/screenshot-pytest.png)

Output mentah: [`docs/output-curl-mahasiswa.txt`](docs/output-curl-mahasiswa.txt),
[`docs/output-curl-matakuliah.txt`](docs/output-curl-matakuliah.txt),
[`docs/output-migrasi-seeding.txt`](docs/output-migrasi-seeding.txt),
[`docs/output-pytest.txt`](docs/output-pytest.txt).
