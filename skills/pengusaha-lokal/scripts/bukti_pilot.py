#!/usr/bin/env python3
"""Pelacak bukti pilot 14 hari tahap 10 pelanggan pertama.

Membaca CSV per orang, menghitung funnel nyata vs target, menilai gerbang
tahap 10, dan membuat laporan bukti markdown.

CSV kolom: orang_id,tanggal_pertama,kanal,wawancara,waitlist,mencoba,
membayar,mengulang,order_berbayar,biaya_rp,waktu_menit,catatan
Nilai tahap: 1 bila tercapai, 0/kosong bila tidak.

Data contoh WAJIB dijalankan dengan --contoh; laporannya berlabel CONTOH
dan status buktinya tetap "belum terbukti". Simulasi bukan bukti.
"""
import argparse
import csv
import json
import sys

TAHAP = ["wawancara", "waitlist", "mencoba", "membayar", "mengulang"]
TARGET_DEFAULT = {
    "wawancara": 10,
    "waitlist": 10,
    "mencoba": 10,
    "membayar": 5,
    "mengulang": 2,
    "order_berbayar": 5,
    "biaya_per_membayar_maks_rp": None,
    "waktu_per_mencoba_maks_menit": None,
}


def angka(v, default=0.0):
    try:
        return float(str(v).strip().replace(".", "").replace(",", "."))
    except (ValueError, AttributeError):
        return default


def baca_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("orang_id") or "").strip()]
    return rows


def hitung(rows):
    hasil = {t: 0 for t in TAHAP}
    hasil["order_berbayar"] = 0
    hasil["biaya_rp"] = 0.0
    hasil["waktu_menit"] = 0.0
    per_kanal = {}
    for r in rows:
        for t in TAHAP:
            if angka(r.get(t)) >= 1:
                hasil[t] += 1
        hasil["order_berbayar"] += int(angka(r.get("order_berbayar")))
        hasil["biaya_rp"] += angka(r.get("biaya_rp"))
        hasil["waktu_menit"] += angka(r.get("waktu_menit"))
        kanal = (r.get("kanal") or "tidak dicatat").strip() or "tidak dicatat"
        k = per_kanal.setdefault(kanal, {t: 0 for t in TAHAP})
        for t in TAHAP:
            if angka(r.get(t)) >= 1:
                k[t] += 1
    hasil["orang_tercatat"] = len(rows)
    hasil["per_kanal"] = per_kanal
    return hasil


def persen(a, b):
    return f"{a / b * 100:.0f}%" if b else "—"


def nilai_gerbang(h, target):
    cek = []
    for t in TAHAP + ["order_berbayar"]:
        if target.get(t) is not None:
            cek.append((t, h[t], target[t], h[t] >= target[t]))
    if target.get("biaya_per_membayar_maks_rp") and h["membayar"]:
        per = h["biaya_rp"] / h["membayar"]
        cek.append(("biaya_per_membayar_rp", round(per),
                    target["biaya_per_membayar_maks_rp"],
                    per <= target["biaya_per_membayar_maks_rp"]))
    if target.get("waktu_per_mencoba_maks_menit") and h["mencoba"]:
        per = h["waktu_menit"] / h["mencoba"]
        cek.append(("waktu_per_mencoba_menit", round(per),
                    target["waktu_per_mencoba_maks_menit"],
                    per <= target["waktu_per_mencoba_maks_menit"]))
    lolos_semua = all(c[3] for c in cek)
    inti = [c for c in cek if c[0] in ("mencoba", "membayar", "mengulang")]
    bergerak = h["mencoba"] >= 3 and h["membayar"] >= 1
    if lolos_semua:
        putusan = "LOLOS gerbang tahap 10"
        keputusan = "lanjut ke tahap 100 dengan kohort bergelombang"
    elif bergerak:
        putusan = "SEBAGIAN — funnel bergerak, target belum penuh"
        keputusan = "putar arah satu hal (segmen/tawaran/harga/kanal/jam), ulangi pilot 14 hari"
    else:
        putusan = "BELUM LOLOS — permintaan belum terbukti"
        keputusan = "berhenti atau ganti segmen/masalah; jangan menambah biaya promosi"
    return cek, putusan, keputusan


