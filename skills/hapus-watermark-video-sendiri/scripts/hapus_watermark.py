#!/usr/bin/env python3
"""Hapus watermark dari video milik sendiri / berizin tertulis.

Metode lokal CPU:
  delogo  - filter FFmpeg delogo per kotak (interpolasi tepi, paling cepat)
  opencv  - OpenCV inpaint Telea/NS per frame + EMA temporal anti-flicker
  deteksi - template matching OpenCV untuk menemukan kotak watermark statis
            dari potongan contoh (semi-otomatis), median dari beberapa frame

Gerbang kepemilikan: wajib flag --milik-sendiri sebagai pernyataan bahwa
video ini milik pengguna atau ada izin tertulis untuk mengeditnya.
"""
import argparse
import json
import subprocess
import sys
import time

import cv2
import numpy as np


def parse_rect(text):
    parts = [int(v) for v in text.split(",")]
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("kotak harus x,y,w,h")
    return tuple(parts)


def probe(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height,r_frame_rate",
         "-show_entries", "format=duration", "-of", "json", path],
        text=True)
    data = json.loads(out)
    stream = data["streams"][0]
    num, den = stream["r_frame_rate"].split("/")
    return stream["width"], stream["height"], float(num) / float(den), float(data["format"]["duration"])


def run_delogo(src, dst, rects, band=4):
    # FFmpeg 9.1 delogo tidak punya opsi band; margin diterapkan dengan
    # memperluas kotak, dijepit ke dalam frame.
    width, height, _, _ = probe(src)
    expanded = []
    for x, y, w, h in rects:
        x0, y0 = max(0, x - band), max(0, y - band)
        x1, y1 = min(width, x + w + band), min(height, y + h + band)
        expanded.append((x0, y0, x1 - x0, y1 - y0))
    filters = ",".join(
        f"delogo=x={x}:y={y}:w={w}:h={h}:show=0"
        for x, y, w, h in expanded)
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", filters,
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", "-c:a", "copy", dst]
    start = time.time()
    subprocess.run(cmd, check=True)
    return time.time() - start


def run_opencv(src, dst, rects, method="telea", radius=6, ema=0.35, dilate=3,
               mask_path=None):
    width, height, fps, _ = probe(src)
    if mask_path:
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
        if mask is None or mask.shape != (height, width):
            raise SystemExit("mask harus PNG grayscale seukuran frame video")
        mask = np.where(mask > 127, 255, 0).astype(np.uint8)
    else:
        mask = np.zeros((height, width), dtype=np.uint8)
        for x, y, w, h in rects:
            mask[y:y + h, x:x + w] = 255
    if dilate > 0:
        kernel = np.ones((dilate, dilate), np.uint8)
        mask = cv2.dilate(mask, kernel)
    flag = cv2.INPAINT_TELEA if method == "telea" else cv2.INPAINT_NS

    dec = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo",
         "-pix_fmt", "bgr24", "-"],
        stdout=subprocess.PIPE)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
         "-s", f"{width}x{height}", "-r", str(fps), "-i", "-",
         "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264",
         "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
         "-c:a", "copy", "-shortest", dst],
        stdin=subprocess.PIPE)
    frame_size = width * height * 3
    prev_roi = None
    frames = 0
    start = time.time()
    ys, xs = np.where(mask > 0)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    roi_mask = mask[y0:y1, x0:x1] > 0
    while True:
        raw = dec.stdout.read(frame_size)
        if len(raw) < frame_size:
            break
        frame = np.frombuffer(raw, dtype=np.uint8).reshape(height, width, 3).copy()
        filled = cv2.inpaint(frame, mask, radius, flag)
        roi = filled[y0:y1, x0:x1].astype(np.float32)
        if prev_roi is not None and ema > 0:
            blended = ema * roi + (1 - ema) * prev_roi
            region = filled[y0:y1, x0:x1]
            region[roi_mask] = blended[roi_mask].astype(np.uint8)
            prev_roi = blended
        else:
            prev_roi = roi
        enc.stdin.write(filled.tobytes())
        frames += 1
    dec.stdout.close()
    enc.stdin.close()
    dec.wait()
    enc.wait()
    if enc.returncode != 0:
        raise RuntimeError("ffmpeg encode gagal")
    return time.time() - start, frames


