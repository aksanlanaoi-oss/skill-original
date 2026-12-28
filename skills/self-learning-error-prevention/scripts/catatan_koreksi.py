#!/usr/bin/env python3
"""Buku catatan koreksi: kesalahan, penyebab, aturan pencegahan.
Data lokal: ~/workspace/pembelajaran/koreksi.json

Pakai:
  catatan_koreksi.py catat "kesalahan" "penyebab" "aturan pencegahan" [jenis]
      jenis: instruksi | logika | data | eksekusi (default: belum terverifikasi)
  catatan_koreksi.py cari <kata>     # cari koreksi lama sebelum tugas serupa
  catatan_koreksi.py daftar          # semua koreksi tercatat
"""
import json, sys
from datetime import date
from pathlib import Path

DATA = Path.home() / "workspace/pembelajaran/koreksi.json"
JENIS = {"instruksi", "logika", "data", "eksekusi"}


def muat():
    return json.loads(DATA.read_text()) if DATA.exists() else []


def simpan(rows):
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1))


def tampil(r):
    print(f"[{r['tanggal']}] ({r['jenis']}) {r['kesalahan']}")
    print(f"  Penyebab : {r['penyebab']}")
    print(f"  Aturan   : {r['aturan']}")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "catat" and len(args) >= 4:
        jenis = args[4].lower() if len(args) > 4 and args[4].lower() in JENIS \
            else "belum terverifikasi"
        rows = muat()
        rows.append({
            "tanggal": date.today().isoformat(),
            "kesalahan": args[1],
            "penyebab": args[2],
            "aturan": args[3],
            "jenis": jenis,
        })
        simpan(rows)
        print("Koreksi tercatat:")
        tampil(rows[-1])
    elif args[0] == "cari" and len(args) >= 2:
        kata = " ".join(args[1:]).lower()
        hasil = [r for r in muat()
                 if kata in (r["kesalahan"] + r["penyebab"] + r["aturan"]).lower()]
        if not hasil:
            print(f"Tidak ada koreksi tercatat untuk '{kata}'.")
        for r in hasil:
            tampil(r)
    elif args[0] == "daftar":
        rows = muat()
        if not rows:
            print("Belum ada koreksi tercatat.")
        for r in rows:
            tampil(r)
        if rows:
            print(f"Total {len(rows)} koreksi tercatat.")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
