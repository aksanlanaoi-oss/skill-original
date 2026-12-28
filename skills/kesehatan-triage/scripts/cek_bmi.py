#!/usr/bin/env python3
"""Hitung BMI dan kisaran berat sehat. Untuk dewasa.

Pakai:
  cek_bmi.py <berat-kg> <tinggi-cm>
Contoh:
  cek_bmi.py 60 165
BMI hanya saringan kasar, bukan diagnosis.
"""


def main():
    import sys
    if len(sys.argv) < 3:
        print(__doc__)
        return
    bb = float(sys.argv[1])
    tb_m = float(sys.argv[2]) / 100
    bmi = bb / (tb_m ** 2)
    if bmi < 18.5:
        kat = "kurus (di bawah kisaran sehat)"
    elif bmi < 25:
        kat = "normal"
    elif bmi < 30:
        kat = "kelebihan berat badan"
    else:
        kat = "obesitas"
    lo, hi = 18.5 * tb_m ** 2, 24.9 * tb_m ** 2
    print(f"Berat {bb:g} kg, tinggi {float(sys.argv[2]):g} cm -> BMI {bmi:.1f} ({kat}).")
    print(f"Kisaran berat sehat untuk tinggi ini: {lo:.1f}-{hi:.1f} kg.")
    print("BMI saringan kasar saja; otot, usia, dan kondisi lain ikut berpengaruh.")


if __name__ == "__main__":
    main()
