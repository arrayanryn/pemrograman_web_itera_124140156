from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship

from .base import BaseModel


class Author(BaseModel):
    """Penulis buku. Relasi one-to-many: satu Author memiliki banyak Book."""
    __tablename__ = 'authors'

    name = Column(String(100), nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False)
    bio = Column(Text, nullable=True)

    # relationship() + back_populates membuat akses dua arah:
    #   author.books  -> list Book milik penulis
    #   book.author   -> objek Author pemilik buku
    # cascade delete-orphan: buku ikut terhapus bila penulisnya dihapus
    books = relationship(
        'Book',
        back_populates='author',
        cascade='all, delete-orphan',
        order_by='Book.title',
    )

    @property
    def active_books(self):
        """Buku milik penulis yang belum di-soft delete."""
        return [book for book in self.books if book.is_active]

    def __repr__(self):
        return f"<Author(name='{self.name}', email='{self.email}')>"