def make_mask(src, dst, rects, samples=25, threshold=18):
    """Mask rapat untuk watermark statis: piksel yang konsisten berbeda
    dari median temporal latar bergerak, hanya di dalam kotak yang ditandai."""
    width, height, _, _ = probe(src)
    cap = cv2.VideoCapture(src)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    frames = []
    for i in range(samples):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (i + 0.5) / samples))
        ok, frame = cap.read()
        if ok:
            frames.append(frame)
    cap.release()
    stack = np.stack(frames)
    plate = np.median(stack, axis=0)
    diff = np.median(np.abs(stack.astype(np.float32) - plate), axis=0).max(axis=2)
    # watermark statis ikut masuk median, jadi bandingkan juga kecerahan
    # konsisten: piksel jauh lebih terang/gelap dari sekitarnya di plate.
    gray = cv2.cvtColor(plate.astype(np.uint8), cv2.COLOR_BGR2GRAY)
    local = cv2.GaussianBlur(gray, (0, 0), 6)
    contrast = np.abs(gray.astype(np.float32) - local.astype(np.float32))
    mask = np.zeros((height, width), dtype=np.uint8)
    for x, y, w, h in rects:
        region = (contrast[y:y + h, x:x + w] > threshold)
        mask[y:y + h, x:x + w] = np.where(region, 255, 0).astype(np.uint8)
    mask = cv2.dilate(mask, np.ones((3, 3), np.uint8))
    cv2.imwrite(dst, mask)
    return {"piksel_mask": int((mask > 0).sum()),
            "persen_frame": round(float((mask > 0).mean() * 100), 3)}


def detect_template(video, template_path, samples=9, threshold=0.6):
    template = cv2.imread(template_path, cv2.IMREAD_GRAYSCALE)
    if template is None:
        raise SystemExit(f"template tidak terbaca: {template_path}")
    cap = cv2.VideoCapture(video)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    hits = []
    for i in range(samples):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (i + 0.5) / samples))
        ok, frame = cap.read()
        if not ok:
            continue
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        res = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
        _, best, _, loc = cv2.minMaxLoc(res)
        if best >= threshold:
            hits.append((loc[0], loc[1], float(best)))
    cap.release()
    if not hits:
        return None
    xs = sorted(h[0] for h in hits)
    ys = sorted(h[1] for h in hits)
    return {
        "x": xs[len(xs) // 2], "y": ys[len(ys) // 2],
        "w": int(template.shape[1]), "h": int(template.shape[0]),
        "hits": len(hits), "samples": samples,
        "score_median": sorted(h[2] for h in hits)[len(hits) // 2],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--milik-sendiri", action="store_true",
                        help="pernyataan video milik sendiri / ada izin tertulis")
    sub = parser.add_subparsers(dest="mode", required=True)

    p = sub.add_parser("delogo")
    p.add_argument("src"); p.add_argument("dst")
    p.add_argument("--kotak", type=parse_rect, action="append", required=True)
    p.add_argument("--band", type=int, default=4)

    p = sub.add_parser("opencv")
    p.add_argument("src"); p.add_argument("dst")
    p.add_argument("--kotak", type=parse_rect, action="append", default=[])
    p.add_argument("--mask", help="PNG mask rapat, putih = area dihapus")
    p.add_argument("--metode", choices=["telea", "ns"], default="telea")
    p.add_argument("--radius", type=int, default=6)
    p.add_argument("--ema", type=float, default=0.35)

    p = sub.add_parser("mask")
    p.add_argument("src"); p.add_argument("dst")
    p.add_argument("--kotak", type=parse_rect, action="append", required=True)
    p.add_argument("--ambang", type=int, default=18)

    p = sub.add_parser("deteksi")
    p.add_argument("src"); p.add_argument("template")
    p.add_argument("--sampel", type=int, default=9)

    args = parser.parse_args()
    if not args.milik_sendiri:
        sys.exit("Berhenti: tambahkan --milik-sendiri hanya bila video ini "
                 "milikmu sendiri atau kamu punya izin tertulis mengeditnya.")
    if args.mode == "delogo":
        elapsed = run_delogo(args.src, args.dst, args.kotak, args.band)
        print(json.dumps({"mode": "delogo", "detik_proses": round(elapsed, 2)}))
    elif args.mode == "opencv":
        if not args.kotak and not args.mask:
            sys.exit("opencv butuh --kotak atau --mask")
        elapsed, frames = run_opencv(args.src, args.dst, args.kotak,
                                     args.metode, args.radius, args.ema,
                                     mask_path=args.mask)
        print(json.dumps({"mode": "opencv", "metode": args.metode,
                          "frame": frames, "detik_proses": round(elapsed, 2)}))
    elif args.mode == "mask":
        print(json.dumps(make_mask(args.src, args.dst, args.kotak,
                                   threshold=args.ambang)))
    else:
        print(json.dumps(detect_template(args.src, args.template, args.sampel)))


if __name__ == "__main__":
    main()
