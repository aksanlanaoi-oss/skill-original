#!/usr/bin/env python3
"""Validasi katalog: tepat 1000, id unik, nama unik, field lengkap."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gaya_lib import load_catalog

REQUIRED = ["id","nama","keluarga","deskripsi","palet","font","gerakan_masuk",
            "transisi","gaya_caption","cocok_untuk"]

def main():
    styles = load_catalog()
    errors = []
    if len(styles) != 1000: errors.append(f"jumlah {len(styles)} != 1000")
    if len({s['id'] for s in styles}) != len(styles): errors.append("id tidak unik")
    if len({s['nama'] for s in styles}) != len(styles): errors.append("nama tidak unik")
    for s in styles:
        for k in REQUIRED:
            if k not in s or s[k] in ("", None): errors.append(f"{s.get('id')} field {k} kosong")
    fams = sorted({s['keluarga'] for s in styles})
    print(f"total gaya: {len(styles)} | id unik: {len({s['id'] for s in styles})} | "
          f"nama unik: {len({s['nama'] for s in styles})} | keluarga: {len(fams)}")
    if errors:
        print("GAGAL:", "; ".join(errors[:10])); sys.exit(1)
    print("VALID: katalog tepat 1000 gaya unik, semua field lengkap")

if __name__ == "__main__":
    main()
