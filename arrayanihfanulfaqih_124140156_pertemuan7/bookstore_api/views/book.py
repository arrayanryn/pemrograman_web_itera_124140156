from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.book import BookCreateSchema, BookSchema, BookUpdateSchema
from ..services import ServiceError
from ..services.book import BookService
from .helpers import int_query_param, json_payload, load_or_400, not_found, service_error


def _get_book_or_404(request):
    book_id = int(request.matchdict['id'])
    book = BookService.get_book_by_id(request.dbsession, book_id)
    if book is None:
        raise not_found('book', book_id)
    return book


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def get_books(request):
    """GET /api/v1/books?author_id=&search= : daftar buku aktif."""
    books = BookService.get_all_books(
        request.dbsession,
        author_id=int_query_param(request, 'author_id'),
        search=request.params.get('search'),
    )
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    """POST /api/v1/books : membuat buku baru (201)."""
    data = load_or_400(BookCreateSchema(), json_payload(request))
    try:
        book = BookService.create_book(request.dbsession, data)
    except ServiceError as err:
        raise service_error(err)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    """GET /api/v1/books/{id} : detail buku beserta penulisnya."""
    return BookSchema().dump(_get_book_or_404(request))


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    """PUT /api/v1/books/{id} : update parsial buku."""
    book = _get_book_or_404(request)
    data = load_or_400(BookUpdateSchema(), json_payload(request))
    try:
        book = BookService.update_book(request.dbsession, book, data)
    except ServiceError as err:
        raise service_error(err)
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    """DELETE /api/v1/books/{id} : soft delete (204)."""
    book = _get_book_or_404(request)
    BookService.delete_book(request.dbsession, book)
    return HTTPNoContent()
