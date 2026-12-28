#!/usr/bin/env python3
import json,sys
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'examples/contoh-input.json'))
print(f"# Laporan Founder: {d.get('startup','-')}\nSegmen: {d.get('segmen','-')}\nTarget pelanggan uji: {d.get('target_pelanggan_uji','-')}\nHarga: {d.get('harga','-')}\nKeputusan berikutnya berdasarkan gerbang bukti aktivasi, retensi, unit economics.")