def laporan(h, target, contoh, nama):
    cek, putusan, keputusan = nilai_gerbang(h, target)
    label = "CONTOH — bukan bukti" if contoh else "data pilot nyata"
    status = "belum terbukti" if contoh else (
        "terbukti" if putusan.startswith("LOLOS") else "terbukti sebagian"
        if putusan.startswith("SEBAGIAN") else "belum terbukti")
    baris = [
        f"# Laporan Bukti Pilot — {nama}",
        "",
        f"Jenis data: **{label}**. Status bukti tahap 10: **{status}**.",
        f"Orang tercatat: {h['orang_tercatat']}. Total biaya tercatat: "
        f"Rp{h['biaya_rp']:,.0f}. Total waktu founder tercatat: "
        f"{h['waktu_menit']:,.0f} menit.",
        "",
        "## Funnel nyata vs target",
        "| Tahap | Nyata | Target | Konversi dari tahap sebelumnya |",
        "|---|---:|---:|---:|",
    ]
    sebelumnya = None
    for t in TAHAP:
        konv = persen(h[t], h[sebelumnya]) if sebelumnya else "—"
        baris.append(f"| {t} | {h[t]} | {target.get(t, '—')} | {konv} |")
        sebelumnya = t
    baris.append(f"| order_berbayar (total) | {h['order_berbayar']} | "
                 f"{target.get('order_berbayar', '—')} | — |")
    if h["membayar"]:
        baris.append(f"\nBiaya per pelanggan membayar: "
                     f"Rp{h['biaya_rp'] / h['membayar']:,.0f}.")
    if h["mencoba"]:
        baris.append(f"Waktu founder per pelanggan mencoba: "
                     f"{h['waktu_menit'] / h['mencoba']:,.0f} menit.")
    baris += ["", "## Per kanal", "| Kanal | " + " | ".join(TAHAP) + " |",
              "|---|" + "---:|" * len(TAHAP)]
    for kanal, k in sorted(h["per_kanal"].items()):
        baris.append(f"| {kanal} | " + " | ".join(str(k[t]) for t in TAHAP) + " |")
    baris += ["", "## Gerbang tahap 10"]
    for nama_cek, nyata, tgt, ok in cek:
        baris.append(f"- {'LULUS' if ok else 'BELUM'} {nama_cek}: {nyata} vs target {tgt}")
    baris += ["", f"**Putusan{' (pada data contoh, bukan bukti)' if contoh else ''}: {putusan}.**",
              f"Keputusan yang disarankan: {keputusan}.",
              "",
              "Catatan: laporan ini hanya sekuat catatan per orang di CSV. "
              "Angka contoh/simulasi tidak pernah menaikkan status bukti."]
    return "\n".join(baris) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("csv", help="CSV catatan pilot per orang")
    ap.add_argument("--target", help="JSON target gerbang (opsional)")
    ap.add_argument("--contoh", action="store_true",
                    help="tandai data contoh; status bukti tetap belum terbukti")
    ap.add_argument("--nama", default="pilot 14 hari")
    ap.add_argument("--keluar", help="tulis laporan markdown ke berkas ini")
    args = ap.parse_args()

    target = dict(TARGET_DEFAULT)
    if args.target:
        with open(args.target, encoding="utf-8") as f:
            target.update(json.load(f))
    rows = baca_csv(args.csv)
    if not rows:
        print("CSV kosong: belum ada orang tercatat. Status: belum terbukti.")
        return 0
    teks = laporan(hitung(rows), target, args.contoh, args.nama)
    if args.keluar:
        with open(args.keluar, "w", encoding="utf-8") as f:
            f.write(teks)
    print(teks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
