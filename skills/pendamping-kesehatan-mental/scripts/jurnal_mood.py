#!/usr/bin/env python3
"""Jurnal mood sederhana: catat perasaan, lihat polanya.
Data lokal dan privat: ~/workspace/kesehatan/jurnal-mood.json

Pakai:
  jurnal_mood.py catat <skor-1-10> "catatan singkat"
  jurnal_mood.py lihat [hari]     # riwayat + rata-rata N hari terakhir (default 14)
Skor 1 = sangat berat, 10 = sangat baik. Ini jurnal pribadi, bukan alat diagnosis.
"""
import json, sys
from datetime import date, timedelta
from pathlib import Path

DATA = Path.home() / "workspace/kesehatan/jurnal-mood.json"


def muat():
    return json.loads(DATA.read_text()) if DATA.exists() else []


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "catat" and len(args) >= 2:
        skor = int(args[1])
        if not 1 <= skor <= 10:
            print("Skor harus 1-10.")
            return
        rows = muat()
        rows.append({
            "tanggal": date.today().isoformat(),
            "skor": skor,
            "catatan": args[2] if len(args) > 2 else "",
        })
        DATA.parent.mkdir(parents=True, exist_ok=True)
        DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        print(f"Tercatat: mood {skor}/10 hari ini.")
    elif args[0] == "lihat":
        n = int(args[1]) if len(args) > 1 else 14
        batas = (date.today() - timedelta(days=n - 1)).isoformat()
        rows = [r for r in muat() if r["tanggal"] >= batas]
        if not rows:
            print(f"Belum ada catatan {n} hari terakhir.")
            return
        for r in rows:
            bar = "#" * r["skor"]
            print(f"{r['tanggal']}  {r['skor']:>2}/10 {bar:<10} {r['catatan']}")
        rata = sum(r["skor"] for r in rows) / len(rows)
        print(f"Rata-rata {n} hari terakhir: {rata:.1f}/10 dari {len(rows)} catatan.")
        rendah = [r for r in rows if r["skor"] <= 3]
        if len(rendah) >= 5:
            print("Catatan: mood rendah cukup sering akhir-akhir ini. "
                  "Kalau terasa berat atau mengganggu keseharian, "
                  "pertimbangkan cerita ke orang tepercaya atau psikolog ya.")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
