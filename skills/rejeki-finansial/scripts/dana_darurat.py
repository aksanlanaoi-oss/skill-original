#!/usr/bin/env python3
"""Hitung target dana darurat bertahap dan lama mencapainya.

Pakai:
  dana_darurat.py <pengeluaran-pokok-per-bulan> <sisih-per-hari> [sudah-terkumpul]
Contoh:
  dana_darurat.py 2500000 20000 300000
"""


def rp(n):
    return f"Rp{n:,.0f}".replace(",", ".")


def main():
    import sys
    if len(sys.argv) < 3:
        print(__doc__)
        return
    pokok = float(sys.argv[1])
    per_hari = float(sys.argv[2])
    terkumpul = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    tahap = [("Awal", 500_000), ("1 bulan pokok", pokok),
             ("3 bulan pokok", pokok * 3), ("6 bulan pokok", pokok * 6)]
    print(f"Pengeluaran pokok {rp(pokok)}/bulan, menyisihkan {rp(per_hari)}/hari"
          f" (~{rp(per_hari * 30)}/bulan), sudah terkumpul {rp(terkumpul)}.")
    for nama, target in tahap:
        sisa = max(target - terkumpul, 0)
        if sisa == 0:
            print(f"  {nama:<16} {rp(target):>14}  sudah tercapai")
        else:
            hari = sisa / per_hari if per_hari > 0 else float("inf")
            print(f"  {nama:<16} {rp(target):>14}  kurang {rp(sisa)},"
                  f" ~{hari:.0f} hari ({hari / 30:.1f} bulan) lagi")
    print("Simpan terpisah dari uang harian. Dana darurat bukan untuk investasi/spekulasi.")


if __name__ == "__main__":
    main()
