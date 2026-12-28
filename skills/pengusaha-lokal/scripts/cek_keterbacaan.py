#!/usr/bin/env python3
"""Uji keterbacaan teks promosi/skrip wawancara Bahasa Indonesia sederhana.

Hitungan kasar untuk pemula: panjang kalimat, kata panjang, dan jargon.
Lolos hitungan belum berarti dipahami orang nyata; tetap bacakan ke 2-3
orang segmen dan catat pertanyaan klarifikasi mereka.
"""
import re
import sys

JARGON = ["aktivasi", "retensi", "konversi", "funnel", "churn", "onboarding",
          "unit economics", "value proposition", "target market", "engagement"]


def cek(teks):
    kalimat = [k.strip() for k in re.split(r"[.!?\n]+", teks) if k.strip()]
    kata = re.findall(r"[A-Za-zÀ-ÿ]+", teks)
    if not kalimat or not kata:
        return {"skor": 0, "catatan": ["teks kosong"]}
    rata_kalimat = len(kata) / len(kalimat)
    kata_panjang = [k for k in kata if len(k) > 12]
    persen_panjang = len(kata_panjang) / len(kata) * 100
    jargon = [j for j in JARGON if j in teks.lower()]
    skor = 100
    catatan = []
    if rata_kalimat > 20:
        skor -= min(40, int((rata_kalimat - 20) * 2))
        catatan.append(f"kalimat rata-rata {rata_kalimat:.0f} kata; pecah jadi di bawah 20 kata")
    if persen_panjang > 10:
        skor -= 15
        catatan.append(f"kata sangat panjang {persen_panjang:.0f}%; ganti kata sehari-hari")
    if jargon:
        skor -= 10 * len(jargon)
        catatan.append("jargon ditemukan: " + ", ".join(jargon))
    if not catatan:
        catatan.append("kalimat pendek dan tanpa jargon terdaftar")
    return {"skor": max(0, skor), "kalimat": len(kalimat), "kata": len(kata),
            "rata_kata_per_kalimat": round(rata_kalimat, 1),
            "persen_kata_panjang": round(persen_panjang, 1),
            "jargon": jargon, "catatan": catatan}


def main():
    teks = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 \
        else sys.stdin.read()
    h = cek(teks)
    print(f"Skor keterbacaan sederhana: {h['skor']}/100")
    for k in ("kalimat", "kata", "rata_kata_per_kalimat", "persen_kata_panjang"):
        if k in h:
            print(f"{k}: {h[k]}")
    for c in h["catatan"]:
        print("- " + c)
    print("Catatan: ini hitungan kasar, bukan bukti dipahami. Uji ke orang nyata.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
