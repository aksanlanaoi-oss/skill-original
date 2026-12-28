#!/usr/bin/env python3
"""Skor /30 terkalibrasi dengan penalti ketidakpastian (akurasi v2).

Pakai: python3 keyakinan.py penilaian.json

Penilaian per ide:
{"ide": "...", "kriteria": {
   "cocok_budget": {"skor": 0-5, "keyakinan": "tinggi|sedang|rendah",
                    "alasan": "...", "sinyal_independen": 2,
                    "hanya_inferensi": false}, ... enam kriteria ...}}

Aturan keras:
- bukti_permintaan skor 5 wajib >=2 sinyal independen; hanya inferensi
  jangkar maksimal 3. Pelanggaran dipotong otomatis dan dicatat.
- keyakinan rendah memotong skor kriteria 1 poin (data hilang mengurangi,
  bukan netral); keyakinan sedang tanpa sinyal independen memotong 0,5.
- rekomendasi utama wajib keyakinan minimal sedang pada bukti_permintaan
  DAN celah_pesaing; kalau tidak, status "belum_cukup_bukti" dan yang
  direkomendasikan cek lapangan termurah, bukan ide.
Stdlib saja.
"""
import json
import sys

KRITERIA = ["cocok_budget", "bukti_permintaan", "celah_pesaing",
            "kecepatan_pendapatan", "cocok_aset_waktu", "risiko_terbalik"]
URUT = {"rendah": 0, "sedang": 1, "tinggi": 2}


def nilai(penilaian):
    catatan = []
    total = 0.0
    rincian = {}
    for nama in KRITERIA:
        k = penilaian.get("kriteria", {}).get(nama)
        if k is None:
            rincian[nama] = {"skor_akhir": 0, "keyakinan": "rendah",
                             "alasan": "kriteria tidak dinilai = data hilang"}
            catatan.append(f"{nama}: tidak dinilai, skor 0 (data hilang mengurangi)")
            continue
        skor = float(k.get("skor", 0))
        keyakinan = k.get("keyakinan", "rendah")
        sinyal = int(k.get("sinyal_independen", 0))
        if nama == "bukti_permintaan":
            if k.get("hanya_inferensi") and skor > 3:
                catatan.append(f"bukti_permintaan {skor:g} dipotong ke 3: "
                               "hanya inferensi jangkar")
                skor = 3.0
            if skor >= 5 and sinyal < 2:
                catatan.append("bukti_permintaan 5 dipotong ke 4: "
                               "kurang dari 2 sinyal independen")
                skor = 4.0
        if keyakinan == "rendah" and skor > 0:
            skor -= 1
            catatan.append(f"{nama}: penalti keyakinan rendah -1")
        elif keyakinan == "sedang" and sinyal == 0 and skor > 0:
            skor -= 0.5
            catatan.append(f"{nama}: penalti tanpa sinyal independen -0,5")
        skor = max(0.0, min(5.0, skor))
        total += skor
        rincian[nama] = {"skor_awal": k.get("skor"), "skor_akhir": skor,
                         "keyakinan": keyakinan, "sinyal_independen": sinyal,
                         "alasan": k.get("alasan", "")}
    gerbang = all(URUT.get(rincian[n]["keyakinan"], 0) >= 1
                  for n in ("bukti_permintaan", "celah_pesaing"))
    return {"ide": penilaian.get("ide"), "total_30": total,
            "rincian": rincian, "catatan_penalti": catatan,
            "status": "layak_rekomendasi" if gerbang else "belum_cukup_bukti",
            "tindakan": ("rekomendasi utama boleh diajukan ke bos"
                         if gerbang else
                         "JANGAN rekomendasikan ide; rekomendasikan cek "
                         "lapangan termurah dulu")}


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    daftar = data if isinstance(data, list) else data.get("penilaian", [data])
    print(json.dumps([nilai(p) for p in daftar], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
