#!/usr/bin/env python3
"""Intro MAULANA ENTERTAINMENT 4,5 dtk 1920x1080 + fanfare sintesis orisinal.
Keyframe: anticipation -> overshoot -> settle, sapuan cahaya, debu emas, grain."""
import subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
W,H,FPS,DUR=1920,1080,30,4.5
rng=np.random.default_rng(7)

def font(name,size,weight=None):
    f=ImageFont.truetype(str(ROOT/"assets/fonts"/name),size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f

def ease_out_back(t,s=1.35):
    t=min(max(t,0),1); return 1+(s+1)*(t-1)**3+s*(t-1)**2
def ease_out_cubic(t): t=min(max(t,0),1); return 1-(1-t)**3
def clamp01(x): return min(max(x,0),1)

def text_layer(text,fnt,tracking,gold_top=(255,232,160),gold_bot=(176,118,32)):
    # ukur dengan tracking
    tmp=Image.new("RGBA",(10,10)); d=ImageDraw.Draw(tmp)
    widths=[d.textlength(ch,font=fnt) for ch in text]
    tw=int(sum(widths)+tracking*(len(text)-1)); asc,desc=fnt.getmetrics(); th=asc+desc+30
    mask=Image.new("L",(tw,th),0); md=ImageDraw.Draw(mask); x=0
    for ch,w in zip(text,widths):
        md.text((x,8),ch,font=fnt,fill=255); x+=w+tracking
    grad=np.zeros((th,tw,4),dtype=np.uint8)
    for i in range(th):
        u=i/max(th-1,1); c=[int(gold_top[j]*(1-u)+gold_bot[j]*u) for j in range(3)]
        grad[i,:,:3]=c
    grad[...,3]=np.array(mask)
    return Image.fromarray(grad)

def fanfare(path):
    sr=48000; t=np.arange(int(sr*DUR))/sr; y=np.zeros_like(t)
    # progresi orisinal D mayor: D - A - Bm - G - D (fanfare studio klasik)
    chords=[(0.15,[146.83,220.0,293.66,369.99]),(1.15,[110.0,164.81,220.0,277.18]),
            (2.0,[123.47,185.0,246.94,293.66]),(2.75,[98.0,146.83,196.0,246.94]),
            (3.35,[146.83,220.0,293.66,440.0,587.33])]
    for start,freqs in chords:
        for f in freqs:
            env=np.zeros_like(t); m=t>=start
            tt=t[m]-start
            env[m]=(1-np.exp(-tt*14))*np.exp(-tt*1.15)
            for h,amp in [(1,1.0),(2,0.42),(3,0.18),(4,0.07)]:
                y+=amp*env*np.sin(2*np.pi*f*h*t+0.02*h)
    # timpani + shimmer
    for start in [0.15,1.15,2.0,2.75,3.35]:
        m=t>=start; tt=t[m]-start
        y[m]+=0.85*np.exp(-tt*7)*np.sin(2*np.pi*(73.4-18*(1-np.exp(-tt*9)))*tt)
    y+=0.015*np.sin(2*np.pi*1760*t)*np.exp(-np.maximum(t-3.35,0)*2)*(t>=3.35)
    y*=0.34/max(np.max(np.abs(y)),1e-9)
    stereo=np.stack([y,y*0.96],axis=1)
    pcm=(np.clip(stereo,-1,1)*32767).astype(np.int16)
    import wave
    with wave.open(str(path),"wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

def render(out_mp4):
    main=text_layer("MAULANA",font("Cinzel.ttf",172,700),26)
    sub=text_layer("ENTERTAINMENT",font("Cinzel.ttf",74,600),34)
    dust=Image.open(ROOT/"assets/overlays/debu-emas.png").convert("RGBA")
    # partikel emas bergerak
    parts=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(4,17),rng.uniform(0.7,2.6),rng.uniform(0,6.28)) for _ in range(130)]
    wav=Path("/tmp/fanfare-kreator.wav"); fanfare(wav)
    cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
         "-i","-","-i",str(wav),"-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",
         "-c:a","aac","-b:a","192k","-ar","48000","-shortest",str(out_mp4)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    yy,xx=np.mgrid[0:H,0:W]
    vig=np.clip(((xx-W/2)/(W*0.75))**2+((yy-H/2)/(H*0.8))**2,0,1)
    for i in range(int(FPS*DUR)):
        t=i/FPS
        # latar cokelat-hitam hangat + cahaya tengah bernapas
        glow=np.exp(-(((xx-W/2)/820)**2+((yy-H/2)/470)**2))*(0.75+0.25*math.sin(t*1.7))
        base=np.zeros((H,W,3),dtype=np.float32)
        base[...,0]=16+52*glow; base[...,1]=11+34*glow; base[...,2]=8+15*glow
        base*= (1-0.55*vig)[...,None]
        img=Image.fromarray(np.clip(base,0,255).astype(np.uint8)).convert("RGBA")
        # debu emas drift
        dx=int(18*math.sin(t*0.35)); dy=int(-12*t)
        img.alpha_composite(dust,(dx,dy-540+540))
        d=ImageDraw.Draw(img,"RGBA")
        for (x,y,sp,r,ph) in parts:
            px=(x+sp*t*6)%W; py=(y-sp*t*3+9*math.sin(t+ph))%H
            a=int(90+80*math.sin(t*2.2+ph)**2)
            d.ellipse([px-r,py-r,px+r,py+r],fill=(255,206,96,a))
        # garis emas tipis mengembang dari tengah (ease-out)
        lp=ease_out_cubic((t-0.55)/1.15); half=int(560*lp)
        if half>4:
            for yy0,alpha in [(H//2-148,215),(H//2+158,215)]:
                d.line([W//2-half,yy0,W//2+half,yy0],fill=(212,164,70,alpha),width=3)
                d.ellipse([W//2-5,yy0-5,W//2+5,yy0+5],fill=(255,222,130,alpha))
        # teks utama: anticipation mundur skala, overshoot, settle
        p=clamp01((t-0.45)/1.25)
        scale=0.86+0.14*ease_out_back(p,1.25) if p>0 else 0.86
        alpha=int(255*clamp01((t-0.45)/0.75))
        if alpha>0:
            for layer,cy,delay in [(main,H//2-58,0.0),(sub,H//2+92,0.38)]:
                pp=clamp01((t-0.45-delay)/1.15)
                if pp<=0: continue
                s=0.88+0.12*ease_out_back(pp,1.15)
                nw,nh=int(layer.width*s),int(layer.height*s)
                lay=layer.resize((nw,nh),Image.LANCZOS)
                a=np.array(lay); a[...,3]=(a[...,3].astype(np.float32)*clamp01((t-0.45-delay)/0.7)).astype(np.uint8)
                lay=Image.fromarray(a)
                # bayangan lembut
                sh=Image.new("RGBA",lay.size,(0,0,0,0)); sh.putalpha(lay.split()[3].point(lambda v:int(v*0.55)))
                img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7)),(W//2-nw//2+5,cy-nh//2+7))
                img.alpha_composite(lay,(W//2-nw//2,cy-nh//2))
        # sapuan cahaya diagonal melintasi teks 2,1-3,1 dtk
        sp=clamp01((t-2.05)/1.05)
        if 0<sp<1:
            sx=-420+sp*(W+840)
            sweep=np.exp(-((xx-sx+ (yy-H/2)*0.35)/190)**2)*46*math.sin(sp*math.pi)
            arr=np.array(img).astype(np.float32); arr[...,:3]+=sweep[...,None]*np.array([1.0,0.86,0.55])
            img=Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
        # grain hidup + fade in/out
        arr=np.array(img.convert("RGB")).astype(np.int16)
        arr+=rng.integers(-4,5,size=(H,W,1))
        fade=min(clamp01(t/0.45),clamp01((DUR-t)/0.55))
        arr=(np.clip(arr,0,255)*fade).astype(np.uint8)
        proc.stdin.write(arr.tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode: raise SystemExit(f"ffmpeg intro gagal {proc.returncode}")
    print(out_mp4)

if __name__=="__main__":
    render(sys.argv[1] if len(sys.argv)>1 else "intro-kreator-entertainment.mp4")
