#!/usr/bin/env python3
"""Analisis gerak 30fps: kontak Warrior + titik potong Maftuh.
Jalankan dengan editing-pro-venv (OpenCV + scipy)."""
import json, os
import cv2
import numpy as np
from scipy.signal import find_peaks

OUT = os.path.expanduser("~/workspace/your_files/uji-editing-presisi")
FPS = 30.0

# Kejadian SFX v2 kemarin pada klip Warrior 20 dtk (dari buat_ab_sfx_v2.py)
WARRIOR_EVENTS = [
    (3.4,"kick"),(4.6,"punch"),(5.6,"kick"),(7.2,"punch"),(8.4,"scuffle"),
    (9.8,"punch"),(11.2,"punch"),(12.6,"scuffle"),(14.2,"punch"),
    (15.6,"kick"),(18.2,"fall"),(19.3,"scuffle"),
]

def motion_curve(path, crop=None, max_frames=None):
    cap = cv2.VideoCapture(path)
    prev, curve, frames = None, [], []
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok or (max_frames and i >= max_frames):
            break
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        if crop:
            x0,x1,y0,y1 = crop; g = g[y0:y1, x0:x1]
        g = cv2.resize(g, (320, 180))
        g = cv2.GaussianBlur(g, (5,5), 0)
        if prev is not None:
            curve.append(float(np.mean(cv2.absdiff(g, prev))))
            frames.append(fr)
        prev = g; i += 1
    cap.release()
    return np.array(curve), frames  # curve[k] = gerak frame k -> k+1

def main():
    warrior = os.path.expanduser("~/workspace/your_files/uji-sound-design/warrior-sesudah-sfxv2.mp4")
    # buang bar letterbox + area subtitle: gambar 2.39:1 dalam 854x480
    curve, frames = motion_curve(warrior, crop=(40, 814, 70, 410))
    smooth = np.convolve(curve, np.ones(3)/3, mode="same")
    peaks, props = find_peaks(smooth, distance=6, prominence=1.0)
    print(f"Warrior: {len(curve)} frame dianalisis, {len(peaks)} puncak gerak")
    rows = []
    for t, kind in WARRIOR_EVENTS:
        ef = t * FPS
        near = [p for p in peaks if abs(p - ef) <= 15]
        if not near:
            rows.append(dict(sfx_t=t, kind=kind, kontak_frame=None))
            continue
        # puncak gerak terdekat dalam jendela +-0,5 dtk = kandidat kontak
        p = min(near, key=lambda p: abs(p - ef))
        kontak_frame = int(p + 1)  # energi frame p->p+1, kontak di frame p+1
        offset_ms = (ef - kontak_frame) / FPS * 1000
        rows.append(dict(sfx_t=t, kind=kind, kontak_frame=kontak_frame,
                         kontak_t=round(kontak_frame/FPS, 3),
                         offset_ms=round(offset_ms, 1),
                         energi=round(float(smooth[p]), 2)))
        print(f"  SFX {t:5.2f}s {kind:8s} kontak frame {kontak_frame:3d} "
              f"({kontak_frame/FPS:.3f}s) offset {offset_ms:+7.1f} ms energi {smooth[p]:.2f}")
    # 5 kontak terkuat dari punch/kick untuk bukti utama
    cand = [r for r in rows if r["kontak_frame"] and r["kind"] in ("punch","kick")]
    cand.sort(key=lambda r: -r["energi"])
    lima = sorted(cand[:5], key=lambda r: r["kontak_frame"])
    print("5 kontak terkuat:", [(r["kontak_frame"], r["offset_ms"]) for r in lima])

    # strip frame berurutan +-3 di sekitar 5 kontak
    strips = []
    for r in lima:
        cf = r["kontak_frame"]
        tiles = []
        for f in range(cf-3, cf+4):
            if 0 <= f-1 < len(frames):
                tile = cv2.resize(frames[f-1], (256, 144))
                label = f"f{f}" + (" KONTAK" if f == cf else "")
                cv2.rectangle(tile, (0,0), (150,22), (0,0,0), -1)
                cv2.putText(tile, label, (6,16), cv2.FONT_HERSHEY_SIMPLEX,
                            0.55, (0,255,255) if f == cf else (255,255,255), 2)
                if f == cf:
                    cv2.rectangle(tile, (2,2), (253,141), (0,255,255), 3)
                tiles.append(tile)
        strips.append(np.hstack(tiles))
    sheet = np.vstack(strips)
    cv2.imwrite(os.path.join(OUT, "frame-kontak-warrior.jpg"), sheet,
                [cv2.IMWRITE_JPEG_QUALITY, 88])
    print("sheet:", sheet.shape)

    # --- Maftuh: titik potong nyata dari histogram diff, 0-100 dtk ---
    maftuh = os.path.expanduser("~/workspace/your_files/maftuh-kelereng/maftuh-mbg-main-kelereng-kirim.mp4")
    cap = cv2.VideoCapture(maftuh)
    prev, diffs = None, []
    i = 0
    while i < 100*30:
        ok, fr = cap.read()
        if not ok: break
        g = cv2.resize(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), (160, 90))
        hist = cv2.calcHist([g], [0], None, [32], [0, 256])
        hist = cv2.normalize(hist, hist).flatten()
        if prev is not None:
            diffs.append(float(np.sum(np.abs(hist - prev))))
        prev = hist; i += 1
    cap.release()
    diffs = np.array(diffs)
    cuts, _ = find_peaks(diffs, distance=60, height=0.55)
    cut_t = [round(float((c+1)/FPS), 3) for c in cuts]
    print("Maftuh titik potong terdeteksi (dtk):", cut_t)

    json.dump(dict(warrior_semua=rows, warrior_lima_kontak=lima,
                   maftuh_potong_dtk=cut_t),
              open(os.path.join(OUT, "work", "gerak.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
