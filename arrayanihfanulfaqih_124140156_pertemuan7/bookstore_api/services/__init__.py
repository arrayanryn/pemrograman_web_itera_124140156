"""Service layer: logika bisnis yang memisahkan views dari query models."""


class ServiceError(Exception):
    """Pelanggaran aturan bisnis.

    ``errors`` berbentuk {field: [pesan]} seperti format error Marshmallow,
    ``status`` adalah kode HTTP yang disarankan untuk view (400 / 404 / 409).
    """

    def __init__(self, errors: dict, status: int = 400):
        super().__init__(errors)
        self.errors = errors
        self.status = status
