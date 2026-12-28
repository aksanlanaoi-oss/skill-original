#!/usr/bin/env python3
"""A/B v3 kreator: kontak konsensus pose+flow, stabilisasi vidstab,
stem-lite HPSS clean-room (pengganti Demucs berbayar/berat), onset klik
presisi, caption sinkron onset, loudness disamakan v2. Tanpa musik baru."""
import importlib.util, json, os, subprocess
import numpy as np
import soundfile as sf
import librosa
from scipy import signal

spec = importlib.util.spec_from_file_location(
    "v2", os.path.expanduser("~/workspace/your_files/uji-sound-design/buat_ab_sfx_v2.py"))
v2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v2)
SR = v2.SR
OUT = os.path.expanduser("~/workspace/your_files/uji-editing-kreator")
WORK = os.path.join(OUT, "work")
R = {}

def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# ---------- 1. Onset klik Maftuh (detector orisinal: highpass + spectral flux) ----------
def onset_refine(base, events, sr=SR):
    mono = base.mean(axis=1)
    sos = signal.butter(2, 2500, btype="high", fs=sr, output="sos")
    hp = signal.sosfilt(sos, mono)
    # envelope transient 1 ms hop
    hop = sr//1000
    env = np.array([np.sqrt(np.mean(hp[i:i+hop]**2)) for i in range(0, len(hp)-hop, hop)])
    flux = np.maximum(0, np.diff(env, prepend=env[0]))
    out = []
    for t, kind, vel, pan in events:
        lo, hi = int((t-0.30)*1000), int((t+0.30)*1000)
        seg = flux[lo:hi]
        # onset = kenaikan flux terbesar yang melewati 4x median lokal
        cand = lo + int(np.argmax(seg))
        thresh = 4*np.median(flux[max(0,lo-500):hi+500]) + 1e-9
        if flux[cand] > thresh:
            refined = cand/1000.0
        else:
            refined = t
        out.append({"event":t,"kind":kind,"refined":round(refined,3),
                    "shift_ms":round((refined-t)*1000),
                    "flux_ratio":round(float(flux[cand]/thresh),2)})
    return out

maftuh_base, _ = sf.read(os.path.expanduser("~/workspace/your_files/uji-sound-design/work/maftuh-base.wav"))
maftuh_base = maftuh_base.astype(np.float64)
maftuh_events_old = [(2.0,"click",0.55,-0.2),(5.8,"flick",0.85,0.1),(6.5,"click",0.8,0.25),
                     (9.6,"click",0.65,-0.15),(13.6,"flick",0.9,0.0),(14.3,"click",0.75,0.2)]
onsets = onset_refine(maftuh_base, maftuh_events_old)
R["maftuh_onset"] = onsets
maftuh_events = [(o["refined"], o["kind"], v, p)
                 for o, (_,_,v,p) in zip(onsets, maftuh_events_old)]

# ---------- 2. Stem-lite HPSS clean-room (pengganti Demucs) ----------
warrior_base, _ = sf.read(os.path.expanduser("~/workspace/your_files/uji-sound-design/work/warrior-base.wav"))
warrior_base = warrior_base.astype(np.float64)
# konsensus kontak: pose+flow sepakat <=2 frame -> rata-rata; selain itu proksi lama
consensus = [(98,"kick",0.95,-0.2),(141,"punch",0.85,0.25),(161,"kick",0.9,0.1),
             (225,"punch",0.8,-0.3),(252,"scuffle",0.85,0.2),(312,"punch",0.75,-0.15),
             (336,"punch",0.85,0.3),(428,"punch",0.8,0.15),(471,"kick",0.9,-0.1),
             (551,"fall",1.0,0.0),(576,"scuffle",0.6,0.2)]
warrior_events = [(f/30.0, k, v, p) for f,k,v,p in consensus]
R["warrior_consensus_frames"] = [c[0] for c in consensus]

def hpss_stems(x):
    harm, perc = [], []
    for c in range(2):
        D = librosa.stft(x[:,c].astype(np.float32), n_fft=2048, hop_length=512)
        H, P = librosa.decompose.hpss(D, margin=3.0)
        harm.append(librosa.istft(H, hop_length=512, length=len(x)))
        perc.append(librosa.istft(P, hop_length=512, length=len(x)))
    return np.stack(harm,axis=1).astype(np.float64), np.stack(perc,axis=1).astype(np.float64)

harm, perc = hpss_stems(warrior_base)
# duck stem harmonik (musik) lebih dalam di sekitar kontak, perkusif tetap
g_harm = v2.duck_gain(len(warrior_base), [(e[0],e[1]) for e in warrior_events], depth=0.55)
g_perc = v2.duck_gain(len(warrior_base), [(e[0],e[1]) for e in warrior_events], depth=0.15)
stem_mix = harm*g_harm[:,None] + perc*g_perc[:,None]
# ukur energi harmonik di jendela kontak sebelum vs sesudah duck
def win_energy(x, events):
    vals=[]
    for t,_,_,_ in events:
        i=int(t*SR); seg=x[i:i+int(0.25*SR)]
        vals.append(np.mean(seg**2))
    return float(np.mean(vals))
e_before, e_after = win_energy(harm, warrior_events), win_energy(harm*g_harm[:,None], warrior_events)
R["stem_lite"] = {"harmonic_energy_reduction_db": round(10*np.log10(e_after/e_before),2),
                  "note":"HPSS librosa margin 3.0, bukan Demucs; harmonik=musik dominan, perkusif=transient/dialog kasar"}

