#!/usr/bin/env python3
"""Latihan grounding 5-4-3-2-1 untuk cemas/panik: kembali ke saat ini lewat pancaindra.

Pakai:
  grounding_54321.py
Jawab tiap langkah dengan mengetik, atau cukup sebut dalam hati lalu tekan Enter.
"""

LANGKAH = [
    (5, "Lihat sekeliling. Sebutkan 5 benda yang kamu lihat."),
    (4, "Sentuh. Rasakan 4 hal: kursi, pakaian, lantai, udara di kulit."),
    (3, "Dengar. Tangkap 3 suara di sekitarmu, dekat maupun jauh."),
    (2, "Cium. Kenali 2 bau, sekecil apa pun."),
    (1, "Rasakan 1 rasa di mulut, atau sebut 1 hal baik tentang dirimu hari ini."),
]


def main():
    print("Grounding 5-4-3-2-1. Pelan-pelan saja, tidak ada jawaban salah.")
    print("Ketik jawabanmu lalu Enter, atau langsung Enter kalau disebut dalam hati.\n")
    for angka, instruksi in LANGKAH:
        print(f"{angka} — {instruksi}")
        try:
            input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nBerhenti di tengah juga tidak apa-apa.")
            return
        print()
    print("Selesai. Kamu di sini, saat ini. Napas pelan sekali lagi.")
    print("Kalau cemasnya sering datang atau terasa berat, cerita ke orang tepercaya "
          "atau psikolog bisa membantu. Darurat: 119 ext. 8 atau 112.")


if __name__ == "__main__":
    main()
