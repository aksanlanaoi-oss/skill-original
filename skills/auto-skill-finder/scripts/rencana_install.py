#!/usr/bin/env python3
"""Susun rencana install tertulis dari kandidat terpilih sebelum eksekusi.

Masukan JSON: {"nama":..., "repo":"https://github.com/...", "lisensi":"MIT",
"jenis":"skill|library|cli|aplikasi", "perintah_uji":"..."}
Keluaran: rencana langkah teks. Stdlib saja, tanpa jaringan, tidak
menjalankan apa pun.
"""
import json
import sys


def rencana(k):
    nama = k.get("nama", "tool")
    folder = k.get("folder") or f"open-source-apps/{nama}"
    jenis = k.get("jenis", "library")
    tujuan = ("custom-skills/" + nama) if jenis == "skill" else folder
    langkah = [
        f"Rencana install: {nama}",
        f"Repo      : {k.get('repo', '(isi URL repo resmi)')}",
        f"Lisensi   : {k.get('lisensi', '(verifikasi dari file LICENSE)')}",
        f"Tujuan    : {tujuan}",
        "",
        "1. Baca README, LICENSE, dan script install/postinstall. Catat unduhan,",
        "   folder yang ditulis, telemetri, dan permintaan kredensial.",
        "2. Pastikan tidak wajib API key, tidak meminta kartu, tidak berbayar.",
        f"3. Clone/unduh versi rilis stabil ke {tujuan}.",
        "4. Install lengkap dengan dependensi di folder/venv lokal itu saja;",
        "   jangan ubah konfigurasi sistem/agent tanpa perintah pengguna.",
        f"5. Uji nyata terkecil: {k.get('perintah_uji', '(contoh relevan perintah pengguna)')}",
        "6. Periksa keluaran uji; bila gagal, perbaiki atau ganti kandidat.",
        "7. Kerjakan perintah pengguna memakai tool ini sampai terverifikasi.",
        "8. Laporkan: terinstall, repo, lisensi, hasil uji, kandidat dilewati+alasan.",
        "",
        "Berhenti dan tanya pengguna bila muncul: login, kontrak, pembayaran,",
        "kartu, API key wajib, atau data identitas.",
    ]
    return "\n".join(langkah)


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = json.load(sys.stdin)
    print(rencana(data))


if __name__ == "__main__":
    main()
