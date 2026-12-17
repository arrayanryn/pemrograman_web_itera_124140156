"""Functional test endpoint /api/v1/authors."""

AUTHOR = {'name': 'Dee Lestari', 'email': 'dee@example.com', 'bio': 'Penulis Supernova'}


def _create_author(testapp, **override):
    return testapp.post_json('/api/v1/authors', dict(AUTHOR, **override), status=201).json


def test_create_and_list_authors(testapp):
    created = _create_author(testapp)
    assert created['id'] > 0
    assert created['book_count'] == 0
    res = testapp.get('/api/v1/authors', status=200)
    assert [a['email'] for a in res.json] == ['dee@example.com']


def test_create_author_validation(testapp):
    res = testapp.post_json('/api/v1/authors', {'name': 'A', 'email': 'bukan-email'}, status=400)
    assert set(res.json['errors']) == {'name', 'email'}
    res = testapp.post_json('/api/v1/authors', {'email': 'x@example.com'}, status=400)
    assert 'name' in res.json['errors']
    testapp.post('/api/v1/authors', 'bukan json', content_type='application/json', status=400)


def test_duplicate_email_rejected(testapp):
    _create_author(testapp)
    res = testapp.post_json('/api/v1/authors', dict(AUTHOR, email='DEE@example.com'), status=400)
    assert res.json['errors']['email'] == ['Author with this email already exists']


def test_author_detail_update_and_404(testapp):
    author = _create_author(testapp)
    detail = testapp.get(f"/api/v1/authors/{author['id']}", status=200).json
    assert detail['books'] == []
    updated = testapp.put_json(f"/api/v1/authors/{author['id']}", {'bio': 'Bio baru'}, status=200).json
    assert updated['bio'] == 'Bio baru' and updated['name'] == AUTHOR['name']
    testapp.get('/api/v1/authors/9999', status=404)


def test_delete_author_with_active_book_conflict(testapp):
    author = _create_author(testapp)
    book = testapp.post_json('/api/v1/books', {
        'title': 'Supernova', 'isbn': '9789793062000', 'price': 80000, 'author_id': author['id'],
    }, status=201).json
    testapp.delete(f"/api/v1/authors/{author['id']}", status=409)
    testapp.delete(f"/api/v1/books/{book['id']}", status=204)
    testapp.delete(f"/api/v1/authors/{author['id']}", status=204)
    testapp.get(f"/api/v1/authors/{author['id']}", status=404)


def test_cors_preflight(testapp):
    res = testapp.options('/api/v1/authors', status=200)
    assert res.headers['Access-Control-Allow-Origin'] == '*'
