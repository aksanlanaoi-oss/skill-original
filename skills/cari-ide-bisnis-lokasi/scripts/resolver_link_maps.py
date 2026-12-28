#!/usr/bin/env python3
"""Resolver link Google Maps -> nama tempat, alamat, koordinat.

Pakai: python3 resolver_link_maps.py "https://maps.app.goo.gl/..." [--json]

Mengikuti redirect HTTP secara aman (hanya host google/maps yang dikenal,
maksimal 10 lompatan) lalu mengekstrak dari URL akhir:
- nama/alamat dari segmen /maps/place/<nama>/
- koordinat dari pola !3d<lat>!4d<lng> (titik tempat, diprioritaskan),
  @<lat>,<lng> (pusat peta), parameter q=, ll=, center=, destination=
Koordinat TIDAK pernah ditebak. Bila tidak terbaca, hasil menyatakan
persis apa yang terbaca dan alur berikutnya adalah membuka link di
browser langsung lalu membaca URL akhir, atau meminta nama tempat ke
pemilik. Stdlib saja, tanpa API key.
"""
import json
import re
import sys
import urllib.parse
import urllib.request

HOST_DIIZINKAN = (
    "maps.app.goo.gl", "goo.gl", "maps.google.com", "www.google.com",
    "google.com", "www.google.co.id", "google.co.id", "maps.google.co.id",
)
UA = "cari-ide-bisnis-lokasi/2.0 (skill riset lokasi pemilik; stdlib urllib)"


class _TanpaRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _host_ok(url):
    host = urllib.parse.urlparse(url).hostname or ""
    return host in HOST_DIIZINKAN or host.endswith(".google.com") or host.endswith(".google.co.id")


def ikuti_redirect(url, maks=10):
    """Ikuti rantai redirect, kembalikan (url_akhir, rantai)."""
    rantai = [url]
    opener = urllib.request.build_opener(_TanpaRedirect)
    sekarang = url
    for _ in range(maks):
        if not _host_ok(sekarang):
            raise ValueError(f"host tidak dikenal, berhenti demi keamanan: {sekarang}")
        req = urllib.request.Request(sekarang, method="HEAD",
                                     headers={"User-Agent": UA})
        try:
            with opener.open(req, timeout=30) as resp:
                return sekarang, rantai, resp.status
        except urllib.error.HTTPError as e:
            lokasi = e.headers.get("Location")
            if e.code in (301, 302, 303, 307, 308) and lokasi:
                sekarang = urllib.parse.urljoin(sekarang, lokasi)
                rantai.append(sekarang)
                continue
            if e.code == 405:  # HEAD ditolak, coba GET sekali
                req = urllib.request.Request(sekarang, headers={"User-Agent": UA})
                try:
                    with opener.open(req, timeout=30) as resp:
                        resp.read(2048)
                        return sekarang, rantai, resp.status
                except urllib.error.HTTPError as e2:
                    lokasi = e2.headers.get("Location")
                    if e2.code in (301, 302, 303, 307, 308) and lokasi:
                        sekarang = urllib.parse.urljoin(sekarang, lokasi)
                        rantai.append(sekarang)
                        continue
                    raise
            raise
    raise ValueError("rantai redirect melebihi batas 10 lompatan")


def _koordinat_valid(lat, lng):
    return -90 <= lat <= 90 and -180 <= lng <= 180 and not (lat == 0 and lng == 0)


