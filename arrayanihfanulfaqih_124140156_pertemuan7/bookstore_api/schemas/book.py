from datetime import date

from marshmallow import Schema, ValidationError, fields, validate


def validate_isbn(value: str):
    """ISBN-10 / ISBN-13, boleh memakai tanda hubung, mis. 978-602-03-1234-5."""
    digits = value.replace('-', '')
    is_isbn13 = len(digits) == 13 and digits.isdigit()
    is_isbn10 = (len(digits) == 10 and digits[:9].isdigit()
                 and (digits[9].isdigit() or digits[9] in 'Xx'))
    if not (is_isbn13 or is_isbn10):
        raise ValidationError('ISBN harus 10 atau 13 digit (boleh dengan tanda hubung).')


def _year_range():
    return validate.Range(min=1450, max=date.today().year + 1)


class BookAuthorSchema(Schema):
    """Ringkasan penulis yang disisipkan (nested) pada output buku."""
    id = fields.Integer()
    name = fields.String()


class BookSchema(Schema):
    """Schema buku: validasi input POST & serialisasi output."""
    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=1, max=200))
    isbn = fields.String(
        required=True,
        validate=[validate.Length(min=10, max=17), validate_isbn],
    )
    published_year = fields.Integer(validate=_year_range(), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0), load_default=0)
    is_active = fields.Boolean(dump_only=True)
    author_id = fields.Integer(required=True, validate=validate.Range(min=1))
    author = fields.Nested(BookAuthorSchema, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BookCreateSchema(BookSchema):
    """Schema pembuatan buku."""
    pass


class BookUpdateSchema(Schema):
    """Schema update parsial buku. ISBN tidak bisa diubah setelah dibuat."""
    title = fields.String(validate=validate.Length(min=1, max=200))
    published_year = fields.Integer(validate=_year_range(), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    stock = fields.Integer(validate=validate.Range(min=0))
    author_id = fields.Integer(validate=validate.Range(min=1))
