#!/usr/bin/env python3
"""Generate katalog 1000 gaya ke assets/katalog-1000-gaya.json + CSV."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gaya_lib import build_catalog, SKILL_DIR

def main():
    styles = build_catalog()
    assets = SKILL_DIR / "assets"; assets.mkdir(exist_ok=True)
    (assets / "katalog-1000-gaya.json").write_text(
        json.dumps(styles, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(assets / "katalog-1000-gaya.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id","nama","keluarga","palet","font","gerakan_masuk","transisi","gaya_caption","cocok_untuk"])
        for s in styles:
            w.writerow([s["id"],s["nama"],s["keluarga"],s["palet"]["nama"],s["font"],
                        s["gerakan_masuk"],s["transisi"],s["gaya_caption"],s["cocok_untuk"]])
    print(f"katalog ditulis: {len(styles)} gaya, unik nama: {len({s['nama'] for s in styles})}")

if __name__ == "__main__":
    main()