# ---------- 3. Noise floor Maftuh: noisereduce ----------
import noisereduce as nr
seg = maftuh_base[:int(15*SR)]
def noise_floor(x):
    hop=SR//20
    rms=np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0,len(x)-hop,hop)])
    return float(20*np.log10(np.percentile(rms,10)+1e-12)), float(20*np.log10(np.percentile(rms,90)+1e-12))
clean = np.stack([nr.reduce_noise(y=seg[:,c], sr=SR, stationary=False, prop_decrease=0.7)
                  for c in range(2)], axis=1)
nf_b, sig_b = noise_floor(seg.mean(axis=1)); nf_a, sig_a = noise_floor(clean.mean(axis=1))
R["noise_maftuh"] = {"floor_before_db":round(nf_b,1),"floor_after_db":round(nf_a,1),
                     "signal_p90_before_db":round(sig_b,1),"signal_p90_after_db":round(sig_a,1),
                     "snr_gain_db":round((sig_a-nf_a)-(sig_b-nf_b),1)}

# ---------- 4. Subtitle alignment clean-room: uji sintetis timing diketahui ----------
rng = np.random.default_rng(3)
true_onsets = [0.731, 1.864, 3.207, 4.552, 6.019]
synth = rng.standard_normal(SR*7)*0.02
for t in true_onsets:  # burst mirip suku kata
    i=int(t*SR); n=int(0.18*SR); tt=np.arange(n)/SR
    synth[i:i+n] += 0.5*np.sin(2*np.pi*220*tt)*np.exp(-tt/0.05)*(1+0.5*np.sin(2*np.pi*30*tt))
coarse = [round(t*10)/10 for t in true_onsets]  # timestamp kasar 100 ms ala segmen
def vad_refine(x, coarse_ts, sr=SR):
    hop=sr//1000
    env=np.array([np.sqrt(np.mean(x[i:i+hop]**2)) for i in range(0,len(x)-hop,hop)])
    out=[]
    for t in coarse_ts:
        lo,hi=int((t-0.25)*1000),int((t+0.25)*1000)
        segm=env[lo:hi]; thr=np.median(env)*4
        idx=np.argmax(segm>thr)
        out.append((lo+idx)/1000.0)
    return out
refined = vad_refine(synth, coarse)
err_coarse=[abs(c-t)*1000 for c,t in zip(coarse,true_onsets)]
err_ref=[abs(r-t)*1000 for r,t in zip(refined,true_onsets)]
R["subtitle_align_synthetic"] = {
    "coarse_err_ms":[round(e) for e in err_coarse],"coarse_median_ms":round(float(np.median(err_coarse))),
    "refined_err_ms":[round(e) for e in err_ref],"refined_median_ms":round(float(np.median(err_ref))),
    "dictionary":{"Matoh":"Maftuh","Nenyo":"MBG (konteks pengguna, tandai belum pasti)","Nama Nenyo Matoh":"Namanya Maftuh MBG"}}

# ---------- 5. Bangun klip v3 ----------
def build(name, stab_video, base_for_sfx, events, target_lufs, bus_gain=1.25, ass=None):
    after = v2.build_after(base_for_sfx, events, bus_gain)
    after_n = v2.normalize_lufs(after, target_lufs)
    wav = f"{WORK}/{name}-v3.wav"; sf.write(wav, after_n, SR, subtype="PCM_16")
    dst = f"{OUT}/{name}-v3-kreator.mp4"
    cmd = ["ffmpeg","-y","-v","error","-i",stab_video,"-i",wav,"-map","0:v","-map","1:a"]
    if ass: cmd += ["-vf", f"ass={ass}"]
    cmd += ["-c:v","libx264","-preset","veryfast","-crf","21","-c:a","aac","-b:a","160k",
            "-movflags","+faststart","-shortest",dst]
    run(cmd)
    dec = v2.extract_audio(dst, 0, 30, f"{WORK}/{name}-v3-cek.wav")
    info = {"file":dst,"lufs":round(float(v2.loudness(dec)),2),
            "true_peak":round(float(v2.true_peak_db(dec)),2),"size":os.path.getsize(dst)}
    print(name, info)
    return info

R["warrior_v3"] = build("warrior", f"{WORK}/warrior-stab.mp4", stem_mix, warrior_events, -16.06)

# caption Maftuh sinkron onset klik (chip kecil, bukti timing)
def ass_time(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
ass = ["[Script Info]","ScriptType: v4.00+","PlayResX: 854","PlayResY: 480","",
 "[V4+ Styles]",
 "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV",
 "Style: Cap,DejaVu Sans,30,&H00FFFFFF,&H00000000,&H64000000,-1,2,0,2,20,20,28",
 "Style: Title,DejaVu Sans,40,&H0000E5FF,&H00000000,&H64000000,-1,2,0,8,20,20,30","",
 "[Events]","Format: Layer, Start, End, Style, Text",
 f"Dialogue: 0,{ass_time(0.1)},{ass_time(2.2)},Title,MAFTUH MBG MAIN KELERENG"]
for o in onsets:
    label = "sentilan!" if o["kind"]=="flick" else "klik kelereng"
    ass.append(f"Dialogue: 0,{ass_time(o['refined'])},{ass_time(o['refined']+0.55)},Cap,{label}")
ass_path = f"{WORK}/maftuh-v3.ass"
open(ass_path,"w").write("\n".join(ass))
R["maftuh_v3"] = build("maftuh", f"{WORK}/maftuh-stab4.mp4", clean, maftuh_events, -17.35,
                       bus_gain=1.5, ass=ass_path)

json.dump(R, open(f"{WORK}/hasil-v3.json","w"), indent=1)
print(json.dumps(R, indent=1))
