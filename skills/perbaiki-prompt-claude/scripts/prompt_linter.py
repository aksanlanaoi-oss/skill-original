#!/usr/bin/env python3
"""Linter kelengkapan anatomi prompt. Python stdlib saja, tanpa API key.

Pemakaian:
  python3 prompt_linter.py prompt.txt
  python3 prompt_linter.py --text "Edit video ini jadi bagus"
  echo "..." | python3 prompt_linter.py -
  python3 prompt_linter.py --json prompt.txt

Skor 0-100 dari 10 komponen anatomi. Ini alat cek kelengkapan struktur,
bukan vonis kualitas mutlak: prompt pendek yang jelas bisa lebih baik
daripada prompt panjang yang bertele-tele.
"""

import argparse
import json
import re
import sys

# (kunci, label, bobot, pola regex, saran bila hilang)
COMPONENTS = [
    ("peran", "Peran (Role)", 10,
     r"<peran>|<role>|kamu adalah|kamu seorang|bertindak sebagai|berperan sebagai|you are a|you are an",
     "Tambahkan satu kalimat peran, mis. 'Kamu editor video profesional...'"),
    ("tujuan", "Tujuan / hasil akhir (Task)", 15,
     r"<tujuan>|<task>|hasil akhir|tujuan|buatkan|buatlah|hasilkan|kerjakan|edit|install|perbaiki|tulis|analisis|riset",
     "Sebutkan benda hasil yang bisa dinilai, bukan aktivitas kabur."),
    ("konteks", "Konteks / data (Context)", 15,
     r"<konteks>|<context>|<data>|konteks|penonton|pembaca|file sumber|bahan|isi video|produk|budget|margin|level saya|mesin saya",
     "Tambahkan latar dan bahan: untuk siapa, file/data apa, fakta yang sudah diketahui."),
    ("tugas", "Tugas langkah", 10,
     r"<tugas>|langkah|^\s*1\.\s|pertama|kemudian|lalu|setelah itu|urutan",
     "Uraikan urutan kerja bila urutan penting, pakai daftar bernomor."),
    ("reasoning", "Reasoning / cara menganalisis", 10,
     r"<reasoning>|sebelum menjawab|sebelum menyimpulkan|bandingkan|periksa dulu|hitung dulu|analisis dulu|pertimbangkan",
     "Tambahkan cara menganalisis sebelum menjawab: bandingkan, periksa, hitung."),
    ("batasan", "Batasan / larangan", 15,
     r"<batasan>|<stop_conditions>|batasan|jangan|tanpa|dilarang|tidak boleh|hanya boleh|maksimal|batas",
     "Sebutkan larangan terpenting beserta alasannya, mis. tanpa musik baru."),
    ("stop", "Stop conditions / gerbang persetujuan", 10,
     r"<stop_conditions>|berhenti dan tanya|berhenti sebelum|tanya dulu|persetujuan|setuju|izin|gerbang|diam bukan",
     "Tulis kapan berhenti dan bertanya, dan tindakan yang butuh persetujuan bos."),
    ("format", "Format output / bahasa", 5,
     r"<format_output>|<output>|format|bahasa indonesia|berbentuk|laporan|tabel|poin|paragraf|panjang",
     "Sebutkan bahasa, bentuk, dan panjang jawaban yang diinginkan."),
    ("contoh", "Contoh hasil", 5,
     r"<contoh>|<example>|contoh:|misalnya|acuan|seperti ini",
     "Beri satu contoh hasil yang benar bila gaya/format sulit dijelaskan."),
    ("kriteria", "Kriteria selesai / verifikasi", 5,
     r"<kriteria_selesai>|kriteria|anggap selesai|verifikasi|terukur|terbukti|lolos|cek dulu|sebelum mengklaim",
     "Tambahkan ukuran selesai yang bisa dicek dan cara memverifikasinya."),
]


def lint(text):
    low = text.lower()
    results = []
    score = 0
    for key, label, weight, pattern, advice in COMPONENTS:
        found = re.search(pattern, low, re.MULTILINE) is not None
        gained = weight if found else 0
        score += gained
        results.append({
            "komponen": key,
            "label": label,
            "bobot": weight,
            "ada": found,
            "skor": gained,
            "saran": None if found else advice,
        })
    placeholders = re.findall(r"\[ISI:[^\]]*\]", text)
    vague = sorted(set(re.findall(
        r"\b(bagus|profesional|setara|keren|menarik|berkualitas)\b", low)))
    return {
        "skor_total": score,
        "skor_maksimum": sum(w for _, _, w, _, _ in COMPONENTS),
        "komponen": results,
        "placeholder_isi": placeholders,
        "kata_kabur": vague,
        "catatan": (
            "Kata sifat kabur ditemukan; terjemahkan menjadi kriteria terukur."
            if vague and score < 80 else
            "Struktur lengkap. Skor tinggi tidak menjamin isi prompt benar; "
            "tetap periksa fakta dan [ISI: ...]."
            if score >= 80 else
            "Lengkapi komponen yang hilang, terutama batasan, stop conditions, "
            "dan kriteria selesai untuk pekerjaan besar."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description="Linter anatomi prompt")
    parser.add_argument("path", nargs="?", help="Path file prompt, atau - untuk stdin")
    parser.add_argument("--text", help="Teks prompt langsung")
    parser.add_argument("--json", action="store_true", help="Keluaran JSON")
    args = parser.parse_args()

    if args.text:
        text = args.text
    elif args.path == "-" or args.path is None:
        text = sys.stdin.read()
    else:
        with open(args.path, encoding="utf-8") as fh:
            text = fh.read()

    report = lint(text)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"Skor anatomi prompt: {report['skor_total']}/{report['skor_maksimum']}")
    for item in report["komponen"]:
        mark = "OK  " if item["ada"] else "HILANG"
        print(f"[{mark}] {item['label']} ({item['skor']}/{item['bobot']})")
        if item["saran"]:
            print(f"        Saran: {item['saran']}")
    if report["placeholder_isi"]:
        print("Perlu diisi pengguna:", ", ".join(report["placeholder_isi"]))
    if report["kata_kabur"]:
        print("Kata kabur terdeteksi:", ", ".join(report["kata_kabur"]))
    print("Catatan:", report["catatan"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
