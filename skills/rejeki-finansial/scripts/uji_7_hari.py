#!/usr/bin/env python3
"""Catat uji ide income 7 hari: target, hasil harian, keputusan di akhir.
Data lokal: ~/workspace/keuangan/uji-7-hari.json

Pakai:
  uji_7_hari.py mulai "nama ide" "target terukur" <biaya-uji-rp>
  uji_7_hari.py catat "hasil hari ini, mis. 2 calon pembeli, 1 pesanan Rp50rb"
  uji_7_hari.py status
Keputusan akhir: lanjut naik bertahap / ubah arah / berhenti, berdasarkan hasil nyata.
"""
import json, sys
from datetime import date, timedelta
from pathlib import Path

DATA = Path.home() / "workspace/keuangan/uji-7-hari.json"


def muat():
    return json.loads(DATA.read_text()) if DATA.exists() else None


def simpan(data):
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1))


def rp(n):
    return f"Rp{n:,.0f}".replace(",", ".")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "mulai" and len(args) >= 4:
        data = {
            "ide": args[1],
            "target": args[2],
            "biaya_uji": float(args[3]),
            "mulai": date.today().isoformat(),
            "catatan": [],
        }
        simpan(data)
        akhir = date.today() + timedelta(days=6)
        print(f"Uji dimulai: {data['ide']}")
        print(f"Target: {data['target']} | biaya uji {rp(data['biaya_uji'])}")
        print(f"Jalan {data['mulai']} s.d. {akhir.isoformat()}, evaluasi di hari ke-7.")
    elif args[0] == "catat" and len(args) >= 2:
        data = muat()
        if not data:
            print("Belum ada uji berjalan. Mulai dulu dengan perintah 'mulai'.")
            return
        hari_ke = (date.today() - date.fromisoformat(data["mulai"])).days + 1
        data["catatan"].append({
            "tanggal": date.today().isoformat(),
            "hari_ke": hari_ke,
            "hasil": " ".join(args[1:]),
        })
        simpan(data)
        print(f"Hari ke-{hari_ke} tercatat: {' '.join(args[1:])}")
    elif args[0] == "status":
        data = muat()
        if not data:
            print("Belum ada uji berjalan.")
            return
        hari_ke = (date.today() - date.fromisoformat(data["mulai"])).days + 1
        print(f"Ide: {data['ide']} | target: {data['target']} | biaya uji {rp(data['biaya_uji'])}")
        print(f"Hari ke-{hari_ke} dari 7 (mulai {data['mulai']}).")
        for c in data["catatan"]:
            print(f"  Hari {c['hari_ke']} ({c['tanggal']}): {c['hasil']}")
        if hari_ke >= 7:
            print("Waktunya evaluasi: target tercapai? "
                  "Lanjut naik bertahap, ubah arah, atau berhenti dengan kerugian kecil.")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
