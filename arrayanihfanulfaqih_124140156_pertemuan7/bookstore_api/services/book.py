from typing import List, Optional

from ..models.author import Author
from ..models.book import Book
from . import ServiceError


class BookService:
    """Operasi bisnis untuk buku."""

    @staticmethod
    def get_all_books(dbsession, author_id: Optional[int] = None,
                      search: Optional[str] = None) -> List[Book]:
        """Semua buku aktif, opsional filter penulis dan judul."""
        query = dbsession.query(Book).filter(Book.is_active.is_(True))
        if author_id is not None:
            query = query.filter(Book.author_id == author_id)
        if search:
            query = query.filter(Book.title.ilike(f'%{search}%'))
        return query.order_by(Book.id.asc()).all()

    @staticmethod
    def get_book_by_id(dbsession, book_id: int) -> Optional[Book]:
        """Buku aktif berdasarkan ID (None jika tidak ada / sudah di-soft delete)."""
        book = dbsession.get(Book, book_id)
        return book if book and book.is_active else None

    @staticmethod
    def get_book_by_isbn(dbsession, isbn: str) -> Optional[Book]:
        return dbsession.query(Book).filter(Book.isbn == isbn).first()

    @staticmethod
    def _ensure_author_exists(dbsession, author_id: int) -> Author:
        author = dbsession.get(Author, author_id)
        if author is None:
            raise ServiceError({'author_id': [f'Author with id {author_id} does not exist']})
        return author

    @staticmethod
    def create_book(dbsession, data: dict) -> Book:
        """Membuat buku. Penulis harus ada dan ISBN wajib unik."""
        BookService._ensure_author_exists(dbsession, data['author_id'])
        if BookService.get_book_by_isbn(dbsession, data['isbn']):
            raise ServiceError({'isbn': ['Book with this ISBN already exists']})
        book = Book(**data)
        dbsession.add(book)
        dbsession.flush()
        dbsession.refresh(book)  # memuat relationship author untuk output
        return book

    @staticmethod
    def update_book(dbsession, book: Book, data: dict) -> Book:
        """Update parsial buku; author_id baru harus valid."""
        if 'author_id' in data:
            BookService._ensure_author_exists(dbsession, data['author_id'])
        for field, value in data.items():
            setattr(book, field, value)
        dbsession.flush()
        dbsession.refresh(book)
        return book

    @staticmethod
    def delete_book(dbsession, book: Book) -> None:
        """Soft delete: set is_active=False agar riwayat data tetap ada."""
        book.is_active = False
        dbsession.flush()
