"""Unit test model & relasi SQLAlchemy Author <-> Book."""
from bookstore_api.models.author import Author
from bookstore_api.models.book import Book


def test_author_book_relationship(dbsession):
    author = Author(name='Pramoedya Ananta Toer', email='pram@example.com')
    book = Book(title='Bumi Manusia', isbn='9789799731234', price=120000, author=author)
    dbsession.add_all([author, book])
    dbsession.flush()

    assert author.id is not None and book.id is not None
    assert book.author_id == author.id          # foreign key terisi otomatis
    assert book.author is author                # relasi many-to-one
    assert author.books == [book]               # relasi one-to-many (back_populates)
    assert book.is_active is True and book.stock == 0   # nilai default
    assert author.created_at is not None


def test_active_books_excludes_soft_deleted(dbsession):
    author = Author(name='Penulis Uji', email='uji@example.com')
    aktif = Book(title='Aktif', isbn='9780000000001', price=10, author=author)
    hapus = Book(title='Dihapus', isbn='9780000000002', price=10, author=author, is_active=False)
    dbsession.add_all([author, aktif, hapus])
    dbsession.flush()
    assert author.active_books == [aktif]