def ekstrak(url):
    """Ekstrak nama tempat, place_id, plus code, koordinat dari URL Maps.

    Pola tambahan orisinal: query_place_id=, segmen data !1s<place_id>,
    dan plus code (open location code) di parameter q/query. Plus code
    hanya dicatat sebagai petunjuk, tidak didekode jadi koordinat palsu.
    """
    hasil = {"nama_tempat": None, "lat": None, "lng": None, "sumber_koordinat": None,
             "place_id": None, "plus_code": None}
    qs_awal = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    if qs_awal.get("query_place_id"):
        hasil["place_id"] = qs_awal["query_place_id"][0]
    m = re.search(r"!1s(0x[0-9a-fA-F]+:0x[0-9a-fA-F]+)", url)
    if m and not hasil["place_id"]:
        hasil["place_id"] = m.group(1)
    for kunci in ("q", "query"):
        for nilai in qs_awal.get(kunci, []):
            m = re.search(r"\b([23456789CFGHJMPQRVWX]{4,8}\+[23456789CFGHJMPQRVWX]{2,3})\b",
                          nilai.upper())
            if m:
                hasil["plus_code"] = m.group(1)
    m = re.search(r"/maps/place/([^/]+)/", url)
    if m:
        hasil["nama_tempat"] = urllib.parse.unquote_plus(m.group(1)).strip()
    # 1) pola data titik tempat !3d lat !4d lng -- paling persis
    m = re.search(r"!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)", url)
    if m and _koordinat_valid(float(m.group(1)), float(m.group(2))):
        hasil.update(lat=float(m.group(1)), lng=float(m.group(2)),
                     sumber_koordinat="parameter data !3d/!4d URL akhir (titik tempat)")
        return hasil
    # 2) @lat,lng -- pusat tampilan peta, biasanya dekat titik
    m = re.search(r"@(-?\d+\.\d+),(-?\d+\.\d+)", url)
    if m and _koordinat_valid(float(m.group(1)), float(m.group(2))):
        hasil.update(lat=float(m.group(1)), lng=float(m.group(2)),
                     sumber_koordinat="pusat peta @lat,lng URL akhir")
        return hasil
    # 3) parameter query q/ll/center/destination berisi lat,lng
    qs = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    for kunci in ("q", "ll", "center", "destination", "query"):
        for nilai in qs.get(kunci, []):
            m = re.fullmatch(r"\s*(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)\s*", nilai)
            if m and _koordinat_valid(float(m.group(1)), float(m.group(2))):
                hasil.update(lat=float(m.group(1)), lng=float(m.group(2)),
                             sumber_koordinat=f"parameter {kunci}= URL akhir")
                return hasil
            if kunci in ("q", "query") and nilai.strip() and not hasil["nama_tempat"]:
                hasil["nama_tempat"] = nilai.strip()
    return hasil


def resolve(url):
    url_akhir, rantai, status = ikuti_redirect(url)
    data = ekstrak(url_akhir)
    # nama kadang hanya ada di URL antara; cari di seluruh rantai
    if not data["nama_tempat"] or data["lat"] is None:
        for u in rantai:
            d = ekstrak(u)
            if not data["nama_tempat"] and d["nama_tempat"]:
                data["nama_tempat"] = d["nama_tempat"]
            if data["lat"] is None and d["lat"] is not None:
                data.update(lat=d["lat"], lng=d["lng"],
                            sumber_koordinat=d["sumber_koordinat"])
    data.update(url_awal=url, url_akhir=url_akhir, lompatan=len(rantai) - 1,
                status_http_akhir=status,
                teridentifikasi=data["lat"] is not None)
    if not data["teridentifikasi"]:
        data["langkah_berikutnya"] = (
            "Koordinat tidak terbaca dari redirect HTTP. Buka link di browser "
            "langsung dan baca URL akhir/titiknya; bila tetap gagal, minta "
            "nama tempat atau alamat ke pemilik. Jangan menebak koordinat.")
    return data


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    if not args:
        print(__doc__)
        return 2
    try:
        data = resolve(args[0])
    except Exception as e:  # jujur: laporkan kegagalan persisnya
        print(json.dumps({"teridentifikasi": False, "galat": str(e),
                          "langkah_berikutnya": "Buka link di browser langsung; "
                          "bila tetap gagal minta nama tempat ke pemilik."},
                         ensure_ascii=False, indent=2))
        return 1
    if "--json" in sys.argv:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(f"Nama tempat : {data['nama_tempat'] or '(tidak terbaca)'}")
        if data["lat"] is not None:
            print(f"Koordinat   : {data['lat']}, {data['lng']} ({data['sumber_koordinat']})")
        else:
            print("Koordinat   : TIDAK terbaca — jangan ditebak")
            print(data["langkah_berikutnya"])
        print(f"URL akhir   : {data['url_akhir']}")
    return 0 if data["teridentifikasi"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
