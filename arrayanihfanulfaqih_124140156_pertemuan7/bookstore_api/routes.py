def includeme(config):
    """Configure routes."""
    config.add_static_view('static', 'static', cache_max_age=3600)
    config.add_route('home', '/')

    # Authors
    config.add_route('api_v1.authors', '/api/v1/authors')
    config.add_route('api_v1.author', r'/api/v1/authors/{id:\d+}')
    config.add_route('api_v1.author_books', r'/api/v1/authors/{id:\d+}/books')

    # Books
    config.add_route('api_v1.books', '/api/v1/books')
    config.add_route('api_v1.book', r'/api/v1/books/{id:\d+}')
