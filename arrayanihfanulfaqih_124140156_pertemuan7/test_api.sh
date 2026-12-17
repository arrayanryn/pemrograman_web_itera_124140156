#!/usr/bin/env bash
# Pengujian end-to-end REST API BookstoreAPI dengan cURL.
# Jalankan setelah migrasi + seeding dan `pserve development.ini` aktif:  bash test_api.sh
BASE=${BASE:-http://localhost:6543/api/v1}

req() {
  local method=$1 path=$2 body=$3
  if [ -n "$body" ]; then
    echo "\$ curl -X $method $BASE$path -H \"Content-Type: application/json\" -d '$body'"
    curl -s -X "$method" "$BASE$path" -H "Content-Type: application/json" -d "$body" -w "\n>> HTTP %{http_code}\n"
  else
    echo "\$ curl -X $method $BASE$path"
    curl -s -X "$method" "$BASE$path" -w "\n>> HTTP %{http_code}\n"
  fi
  echo
}

section() { echo "################ $1 ################"; }

if [ "${1:-all}" != "books" ]; then
section "AUTHORS"
req GET /authors
req POST /authors '{"name": "Dee Lestari", "email": "dee@example.com", "bio": "Penulis Supernova"}'
req POST /authors '{"name": "X", "email": "bukan-email"}'
req POST /authors '{"name": "Dee Lagi", "email": "DEE@example.com"}'
req GET /authors/1
req PUT /authors/4 '{"bio": "Penulis seri Supernova dan Perahu Kertas"}'
req GET /authors/1/books
req DELETE /authors/1
req DELETE /authors/4
req GET /authors/4
fi

if [ "${1:-all}" != "authors" ]; then
section "BOOKS"
req GET "/books?author_id=2"
req POST /books '{"title": "Pulang", "isbn": "978-602-03-1880-6", "published_year": 2015, "price": 99000, "stock": 8, "author_id": 2}'
req POST /books '{"title": "", "isbn": "123", "price": 0, "stock": -3, "author_id": 2}'
req POST /books '{"title": "Tanpa Penulis", "isbn": "9786020000000", "price": 50000, "author_id": 99}'
req POST /books '{"title": "Duplikat", "isbn": "978-979-3062-79-1", "price": 50000, "author_id": 1}'
req GET /books/6
req PUT /books/6 '{"price": 89000, "stock": 10}'
req PUT /books/6 '{"isbn": "9780000000000"}'
req DELETE /books/6
req GET /books/6
req GET "/books?search=laskar"
fi
