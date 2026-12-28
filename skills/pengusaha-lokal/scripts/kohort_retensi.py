#!/usr/bin/env python3
import csv,sys
rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else 'examples/contoh-kohort.csv')))
tot=sum(int(r['ukuran']) for r in rows)
for k in ['w1_aktif','w4_aktif','bayar','churn']:
    v=sum(int(r[k]) for r in rows); print(f"{k}: {v}/{tot} = {v/tot*100:.1f}%")
