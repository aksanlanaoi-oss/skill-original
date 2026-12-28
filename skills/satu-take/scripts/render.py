#!/usr/bin/env python3
"""Render komposisi satu-take (HTML dengan parameter ?t=detik) menjadi MP4.

Karya orisinal skill satu-take. Hanya pustaka standar Python.
Membutuhkan Chromium headless (chrome-headless-shell / chromium / chrome)
dan ffmpeg di PATH.

Contoh uji kecil:
  python3 render.py ../templates/komposisi-vertikal.html uji.mp4 \
      --durasi 6 --fps 12 --lebar 540 --tinggi 960
Contoh serah:
  python3 render.py komposisi.html hasil.mp4 \
      --durasi 15 --fps 30 --lebar 1080 --tinggi 1920 --audio narasi.wav
"""
import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile


def cari_chromium():
    for nama in ("chrome-headless-shell", "chromium", "chromium-browser",
                 "google-chrome", "chrome"):
        jalur = shutil.which(nama)
        if jalur:
            return jalur
    pola = os.path.expanduser(
        "~/.cache/ms-playwright/chromium_headless_shell-*/"
        "chrome-headless-shell-linux64/chrome-headless-shell")
    kandidat = sorted(glob.glob(pola))
    if kandidat:
        return kandidat[-1]
    pola = os.path.expanduser(
        "~/.cache/ms-playwright/chromium-*/chrome-linux/chrome")
    kandidat = sorted(glob.glob(pola))
    return kandidat[-1] if kandidat else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("html", help="file komposisi HTML (mendukung ?t=detik)")
    p.add_argument("keluar", help="file MP4 hasil")
    p.add_argument("--durasi", type=float, required=True, help="detik")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--lebar", type=int, default=1080)
    p.add_argument("--tinggi", type=int, default=1920)
    p.add_argument("--audio", help="file audio opsional (narasi/musik)")
    p.add_argument("--chromium", help="jalur binary Chromium headless")
    args = p.parse_args()

    chromium = args.chromium or cari_chromium()
    if not chromium:
        sys.exit("Chromium headless tidak ditemukan; beri --chromium JALUR")
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg tidak ditemukan di PATH")

    html_abs = os.path.abspath(args.html)
    jumlah_frame = max(1, round(args.durasi * args.fps))

    with tempfile.TemporaryDirectory(prefix="satu-take-") as tmp:
        for i in range(jumlah_frame):
            t = i / args.fps
            png = os.path.join(tmp, "frame-%05d.png" % i)
            url = "file://%s?t=%.4f" % (html_abs, t)
            perintah = [
                chromium, "--headless", "--disable-gpu", "--no-sandbox",
                "--hide-scrollbars",
                "--window-size=%d,%d" % (args.lebar, args.tinggi),
                "--virtual-time-budget=2000",
                "--screenshot=" + png, url,
            ]
            hasil = subprocess.run(perintah, capture_output=True, text=True)
            if hasil.returncode != 0 or not os.path.exists(png):
                sys.exit("Gagal render frame %d (t=%.3f): %s"
                         % (i, t, hasil.stderr.strip()[-500:]))
            if i % 30 == 0 or i == jumlah_frame - 1:
                print("frame %d/%d" % (i + 1, jumlah_frame), flush=True)

        perintah = ["ffmpeg", "-y", "-framerate", str(args.fps),
                    "-i", os.path.join(tmp, "frame-%05d.png")]
        if args.audio:
            perintah += ["-i", args.audio]
        perintah += ["-c:v", "libx264", "-pix_fmt", "yuv420p",
                     "-r", str(args.fps), "-movflags", "+faststart"]
        if args.audio:
            perintah += ["-c:a", "aac", "-shortest"]
        perintah.append(os.path.abspath(args.keluar))
        hasil = subprocess.run(perintah, capture_output=True, text=True)
        if hasil.returncode != 0:
            sys.exit("ffmpeg gagal: " + hasil.stderr.strip()[-800:])

    print("Selesai:", os.path.abspath(args.keluar))


if __name__ == "__main__":
    main()
