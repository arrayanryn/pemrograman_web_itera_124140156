from marshmallow import Schema, fields, validate


class AuthorSchema(Schema):
    """Schema penulis: validasi input POST & serialisasi output."""
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    email = fields.Email(required=True, validate=validate.Length(max=120))
    bio = fields.String(validate=validate.Length(max=1000), allow_none=True)
    book_count = fields.Function(lambda author: len(author.active_books), dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class AuthorCreateSchema(AuthorSchema):
    """Schema pembuatan penulis (field read-only otomatis diabaikan saat load)."""
    pass


class AuthorUpdateSchema(Schema):
    """Schema update parsial penulis (semua field opsional)."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    email = fields.Email(validate=validate.Length(max=120))
    bio = fields.String(validate=validate.Length(max=1000), allow_none=True)


class AuthorBookSchema(Schema):
    """Ringkasan buku yang ditampilkan di dalam detail penulis."""
    id = fields.Integer()
    title = fields.String()
    isbn = fields.String()
    published_year = fields.Integer()
    price = fields.Float()
    stock = fields.Integer()


class AuthorDetailSchema(AuthorSchema):
    """Detail penulis beserta daftar buku aktif miliknya (nested relationship)."""
    books = fields.Method('get_books', dump_only=True)

    def get_books(self, author):
        return AuthorBookSchema(many=True).dump(author.active_books)
