#!/usr/bin/env python3
"""Pipeline cinema 1969: intro Kreator + kartu judul + letterbox 2.39:1 +
grade Eastmancolor + halation/grain/gate-weave + subtitle serif bar bawah +
kartu TAMAT. CPU lokal; GPU hanya bila benchmark berat (aturan pengguna).
Pakai: cinema1969.py VIDEO [--srt SUB.srt] [--outdir DIR] [--judul "PERANG BADAR"]
       [--preview-detik 10] [--force-cpu]"""
import argparse, json, re, subprocess, sys, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent.parent
PY=sys.executable

def run(cmd):
    print("+"," ".join(str(c) for c in cmd)[:300],flush=True)
    r=subprocess.run(cmd)
    if r.returncode: raise SystemExit(f"gagal {r.returncode}: {cmd[0]}")

def probe(p):
    out=subprocess.check_output(["ffprobe","-v","error","-show_format","-show_streams","-of","json",str(p)])
    return json.loads(out)

def srt_to_ass(srt,ass,offset):
    txt=Path(srt).read_text(encoding="utf-8",errors="replace")
    blocks=re.split(r"\n\s*\n",txt.strip()); cues=[]
    for b in blocks:
        m=re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)",b)
        if not m: continue
        g=list(map(int,m.groups()))
        start=g[0]*3600+g[1]*60+g[2]+g[3]/1000+offset
        end=g[4]*3600+g[5]*60+g[6]+g[7]/1000+offset
        lines=[l.strip() for l in b[m.end():].strip().splitlines() if l.strip()]
        text="\\N".join(lines).replace("{","").replace("}","")
        if text: cues.append((start,end,text))
    def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
    head="""[Script Info]
Title: Cinema 1969
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,EB Garamond,54,&H00E8F2FF,&H000000FF,&H00141008,&H64000000,0,0,0,0,100,100,0.5,0,1,2.2,1.2,2,240,240,34,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(ass,"w",encoding="utf-8") as f:
        f.write(head)
        for s,e,t in cues: f.write(f"Dialogue: 0,{ts(s)},{ts(e)},Cinema,,0,0,0,,{t}\n")
    return len(cues)

def card(png,title,sub,small=""):
    W,H=1920,1080
    img=Image.new("RGB",(W,H),(12,9,6)); d=ImageDraw.Draw(img)
    # cahaya tengah
    import numpy as np
    yy,xx=np.mgrid[0:H,0:W]
    glow=np.exp(-(((xx-W/2)/780)**2+((yy-H/2)/430)**2))
    arr=np.array(img).astype(np.float32)
    arr[...,0]+=46*glow; arr[...,1]+=30*glow; arr[...,2]+=12*glow
    img=Image.fromarray(np.clip(arr,0,255).astype('uint8')); d=ImageDraw.Draw(img)
    def font(n,s,w=None):
        f=ImageFont.truetype(str(ROOT/"assets/fonts"/n),s)
        if w:
            try:f.set_variation_by_axes([w])
            except Exception:pass
        return f
    def center(text,y,f,fill,tracking=0):
        widths=[d.textlength(c,font=f) for c in text]; tw=sum(widths)+tracking*(len(text)-1)
        x=(W-tw)/2
        for c,cw in zip(text,widths):
            d.text((x+3,y+4),c,font=f,fill=(0,0,0)); d.text((x,y),c,font=f,fill=fill); x+=cw+tracking
    d.line([W/2-520,H/2-170,W/2+520,H/2-170],fill=(196,150,64),width=3)
    d.line([W/2-520,H/2+205,W/2+520,H/2+205],fill=(196,150,64),width=3)
    size=118
    while size>40:
        f=font("Cinzel.ttf",size,700)
        tw=sum(d.textlength(c,font=f) for c in title)+18*(len(title)-1)
        if tw<=1680: break
        size-=6
    center(title,H/2-118,font("Cinzel.ttf",size,700),(243,214,140),18)
    if sub: center(sub,H/2+42,font("EBGaramond.ttf",58),(238,226,196),4)
    if small: center(small,H/2+128,font("EBGaramond.ttf",40),(196,178,140),2)
    img.save(png)

def seg_card(png,out,dur,audio_file=None):
    if Path(out).exists() and Path(out).stat().st_mtime>Path(png).stat().st_mtime:
        print("cache",out); return
    audio=["-i",str(audio_file)] if audio_file else ["-f","lavfi","-i","anullsrc=r=48000:cl=stereo"]
    run(["ffmpeg","-v","error","-y","-loop","1","-framerate","30","-i",str(png),*audio,
         "-vf",f"scale=2048:1152,crop=1920:1080:x='64-28*t/{dur}':y=36,noise=alls=4:allf=t,vignette=PI/4.6,fade=t=in:st=0:d=0.7,fade=t=out:st={dur-0.7}:d=0.7,format=yuv420p",
         "-t",str(dur),"-r","30","-c:v","libx264","-preset","fast","-crf","18",
         "-c:a","aac","-b:a","192k","-ar","48000","-shortest",str(out)])

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--srt"); ap.add_argument("--outdir",default=".")
    ap.add_argument("--judul",default="PERANG BADAR"); ap.add_argument("--subjudul",default="Kemenangan Besar Islam")
    ap.add_argument("--preview-detik",type=float,default=0); ap.add_argument("--force-cpu",action="store_true")
    ap.add_argument("--nama",default="perang-badar-kreator-cinema1969")
    ap.add_argument("--sfx",help="track SFX pukul wav sinkron timeline sumber")
    ap.add_argument("--kurva-volume",default="",help='titik gain musik asli "t:gain,t:gain" transisi sigmoid halus')
    a=ap.parse_args()
    src=Path(a.video).resolve(); out=Path(a.outdir).resolve(); work=out/"work-cinema"; work.mkdir(parents=True,exist_ok=True)
    info=probe(src); dur=float(info["format"]["duration"])
    main_dur=min(dur,a.preview_detik) if a.preview_detik else dur
    INTRO,TITLE,END,XF=4.5,3.2,4.0,0.7
    offset=INTRO+TITLE-2*XF
    # intro (render sekali, cache di skill templates)
    intro=ROOT/"templates/intro-kreator-entertainment.mp4"
    if not intro.exists():
        run([PY,str(ROOT/"scripts/intro_kreator.py"),str(intro)])
    title_png=work/"kartu-judul.png"; card(title_png,a.judul,a.subjudul,"Sebuah persembahan Kreator Entertainment")
    end_png=work/"kartu-tamat.png"; card(end_png,"TAMAT","Dipersembahkan oleh Kreator Entertainment","Terima kasih telah menonton")
    seg_card(title_png,work/"seg-judul.mp4",TITLE)
    # penutup memakai ekor musik ASLI video (tanpa musik baru)
    tail=work/"ekor-musik-asli.wav"
    run(["ffmpeg","-v","error","-y","-ss",str(max(dur-14,0)),"-i",str(src),"-vn","-t","4.6",
         "-af","aresample=48000,afade=t=in:st=0:d=0.8,afade=t=out:st=3.4:d=1.2,volume=0.9",str(tail)])
    seg_card(end_png,work/"seg-tamat.mp4",END,audio_file=tail)
    # intro: ganti fanfare dengan whoosh non-musik bila tersedia (aturan tanpa musik baru)
    whoosh=ROOT/"templates/intro-whoosh.wav"
    if whoosh.exists():
        intro2=work/"intro-whoosh.mp4"
        run(["ffmpeg","-v","error","-y","-i",str(intro),"-i",str(whoosh),
             "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-shortest",str(intro2)])
        intro=intro2
    ass=None
    if a.srt:
        ass=work/"subtitle-cinema.ass"; n=srt_to_ass(a.srt,ass,0)
        print(f"subtitle: {n} cue -> {ass}")
    lut=ROOT/"assets/luts/eastmancolor-1969.cube"
    dust=ROOT/"assets/overlays/debu-goresan.png"; leak=ROOT/"assets/overlays/light-leak.png"
    flare=ROOT/"assets/overlays/anamorphic-flare.png"
    # kamera: skala lebih besar lalu crop 2.39:1 bergerak push/pan easing lambat + gate weave
    vf=(f"scale=2048:1159:flags=bicubic,"
        f"crop=1920:803:x='64+26*sin(t/19)+1.6*sin(t*6.7)':y='100+40*(1-exp(-t/55))+1.2*sin(t*5.9+1)',"
        f"lut3d=file='{lut}',eq=saturation=0.98:contrast=1.03,"
        f"split[a][b];[b]scale=960:402,gblur=sigma=8,eq=brightness=0.06,scale=1920:803:flags=bilinear[hal];"
        f"[a][hal]blend=all_mode=screen:all_opacity=0.16,"
        f"noise=alls=6:allf=t+u,"
        f"vignette=PI/4.8,"
        f"pad=1920:1080:0:138:black")
    if ass:
        vf+=f",ass='{ass}':fontsdir='{ROOT}/assets/fonts'"
    vf+=f",fade=t=in:st=0:d=0.6,fade=t=out:st={max(main_dur-0.8,0):.2f}:d=0.8,format=yuv420p"
    vol=""
    if a.kurva_volume:
        pts=[tuple(map(float,x.split(":"))) for x in a.kurva_volume.split(",")]
        expr=f"{pts[0][1]}"
        for (t0_,g0),(t1_,g1) in zip(pts,pts[1:]):
            expr+=f"+({g1-g0:.3f})/(1+exp(-(t-{t1_})/1.4))"
        vol=f",volume='{expr}':eval=frame"
        print("kurva volume musik asli:",a.kurva_volume)
    sfx_in=["-i",str(Path(a.sfx).resolve())] if a.sfx else []
    fc=(f"[0:v]{vf}[base];"
        f"[1:v]format=rgba,fade=t=in:st=0:d=0.5:alpha=1,fade=t=out:st=1.1:d=0.7:alpha=1,"
        f"loop=loop=-1:size=54:start=0,setpts=N/(30*TB),colorchannelmixer=aa=0.42[leak];"
        f"[base][leak]overlay=0:0:enable='lt(mod(t+20,47),1.8)':shortest=1[vout];"
        f"[0:a]aresample=48000,highpass=f=70,equalizer=f=300:width_type=o:width=1.2:g=-2,"
        f"equalizer=f=3200:width_type=o:width=1.4:g=1.5,aecho=0.88:0.76:48|96:0.10|0.05{vol}[amusik];"
        + (f"[2:a]aresample=48000[asfx];[amusik][asfx]amix=inputs=2:duration=first:normalize=0,"
           if a.sfx else "[amusik]")
        + f"alimiter=limit=0.89,loudnorm=I=-15:TP=-1.2:LRA=11[aout]")
    t0=time.time()
    run(["ffmpeg","-v","error","-y","-i",str(src),
         "-loop","1","-framerate","30","-t","1.8","-i",str(leak),*sfx_in,
         "-filter_complex",fc,"-map","[vout]","-map","[aout]",
         "-t",str(main_dur),"-r","30","-c:v","libx264","-preset","veryfast","-crf","20",
         "-c:a","aac","-b:a","192k","-ar","48000",str(work/"seg-utama.mp4")])
    elapsed=time.time()-t0
    print(f"render utama {main_dur:.1f} dtk video dalam {elapsed:.1f} dtk ({main_dur/max(elapsed,0.01):.2f}x realtime)")
    if a.preview_detik:
        est=elapsed/max(main_dur,0.01)*dur/60
        print(f"ESTIMASI CPU film penuh: {est:.1f} menit. Aturan: >25 menit -> Kaggle GPU (kuota dicek dulu).")
        return
    # gabung intro+judul+utama+tamat: concat copy, transisi fade antar segmen
    segs=[intro,work/"seg-judul.mp4",work/"seg-utama.mp4",work/"seg-tamat.mp4"]
    lst=work/"concat.txt"
    lst.write_text("".join(f"file '{x}'\n" for x in segs))
    master=out/f"{a.nama}.mp4"
    run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(lst),
         "-c","copy","-movflags","+faststart",str(master)])
    kirim=out/f"{a.nama}-kirim.mp4"
    run(["ffmpeg","-v","error","-y","-i",str(master),"-vf","scale=1280:720:flags=lanczos",
         "-c:v","libx264","-preset","medium","-crf","24","-maxrate","1100k","-bufsize","2200k",
         "-c:a","aac","-b:a","128k","-ar","48000","-movflags","+faststart",str(kirim)])
    run(["ffmpeg","-v","error","-y","-i",str(master),
         "-vf","fps=1/20,scale=480:270,tile=6x4:padding=4:margin=4","-frames:v","1",str(out/"contact-cinema1969.jpg")])
    for p in [master,kirim]: print(p,p.stat().st_size)

if __name__=="__main__": main()
