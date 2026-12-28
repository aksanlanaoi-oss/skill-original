#!/usr/bin/env python3
"""Penganalisis perilaku konsumen sekitar lokasi.

Pakai: python3 perilaku_konsumen.py input.json [--json]

Mengolah data tempat JSON dari Google Maps/tool tempat (rating, jumlah
ulasan, tingkat harga, jam buka, tema ulasan bila tool memberikannya)
menjadi segmen konsumen, sensitivitas harga, jam puncak, celah keluhan,
dan skor bukti perilaku. Tanpa scraping melanggar ToS, tanpa
data Google Maps/tool tempat; OSM pelengkap berlabel sumber (izin pemilik 2026-12-26).

Setiap kesimpulan berlabel tingkat bukti:
- "data tool langsung": angka persis dari tool.
- "inferensi jangkar": pola kebutuhan dari jenis jangkar nyata.
- "belum ada data": tool tidak memberi; jangan dikarang.
Jumlah ulasan kecil (<30) tidak boleh dibaca sebagai kepastian.
"""
import json
import sys
from collections import Counter

from ide_core import dalam_radius

SEGMEN_JANGKAR = {
    "sekolah": ("siswa, guru, orang tua antar-jemput",
                "pagi 06.30-07.30 dan pulang 14.00-16.00 hari sekolah",
                "jajanan/makanan murah, fotokopi, antar-jemput, titip belanja"),
    "kampus": ("mahasiswa dan dosen",
               "jam kuliah dan sore",
               "makanan murah, kopi, fotokopi, laundry, antar"),
    "apartemen": ("penghuni apartemen, banyak pekerja",
                  "pagi berangkat dan malam pulang, akhir pekan",
                  "antar makanan/barang, titip belanja, laundry, video promosi UMKM sekitar"),
    "kos": ("penghuni kos, pekerja/mahasiswa muda",
            "sore-malam dan akhir pekan",
            "laundry, makanan murah, antar, titip belanja"),
    "rumah_sakit": ("keluarga pasien, karyawan RS, pengunjung",
                    "jam besuk dan pergantian shift, kebutuhan mendadak",
                    "antar/titip kebutuhan mendadak, makanan, fotokopi berkas"),
    "pasar": ("pembeli pasar dan pedagang",
              "pagi 05.00-10.00",
              "titip belanja, antar belanjaan, sarapan"),
    "stasiun": ("komuter",
                "pagi 06.00-09.00 dan sore 16.00-19.00",
                "sarapan cepat, kopi, antar lanjutan"),
    "halte": ("penumpang transit",
              "pagi dan sore jam kerja",
              "makanan/minuman cepat, antar lanjutan"),
    "tempat_ibadah": ("jemaah sekitar",
                      "waktu ibadah berkala, Jumat/minggu",
                      "makanan, titip, antar"),
    "perumahan": ("warga perumahan/RT",
                  "pagi dan sore-malam",
                  "titip belanja, antar lokal, jasa rumahan"),
    "perkantoran": ("karyawan kantor",
                    "jam makan siang dan pulang kerja",
                    "makanan, kopi, antar dokumen/makanan"),
    "terminal": ("penumpang dan awak angkutan",
                 "sepanjang hari, puncak pagi-sore",
                 "makanan cepat, kopi, tambal ban"),
}
TEMA_KELUHAN = ("mahal", "harga", "antre", "antri", "lama", "lambat", "kotor",
                "parkir", "jutek", "kasar", "rasa", "enak", "bersih", "ramah",
                "cepat", "porsi", "tutup", "buka")


def analisis(masukan):
    titik = masukan["titik"]
    radius = masukan.get("radius_km", 1.0)
    jangkar = dalam_radius(titik, masukan.get("jangkar", []), radius)
    pesaing = dalam_radius(titik, masukan.get("pesaing", []), radius)

    segmen = []
    for jenis, jumlah in Counter(j.get("jenis") for j in jangkar).most_common():
        if jenis in SEGMEN_JANGKAR:
            siapa, jam, butuh = SEGMEN_JANGKAR[jenis]
            contoh = [j["nama"] for j in jangkar if j.get("jenis") == jenis][:3]
            segmen.append({
                "segmen": siapa, "jam_puncak": jam, "kebutuhan": butuh,
                "bukti_jangkar": contoh, "jumlah_jangkar": jumlah,
                "tingkat_bukti": "inferensi jangkar",
            })

    sinyal_rating = []
    for t in jangkar + pesaing:
        if t.get("rating") is not None:
            n = t.get("jumlah_ulasan")
            sinyal_rating.append({
                "nama": t["nama"], "rating": t["rating"], "jumlah_ulasan": n,
                "tingkat_harga": t.get("tingkat_harga"),
                "peringatan": ("sampel ulasan kecil, bukan kepastian"
                               if (n or 0) < 30 else None),
                "tingkat_bukti": "data tool langsung",
            })
    harga = [t["tingkat_harga"] for t in jangkar + pesaing if t.get("tingkat_harga")]
    sensitivitas = ("belum ada data tingkat harga dari tool"
                    if not harga else
                    f"tingkat harga terbaca: {Counter(harga)} (data tool langsung)")

    tema = Counter()
    for t in jangkar + pesaing:
        for ulasan in t.get("tema_ulasan", []):
            for kata in TEMA_KELUHAN:
                if kata in ulasan.lower():
                    tema[kata] += 1
    keluhan = ({"tema": dict(tema), "tingkat_bukti": "data tool langsung"}
               if tema else
               {"tema": {}, "tingkat_bukti": "belum ada data",
                "catatan": "tool tidak memberi teks/tema ulasan untuk titik ini; "
                           "keluhan konsumen tidak dikarang"})

    padat = Counter(p.get("kategori") for p in pesaing)
    jam_buka = [{"nama": t["nama"], "jam_buka": t["jam_buka"]}
                for t in jangkar + pesaing if t.get("jam_buka")]

    skor_bukti = min(5, len(segmen)) + (2 if sinyal_rating else 0) + \
        (2 if jam_buka else 0) + (1 if tema else 0)
    return {
        "segmen_konsumen": segmen,
        "sinyal_rating": sinyal_rating,
        "sensitivitas_harga": sensitivitas,
        "keluhan_berulang": keluhan,
        "kategori_pesaing_padat": dict(padat),
        "jam_buka_terbaca": jam_buka,
        "skor_bukti_perilaku_dari_10": min(10, skor_bukti),
        "sumber": "Google Maps (link pemilik) + connector Places/local-search",
        "catatan": "Inferensi jangkar adalah pola kebutuhan lazim segmen itu, "
                   "bukan hitungan arus orang. Verifikasi jam ramai di lapangan "
                   "sebelum modal keluar.",
    }


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as f:
        masukan = json.load(f)
    hasil = analisis(masukan)
    if "--json" in sys.argv:
        print(json.dumps(hasil, ensure_ascii=False, indent=2))
        return 0
    print(f"Skor bukti perilaku: {hasil['skor_bukti_perilaku_dari_10']}/10")
    for s in hasil["segmen_konsumen"]:
        print(f"- {s['segmen']} | puncak {s['jam_puncak']} | butuh {s['kebutuhan']} "
              f"| bukti {s['bukti_jangkar']} [{s['tingkat_bukti']}]")
    print(f"Sensitivitas harga: {hasil['sensitivitas_harga']}")
    print(f"Keluhan: {hasil['keluhan_berulang']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
