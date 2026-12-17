def includeme(config):
    """Mendaftarkan seluruh rute routing aplikasi ke konfigurasi Pyramid"""
    config.add_static_view('static', 'static', cache_max_age=3600)

    # Route default web home
    config.add_route('home', '/')

    # RESTful API Mahasiswa Routes
    # Parameter request_method krusial untuk membedakan HTTP Method pada URL path yang sama
    # Pola {id:\d+} memastikan ID berupa angka (selain itu otomatis 404)
    config.add_route('mahasiswa_list', '/api/mahasiswa', request_method='GET')
    config.add_route('mahasiswa_detail', r'/api/mahasiswa/{id:\d+}', request_method='GET')
    config.add_route('mahasiswa_add', '/api/mahasiswa', request_method='POST')
    config.add_route('mahasiswa_update', r'/api/mahasiswa/{id:\d+}', request_method='PUT')
    config.add_route('mahasiswa_delete', r'/api/mahasiswa/{id:\d+}', request_method='DELETE')

    # RESTful API Matakuliah Routes
    config.add_route('matakuliah_list', '/api/matakuliah', request_method='GET')
    config.add_route('matakuliah_detail', r'/api/matakuliah/{id:\d+}', request_method='GET')
    config.add_route('matakuliah_add', '/api/matakuliah', request_method='POST')
    config.add_route('matakuliah_update', r'/api/matakuliah/{id:\d+}', request_method='PUT')
    config.add_route('matakuliah_delete', r'/api/matakuliah/{id:\d+}', request_method='DELETE')
