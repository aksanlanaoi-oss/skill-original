#!/usr/bin/env python3
"""SFX pukul/pertempuran orisinal prosedural, sinkron puncak gerak visual.
Jenis: whoosh ayunan, thud hantaman, dentang logam perisai/pedang, jatuh tanah.
Tanpa library berhak cipta. Variasi pitch/keras/pan tiap kejadian."""
import json, wave, argparse
import numpy as np
from pathlib import Path
SR=48000
rng=np.random.default_rng(1969)

def noise(dur):
    return rng.standard_normal(int(SR*dur))

def lowpass(x,a):
    y=np.zeros_like(x); acc=0.0
    for i,v in enumerate(x):
        acc+=a*(v-acc); y[i]=acc
    return y

def whoosh(dur=0.42,bright=0.16):
    n=noise(dur); t=np.arange(len(n))/SR
    # sapuan band: beda lowpass berubah -> aproksimasi dengan modulasi + highpass kasar
    lp=lowpass(n,bright); hp=n-lowpass(n,0.03)
    env=np.sin(np.pi*np.clip(t/dur,0,1))**1.6
    return (lp*0.7+hp*0.35)*env

def thud(pitch=1.0,dur=0.38):
    t=np.arange(int(SR*dur))/SR
    f=82*pitch*np.exp(-t*5.5)+38
    ph=np.cumsum(2*np.pi*f/SR)
    body=np.sin(ph)*np.exp(-t*11)
    skin=lowpass(noise(dur),0.22)*np.exp(-t*26)*0.8
    return body*0.95+skin

def clang(pitch=1.0,dur=0.85):
    t=np.arange(int(SR*dur))/SR; y=np.zeros_like(t)
    for ratio,amp,dec in [(1,0.55,7),(1.48,0.4,9),(2.09,0.3,12),(2.94,0.2,16),(4.2,0.1,22)]:
        f=620*pitch*ratio
        y+=amp*np.sin(2*np.pi*f*t+rng.uniform(0,3))*np.exp(-t*dec)
    y+=lowpass(noise(dur),0.5)*np.exp(-t*42)*0.55
    return y

def jatuh(dur=0.6):
    t=np.arange(int(SR*dur))/SR
    return thud(0.72,dur)*0.9+lowpass(noise(dur),0.10)*np.exp(-t*6)*0.5

def place(track,start,sig,gain,pan):
    i=int(start*SR)
    if i<0: sig=sig[-i:]; i=0
    j=min(len(track),i+len(sig)); sig=sig[:j-i]
    gl=gain*np.sqrt((1-pan)/2*2)*0.8; gr=gain*np.sqrt((1+pan)/2*2)*0.8
    track[i:j,0]+=sig*gl; track[i:j,1]+=sig*gr

def hall(x):
    y=x.copy()
    for delay,amp in [(0.055,0.20),(0.11,0.12),(0.19,0.07)]:
        d=int(delay*SR); y[d:]+=x[:-d]*amp
    return y

def write_wav(path,x):
    x=np.clip(x,-0.92,0.92)
    with wave.open(str(path),"wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x*32767).astype(np.int16).tobytes())

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--puncak",required=True)
    ap.add_argument("--durasi",type=float,required=True); ap.add_argument("--out",required=True)
    ap.add_argument("--daftar",required=True)
    a=ap.parse_args()
    peaks=json.load(open(a.puncak))["peaks"]
    # segmen aksi/pertempuran dari inspeksi contact sheet; di luar ini kamera lari/dialog
    aksi=[(34,68),(185,238),(252,322),(340,392)]
    cand=[(t,s) for t,s in peaks if any(x<=t<=y for x,y in aksi) and s>=52]
    # jarak minimum 2,4 dtk, pilih yang lebih kuat
    cand.sort(key=lambda z:-z[1]); chosen=[]
    for t,s in cand:
        if all(abs(t-c[0])>=2.4 for c in chosen): chosen.append((t,s))
    chosen.sort(); chosen=chosen[:42]
    track=np.zeros((int(SR*a.durasi),2),dtype=np.float64); events=[]
    for idx,(t,s) in enumerate(chosen):
        strength=float(np.clip((s-48)/42,0.25,1.0))
        pan=float(rng.uniform(-0.55,0.55)); pitch=float(rng.uniform(0.86,1.18))
        kind=["thud","clang","thud","jatuh","clang"][idx%5] if strength>0.45 else "thud"
        place(track,t-0.20,whoosh(0.40,rng.uniform(0.10,0.22)),0.20+0.22*strength,pan)
        sig={"thud":thud(pitch),"clang":clang(pitch),"jatuh":jatuh()}[kind]
        place(track,t,sig,0.34+0.42*strength,pan)
        events.append({"t":round(t,2),"jenis":kind,"skor_gerak":round(s,1),
                       "gain":round(0.34+0.42*strength,2),"pan":round(pan,2)})
    track=hall(track)
    peak=np.max(np.abs(track))
    if peak>0.85: track*=0.85/peak
    write_wav(a.out,track)
    Path(a.daftar).write_text(json.dumps(events,ensure_ascii=False,indent=1))
    print(f"SFX {len(events)} kejadian -> {a.out} peak {np.max(np.abs(track)):.3f}")
    print(events)
    # whoosh intro non-musik (sapuan cahaya + gema), tanpa nada musik baru
    intro=np.zeros((int(SR*4.5),2))
    place(intro,0.35,whoosh(1.5,0.08),0.5,0)
    place(intro,1.55,whoosh(1.1,0.16),0.42,0)
    place(intro,2.45,clang(0.62,1.4),0.16,0)  # dentang lembut seperti gong jauh, sound design
    intro=hall(intro); intro*=0.8/max(np.max(np.abs(intro)),1e-9)
    write_wav(Path(__file__).resolve().parent.parent/"templates/intro-whoosh.wav",intro)
    print("intro-whoosh.wav (non-musik)")

if __name__=="__main__": main()
