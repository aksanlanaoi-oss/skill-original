#!/usr/bin/env python3
"""Kalkulator impas dan sensitivitas untuk satu ide katalog.

Pakai: python3 impas.py ID_IDE
       python3 impas.py --daftar
Angka katalog adalah estimasi berlabel, bukan janji pendapatan.
"""
import sys

from ide_core import impas, katalog_ide, rupiah, sensitivitas


def main():
    ide_semua = katalog_ide()
    if len(sys.argv) < 2 or sys.argv[1] == "--daftar":
        for ide in ide_semua:
            print(f"{ide['id']}: {ide['nama']}")
        return 0
    cocok = [i for i in ide_semua if i["id"] == sys.argv[1]]
    if not cocok:
        print(f"Ide '{sys.argv[1]}' tidak ada. Lihat --daftar.")
        return 2
    ide = cocok[0]
    hasil = impas(ide)
    print(f"{ide['nama']}")
    print(f"Modal estimasi {rupiah(ide['modal_min'])}-{rupiah(ide['modal_max'])}, "
          f"biaya tetap {rupiah(ide['biaya_tetap_bulan'])}/bulan, "
          f"harga rata-rata {rupiah(ide['harga_rata_rata'])}, "
          f"margin kotor estimasi {ide['margin_kotor_persen']}%")
    print(f"Rumus: {hasil['rumus']}")
    print("Sensitivitas harga:")
    for b in sensitivitas(ide):
        print(f"- harga {rupiah(b['harga'])} -> impas {b['pembeli_impas_per_hari']} pembeli/hari")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
