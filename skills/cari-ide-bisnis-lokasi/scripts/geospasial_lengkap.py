#!/usr/bin/env python3
"""Analisis geospasial lengkap: shapely/geopandas catchment + grid H3.

Pakai venv skill: ~/workspace/cari-ide-bisnis-venv/bin/python
  geospasial_lengkap.py input.json
Menghitung buffer catchment 250/500/1000 m dalam proyeksi UTM lokal
(point-in-polygon shapely), luas convex hull area layanan, dan
kepadatan grid heksagon H3 resolusi 9 dan 10. Bila shapely/geopandas/
h3 tidak tersedia, keluar dengan pesan fallback jelas dan arahkan ke
klaster_pesaing.py stdlib. Jarak tetap garis lurus, bukan tempuh jalan.
Data tempat dari Google Maps/tool; OSM pelengkap berlabel sumber.
"""
import json
import sys

from klaster_pesaing import ambil_tempat, haversine_m


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    try:
        import geopandas as gpd
        import h3
        from shapely.geometry import MultiPoint, Point
    except Exception as e:
        print(json.dumps({
            "fallback": f"dependensi geospasial tidak tersedia ({type(e).__name__}: {e})",
            "arah": "jalankan dengan ~/workspace/cari-ide-bisnis-venv/bin/python "
                    "atau pakai klaster_pesaing.py stdlib"}, ensure_ascii=False))
        return 0
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    titik = data["titik"]
    tempat, konflik = ambil_tempat(data)
    for t in tempat:
        t["jarak_m"] = round(haversine_m(titik["lat"], titik["lng"], t["lat"], t["lng"]))
    gdf = gpd.GeoDataFrame(
        tempat,
        geometry=[Point(t["lng"], t["lat"]) for t in tempat],
        crs="EPSG:4326")
    utm = gdf.estimate_utm_crs()
    gdf_utm = gdf.to_crs(utm)
    pusat = gpd.GeoSeries([Point(titik["lng"], titik["lat"])],
                          crs="EPSG:4326").to_crs(utm).iloc[0]
    catchment = {}
    for r in (250, 500, 1000):
        poligon = pusat.buffer(r)
        di_dalam = [t["nama"] for t, geom in zip(tempat, gdf_utm.geometry)
                    if poligon.contains(geom)]
        catchment[f"{r}m"] = {
            "jumlah": len(di_dalam),
            "luas_km2": round(poligon.area / 1e6, 4),
            "kepadatan_per_km2": round(len(di_dalam) / (poligon.area / 1e6), 2),
            "tempat": di_dalam}
    hull = MultiPoint(list(gdf_utm.geometry)).convex_hull if len(tempat) >= 3 else None
    grid = {}
    for res in (9, 10):
        sel = {}
        for t in tempat:
            c = h3.latlng_to_cell(t["lat"], t["lng"], res)
            sel.setdefault(c, []).append(t["nama"])
        grid[f"h3_res{res}"] = {
            "jumlah_sel_terisi": len(sel),
            "sel": {c: {"jumlah": len(v), "tempat": v} for c, v in sorted(sel.items())},
            "sel_titik": h3.latlng_to_cell(titik["lat"], titik["lng"], res)}
    print(json.dumps({
        "titik": titik.get("nama"),
        "mesin": f"geopandas {gpd.__version__} + shapely + h3 {h3.__version__}, proyeksi {utm}",
        "catatan_jarak": "buffer proyeksi UTM garis lurus, bukan jarak tempuh jalan",
        "catchment_buffer": catchment,
        "luas_hull_area_layanan_km2": round(hull.area / 1e6, 4) if hull else None,
        "grid_h3": grid,
        "dikeluarkan_konflik": [t["nama"] for t in konflik],
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
