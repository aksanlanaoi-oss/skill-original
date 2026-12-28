#!/usr/bin/env python3
import argparse
p=argparse.ArgumentParser(); p.add_argument('--hari',type=int,default=14); p.add_argument('--kanal',default='komunitas relevan'); a=p.parse_args()
print(f"Eksperimen {a.hari} hari kanal {a.kanal}: hipotesis, segmen, tawaran, ukuran aktivasi/retensi, ambang lanjut/berhenti ditulis di muka, evaluasi harian, keputusan akhir berdasarkan bukti.")
