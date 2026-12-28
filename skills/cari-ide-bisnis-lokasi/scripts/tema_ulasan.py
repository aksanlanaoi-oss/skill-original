#!/usr/bin/env python3
"""Tema keluhan/pujian ulasan Bahasa Indonesia, leksikon orisinal asisten.

Memakai PySastrawi (har07/PySastrawi, MIT) untuk stemming bila tersedia
di venv skill ~/workspace/cari-ide-bisnis-venv; tanpa itu jatuh ke
pencocokan kata dasar sederhana dan melaporkannya. Leksikon tema ditulis
sendiri; InSet (fajri91/InSet) tidak disalin karena repo-nya tanpa
lisensi jelas.

Pakai: python tema_ulasan.py input.json
Input: {"ulasan": [{"tempat": "...", "teks": "...", "rating": 4}, ...]}
atau file input skill yang memuat daftar ulasan di kunci yang sama.
Ulasan hanya boleh berasal dari tool/sumber sah; script ini tidak
mengambil ulasan dari mana pun. Sampel <30 ulasan = bukan kepastian.
"""
import json
import re
import sys
from collections import Counter

TEMA = {
    "harga": {"mahal", "murah", "harga", "tarif", "ongkir", "promo", "diskon"},
    "kecepatan_antre": {"lambat", "lama", "antri", "antre", "cepat", "tunggu", "telat"},
    "kualitas": {"enak", "bagus", "jelek", "bersih", "kotor", "rapi", "rusak", "segar"},
    "pelayanan": {"ramah", "sopan", "judes", "layan", "bantu", "respon", "tanggap"},
    "akses_parkir": {"parkir", "macet", "sempit", "jauh", "dekat", "akses", "jalan"},
    "ketersediaan": {"habis", "kosong", "tutup", "buka", "stok", "lengkap", "antri"},
}
NEGATIF = {"mahal", "lambat", "lama", "jelek", "kotor", "rusak", "judes",
           "macet", "sempit", "jauh", "habis", "kosong", "telat", "antri", "antre"}
POSITIF = {"murah", "cepat", "enak", "bagus", "bersih", "rapi", "segar",
           "ramah", "sopan", "tanggap", "dekat", "lengkap"}


def buat_stemmer():
    try:
        from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
        return StemmerFactory().create_stemmer(), "PySastrawi (MIT)"
    except Exception:
        return None, "tanpa stemmer (PySastrawi tidak tersedia di python ini)"


def analisis(ulasan):
    stemmer, sumber_stemmer = buat_stemmer()
    tema_hitung, sentimen = Counter(), Counter()
    contoh = {}
    for u in ulasan:
        teks = (u.get("teks") or "").lower()
        if stemmer:
            teks = stemmer.stem(teks)
        kata = set(re.findall(r"[a-z]+", teks))
        for tema, leksikon in TEMA.items():
            cocok = kata & leksikon
            if cocok:
                tema_hitung[tema] += 1
                contoh.setdefault(tema, sorted(cocok))
        sentimen["negatif"] += len(kata & NEGATIF)
        sentimen["positif"] += len(kata & POSITIF)
    n = len(ulasan)
    return {
        "jumlah_ulasan": n,
        "stemmer": sumber_stemmer,
        "tema_per_ulasan": dict(tema_hitung.most_common()),
        "kata_pemicu": contoh,
        "sinyal_sentimen_kata": dict(sentimen),
        "tingkat_bukti": ("belum ada data" if n == 0 else
                          "sampel kecil, bukan kepastian" if n < 30 else
                          "sampel cukup untuk pola awal"),
        "catatan": "Tema hanya dari teks ulasan yang diberikan tool/sumber sah; "
                   "script tidak mengambil ulasan dan tidak mengarang keluhan.",
    }


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    ulasan = data.get("ulasan", []) if isinstance(data, dict) else data
    print(json.dumps(analisis(ulasan), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
