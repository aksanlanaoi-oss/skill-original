#!/usr/bin/env python3
"""Saring ide bisnis dari file input JSON. Stdlib saja.

Pakai: python3 saring_ide.py input.json [--json]
"""
import json
import sys

from ide_core import rupiah, saring


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        masukan = json.load(f)
    hasil = saring(masukan)
    if "--json" in sys.argv:
        ringkas = {
            "budget": masukan["budget_rupiah"],
            "jangkar_radius": [j["nama"] for j in hasil["jangkar_radius"]],
            "pesaing_radius": [p["nama"] for p in hasil["pesaing_radius"]],
            "lolos": [{"id": x["ide"]["id"], "nama": x["ide"]["nama"],
                       "skor": x["nilai"]["skor_total"],
                       "impas_pembeli_hari": x["impas"]["pembeli_per_hari_bulat"]}
                      for x in hasil["lolos"]],
            "gugur": hasil["gugur"],
        }
        print(json.dumps(ringkas, ensure_ascii=False, indent=2))
        return 0
    print(f"Budget {rupiah(masukan['budget_rupiah'])} | radius {masukan.get('radius_km', 1)} km | "
          f"jangkar dalam radius: {len(hasil['jangkar_radius'])} | pesaing: {len(hasil['pesaing_radius'])}")
    print("\nIde lolos (skor /30, estimasi):")
    for x in hasil["lolos"]:
        ide = x["ide"]
        print(f"- {x['nilai']['skor_total']:2d}/30 {ide['nama']} | modal {rupiah(ide['modal_min'])}-"
              f"{rupiah(ide['modal_max'])} | impas {x['impas']['pembeli_per_hari_bulat']} pembeli/hari")
    print(f"\nIde gugur: {len(hasil['gugur'])}")
    for g in hasil["gugur"]:
        print(f"- {g['nama']}: {'; '.join(g['alasan'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
