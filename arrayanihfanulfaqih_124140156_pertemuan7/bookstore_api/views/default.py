from pyramid.view import view_config


@view_config(route_name='home', renderer='json')
def home(request):
    """Health check sederhana."""
    return {
        'status': 'ok',
        'service': 'BookstoreAPI',
        'endpoints': ['/api/v1/authors', '/api/v1/books'],
    }
