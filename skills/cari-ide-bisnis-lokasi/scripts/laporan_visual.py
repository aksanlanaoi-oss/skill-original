#!/usr/bin/env python3
"""Grafik matplotlib + workbook openpyxl dari input analisis lokasi.

Pakai venv skill:
  laporan_visual.py input.json folder_keluaran
Menghasilkan grafik-kepadatan-cincin.png, grafik-skor-ide.png, dan
workbook-ide-skor-impas.xlsx (sheet Tempat, Skor, Impas).
Angka skor/impas dari input penilaian dan katalog, berlabel estimasi;
bukan janji pendapatan. Bila matplotlib/openpyxl tidak tersedia,
pesan fallback jelas dan laporan markdown tetap jalur utama.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klaster_pesaing import analisis as analisis_klaster  # noqa: E402


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import folium
        import pandas as pd
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except Exception as e:
        print(f"fallback: matplotlib/openpyxl tidak tersedia ({type(e).__name__}: {e}); "
              "jalankan dengan venv skill atau pakai laporan markdown")
        return 0
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    keluar = sys.argv[2]
    os.makedirs(keluar, exist_ok=True)
    hasil = analisis_klaster(data)
    cincin = hasil["cincin_catchment"]

    fig, ax = plt.subplots(figsize=(7, 4))
    nama = list(cincin)
    ax.bar(nama, [cincin[n]["kepadatan_per_km2"] for n in nama], color="#2563eb")
    for i, n in enumerate(nama):
        ax.text(i, cincin[n]["kepadatan_per_km2"],
                f'{cincin[n]["jumlah"]} tempat\n{cincin[n]["kepadatan_per_km2"]}/km2',
                ha="center", va="bottom", fontsize=9)
    ax.set_ylabel("kepadatan tempat per km2")
    ax.set_title("Kepadatan jangkar/pesaing per cincin catchment\n"
                 "(garis lurus haversine, data Google Maps/tool)")
    fig.tight_layout()
    grafik1 = os.path.join(keluar, "grafik-kepadatan-cincin.png")
    fig.savefig(grafik1, dpi=150)
    plt.close(fig)

    penilaian = data.get("penilaian", [])
    total = {p["ide"]: sum(k["skor"] for k in p["kriteria"].values())
             for p in penilaian}
    grafik2 = None
    if total:
        fig, ax = plt.subplots(figsize=(7, 3.5))
        ax.barh(list(total), list(total.values()), color="#16a34a")
        ax.set_xlim(0, 30)
        ax.set_xlabel("skor mentah /30 (sebelum penalti keyakinan)")
        ax.set_title("Skor ide modal Rp{:,} — estimasi berlabel, bukan janji"
                     .format(data.get("budget_rupiah", 0)).replace(",", "."))
        fig.tight_layout()
        grafik2 = os.path.join(keluar, "grafik-skor-ide.png")
        fig.savefig(grafik2, dpi=150)
        plt.close(fig)

    wb = Workbook()
    tebal = Font(bold=True)
    ws = wb.active
    ws.title = "Tempat"
    ws.append(["Nama", "Peran", "Lat", "Lng", "Jarak garis lurus (m)"])
    for c in ws[1]:
        c.font = tebal
    for t in hasil["tempat_dianalisis"]:
        ws.append([t["nama"], t["peran"], t["lat"], t["lng"], t["jarak_m"]])
    ws2 = wb.create_sheet("Skor")
    ws2.append(["Ide", "Kriteria", "Skor", "Keyakinan", "Sinyal independen", "Alasan"])
    for c in ws2[1]:
        c.font = tebal
    for p in penilaian:
        for nama_k, k in p["kriteria"].items():
            ws2.append([p["ide"], nama_k, k["skor"], k.get("keyakinan"),
                        k.get("sinyal_independen"), k.get("alasan")])
        ws2.append([p["ide"], "TOTAL mentah /30", total[p["ide"]], "", "",
                    "penalti keyakinan lihat laporan v2"])
    ws3 = wb.create_sheet("Impas")
    ws3.append(["Skenario tarif antar (Rp)", "Biaya tetap/hari estimasi (Rp)",
                "Margin bersih/order estimasi (Rp)", "Order/hari untuk impas"])
    for c in ws3[1]:
        c.font = tebal
    for tarif in (10000, 15000, 20000):
        margin = round(tarif * 0.8)
        ws3.append([tarif, 10000, margin, -(-10000 // margin)])
    ws3.append(["Catatan", "estimasi katalog berlabel; tarif aplikasi dekat "
                "Rp9.000-15.000 sumber publik; bukan janji pendapatan"])
    for sheet in (ws, ws2, ws3):
        for kolom in sheet.columns:
            sheet.column_dimensions[kolom[0].column_letter].width = 28
    df = pd.DataFrame(hasil["tempat_dianalisis"])
    ws4 = wb.create_sheet("Ringkasan")
    ws4.append(["Statistik jarak garis lurus (m) — pandas", "Nilai"])
    if not df.empty:
        for nama_stat, nilai in df["jarak_m"].describe().items():
            ws4.append([nama_stat, round(float(nilai), 1)])
    workbook = os.path.join(keluar, "workbook-ide-skor-impas.xlsx")
    wb.save(workbook)
    titik = data["titik"]
    peta = folium.Map(location=[titik["lat"], titik["lng"]], zoom_start=15,
                      tiles="OpenStreetMap")
    folium.Marker([titik["lat"], titik["lng"]],
                  popup="Titik pemilik: " + str(titik.get("nama", "")),
                  icon=folium.Icon(color="blue")).add_to(peta)
    folium.Circle([titik["lat"], titik["lng"]],
                  radius=float(data.get("radius_km", 1)) * 1000,
                  color="#2563eb", fill=True, fill_opacity=0.05).add_to(peta)
    for t in hasil["tempat_dianalisis"]:
        warna = "green" if "jangkar" in t["peran"] else "red"
        folium.Marker([t["lat"], t["lng"]],
                      popup=f'{t["nama"]} — {t["jarak_m"]} m garis lurus',
                      icon=folium.Icon(color=warna)).add_to(peta)
    peta_folium = os.path.join(keluar, "peta-folium-osm.html")
    peta.save(peta_folium)
    print(json.dumps({"grafik_kepadatan": grafik1, "grafik_skor": grafik2,
                      "workbook": workbook, "peta_folium": peta_folium,
                      "mesin_klaster": hasil["klaster_dbscan"]["mesin"]},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
