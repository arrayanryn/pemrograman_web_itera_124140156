"""Seeding data awal (idempoten): 3 penulis dan 5 buku.

Jalankan:  python -m bookstore_api.scripts.initialize_db [development.ini]
"""
import sys

import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.author import Author
from ..models.book import Book

SEED = [
    {
        'author': dict(name='Andrea Hirata', email='andrea.hirata@example.com',
                       bio='Penulis tetralogi Laskar Pelangi.'),
        'books': [
            dict(title='Laskar Pelangi', isbn='978-979-3062-79-1', published_year=2005, price=95000, stock=12),
            dict(title='Sang Pemimpi', isbn='978-979-3062-92-0', published_year=2006, price=85000, stock=7),
        ],
    },
    {
        'author': dict(name='Tere Liye', email='tere.liye@example.com',
                       bio='Penulis novel populer Indonesia.'),
        'books': [
            dict(title='Bumi', isbn='978-602-03-0112-9', published_year=2014, price=105000, stock=20),
            dict(title='Hujan', isbn='978-602-03-2478-4', published_year=2016, price=98000, stock=0),
        ],
    },
    {
        'author': dict(name='Robert C. Martin', email='uncle.bob@example.com',
                       bio='Software engineer, penulis Clean Code.'),
        'books': [
            dict(title='Clean Code', isbn='978-0-13-235088-4', published_year=2008, price=450000, stock=4),
        ],
    },
]


def main(argv=sys.argv):
    config_uri = argv[1] if len(argv) > 1 else 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()
    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    added = 0
    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        for entry in SEED:
            author = dbsession.query(Author).filter_by(email=entry['author']['email']).first()
            if author is None:
                author = Author(**entry['author'])
                dbsession.add(author)
                added += 1
            for book_data in entry['books']:
                if not dbsession.query(Book).filter_by(isbn=book_data['isbn']).first():
                    dbsession.add(Book(author=author, **book_data))
                    added += 1
    print(f'Seeding selesai: {added} baris baru ditambahkan.')


if __name__ == '__main__':
    main()
