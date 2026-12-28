#!/usr/bin/env python3
"""Catat dan rekap arus kas pengguna. Data lokal: ~/workspace/keuangan/arus-kas.json

Pakai:
  arus_kas.py catat masuk 150000 gojek "order pagi"
  arus_kas.py catat keluar 30000 bensin
  arus_kas.py rekap [hari]        # ringkasan N hari terakhir (default 7)
  arus_kas.py hari-ini
Kategori bebas; kategori operasional (bensin, servis, pulsa, parkir) dipisah otomatis.
"""
import json, sys
from datetime import date, timedelta
from pathlib import Path

DATA = Path.home() / "workspace/keuangan/arus-kas.json"
OPERASIONAL = {"bensin", "servis", "pulsa", "data", "parkir", "oli", "ban", "cuci"}


def muat():
    if DATA.exists():
        return json.loads(DATA.read_text())
    return []


def simpan(rows):
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1))


def rp(n):
    return f"Rp{n:,.0f}".replace(",", ".")


def catat(jenis, jumlah, kategori, catatan=""):
    rows = muat()
    rows.append({
        "tanggal": date.today().isoformat(),
        "jenis": jenis,
        "jumlah": float(jumlah),
        "kategori": kategori.lower(),
        "catatan": catatan,
    })
    simpan(rows)
    print(f"Tercatat: {jenis} {rp(float(jumlah))} [{kategori}] {catatan}".strip())


def ringkas(rows, label):
    masuk = sum(r["jumlah"] for r in rows if r["jenis"] == "masuk")
    keluar = sum(r["jumlah"] for r in rows if r["jenis"] == "keluar")
    ops = sum(r["jumlah"] for r in rows
              if r["jenis"] == "keluar" and r["kategori"] in OPERASIONAL)
    print(f"== {label} ==")
    print(f"Masuk        : {rp(masuk)}")
    print(f"Keluar       : {rp(keluar)} (operasional kerja {rp(ops)}, pribadi {rp(keluar - ops)})")
    print(f"Selisih      : {rp(masuk - keluar)}")
    per_kat = {}
    for r in rows:
        if r["jenis"] == "keluar":
            per_kat[r["kategori"]] = per_kat.get(r["kategori"], 0) + r["jumlah"]
    if per_kat:
        print("Keluar per kategori:")
        for k, v in sorted(per_kat.items(), key=lambda x: -x[1]):
            print(f"  {k:<15} {rp(v)}")
    hari = sorted({r["tanggal"] for r in rows})
    if len(hari) > 1:
        print(f"Rata-rata masuk per hari tercatat: {rp(masuk / len(hari))} ({len(hari)} hari)")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "catat" and len(args) >= 4:
        catat(args[1], args[2], args[3], " ".join(args[4:]))
    elif args[0] == "hari-ini":
        rows = [r for r in muat() if r["tanggal"] == date.today().isoformat()]
        ringkas(rows, f"Hari ini {date.today().isoformat()}")
    elif args[0] == "rekap":
        n = int(args[1]) if len(args) > 1 else 7
        batas = (date.today() - timedelta(days=n - 1)).isoformat()
        rows = [r for r in muat() if r["tanggal"] >= batas]
        ringkas(rows, f"{n} hari terakhir (sejak {batas})")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
