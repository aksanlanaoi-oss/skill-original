#!/usr/bin/env python3
"""Detail titik jalan dari OpenStreetMap (pelengkap Google Maps).

Izin pemilik 2026-12-26: OSM diizinkan sebagai sumber pelengkap.
Google Maps/tool tempat tetap sumber utama nama/jam/rating/ulasan;
OSM melengkapi detail jalan, kelas jalan, landuse, persimpangan,
dan POI terpetakan. Setiap data dilabeli sumbernya.

Pemakaian wajar: satu query Overpass terpadu per titik+radius,
satu reverse geocode Nominatim lewat geopy, User-Agent jelas,
hasil di-cache ke file. Atribusi: (c) OpenStreetMap contributors.

Pakai:
  osm_detail.py LAT LNG [--radius-m 1000] [--cache-dir DIR] [--json]
"""
import argparse
import hashlib
import json
import math
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

USER_AGENT = "doyi-cari-ide-bisnis-lokasi/1.0 (riset pribadi pemilik; satu query per titik)"
OVERPASS_URL = "https://overpass-api.de/api/interpreter"
ATTRIBUTION = "© OpenStreetMap contributors"


def haversine_m(lat1, lng1, lat2, lng2):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def seg_dist_m(lat, lng, a, b):
    """Jarak titik ke segmen a-b, proyeksi lokal meter."""
    kx = 111320.0 * math.cos(math.radians(lat))
    ky = 110540.0
    px, py = lng * kx, lat * ky
    ax, ay = a[1] * kx, a[0] * ky
    bx, by = b[1] * kx, b[0] * ky
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def point_in_polygon(lat, lng, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        y1, x1 = poly[i]
        y2, x2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = x1 + (lat - y1) * (x2 - x1) / (y2 - y1)
            if lng < xin:
                inside = not inside
    return inside


def reverse_geocode(lat, lng, cache_dir=None):
    """Reverse geocode Nominatim lewat geopy. Satu permintaan, di-cache."""
    cache_path = None
    if cache_dir:
        key = hashlib.sha256(f"rev:{lat:.7f},{lng:.7f}".encode()).hexdigest()[:16]
        cache_path = os.path.join(cache_dir, f"nominatim-{key}.json")
        if os.path.exists(cache_path):
            with open(cache_path, encoding="utf-8") as f:
                return json.load(f)
    try:
        from geopy.geocoders import Nominatim
    except ImportError:
        return {"error": "geopy tidak tersedia di python ini; pakai venv skill"}
    try:
        geo = Nominatim(user_agent=USER_AGENT, timeout=10)
        loc = geo.reverse((lat, lng), language="id", addressdetails=True, zoom=18)
        if loc is None:
            return {"error": "Nominatim tidak mengembalikan alamat"}
        out = {
            "alamat": loc.address,
            "detail": loc.raw.get("address", {}),
            "osm_type": loc.raw.get("osm_type"),
            "osm_id": loc.raw.get("osm_id"),
            "sumber": "OSM Nominatim via geopy",
        }
        if cache_path:
            os.makedirs(cache_dir, exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump(out, f, ensure_ascii=False)
        return out
    except Exception as e:  # jaringan/timeout: laporkan, jangan karang
        return {"error": f"reverse geocode gagal: {e}"}


def overpass_query(lat, lng, radius_m):
    a = f"(around:{radius_m},{lat},{lng})"
    return f"""[out:json][timeout:25];
(
  way[highway]{a};
  way[landuse]{a};
  way[amenity]{a};
  way[shop]{a};
  way[leisure]{a};
  way[building][name]{a};
)->.w;
(
  node[amenity]{a};
  node[shop]{a};
  node[leisure]{a};
  node[tourism]{a};
  node[office]{a};
  node[healthcare]{a};
  node[public_transport]{a};
  node[railway]{a};
  node(w.w);
);
out body;
.w out body;
"""


def fetch_overpass(lat, lng, radius_m, cache_dir):
    key = hashlib.sha256(f"{lat:.7f},{lng:.7f},{radius_m}".encode()).hexdigest()[:16]
    cache_path = os.path.join(cache_dir, f"osm-{key}.json")
    if os.path.exists(cache_path):
        with open(cache_path, encoding="utf-8") as f:
            data = json.load(f)
        data["_cache"] = cache_path
        return data
    q = overpass_query(lat, lng, radius_m)
    req = urllib.request.Request(
        OVERPASS_URL,
        data=urllib.parse.urlencode({"data": q}).encode(),
        headers={"User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = json.loads(resp.read().decode("utf-8"))
    os.makedirs(cache_dir, exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(raw, f, ensure_ascii=False)
    raw["_cache"] = cache_path
    return raw


def analyze(lat, lng, radius_m, raw):
    elements = raw.get("elements", [])
    nodes = {}
    ways = []
    poi_nodes = []
    for el in elements:
        if el["type"] == "node":
            nodes[el["id"]] = (el["lat"], el["lon"])
            tags = el.get("tags") or {}
            if tags.get("name") and any(k in tags for k in
                    ("amenity", "shop", "leisure", "tourism", "office",
                     "healthcare", "public_transport", "railway")):
                poi_nodes.append(el)
        elif el["type"] == "way":
            ways.append(el)

    def way_coords(w):
        return [nodes[n] for n in w.get("nodes", []) if n in nodes]

    # Jalan: terdekat + daftar jalan bernama
    roads = []
    node_to_roads = {}
    for w in ways:
        tags = w.get("tags") or {}
        if "highway" not in tags:
            continue
        coords = way_coords(w)
        if len(coords) < 2:
            continue
        d = min(seg_dist_m(lat, lng, coords[i], coords[i + 1])
                for i in range(len(coords) - 1))
        roads.append({
            "nama": tags.get("name"),
            "kelas": tags.get("highway"),
            "jarak_m": round(d),
            "sumber": "OSM",
        })
        for n in w.get("nodes", []):
            node_to_roads.setdefault(n, set()).add(
                (tags.get("name") or "", tags.get("highway")))
    roads.sort(key=lambda r: r["jarak_m"])
    named_roads = {}
    for r in roads:
        if r["nama"] and r["nama"] not in named_roads:
            named_roads[r["nama"]] = r
    nearest_road = roads[0] if roads else None

    # Persimpangan: node dipakai >=2 jalan bernama/kelas berbeda
    intersections = []
    for nid, roadset in node_to_roads.items():
        names = {n for n, _ in roadset if n}
        if len(roadset) >= 2 and len(names) >= 2 and nid in nodes:
            clat, clng = nodes[nid]
            intersections.append({
                "jalan": sorted(names),
                "lat": clat, "lng": clng,
                "jarak_m": round(haversine_m(lat, lng, clat, clng)),
                "sumber": "OSM",
            })
    intersections.sort(key=lambda x: x["jarak_m"])
    # dedupe persimpangan berdekatan dengan pasangan jalan sama
    dedup = []
    for it in intersections:
        if any(it["jalan"] == d["jalan"] and
               haversine_m(it["lat"], it["lng"], d["lat"], d["lng"]) < 30
               for d in dedup):
            continue
        dedup.append(it)

    # Landuse: yang memuat titik + terdekat
    landuses = []
    for w in ways:
        tags = w.get("tags") or {}
        if "landuse" not in tags:
            continue
        coords = way_coords(w)
        if len(coords) < 3:
            continue
        contains = point_in_polygon(lat, lng, coords)
        d = 0 if contains else min(
            seg_dist_m(lat, lng, coords[i], coords[(i + 1) % len(coords)])
            for i in range(len(coords)))
        landuses.append({
            "landuse": tags.get("landuse"),
            "nama": tags.get("name"),
            "memuat_titik": contains,
            "jarak_m": round(d),
            "sumber": "OSM",
        })
    landuses.sort(key=lambda x: (not x["memuat_titik"], x["jarak_m"]))

    # POI bernama: node + way ber-nama
    pois = []
    for el in poi_nodes:
        tags = el.get("tags") or {}
        cat = next((f"{k}={tags[k]}" for k in
                    ("amenity", "shop", "leisure", "tourism", "office",
                     "healthcare", "public_transport", "railway")
                    if k in tags), "")
        pois.append({
            "nama": tags.get("name"), "kategori": cat,
            "lat": el["lat"], "lng": el["lon"],
            "jarak_m": round(haversine_m(lat, lng, el["lat"], el["lon"])),
            "sumber": "OSM",
        })
    for w in ways:
        tags = w.get("tags") or {}
        if not tags.get("name"):
            continue
        cat = next((f"{k}={tags[k]}" for k in
                    ("amenity", "shop", "leisure", "building") if k in tags), "")
        if not cat:
            continue
        coords = way_coords(w)
        if not coords:
            continue
        clat = sum(c[0] for c in coords) / len(coords)
        clng = sum(c[1] for c in coords) / len(coords)
        pois.append({
            "nama": tags.get("name"), "kategori": cat,
            "lat": round(clat, 7), "lng": round(clng, 7),
            "jarak_m": round(haversine_m(lat, lng, clat, clng)),
            "sumber": "OSM",
        })
    # dedupe nama sama, ambil terdekat
    by_name = {}
    for p in sorted(pois, key=lambda x: x["jarak_m"]):
        by_name.setdefault(p["nama"].strip().lower(), p)
    pois = sorted(by_name.values(), key=lambda x: x["jarak_m"])

    return {
        "jalan_terdekat": nearest_road,
        "jalan_bernama": sorted(named_roads.values(), key=lambda r: r["jarak_m"])[:20],
        "persimpangan_terdekat": dedup[:10],
        "landuse": landuses[:10],
        "poi_bernama": pois[:40],
        "jumlah_elemen_osm": len(elements),
        "catatan": "Yang tidak muncul berarti tidak terpetakan di OSM, bukan berarti tidak ada.",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lat", type=float)
    ap.add_argument("lng", type=float)
    ap.add_argument("--radius-m", type=int, default=1000)
    ap.add_argument("--cache-dir", default=os.path.expanduser(
        "~/.cache/cari-ide-bisnis-lokasi/osm"))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    result = {
        "titik": {"lat": args.lat, "lng": args.lng, "radius_m": args.radius_m},
        "dibaca": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "atribusi": ATTRIBUTION,
        "reverse_geocode": reverse_geocode(args.lat, args.lng, args.cache_dir),
    }
    try:
        raw = fetch_overpass(args.lat, args.lng, args.radius_m, args.cache_dir)
        result["cache"] = raw.pop("_cache", None)
        result.update(analyze(args.lat, args.lng, args.radius_m, raw))
    except Exception as e:
        result["error_overpass"] = f"Overpass gagal: {e}"

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return
    rg = result["reverse_geocode"]
    print(f"Reverse geocode [OSM]: {rg.get('alamat', rg.get('error'))}")
    jr = result.get("jalan_terdekat")
    if jr:
        print(f"Jalan terdekat [OSM]: {jr['nama'] or '(tanpa nama)'} "
              f"kelas {jr['kelas']}, {jr['jarak_m']} m")
    for lu in result.get("landuse", [])[:3]:
        print(f"Landuse [OSM]: {lu['landuse']} {lu['nama'] or ''} "
              f"memuat_titik={lu['memuat_titik']} jarak {lu['jarak_m']} m")
    for it in result.get("persimpangan_terdekat", [])[:5]:
        print(f"Persimpangan [OSM]: {' x '.join(it['jalan'])} — {it['jarak_m']} m")
    for p in result.get("poi_bernama", [])[:20]:
        print(f"POI [OSM]: {p['nama']} ({p['kategori']}) — {p['jarak_m']} m")
    print(result.get("catatan", ""))
    print(ATTRIBUTION)


if __name__ == "__main__":
    main()
