from pyramid.view import notfound_view_config


@notfound_view_config(renderer='json')
def notfound_view(request):
    """Respon JSON untuk URL / method yang tidak terdaftar (HTTP 404)."""
    request.response.status = 404
    return {'error': f'Resource {request.method} {request.path} tidak ditemukan'}
