#!/usr/bin/env python3
"""Klaster dan kepadatan pesaing/jangkar dari koordinat Google Maps/tool.

Script orisinal asisten (clean-room). Konsep umum DBSCAN haversine dan
kepadatan cincin dipelajari dari repo publik berlisensi MIT/Apache-2.0
(devMohamedA1i/cluster-dbscan, iikw-qw/delivery-geo-clustering) tanpa
menyalin kode. DBSCAN diimplementasikan sendiri dengan stdlib.

Pakai: python klaster_pesaing.py input.json [--eps-m 250] [--min-sampel 2]

Input mengikuti format skill: titik {lat,lng}, tempat_terverifikasi[]
dengan observasi[] berkoordinat, atau jangkar[]/pesaing[] berkoordinat.
Tempat berperan KONFLIK dikeluarkan dari klaster dan dilaporkan terpisah.
Jarak selalu garis lurus haversine; bukan jarak tempuh jalan.
"""
import json
import math
import sys

R_BUMI_M = 6371008.8


def haversine_m(lat1, lng1, lat2, lng2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lng2 - lng1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R_BUMI_M * math.asin(math.sqrt(a))


def ambil_tempat(data):
    tempat, konflik = [], []
    for t in data.get("tempat_terverifikasi", []):
        obs = next((o for o in t.get("observasi", [])
                    if o.get("lat") is not None and o.get("lng") is not None), None)
        if not obs:
            continue
        item = {"nama": t.get("nama") or obs.get("nama"),
                "peran": t.get("peran", ""),
                "lat": float(obs["lat"]), "lng": float(obs["lng"])}
        (konflik if "KONFLIK" in item["peran"].upper() else tempat).append(item)
    for kunci in ("jangkar", "pesaing"):
        for t in data.get(kunci, []):
            if t.get("lat") is not None and t.get("lng") is not None:
                tempat.append({"nama": t.get("nama"), "peran": kunci,
                               "lat": float(t["lat"]), "lng": float(t["lng"])})
    return tempat, konflik


def dbscan(tempat, eps_m, min_sampel):
    n = len(tempat)
    tetangga = [[j for j in range(n) if j != i and
                 haversine_m(tempat[i]["lat"], tempat[i]["lng"],
                             tempat[j]["lat"], tempat[j]["lng"]) <= eps_m]
                for i in range(n)]
    label = [None] * n
    klaster = 0
    for i in range(n):
        if label[i] is not None:
            continue
        if len(tetangga[i]) + 1 < min_sampel:
            label[i] = -1
            continue
        klaster += 1
        label[i] = klaster
        antre = list(tetangga[i])
        while antre:
            j = antre.pop()
            if label[j] == -1:
                label[j] = klaster
            if label[j] is not None:
                continue
            label[j] = klaster
            if len(tetangga[j]) + 1 >= min_sampel:
                antre.extend(k for k in tetangga[j] if label[k] is None)
    return label


def hull_luas_km2(tempat):
    """Luas convex hull titik dalam km2, proyeksi lokal sederhana."""
    if len(tempat) < 3:
        return None
    lat0 = sum(t["lat"] for t in tempat) / len(tempat)
    pts = sorted({(math.radians(t["lng"]) * R_BUMI_M * math.cos(math.radians(lat0)) / 1000,
                   math.radians(t["lat"]) * R_BUMI_M / 1000) for t in tempat})
    if len(pts) < 3:
        return None

    def silang(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    bawah, atas = [], []
    for p in pts:
        while len(bawah) >= 2 and silang(bawah[-2], bawah[-1], p) <= 0:
            bawah.pop()
        bawah.append(p)
    for p in reversed(pts):
        while len(atas) >= 2 and silang(atas[-2], atas[-1], p) <= 0:
            atas.pop()
        atas.append(p)
    hull = bawah[:-1] + atas[:-1]
    luas = abs(sum(hull[i][0] * hull[(i + 1) % len(hull)][1]
                   - hull[(i + 1) % len(hull)][0] * hull[i][1]
                   for i in range(len(hull)))) / 2
    return round(luas, 4)


def dbscan_sklearn(tempat, eps_m, min_sampel):
    """DBSCAN haversine scikit-learn bila tersedia; None bila tidak."""
    try:
        import numpy as np
        from sklearn.cluster import DBSCAN
    except Exception as e:
        return None, f"scikit-learn tidak tersedia ({type(e).__name__}), fallback DBSCAN stdlib orisinal"
    if not tempat:
        return [], "scikit-learn DBSCAN haversine"
    coords = np.radians([[t["lat"], t["lng"]] for t in tempat])
    model = DBSCAN(eps=eps_m / R_BUMI_M, min_samples=min_sampel,
                   metric="haversine").fit(coords)
    # Samakan penomoran dengan versi stdlib: -1 noise, klaster mulai 1.
    label = [int(x) + 1 if x >= 0 else -1 for x in model.labels_]
    return label, "scikit-learn DBSCAN metric=haversine"


def analisis(data, eps_m=250, min_sampel=2):
    titik = data["titik"]
    tempat, konflik = ambil_tempat(data)
    for t in tempat:
        t["jarak_m"] = round(haversine_m(titik["lat"], titik["lng"], t["lat"], t["lng"]))
    tempat.sort(key=lambda t: t["jarak_m"])
    cincin = {}
    for nama, lo, hi in [("0-250m", 0, 250), ("250-500m", 250, 500), ("500-1000m", 500, 1000)]:
        isi = [t for t in tempat if lo <= t["jarak_m"] < hi]
        luas = math.pi * (hi ** 2 - lo ** 2) / 1e6
        cincin[nama] = {"jumlah": len(isi),
                        "kepadatan_per_km2": round(len(isi) / luas, 2) if luas else None,
                        "tempat": [t["nama"] for t in isi]}
    label_stdlib = dbscan(tempat, eps_m, min_sampel) if tempat else []
    label_sk, mesin = dbscan_sklearn(tempat, eps_m, min_sampel)
    label = label_sk if label_sk is not None else label_stdlib
    sama = (label_sk == label_stdlib) if label_sk is not None else None
    klaster = {}
    for t, lab in zip(tempat, label):
        klaster.setdefault(lab, []).append(t["nama"])
    tetangga_terdekat = {}
    for i, t in enumerate(tempat):
        lain = [haversine_m(t["lat"], t["lng"], u["lat"], u["lng"])
                for j, u in enumerate(tempat) if j != i]
        tetangga_terdekat[t["nama"]] = round(min(lain)) if lain else None
    return {
        "titik": titik.get("nama"),
        "catatan_jarak": "garis lurus haversine, bukan jarak tempuh jalan",
        "tempat_dianalisis": tempat,
        "dikeluarkan_konflik": [t["nama"] for t in konflik],
        "cincin_catchment": cincin,
        "klaster_dbscan": {"eps_m": eps_m, "min_sampel": min_sampel,
                           "mesin": mesin,
                           "label_sklearn": label_sk,
                           "label_stdlib": label_stdlib,
                           "hasil_sama_dengan_stdlib": sama,
                           "klaster": {str(k): v for k, v in sorted(klaster.items())},
                           "catatan": "label -1 = titik menyendiri (noise), bukan berarti tidak penting"},
        "tetangga_terdekat_m": tetangga_terdekat,
        "luas_hull_km2": hull_luas_km2(tempat),
    }


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    eps = 250
    if "--eps-m" in sys.argv:
        eps = float(sys.argv[sys.argv.index("--eps-m") + 1])
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as f:
        data = json.load(f)
    print(json.dumps(analisis(data, eps_m=eps), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
