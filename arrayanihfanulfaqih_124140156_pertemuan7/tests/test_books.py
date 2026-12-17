"""Functional test endpoint /api/v1/books (termasuk relasi ke author)."""
import pytest


@pytest.fixture
def author_id(testapp):
    res = testapp.post_json('/api/v1/authors', {'name': 'Tere Liye', 'email': 'tere@example.com'}, status=201)
    return res.json['id']


def _book(author_id, **override):
    data = {'title': 'Bumi', 'isbn': '978-602-03-0112-9', 'published_year': 2014,
            'price': 105000, 'stock': 5, 'author_id': author_id}
    data.update(override)
    return data


def test_create_book_returns_nested_author(testapp, author_id):
    res = testapp.post_json('/api/v1/books', _book(author_id), status=201)
    assert res.json['author'] == {'id': author_id, 'name': 'Tere Liye'}
    assert res.json['is_active'] is True


def test_create_book_validation(testapp, author_id):
    res = testapp.post_json('/api/v1/books', _book(author_id, price=0, isbn='123', stock=-1), status=400)
    assert set(res.json['errors']) == {'price', 'isbn', 'stock'}
    res = testapp.post_json('/api/v1/books', _book(9999), status=400)
    assert 'author_id' in res.json['errors']
    res = testapp.post_json('/api/v1/books', _book(author_id, unknown='x'), status=400)
    assert 'unknown' in res.json['errors']


def test_duplicate_isbn_rejected(testapp, author_id):
    testapp.post_json('/api/v1/books', _book(author_id), status=201)
    res = testapp.post_json('/api/v1/books', _book(author_id, title='Lain'), status=400)
    assert res.json['errors']['isbn'] == ['Book with this ISBN already exists']


def test_list_filter_update_and_soft_delete(testapp, author_id):
    book = testapp.post_json('/api/v1/books', _book(author_id), status=201).json
    testapp.post_json('/api/v1/books', _book(author_id, title='Bulan', isbn='9786020332956'), status=201)

    assert len(testapp.get(f'/api/v1/books?author_id={author_id}').json) == 2
    assert [b['title'] for b in testapp.get('/api/v1/books?search=bul').json] == ['Bulan']
    testapp.get('/api/v1/books?author_id=abc', status=400)
    assert len(testapp.get(f'/api/v1/authors/{author_id}/books').json) == 2

    updated = testapp.put_json(f"/api/v1/books/{book['id']}", {'price': 99000, 'stock': 0}, status=200).json
    assert updated['price'] == 99000 and updated['stock'] == 0
    testapp.put_json(f"/api/v1/books/{book['id']}", {'isbn': '9780000000000'}, status=400)

    testapp.delete(f"/api/v1/books/{book['id']}", status=204)
    testapp.get(f"/api/v1/books/{book['id']}", status=404)
    assert [b['title'] for b in testapp.get('/api/v1/books').json] == ['Bulan']
