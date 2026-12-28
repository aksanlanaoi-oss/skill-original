#!/usr/bin/env python3
import argparse,json,os,math
p=argparse.ArgumentParser(); p.add_argument('--peran',type=int,default=20); p.add_argument('--ram-peran-mb',type=int,default=256); a=p.parse_args()
path=os.path.join(os.path.dirname(__file__),'..','references','katalog-100-subagent.json')
roles=json.load(open(path)); assert len(roles)==100 and len(set(r['nama'] for r in roles))==100, 'katalog harus tepat 100 unik'
pilih=roles[:a.peran]; batch=3
print(f"katalog tepat 100 peran unik; dipilih {len(pilih)}; batch maks {batch} berat bersamaan; gelombang {math.ceil(len(pilih)/batch)}; estimasi RAM batch {batch*a.ram_peran_mb} MB")
for i in range(0,len(pilih),batch):
    print('gelombang',i//batch+1,':',', '.join(r['nama'] for r in pilih[i:i+batch]))
