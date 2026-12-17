from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.author import (
    AuthorCreateSchema,
    AuthorDetailSchema,
    AuthorSchema,
    AuthorUpdateSchema,
)
from ..schemas.book import BookSchema
from ..services import ServiceError
from ..services.author import AuthorService
from ..services.book import BookService
from .helpers import json_payload, load_or_400, not_found, service_error


def _get_author_or_404(request):
    author_id = int(request.matchdict['id'])
    author = AuthorService.get_author_by_id(request.dbsession, author_id)
    if author is None:
        raise not_found('author', author_id)
    return author


@view_config(route_name='api_v1.authors', request_method='GET', renderer='json')
def get_authors(request):
    """GET /api/v1/authors?search= : daftar penulis."""
    authors = AuthorService.get_all_authors(request.dbsession, request.params.get('search'))
    return AuthorSchema(many=True).dump(authors)


@view_config(route_name='api_v1.authors', request_method='POST', renderer='json')
def create_author(request):
    """POST /api/v1/authors : membuat penulis baru (201)."""
    data = load_or_400(AuthorCreateSchema(), json_payload(request))
    try:
        author = AuthorService.create_author(request.dbsession, data)
    except ServiceError as err:
        raise service_error(err)
    request.response.status = 201
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='GET', renderer='json')
def get_author(request):
    """GET /api/v1/authors/{id} : detail penulis + daftar bukunya."""
    return AuthorDetailSchema().dump(_get_author_or_404(request))


@view_config(route_name='api_v1.author', request_method='PUT', renderer='json')
def update_author(request):
    """PUT /api/v1/authors/{id} : update parsial penulis."""
    author = _get_author_or_404(request)
    data = load_or_400(AuthorUpdateSchema(), json_payload(request))
    try:
        author = AuthorService.update_author(request.dbsession, author, data)
    except ServiceError as err:
        raise service_error(err)
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='DELETE')
def delete_author(request):
    """DELETE /api/v1/authors/{id} : 204, atau 409 jika masih punya buku aktif."""
    author = _get_author_or_404(request)
    try:
        AuthorService.delete_author(request.dbsession, author)
    except ServiceError as err:
        raise service_error(err)
    return HTTPNoContent()


@view_config(route_name='api_v1.author_books', request_method='GET', renderer='json')
def get_author_books(request):
    """GET /api/v1/authors/{id}/books : buku aktif milik satu penulis."""
    author = _get_author_or_404(request)
    books = BookService.get_all_books(request.dbsession, author_id=author.id)
    return BookSchema(many=True).dump(books)
