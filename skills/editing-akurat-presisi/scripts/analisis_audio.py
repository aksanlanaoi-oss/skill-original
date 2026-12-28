#!/usr/bin/env python3
"""Audio presisi: klip Warrior terkoreksi, beat Maftuh, QC A/B, sync xcorr.
Jalankan dengan sound-design-venv (librosa/pyloudnorm/pedalboard)."""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf
import librosa

OUT = os.path.expanduser("~/workspace/your_files/uji-editing-presisi")
WORK = os.path.join(OUT, "work")
sys.path.insert(0, os.path.expanduser("~/workspace/your_files/uji-sound-design"))
import buat_ab_sfx_v2 as v2

def sh(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# --- 1. Klip Warrior terkoreksi: SFX digeser ke frame kontak terdeteksi ---
gerak = json.load(open(os.path.join(WORK, "gerak.json")))
orig = [(3.4,"kick",0.95,-0.2),(4.6,"punch",0.85,0.25),(5.6,"kick",0.9,0.1),
        (7.2,"punch",0.8,-0.3),(8.4,"scuffle",0.85,0.2),(9.8,"punch",0.75,-0.15),
        (11.2,"punch",0.85,0.3),(12.6,"scuffle",0.8,-0.25),(14.2,"punch",0.8,0.15),
        (15.6,"kick",0.9,-0.1),(18.2,"fall",1.0,0.0),(19.3,"scuffle",0.6,0.2)]
by_t = {r["sfx_t"]: r for r in gerak["warrior_semua"]}
events_baru, digeser = [], []
for t, kind, vel, pan in orig:
    r = by_t.get(t, {})
    nt = r.get("kontak_t") or t
    events_baru.append((nt, kind, vel, pan))
    digeser.append(dict(kind=kind, dari=t, ke=nt,
                        geser_ms=round((nt-t)*1000, 1),
                        terdeteksi=bool(r.get("kontak_t"))))
base, _ = sf.read(os.path.expanduser(
    "~/workspace/your_files/uji-sound-design/work/warrior-base.wav"))
mix = v2.build_after(base.astype(np.float64), events_baru)
mix = v2.normalize_lufs(mix, -16.06)
wav = os.path.join(WORK, "warrior-terkoreksi.wav")
sf.write(wav, mix, v2.SR, subtype="PCM_16")
dst = os.path.join(OUT, "warrior-20dtk-sfx-terkoreksi-presisi.mp4")
sh(["ffmpeg","-y","-v","error","-i",
    os.path.expanduser("~/workspace/your_files/uji-sound-design/warrior-sesudah-sfxv2.mp4"),
    "-i", wav, "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","160k",
    "-movflags","+faststart","-shortest", dst])
dec = v2.extract_audio(dst, 0, 20, os.path.join(WORK, "warrior-terkoreksi-cek.wav"))
print("Warrior terkoreksi:", dst, f"LUFS={v2.loudness(dec):.2f}",
      f"TP={v2.true_peak_db(dec):.2f}", os.path.getsize(dst))
for d in digeser: print("  geser", d)

# verifikasi onset audio di sekitar tiap kontak pada mix terkoreksi
mono = mix.mean(axis=1)
onset_env = librosa.onset.onset_strength(y=mono.astype(np.float32), sr=v2.SR,
                                         hop_length=256)
onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=v2.SR,
                                    hop_length=256, units="time")
cek = []
for nt, kind, vel, pan in events_baru:
    near = [o for o in onsets if abs(o-nt) <= 0.25]
    if near:
        o = min(near, key=lambda o: abs(o-nt))
        cek.append(dict(kind=kind, kontak=nt, onset_audio=round(float(o),3),
                        selisih_ms=round(float(o-nt)*1000,1)))
print("Onset audio vs kontak (mix terkoreksi):", cek)

# --- 2. Maftuh: beat/onset vs titik potong edit kemarin ---
maftuh_wav = os.path.join(WORK, "maftuh-0-100.wav")
sh(["ffmpeg","-y","-v","error","-i",
    os.path.expanduser("~/workspace/your_files/maftuh-kelereng/maftuh-mbg-main-kelereng-kirim.mp4"),
    "-t","100","-vn","-ac","1","-ar","22050", maftuh_wav])
