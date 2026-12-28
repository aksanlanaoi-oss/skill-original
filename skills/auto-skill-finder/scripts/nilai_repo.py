#!/usr/bin/env python3
"""Nilai kandidat repo/skill sebelum diinstall.

Masukan: file JSON berisi daftar kandidat, atau satu objek kandidat.
Tiap kandidat minimal: {"nama": ..., "lisensi": "MIT", ...}
Bidang opsional: butuh_api_key (bool), api_key_opsional (bool),
butuh_kartu (bool), berbayar (bool), nonkomersial (bool),
terakhir_update (YYYY-MM-DD), bintang (int), resmi (bool).

Keluaran: JSON daftar putusan pasang/lewati/perlu-cek + alasan.
Stdlib saja, tanpa jaringan.
"""
import json
import sys
from datetime import date

LISENSI_BOLEH = {
    "mit", "apache-2.0", "apache 2.0", "bsd-2-clause", "bsd-3-clause",
    "bsd", "isc", "cc0-1.0", "cc0", "unlicense", "mpl-2.0",
    "lgpl-2.1", "lgpl-3.0", "gpl-2.0", "gpl-3.0", "agpl-3.0",
    "python-2.0", "zlib", "eupl-1.2",
}
LISENSI_NONKOMERSIAL = ("nc", "noncommercial", "non-commercial")


def nilai(k):
    alasan = []
    lisensi = str(k.get("lisensi") or "").strip().lower()
    if not lisensi or lisensi in ("none", "tidak ada", "noassertion"):
        return "lewati", ["tidak ada lisensi tertulis"]
    if any(s in lisensi for s in LISENSI_NONKOMERSIAL) or k.get("nonkomersial"):
        return "lewati", [f"lisensi nonkomersial ({k.get('lisensi')})"]
    if k.get("berbayar"):
        return "lewati", ["berbayar"]
    if k.get("butuh_kartu"):
        return "lewati", ["meminta kartu/verifikasi kartu"]
    if k.get("butuh_api_key") and not k.get("api_key_opsional"):
        return "lewati", ["mewajibkan API key"]
    if lisensi not in LISENSI_BOLEH:
        return "perlu-cek", [f"lisensi '{k.get('lisensi')}' belum dikenal, baca file LICENSE dulu"]
    alasan.append(f"lisensi {k.get('lisensi')} boleh")
    if k.get("butuh_api_key") and k.get("api_key_opsional"):
        alasan.append("API key opsional: pasang tanpa key, fitur berkey mati")
    upd = k.get("terakhir_update")
    if upd:
        try:
            y, m, d = (int(x) for x in str(upd)[:10].split("-"))
            umur = (date.today() - date(y, m, d)).days
            if umur > 730:
                alasan.append(f"tidak diperbarui {umur} hari, risiko tidak dirawat")
            else:
                alasan.append(f"diperbarui {umur} hari lalu")
        except ValueError:
            alasan.append("tanggal update tidak terbaca")
    if k.get("resmi"):
        alasan.append("repo resmi pembuatnya")
    return "pasang", alasan


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)
    kandidat = data if isinstance(data, list) else [data]
    hasil = []
    for k in kandidat:
        putusan, alasan = nilai(k)
        hasil.append({"nama": k.get("nama", "?"), "putusan": putusan, "alasan": alasan})
    print(json.dumps(hasil, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
