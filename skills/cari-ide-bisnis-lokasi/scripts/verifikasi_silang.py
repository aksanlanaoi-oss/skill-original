#!/usr/bin/env python3
"""Verifikasi silang tempat kunci dari >=2 jalur data.

Pakai: python3 verifikasi_silang.py input.json [--json]

Input: daftar "tempat_terverifikasi", tiap tempat punya "observasi":
[{"jalur": "local-search|places-details|browser-search|google-maps",
  "nama": ..., "alamat": ..., "lat": ..., "lng": ..., "place_id": ...,
  "jam_buka": ..., "rating": ..., "jumlah_ulasan": ...,
  "tingkat_harga": ..., "tutup_permanen": false}]

Aturan akurasi v2:
- tutup permanen di jalur mana pun -> dikeluarkan, dicatat.
- koordinat antarjalur berbeda >100 m -> konflik, keyakinan turun.
- nama/alamat inti berbeda -> konflik dicatat, tidak dipilih diam-diam.
- tempat satu kompleks (alamat jalan+nomor sama) digabung, tidak dihitung
  dua jangkar (pelajaran Gading Icon vs Oak Tower, Kav.99 yang sama).
- keyakinan: tinggi = >=2 jalur sepakat; sedang = 2 jalur konflik kecil
  atau 1 jalur lengkap; rendah = 1 jalur tidak lengkap/konflik besar.
Stdlib saja, tanpa API key.
"""
import json
import math
import re
import sys


def haversine_m(a, b, c, d):
    r = 6371000.0
    p1, p2 = math.radians(a), math.radians(c)
    dp = math.radians(c - a)
    dl = math.radians(d - b)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def kunci_kompleks(alamat):
    """Kunci kompleks: nama jalan + nomor kavling/nomor, tanpa RT/RW."""
    if not alamat:
        return None
    s = alamat.lower()
    s = re.sub(r"rt\.?\s*\d+.*$", "", s)
    s = s.replace("kav.", "no").replace("kavling", "no").replace("kav", "no")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(no )+", "no ", s)
    return s or None


def verifikasi(tempat):
    obs = tempat.get("observasi", [])
    konflik = []
    jalur = sorted({o.get("jalur", "?") for o in obs})
    if any(o.get("tutup_permanen") for o in obs):
        return {"nama": tempat.get("nama"), "status": "dikeluarkan_tutup_permanen",
                "jalur": jalur, "konflik": ["tutup permanen menurut satu jalur"],
                "keyakinan": "tinggi"}
    koord = [(o["lat"], o["lng"], o.get("jalur")) for o in obs
             if o.get("lat") is not None and o.get("lng") is not None]
    jarak_maks = 0.0
    for i in range(len(koord)):
        for j in range(i + 1, len(koord)):
            d = haversine_m(*koord[i][:2], *koord[j][:2])
            jarak_maks = max(jarak_maks, d)
            if d > 100:
                konflik.append(
                    f"koordinat {koord[i][2]} vs {koord[j][2]} beda {d:.0f} m (>100 m)")
    jam = {o["jam_buka"] for o in obs if o.get("jam_buka")}
    if len(jam) > 1:
        konflik.append(f"jam buka berbeda antarjalur: {sorted(jam)}")
    alamat = {kunci_kompleks(o.get("alamat")) for o in obs if o.get("alamat")}
    alamat.discard(None)
    if len(alamat) > 1:
        konflik.append(f"alamat inti berbeda antarjalur: {sorted(alamat)}")
    lengkap = any(o.get("place_id") and o.get("lat") is not None for o in obs)
    if len(jalur) >= 2 and not konflik:
        keyakinan = "tinggi"
    elif len(jalur) >= 2 or lengkap:
        keyakinan = "sedang"
    else:
        keyakinan = "rendah"
    if jarak_maks > 500:
        keyakinan = "rendah"
    return {"nama": tempat.get("nama"), "status": "dipakai", "jalur": jalur,
            "jumlah_jalur": len(jalur), "jarak_koordinat_maks_m": round(jarak_maks),
            "konflik": konflik, "keyakinan": keyakinan,
            "kunci_kompleks": kunci_kompleks(
                next((o.get("alamat") for o in obs if o.get("alamat")), None)),
            "semua_kunci_kompleks": sorted({k for k in
                (kunci_kompleks(o.get("alamat")) for o in obs) if k})}


def gabung_kompleks(hasil):
    """Tandai tempat satu kompleks agar tidak dihitung jangkar ganda."""
    grup = {}
    for h in hasil:
        if h["status"] == "dipakai":
            for k in h.get("semua_kunci_kompleks", []):
                grup.setdefault(k, []).append(h["nama"])
    ganda = {k: v for k, v in grup.items() if len(set(v)) > 1}
    for h in hasil:
        kunci_ganda = [k for k in h.get("semua_kunci_kompleks", []) if k in ganda]
        if kunci_ganda:
            h["satu_kompleks_dengan"] = sorted({n for k in kunci_ganda
                for n in ganda[k] if n != h["nama"]})
            h["konflik"].append(
                "satu kompleks dengan " + ", ".join(h["satu_kompleks_dengan"]) +
                " — dihitung SATU jangkar, bukan dua")
    return hasil


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        masukan = json.load(f)
    hasil = gabung_kompleks([verifikasi(t) for t in
                             masukan.get("tempat_terverifikasi", [])])
    ringkas = {
        "tempat": hasil,
        "dikeluarkan": [h["nama"] for h in hasil if h["status"] != "dipakai"],
        "berkonflik": [h["nama"] for h in hasil if h["konflik"]],
        "keyakinan_rendah": [h["nama"] for h in hasil if h["keyakinan"] == "rendah"],
    }
    print(json.dumps(ringkas, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
