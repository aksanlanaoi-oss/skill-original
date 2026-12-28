#!/usr/bin/env python3
"""Pemeriksa spesifisitas rekomendasi.

Pakai: python3 cek_spesifisitas.py input.json laporan.md
       python3 cek_spesifisitas.py input.json --teks "rekomendasi..."

Rekomendasi yang bisa ditempel ke lokasi mana pun dianggap GAGAL.
Lolos wajib menyebut, di bagian rekomendasi laporan:
1. nama jalan titik berada, DAN
2. minimal dua nama jangkar/pesaing nyata dari input, DAN
3. minimal dua jarak eksplisit (mis. 0,23 km / 230 m).
Keluar kode 1 bila gagal, dengan alasan persisnya.
"""
import json
import re
import sys


def cek(masukan, teks):
    rendah = teks.lower()
    gagal = []
    jalan = None
    m = re.search(r"\b(Jl\.?|Jalan)\s+([^,\n]+)", masukan["titik"].get("alamat") or
                  masukan["titik"].get("nama") or "")
    if m:
        jalan = re.sub(r"\s+No\.?\s*\S+.*$", "", m.group(2)).strip()
    if jalan and jalan.lower() not in rendah:
        gagal.append(f"nama jalan titik '{jalan}' tidak disebut")
    nama_nyata = [t["nama"] for t in masukan.get("jangkar", []) + masukan.get("pesaing", [])
                  if t.get("nama")]
    disebut = [n for n in nama_nyata if n.lower() in rendah]
    if len(disebut) < 2:
        gagal.append(f"baru {len(disebut)} nama jangkar/pesaing nyata disebut "
                     f"(wajib >=2): {disebut}")
    jarak = re.findall(r"\d+[.,]?\d*\s*(km|meter|m)\b", rendah)
    if len(jarak) < 2:
        gagal.append(f"baru {len(jarak)} jarak eksplisit disebut (wajib >=2)")
    return {"lolos": not gagal, "gagal": gagal, "nama_disebut": disebut,
            "jalan_titik": jalan, "jumlah_jarak": len(jarak)}


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        masukan = json.load(f)
    if sys.argv[2] == "--teks":
        teks = " ".join(sys.argv[3:])
    else:
        with open(sys.argv[2], encoding="utf-8") as f:
            teks = f.read()
    hasil = cek(masukan, teks)
    print(json.dumps(hasil, ensure_ascii=False, indent=2))
    return 0 if hasil["lolos"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
