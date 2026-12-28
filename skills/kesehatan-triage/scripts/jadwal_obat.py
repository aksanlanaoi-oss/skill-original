#!/usr/bin/env python3
"""Buat jadwal minum obat dari frekuensi per hari. Hanya pengingat jadwal,
bukan resep: obat dan dosis mengikuti label kemasan atau anjuran dokter/apoteker.

Pakai:
  jadwal_obat.py <kali-per-hari> [jam-mulai] [nama-obat]
Contoh:
  jadwal_obat.py 3 07:00 paracetamol
"""


def main():
    import sys
    if len(sys.argv) < 2:
        print(__doc__)
        return
    kali = int(sys.argv[1])
    mulai = sys.argv[2] if len(sys.argv) > 2 else "07:00"
    nama = sys.argv[3] if len(sys.argv) > 3 else "obat"
    if not 1 <= kali <= 6:
        print("Kali per hari wajarnya 1-6. Cek label kemasan atau tanya apoteker.")
        return
    jam0, menit0 = (int(x) for x in mulai.split(":"))
    jarak = 24 // kali
    print(f"Jadwal {nama}, {kali}x sehari mulai {mulai} (jarak ~{jarak} jam):")
    for i in range(kali):
        jam = (jam0 + i * jarak) % 24
        print(f"  {i + 1}. {jam:02d}:{menit0:02d}")
    print("Ikuti aturan makan di label (sebelum/sesudah makan). "
          "Kalau ragu dosis atau ada alergi/penyakit penyerta, tanya apoteker/dokter dulu.")


if __name__ == "__main__":
    main()
