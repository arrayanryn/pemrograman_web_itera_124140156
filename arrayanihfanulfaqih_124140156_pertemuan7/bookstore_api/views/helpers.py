"""Helper bersama untuk views: parsing JSON, validasi schema, dan error HTTP."""
from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound


def json_payload(request) -> dict:
    """Mengambil body JSON berupa objek, atau raise 400."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Invalid JSON payload']}})
    if not isinstance(payload, dict):
        raise HTTPBadRequest(json={'errors': {'body': ['JSON body must be an object']}})
    return payload


def load_or_400(schema, payload: dict) -> dict:
    """Validasi payload dengan schema Marshmallow; error -> 400 berisi detail field."""
    try:
        return schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})


def not_found(resource: str, obj_id) -> HTTPNotFound:
    return HTTPNotFound(json={'errors': {resource: [f'{resource.capitalize()} with id {obj_id} not found']}})


def service_error(err) -> Exception:
    """Ubah ServiceError menjadi HTTP exception sesuai status yang disarankan."""
    if err.status == 409:
        return HTTPConflict(json={'errors': err.errors})
    if err.status == 404:
        return HTTPNotFound(json={'errors': err.errors})
    return HTTPBadRequest(json={'errors': err.errors})


def int_query_param(request, name: str):
    """Membaca query string integer opsional (mis. ?author_id=1), atau raise 400."""
    value = request.params.get(name)
    if value in (None, ''):
        return None
    try:
        return int(value)
    except ValueError:
        raise HTTPBadRequest(json={'errors': {name: ['Must be an integer']}})
