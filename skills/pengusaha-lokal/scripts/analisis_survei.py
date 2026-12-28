#!/usr/bin/env python3
import csv,sys,collections
rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'examples/contoh-survei.csv')))
skor=[float(r['skor']) for r in rows]
prom=sum(1 for s in skor if s>=9); det=sum(1 for s in skor if s<=6)
print(f"responden {len(rows)}, rata-rata {sum(skor)/len(skor):.2f}, NPS sederhana {(prom-det)/len(skor)*100:.0f}")
print("tema:",dict(collections.Counter(r['tema'] for r in rows)))
