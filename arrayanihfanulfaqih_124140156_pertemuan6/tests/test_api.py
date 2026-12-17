"""Functional test endpoint Mahasiswa & Matakuliah (memakai testing.ini / SQLite)."""
from pyramid_mahasiswa import models


def _seed_matakuliah(dbsession):
    mk = models.Matakuliah(kode_mk='IF3140', nama_mk='Basis Data', sks=3, semester=5)
    dbsession.add(mk)
    dbsession.flush()
    return mk


def test_home(testapp):
    res = testapp.get('/', status=200)
    assert res.json['status'] == 'ok'


def test_matakuliah_list(testapp, dbsession):
    _seed_matakuliah(dbsession)
    res = testapp.get('/api/matakuliah', status=200)
    assert [m['kode_mk'] for m in res.json['matakuliahs']] == ['IF3140']


def test_matakuliah_create_and_detail(testapp):
    res = testapp.post_json('/api/matakuliah', {
        'kode_mk': 'if3028', 'nama_mk': 'Pengembangan Aplikasi Web', 'sks': 3, 'semester': 5,
    }, status=200)
    created = res.json['matakuliah']
    assert created['kode_mk'] == 'IF3028'
    detail = testapp.get(f"/api/matakuliah/{created['id']}", status=200)
    assert detail.json['matakuliah']['nama_mk'] == 'Pengembangan Aplikasi Web'


def test_matakuliah_create_validation(testapp, dbsession):
    _seed_matakuliah(dbsession)
    res = testapp.post_json('/api/matakuliah', {'kode_mk': 'IF1', 'nama_mk': 'X', 'semester': 1}, status=400)
    assert res.json['error'] == 'Field sks wajib diisi!'
    res = testapp.post_json('/api/matakuliah', {'kode_mk': 'IF1', 'nama_mk': 'X', 'sks': 0, 'semester': 1}, status=400)
    assert 'lebih besar dari 0' in res.json['error']
    res = testapp.post_json('/api/matakuliah', {'kode_mk': 'IF1', 'nama_mk': 'X', 'sks': 'tiga', 'semester': 1}, status=400)
    assert 'bilangan bulat' in res.json['error']
    testapp.post_json('/api/matakuliah', {'kode_mk': 'IF3140', 'nama_mk': 'Dup', 'sks': 3, 'semester': 5}, status=400)


def test_matakuliah_update_and_delete(testapp, dbsession):
    mk = _seed_matakuliah(dbsession)
    res = testapp.put_json(f'/api/matakuliah/{mk.id}', {'sks': 4}, status=200)
    assert res.json['matakuliah']['sks'] == 4
    testapp.put_json(f'/api/matakuliah/{mk.id}', {'semester': -1}, status=400)
    testapp.delete(f'/api/matakuliah/{mk.id}', status=200)
    testapp.get(f'/api/matakuliah/{mk.id}', status=404)
    testapp.delete('/api/matakuliah/999', status=404)


def test_mahasiswa_crud(testapp):
    res = testapp.post_json('/api/mahasiswa', {
        'nim': '124140156', 'nama': 'Arrayan', 'jurusan': 'Teknik Informatika',
        'tanggal_lahir': '2005-01-01',
    }, status=200)
    mhs_id = res.json['mahasiswa']['id']
    testapp.post_json('/api/mahasiswa', {'nama': 'Tanpa NIM', 'jurusan': 'IF'}, status=400)
    res = testapp.put_json(f'/api/mahasiswa/{mhs_id}', {'alamat': 'Lampung'}, status=200)
    assert res.json['mahasiswa']['alamat'] == 'Lampung'
    testapp.delete(f'/api/mahasiswa/{mhs_id}', status=200)
    testapp.get(f'/api/mahasiswa/{mhs_id}', status=404)
