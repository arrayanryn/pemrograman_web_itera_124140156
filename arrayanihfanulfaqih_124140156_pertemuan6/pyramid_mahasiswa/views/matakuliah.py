"""View CRUD RESTful API untuk data Matakuliah."""
from pyramid.view import view_config
from pyramid.httpexceptions import (
    HTTPNotFound,
    HTTPBadRequest,
)

from ..models import Matakuliah

REQUIRED_FIELDS = ('kode_mk', 'nama_mk', 'sks', 'semester')
INTEGER_FIELDS = ('sks', 'semester')


def _bad_request(pesan):
    return HTTPBadRequest(json_body={'error': pesan})


def _not_found(matakuliah_id):
    return HTTPNotFound(json_body={'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'})


def _parse_json(request):
    """Mengembalikan (data, error_response)."""
    try:
        data = request.json_body
    except ValueError:
        return None, _bad_request('Body request harus berupa JSON yang valid')
    if not isinstance(data, dict):
        return None, _bad_request('Body request harus berupa objek JSON')
    return data, None


def _to_positive_int(field, nilai):
    """Validasi sks/semester: harus bilangan bulat > 0. Mengembalikan (angka, error)."""
    if isinstance(nilai, bool):
        return None, _bad_request(f'Field {field} harus berupa bilangan bulat')
    if isinstance(nilai, str) and nilai.strip().lstrip('-').isdigit():
        nilai = int(nilai.strip())
    if not isinstance(nilai, int):
        return None, _bad_request(f'Field {field} harus berupa bilangan bulat')
    if nilai <= 0:
        return None, _bad_request(f'Field {field} harus lebih besar dari 0')
    return nilai, None


def _validate_text(field, nilai):
    if not isinstance(nilai, str) or not nilai.strip():
        return None, _bad_request(f'Field {field} wajib diisi!')
    return nilai.strip(), None


def _get_or_none(request):
    matakuliah_id = int(request.matchdict['id'])
    obj = request.dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()
    return matakuliah_id, obj


# 1. READ ALL: GET /api/matakuliah
@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """Menampilkan seluruh daftar mata kuliah (urut semester lalu kode)."""
    data = (request.dbsession.query(Matakuliah)
            .order_by(Matakuliah.semester.asc(), Matakuliah.kode_mk.asc())
            .all())
    return {'matakuliahs': [mk.to_dict() for mk in data]}


# 2. READ ONE: GET /api/matakuliah/{id}
@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """Menampilkan detail mata kuliah berdasarkan ID (404 jika tidak ada)."""
    matakuliah_id, mk = _get_or_none(request)
    if mk is None:
        return _not_found(matakuliah_id)
    return {'matakuliah': mk.to_dict()}


# 3. CREATE: POST /api/matakuliah
@view_config(route_name='matakuliah_add', request_method='POST', renderer='json')
def matakuliah_add(request):
    """Menambahkan mata kuliah baru. Semua field wajib; 400 jika tidak valid."""
    data, err = _parse_json(request)
    if err:
        return err

    for field in REQUIRED_FIELDS:
        if field not in data or data[field] in (None, ''):
            return _bad_request(f'Field {field} wajib diisi!')

    clean = {}
    for field in ('kode_mk', 'nama_mk'):
        clean[field], err = _validate_text(field, data[field])
        if err:
            return err
    for field in INTEGER_FIELDS:
        clean[field], err = _to_positive_int(field, data[field])
        if err:
            return err

    clean['kode_mk'] = clean['kode_mk'].upper()
    dbsession = request.dbsession
    if dbsession.query(Matakuliah).filter_by(kode_mk=clean['kode_mk']).first():
        return _bad_request(f"Kode MK {clean['kode_mk']} sudah terdaftar")

    mk = Matakuliah(**clean)
    dbsession.add(mk)
    dbsession.flush()  # agar id dari sequence PostgreSQL langsung terisi
    return {'success': True, 'matakuliah': mk.to_dict()}


# 4. UPDATE: PUT /api/matakuliah/{id}
@view_config(route_name='matakuliah_update', request_method='PUT', renderer='json')
def matakuliah_update(request):
    """Memperbarui sebagian/seluruh field mata kuliah yang ada."""
    matakuliah_id, mk = _get_or_none(request)
    if mk is None:
        return _not_found(matakuliah_id)

    data, err = _parse_json(request)
    if err:
        return err

    perubahan = {}
    for field in ('kode_mk', 'nama_mk'):
        if field in data:
            perubahan[field], err = _validate_text(field, data[field])
            if err:
                return err
    for field in INTEGER_FIELDS:
        if field in data:
            perubahan[field], err = _to_positive_int(field, data[field])
            if err:
                return err

    if not perubahan:
        return _bad_request('Tidak ada field yang diperbarui (kode_mk, nama_mk, sks, semester)')

    if 'kode_mk' in perubahan:
        perubahan['kode_mk'] = perubahan['kode_mk'].upper()
        if perubahan['kode_mk'] != mk.kode_mk and request.dbsession.query(
                Matakuliah).filter_by(kode_mk=perubahan['kode_mk']).first():
            return _bad_request(f"Kode MK {perubahan['kode_mk']} sudah terdaftar")

    for field, nilai in perubahan.items():
        setattr(mk, field, nilai)
    request.dbsession.flush()
    return {'success': True, 'matakuliah': mk.to_dict()}


# 5. DELETE: DELETE /api/matakuliah/{id}
@view_config(route_name='matakuliah_delete', request_method='DELETE', renderer='json')
def matakuliah_delete(request):
    """Menghapus mata kuliah berdasarkan ID."""
    matakuliah_id, mk = _get_or_none(request)
    if mk is None:
        return _not_found(matakuliah_id)
    request.dbsession.delete(mk)
    return {'success': True, 'message': f'Matakuliah dengan ID {matakuliah_id} berhasil dihapus'}
