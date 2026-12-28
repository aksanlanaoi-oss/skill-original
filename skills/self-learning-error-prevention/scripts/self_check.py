#!/usr/bin/env python3
"""Self-check sebelum mengirim hasil: cetak daftar periksa untuk tugas ini.

Pakai:
  self_check.py "nama tugas"
Jawab tiap poin dengan jujur sebelum hasil dikirim. Ada yang 'tidak'?
Perbaiki dulu, baru kirim.
"""
import sys

POIN = [
    "Semua instruksi terpenuhi, termasuk format, larangan, dan urutan?",
    "Sudah cek koreksi lama untuk tugas serupa (catatan_koreksi.py cari)?",
    "Tidak ada kesalahan lama yang terulang di hasil ini?",
    "Hasil sesuai permintaan pengguna, bukan tafsiran sendiri?",
    "Tidak ada informasi dibuat-buat; yang belum terverifikasi ditandai jelas?",
    "Hasil sudah diperiksa/dibuktikan (file ada, angka dari tool, status terverifikasi)?",
    "Tidak ada bagian yang perlu diperbaiki sebelum dikirim?",
]


def main():
    tugas = sys.argv[1] if len(sys.argv) > 1 else "tugas ini"
    print(f"Self-check sebelum mengirim: {tugas}")
    for i, p in enumerate(POIN, 1):
        print(f"  [ ] {i}. {p}")
    print("Semua 'ya' -> kirim. Ada 'tidak' -> perbaiki dulu, jangan kirim hasil yang diketahui salah.")


if __name__ == "__main__":
    main()
