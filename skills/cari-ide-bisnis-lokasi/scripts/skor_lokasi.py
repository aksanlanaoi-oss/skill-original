#!/usr/bin/env python3
"""Skor lokasi dari data JSON tempat + rencana riset 13 subagent.

Pakai:
  python3 skor_lokasi.py input.json     skor jangkar/pesaing dalam radius
  python3 skor_lokasi.py --rencana      tahap riset dirutekan ke 13 peran,
                                        antrean maks 3 paralel berat
"""
import json
import sys

from ide_core import dalam_radius, katalog_13, rencana_riset


def main():
    if "--rencana" in sys.argv:
        rencana = rencana_riset()
        print(f"Katalog subagent: {rencana['jumlah_peran_katalog']} peran tepat. "
              f"Maksimal {rencana['maks_paralel_berat']} subagent berat berjalan bersamaan, "
              "sisanya antre bergiliran. 13 adalah katalog peran siap dipanggil, "
              "bukan 13 berjalan bersamaan.")
        batch = None
        for t in rencana["tahap"]:
            if t["batch_antrean"] != batch:
                batch = t["batch_antrean"]
                print(f"\nBatch antrean {batch} (maks 3 bersamaan):")
            print(f"  {t['urutan']:2d}. {t['tahap']} -> {t['peran']} ({t['peran_id']})")
        return 0
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    katalog_13()  # validasi tepat 13 peran setiap jalan
    with open(sys.argv[1], encoding="utf-8") as f:
        masukan = json.load(f)
    radius = masukan.get("radius_km", 1.0)
    jangkar = dalam_radius(masukan["titik"], masukan.get("jangkar", []), radius)
    pesaing = dalam_radius(masukan["titik"], masukan.get("pesaing", []), radius)
    print(f"Radius {radius} km dari {masukan['titik'].get('nama', 'titik')}")
    print(f"Jangkar keramaian dalam radius: {len(jangkar)}")
    for j in jangkar:
        print(f"- {j['nama']} ({j.get('jenis', '-')}) {j['jarak_km']} km")
    print(f"Pesaing dalam radius: {len(pesaing)}")
    for p in pesaing:
        print(f"- {p['nama']} ({p.get('kategori', '-')}) {p['jarak_km']} km")
    skor = min(5, len(jangkar))  # indikator kasar bukti permintaan, bukan skor ide
    print(f"Indikator kasar bukti permintaan lokasi: {skor}/5 dari jumlah jangkar "
          "(skor ide penuh dihitung saring_ide.py)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
