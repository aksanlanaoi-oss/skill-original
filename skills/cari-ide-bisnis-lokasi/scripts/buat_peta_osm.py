#!/usr/bin/env python3
"""Peta HTML Leaflet + tile OpenStreetMap gratis ber-atribusi.

Izin pemilik 2026-12-26: OSM diizinkan sebagai pelengkap Google Maps.
Marker: biru titik pemilik, hijau jangkar, merah pesaing, lingkaran
radius. Fallback tabel tautan Google Maps + sketsa SVG tetap dibuat
script buat_laporan.py.

Pakai: buat_peta_osm.py input.json keluaran.html
Input JSON: {"titik": {"lat","lng","nama"}, "radius_km": 1,
  "jangkar": [{"nama","lat","lng"}], "pesaing": [...]}
Tempat tanpa koordinat dilewati dan dilaporkan di stdout.
"""
import json
import os
import sys

TEMPLATE = """<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<title>Peta titik — OpenStreetMap</title>
__LEAFLET_CSS__
<style>body{margin:0;font-family:sans-serif}#map{height:92vh}
#info{padding:8px 12px;font-size:14px}</style></head>
<body><div id="info">__INFO__</div><div id="map"></div>
__LEAFLET_JS__
<script>
var titik = __TITIK__;
var map = L.map('map').setView([titik.lat, titik.lng], 15);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 19,
  attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
}).addTo(map);
function ikon(warna){return L.divIcon({className:'',html:
 '<div style="background:'+warna+';width:14px;height:14px;border-radius:50%;border:2px solid #fff;box-shadow:0 0 3px #000"></div>',
 iconSize:[14,14],iconAnchor:[7,7]});}
L.marker([titik.lat,titik.lng],{icon:ikon('#2563eb')}).addTo(map)
 .bindPopup('<b>Titik pemilik</b><br>'+titik.nama).openPopup();
L.circle([titik.lat,titik.lng],{radius:__RADIUS_M__,color:'#2563eb',weight:1,fillOpacity:0.05}).addTo(map);
__MARKERS__
</script></body></html>
"""


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    titik = data["titik"]
    radius_m = int(float(data.get("radius_km", 1)) * 1000)
    markers = []
    skipped = []
    for grup, warna in (("jangkar", "#16a34a"), ("pesaing", "#dc2626")):
        for p in data.get(grup, []):
            if p.get("lat") is None or p.get("lng") is None:
                skipped.append(p.get("nama", "?"))
                continue
            nama = str(p.get("nama", "")).replace("'", "\\'")
            markers.append(
                f"L.marker([{p['lat']},{p['lng']}],{{icon:ikon('{warna}')}})"
                f".addTo(map).bindPopup('<b>{nama}</b><br>{grup}');")
    info = (f"Titik: {titik.get('nama','')} — radius {radius_m} m — "
            f"biru titik, hijau jangkar, merah pesaing — "
            f"© OpenStreetMap contributors")
    html = (TEMPLATE
            .replace("__INFO__", info)
            .replace("__TITIK__", json.dumps(
                {"lat": titik["lat"], "lng": titik["lng"],
                 "nama": titik.get("nama", "")}, ensure_ascii=False))
            .replace("__RADIUS_M__", str(radius_m))
            .replace("__MARKERS__", "\n".join(markers)))
    # Leaflet lokal dari folder node skill bila ada, agar peta tidak
    # bergantung CDN; tile OSM tetap daring ber-atribusi.
    node = os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), "node", "node_modules", "leaflet", "dist")
    css_path = os.path.join(node, "leaflet.css")
    js_path = os.path.join(node, "leaflet.js")
    if os.path.exists(css_path) and os.path.exists(js_path):
        with open(css_path, encoding="utf-8") as f:
            css = "<style>" + f.read() + "</style>"
        with open(js_path, encoding="utf-8") as f:
            js = "<script>" + f.read() + "</script>"
        sumber_leaflet = "Leaflet lokal tertanam (node skill)"
    else:
        css = ('<link rel="stylesheet" '
               'href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">')
        js = '<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>'
        sumber_leaflet = "Leaflet CDN (fallback, node skill belum terinstall)"
    html = html.replace("__LEAFLET_CSS__", css).replace("__LEAFLET_JS__", js)
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Peta OSM ditulis: {sys.argv[2]} "
          f"({len(markers)} marker, dilewati tanpa koordinat: {skipped}, "
          f"{sumber_leaflet})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
