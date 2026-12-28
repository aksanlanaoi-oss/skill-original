#!/usr/bin/env python3
"""Dialog JSON -> audio campuran + jadwal timing untuk skill kartun-2d.

Karya orisinal skill kartun-2d. Suara: edge-tts (gratis, tanpa API key).
Transport memakai klien `websockets` + helper protokol edge_tts karena
transport aiohttp bawaan gagal melewati proxy egress VM ini (SSL error);
resep yang sama terbukti di proyek narasi kita sebelumnya.

Jalankan dengan Python yang punya edge_tts + websockets, mis.:
  ~/workspace/whisper-venv/bin/python dialog-ke-audio.py dialog.json keluar.wav jadwal.json

Format dialog.json: daftar baris
  [{"speaker":"bimo","voice":"id-ID-ArdiNeural","pitch":"+45Hz",
    "rate":"+5%","text":"Halo!","start":0.3}, ...]
"start" opsional: tanpa start, baris disusun berurutan (lead 0,3 dtk,
jeda 0,35 dtk). Hasil jadwal.json berisi start/durasi aktual + timing
per kata (WordBoundary) untuk lip sync dan subtitle.
"""
import asyncio
import json
import os
import ssl
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape, unescape

from websockets.asyncio.client import connect as ws_connect

from edge_tts.communicate import (
    DRM, connect_id, date_to_string, get_headers_and_data, mkssml,
    ssml_headers_plus_data,
)
from edge_tts.constants import SEC_MS_GEC_VERSION, WSS_HEADERS, WSS_URL
from edge_tts.data_classes import TTSConfig

LEAD = 0.3
GAP = 0.35
TAIL = 0.6


async def synth(text, voice, rate, pitch):
    """Kembalikan (mp3_bytes, [(kata, mulai_dtk, durasi_dtk), ...])."""
    cfg = TTSConfig(voice=voice, rate=rate, volume="+0%", pitch=pitch,
                    boundary="WordBoundary")
    url = (f"{WSS_URL}&ConnectionId={connect_id()}"
           f"&Sec-MS-GEC={DRM.generate_sec_ms_gec()}"
           f"&Sec-MS-GEC-Version={SEC_MS_GEC_VERSION}")
    headers = DRM.headers_with_muid(dict(WSS_HEADERS))
    headers.pop("Sec-WebSocket-Version", None)
    ssl_ctx = ssl.create_default_context(
        cafile=os.environ.get("SSL_CERT_FILE") or None)
    proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    audio = bytearray()
    words = []
    async with ws_connect(url, additional_headers=headers, proxy=proxy,
                          ssl=ssl_ctx, max_size=None) as ws:
        await ws.send(
            f"X-Timestamp:{date_to_string()}\r\n"
            "Content-Type:application/json; charset=utf-8\r\n"
            "Path:speech.config\r\n\r\n"
            '{"context":{"synthesis":{"audio":{"metadataoptions":{'
            '"sentenceBoundaryEnabled":"false","wordBoundaryEnabled":"true"'
            "},"
            '"outputFormat":"audio-24khz-48kbitrate-mono-mp3"'
            "}}}}\r\n")
        await ws.send(ssml_headers_plus_data(
            connect_id(), date_to_string(), mkssml(cfg, escape(text))))
        async for msg in ws:
            if isinstance(msg, str):
                data = msg.encode("utf-8")
                params, payload = get_headers_and_data(
                    data, data.find(b"\r\n\r\n"))
                path = params.get(b"Path")
                if path == b"audio.metadata":
                    meta = json.loads(payload.decode("utf-8"))
                    for m in meta.get("Metadata", []):
                        if m.get("Type") == "WordBoundary":
                            d = m["Data"]
                            words.append([unescape(d["text"]["Text"]),
                                          d["Offset"] / 1e7,
                                          d["Duration"] / 1e7])
                elif path == b"turn.end":
                    break
            else:
                hlen = int.from_bytes(msg[:2], "big")
                params, payload = get_headers_and_data(msg, hlen)
                if params.get(b"Path") == b"audio" and payload:
                    audio.extend(payload)
    if not audio:
        raise RuntimeError("tidak ada audio diterima untuk: " + text[:40])
    return bytes(audio), words


def durasi(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


async def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    dialog = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    keluar_wav = Path(sys.argv[2]).resolve()
    keluar_jadwal = Path(sys.argv[3]).resolve()

    with tempfile.TemporaryDirectory(prefix="kartun2d-tts-") as tmp:
        tmp = Path(tmp)
        baris = []
        cursor = LEAD
        for i, d in enumerate(dialog):
            mp3 = tmp / f"baris-{i:02d}.mp3"
            last = None
            for attempt in range(4):
                try:
                    audio, words = await synth(
                        d["text"], d["voice"], d.get("rate", "+0%"),
                        d.get("pitch", "+0Hz"))
                    break
                except Exception as e:  # coba lagi, jaringan bisa putus
                    last = e
                    await asyncio.sleep(2 * (attempt + 1))
            else:
                raise RuntimeError(f"TTS gagal baris {i}: {last}")
            mp3.write_bytes(audio)
            dur = durasi(mp3)
            start = float(d["start"]) if "start" in d else cursor
            cursor = max(cursor, start + dur + GAP)
            baris.append({
                "speaker": d["speaker"], "text": d["text"],
                "start": round(start, 3), "durasi": round(dur, 3),
                "kata": [[w, round(start + s, 3), round(dd, 3)]
                         for w, s, dd in words],
                "_mp3": str(mp3),
            })
            print(f"baris {i} {d['speaker']} mulai {start:.2f} "
                  f"durasi {dur:.2f}", flush=True)

        total = max(b["start"] + b["durasi"] for b in baris) + TAIL
        inputs, filters = [], []
        for i, b in enumerate(baris):
            inputs += ["-i", b["_mp3"]]
            ms = int(b["start"] * 1000)
            filters.append(f"[{i}:a]adelay={ms}:all=1[a{i}]")
        campur = "".join(f"[a{i}]" for i in range(len(baris)))
        filters.append(
            f"{campur}amix=inputs={len(baris)}:normalize=0,"
            f"apad=whole_dur={total:.3f},aresample=48000[out]")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", *inputs,
             "-filter_complex", ";".join(filters), "-map", "[out]",
             "-ac", "1", "-ar", "48000", str(keluar_wav)],
            check=True)

    for b in baris:
        del b["_mp3"]
    jadwal = {"total": round(total, 3), "baris": baris}
    keluar_jadwal.write_text(
        json.dumps(jadwal, ensure_ascii=False, indent=1), encoding="utf-8")
    print("audio:", keluar_wav)
    print("jadwal:", keluar_jadwal, "total", round(total, 2), "detik")


if __name__ == "__main__":
    asyncio.run(main())
