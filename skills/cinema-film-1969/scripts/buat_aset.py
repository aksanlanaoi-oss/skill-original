#!/usr/bin/env python3
"""Generate LUT .cube prosedural + overlay film 1969 (orisinal, numpy/Pillow)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(1969)

def scurve(x, k=0.18):
    return np.clip(x + k*np.sin((x-0.5)*np.pi)*0.5, 0, 1)

def grade(rgb, mode):
    r,g,b = rgb[...,0], rgb[...,1], rgb[...,2]
    lum = 0.2126*r+0.7152*g+0.0722*b
    if mode=="eastmancolor":
        sat=1.14; lift=0.018; warm=np.array([1.06,1.0,0.90]); shadow=np.array([0.0,0.018,0.028]); k=0.16
    elif mode=="technicolor":
        sat=1.38; lift=0.006; warm=np.array([1.10,0.99,0.86]); shadow=np.array([0.0,0.012,0.035]); k=0.26
    else: # faded
        sat=0.76; lift=0.055; warm=np.array([1.05,0.99,0.90]); shadow=np.array([0.018,0.012,0.0]); k=0.05
    out = lum[...,None] + (rgb-lum[...,None])*sat
    out = scurve(out, k)
    hi = np.clip((lum-0.45)/0.55,0,1)[...,None]
    lo = np.clip((0.45-lum)/0.45,0,1)[...,None]
    out = out*(1-hi+hi*warm) + lo*shadow
    out = lift + out*(1-lift*1.4)
    return np.clip(out,0,1)

def write_lut(mode, size=33):
    ax=np.linspace(0,1,size)
    # .cube order: red berubah paling cepat, lalu green, blue paling lambat
    rgb=np.array([[r,g,b] for b in ax for g in ax for r in ax],dtype=np.float64)
    out=grade(rgb,mode)
    p=ROOT/"assets/luts"/f"{mode}-1969.cube"
    with open(p,"w") as f:
        f.write(f'TITLE "{mode} 1969 (prosedural orisinal)"\nLUT_3D_SIZE {size}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        for v in out: f.write(f"{v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")
    print(p, p.stat().st_size)

def overlay_dust():
    W,H=1920,1080
    img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    for _ in range(260):
        x,y=rng.integers(0,W),rng.integers(0,H); r=rng.uniform(0.6,2.6); a=int(rng.uniform(18,90))
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,246,220,a))
    for _ in range(14): # goresan vertikal sangat tipis
        x=int(rng.integers(0,W)); a=int(rng.uniform(10,34)); y0=int(rng.integers(0,H//2)); ln=int(rng.integers(120,700))
        d.line([x,y0,x+rng.integers(-3,4),min(H,y0+ln)],fill=(255,250,235,a),width=1)
    for _ in range(26): # rambut/debu gelap
        x,y=rng.integers(0,W),rng.integers(0,H); r=rng.uniform(1,4)
        d.ellipse([x-r,y-r,x+r,y+r],fill=(0,0,0,int(rng.uniform(15,55))))
    img.save(ROOT/"assets/overlays/debu-goresan.png")

def radial(W,H,cx,cy,rx,ry,color,peak):
    y,x=np.mgrid[0:H,0:W]
    d=((x-cx)/rx)**2+((y-cy)/ry)**2
    a=np.clip(1-d,0,1)**2*peak
    arr=np.zeros((H,W,4),dtype=np.uint8); arr[...,:3]=color; arr[...,3]=a.astype(np.uint8)
    return Image.fromarray(arr)

def overlays():
    W,H=1920,1080
    radial(W,H,-100,180,1050,760,(255,138,42),120).save(ROOT/"assets/overlays/light-leak.png")
    # anamorphic flare: streak horizontal biru-putih tipis + inti
    img=radial(W,H,W//2,H//2,980,26,(170,205,255),150)
    core=radial(W,H,W//2,H//2,260,90,(255,244,214),170)
    Image.alpha_composite(img,core).save(ROOT/"assets/overlays/anamorphic-flare.png")
    img=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    for _ in range(420):
        x,y=rng.normal(W/2,560),rng.normal(H/2,300); r=rng.uniform(0.7,3.2)
        if 0<=x<W and 0<=y<H:
            d.ellipse([x-r,y-r,x+r,y+r],fill=(255,205,92,int(rng.uniform(35,170))))
    img.filter(ImageFilter.GaussianBlur(0.7)).save(ROOT/"assets/overlays/debu-emas.png")
    # vignette hitam transparan untuk overlay normal
    y,x=np.mgrid[0:H,0:W]; d=((x-W/2)/(W*0.72))**2+((y-H/2)/(H*0.78))**2
    a=(np.clip(d-0.32,0,1)**1.6*205).astype(np.uint8)
    arr=np.zeros((H,H if False else W,4),dtype=np.uint8); arr[...,3]=a
    Image.fromarray(arr).save(ROOT/"assets/overlays/vignette.png")

if __name__=="__main__":
    for m in ["eastmancolor","technicolor","faded-print"]: write_lut(m)
    overlay_dust(); overlays()
    for p in sorted((ROOT/"assets/overlays").glob("*.png")): print(p,p.stat().st_size)
