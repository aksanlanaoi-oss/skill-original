#!/usr/bin/env python3
"""Kalkulator Meta Ads budget terbatas — orisinal, lokal, tanpa API.

Subcommand:
  breakeven  margin, CPA maksimum, break-even ROAS, penjualan impas uji
  funnel     simulasi impresi/klik/konversi dari budget, CPM, CTR, CVR
  utm        bangun URL UTM rapi
  evaluate   aturan kill/scale dari hasil uji (spend, klik, konversi, CPA maks)
  template    tulis template log eksperimen CSV
Semua angka masukan dari pengguna; script tidak mengarang data bisnis.
"""
import argparse
import csv
import math
import sys
from urllib.parse import quote, urlencode, urlparse, parse_qsl, urlunparse


def rp(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")


def cmd_breakeven(a):
    margin = a.harga - a.biaya_per_penjualan
    if margin <= 0:
        print("STOP: margin <= 0. Iklan berbayar tidak bisa impas; perbaiki harga/biaya dulu.")
        return 1
    cpa_max = margin
    roas_be = a.harga / margin
    print(f"Harga jual              : {rp(a.harga)}")
    print(f"Biaya per penjualan     : {rp(a.biaya_per_penjualan)} (fee platform, kirim, dll)")
    print(f"Margin per penjualan    : {rp(margin)}")
    print(f"CPA maksimum (impas)    : {rp(cpa_max)}  <- biaya iklan per pembeli tidak boleh lewat ini")
    print(f"Break-even ROAS         : {roas_be:.2f}x")
    if a.budget_uji:
        sales_be = a.budget_uji / margin
        print(f"Budget uji              : {rp(a.budget_uji)}")
        print(f"Penjualan untuk impas   : {sales_be:.2f} -> {math.ceil(sales_be)} pembeli")
        if a.cpc:
            clicks = a.budget_uji / a.cpc
            print(f"Perkiraan klik (CPC {rp(a.cpc)}): {clicks:.0f} klik")
            print(f"CVR klik->beli dibutuhkan: {sales_be / clicks * 100:.1f}%")
            if sales_be / clicks > 0.05:
                print("PERINGATAN: CVR dibutuhkan >5% itu tinggi untuk traffic dingin.")
                print("Pertimbangkan: naikkan harga/bundle, tujuan chat WA (lead lebih murah")
                print("dari pembelian langsung), atau uji ini murni validasi kreatif/klik,")
                print("bukan janji profit.")
    return 0


def cmd_funnel(a):
    impressions = a.budget / a.cpm * 1000
    clicks = impressions * a.ctr / 100
    conv = clicks * a.cvr / 100
    cpc = a.budget / clicks if clicks else float("inf")
    cpa = a.budget / conv if conv else float("inf")
    print(f"Budget {rp(a.budget)} | CPM {rp(a.cpm)} | CTR {a.ctr}% | CVR {a.cvr}%")
    print(f"Impresi ~{impressions:,.0f} -> klik ~{clicks:.0f} (CPC ~{rp(cpc)}) "
          f"-> konversi ~{conv:.2f} (CPA ~{rp(cpa) if conv else 'tak terhingga'})")
    if a.cpa_maks:
        verdict = "di bawah CPA maksimum, layak diuji" if cpa <= a.cpa_maks else \
            "DI ATAS CPA maksimum, rugi bila asumsi ini benar"
        print(f"CPA maksimum {rp(a.cpa_maks)}: simulasi {verdict}.")
    print("Catatan: CPM/CTR/CVR adalah asumsi uji, bukan janji hasil.")
    return 0


def cmd_utm(a):
    parts = urlparse(a.url)
    q = dict(parse_qsl(parts.query))
    q.update({
        "utm_source": a.source, "utm_medium": a.medium,
        "utm_campaign": a.campaign, "utm_content": a.content,
    })
    if a.term:
        q["utm_term"] = a.term
    print(urlunparse(parts._replace(query=urlencode(q, quote_via=quote))))
    return 0


def cmd_evaluate(a):
    """Aturan kill/scale budget terbatas. Ambang disengaja konservatif."""
    cpc = a.spend / a.klik if a.klik else float("inf")
    cpa = a.spend / a.konversi if a.konversi else None
    print(f"Spend {rp(a.spend)} | klik {a.klik} (CPC {rp(cpc) if a.klik else '-'}) | "
          f"konversi {a.konversi}" + (f" (CPA {rp(cpa)})" if cpa else ""))
    if a.klik < 30 and a.spend < a.cpa_maks:
        print("KEPUTUSAN: data belum cukup. Jangan kill/scale; kumpulkan minimal "
              "~30 klik atau spend sebesar 1x CPA maksimum dulu.")
    elif a.konversi == 0 and a.spend >= 2 * a.cpa_maks:
        print("KEPUTUSAN: KILL. Spend sudah 2x CPA maksimum tanpa konversi.")
    elif a.konversi == 0 and a.spend >= a.cpa_maks:
        print("KEPUTUSAN: waspada. 1x CPA maksimum tanpa konversi; beri batas "
              "terakhir 2x CPA maksimum, lalu kill bila tetap nol.")
    elif cpa and cpa <= 0.7 * a.cpa_maks and a.konversi >= 3:
        print("KEPUTUSAN: SCALE bertahap +20-30% budget, jangan ubah kreatif/target "
              "bersamaan. Pantau CPA 2-3 hari; bila naik lewat CPA maksimum, turunkan.")
    elif cpa and cpa <= a.cpa_maks:
        print("KEPUTUSAN: TAHAN. CPA masih impas/untung tapi konversi sedikit; "
              "kumpulkan data, siapkan 1 varian hook baru, jangan scale agresif.")
    else:
        print("KEPUTUSAN: KILL atau perbaiki penawaran/landing dulu. CPA di atas "
              "maksimum berarti tiap pembeli menambah rugi.")
    print("Ingat: keputusan akhir tetap persetujuan bos (pengguna) untuk nominalnya.")
    return 0


def cmd_template(a):
    rows = [[
        "tanggal", "campaign", "angle", "hook", "budget_harian", "spend",
        "impresi", "klik", "ctr_persen", "cpc", "konversi", "cpa",
        "cpa_maksimum", "keputusan_kill_tahan_scale", "catatan",
    ]]
    with open(a.path, "w", newline="") as f:
        csv.writer(f).writerows(rows)
    print(f"Template log eksperimen ditulis: {a.path}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("breakeven")
    b.add_argument("--harga", type=float, required=True)
    b.add_argument("--biaya-per-penjualan", type=float, default=0)
    b.add_argument("--budget-uji", type=float)
    b.add_argument("--cpc", type=float)
    b.set_defaults(fn=cmd_breakeven)

    f = sub.add_parser("funnel")
    f.add_argument("--budget", type=float, required=True)
    f.add_argument("--cpm", type=float, required=True)
    f.add_argument("--ctr", type=float, required=True, help="persen, mis. 1.5")
    f.add_argument("--cvr", type=float, required=True, help="persen klik->konversi")
    f.add_argument("--cpa-maks", type=float)
    f.set_defaults(fn=cmd_funnel)

    u = sub.add_parser("utm")
    u.add_argument("--url", required=True)
    u.add_argument("--source", default="facebook")
    u.add_argument("--medium", default="cpc")
    u.add_argument("--campaign", required=True)
    u.add_argument("--content", required=True)
    u.add_argument("--term")
    u.set_defaults(fn=cmd_utm)

    e = sub.add_parser("evaluate")
    e.add_argument("--spend", type=float, required=True)
    e.add_argument("--klik", type=int, required=True)
    e.add_argument("--konversi", type=int, required=True)
    e.add_argument("--cpa-maks", type=float, required=True)
    e.set_defaults(fn=cmd_evaluate)

    t = sub.add_parser("template")
    t.add_argument("--path", default="log-eksperimen-iklan.csv")
    t.set_defaults(fn=cmd_template)

    a = p.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
