#!/usr/bin/env python3
"""Catat gejala dan obat yang diminum, untuk ditunjukkan ke dokter/apoteker.
Data lokal: ~/workspace/kesehatan/catatan-gejala.json

Pakai:
  catatan_gejala.py catat "pusing sejak pagi" 6 "baru minum paracetamol"
  catatan_gejala.py lihat [hari]     # riwayat N hari terakhir (default 7)
Ini catatan, bukan diagnosis.
"""
import json, sys
from datetime import date, timedelta
from pathlib import Path

DATA = Path.home() / "workspace/kesehatan/catatan-gejala.json"


def muat():
    return json.loads(DATA.read_text()) if DATA.exists() else []


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "catat" and len(args) >= 3:
        rows = muat()
        rows.append({
            "tanggal": date.today().isoformat(),
            "gejala": args[1],
            "skala_1_10": args[2],
            "catatan": args[3] if len(args) > 3 else "",
        })
        DATA.parent.mkdir(parents=True, exist_ok=True)
        DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        print(f"Tercatat: {args[1]} (skala {args[2]}/10) {args[3] if len(args) > 3 else ''}".strip())
    elif args[0] == "lihat":
        n = int(args[1]) if len(args) > 1 else 7
        batas = (date.today() - timedelta(days=n - 1)).isoformat()
        rows = [r for r in muat() if r["tanggal"] >= batas]
        if not rows:
            print(f"Tidak ada catatan {n} hari terakhir.")
        for r in rows:
            print(f"{r['tanggal']}  skala {r['skala_1_10']}/10  {r['gejala']}"
                  + (f"  ({r['catatan']})" if r["catatan"] else ""))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
