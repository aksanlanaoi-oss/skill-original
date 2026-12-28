#!/usr/bin/env python3
"""Analisis ruas jalan dari data Google Maps / tool tempat.

Pakai: python3 analisis_ruas.py input.json [--json]

Input memuat titik (nama, alamat, lat, lng), jangkar[], pesaing[] dari
Google Maps/tool tempat (nama, jenis/kategori, alamat, lat, lng, jam_buka
bila tool memberi). Script ini TIDAK mengambil data sendiri dan tidak
data Google Maps/tool tempat; detail OSM pelengkap dari scripts/osm_detail.py (izin pemilik 2026-12-26).

Keluaran: karakter titik, jangkar terdekat per jenis, pesaing di ruas/
jalan yang sama vs radius, celah kategori, dan baris bukti siap tempel
ke rekomendasi. Setiap klaim terikat nama + jarak haversine.
"""
import json
import re
import sys
from collections import Counter

from ide_core import dalam_radius, haversine_km


def nama_jalan(alamat):
    if not alamat:
        return None
    m = re.search(r"\b(Jl\.?|Jalan)\s+([^,]+)", alamat, re.I)
    if not m:
        return None
    jalan = re.sub(r"\s+No\.?\s*\S+.*$", "", m.group(2)).strip()
    jalan = re.sub(r"\s+(RT|RW)\b.*$", "", jalan, flags=re.I).strip()
    return "Jl. " + jalan


def _norm(s):
    return re.sub(r"[^a-z0-9 ]", "", (s or "").lower().replace("jalan", "jl")).strip()


def analisis(masukan):
    titik = masukan["titik"]
    radius = masukan.get("radius_km", 1.0)
    jangkar = dalam_radius(titik, masukan.get("jangkar", []), radius)
    pesaing = dalam_radius(titik, masukan.get("pesaing", []), radius)
    jalan_titik = nama_jalan(titik.get("alamat") or titik.get("nama"))

    for t in jangkar + pesaing:
        t["jalan"] = nama_jalan(t.get("alamat"))
        t["se_ruas"] = bool(jalan_titik and t["jalan"] and
                            _norm(t["jalan"]) == _norm(jalan_titik))
        t["tautan_google_maps"] = (
            f"https://www.google.com/maps/search/?api=1&query={t['lat']},{t['lng']}")

    jenis_jangkar = Counter(j.get("jenis") for j in jangkar)
    kategori_pesaing = Counter(p.get("kategori") for p in pesaing)
    jalan_pesaing = Counter(p["jalan"] for p in pesaing if p["jalan"])

    # karakter titik dari bukti, bukan tebakan
    ciri = []
    if jenis_jangkar.get("apartemen") or jenis_jangkar.get("kos"):
        ciri.append("dekat hunian vertikal/kos (penghuni butuh antar, titip, laundry, makanan)")
    if jenis_jangkar.get("rumah_sakit"):
        ciri.append("dekat rumah sakit (keluarga pasien dan karyawan butuh antar/titip/makanan jam panjang)")
    if jenis_jangkar.get("sekolah") or jenis_jangkar.get("kampus"):
        ciri.append("dekat sekolah/kampus (arus pagi-sore hari sekolah)")
    if jenis_jangkar.get("pasar"):
        ciri.append("dekat pasar (arus belanja pagi, titip belanja masuk akal)")
    if jenis_jangkar.get("stasiun") or jenis_jangkar.get("halte"):
        ciri.append("dekat stasiun/halte (arus komuter pagi-sore)")
    if jenis_jangkar.get("tempat_ibadah"):
        ciri.append("ada tempat ibadah (arus berkala, Jumat/minggu)")
    if not ciri:
        ciri.append("jangkar terpetakan sedikit; karakter titik belum terbukti, wajib cek lapangan")

    bukti = []
    for j in jangkar[:8]:
        bukti.append(f"{j['nama']} ({j.get('jenis')}) {j['jarak_km']} km"
                     + (f" di {j['jalan']}" if j["jalan"] else ""))
    for p in pesaing[:8]:
        bukti.append(f"pesaing {p['nama']} ({p.get('kategori')}) {p['jarak_km']} km"
                     + (f" di {p['jalan']}" if p["jalan"] else "")
                     + (" — SE-RUAS dengan titik" if p["se_ruas"] else ""))

    # Cincin catchment bertingkat (ide trade-area, ditulis ulang orisinal):
    # kepadatan jangkar/pesaing per cincin 0-250, 250-500, 500-1000 m.
    cincin = []
    for lo, hi in ((0, 0.25), (0.25, 0.5), (0.5, 1.0)):
        cincin.append({
            "cincin_km": f"{lo}-{hi}",
            "jangkar": sum(1 for j in jangkar if lo < j["jarak_km"] <= hi),
            "pesaing": sum(1 for p in pesaing if lo < p["jarak_km"] <= hi),
        })
    return {
        "cincin_catchment": cincin,
        "jalan_titik": jalan_titik,
        "radius_km": radius,
        "karakter_titik": ciri,
        "jangkar": jangkar,
        "pesaing": pesaing,
        "jenis_jangkar": dict(jenis_jangkar),
        "kategori_pesaing": dict(kategori_pesaing),
        "pesaing_se_ruas": [p for p in pesaing if p["se_ruas"]],
        "jalan_dengan_pesaing_terbanyak": jalan_pesaing.most_common(5),
        "baris_bukti": bukti,
        "sumber": "Google Maps (link pemilik) + connector Places/local-search",
    }


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as f:
        masukan = json.load(f)
    hasil = analisis(masukan)
    if "--json" in sys.argv:
        print(json.dumps(hasil, ensure_ascii=False, indent=2))
        return 0
    print(f"Jalan titik: {hasil['jalan_titik'] or 'tidak terbaca dari alamat'}")
    print("Karakter titik:")
    for c in hasil["karakter_titik"]:
        print(f"  - {c}")
    print(f"Jangkar {len(hasil['jangkar'])}, pesaing {len(hasil['pesaing'])}, "
          f"se-ruas {len(hasil['pesaing_se_ruas'])}")
    for b in hasil["baris_bukti"]:
        print(f"  - {b}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
