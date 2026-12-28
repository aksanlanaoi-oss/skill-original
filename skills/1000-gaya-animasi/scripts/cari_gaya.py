#!/usr/bin/env python3
"""Cari/pilih gaya. Contoh:
  cari_gaya.py --keluarga panel-teknis
  cari_gaya.py --topik teknologi --limit 5
  cari_gaya.py --id gaya-0002
  cari_gaya.py --acak --seed 7
"""
import argparse, json, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gaya_lib import load_catalog, search

def main():
    ap = argparse.ArgumentParser(description="Cari gaya animasi di katalog 1000")
    ap.add_argument("--cari", default=""); ap.add_argument("--keluarga", default="")
    ap.add_argument("--topik", default=""); ap.add_argument("--id", default="")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--acak", action="store_true"); ap.add_argument("--seed", type=int, default=None)
    a = ap.parse_args()
    styles = load_catalog()
    if a.id:
        hit = [s for s in styles if s["id"] == a.id]
        print(json.dumps(hit[0], ensure_ascii=False, indent=1) if hit else "tidak ditemukan")
        return
    if a.acak:
        print(json.dumps(random.Random(a.seed).choice(styles), ensure_ascii=False, indent=1)); return
    hits = search(styles, a.cari, a.keluarga, a.topik)
    print(f"ditemukan {len(hits)} gaya")
    for s in hits[:a.limit]:
        print(f"{s['id']} | {s['nama']} | {s['keluarga']} | cocok: {s['cocok_untuk']}")

if __name__ == "__main__":
    main()
