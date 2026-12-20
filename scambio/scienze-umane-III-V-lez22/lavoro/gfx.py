import os, math, subprocess, hashlib, shutil, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080
NIGHT=(11,21,48); BLUE=(32,96,175); YEL=(255,230,0); WHITE=(255,255,255)
FD='/root/.fonts/'
_fc={}
def F(kind,size):
    k=(kind,size)
    if k not in _fc:
        f={'t':'BricolageGrotesque-ExtraBold.ttf','b':'Figtree-Bold.ttf','r':'Figtree-Regular.ttf','m':'Figtree-Medium.ttf','x':'Figtree-ExtraBold.ttf','s':'Figtree-SemiBold.ttf'}[kind]
        _fc[k]=ImageFont.truetype(FD+f,size)
    return _fc[k]
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def wrap(text,font,width):
    out=[];cur=''
    for w in text.split(' '):
        t=(cur+' '+w).strip()
        if font.getlength(t)<=width: cur=t
        else:
            if cur: out.append(cur)
            cur=w
    if cur: out.append(cur)
    return out
def runs_wrap(runs,width,size,lh):
    """runs=[(text,kind)] -> lines of [(word,font)]; newline = '\n' in text forces break"""
    lines=[[]];x=0
    for text,kind in runs:
        f=F(kind,size)
        for part_i,part in enumerate(text.split('\n')):
            if part_i>0: lines.append([]);x=0
            for w in part.split(' '):
                if w=='': continue
                wl=f.getlength(w+' ')
                if x+f.getlength(w)>width and lines[-1]:
                    lines.append([]);x=0
                lines[-1].append((w+' ',f));x+=wl
    return lines
def draw_lines(d,lines,x,y,lh,fill):
    for i,l in enumerate(lines):
        cx=x
        for w,f in l:
            d.text((cx,y+i*lh),w,font=f,fill=fill); cx+=f.getlength(w)
def shadow(img,box,r,blur=22,off=(0,10),col=(60,70,90),alpha=70):
    x0,y0,x1,y1=box
    pad=blur*3
    s=Image.new('RGBA',(x1-x0+2*pad,y1-y0+2*pad),(0,0,0,0))
    ImageDraw.Draw(s).rounded_rectangle((pad,pad,pad+x1-x0,pad+y1-y0),r,fill=col+(alpha,))
    s=s.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(s,(x0-pad+off[0],y0-pad+off[1]))
def lum(c): return 0.299*c[0]+0.587*c[1]+0.114*c[2]
# ---------- sfondo animato blu scuro (anello di 10 s) ----------
def make_bg(path):
    if os.path.exists(path): return
    yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)
    base=np.zeros((H//4,W//4,3),np.float32)
    t0=np.array(NIGHT,np.float32); t1=np.array((18,44,102),np.float32)
    g=(yy/(H//4))[...,None]
    base=t0*(1-g*0.6)+t1*(g*0.6)
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-g','30',path],stdin=subprocess.PIPE)
    blobs=[(0.25,0.3,0.0,(32,96,175),0.26),(0.75,0.6,1.0,(26,70,150),0.30),(0.5,0.9,2.0,(40,120,210),0.2)]
    for i in range(300):
        a=2*math.pi*i/300
        im=base.copy()
        for bx,by,ph,col,rad in blobs:
            cx=(bx+0.12*math.cos(a+ph))*W/4; cy=(by+0.10*math.sin(a+ph*1.3))*H/4
            d=((xx-cx)**2+(yy-cy)**2)/((rad*W/4)**2)
            m=np.exp(-d*2.2)[...,None]*0.55
            im=im*(1-m)+np.array(col,np.float32)*m
        small=Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((W,H),Image.BILINEAR)
        P.stdin.write(small.tobytes())
    P.stdin.close(); P.wait()
