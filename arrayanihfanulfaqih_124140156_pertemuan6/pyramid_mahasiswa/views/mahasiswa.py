import datetime

from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
)

from ..models import Mahasiswa


def _parse_tanggal(nilai):
    """Konversi string ISO YYYY-MM-DD menjadi objek date (ValueError jika salah)."""
    return datetime.date.fromisoformat(nilai)


# 1. READ ALL: Menampilkan daftar seluruh mahasiswa
@view_config(route_name='mahasiswa_list', renderer='json')
def mahasiswa_list(request):
    """View untuk mengambil semua data mahasiswa"""
    dbsession = request.dbsession
    mahasiswas = dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()
    return {'mahasiswas': [m.to_dict() for m in mahasiswas]}


# 2. READ ONE: Menampilkan detail satu mahasiswa berdasarkan ID
@view_config(route_name='mahasiswa_detail', renderer='json')
def mahasiswa_detail(request):
    """View untuk melihat detail satu mahasiswa berdasarkan ID di URL"""
    dbsession = request.dbsession
    mahasiswa_id = int(request.matchdict['id'])
    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        return HTTPNotFound(json_body={'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'})
    return {'mahasiswa': mahasiswa.to_dict()}


# 3. CREATE: Menambahkan data mahasiswa baru
@view_config(route_name='mahasiswa_add', request_method='POST', renderer='json')
def mahasiswa_add(request):
    """View untuk menambahkan mahasiswa baru dari payload JSON"""
    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(json_body={'error': 'Body request harus berupa JSON yang valid'})
    if not isinstance(json_data, dict):
        return HTTPBadRequest(json_body={'error': 'Body request harus berupa objek JSON'})

    # Validasi field wajib
    required_fields = ['nim', 'nama', 'jurusan']
    for field in required_fields:
        if field not in json_data or not json_data[field]:
            return HTTPBadRequest(json_body={'error': f'Field {field} wajib diisi!'})

    # Validasi dan konversi format tanggal ISO YYYY-MM-DD
    tanggal_lahir = None
    if json_data.get('tanggal_lahir'):
        try:
            tanggal_lahir = _parse_tanggal(json_data['tanggal_lahir'])
        except (TypeError, ValueError):
            return HTTPBadRequest(json_body={'error': 'Format tanggal lahir tidak valid. Gunakan format YYYY-MM-DD'})

    dbsession = request.dbsession
    # Cegah IntegrityError: NIM bersifat unik
    if dbsession.query(Mahasiswa).filter_by(nim=json_data['nim']).first():
        return HTTPBadRequest(json_body={'error': f"NIM {json_data['nim']} sudah terdaftar"})

    mahasiswa = Mahasiswa(
        nim=json_data['nim'],
        nama=json_data['nama'],
        jurusan=json_data['jurusan'],
        tanggal_lahir=tanggal_lahir,
        alamat=json_data.get('alamat'),
    )
    dbsession.add(mahasiswa)
    # Flush session untuk mengeksekusi INSERT dan mendapatkan primary key id dari PostgreSQL
    dbsession.flush()
    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


# 4. UPDATE: Mengubah data mahasiswa yang sudah ada
@view_config(route_name='mahasiswa_update', request_method='PUT', renderer='json')
def mahasiswa_update(request):
    """View untuk mengupdate data mahasiswa berdasarkan ID"""
    dbsession = request.dbsession
    mahasiswa_id = int(request.matchdict['id'])
    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        return HTTPNotFound(json_body={'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'})

    try:
        json_data = request.json_body
    except ValueError:
        return HTTPBadRequest(json_body={'error': 'Body request harus berupa JSON yang valid'})
    if not isinstance(json_data, dict):
        return HTTPBadRequest(json_body={'error': 'Body request harus berupa objek JSON'})

    for field in ('nim', 'nama', 'jurusan'):
        if field in json_data and not json_data[field]:
            return HTTPBadRequest(json_body={'error': f'Field {field} tidak boleh kosong!'})

    if 'nim' in json_data and json_data['nim'] != mahasiswa.nim:
        if dbsession.query(Mahasiswa).filter_by(nim=json_data['nim']).first():
            return HTTPBadRequest(json_body={'error': f"NIM {json_data['nim']} sudah terdaftar"})

    if 'tanggal_lahir' in json_data:
        if json_data['tanggal_lahir']:
            try:
                mahasiswa.tanggal_lahir = _parse_tanggal(json_data['tanggal_lahir'])
            except (TypeError, ValueError):
                return HTTPBadRequest(json_body={'error': 'Format tanggal lahir tidak valid. Gunakan format YYYY-MM-DD'})
        else:
            mahasiswa.tanggal_lahir = None

    for field in ('nim', 'nama', 'jurusan', 'alamat'):
        if field in json_data:
            setattr(mahasiswa, field, json_data[field])

    dbsession.flush()
    return {'success': True, 'mahasiswa': mahasiswa.to_dict()}


# 5. DELETE: Menghapus data mahasiswa
@view_config(route_name='mahasiswa_delete', request_method='DELETE', renderer='json')
def mahasiswa_delete(request):
    """View untuk menghapus mahasiswa berdasarkan ID"""
    dbsession = request.dbsession
    mahasiswa_id = int(request.matchdict['id'])
    mahasiswa = dbsession.query(Mahasiswa).filter_by(id=mahasiswa_id).first()
    if mahasiswa is None:
        return HTTPNotFound(json_body={'error': f'Mahasiswa dengan ID {mahasiswa_id} tidak ditemukan'})
    dbsession.delete(mahasiswa)
    return {'success': True, 'message': f'Mahasiswa dengan ID {mahasiswa_id} berhasil dihapus'}
