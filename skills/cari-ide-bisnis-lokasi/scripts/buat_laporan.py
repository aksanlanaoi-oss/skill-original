#!/usr/bin/env python3
"""Buat laporan markdown + tabel/tautan Google Maps + sketsa SVG offline.

Pakai: python3 buat_laporan.py input.json folder_keluaran

Data lokasi dari Google Maps (link pemilik) dan tool tempat. Koreksi
pemilik 2026-12-26: OpenStreetMap diizinkan sebagai pelengkap Google Maps; lihat scripts/osm_detail.py.
Peta hasil berupa tautan Google Maps per titik/tempat + tabel jarak;
sketsa SVG titik relatif adalah fallback offline tanpa tile.
"""
import html
import json
import math
import os
import sys

from ide_core import katalog_13, rencana_riset, rupiah, saring


def popup(tempat, jarak_km):
    baris = [f"<b>{html.escape(tempat['nama'])}</b>",
             html.escape(str(tempat.get("jenis") or tempat.get("kategori") or "-")),
             f"jarak {jarak_km} km dari titik"]
    if tempat.get("jam_buka"):
        baris.append("jam buka: " + html.escape(str(tempat["jam_buka"])))
    if tempat.get("rating"):
        baris.append("rating: " + html.escape(str(tempat["rating"])))
    return "<br>".join(baris)


def tautan_google_maps(lat, lng):
    return f"https://www.google.com/maps/search/?api=1&query={lat},{lng}"


def tabel_tautan_html(masukan, hasil):
    titik = masukan["titik"]
    baris = [f"<tr><td>Titik pemilik</td><td>{html.escape(titik.get('nama','-'))}</td>"
             f"<td>0 km</td><td><a href=\"{tautan_google_maps(titik['lat'], titik['lng'])}\">Google Maps</a></td></tr>"]
    for j in hasil["jangkar_radius"]:
        baris.append(f"<tr><td>Jangkar: {html.escape(str(j.get('jenis','-')))}</td>"
                     f"<td>{html.escape(j['nama'])}</td><td>{j['jarak_km']} km</td>"
                     f"<td><a href=\"{tautan_google_maps(j['lat'], j['lng'])}\">Google Maps</a></td></tr>")
    for q in hasil["pesaing_radius"]:
        baris.append(f"<tr><td>Pesaing: {html.escape(str(q.get('kategori','-')))}</td>"
                     f"<td>{html.escape(q['nama'])}</td><td>{q['jarak_km']} km</td>"
                     f"<td><a href=\"{tautan_google_maps(q['lat'], q['lng'])}\">Google Maps</a></td></tr>")
    return ("<!DOCTYPE html>\n<html lang=\"id\"><head><meta charset=\"utf-8\">"
            f"<title>Titik dan tautan Google Maps — {html.escape(titik.get('nama','titik'))}</title>"
            "<style>body{font-family:sans-serif;margin:12px}table{border-collapse:collapse}"
            "td,th{border:1px solid #ccc;padding:6px 10px}</style></head><body>"
            "<h2>Titik, jangkar, pesaing — tautan Google Maps</h2>"
            "<p>Data dari Google Maps (link pemilik) dan tool tempat. "
            "Jarak haversine dari titik pemilik.</p>"
            "<table><tr><th>Jenis</th><th>Nama</th><th>Jarak</th><th>Peta</th></tr>"
            + "".join(baris) + "</table></body></html>\n")


def sketsa_svg(masukan, hasil):
    """Sketsa offline titik relatif, tanpa tile peta."""
    titik = masukan["titik"]
    radius = masukan.get("radius_km", 1.0)
    ukuran, tengah = 640, 320
    skala = (tengah - 30) / radius  # piksel per km

    def xy(lat, lng):
        dx = (lng - titik["lng"]) * 111.32 * math.cos(math.radians(titik["lat"]))
        dy = (lat - titik["lat"]) * 110.57
        return tengah + dx * skala, tengah - dy * skala

    label = "DATA CONTOH" if masukan.get("contoh") else "data pemilik"
    bagian = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran + 70}" '
        f'viewBox="0 0 {ukuran} {ukuran + 70}" font-family="sans-serif">',
        f'<rect width="{ukuran}" height="{ukuran + 70}" fill="#f6f8fa"/>',
        f'<text x="16" y="28" font-size="17" font-weight="bold">Sketsa offline titik relatif ({label})</text>',
        '<text x="16" y="50" font-size="13">Sketsa titik relatif offline. Untuk peta asli buka tautan Google Maps di laporan.</text>',
        f'<circle cx="{tengah}" cy="{tengah + 40}" r="{radius * skala}" fill="none" stroke="#0969da" stroke-width="2"/>',
    ]
    for j in hasil["jangkar_radius"]:
        x, y = xy(j["lat"], j["lng"])
        bagian.append(f'<circle cx="{x:.0f}" cy="{y + 40:.0f}" r="8" fill="#1a7f37"/>'
                      f'<text x="{x + 11:.0f}" y="{y + 44:.0f}" font-size="12">{html.escape(j["nama"])} {j["jarak_km"]} km</text>')
    for p in hasil["pesaing_radius"]:
        x, y = xy(p["lat"], p["lng"])
        bagian.append(f'<rect x="{x - 7:.0f}" y="{y + 33:.0f}" width="14" height="14" fill="#cf222e"/>'
                      f'<text x="{x + 11:.0f}" y="{y + 44:.0f}" font-size="12">{html.escape(p["nama"])} {p["jarak_km"]} km</text>')
    bagian.append(f'<circle cx="{tengah}" cy="{tengah + 40}" r="10" fill="#0969da"/>'
                  f'<text x="{tengah + 14}" y="{tengah + 44}" font-size="13" font-weight="bold">'
                  f'{html.escape(titik.get("nama", "Titik pemilik"))}</text>')
    bagian.append(f'<text x="16" y="{ukuran + 58}" font-size="12">Biru titik pemilik, hijau jangkar, '
                  f'merah pesaing, lingkaran radius {radius} km. Utara ke atas.</text>')
    bagian.append("</svg>")
    return "\n".join(bagian)