y, sr = librosa.load(maftuh_wav, sr=22050)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
onsets_m = librosa.onset.onset_detect(y=y, sr=sr, units="time")
cuts = [c for c in gerak["maftuh_potong_dtk"] if c > 1.0]
def deviasi(cuts, grid):
    if len(grid) == 0: return []
    return [round(float(c - grid[np.argmin(np.abs(grid-c))])*1000, 1) for c in cuts]
dev_beat = deviasi(cuts, np.array(beats))
dev_onset = deviasi(cuts, np.array(onsets_m))
print(f"Maftuh tempo terdeteksi {float(np.atleast_1d(tempo)[0]):.1f} BPM, "
      f"{len(beats)} beat, {len(onsets_m)} onset, {len(cuts)} potongan")
print("deviasi potong->beat terdekat ms:", dev_beat)
print("deviasi potong->onset terdekat ms:", dev_onset)
for nama, dev in [("beat",dev_beat),("onset",dev_onset)]:
    a = np.abs(dev)
    print(f"  {nama}: median |dev| {np.median(a):.0f} ms, rata2 {a.mean():.0f} ms, "
          f"<=50ms {int((a<=50).sum())}/{len(a)}, maks {a.max():.0f} ms")

# --- 3. QC A/B kemarin + cross-correlation sync sebelum vs sesudah ---
qc = {}
for nama in ["warrior-sebelum-sfxlama","warrior-sesudah-sfxv2",
             "maftuh-sebelum-sfxlama","maftuh-sesudah-sfxv2"]:
    p = os.path.expanduser(f"~/workspace/your_files/uji-sound-design/{nama}.mp4")
    w = os.path.join(WORK, nama+"-qc.wav")
    sh(["ffmpeg","-y","-v","error","-i",p,"-vn","-ac","2","-ar","48000",w])
    x, _ = sf.read(w); x = x.astype(np.float64)
    qc[nama] = dict(lufs=round(float(v2.loudness(x)),2),
                    true_peak=round(float(v2.true_peak_db(x)),2),
                    durasi=round(len(x)/48000,3))
    print("QC", nama, qc[nama])

def xcorr_offset_ms(a_path, b_path):
    a,_ = sf.read(a_path); b,_ = sf.read(b_path)
    a = a.mean(axis=1); b = b.mean(axis=1)
    n = min(len(a), len(b), 48000*10)
    a, b = a[:n]-a[:n].mean(), b[:n]-b[:n].mean()
    corr = np.correlate(a, b, mode="full")
    lag = int(np.argmax(corr)) - (n-1)  # sampel b terhadap a
    return lag, round(lag/48000*1000, 2)
for pasangan in [("warrior-sebelum-sfxlama","warrior-sesudah-sfxv2"),
                 ("maftuh-sebelum-sfxlama","maftuh-sesudah-sfxv2")]:
    lag, ms = xcorr_offset_ms(os.path.join(WORK, pasangan[0]+"-qc.wav"),
                              os.path.join(WORK, pasangan[1]+"-qc.wav"))
    print(f"xcorr {pasangan[0]} vs {pasangan[1]}: lag {lag} sampel = {ms} ms")
    qc[pasangan[0]+"_vs_sesudah_xcorr_ms"] = ms

json.dump(dict(geser_sfx=digeser, onset_cek=cek,
               maftuh=dict(tempo_bpm=round(float(np.atleast_1d(tempo)[0]),1),
                           potong=cuts, dev_beat_ms=dev_beat,
                           dev_onset_ms=dev_onset),
               qc=qc,
               warrior_terkoreksi=dict(lufs=round(float(v2.loudness(dec)),2),
                                       true_peak=round(float(v2.true_peak_db(dec)),2))),
          open(os.path.join(WORK,"audio.json"),"w"), indent=1)
print("SELESAI")
