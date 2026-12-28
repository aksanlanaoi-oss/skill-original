#!/usr/bin/env python3
"""Simulasi pelunasan utang: bunga tertinggi dulu vs saldo terkecil dulu.

Pakai:
  rencana_utang.py <dana-ekstra-per-bulan> <utang1> [<utang2> ...]
  tiap utang format: nama:saldo:bunga-tahunan-persen:cicilan-minimum
Contoh:
  rencana_utang.py 300000 pinjol:2000000:120:200000 motor:6000000:24:400000
Hasil adalah perkiraan dengan bunga tetap dari saldo berjalan; bukan janji hasil.
"""


def simulasi(utang, ekstra, strategi):
    # utang: list dict nama, saldo, bunga (per bulan), minimum
    u = [dict(x) for x in utang]
    bulan = 0
    total_bunga = 0.0
    urutan_lunas = []
    while any(x["saldo"] > 0.5 for x in u) and bulan < 600:
        bulan += 1
        dana = ekstra + sum(x["minimum"] for x in u if x["saldo"] > 0.5)
        # bunga bulan ini
        for x in u:
            if x["saldo"] > 0.5:
                b = x["saldo"] * x["bunga"]
                x["saldo"] += b
                total_bunga += b
        # bayar minimum dulu
        for x in u:
            if x["saldo"] > 0.5:
                bayar = min(x["minimum"], x["saldo"], dana)
                x["saldo"] -= bayar
                dana -= bayar
        # sisa dana ke utang prioritas
        while dana > 0.5:
            aktif = [x for x in u if x["saldo"] > 0.5]
            if not aktif:
                break
            if strategi == "bunga":
                target = max(aktif, key=lambda x: x["bunga"])
            else:
                target = min(aktif, key=lambda x: x["saldo"])
            bayar = min(target["saldo"], dana)
            target["saldo"] -= bayar
            dana -= bayar
        for x in u:
            if x["saldo"] <= 0.5 and x["nama"] not in urutan_lunas:
                urutan_lunas.append(x["nama"])
    return bulan, total_bunga, urutan_lunas


def rp(n):
    return f"Rp{n:,.0f}".replace(",", ".")


def main():
    import sys
    if len(sys.argv) < 3:
        print(__doc__)
        return
    ekstra = float(sys.argv[1])
    utang = []
    for s in sys.argv[2:]:
        nama, saldo, bunga_thn, minimum = s.split(":")
        utang.append({
            "nama": nama,
            "saldo": float(saldo),
            "bunga": float(bunga_thn) / 100 / 12,
            "minimum": float(minimum),
        })
    total = sum(x["saldo"] for x in utang)
    print(f"Total utang {rp(total)}, dana ekstra {rp(ekstra)}/bulan di luar cicilan minimum.")
    for strategi, label in [("bunga", "Bunga tertinggi dulu (hemat bunga)"),
                            ("saldo", "Saldo terkecil dulu (cepat lunas satu-satu)")]:
        bulan, bunga, urutan = simulasi(utang, ekstra, strategi)
        print(f"\n{label}:")
        print(f"  Lunas semua dalam ~{bulan} bulan, total bunga ~{rp(bunga)}")
        print(f"  Urutan lunas: {' -> '.join(urutan)}")
    print("\nPerkiraan saja, bunga dianggap tetap dari saldo. Cek angka resmi ke pemberi utang.")


if __name__ == "__main__":
    main()
