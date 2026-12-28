#!/usr/bin/env python3
"""Panduan napas menenangkan di terminal.

Pakai:
  napas_tenang.py [putaran] [pola]
  pola: 478 (tarik 4, tahan 7, buang 8) atau kotak (4-4-4-4)
Contoh:
  napas_tenang.py 4 478
Berhenti kapan saja dengan Ctrl+C. Kalau pusing, berhenti dan napas biasa.
"""
import sys, time


def hitung(label, detik):
    print(label, end=" ", flush=True)
    for i in range(1, detik + 1):
        time.sleep(1)
        print(i, end=" ", flush=True)
    print()


def main():
    putaran = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    pola = sys.argv[2] if len(sys.argv) > 2 else "478"
    if pola == "kotak":
        langkah = [("Tarik napas...", 4), ("Tahan...", 4),
                   ("Buang perlahan...", 4), ("Tahan kosong...", 4)]
    else:
        langkah = [("Tarik napas lewat hidung...", 4), ("Tahan...", 7),
                   ("Buang perlahan lewat mulut...", 8)]
    print(f"Napas pola {pola}, {putaran} putaran. Duduk nyaman, bahu rileks.")
    try:
        for p in range(1, putaran + 1):
            print(f"-- Putaran {p}/{putaran}")
            for label, detik in langkah:
                hitung(label, detik)
    except KeyboardInterrupt:
        print("\nBerhenti. Tidak apa-apa.")
        return
    print("Selesai. Perhatikan badanmu sekarang, tidak perlu buru-buru.")


if __name__ == "__main__":
    main()
