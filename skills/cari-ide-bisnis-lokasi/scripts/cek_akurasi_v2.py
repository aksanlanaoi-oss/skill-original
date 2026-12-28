#!/usr/bin/env python3
"""Pemeriksa akurasi v2 — menolak klaim tanpa bukti (pengetatan 2026-12-26).

Pakai: python3 cek_akurasi_v2.py input.json laporan.md

Menolak laporan yang:
1. menyebut rating tanpa jumlah ulasan di kalimat yang sama;
2. mengklaim jam ramai/puncak tanpa sumber (tool/jam buka/cek lapangan)
   dan tanpa label inferensi;
3. menyebut jarak tempuh/waktu tempuh (menit berkendara) tanpa data rute
   di input ("jarak_rute_km"); jarak garis lurus wajib dilabeli;
4. memberi bukti permintaan skor 5 tanpa >=2 sinyal independen di input;
5. merekomendasikan ide utama tanpa menyebut keyakinan bukti permintaan
   dan celah pesaing (minimal sedang), atau tanpa status belum cukup bukti;
6. tidak menyebut sumber + tanggal baca; estimasi tanpa label estimasi.
Keluar kode 1 bila gagal. Stdlib saja.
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
    for kalimat in re.split(r"[.\n]", teks):
        k = kalimat.lower()
        if re.search(r"rating\s*[0-9]", k) and not re.search(
                r"\d+\s*(ulasan|review)", k):
            gagal.append("rating disebut tanpa jumlah ulasan: "
                         + kalimat.strip()[:80])
        if re.search(r"jam (ramai|puncak)", k) and not re.search(
                r"inferensi|jam buka|tool|cek lapangan|popular", k):
            gagal.append("jam ramai/puncak tanpa sumber/label inferensi: "
                         + kalimat.strip()[:80])
        if re.search(r"\d+\s*menit\s*(berkendara|naik motor|jalan kaki|perjalanan)", k) \
                and not masukan.get("jarak_rute_km"):
            gagal.append("waktu tempuh diklaim tanpa data rute: "
                         + kalimat.strip()[:80])
        if re.search(r"jarak tempuh\s*[0-9]", k) and not masukan.get("jarak_rute_km"):
            gagal.append("jarak tempuh diklaim tanpa data rute: "
                         + kalimat.strip()[:80])
    if re.search(r"\b0[.,]\d+\s*km\b", rendah) and "garis lurus" not in rendah \
            and not masukan.get("jarak_rute_km"):
        gagal.append("jarak km disebut tanpa label garis lurus dan tanpa data rute")
    for p in masukan.get("penilaian", []):
        bp = p.get("kriteria", {}).get("bukti_permintaan", {})
        if bp.get("skor", 0) >= 5 and bp.get("sinyal_independen", 0) < 2:
            gagal.append(f"ide {p.get('ide')}: bukti permintaan 5 tanpa "
                         "2 sinyal independen")
        if bp.get("hanya_inferensi") and bp.get("skor", 0) > 3:
            gagal.append(f"ide {p.get('ide')}: bukti permintaan >3 padahal "
                         "hanya inferensi jangkar")
    if "rekomendasi utama" in rendah:
        if "keyakinan" not in rendah:
            gagal.append("rekomendasi utama tanpa menyebut keyakinan")
        elif not re.search(r"keyakinan[^.\n]*(sedang|tinggi)", rendah) \
                and "belum cukup bukti" not in rendah:
            gagal.append("rekomendasi utama tanpa keyakinan minimal sedang "
                         "dan tanpa status belum cukup bukti")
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
