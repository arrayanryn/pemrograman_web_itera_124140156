from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home(request):
    """Halaman root: info singkat daftar endpoint REST API yang tersedia."""
    return {
        'project': 'pyramid_mahasiswa',
        'status': 'ok',
        'endpoints': {
            'mahasiswa': '/api/mahasiswa',
            'matakuliah': '/api/matakuliah',
        },
    }
