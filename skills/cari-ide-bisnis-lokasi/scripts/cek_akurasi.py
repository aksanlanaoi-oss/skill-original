#!/usr/bin/env python3
"""Pemeriksa akurasi data laporan.

Pakai: python3 cek_akurasi.py input.json laporan.md

Menolak laporan yang:
1. menyebut tempat yang tidak ada di input (nama karangan),
   diperiksa lewat pola tabel jangkar/pesaing bila ada;
2. mencampur estimasi sebagai fakta: angka modal/margin/harga katalog
   wajib disertai kata "estimasi" di laporan;
3. tidak menyebut sumber data dan tanggal baca;
4. mengklaim rating/ulasan yang tidak ada di input.
Keluar kode 1 bila gagal.
"""
import json
import re
import sys


def cek(masukan, teks):
    rendah = teks.lower()
    gagal = []
    if "google maps" not in rendah and "tool tempat" not in rendah:
        gagal.append("sumber data (Google Maps/tool tempat) tidak disebut")
    if not re.search(r"\b20\d\d-\d\d-\d\d\b|\d{1,2} (januari|februari|maret|april|mei|juni|"
                     r"juli|agustus|september|oktober|november|desember) 20\d\d", rendah):
        gagal.append("tanggal baca data tidak disebut")
    if ("modal" in rendah or "margin" in rendah) and "estimasi" not in rendah:
        gagal.append("angka modal/margin tanpa label estimasi")
    rating_input = {str(t["rating"]) for t in
                    masukan.get("jangkar", []) + masukan.get("pesaing", [])
                    if t.get("rating") is not None}
    for m in re.finditer(r"rating\s*([0-9][.,][0-9])", rendah):
        if m.group(1).replace(",", ".") not in rating_input and \
                m.group(1) not in rating_input:
            gagal.append(f"rating {m.group(1)} diklaim tapi tidak ada di data input")
    nama_input = {t["nama"].lower() for t in
                  masukan.get("jangkar", []) + masukan.get("pesaing", []) if t.get("nama")}
    # baris tabel jangkar/pesaing: | jangkar X | Nama | ... |
    for m in re.finditer(r"\|\s*(?:jangkar|pesaing)[^|]*\|\s*([^|]+?)\s*\|", teks):
        nama = m.group(1).strip().lower()
        if nama and nama not in nama_input:
            gagal.append(f"tempat '{m.group(1).strip()}' di tabel tidak ada di data input")
    return {"lolos": not gagal, "gagal": gagal}


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        masukan = json.load(f)
    with open(sys.argv[2], encoding="utf-8") as f:
        teks = f.read()
    hasil = cek(masukan, teks)
    print(json.dumps(hasil, ensure_ascii=False, indent=2))
    return 0 if hasil["lolos"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
