#!/usr/bin/env python3
"""Skor ide sumber income: cocokkan keahlian, modal, waktu, dan kecepatan hasil.
Membantu memilih ide yang diuji kecil 7 hari, bukan menjanjikan hasil.

Pakai:
  sumber_income.py nilai "nama ide" <keahlian 1-5> <modal-rp> <jam-per-hari> <hari-ke-hasil-pertama>
  sumber_income.py daftar
  sumber_income.py banding
Data lokal: ~/workspace/keuangan/ide-income.json
Skor: keahlian tinggi, modal kecil, waktu kecil, hasil cepat = skor tinggi.
"""
import json, sys
from pathlib import Path

DATA = Path.home() / "workspace/keuangan/ide-income.json"


def muat():
    return json.loads(DATA.read_text()) if DATA.exists() else []


def simpan(rows):
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1))


def skor(ide):
    s = ide["keahlian"] * 6                      # maks 30
    s += max(0, 25 - ide["modal"] / 200_000)     # modal 0 -> 25, 5jt -> 0
    s += max(0, 20 - ide["jam"] * 4)             # 0 jam -> 20, 5 jam -> 0
    s += max(0, 25 - ide["hari_hasil"] * 2.5)    # hasil hari ini -> 25, 10 hari -> 0
    return round(s)


def rp(n):
    return f"Rp{n:,.0f}".replace(",", ".")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "nilai" and len(args) >= 6:
        ide = {
            "nama": args[1],
            "keahlian": int(args[2]),
            "modal": float(args[3]),
            "jam": float(args[4]),
            "hari_hasil": float(args[5]),
        }
        ide["skor"] = skor(ide)
        rows = [r for r in muat() if r["nama"].lower() != ide["nama"].lower()]
        rows.append(ide)
        simpan(rows)
        print(f"{ide['nama']}: skor {ide['skor']}/100 "
              f"(keahlian {ide['keahlian']}/5, modal {rp(ide['modal'])}, "
              f"{ide['jam']:g} jam/hari, hasil pertama ~{ide['hari_hasil']:g} hari)")
        if ide["skor"] >= 70:
            print("Layak diuji kecil 7 hari. Tentukan versi terkecil dan target terukurnya.")
        elif ide["skor"] >= 50:
            print("Mungkin, tapi kecilkan dulu modal/waktunya sebelum uji.")
        else:
            print("Skor rendah: modal/waktu besar atau hasil lama. Cari ide yang lebih ringan dulu.")
    elif args[0] in ("daftar", "banding"):
        rows = sorted(muat(), key=lambda r: -r["skor"])
        if not rows:
            print("Belum ada ide tercatat. Nilai ide pertama dengan perintah 'nilai'.")
        for r in rows:
            print(f"{r['skor']:>3}/100  {r['nama']}  "
                  f"(keahlian {r['keahlian']}/5, modal {rp(r['modal'])}, "
                  f"{r['jam']:g} jam/hari, hasil ~{r['hari_hasil']:g} hari)")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
