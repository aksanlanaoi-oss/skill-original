#!/usr/bin/env python3
import argparse,math
p=argparse.ArgumentParser(); p.add_argument('--harga',type=float,default=29000); p.add_argument('--biaya-variabel',type=float,default=5000); p.add_argument('--cac',type=float,default=15000); p.add_argument('--biaya-tetap',type=float,default=2000000); p.add_argument('--bulan-retensi',type=float,default=6)
a=p.parse_args(); margin=a.harga-a.biaya_variabel; ltv=margin*a.bulan_retensi
print(f"margin/pelanggan/bulan {margin:.0f}, LTV {ltv:.0f}, LTV/CAC {ltv/a.cac:.2f}, impas pelanggan/bulan {math.ceil(a.biaya_tetap/margin)}")
