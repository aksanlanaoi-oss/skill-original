#!/usr/bin/env python3
"""Jarak haversine dua koordinat.

Pakai: python3 jarak.py LAT1 LNG1 LAT2 LNG2
Contoh verifikasi manual: 1 derajat lintang di ekuator = 111,195 km
(2 x pi x 6371,0088 / 360).
"""
import sys

from ide_core import haversine_km


def main():
    if len(sys.argv) != 5:
        print(__doc__)
        return 2
    lat1, lng1, lat2, lng2 = (float(a) for a in sys.argv[1:])
    print(f"{haversine_km(lat1, lng1, lat2, lng2):.3f} km")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
