#!/usr/bin/env bash
# Skrip pengujian seluruh endpoint REST API (Mahasiswa & Matakuliah) dengan cURL.
# Jalankan setelah `pserve development.ini` aktif:  bash test_api.sh
BASE=${BASE:-http://localhost:6543}

req() {
  # req METHOD PATH [JSON_BODY]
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

if [ "${1:-all}" != "matakuliah" ]; then
section "MAHASISWA"
req GET /api/mahasiswa
req GET /api/mahasiswa/1
req POST /api/mahasiswa '{"nim": "67890", "nama": "Ahmad Fadli", "jurusan": "Teknik Elektro", "tanggal_lahir": "2001-11-05", "alamat": "Jl. Mawar No. 10, Surabaya"}'
req POST /api/mahasiswa '{"nama": "Mahasiswa Tanpa NIM", "jurusan": "Informatika"}'
req PUT /api/mahasiswa/1 '{"jurusan": "Informatika Medis", "alamat": "Jl. Dipati Ukur No. 88, Bandung"}'
req DELETE /api/mahasiswa/3
req GET /api/mahasiswa/3
fi

if [ "${1:-all}" != "mahasiswa" ]; then
section "MATAKULIAH"
req GET /api/matakuliah
req GET /api/matakuliah/2
req POST /api/matakuliah '{"kode_mk": "IF3150", "nama_mk": "Rekayasa Perangkat Lunak", "sks": 3, "semester": 6}'
req POST /api/matakuliah '{"kode_mk": "IF9999", "nama_mk": "Tanpa SKS", "semester": 2}'
req POST /api/matakuliah '{"kode_mk": "IF9998", "nama_mk": "SKS Negatif", "sks": -2, "semester": 2}'
req POST /api/matakuliah '{"kode_mk": "IF2110", "nama_mk": "Duplikat", "sks": 3, "semester": 3}'
req PUT /api/matakuliah/2 '{"nama_mk": "Basis Data Lanjut", "sks": 4}'
req PUT /api/matakuliah/2 '{"semester": 0}'
req DELETE /api/matakuliah/5
req GET /api/matakuliah/5
req PUT /api/matakuliah/99 '{"sks": 2}'
fi
