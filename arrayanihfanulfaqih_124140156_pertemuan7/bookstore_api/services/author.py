from typing import List, Optional

from ..models.author import Author
from . import ServiceError


class AuthorService:
    """Operasi bisnis untuk penulis."""

    @staticmethod
    def get_all_authors(dbsession, search: Optional[str] = None) -> List[Author]:
        """Semua penulis (opsional filter nama mengandung `search`)."""
        query = dbsession.query(Author)
        if search:
            query = query.filter(Author.name.ilike(f'%{search}%'))
        return query.order_by(Author.name.asc()).all()

    @staticmethod
    def get_author_by_id(dbsession, author_id: int) -> Optional[Author]:
        return dbsession.get(Author, author_id)

    @staticmethod
    def get_author_by_email(dbsession, email: str) -> Optional[Author]:
        return dbsession.query(Author).filter(Author.email == email.lower()).first()

    @staticmethod
    def create_author(dbsession, data: dict) -> Author:
        """Membuat penulis baru. Email wajib unik (case-insensitive)."""
        data = dict(data, email=data['email'].lower())
        if AuthorService.get_author_by_email(dbsession, data['email']):
            raise ServiceError({'email': ['Author with this email already exists']})
        author = Author(**data)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def update_author(dbsession, author: Author, data: dict) -> Author:
        """Update parsial penulis dengan pengecekan email unik."""
        if 'email' in data:
            data = dict(data, email=data['email'].lower())
            other = AuthorService.get_author_by_email(dbsession, data['email'])
            if other and other.id != author.id:
                raise ServiceError({'email': ['Author with this email already exists']})
        for field, value in data.items():
            setattr(author, field, value)
        dbsession.flush()
        return author

    @staticmethod
    def delete_author(dbsession, author: Author) -> None:
        """Hapus penulis. Ditolak (409) jika masih memiliki buku aktif."""
        if author.active_books:
            raise ServiceError(
                {'author': [f'Author still has {len(author.active_books)} active book(s); '
                            'delete or move them first']},
                status=409,
            )
        dbsession.delete(author)  # buku non-aktif ikut terhapus (cascade)
        dbsession.flush()
