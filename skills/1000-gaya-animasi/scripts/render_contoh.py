#!/usr/bin/env python3
"""Render contoh video vertikal 720x1280 dari gaya terpilih.

Contoh:
  ~/workspace/editing-pro-venv/bin/python render_contoh.py --id gaya-0002 --durasi 6 --out /tmp/contoh.mp4
  ~/workspace/editing-pro-venv/bin/python render_contoh.py --id gaya-0001 --judul "3 TOKOH" --caption "Tokohnya tiga suaranya satu"
Butuh PIL (editing-pro-venv) dan ffmpeg di PATH.
"""
import argparse, math, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from gaya_lib import load_catalog

W, H, FPS = 720, 1280, 30
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def main():
    ap = argparse.ArgumentParser(description="Render contoh gaya animasi")
    ap.add_argument("--id", default="gaya-0001")
    ap.add_argument("--judul", default="")
    ap.add_argument("--caption", default="Ini contoh gaya animasi pilihanmu")
    ap.add_argument("--durasi", type=float, default=6.0)
    ap.add_argument("--out", default="/tmp/contoh-gaya.mp4")
    a = ap.parse_args()

    from PIL import Image, ImageDraw, ImageFont
    styles = load_catalog()
    style = next((s for s in styles if s["id"] == a.id), None)
    if style is None:
        print(f"gaya {a.id} tidak ditemukan"); sys.exit(1)
    pal = style["palet"]
    bg, main, accent, text = (hex2rgb(pal[k]) for k in ("latar", "utama", "aksen", "teks"))
    font_path = FONT_SERIF if style["font"] == "serif-display" else (
        FONT_MONO if style["font"] == "mono-teknis" else FONT_BOLD)
    title = a.judul or style["keluarga"].replace("-", " ").upper()
    words = a.caption.split()
    frames = int(a.durasi * FPS)

    with tempfile.TemporaryDirectory() as tmp:
        for fr in range(frames):
            t = fr / FPS
            p = t / a.durasi
            img = Image.new("RGB", (W, H), bg)
            d = ImageDraw.Draw(img)
            # titik latar halus
            for gx in range(0, W, 36):
                for gy in range(0, H, 36):
                    d.ellipse([gx, gy, gx + 3, gy + 3], fill=tuple(min(255, c + 18) for c in bg))
            # label keluarga
            tag = style["keluarga"].upper()
            d.rounded_rectangle([45, 70, 45 + len(tag) * 17 + 36, 118], 24, fill=main)
            d.text((63, 80), tag, font=ImageFont.truetype(FONT_BOLD, 26), fill=(0, 0, 0))
            # judul dengan gerakan masuk sesuai gaya
            motion = style["gerakan_masuk"]
            if motion == "hantam":
                scale = 1.6 - 0.6 * min(1.0, t * 3)
            elif motion == "memantul":
                scale = 1.0 + 0.18 * abs(math.sin(t * 5)) * max(0.0, 1 - t / 2)
            elif motion == "memudar-zoom":
                scale = 0.8 + 0.2 * min(1.0, t / 2)
            elif motion == "berputar-masuk":
                scale = 0.7 + 0.3 * min(1.0, t * 2)
            else:  # meluncur
                scale = 1.0
            size = max(24, int(72 * scale))
            ftitle = ImageFont.truetype(font_path, size)
            slide = int((1 - min(1.0, t * 2)) * -400) if motion == "meluncur" else 0
            d.text((45 + slide, 200), title, font=ftitle, fill=text)
            d.text((45, 320), style["nama"][:44], font=ImageFont.truetype(FONT_BOLD, 30), fill=main)
            # panel + chip
            d.rounded_rectangle([45, 420, 675, 820], 28, outline=main, width=3)
            for i, label in enumerate([style["palet"]["nama"], style["gerakan_masuk"], style["transisi"]]):
                y = 480 + i * 110
                col = [main, accent, text][i]
                d.rounded_rectangle([90, y, 630, y + 72], 14, outline=col, width=3)
                for k in range(3):
                    bh = 16 + int(14 * abs(math.sin(t * 4 + k + i)))
                    d.line([120 + k * 16, y + 36 - bh // 2, 120 + k * 16, y + 36 + bh // 2], fill=col, width=5)
                d.text((190, y + 16), label.upper(), font=ImageFont.truetype(FONT_BOLD, 32), fill=text)
            # caption karaoke sorot
            d.rounded_rectangle([45, 930, 675, 1130], 24, outline=accent, width=3)
            hi = min(len(words) - 1, int(p * len(words))) if words else -1
            x, y = 80, 975
            fc = ImageFont.truetype(FONT_BOLD, 38)
            for i, w in enumerate(words):
                ww = d.textbbox((0, 0), w, font=fc)[2]
                if x + ww > 645:
                    x, y = 80, y + 62
                if i == hi and style["gaya_caption"] in ("karaoke-sorot", "kata-per-kata"):
                    d.rounded_rectangle([x - 7, y - 5, x + ww + 7, y + 50], 9, fill=main)
                    d.text((x, y), w, font=fc, fill=(0, 0, 0))
                else:
                    d.text((x, y), w, font=fc, fill=text)
                x += ww + 14
            img.save(f"{tmp}/{fr:04d}.png")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(a.durasi),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-shortest", a.out], check=True)
    print(f"render selesai: {a.out} | gaya {style['id']} {style['nama']} | {W}x{H} {a.durasi}s")


if __name__ == "__main__":
    main()
