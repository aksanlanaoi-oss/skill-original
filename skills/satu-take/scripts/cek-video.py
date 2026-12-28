#!/usr/bin/env python3
"""Verifikasi video hasil satu-take: ffprobe + frame contoh 25/50/75%.

Karya orisinal skill satu-take. Hanya pustaka standar Python.
Contoh: python3 cek-video.py hasil.mp4 --frame-ke folder-frame
"""
import argparse
import json
import os
import subprocess
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video")
    p.add_argument("--frame-ke", help="folder tujuan frame contoh PNG")
    args = p.parse_args()

    hasil = subprocess.run(
        ["ffprobe", "-v", "error", "-show_format", "-show_streams",
         "-of", "json", args.video],
        capture_output=True, text=True)
    if hasil.returncode != 0:
        sys.exit("ffprobe gagal: " + hasil.stderr.strip()[-500:])
    data = json.loads(hasil.stdout)
    durasi = float(data["format"].get("duration", 0))
    print("file     :", os.path.abspath(args.video))
    print("ukuran   : %d byte" % os.path.getsize(args.video))
    print("durasi   : %.3f detik" % durasi)
    for s in data["streams"]:
        if s["codec_type"] == "video":
            print("video    : %s %dx%d %s fps" % (
                s["codec_name"], s["width"], s["height"],
                s.get("avg_frame_rate", "?")))
        elif s["codec_type"] == "audio":
            print("audio    : %s %s Hz %s kanal" % (
                s["codec_name"], s.get("sample_rate", "?"),
                s.get("channels", "?")))

    if args.frame_ke and durasi > 0:
        os.makedirs(args.frame_ke, exist_ok=True)
        for persen in (25, 50, 75):
            tujuan = os.path.join(args.frame_ke, "frame-%d.png" % persen)
            r = subprocess.run(
                ["ffmpeg", "-y", "-v", "error",
                 "-ss", "%.3f" % (durasi * persen / 100.0),
                 "-i", args.video, "-frames:v", "1", tujuan],
                capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit("Ekstrak frame %d%% gagal: %s"
                         % (persen, r.stderr.strip()[-300:]))
            print("frame %d%% :" % persen, tujuan)
    print("Periksa frame contoh dengan mata: jangkar terlihat, teks "
          "terbaca, tidak ada frame kosong.")


if __name__ == "__main__":
    main()
