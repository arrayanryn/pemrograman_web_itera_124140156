from pyramid.view import notfound_view_config


@notfound_view_config(renderer='json')
def notfound_view(context, request):
    """Respon JSON 404.

    Jika 404 berasal dari view (raise HTTPNotFound(json=...)), pesan JSON
    aslinya dipertahankan; selain itu (URL tidak terdaftar) dibuat pesan umum.
    """
    if getattr(context, 'content_type', None) == 'application/json' and context.body:
        return context
    request.response.status = 404
    return {'errors': {'path': [f'{request.method} {request.path} not found']}}