def laporan_md(masukan, hasil):
    katalog_13()
    titik = masukan["titik"]
    baris = []
    judul = "CONTOH — " if masukan.get("contoh") else ""
    baris.append(f"# {judul}Laporan Ide Bisnis Berdasarkan Budget dan Lokasi")
    baris.append("")
    if masukan.get("contoh"):
        baris.append("> Data contoh berlabel contoh, bukan lokasi nyata dan bukan data pasar.")
        baris.append("")
    baris.append(f"- Budget maksimal: **{rupiah(masukan['budget_rupiah'])}**")
    baris.append(f"- Titik: **{titik.get('nama', '-')}** ({titik['lat']}, {titik['lng']})")
    baris.append(f"- Radius: {masukan.get('radius_km', 1.0)} km | Jenis tempat: {masukan.get('jenis_tempat', '-')}"
                 f" | Waktu: {masukan.get('waktu_jam_per_hari', '-')} jam/hari")
    baris.append(f"- Jangkar dalam radius: {len(hasil['jangkar_radius'])} | "
                 f"Pesaing dalam radius: {len(hasil['pesaing_radius'])}")
    baris.append("")
    baris.append("Semua angka modal, margin, dan harga adalah **estimasi berlabel** untuk "
                 "penyaringan awal, bukan janji pendapatan. Verifikasi harga dan sewa lokal "
                 "sebelum keputusan.")
    baris.append("")
    detail = masukan.get("detail_jalan") or {}
    if detail:
        baris.append("## Detail titik jalan (Google Maps + tool tempat)")
        baris.append("")
        for kunci, label in (("jalan_titik", "Jalan titik berada"),
                             ("karakter", "Karakter titik"),
                             ("akses", "Akses dan arus"),
                             ("celah", "Celah kebutuhan")):
            if detail.get(kunci):
                baris.append(f"- {label}: {detail[kunci]}")
        for b in detail.get("baris_bukti", []):
            baris.append(f"- Bukti: {b}")
        baris.append("")
    if hasil["jangkar_radius"] or hasil["pesaing_radius"]:
        baris.append("## Jangkar dan pesaing nyata dalam radius")
        baris.append("")
        baris.append("| Jenis | Nama | Alamat | Jarak | Google Maps |")
        baris.append("|---|---|---|---:|---|")
        for j in hasil["jangkar_radius"]:
            baris.append(f"| jangkar {j.get('jenis','-')} | {j['nama']} | {j.get('alamat','-')} | "
                         f"{j['jarak_km']} km | [buka]({tautan_google_maps(j['lat'], j['lng'])}) |")
        for q in hasil["pesaing_radius"]:
            baris.append(f"| pesaing {q.get('kategori','-')} | {q['nama']} | {q.get('alamat','-')} | "
                         f"{q['jarak_km']} km | [buka]({tautan_google_maps(q['lat'], q['lng'])}) |")
        baris.append("")
    if hasil["lolos"]:
        utama = hasil["lolos"][0]
        ide = utama["ide"]
        baris.append(f"## Rekomendasi utama: {ide['nama']} — skor {utama['nilai']['skor_total']}/30")
        baris.append("")
        r = utama["nilai"]["rincian"]
        baris.append("| Kriteria | Skor /5 |")
        baris.append("|---|---:|")
        for nama, nilai in r.items():
            baris.append(f"| {nama.replace('_', ' ')} | {nilai} |")
        baris.append("")
        baris.append(f"- Modal estimasi: {rupiah(ide['modal_min'])}-{rupiah(ide['modal_max'])}; "
                     f"biaya tetap {rupiah(ide['biaya_tetap_bulan'])}/bulan")
        baris.append(f"- Jangkar cocok: {', '.join(utama['nilai']['jangkar_cocok']) or 'belum ada bukti'}; "
                     f"pesaing sejenis dalam radius: {utama['nilai']['jumlah_pesaing_radius']}")
        baris.append(f"- Jam ramai cocok: {ide['jam_ramai']}")
        baris.append(f"- Impas: **{utama['impas']['pembeli_per_hari_bulat']} pembeli/hari**. "
                     f"Aritmetika: {utama['impas']['rumus']}")
        baris.append("- Sensitivitas harga: " + "; ".join(
            f"harga {rupiah(s['harga'])} impas {s['pembeli_impas_per_hari']}/hari"
            for s in utama["sensitivitas"]))
        baris.append(f"- Uji kecil termurah: {ide['uji_termurah']}")
        baris.append(f"- Prediksi uji 7 hari (target uji, bukan janji): capai rata-rata "
                     f"{utama['impas']['pembeli_per_hari_bulat']} transaksi/hari pada 3 hari terakhir; "
                     f"bila di bawah separuhnya, berhenti dan ganti titik/ide sebelum modal besar keluar.")
        baris.append(f"- Izin/sewa yang wajib dicek: {ide['izin']}")
        baris.append("")
        if len(hasil["lolos"]) > 1:
            cad = hasil["lolos"][1]
            baris.append(f"## Cadangan: {cad['ide']['nama']} — skor {cad['nilai']['skor_total']}/30, "
                         f"impas {cad['impas']['pembeli_per_hari_bulat']} pembeli/hari")
            baris.append("")
    baris.append("## Semua ide lolos saringan")
    baris.append("")
    baris.append("| Skor /30 | Ide | Modal estimasi | Impas pembeli/hari |")
    baris.append("|---:|---|---|---:|")
    for x in hasil["lolos"]:
        baris.append(f"| {x['nilai']['skor_total']} | {x['ide']['nama']} | "
                     f"{rupiah(x['ide']['modal_min'])}-{rupiah(x['ide']['modal_max'])} | "
                     f"{x['impas']['pembeli_per_hari_bulat']} |")
    baris.append("")
    baris.append(f"## Ide gugur ({len(hasil['gugur'])})")
    baris.append("")
    for g in hasil["gugur"]:
        baris.append(f"- {g['nama']}: {'; '.join(g['alasan'])}")
    baris.append("")
    rencana = rencana_riset()
    baris.append("## Rencana riset 13 subagent")
    baris.append("")
    baris.append(f"Katalog tepat {rencana['jumlah_peran_katalog']} peran siap dipanggil, bukan "
                 f"{rencana['jumlah_peran_katalog']} berjalan bersamaan. Maksimal "
                 f"{rencana['maks_paralel_berat']} subagent berat bersamaan, sisanya antre bergiliran.")
    baris.append("")
    batch = None
    for t in rencana["tahap"]:
        if t["batch_antrean"] != batch:
            batch = t["batch_antrean"]
            baris.append(f"Batch antrean {batch}:")
        baris.append(f"- {t['urutan']}. {t['tahap']} -> {t['peran']}")
    baris.append("")
    baris.append("## Peta")
    baris.append("")
    baris.append(f"- Titik di Google Maps: {tautan_google_maps(titik['lat'], titik['lng'])}")
    baris.append("- Tabel jarak + tautan Google Maps per jangkar/pesaing: file HTML pendamping.")
    baris.append("- Fallback offline: sketsa SVG titik relatif pendamping, tanpa tile peta.")
    baris.append("")
    baris.append("## Gerbang bos")
    baris.append("")
    baris.append("Laporan ini riset dan rencana saja. Sewa tempat, beli stok/peralatan, "
                 "daftar platform, hubungi pemilik tempat, atau spend apa pun hanya sesudah "
                 "pemilik menyetujui tindakan dan nominal persisnya. Diam bukan persetujuan.")
    baris.append("")
    baris.append("Pilihan pemilik: **uji** (siapkan uji kecil 7 hari rekomendasi utama) "
                 "atau **nanti saja**.")
    return "\n".join(baris) + "\n"


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        masukan = json.load(f)
    folder = sys.argv[2]
    os.makedirs(folder, exist_ok=True)
    hasil = saring(masukan)
    nama = os.path.splitext(os.path.basename(sys.argv[1]))[0]
    berkas = {
        f"laporan-{nama}.md": laporan_md(masukan, hasil),
        f"tautan-google-maps-{nama}.html": tabel_tautan_html(masukan, hasil),
        f"sketsa-offline-{nama}.svg": sketsa_svg(masukan, hasil),
    }
    for nama_berkas, isi in berkas.items():
        path = os.path.join(folder, nama_berkas)
        with open(path, "w", encoding="utf-8") as f:
            f.write(isi)
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
