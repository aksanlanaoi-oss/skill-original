#!/usr/bin/env python3
import argparse, math
p=argparse.ArgumentParser(); p.add_argument('--target',type=int,default=1000)
p.add_argument('--waitlist-ke-undangan',type=float,default=0.5)
p.add_argument('--undangan-ke-aktivasi',type=float,default=0.4)
p.add_argument('--traffic-ke-waitlist',type=float,default=0.1)
a=p.parse_args()
for t in [10,100,a.target]:
    undangan=math.ceil(t/a.undangan_ke_aktivasi); waitlist=math.ceil(undangan/a.waitlist_ke_undangan); traffic=math.ceil(waitlist/a.traffic_ke_waitlist)
    print(f"tahap {t}: aktivasi {t}, undangan {undangan}, waitlist {waitlist}, traffic {traffic}")
print("sensitivitas aktivasi 20%/40%/60% untuk target:")
for r in [0.2,0.4,0.6]: print(f"  {int(r*100)}%: undangan {math.ceil(a.target/r)}")
print("Catatan: rentang asumsi berlabel untuk diuji, bukan janji pelanggan.")
